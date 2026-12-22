"""Q41 · the Tools page and the fast launch: the featured card's three states (Start here, Carry on, Your go-to), the
converter in the card typing in place and remembering its direction and amount, how each tool was left coming back
only within half an hour, counting uses over 14 days, Most used, All tools never reordering, Log a purchase's tile
going to the Log card, Rate history's tile with Back to Tools, 'suki:tools' kept out of backups and read safely when
damaged, the launch screen going with no minimum, and the saved copy of the page opening at once on a slow network
(with the update arriving on the next launch)."""
import os, re, shutil, tempfile, time, threading, functools, datetime as dt
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from harness import ROOT, SEED, sample, ready, day, rate_route, series, series_route, SNAP_END, BROWSER

ALL = ['Convert', 'Quick Till', 'Log a purchase', 'Search prices', 'Spending', 'Rate history']
TOOLS = "JSON.parse(localStorage.getItem('suki:tools')||'null')"
NEW = series((dt.date.fromisoformat(SNAP_END) + dt.timedelta(days=1)).isoformat(), day(0))


def names(pg, sel):
    return [s.strip() for s in pg.locator(sel + ' .tn').evaluate_all("l=>l.map(e=>e.firstChild.textContent)")]


def label(pg):
    return pg.inner_text('.tools .hdr h2').strip().lower()


def seed_tools(pg, o):
    """Put a 'suki:tools' record in place and launch again (from Tools, which writes nothing on leaving)."""
    pg.evaluate("o=>{go('home');localStorage.setItem('suki:tools',JSON.stringify(o))}", o)
    pg.reload(); ready(pg)


def now_ms(pg):
    return pg.evaluate("Date.now()")


