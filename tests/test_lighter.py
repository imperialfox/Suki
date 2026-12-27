"""Q45: opening or closing a sheet leaves the page behind it alone, while anything that changes what the page shows still
redraws it; the tab bar is drawn again only when it changes; a slide along Spending's chart keeps the chart; Rate
history skips a movement that stays on the same day; and part names are stamped once per redraw."""
import harness as H

# a mark on the page's own first element: it's still there only if the page wasn't redrawn
MARK = "document.querySelector('#app').firstElementChild._kept=1"
KEPT = "document.querySelector('#app').firstElementChild._kept===1"
# the page as it is, and as a full redraw would make it: they must be the same, part names and all (the kit marks a
# switch's drawing aria-checked a moment after it's drawn; it's hidden from VoiceOver, so that's left out, like its mark on a button that has just got the cursor back (Q40) and the
# till drawer's canvases, which are drawn a moment after the page)
SAME = """(()=>{const h=()=>['app','bar','dock','side'].map(k=>document.getElementById(k).innerHTML.replace(/ class=""| aria-checked="[a-z]+"| data-pk-quiet=""|<canvas[^>]*><\/canvas>/g,'')).join('\\n');
 const a=h();rerender();const b=h();if(a===b)return '';let i=0;while(a[i]===b[i])i++;return a.slice(Math.max(0,i-60),i+60)+' ⇒ '+b.slice(Math.max(0,i-60),i+60)})()"""
ROW = "document.querySelector('#app .row[data-a=openPurchase]').click()"

# each sheet a page can open: (tab, what opens it)
DOORS = [
    ('home', "ACT.calendar()"), ('home', ROW), ('home', "ACT.exportBackup({dataset:{}})"),
    ('till', "ACT.tillLog()"),
    ('search', "ACT.openItem({dataset:{k:'bigas'}})"), ('search', "ACT.logItem({dataset:{k:'bigas'}})"),
    ('spending', ROW), ('spending', "ACT.calFromSpend()"), ('spending', "document.querySelector('#bar [data-a=newPurchase]').click()"),
    ('spending', "ACT.delPurchase({dataset:{k:'a2'}})"),
    ('convert', "ACT.openCbRate()"), ('history', "ACT.openCbRate()"),
    ('settings', "ACT.openNotes()"), ('settings', "ACT.openAccess()"), ('settings', "ACT.erase()"), ('settings', "ACT.openLearned()"),
    ('help', "ACT.openSiri()"), ('help', "ACT.showWelcome()"),
]


def sheets(t, b, name, **kw):
    ok = t.ok
    pg = t.page(b, data=H.sample(), **kw)
    for tab, door in DOORS:
        # Rate history by its own door, which draws the chart again once its history is in
        pg.evaluate("ACT.openHistory()" if tab == 'history' else f"go('{tab}')")
        if tab == 'history': pg.wait_for_function("!!document.querySelector('#hchart .hline')"); pg.wait_for_timeout(150)
        if tab == 'till': pg.evaluate("U.till.bill='120';rerender()")
        pg.evaluate(MARK)
        pg.evaluate(door)
        if pg.evaluate("U.sheet") is None: continue  # on iPad a row on Spending or Search opens in the pane, not a sheet
        s = pg.evaluate("U.sheet")
        opened = pg.evaluate(KEPT)
        named = pg.evaluate("!!SCR.top()&&!!SCR.top().dataset.screen")
        pg.evaluate("HOST.alertOpen()?document.querySelector('#layer .pk-alert:not(.pk-leaving) [data-a=no]').click():closeSheet()")
        pg.wait_for_function("U.sheet===null")
        ok(opened and named and (pg.evaluate(KEPT) or s == 'welcome'), f'{name}: {s} opens and closes over {tab} with the page left in place')
        d = pg.evaluate(SAME)
        ok(d == '', f'{name}: and {tab} is as a full redraw would draw it {d}')
    pg.context.close()


