"""Quick Till: the drawer's contents and fullness (Q20), and its paper and coins (Q49). Each compartment labelled; a
fullness gauge, not a count: only the cash handed over decides it, coins first, then 50s and 100s, then 500s, then
1000s, full at ₱20,000; overloaded from ₱50,000 (loose notes, mounded coins, one rolled out), the ends of notes showing
under the shut cash box (and on an iPhone on its side) and VoiceOver saying "Till overloaded. Check the amount."; with
the drawer fully open each note lands in its own slot and the ₱20 in its cup (Fly and Slot), the compartment giving the
nod. The notes and coins are drawn on a canvas each: they move with the drawer and settle, the loop stops when they
have, nothing is drawn while it's shut, and none of it lays the page out again; Reduce Motion keeps them still; a slow
device drops their frames first; without the pictures they're plain. The note buttons don't stretch on iPad. Nothing
sideways; nothing saved. Screenshots empty, half, full and overloaded, light and dark, at 375 and 402 px, and iPad."""
# Q32: skipped in WebKit (MAINTAINING › Tests › Skipped in WebKit)
WEBKIT_SKIP = "WebKit on GitHub's machines draws the till at about 3 frames a second while the drawer moves (software drawing, no graphics chip), so its springs can't settle or be timed; Chromium runs this file"


from harness import BAD_TEXT

ON = "localStorage.setItem('suki:motion','1')"
REDUCE = "localStorage.setItem('suki:reduceMotion','on')"
SLOW = "localStorage.setItem('suki:motion','4')"
# what's drawn: notes in each slot, coins in each cup (the rolled one counts)
COUNTS = "(()=>{paperSync();return [stacks.map(s=>s.notes.length),cups.map(c=>c.n)]})()"
ALL = "(()=>{paperSync();return stacks.reduce((n,s)=>n+s.notes.length,0)+cups.reduce((n,c)=>n+c.n,0)})()"
# how much of each compartment's canvas is painted
INK = """(()=>[...document.querySelectorAll('#tillTray canvas')].map(c=>{const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i]>200)n++;return n}))()"""
MOVING = "Math.max(0,...stacks.flatMap(s=>s.notes.flatMap(p=>[...p.e].map(Math.abs))))"
ART_IN = "document.documentElement.classList.contains('till-art')"
PEEK = "$('tillPeek').classList.contains('on')"
SAYS = "$('tillOver').textContent"
SETTLED = "!DR.raf && !DR.drag && !DR.fade"
NO_SIDEWAYS = "document.scrollingElement.scrollWidth<=innerWidth"


def settle(pg):
    pg.wait_for_function(SETTLED, timeout=5000)
    pg.wait_for_timeout(30)


def cash(pg, v):
    pg.fill('#till-cash', v)
    pg.evaluate("document.activeElement.blur()")
    pg.wait_for_timeout(40)


def till(pg, v='1000'):
    pg.evaluate("go('till')")
    pg.fill('#till-bill', '789.50')
    cash(pg, v)


def opened(pg):
    pg.click('#tillHdl')
    settle(pg)


