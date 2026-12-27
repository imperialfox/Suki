"""Q50 · the Mac and iPad pages and the plain sidebar: Recent under Search (new on top, one already listed stays put,
five at most, folding, surviving a reload, cleared by Erase all data, never in a backup, damaged records read safely),
Rate history under Convert, the six tool widgets with the four cards lined up, the Till's change staying put while the
drawer opens, Search and Spending scrolling in two columns that keep their place, a picked purchase and Esc back,
Convert's month of rates, all of it by keyboard, readable words on the widgets, narrow and short windows, and an
iPhone keeping its own pages."""
import json
from harness import sample, day, ready, BAD_TEXT

MAC, IPAD, SIDE = (1440, 900), (820, 1180), (1180, 820)
RECENTS = "JSON.parse(localStorage.getItem('suki:recents')||'null')"
LIST = "[...document.querySelectorAll('#side [data-a=openRecent]')].map(e=>e.dataset.k)"
TOPS = "q=>[...document.querySelectorAll(q)].map(e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom].map(Math.round)})"
# white on each widget, behind its words: the least contrast of its colour from the middle down
CONTRAST = """()=>{const c=document.createElement('canvas').getContext('2d',{willReadFrequently:true});c.canvas.width=c.canvas.height=1;
 const lum=s=>{c.fillStyle=s;c.fillRect(0,0,1,1);const f=v=>(v/=255)<=.03928?v/12.92:((v+.055)/1.055)**2.4;const d=c.getImageData(0,0,1,1).data;return .2126*f(d[0])+.7152*f(d[1])+.0722*f(d[2])};
 return [...document.querySelectorAll('.widget')].map(e=>{const p=document.createElement('i');p.style.color='color-mix(in srgb,var(--hi),var(--lo) 40%)';e.append(p);const v=1.05/(lum(getComputedStyle(p).color)+.05);p.remove();return +v.toFixed(2)})}"""