def run(b, t):
    ok = t.ok
    sheets(t, b, 'iPhone')
    sheets(t, b, 'iPad', w=1180, h=820, ua=None)

    # ── What changes the page still redraws it ───────────────────
    pg = t.page(b, data=H.sample())
    pg.evaluate("go('spending')")
    pg.evaluate("ACT.openPurchase({dataset:{k:'a2'}})")
    pg.evaluate("ACT.editPurchase({dataset:{k:'a2'}})")
    ok(pg.evaluate("U.stack.length") == 1, 'Edit opens over the purchase')
    pg.fill('#edit-item', 'Tricycle'); pg.fill('#edit-price', '77')
    pg.click('#layer .sheet button[type=submit]')
    pg.wait_for_function("U.sheet==='purchase'")
    ok('Tricycle' in pg.inner_text('#spendList') and 'Jeepney' not in pg.inner_text('#spendList'), 'an edit updates the list behind the sheet')
    ok('Tricycle' in pg.inner_text('#layer .sheet'), 'and the purchase it goes back to')
    pg.evaluate("closeSheet()")
    pg.evaluate("document.querySelector('#bar [data-a=newPurchase]').click()")
    # a new Log sheet puts the cursor in its first box 60 ms on; filling before that can land the amount in the item box
    pg.wait_for_function("document.activeElement.id==='edit-item'")
    pg.fill('#edit-item', 'Halo-halo'); pg.fill('#edit-price', '95')
    pg.click('#layer .sheet button[type=submit]')
    pg.wait_for_function("U.sheet===null")
    ok('Halo-halo' in pg.inner_text('#spendList'), 'a save adds its row')
    pg.evaluate("ACT.delPurchase({dataset:{k:'a2'}})")
    pg.click('#layer .pk-alert [data-a=yes]')
    pg.wait_for_function("U.sheet===null")
    ok('Tricycle' not in pg.inner_text('#spendList'), 'a delete takes its row away')
    ok(pg.evaluate(SAME) == '', 'and the page is as a full redraw would draw it')

    # Quick Till's bill is cleared once it's logged
    pg.evaluate("go('till')"); pg.fill('#till-bill', '120')
    pg.evaluate("ACT.tillLog()"); pg.wait_for_function("document.activeElement.id==='edit-item'"); pg.fill('#edit-item', 'Lunch')
    pg.click('#layer .sheet button[type=submit]')
    pg.wait_for_function("U.sheet===null")
    ok(pg.input_value('#till-bill') == '', 'logging a bill clears the Till behind the sheet')

    # a new day while a sheet was open: closing it brings the page up to date
    pg.evaluate("go('spending')"); pg.evaluate("ACT.openPurchase({dataset:{k:'a1'}})")
    pg.evaluate(MARK); pg.evaluate("drawnDay='2026-01-01'"); pg.evaluate("closeSheet()")
    ok(not pg.evaluate(KEPT) and pg.evaluate("drawnDay===localISO()"), 'a day that passed under a sheet shows once it closes')

    # the box behind lets go of the cursor, so the keyboard goes down and typing can't reach the page
    pg.evaluate("go('search')"); pg.fill('#q', 'rice'); pg.focus('#q')
    pg.evaluate("ACT.openItem({dataset:{k:'bigas'}})")
    ok(pg.evaluate("!document.getElementById('app').contains(document.activeElement)"), 'opening a sheet from a box being typed in lets go of the box')
    pg.evaluate("closeSheet()")
    ok(pg.input_value('#q') == 'rice', 'and the words typed are still there after')

    # ── The tab bar ──────────────────────────────────────────────
    pg.evaluate("document.querySelector('#dock .tabbar')._kept=1;rerender()")
    ok(pg.evaluate("document.querySelector('#dock .tabbar')._kept===1"), 'a redraw of the same page keeps the tab bar')
    pg.evaluate("go('convert')")
    ok(pg.evaluate("document.querySelector('#dock .on').dataset.v") == 'convert', 'another tab lights its own button')
    pg.evaluate("Parts.select(document.querySelector('#dock .tabbar'),0,true);rerender()")
    ok(pg.evaluate("document.querySelector('#dock .on').dataset.v+document.querySelector('#dock .tabbar').style.getPropertyValue('--pk-i').trim()") == 'convert4',
       'and a highlight left on the wrong tab is put right by a redraw')

    # with motion off nothing is measured
    n = pg.evaluate("(()=>{const g=window.getComputedStyle;let n=0;window.getComputedStyle=function(e,p){if(e.matches('.pk-tab-ind,.pk-seg-ind'))n++;return g.call(window,e,p)};go('spending');rerender();window.getComputedStyle=g;return n})()")
    ok(n == 0, f'with motion off, a redraw reads no highlight positions ({n})')

    # ── Names once per redraw ────────────────────────────────────
    NAMED = """async f=>{const q=Element.prototype.querySelectorAll;let app=0,layer=0;
     Element.prototype.querySelectorAll=function(s){if(s==='[data-a]'){if(this.id==='app')app++;if(this.matches('.sheet'))layer++}return q.call(this,s)};
     new Function(f)();await new Promise(r=>setTimeout(r,30));Element.prototype.querySelectorAll=q;return [app,layer]}"""
    ok(pg.evaluate(NAMED, "rerender()") == [1, 0], 'a redraw names the page once')
    got = pg.evaluate(NAMED, "openSheet('purchase',{id:'a1'})")
    ok(got == [0, 1], f'opening a sheet names the sheet once and the page not at all ({got})')
    pg.evaluate("closeSheet()")
    # a part drawn in place just before a sheet opens still gets its name
    pg.evaluate("$('spendList').innerHTML=spendRows(spendingList());openSheet('purchase',{id:'a1'})")
    pg.wait_for_timeout(30)
    ok(pg.evaluate("[...document.querySelectorAll('#spendList .row[data-a=openPurchase]')].every(r=>r.dataset.name)"), 'rows drawn just before a sheet opens are named too')
    pg.evaluate("closeSheet()")

    # ── Spending's chart ─────────────────────────────────────────
    pg.evaluate("window.scrollTo(0,0)")
    pg.evaluate("document.getElementById('chart')._kept=1")
    box = pg.locator('#chart .cols').bounding_box(); cols = pg.locator('#chart .col').count()
    at = lambda i: box['x'] + box['width'] * (i + 0.5) / cols
    y = box['y'] + box['height'] / 2
    pg.mouse.move(at(cols - 1), y); pg.mouse.down()
    for i in (cols - 2, cols - 3, cols - 2): pg.mouse.move(at(i), y)
    pg.mouse.up()
    LIT = "[...document.querySelectorAll('#chart .col')].map((c,i)=>c.classList.contains('on')?i:-1).filter(i=>i>=0)"
    ok(pg.evaluate("document.getElementById('chart')._kept===1"), 'a slide along the bars keeps the chart')
    ok(pg.evaluate("U.bar") == cols - 2 and pg.evaluate(LIT) == [cols - 2] and pg.evaluate("document.getElementById('chart').classList.contains('picking')"), 'with only the bar under the finger lit')
    ok(pg.evaluate("$('spendSum').innerHTML.replace(/ data-name=\"[^\"]*\"/g,'').replace('chart dense picking','chart picking dense')===(d=>{d.innerHTML=spendSummary(spendingList());return d.innerHTML})(document.createElement('div'))"),
       'and the headline and chart are what a full drawing gives')
    ok(pg.evaluate("getComputedStyle(document.querySelector('#chart .col:not(.on) .bfill')).opacity") == '0.32', 'the other bars dim at once')
    pg.evaluate("ACT.clearBar()")
    ok(pg.evaluate("document.getElementById('chart')._kept===1&&!document.getElementById('chart').classList.contains('picking')") and pg.evaluate(LIT) == [], 'clearing the pick puts the same chart back')
    pg.context.close()

    # ── iPad: Search's note form beside the list ─────────────────
    pi = t.page(b, w=1180, h=820, ua=None, data=H.sample())
    pi.evaluate("go('search')"); pi.evaluate("ACT.openItem({dataset:{k:'bigas'}})"); pi.evaluate("ACT.obsForm({dataset:{k:'bigas'}})")
    ok(pi.locator('#app #obs-price').count() == 1, 'the price note form opens in the pane')
    pi.evaluate("openSheet('purchase',{id:'a1'})"); pi.evaluate("closeSheet()")
    ok(pi.evaluate("U.obsFor") is None and pi.evaluate(SAME) == '', 'closing a sheet over it leaves the pane as a redraw would')
    pi.context.close()

    # ── Rate history: a movement on the same day writes nothing ──
    ph = t.page(b, data=H.sample())
    ph.evaluate("ACT.openHistory()")
    ph.wait_for_function("!!document.querySelector('#hchart .hline')")
    n = ph.evaluate("""(()=>{const c=$('hchart'),r=c.getBoundingClientRect(),y=r.top+r.height/2,x=r.left+r.width/2;
     const ev=(t,x)=>c.dispatchEvent(new PointerEvent(t,{pointerId:5,pointerType:'touch',clientX:x,clientY:y,bubbles:true,button:0,buttons:1}));
     ev('pointerdown',x);const h=$('hHead').firstElementChild,d=HSCRUB.d;ev('pointermove',x+0.01);const same=h.isConnected&&HSCRUB.d===d;
     ev('pointermove',x-60);const moved=!h.isConnected&&HSCRUB.d!==d&&$('hHead').textContent.includes(hDate(HSCRUB.d.d,'long'));ev('pointercancel',x);return [same,moved]})()""")
    ok(n == [True, True], f'a movement on the same day leaves the headline, another day changes it ({n})')
    ph.context.close()