def run(b, t):
    ok = t.ok

    # ── 1 · Start here: a first launch, nothing used yet ─────────────────
    pg = t.page(b)
    ok(pg.inner_text('#app h1').strip().startswith('Tools') and pg.get_attribute('#app', 'data-screen') == 'SK-001', 'the first tab is Tools, still SK-001')
    ok(pg.inner_text('#dock [data-v=home]').strip() == 'Tools' and pg.inner_text('#barT').strip() in ('', 'Tools'), 'the tab reads Tools')
    ok(label(pg) == 'start here' and pg.inner_text('#topWhy') == 'Until you use a tool', 'with nothing used yet the featured card is Start here')
    ok(pg.get_attribute('#topCard', 'data-k') == 'convert' and pg.locator('#tconv-in').count() == 1, 'it holds Convert, with the converter itself')
    ok(pg.input_value('#tconv-in') == '100' and pg.inner_text('#tconv .tbox small >> nth=0') == 'Pounds' and pg.inner_text('#tconv-out') == '₱7,412.00',
       'a fresh install starts with £100 on top: ₱7,412.00')
    ok('£1 = ₱74.12' in pg.inner_text('#tconvLine'), 'with the rate under it')
    ok(pg.locator('.tgrid.most').count() == 0, 'no Most used until something is used')
    ok(names(pg, '.tgrid.all') == ALL, 'All tools: the six in their fixed order')
    ok(pg.locator('#rateCard').count() == 0, 'no rate card while the featured card is Convert')
    order = pg.evaluate("""(()=>{const y=s=>document.querySelector(s).getBoundingClientRect().top;
      return y('#topCard')<y('.tgrid.all')&&y('.tgrid.all')<y('#logwrap')&&y('#logwrap')<y('.sumcard')&&y('.sumcard')<y('.grp.tiled')})()""")
    ok(order, 'featured card, All tools, the Log card, the totals, then Recent')
    ok(pg.evaluate(TOOLS) is None, 'nothing is saved just by opening Suki')

    # ── 2 · The converter in the card ─────────────────────────────────────
    pg.fill('#tconv-in', '20')
    ok(pg.inner_text('#tconv-out') == '₱1,482.40', 'typing converts in place: £20 = ₱1,482.40')
    ok(pg.evaluate(TOOLS)['days'][day(0)].get('convert') == 1, 'and counts as using Convert once')
    pg.fill('#tconv-in', '25'); pg.fill('#tconv-in', '30')
    ok(pg.evaluate(TOOLS)['days'][day(0)].get('convert') == 1, 'typing more doesn’t count again')
    pg.click('#tconv [data-a=swapConv]')
    ok(pg.inner_text('#tconv .tbox small >> nth=0') == 'Pesos' and pg.evaluate("document.activeElement.id") == 'tconv-in', 'swap puts pesos on top, with the cursor in it')
    pg.fill('#tconv-in', '1000')
    ok(pg.inner_text('#tconv-out') == '£13.49', '₱1,000 = £13.49')
    ok(pg.evaluate(TOOLS)['conv'] == {'top': 'php', 'last': 'php', 'v': '1000'}, 'the direction and amount are kept on the device')
    pg.fill('#tconv-in', '123456789012')
    ok('xlong' in pg.get_attribute('#tconv', 'class') and pg.evaluate("(()=>{const o=document.getElementById('tconv-out');return o.scrollWidth<=o.clientWidth})()"),
       'a very long amount stacks the boxes, so the answer is never cut off')
    pg.fill('#tconv-in', '1000')
    pg.reload(); ready(pg)
    ok(pg.inner_text('#tconv .tbox small >> nth=0') == 'Pesos' and pg.input_value('#tconv-in') == '1000' and pg.inner_text('#tconv-out') == '£13.49',
       'closing and opening Suki keeps pesos on top and ₱1,000')
    ok(label(pg) == 'carry on' and pg.inner_text('#topWhy') == 'Used just now', 'and Convert is Carry on, used just now')
    pg.evaluate("go('convert')")
    ok(pg.evaluate("[...document.querySelectorAll('#convCard .cbox')].map(e=>e.dataset.c)") == ['php', 'gbp'] and pg.input_value('#conv-php') == '1000',
       'Convert itself opens the same way round, with the same amount')
    pg.context.close()

    # ── 3 · Carry on: the last tool, as it was left, for half an hour ────
    pg = t.page(b)
    pg.evaluate("go('till')"); pg.fill('#till-bill', '385'); pg.fill('#till-cash', '500')
    pg.evaluate("go('home')")
    ok(label(pg) == 'carry on' and pg.get_attribute('#topCard', 'data-k') == 'till', 'after the Till, Carry on shows Quick Till')
    ok(pg.inner_text('#topCard .tstate') == 'Bill ₱385 · paid ₱500 · change ₱115', 'with how it was left: bill, paid and change')
    ok(pg.locator('#rateCard').count() == 1, 'the rate card is back when the featured card isn’t Convert')
    ok(names(pg, '.tgrid.all') == ALL, 'All tools hasn’t moved')
    pg.click('#topCard .thead')
    ok(pg.evaluate("U.tab") == 'till' and pg.input_value('#till-bill') == '385' and pg.input_value('#till-cash') == '500', 'tapping it opens the Till as it was left')
    pg.evaluate("go('search')"); pg.fill('#q', 'jeepney'); pg.evaluate("go('home')")
    ok(pg.get_attribute('#topCard', 'data-k') == 'search' and pg.inner_text('#topCard .tstate') == '“jeepney”', 'Search: its last words')
    pg.evaluate("go('spending')"); pg.click('[data-a=range][data-v=week]'); pg.evaluate("go('home')")
    ok(pg.get_attribute('#topCard', 'data-k') == 'spending' and pg.inner_text('#topCard .tstate') == 'This week', 'Spending: its period')
    pg.evaluate("go('till')"); pg.reload(); ready(pg)
    ok(label(pg) == 'carry on' and pg.inner_text('#topCard .tstate') == 'Bill ₱385 · paid ₱500 · change ₱115', 'a relaunch within half an hour: still Carry on')
    pg.evaluate("go('till')")
    ok(pg.input_value('#till-bill') == '385', 'and the Till still holds the bill')
    pg.evaluate("go('home')")
    o = pg.evaluate(TOOLS); o['at'] = now_ms(pg) - 31 * 60000
    seed_tools(pg, o)
    ok(label(pg) == 'your go-to' and pg.inner_text('#topWhy') == 'Used most in the last 2 weeks', 'after 30 minutes it’s Your go-to')
    ok(pg.evaluate("U.till.bill") == '' and pg.evaluate("U.q") == '' and pg.evaluate("U.range") == 'all', 'and an old bill, search or period doesn’t come back')
    o['at'] = now_ms(pg) - 29 * 60000
    seed_tools(pg, o)
    ok(label(pg) == 'carry on' and pg.inner_text('#topWhy') == 'Used 29 min ago', 'at 29 minutes it’s still Carry on')
    pg.context.close()

    # ── Q42 · The times move on while Tools stays open, and Carry on ends ─
    pg = t.page(b)
    pg.evaluate("go('convert')"); pg.evaluate("go('home')")
    pg.evaluate("window.__card=document.getElementById('topCard');D.rate.cachedAt=new Date(Date.now()-7*6e4).toISOString();TOOLS_USE.at=Date.now()-4*6e4;tickRateAge()")
    ok(pg.inner_text('#tconvLine') == '£1 = ₱74.12 · Updated 7 min ago', 'the Convert card’s rate line moves on')
    ok(pg.inner_text('#topWhy') == 'Used 4 min ago' and pg.evaluate("__card===document.getElementById('topCard')"), 'and so does Carry on’s time, with no redraw')
    pg.evaluate("go('till')"); pg.evaluate("go('home')")
    # the Till's half hour passes while a box has the cursor, then with a sheet open, then with neither
    old = "(()=>{const a=Date.now()-31*6e4;TOOLS_USE.last='till';TOOLS_USE.at=a;document.getElementById('topCard').dataset.at=a;tickRateAge()})()"
    pg.focus('#home-item'); pg.evaluate(old)
    ok(label(pg) == 'carry on' and pg.inner_text('#topWhy') == 'Used 31 min ago', 'with the cursor in a box, Carry on stays past its half hour')
    pg.evaluate("document.activeElement.blur();TOOLS_USE.at=Date.now();openSheet('calendar')"); pg.evaluate(old)
    ok(label(pg) == 'carry on', 'and under an open sheet')
    pg.evaluate("closeSheet()"); pg.evaluate("tickRateAge()")
    ok(label(pg) == 'your go-to' and pg.inner_text('#topWhy') == 'Used most in the last 2 weeks', 'with neither, the page moves on to Your go-to')
    # using the Log card doesn't restart the time on another tool's card
    pg.evaluate("go('till')"); pg.evaluate("go('home')")
    pg.evaluate("document.getElementById('topCard').dataset.at=Date.now()-9*6e4;useTool('log');tickRateAge()")
    ok(pg.get_attribute('#topCard', 'data-k') == 'till' and pg.inner_text('#topWhy') == 'Used 9 min ago', 'using the Log card doesn’t restart the Till’s time')
    pg.context.close()

    # ── 4 · Counting over 14 days: Your go-to and Most used ──────────────
    pg = t.page(b)
    seed_tools(pg, {'v': 1, 'last': 'till', 'at': 1, 'days': {day(0): {'till': 2}, day(13): {'search': 5}, day(14): {'spending': 50}}})
    ok(pg.evaluate("toolCounts()") == {'convert': 0, 'till': 2, 'log': 0, 'search': 5, 'spending': 0, 'history': 0}, 'uses count for 14 days, today included; the 15th day back doesn’t')
    ok(label(pg) == 'your go-to' and pg.get_attribute('#topCard', 'data-k') == 'search', 'Your go-to: the tool used most (Search, 5)')
    ok(names(pg, '.tgrid.most') == ['Quick Till'], 'Most used: the next ones used, only those used')
    ok(pg.locator('.tgrid.most .tool small').count() == 1, 'as big tiles, with a line each')
    pg.evaluate("go('convert')"); pg.evaluate("go('home')")
    ok(day(14) not in pg.evaluate(TOOLS)['days'], 'a use prunes days older than 14')
    seed_tools(pg, {'v': 1, 'days': {day(0): {'convert': 1, 'till': 1, 'history': 1}, day(3): {'convert': 2, 'till': 2, 'search': 1, 'history': 1}}})
    ok(pg.get_attribute('#topCard', 'data-k') == 'convert' and names(pg, '.tgrid.most') == ['Quick Till', 'Rate history'],
       'counts add up across days; a tie goes to the fixed order (Convert 3, Till 3, Rate history 2, Search 1)')
    ok(names(pg, '.tgrid.all') == ALL, 'All tools never reorders')
    pg.click('.tgrid.most [data-v=till]')
    ok(pg.evaluate("U.tab") == 'till' and pg.evaluate(TOOLS)['days'][day(0)]['till'] == 2, 'a Most used tile opens its tool and counts it')
    pg.evaluate("go('home')"); pg.click('.tgrid.all [data-v=search]')
    ok(pg.evaluate("U.tab") == 'search', 'an All tools tile opens its tool')
    # a damaged record: the good parts are kept, nothing breaks
    seed_tools(pg, {'v': 1, 'last': 'nope', 'at': 'x', 'days': {'yesterday': {'till': 3}, day(0): {'till': 2, 'bad': 9, 'search': 'a'}}, 'state': [], 'conv': {'top': 'eur'}})
    ok(label(pg) == 'your go-to' and pg.get_attribute('#topCard', 'data-k') == 'till' and pg.evaluate("toolCounts().till") == 2 and pg.evaluate("U.conv.top") == 'gbp',
       'a damaged record keeps what it can (the Till, 2) and drops the rest')
    pg.evaluate("localStorage.setItem('suki:tools','{not json')"); pg.reload(); ready(pg)
    ok(label(pg) == 'start here', 'one that isn’t JSON at all starts afresh')
    ok('suki:tools' not in pg.evaluate("backupJSON(new Date())") and '"days"' not in pg.evaluate("backupJSON(new Date())"), 'none of it goes in a backup')
    pg.context.close()

    # ── 5 · Log a purchase: the tile goes to the Log card ─────────────────
    pg = t.page(b, h=700)
    pg.click('.tgrid.all [data-v=log]'); pg.wait_for_timeout(100)
    ok(pg.evaluate("document.activeElement.id") == 'home-item', 'Log a purchase puts the cursor in the Log card')
    top = pg.evaluate("document.getElementById('logwrap').previousElementSibling.getBoundingClientRect().top")
    ok(pg.evaluate("document.getElementById('bar').getBoundingClientRect().bottom") <= top < 200, 'with its heading just under the top bar')
    ok(pg.evaluate(TOOLS)['days'][day(0)] == {'log': 1} and pg.locator('#layer .sheet').count() == 0, 'counted once, and no sheet')
    pg.fill('#home-item', 'Halo-halo'); pg.fill('#home-price', '120')
    ok(pg.evaluate(TOOLS)['days'][day(0)] == {'log': 1}, 'typing in the card doesn’t count again')
    pg.evaluate("rerender()")
    ok(pg.get_attribute('#topCard', 'data-k') == 'log' and pg.inner_text('#topCard .tstate') == 'Halo-halo · ₱120 · draft', 'Carry on shows the half-typed purchase')
    pg.click('#topCard .thead'); pg.wait_for_timeout(100)
    ok(pg.evaluate("document.activeElement.id") == 'home-item', 'and opens the Log card')
    pg.evaluate("switchSide('smart')"); pg.evaluate("window.scrollTo(0,0)"); pg.click('.tgrid.all [data-v=log]'); pg.wait_for_timeout(100)
    ok(pg.evaluate("document.activeElement.id") == 'smartText', 'on Smart add, the cursor goes in its box')
    pg.context.close()

    # ── 6 · Rate history's tile: as left, and Back goes to Tools ─────────
    pg = t.page(b)
    series_route(pg.context, NEW)
    pg.evaluate("HV.range='6M'")
    pg.click('.tgrid.all [data-v=history]'); pg.wait_for_function("U.tab==='history'"); pg.wait_for_timeout(150)
    ok(pg.evaluate("HV.range") == '6M', 'Rate history’s tile opens it on the range it was left on')
    ok(pg.locator('#barL [aria-label="Back to Tools"]').count() == 1 and pg.evaluate("tabOf(U.tab)") == 'home', 'with Back to Tools, and the Tools tab lit')
    pg.click('#barL [aria-label="Back to Tools"]'); pg.wait_for_timeout(100)
    ok(pg.evaluate("U.tab") == 'home' and pg.get_attribute('#topCard', 'data-k') == 'history' and pg.inner_text('#topCard .tstate') == '6 months',
       'Back returns to Tools, with Rate history as Carry on')
    pg.evaluate("go('convert')"); pg.click('[data-a=openHistory]'); pg.wait_for_function("U.tab==='history'"); pg.wait_for_timeout(150)
    ok(pg.evaluate("HV.range") == 'Y' and pg.locator('#barL [aria-label="Back to Convert"]').count() == 1 and pg.evaluate("tabOf(U.tab)") == 'convert',
       'from Convert’s door it still opens on A year, with Back to Convert')
    pg.context.close()

    # ── 7 · The launch screen goes with no minimum ────────────────────────
    marks = """window.__m={};new MutationObserver(()=>{const a=document.getElementById('app'),s=document.getElementById('splash');
      if(s)__m.seen=1;if(a&&a.firstChild&&!__m.drawn)__m.drawn=performance.now();if(s&&s.classList.contains('out')&&!__m.out)__m.out=performance.now();
      if(__m.seen&&!s&&!__m.gone)__m.gone=performance.now()}).observe(document,{subtree:true,childList:true,attributes:true});
      try{localStorage.removeItem('suki:motion')}catch(e){}"""
    pg = t.page(b, init=marks)
    pg.wait_for_function("window.__m&&__m.gone")
    m = pg.evaluate("__m")
    ok(m['out'] - m['drawn'] < 100, f"with the data in, the launch screen starts going as soon as Tools is drawn ({m['out'] - m['drawn']:.0f} ms)")
    ok(150 <= m['gone'] - m['out'] < 600, f"and fades over about 200 ms ({m['gone'] - m['out']:.0f} ms; 0.42 s after at least 0.6 s before)")
    ok(pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--dur-fade').trim()") == '200ms' and pg.evaluate("BOOT.CAP") == 250 and pg.evaluate("BOOT.MIN") is None,
       'the fade is --dur-fade, the cap is 0.25 s (Q44; 2.5 s before), and there’s no minimum')
    pg.context.close()

    # ── 8 · The saved copy opens at once on a slow network; updates come next launch ─
    launch(b, t)


