"""Offline: after one visit online, Suki opens and works with no connection, and an update arrives with
pull to refresh (then works offline too). Runs on a copy of the app, so it can pretend to publish a new version."""
import os, re, shutil, tempfile
from harness import ROOT, SEED, sample, ready, url, offline, online, rate_route

COPY = ['index.html', 'sw.js', 'manifest.json', 'icon.svg', 'icon-512.png', 'apple-touch-icon.png', 'img', 'js', 'css']


# the versions whose js files are in the saved copy, and what a page asking for an old address gets
KEPT = """async()=>{const c=await caches.open('suki-v8');
  return [...new Set((await c.keys()).map(k=>new URL(k.url)).filter(u=>u.pathname.endsWith('/js/helpers.js')).map(u=>u.search.slice(3)))].sort()}"""


def publish(app, v):
    html = open(app, encoding='utf-8').read()
    html = re.sub(r"APP_VERSION='[\d.]+'", f"APP_VERSION='{v}'", html)
    open(app, 'w', encoding='utf-8').write(re.sub(r'\?v=[^"\s]+"', f'?v={v}"', html))
    js = os.path.join(os.path.dirname(app), 'js', 'helpers.js')
    src = re.sub(r'\nwindow\.__file=.*', '', open(js, encoding='utf-8').read())
    open(js, 'w', encoding='utf-8').write(src.rstrip('\n') + f"\nwindow.__file='{v}';\n")


def race(pg, app, ok):
    """Q43: a page opens on the saved copy while a newer version is saved behind it. Whatever the old page still has to
    load must come from the old version: before, its files were deleted, so the server's new ones came back under the
    old addresses. The save after that clears them."""
    saved = """async v=>{for(let i=0;i<80;i++){const r=await (await caches.open('suki-v8')).match('./');
      if(r&&(await r.text()).includes("APP_VERSION='"+v+"'"))break;await new Promise(d=>setTimeout(d,100))}await new Promise(d=>setTimeout(d,500))}"""
    publish(app, '100.0.0')
    pg.evaluate("fetch('./',{cache:'no-store'}).then(r=>r.text())"); pg.evaluate(saved, '100.0.0')
    pg.reload(); ready(pg)
    ok(pg.evaluate("APP_VERSION+' '+window.__file") == '100.0.0 100.0.0', 'the next version opens with its own files')
    publish(app, '101.0.0')
    pg.reload(); ready(pg); pg.evaluate(saved, '101.0.0')  # opens 100 and saves 101 behind it
    kept = pg.evaluate(KEPT)
    ok(pg.evaluate("APP_VERSION") == '100.0.0' and kept == ['100.0.0', '101.0.0'], f'a newer version saved while the old one is open keeps the old one’s files too ({kept})')
    got = pg.evaluate("fetch('js/helpers.js?v=100.0.0').then(r=>r.text()).then(s=>(s.match(/__file='([^']+)'/)||[])[1])")
    ok(got == '100.0.0', f'so the old page still gets its own file, never the new one under the old address ({got})')
    pg.reload(); ready(pg); pg.wait_for_timeout(1000)
    kept = pg.evaluate(KEPT)
    ok(pg.evaluate("APP_VERSION+' '+window.__file") == '101.0.0 101.0.0' and kept == ['101.0.0'], f'and the next save clears the old ones ({kept})')