def run(b, t):
    ok = t.ok

    # ── 1 · Labels on each front lip ────────────────────────────────────────────────────────────────
    pg = t.page(b, w=402, h=874)
    till(pg, '')
    labels = pg.evaluate("[...document.querySelectorAll('#tillTray .tslot > span, #tillTray .tcup > span')].map(s=>s.textContent)")
    ok(labels == ['1000', '500', '100', '50', '20', '10', '5', '1', '25¢'], f'every compartment is labelled on its front lip ({labels})')
    ok(pg.evaluate(ALL) == 0, 'nothing handed over: the drawer is empty')

    # ── 2 · A fullness gauge, not a count ─────────────────────────────────────────────────────────
    want = {'20': ([0, 0, 0, 0], [3, 3, 3, 3, 3]), '100': ([0, 0, 1, 4], [4, 4, 5, 5, 5]), '1000': ([0, 3, 8, 10], [4, 4, 5, 5, 5]),
            '5000': ([5, 7, 10, 10], [4, 4, 5, 5, 5]), '20000': ([10, 10, 10, 10], [4, 4, 5, 5, 5])}
    for v, (sl, cu) in want.items():
        cash(pg, v)
        got = pg.evaluate(COUNTS)
        ok(got == [list(sl), list(cu)], f'₱{v}: slots {sl}, cups {cu} (got {got})')
    ok(pg.evaluate(ALL) == 63, 'full at ₱20,000: ten notes in each slot and every cup heaped (63 pieces)')
    last, rising = -1, True
    for v in ('1', '9', '40', '75', '300', '800', '1500', '3000', '7000', '12000', '18000', '20000', '35000', '49999.99'):
        cash(pg, v)
        n = pg.evaluate(ALL)
        rising = rising and n >= last
        last = n
    ok(rising and last == 63, 'more cash never looks emptier, and it stays full up to ₱49,999.99')
    cash(pg, '5000')
    a = pg.evaluate(COUNTS)
    pg.fill('#till-bill', '4999'); pg.wait_for_timeout(40)
    ok(pg.evaluate(COUNTS) == a, 'only the cash handed over decides it: changing the bill changes nothing')

    # ── 3 · A redraw draws exactly what was there ─────────────────────────────────────────────────
    pg.wait_for_function(ART_IN, timeout=5000)
    PIX = "[...document.querySelectorAll('#tillTray canvas')].map(c=>c.toDataURL()).join()"
    cash(pg, '60000')
    pg.evaluate("paperDraw(true)")
    s1 = pg.evaluate(PIX)
    pg.evaluate("render()"); pg.evaluate("paperDraw(true)")
    ok(pg.evaluate(PIX) == s1 and len(s1) > 5000, 'a redraw draws the same notes and coins in the same places')

    # ── 4 · Overloaded from ₱50,000 ───────────────────────────────────────────────────────────────
    cash(pg, '49999.99')
    ok(not pg.evaluate(PEEK) and pg.evaluate(SAYS) == '', 'just under ₱50,000: no peek, nothing said')
    cash(pg, '50000')
    ok(pg.evaluate(COUNTS) == [[12] * 4, [8, 8, 8, 9, 8]], 'at ₱50,000: twelve notes in each slot, eight coins in each cup and one rolled out')
    ok(pg.evaluate("(()=>{const c=$('tillPeek').querySelector('canvas');return c.width>300&&c.getContext('2d').getImageData(0,0,c.width,c.height).data.some(x=>x>0)})()"), 'the ends of real notes are drawn under the cash box')
    ok(pg.evaluate(PEEK), 'shut and overloaded: notes peek out from under the cash box')
    ok(pg.evaluate(SAYS) == 'Till overloaded. Check the amount.' and pg.get_attribute('#tillOver', 'aria-live') == 'polite',
       'VoiceOver says "Till overloaded. Check the amount."')
    ok(pg.evaluate("$('tillOver').getBoundingClientRect().width") <= 1, 'the VoiceOver line isn’t seen')
    ok(pg.evaluate("getComputedStyle($('tillPeek')).pointerEvents") == 'none' and pg.get_attribute('#tillPeek', 'aria-hidden') == 'true',
       'the peek never takes a touch, and VoiceOver skips it')
    pk = pg.evaluate("(()=>{const p=$('tillPeek').getBoundingClientRect(),c=document.querySelector('#app .cashbox').getBoundingClientRect();return [p.top,c.bottom,p.bottom]})()")
    ok(pk[0] < pk[1] < pk[2], f'the peek sits under the cash box’s bottom edge ({pk})')
    opened(pg)
    ok(not pg.evaluate(PEEK), 'open, the peek goes: the notes are in the drawer')
    pg.click('#tillHdl'); settle(pg)
    ok(pg.evaluate(PEEK), 'shut again, it’s back')
    pg.evaluate("render()"); pg.wait_for_timeout(40)
    ok(pg.evaluate(PEEK) and pg.evaluate(SAYS).startswith('Till overloaded'), 'a redraw keeps the peek and the words')
    cash(pg, '20000')
    ok(not pg.evaluate(PEEK) and pg.evaluate(SAYS) == '', 'back under ₱50,000: the peek and the words go')

    # ── 5 · Nothing escapes at ₱999,999 ───────────────────────────────────────────────────────────
    for w in (375, 402):
        p2 = t.page(b, w=w, h=812 if w == 375 else 874)
        till(p2, '999999')
        opened(p2)
        ok(p2.evaluate(NO_SIDEWAYS), f'{w} px, ₱999,999: nothing sideways')
        ok(p2.evaluate(BAD_TEXT) == '', f'{w} px: nothing broken on screen')
        p2.close()
    pg.close()

    # ── 6 · New cash drops onto the pile, and ✕ empties it ────────────────────────────────────────
    pg = t.page(b, w=402, h=874, init=ON)
    till(pg, '')
    pg.wait_for_function(ART_IN, timeout=5000)
    opened(pg)
    pg.evaluate("setTillCash('5000')")
    ok(pg.evaluate(MOVING) > 5 and pg.evaluate("PM.live"), f'open, new notes fall onto the pile ({pg.evaluate(MOVING):.1f} pt up)')
    pg.wait_for_function("!PM.live", timeout=6000)
    ok(pg.evaluate(MOVING) < 0.6, f'and settle, and the loop stops ({pg.evaluate(MOVING):.2f} pt)')
    ink = pg.evaluate(INK)
    ok(len(ink) == 9 and min(ink) > 500, f'every compartment is drawn ({ink})')
    pg.click('#cashClear'); pg.wait_for_function("!PM.live", timeout=6000)
    ok(max(pg.evaluate(INK)) == 0 and pg.evaluate("DR.open"), '✕ empties it')

    # ── 7 · Notes land in the right compartment ───────────────────────────────────────────────────
    till(pg, '')
    opened(pg)
    FLY = """v=>{const b=document.querySelector('#app .denoms .dn[data-v="'+v+'"]');b.click();const f=[...flights].pop();
      const k=f.a.effect.getKeyframes().pop().transform.match(/translate\\(([-\\d.]+)px,\\s*([-\\d.]+)px/);
      const r=f.comp?f.comp.getBoundingClientRect():null,w=v===20?20:40;
      return {comp:f.comp?(f.comp.dataset.n||f.comp.dataset.c):null,inside:!!r&&+k[1]+w/2>r.left&&+k[1]+w/2<r.right&&+k[2]>r.top-12&&+k[2]<r.bottom}}"""
    for v, want_c in ((1000, '1000'), (500, '500'), (100, '100'), (50, '50'), (20, '20')):
        r = pg.evaluate(FLY, v)
        ok(r['comp'] == want_c and r['inside'], f'Fly, drawer open: the ₱{v} heads for its own compartment ({r})')
        pg.wait_for_function("!flights.size", timeout=3000)
    ok(pg.evaluate("amount(U.till.cash)") == 1670, f'each landed note still adds once ({pg.evaluate("U.till.cash")})')
    ok(pg.evaluate("DR.open && DR.h===106"), 'the drawer stays open while notes land in it')
    NODS = """window.__nods=[];(()=>{const A=Element.prototype.animate;Element.prototype.animate=function(f,o){
      if(this.classList&&(this.classList.contains('tslot')||this.classList.contains('tcup')))window.__nods.push(this.dataset.n||this.dataset.c);return A.call(this,f,o)}})()"""
    pg.evaluate(NODS)
    pg.evaluate("document.querySelector('#app .denoms .dn[data-v=\"500\"]').click()")
    pg.wait_for_function("!flights.size", timeout=3000)
    ok(pg.evaluate("window.__nods") == ['500'], f'the compartment it lands in gives the nod ({pg.evaluate("window.__nods")})')
    pg.evaluate("setNoteAnim('slot')")
    r = pg.evaluate(FLY, 100)
    ok(r['comp'] == '100' and r['inside'] and not pg.evaluate("$('tillSlot').classList.contains('show')"),
       f'Slot, drawer open: it goes into its compartment, not the slot line ({r})')
    pg.wait_for_function("!flights.size", timeout=3000)
    pg.evaluate("setNoteAnim('fly')")
    pg.click('#tillHdl'); settle(pg)
    pg.evaluate("document.querySelector('#app .denoms .dn[data-v=\"100\"]').click()")
    ok(pg.evaluate("[...flights].pop().comp") is None, 'drawer shut: notes go into the cash box as before')
    pg.wait_for_function("!flights.size", timeout=3000)

    # ── 8 · The notes and coins feel the drawer move (Q49) ────────────────────────────────────────
    cash(pg, '5000')
    pg.wait_for_function("!PM.live && !PM.dirty", timeout=6000)
    ok(min(pg.evaluate(INK)) > 500, 'shut, the money is got ready once, so opening has nothing to catch up on')
    WATCH = """window.__w={lift:0,coin:0,draws:0};(()=>{const p=paperPaint;window.__p0=p;paperPaint=()=>{__w.draws++;__w.lift=Math.max(__w.lift,%s);
      __w.coin=Math.max(__w.coin,...cups.flatMap(c=>c.c.map(o=>Math.abs(o.y))));p()}})()""" % MOVING
    pg.evaluate(WATCH)
    opened(pg); w1 = pg.evaluate("__w")
    ok(w1['lift'] > 0.5 and w1['coin'] > 0.05, f'opening: the notes lift and the coins shift ({w1})')
    pg.evaluate("Object.assign(__w,{lift:0,coin:0})")
    pg.click('#tillHdl'); settle(pg); w2 = pg.evaluate("__w")
    ok(w2['lift'] > 0.5 and w2['lift'] <= 13, f'shutting: they lift too ({w2})')
    pg.wait_for_function("!PM.live", timeout=6000)
    n = pg.evaluate("__w.draws"); pg.wait_for_timeout(400)
    ok(pg.evaluate("__w.draws") == n and pg.evaluate("PM.raf") == 0, 'shut and settled, nothing is drawn')
    pg.evaluate("paperPaint=__p0")
    # a slow device: the money gives way, and only if it helps
    pace = """([a,b])=>{const e=PM.every,p=PM.pace;PM.every=1;PM.pace={sum:0,n:0,was:0,stop:false};const r=[];for(const g of [a,b,b,b]){for(let i=0;i<4;i++)paperPace(g);r.push(PM.every)}PM.every=e;PM.pace=p;return r}"""
    ok(pg.evaluate(pace, [16, 16]) == [1, 1, 1, 1], 'keeping up: everything is drawn every frame')
    ok(pg.evaluate(pace, [40, 17]) == [2, 2, 2, 2], 'behind, and drawing less helps: every second frame')
    ok(pg.evaluate(pace, [33, 33]) == [2, 1, 1, 1], 'Low Power Mode’s 30 a second isn’t the money’s fault: back to every frame')
    pg.close()
    pg = t.page(b, w=402, h=874, init=ON + ';' + REDUCE)
    till(pg, '5000')
    opened(pg)
    ok(not pg.evaluate("PM.live") and pg.evaluate(MOVING) == 0 and pg.evaluate("DR.h") == 106 and min(pg.evaluate(INK)) > 500, 'Reduce Motion: drawn, and still')
    pg.evaluate("setTillCash('100')")
    ok(not pg.evaluate("PM.live") and pg.evaluate(MOVING) == 0, 'Reduce Motion: new cash doesn’t drop either')
    pg.close()
    # the pictures can't be had: plain money, and no errors on the page
    pg = t.page(b, w=402, h=874)
    pg.evaluate("ART.asked=false;ART.notes=ART.coins=null;document.documentElement.classList.remove('till-art');window.__I=Image;window.Image=function(){const i=new __I();setTimeout(()=>i.onerror&&i.onerror(),0);return {set src(v){},set onerror(f){i.onerror=f},set onload(f){}}}")
    till(pg, '5000'); opened(pg)
    ok(not pg.evaluate(ART_IN) and min(pg.evaluate(INK)) > 500, 'without the pictures: plain notes and coins')
    pg.close()

    # ── 8b · Mac: the buttons keep their shape (Q49; an iPad's are narrower since Q50) ─────────────────────────────────────────────
    pg = t.page(b, w=1440, h=900, ua=None)
    till(pg, '60000')
    st = pg.evaluate("(()=>{const e=document.querySelector('.dn.n500'),s=getComputedStyle(e);return [e.getBoundingClientRect().width,s.backgroundSize,e.textContent,e.getAttribute('aria-label')]})()")
    ok(st[0] > 80 and '6.5px 19.24px' in st[1] and st[2:] == ['500', 'Add a ₱500 note'], f'Mac: a wide button keeps its slim weave and real text ({st})')
    opened(pg); pg.wait_for_function(ART_IN, timeout=5000); pg.wait_for_timeout(200)
    t.shot(pg, 'over-ipad'); pg.close()

    # ── 9 · On its side, and nothing saved ────────────────────────────────────────────────────────
    pg = t.page(b, w=852, h=393, init=ON)
    till(pg, '60000')
    ok(pg.evaluate(PEEK) and pg.evaluate("getComputedStyle($('tillDrawer')).display") == 'none',
       'iPhone on its side: no drawer, but the overload peek still shows')
    ok(pg.evaluate(NO_SIDEWAYS), 'on its side: nothing sideways')
    t.shot(pg, 'overloaded-land')
    pg.close()
    pg = t.page(b, w=402, h=874)
    # (opening the Till is counted for the Tools page, Q41: 'suki:tools' isn't the drawer's)
    mine = "Object.keys(localStorage).filter(k=>k!=='suki:tools').sort()"
    keys0 = pg.evaluate(mine)
    till(pg, '60000')
    opened(pg)
    pg.evaluate("render()")
    ok(pg.evaluate(mine) == keys0, 'nothing new is saved: the drawer only shows the cash')
    pg.close()

    # ── 10 · Screenshots: empty, half, full and overloaded, light and dark ───────────────────────
    for w in (375, 402):
        for sc in ('light', 'dark'):
            pg = t.page(b, w=w, h=874 if w == 402 else 812, sc=sc)
            for name, v in (('empty', ''), ('half', '2000'), ('full', '20000'), ('over', '60000')):
                till(pg, v)
                opened(pg)
                ok(pg.evaluate(NO_SIDEWAYS), f'{w} px {sc}, {name}: open, nothing sideways')
                t.shot(pg, f'{name}-{w}-{sc}', clip={'x': 0, 'y': 0, 'width': w, 'height': 560})
                pg.click('#tillHdl'); settle(pg)
            t.shot(pg, f'over-shut-{w}-{sc}', clip={'x': 0, 'y': 0, 'width': w, 'height': 560})
            pg.close()
