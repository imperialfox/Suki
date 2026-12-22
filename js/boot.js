/* Suki · boot.js
   Starts the app: loads saved data behind the launch screen, draws Tools, then lets the launch screen go.
   Always the last file.
   Plain script (not a module): files share one global scope and load in the order listed in index.html. */

// Q41 (S2): the launch screen goes as soon as the data is in, with no minimum time, and fades over --dur-fade
// (200 ms). It never stays longer than CAP (0.25 s since Q44, 2.5 s before): Tools then shows with the converter
// working on the rate kept in 'suki:rateSeen', and says your purchases are still loading.
// What needs to know what's saved before it can decide (the welcome, and fetching a rate when there's no copy of one)
// waits for the data, but no longer than KNOW.
const BOOT = { t0: performance.now(), CAP: 250, KNOW: 2500 };
async function boot() {
  SCR.mark($('splash'), 'overlay:launch');
  layout();
  D.rate = rateSeen();
  F.home = loadDraft();
  loadSmart();
  restoreTools(); // Convert's direction and amount, and how the tools were left if within Carry on's half hour (Q41)
  if (F.home.item || F.home.price || F.home.notes || F.home.location) U.more = !!(F.home.location || F.home.notes || F.home.venue);
  // load, but never keep the launch screen up longer than CAP. Saves wait for the data either way (Q31)
  const loading = loadData().catch(() => {}),
    within = (ms) => Promise.race([loading, new Promise((r) => setTimeout(r, ms))]),
    known = within(BOOT.KNOW);
  await within(BOOT.CAP);
  convFrom(U.conv.last === 'php' ? 'php' : 'gbp');
  render();
  // still loading: Tools says so, and the open tab redraws when the data lands (Q31). Purchases still marked
  // "estimated" are only known then, so their rates are looked up then too
  if (!READY)
    loading.then(() => {
      dataLanded();
      fixRates();
    });
  const welcome = () => (READY || obWelcomed() ? onboardStart() : known.then(welcomeWhenFree));
  const s = $('splash'),
    k = MOTION.speed();
  if (!s) welcome();
  else if (k === 0) {
    s.remove();
    welcome();
  } else {
    s.classList.add('out');
    setTimeout(() => s.remove(), ((MOTION.reduced() ? 100 : 200) + 20) * k);
    // the welcome sheet rises as the launch screen fades (Q07)
    setTimeout(welcome, (MOTION.reduced() ? 100 : 150) * k);
  }
  // with no copy of the rate yet, the saved one may still be on its way: a fetched rate is checked against it (Q34)
  if (READY || D.rate) autoRate();
  else known.then(autoRate);
  if (READY) fixRates();
  checkStorage();
  registerSW();
}

// a sheet is open, or a box has the cursor: not the moment for a redraw or the welcome
function inUse() {
  const ae = document.activeElement;
  return !!(U.sheet || (ae && ae.matches && ae.matches('input,textarea,select')));
}
function welcomeWhenFree() {
  if (inUse()) return setTimeout(welcomeWhenFree, 300);
  onboardStart();
}
// the data has landed after the launch screen went, or another window saved: redraw, but not under an open sheet or a
// box being typed in, where it waits (saving from either redraws anyway). On Tools the totals, Recent and the
// converter's answer don't wait for the box (Q44). If loading failed, Tools keeps its loading line (Q31)
function dataLanded() {
  if (!READY) return;
  convFrom(U.conv.last || 'gbp');
  if (!inUse()) return rerender();
  if (!U.sheet) landHome();
  landWhenFree();
}
function landWhenFree() {
  if (inUse()) return setTimeout(landWhenFree, 300);
  rerender();
}

/* ===== Settings › About details ===== */
function checkStorage() {
  if (!(navigator.storage && navigator.storage.estimate)) return (STORAGE_USED = 'Not shown by this browser');
  navigator.storage
    .estimate()
    .then((i) => {
      const u = i.usage || 0;
      STORAGE_USED = u < 1048576 ? Math.max(1, Math.round(u / 1024)) + ' KB' : (u / 1048576).toFixed(1) + ' MB';
    })
    .catch(() => (STORAGE_USED = 'Not shown by this browser'))
    .then(() => {
      const e = $('storageUsed');
      if (e) e.textContent = STORAGE_USED;
    });
}
function registerSW() {
  const show = (t) => {
    SW_STATE = t;
    const e = $('swStatus');
    if (e) e.textContent = t;
  };
  const local = location.hostname === 'localhost' || location.hostname === '127.0.0.1';
  if (!('serviceWorker' in navigator) || !(location.protocol === 'https:' || local)) return show('Not available here');
  navigator.serviceWorker
    .register('sw.js')
    .then((reg) => {
      show(navigator.serviceWorker.controller || reg.active ? 'Ready' : 'Getting ready…');
      navigator.serviceWorker.ready.then(() => show('Ready'));
    })
    .catch(() => show('Not available right now'));
}
boot();