def many(n=40):
    d = sample()
    d['purchases'] = [{'id': f'p{i}', 'item': f'Lunch {i}', 'price': 100 + i, 'date': day(i // 3), 'category': 'Food & drink', 'location': 'Cubao'} for i in range(n)]
    return d


def run(b, t):
    ok = t.ok

    # ── 1 · Recent in the sidebar ─────────────────────────────────────────
    pg = t.page(b, *MAC, ua=None)
    ids = pg.evaluate("CATALOG.slice(0,7).map(x=>x.id)")
    ok(pg.locator('#side [data-a=foldRecent]').count() == 0 and pg.evaluate(RECENTS) is None, 'nothing looked up yet: no Recent heading, nothing saved')
    ok(pg.locator('#side.glass').count() == 0 and pg.evaluate("(()=>{const r=side.getBoundingClientRect();return r.top===0&&r.left===0&&r.bottom===innerHeight})()"), 'the sidebar is flat and full height, no glass')
    pg.evaluate("go('search')")
    ok('Pick an item' in pg.inner_text('.pane') or 'price notes' in pg.inner_text('.pane').lower(), 'Search with nothing looked up shows the price notes, or how to start')
    for i in ids[:3]: pg.evaluate("k=>{const b=document.createElement('button');b.dataset.k=k;ACT.openItem(b)}", i)
    ok(pg.evaluate(LIST) == ids[2::-1], 'three looked up are listed, the newest on top')
    pg.click(f'#side [data-k="{ids[0]}"]')
    ok(pg.evaluate(LIST) == ids[2::-1] and pg.evaluate("U.item") == ids[0], 'one already listed opens and stays where it is')
    ok(pg.get_attribute(f'#side [data-k="{ids[0]}"]', 'aria-current') == 'page', 'its row is the one marked')
    for i in ids[3:7]: pg.evaluate("k=>{const b=document.createElement('button');b.dataset.k=k;ACT.openItem(b)}", i)
    ok(pg.evaluate(LIST) == ids[6:1:-1], 'five at most: the oldest go')
    pg.click('#side [data-a=foldRecent]')
    ok(pg.locator('#side [data-a=openRecent]').count() == 0 and pg.get_attribute('#side [data-a=foldRecent]', 'aria-expanded') == 'false', 'the heading folds it away')
    ok(pg.evaluate("document.activeElement.dataset.a") == 'foldRecent', 'and the keyboard stays on the heading')
    pg.reload(); ready(pg)
    ok(pg.locator('#side [data-a=foldRecent]').count() == 1 and pg.locator('#side [data-a=openRecent]').count() == 0, 'it’s still folded after a reload')
    pg.keyboard.press('Tab'); pg.focus('#side [data-a=foldRecent]'); pg.keyboard.press('Enter')
    ok(pg.evaluate(LIST) == ids[6:1:-1], 'Enter opens it again, with the same five')
    pg.focus('#side [data-a=openRecent] >> nth=1'); pg.keyboard.press('Enter')
    ok(pg.evaluate("U.tab+U.item") == 'search' + ids[5], 'Enter on a row opens that price')
    pg.evaluate("go('home');U.item=null;go('search')")
    ok(pg.evaluate("U.item") == ids[5], 'Search opens on the last one looked up')
    pg.focus('#side [data-a=sideHistory]'); pg.keyboard.press('Enter')
    ok(pg.evaluate("U.tab") == 'history' and pg.get_attribute('#side [data-a=sideHistory]', 'aria-current') == 'page' and pg.locator('#barL button').count() == 0,
       'Rate history opens from under Convert, marked, with no Back beside the sidebar')
    names = pg.evaluate("[...document.querySelectorAll('#side button')].map(e=>(e.getAttribute('aria-label')||e.innerText).trim())")
    ok(all(names), f'every sidebar row has a name to read aloud ({names})')
    ok('recents' not in pg.evaluate("backupJSON(new Date()).toString()"), 'Recent isn’t in a backup')
    pg.evaluate("ACT.eraseYes(document.createElement('button'))"); pg.wait_for_function("!localStorage.getItem('suki:recents')")
    pg.reload(); ready(pg)
    ok(pg.locator('#side [data-a=foldRecent]').count() == 0, 'Erase all data clears it')
    pg.context.close()
    for bad in ('{"v":1,"items":[7,null,"no-such","bigas","bigas"],"last":"gone","fold":"yes"}', '[1]', '{oops'):
        pg = t.page(b, *MAC, ua=None, init=f"localStorage.setItem('suki:recents',{json.dumps(bad)})")
        ok(pg.evaluate(LIST) == (['bigas'] if 'bigas' in bad else []), f'a damaged record is read safely ({bad[:14]}…)')
        pg.context.close()

    # ── 2 · Tools: six widgets, then four cards in line ───────────────────
    for name, size in (('Mac', MAC), ('iPad', IPAD), ('iPad on its side', SIDE)):
        for sc in ('light', 'dark'):
            pg = t.page(b, *size, sc, ua=None)
            w, c = pg.evaluate(TOPS, '.widget'), pg.evaluate(TOPS, '.dash > section')
            tag = f'{name} {sc}'
            ok(len(w) == 6 and len({(x[1], x[3]) for x in w}) == 1 and len({x[2] - x[0] for x in w}) <= 2, f'{tag}: six widgets in one row, all one size')
            gap = c[1][0] - c[0][2]
            ok(gap == (20 if name == 'iPad' else 24) and c[0][0] == c[2][0] == w[0][0] and c[1][2] == c[3][2] == w[5][2] and abs((c[0][2] - c[0][0]) - (c[1][2] - c[1][0])) <= 1,
               f'{tag}: two equal columns {gap} apart, in line with the widgets')
            cards = pg.evaluate(TOPS, '.dash > section > :last-child')
            ok(abs(cards[0][3] - cards[1][3]) <= 1 and abs(cards[0][1] - cards[1][1]) <= 1, f'{tag}: the top card and Today share their height')
            r = pg.evaluate(CONTRAST)
            ok(min(r) >= 3, f'{tag}: white reads on every widget, 3 to 1 or more ({r})')
            ok(pg.evaluate("[...document.querySelectorAll('.widget .tn')].every(e=>e.scrollWidth<=e.parentElement.clientWidth&&e.getBoundingClientRect().right<=e.parentElement.getBoundingClientRect().right)"), f'{tag}: each name fits its widget')
            ok(pg.locator('#barR [data-v=settings]').count() == (1 if name == 'iPad' else 0) and pg.locator('.tgrid').count() == 0, f'{tag}: no second gear beside the sidebar, no Most used or All tools')
            if sc == 'light':
                for i, want in enumerate(['convert', 'till', 'home', 'search', 'spending', 'history']):
                    pg.evaluate("go('home')"); pg.focus(f'.widget >> nth={i}'); pg.keyboard.press('Enter'); pg.wait_for_timeout(60)
                    ok(pg.evaluate("U.tab") == want, f'{tag}: Enter on widget {i + 1} goes to {want}')
                pg.evaluate("go('home')")
                ok(pg.evaluate("topBeside().k") != 'log', f'{tag}: the top card is never Log a purchase')
            pg.context.close()

    # ── 3 · Till: the drawer opens and the change stays put ───────────────
    for name, size in (('Mac', MAC), ('iPad', IPAD)):
        pg = t.page(b, *size, ua=None)
        pg.evaluate("go('till')"); pg.fill('#till-bill', '347'); pg.click('.dn.n500'); pg.wait_for_timeout(100)
        RIGHT = "['tillEb','tillFig','cashRow','tillSmall','tillLog'].map(i=>{const e=document.getElementById(i),r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height,getComputedStyle(e).opacity].join()})"
        before = pg.evaluate(RIGHT)
        moved = pg.evaluate(f"[.3,.7,1].filter(p=>{{drawerSet(p*400);return {RIGHT}.join('|')!=={json.dumps('|'.join(before))}}})")
        ok(moved == [], f'{name}: opening the drawer moves nothing on the right ({moved})')
        l, r = pg.evaluate(TOPS, '.till2 > .card')
        ok(l[1] == r[1] and l[3] == r[3] and l[2] < r[0], f'{name}: what you hand over on the left, the change on the right')
        pg.evaluate("drawerSet(0)"); pg.context.close()

    # ── 4 · Search and Spending: two columns that scroll themselves ───────
    pg = t.page(b, *MAC, ua=None, data=many())
    for tab in ('search', 'spending'):
        pg.evaluate("t=>go(t)", tab)
        ok(pg.evaluate("document.documentElement.scrollHeight<=innerHeight") and pg.evaluate("(()=>{const e=document.querySelector('.pfill .sl');return e.scrollHeight>e.clientHeight})()"),
           f'{tab}: the page stays still and the list scrolls')
    pg.evaluate("document.querySelector('.sl').scrollTop=500")
    at = pg.evaluate("document.querySelector('.sl').scrollTop")
    k = pg.evaluate("[...document.querySelectorAll('#spendList .row')].find(e=>{const r=e.getBoundingClientRect();return r.top>400&&r.bottom<innerHeight}).dataset.k")
    pg.click(f'#spendList .row[data-k="{k}"]')
    ok(pg.evaluate("document.querySelector('.sl').scrollTop") == at and pg.locator('.pback').is_visible() and not pg.locator('#spendOver').is_visible(),
       'a picked purchase takes the right side and the list keeps its place')
    pg.keyboard.press('Escape')
    ok(pg.evaluate("U.sel") is None and pg.locator('#chart').is_visible() and pg.evaluate("document.querySelector('.sl').scrollTop") == at, 'Esc brings back the chart and categories, the list still in place')
    pg.click(f'#spendList .row[data-k="{k}"]'); pg.click('.pback')
    ok(pg.locator('#chart').is_visible(), 'and so does Chart and categories')
    tot = pg.inner_text('#spendTop .tot')
    pg.click('#app .stop .pk-seg button >> nth=0'); pg.wait_for_timeout(100)
    ok(pg.inner_text('#spendTop .tot') != tot and pg.evaluate("document.querySelector('.sl').scrollTop") == 0, 'another period changes the total across the top and starts the list again')
    pg.context.close()

    # ── 5 · Convert: a month of rates ─────────────────────────────────────
    pg = t.page(b, *MAC, ua=None)
    pg.evaluate("go('convert')"); pg.wait_for_function("!!document.querySelector('#rateMini polyline')")
    l, r = pg.evaluate(TOPS, '.conv2 > *')
    ok(l[1] == r[1] and l[2] < r[0] and pg.locator('.conv2 #refreshRate').count() == 1, 'the converter on the left; the rate, Refresh and its month on the right')
    pg.focus('.rbd'); pg.keyboard.press('Enter')
    ok(pg.evaluate("U.tab") == 'history', 'the month’s chart opens Rate history')
    pg.context.close()

    # ── 6 · Narrow and short windows, nothing logged, no rate ─────────────
    for w in (700, 744, 820, 1100, 1180, 1320, 1440):
        for css, font in (('', 'the usual font'), ('.widget{letter-spacing:.14em}', 'a wider font')):
            pg = t.page(b, w, 1000, ua=None)
            pg.add_style_tag(content=css or 'x{}')
            bad = pg.evaluate("[...document.querySelectorAll('.widget .tn')].filter(e=>{const a=e.getBoundingClientRect(),r=e.parentElement.getBoundingClientRect();return e.scrollWidth>e.clientWidth||a.right>r.right-4||a.bottom>r.bottom}).map(e=>e.textContent)")
            ok(not bad, f'{w} wide, {font}: every name fits its widget ({bad})')
            pg.context.close()
    for (w, h), data, fail in (((700, 1000), 'sample', False), ((1100, 700), 'sample', False), ((1100, 520), many(), False), ((820, 1180), None, True), ((1440, 900), None, True)):
        pg = t.page(b, w, h, ua=None, data=data, rate_fail=fail)
        bad = []
        for tab in ('home', 'till', 'search', 'spending', 'convert', 'history', 'settings', 'help'):
            pg.evaluate("t=>go(t)", tab); pg.wait_for_timeout(60)
            if pg.evaluate("document.documentElement.scrollWidth>innerWidth"): bad.append(tab + ' scrolls sideways')
            if pg.evaluate(BAD_TEXT): bad.append(tab + ': ' + pg.evaluate(BAD_TEXT))
        ok(not bad, f'{w}×{h}{" with nothing logged and no rate" if fail else ""}: every page fits ({bad})')
        pg.context.close()

    # ── 7 · iPhone keeps its own pages ────────────────────────────────────
    for w, h in ((390, 844), (852, 393)):
        pg = t.page(b, w, h, touch=True)
        got = pg.evaluate("[document.querySelectorAll('.widget,.today,.quietline').length,document.querySelectorAll('.tgrid.all').length]")
        pg.evaluate("go('search')"); pg.click('[data-a=openItem]'); pg.wait_for_timeout(100)
        ok(got == [0, 1] and pg.locator('.pfill').count() == 0 and pg.evaluate("side.hidden") and pg.evaluate(RECENTS) is None, f'iPhone {w}×{h}: its tiles and pages as before, and nothing saved for Recent')
        pg.context.close()

    ok(not t.errors, f'no errors ({t.errors[:3]})')