def run(b, t):
    ok = t.ok
    tmp = tempfile.mkdtemp()
    for f in COPY:
        src = os.path.join(ROOT, f)
        (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, os.path.join(tmp, f))
    app = os.path.join(tmp, 'index.html')
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, timezone_id='Europe/London', locale='en-GB', service_workers='allow')
    rate_route(ctx)
    ctx.add_init_script("try{localStorage.setItem('suki:motion','0')}catch(e){}")
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(url(app)); ready(pg)
    pg.evaluate(SEED, sample()); pg.reload(); ready(pg)
    # the helper takes control once it's ready; on a busy machine (two processors here, WebKit on GitHub) that can be
    # after the page's last load, so the page loads once more, as a phone would next time (Q32, Known test issues)
    try: pg.wait_for_function("navigator.serviceWorker.controller!==null", timeout=15000)
    except Exception:
        pg.evaluate("navigator.serviceWorker.ready.then(()=>1)"); pg.reload(); ready(pg)
        pg.wait_for_function("navigator.serviceWorker.controller!==null", timeout=15000)
    pg.wait_for_timeout(800)  # let the offline copy finish saving
    ok('Ready' in pg.evaluate("SW_STATE"), 'Settings says it works offline')

    # Q47: an update to the helper leaves other apps' saved copies on the same site alone, and clears Suki's own old ones
    pg.evaluate("Promise.all(['lastlayer-v1','suki-shell-v7'].map(n=>caches.open(n))).then(()=>1)")
    with open(os.path.join(tmp, 'sw.js'), 'a', encoding='utf-8') as f: f.write('\n// newer\n')
    pg.evaluate("navigator.serviceWorker.ready.then(r=>r.update()).then(()=>1)")
    for _ in range(60):  # asked now and then: asking every frame holds up the helper's own use of the caches
        left = pg.evaluate("caches.keys()")
        if 'suki-shell-v7' not in left: break
        pg.wait_for_timeout(250)
    ok('lastlayer-v1' in left and 'suki-v8' in left and 'suki-shell-v7' not in left, f'an update clears only Suki’s own old copies ({left})')

    offline(app)
    pg.reload(); ready(pg)
    ok('₱3,206.50' in pg.inner_text('#app'), 'with no connection, Suki still opens with your data')
    pg.fill('#home-item', 'Buko juice'); pg.fill('#home-price', '40'); pg.click('form[data-form=home] .cta'); pg.wait_for_timeout(200)
    ok(pg.evaluate("D.purchases[0].item") == 'Buko juice', 'and you can log a purchase offline')
    pg.evaluate("go('search')"); pg.fill('#q', 'bigas'); pg.wait_for_timeout(100)
    ok('₱49.08' in pg.inner_text('#results'), 'official prices work offline')
    # Rate history's snapshot comes from the service worker's saved copy, like every other file (Q23)
    pg.evaluate("go('convert')"); pg.click('[data-a=openHistory]'); pg.wait_for_function("U.tab==='history'&&!!document.querySelector('#hsvg .hline')")
    ok(pg.locator('#hsvg .hline').count() == 1 and pg.evaluate("histSeries()[0].d") == '2016-01-04' and pg.locator('#hNews .evrow').count() >= 1,
       'Rate history works with no connection, from the snapshot and news notes the service worker saved')
    pg.evaluate("go('home')")

    # so do the till's pictures (Q49)
    pg.evaluate("go('till')")
    pg.wait_for_function("document.documentElement.classList.contains('till-art')", timeout=10000)
    ok(pg.evaluate("ART.notes.naturalWidth>0&&ART.coins.naturalWidth>0"), 'the till’s notes and coins show with no connection')
    pg.evaluate("go('home')")

    # publish "a new version" and pull to refresh
    online(app)
    html = open(app, encoding='utf-8').read()
    html = re.sub(r"APP_VERSION='[\d.]+'", "APP_VERSION='99.0.0'", html).replace('?v=', '?v=99-')
    open(app, 'w', encoding='utf-8').write(html)
    pg.evaluate("go('home')")
    r = pg.evaluate("refreshApp()")
    ok(r == 'reload', 'pull to refresh finds the new version')
    pg.wait_for_timeout(1500); ready(pg)
    ok(pg.evaluate("APP_VERSION") == '99.0.0', 'and loads it')
    pg.wait_for_timeout(1000)
    race(pg, app, ok)
    offline(app)
    pg.reload(); ready(pg)
    ok(pg.evaluate("APP_VERSION") == '101.0.0' and 'Buko juice' in pg.inner_text('#app'), 'the new version works offline too, with your data')
    ok(not errs, 'no errors' + (': ' + '; '.join(errs[:3]) if errs else ''))
    online(app)
    ctx.close()
    shutil.rmtree(tmp, ignore_errors=True)
