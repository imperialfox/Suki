/* Suki offline support (the same approach as Vocal Sessions).

   The app is index.html plus its files in css/ and js/, each with ?v=<version> in its address.
   - Opening Suki (Q41, S1): the saved copy of the page answers at once when there is one, and the newest version is
     fetched in the background and saved for next time. So a weak signal never holds up the launch, and an update shows
     on the next launch, or straight away with pull to refresh. With no saved copy yet, the page comes from the network.
   - Pull to refresh's update check (a fetch of the page, not a navigation) still goes to the network first, and answers
     only once the new version is saved, so the reload that follows opens it.
   - A new version is only saved for offline use once the page AND every file it lists have downloaded, so the saved
     copy is never half old, half new. The files of the copy it replaces are kept until the save after that (Q43): a page
     still loading the old version finds them here, and never gets a new file under an old address.
   - Versioned files never change, so they're served from the saved copy when there is one.
   - Other files (manifest.json) are fetched fresh, falling back to the saved copy.
   - Images rarely change, so they come from the saved copy.
   With no signal, or a network too slow to answer within 4 seconds, the saved copy is used. */
const CACHE = 'suki-v8'; // older Suki caches (suki-shell-v1 to v7) are removed when this one takes over; other apps on the same site keep theirs (Q47)
const EXTRA = ['./manifest.json', './icon.svg', './icon-512.png', './apple-touch-icon.png', './img/till-notes.webp', './img/till-coins.webp', './img/till-change.webp'];
const NET_TIMEOUT = 4000;
const IMAGE = /\.(png|jpe?g|webp|gif|svg|ico)$/i;
const APP_FILE = /\/(js|css)\/[^/]+$/;

self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    try { const res = await fetch('./', { cache: 'reload' }); if (res.ok) await savePage(res); } catch (err) {}
    await Promise.all(EXTRA.map(u => cache.add(u).catch(() => {})));
  })());
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith('suki-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  if (isPage(req, url)) e.respondWith(page(e));
  else if ((APP_FILE.test(url.pathname) && url.search) || IMAGE.test(url.pathname)) e.respondWith(cacheFirst(req));
  else e.respondWith(networkFirst(req, url));
});

const isPage = (req, url) => req.mode === 'navigate' || url.pathname.endsWith('/') || url.pathname.endsWith('.html');
const withTimeout = p => Promise.race([p, new Promise((_, reject) => setTimeout(() => reject(new Error('slow network')), NET_TIMEOUT))]);

async function page(e) {
  const cache = await caches.open(CACHE),
    saved = (await cache.match('./')) || (await cache.match('./index.html'));
  // opening the app: the saved copy at once, the newest saved in the background for next time
  if (saved && e.request.mode === 'navigate') {
    const opened = saved.clone(); // the version this page loads: its files stay until the next save
    e.waitUntil(
      fetch(e.request.url, { cache: 'no-cache', credentials: 'same-origin' })
        .then((res) => (res && res.ok ? savePage(res, opened) : null))
        .catch(() => {})
    );
    return saved;
  }
  try {
    const res = await (saved ? withTimeout(fetch(e.request)) : fetch(e.request));
    // the update check waits for the new version to be saved, so the reload after it opens the new one
    if (res && res.ok) await savePage(res.clone()).catch(() => {});
    return res;
  } catch (err) {
    return saved || Response.error();
  }
}

const filesOf = html => [...html.matchAll(/(?:src|href)="((?:js|css)\/[^"?]+\?v=[^"]+)"/g)].map(m => m[1]);

// Save a version of the app for offline use, but only once every file it needs has downloaded.
// old: the saved copy it replaces, which a page may still be loading.
async function savePage(res, old) {
  const cache = await caches.open(CACHE);
  if (!old) old = await cache.match('./');
  const oldFiles = old ? filesOf(await old.text()) : [];
  const html = await res.text();
  const files = filesOf(html);
  const fresh = await Promise.all(files.map(async f => {
    if (await cache.match(f)) return null;
    const r = await fetch(f, { cache: 'reload' });
    if (!r.ok) throw new Error('missing ' + f);
    // read it now: an unread response keeps its connection busy, and browsers only allow 6 per site
    return [f, new Response(await r.blob(), { headers: r.headers })];
  }));
  await Promise.all(fresh.filter(Boolean).map(([f, r]) => cache.put(f, r)));
  await cache.put('./', new Response(html, { headers: { 'Content-Type': 'text/html; charset=utf-8' } }));
  // remove files that neither this version nor the one it replaces uses
  const keep = new Set([...files, ...oldFiles].map(f => new URL(f, self.registration.scope).href));
  for (const k of await cache.keys()) {
    const u = new URL(k.url);
    if (APP_FILE.test(u.pathname) && u.search && !keep.has(u.href)) await cache.delete(k);
  }
}

async function networkFirst(req, url) {
  const cache = await caches.open(CACHE);
  try {
    const res = await withTimeout(fetch(req));
    if (res && res.ok) cache.put(url.pathname, res.clone());
    return res;
  } catch (err) {
    return (await cache.match(url.pathname)) || (await cache.match(req, { ignoreSearch: true })) || Response.error();
  }
}

async function cacheFirst(req) {
  const hit = await caches.match(req);
  if (hit) return hit;
  try {
    const res = await fetch(req);
    if (res && res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
    return res;
  } catch (err) {
    return Response.error();
  }
}