class Slow(SimpleHTTPRequestHandler):
    delay = 0
    pages = []

    def log_message(self, *a):
        pass

    def do_GET(self):
        path = self.path.split('?')[0]
        if path in ('/', '/index.html'):
            Slow.pages.append(time.time())
            if Slow.delay:
                time.sleep(Slow.delay)
        return super().do_GET()


def launch(b, t):
    ok = t.ok
    tmp = tempfile.mkdtemp()
    for f in ['index.html', 'sw.js', 'manifest.json', 'icon.svg', 'icon-512.png', 'apple-touch-icon.png', 'js', 'css']:
        src = os.path.join(ROOT, f)
        (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, os.path.join(tmp, f))
    srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Slow, directory=tmp))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = 'http://127.0.0.1:%d/' % srv.server_address[1]
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, timezone_id='Europe/London', locale='en-GB', service_workers='allow')
    rate_route(ctx)
    ctx.add_init_script("try{localStorage.setItem('suki:motion','0');localStorage.setItem('suki:onboard',JSON.stringify({welcome:true,tips:false,seen:{}}))}catch(e){}")
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(base); ready(pg)
    pg.evaluate(SEED, sample()); pg.reload(); ready(pg)
    try:
        pg.wait_for_function("navigator.serviceWorker.controller!==null", timeout=15000)
    except Exception:
        pg.reload(); ready(pg)
        pg.wait_for_function("navigator.serviceWorker.controller!==null", timeout=15000)
    pg.wait_for_timeout(800)  # the saved copy finishes saving

    Slow.delay, Slow.pages = 4, []
    t0 = time.time()
    pg.reload(wait_until='commit')
    pg.wait_for_function("!document.getElementById('splash')&&typeof U!=='undefined'&&/^Tools/.test((document.querySelector('#app h1')||{}).textContent||'')", timeout=15000)
    took = time.time() - t0
    limit = 1.0 if BROWSER == 'chromium' else 2.5
    ok(took < limit, f'with the page held back 4 s, the saved copy shows Tools in {took:.2f} s (under {limit:g} s)')
    ok(len(Slow.pages) >= 1, 'while the newest page is still fetched in the background')
    pg.wait_for_timeout(4500)  # let that background fetch finish
    Slow.delay = 0

    # publish "a new version": this launch still opens the saved copy, and saves the new one for the next
    app = os.path.join(tmp, 'index.html')
    html = open(app, encoding='utf-8').read()
    open(app, 'w', encoding='utf-8').write(re.sub(r"APP_VERSION='[\d.]+'", "APP_VERSION='99.0.0'", html).replace('?v=', '?v=99-'))
    pg.reload(); ready(pg)
    ok(pg.evaluate("APP_VERSION") != '99.0.0', 'a new version doesn’t hold up the launch: the saved copy opens')
    for _ in range(40):
        if pg.evaluate("caches.open('suki-v8').then(c=>c.match('./')).then(r=>r?r.text():'').then(t=>t.includes(\"APP_VERSION='99.0.0'\"))"):
            break
        pg.wait_for_timeout(250)
    pg.reload(); ready(pg)
    ok(pg.evaluate("APP_VERSION") == '99.0.0' and '₱3,206.50' in pg.inner_text('#app'), 'and the next launch opens the new version, with the data')
    ok(not errs, 'no errors' + (': ' + '; '.join(errs[:3]) if errs else ''))
    ctx.close()
    srv.shutdown(); srv.server_close()
    shutil.rmtree(tmp, ignore_errors=True)
