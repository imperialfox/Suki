"""2.51 Keyboard, VoiceOver, zoom and Increase Contrast (Q40), on parts kit 1.6.0's focus handling. From the UX audit of
2.33 (UX-01 to UX-03, UX-06).

focus    every sheet and alert on iPhone, iPad and Mac takes the keyboard's place as it opens, keeps 14 Tabs each way and
         gives it back to what opened it, found again when the page was redrawn meanwhile; a sheet from a sheet, an alert
         over a sheet and a sheet drawn again hand it on without it ever landing on the page behind;
erase    Erase all data is the kit's alert with three buttons (D23): Cancel, Export a backup first (which closes back to
         Settings), and Erase everything; when no safety copy can be kept it closes and says so;
zoom     the page can be zoomed (the viewport, two fingers, every box at 16 px or more so typing doesn't zoom in by
         itself); two fingers on the Till's drawer stay the haul's; zoomed in, one finger only moves around the page;
contrast with Increase Contrast on, every line of text on every screen, sheet and alert is at least 4.5:1 on what's really
         behind it, light and dark, iPhone, iPad and Mac; with it off, the colours are Apple's own, as before (S07).
SUKI_ACCESS=focus,erase,zoom,contrast runs only those parts. SUKI_CONTRAST_LIST=1 prints every pair under 4.5."""
import base64, os
from harness import MKTOUCH, READ, BROWSER
from test_screens import SHEETS, CLEAR

_only = [x for x in os.environ.get('SUKI_ACCESS', '').split(',') if x]
wanted = lambda k: not _only or k in _only
ALERT = '#layer .pk-alert:not(.pk-leaving)'
SIZES = [('iPhone', 402, 874), ('iPad', 820, 1180), ('Mac', 1440, 900)]
# the overlay on top holds the cursor (or something in it does)
IN_TOP = "(()=>{const s=SCR.top(),a=document.activeElement;return !!s&&(s===a||s.contains(a))})()"
AT = "(()=>{const a=document.activeElement;return a===document.body?'the page itself':(a.closest('#layer')?'layer ':'page ')+(a.dataset.a||a.id||a.className||a.tagName)+(a.dataset.k?' '+a.dataset.k:'')})()"
# every place the cursor lands is noted, so a moment on the page behind shows up
WATCH = "window.__at=[];if(!window.__w){window.__w=1;document.addEventListener('focusin',e=>__at.push(e.target.closest('#layer')?'layer':'page'),true)}"


def tabs(pg, n=14):
    """Tab n times and back n times: how often the cursor left the overlay on top."""
    out = 0
    for key in ['Tab'] * n + ['Shift+Tab'] * n:
        pg.keyboard.press(key)
        if not pg.evaluate(IN_TOP): out += 1
    return out


def focus(b, t):
    ok = t.ok
    for name, w, h in SIZES:
        pg = t.page(b, w, h, **({'ua': None} if name == 'Mac' else {}))
        pg.evaluate("RESCUE=[{at:Date.now(),items:[{raw:'x'}],saved:true}]")
        bad = []
        for key, js in SHEETS.items():
            pg.evaluate(CLEAR); pg.evaluate("go('home')")
            pg.evaluate("document.activeElement.blur()")
            pg.evaluate(js); pg.wait_for_timeout(90)
            if not pg.evaluate(IN_TOP): bad.append(f'{key} opened with the cursor on {pg.evaluate(AT)}')
            out = tabs(pg)
            if out: bad.append(f'{key} let {out} of 28 Tabs out')
            if pg.evaluate("SCR.top().getAttribute('aria-modal')") != 'true' or not pg.evaluate("SCR.top().getAttribute('aria-label')"): bad.append(f'{key} isn’t named and modal')
        ok(not bad, f'{name}: all {len(SHEETS)} sheets and alerts take the keyboard and keep 14 Tabs each way ({bad})')
        pg.evaluate(CLEAR)
        # opened by tap and by keyboard, closed with Escape: back to the button
        bad = []
        for tab, sel in [('home', '#app [data-a=openPurchase]'), ('settings', '[data-a=openAccess]'), ('settings', '[data-a=erase]'), ('settings', '[data-a=openNotes]'),
                         ('settings', '[data-a=exportBackup]')]:
            for how in ('tap', 'keyboard'):
                pg.evaluate(f"go('{tab}')")
                el = pg.locator(sel).first
                want = el.evaluate("e=>'page '+e.dataset.a+(e.dataset.k?' '+e.dataset.k:'')")
                if how == 'tap': el.click()
                else:
                    el.focus(); pg.keyboard.press('Enter')
                pg.wait_for_timeout(90)
                if not pg.evaluate(IN_TOP): bad.append(f'{sel} by {how}: not in the sheet')
                pg.evaluate("render(true)"); pg.wait_for_timeout(30)  # the page is redrawn under it (a rate arriving)
                if not pg.evaluate(IN_TOP): bad.append(f'{sel} by {how}: a redraw took the cursor out')
                pg.keyboard.press('Escape'); pg.wait_for_timeout(90)
                got = pg.evaluate(AT)
                if got != want: bad.append(f'{sel} by {how}: back on {got}')
        ok(not bad, f'{name}: closing gives the place back to what opened it, by tap or keyboard, also after a redraw ({bad})')
        # a sheet from a sheet, an alert over that, and back out one at a time
        pg.evaluate("go('spending')"); pg.evaluate("U.calD=localISO();openSheet('calendar')"); pg.wait_for_timeout(90)
        pg.evaluate(WATCH)
        pg.click('#layer .sheet [data-a=openPurchase]'); pg.wait_for_timeout(90)
        one = pg.evaluate("SCR.top().dataset.screen"); in1 = pg.evaluate(IN_TOP)
        pg.click('#layer .sheet [data-a=delPurchase]'); pg.wait_for_timeout(90)
        in2 = pg.evaluate(IN_TOP) and pg.locator(ALERT).count() == 1
        pg.evaluate("render(true)"); pg.wait_for_timeout(30)
        in3 = pg.evaluate(IN_TOP) and tabs(pg, 4) == 0
        pg.keyboard.press('Escape'); pg.wait_for_timeout(90)
        back1 = pg.evaluate(AT)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(90)
        back2 = pg.evaluate(AT)
        ok(in1 and in2 and in3 and back1 == 'layer delPurchase a1' and back2 == 'layer openPurchase a1',
           f'{name}: a sheet over a sheet and an alert over that each hand back to the button under them ({one}, {in1}, {in2}, {in3}, {back1}, {back2})')
        ok(pg.evaluate("__at.length>3&&!__at.includes('page')"), f'{name}: and the cursor never lands on the page in between ({pg.evaluate("__at.join()")})')
        pg.evaluate(CLEAR)
        # a switch in a sheet that's drawn again keeps the cursor
        pg.evaluate("openSheet('access')"); pg.wait_for_timeout(90)
        pg.focus('#layer .sheet [data-a=screenIds]'); pg.keyboard.press('Space'); pg.wait_for_timeout(90)
        pg.evaluate("render(true)")
        got = pg.evaluate(AT)
        ok(got == 'layer screenIds', f'{name}: a sheet drawn again leaves the cursor on its switch ({got})')
        pg.evaluate("SCR.setIds&&SCR.setIds(false)"); pg.evaluate("localStorage.removeItem('suki:screenIds')")
        pg.evaluate(CLEAR)
        # a new purchase still opens ready to type
        pg.evaluate("openSheet('edit',{})"); pg.wait_for_timeout(200)
        ok(pg.evaluate("document.activeElement.id") == 'edit-item', f'{name}: Log a purchase still opens with the cursor in its first box')
        pg.context.close()


def erase(b, t):
    ok = t.ok
    for name, w, h in SIZES:
        pg = t.page(b, w, h, **({'ua': None} if name == 'Mac' else {}))
        pg.evaluate("go('settings')"); pg.click('[data-a=erase]'); pg.wait_for_timeout(90)
        a = pg.evaluate("(e=>e&&[e.dataset.screen,e.querySelector('.pk-alert-title').textContent,[...e.querySelectorAll('.pk-alert-btn')].map(b=>b.textContent+'|'+b.dataset.name)])(document.querySelector('" + ALERT + "'))")
        ok(a == ['SK-013', 'Erase all data?', ['Export a backup first|export-backup-button', 'Erase everything|confirm-button', 'Cancel|cancel-button']] and pg.locator('#layer .sheet').count() == 0,
           f'{name}: Erase all data is an alert with three buttons, SK-013 (D23) ({a})')
        t.shot(pg, f'erase-{name}')
        pg.click(f'{ALERT} [data-a=no]'); pg.wait_for_timeout(90)
        ok(pg.evaluate("[D.purchases.length,U.sheet,U.stack.length]") == [4, None, 0], f'{name}: Cancel changes nothing')
        pg.click('[data-a=erase]'); pg.wait_for_timeout(90)
        pg.click(f'{ALERT} [data-a="0"]'); pg.wait_for_timeout(500)
        ok(pg.locator(ALERT).count() == 0 and pg.evaluate("[U.sheet,U.stack.length]") == ['backup', 0] and 'Your backup is ready' in pg.inner_text('#layer .sheet') and pg.evaluate(IN_TOP),
           f'{name}: Export a backup first closes it and opens the backup')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(90)
        ok(pg.evaluate("[U.sheet,U.tab]") == [None, 'settings'] and pg.evaluate(AT) == 'page erase', f'{name}: which closes back to Settings, on Erase all data ({pg.evaluate(AT)})')
        # no safety copy: it says so, and the alert isn't left half open
        pg.evaluate("window.KSC=keepSafetyCopy;keepSafetyCopy=()=>Promise.resolve(false)")
        pg.click('[data-a=erase]'); pg.wait_for_timeout(90); pg.click(f'{ALERT} [data-a="1"]'); pg.wait_for_timeout(200)
        ok(pg.evaluate("[D.purchases.length,U.sheet]") == [4, None] and pg.locator('.toast.sticky').count() == 1, f'{name}: with no safety copy nothing is erased, and it says so')
        pg.evaluate("keepSafetyCopy=window.KSC;document.querySelectorAll('.toast.sticky').forEach(e=>e.remove())")
        pg.click('[data-a=erase]'); pg.wait_for_timeout(90); pg.click(f'{ALERT} [data-a="1"]'); pg.wait_for_timeout(300)
        ok(pg.evaluate("[D.purchases.length,U.sheet]") == [0, None] and 'Everything erased' in pg.inner_text('.toast'), f'{name}: Erase everything erases, with Undo')
        pg.context.close()


# a two-finger touch on an element: was it blocked?
TWO = """sel=>{const el=document.querySelector(sel),r=el.getBoundingClientRect(),T=i=>({identifier:i,target:el,clientX:r.left+20+i*30,clientY:r.top+10,pageX:0,pageY:0,screenX:0,screenY:0});
 const e=new Event('touchmove',{bubbles:true,cancelable:true}),l=[T(0),T(1)];Object.defineProperties(e,{touches:{value:l},targetTouches:{value:l},changedTouches:{value:l}});el.dispatchEvent(e);
 const g=new Event('gesturestart',{bubbles:true,cancelable:true});el.dispatchEvent(g);return e.defaultPrevented||g.defaultPrevented}"""
PULL = "([sel,dx,dy])=>{" + MKTOUCH + """const el=document.querySelector(sel),r=el.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height/2;
 el.dispatchEvent(mkTouch('touchstart',el,x,y));let stop=false;for(let i=1;i<=6;i++){const e=mkTouch('touchmove',el,x+dx*i/6,y+dy*i/6);el.dispatchEvent(e);stop=stop||e.defaultPrevented}
 const moved=document.getElementById('app').style.transform+((el.querySelector('.fg')||{style:{}}).style.transform||'');el.dispatchEvent(mkTouch('touchend',el,x+dx,y+dy));return [stop,moved||'']}"""


def zoom(b, t):
    ok = t.ok
    pg = t.page(b, 402, 874, touch=True)
    vp = pg.evaluate("document.querySelector('meta[name=viewport]').content")
    ok('user-scalable' not in vp and 'maximum-scale' not in vp and 'viewport-fit=cover' in vp, f'the page allows zooming ({vp})')
    bad = []
    for tab, sel in [('home', '#app h1'), ('home', '#app .card'), ('search', '#app h1'), ('spending', '#chart'), ('convert', '#app .card'), ('history', '#hchart'), ('till', '#app .denoms'), ('settings', '#app .row')]:
        pg.evaluate(f"go('{tab}')")
        if pg.evaluate(TWO, sel): bad.append(f'{tab} {sel} blocks it')
        ta = pg.evaluate("s=>{let e=document.querySelector(s);const out=[];for(;e;e=e.parentElement)out.push(getComputedStyle(e).touchAction);return out}", sel)
        if any(x != 'auto' and x != 'manipulation' and 'pinch-zoom' not in x for x in ta): bad.append(f'{tab} {sel} {ta}')
    for js in ("openSheet('purchase',{id:'a1'})", "openSheet('welcome')"):
        pg.evaluate(js); pg.wait_for_timeout(60)
        ta = pg.evaluate("[...document.querySelectorAll('#layer .pk-sheet,#layer .pk-sheet-body,#layer .shead')].map(e=>getComputedStyle(e).touchAction)")
        if any('pinch-zoom' not in x for x in ta) or pg.evaluate(TWO, '#layer .pk-sheet-body'): bad.append(f'{js} {ta}')
        pg.evaluate(CLEAR)
    ok(not bad, f'two fingers zoom every page, the charts and the sheets ({bad})')
    pg.evaluate("go('till')")
    ok(all(pg.evaluate(TWO, s) for s in ('#app .cashbox', '#tillHdl')), 'but not the Till’s drawer, where they’re the haul (Q21)')
    # iPhone zooms in by itself when a box under 16 px is typed in
    small = []
    for js in ["go('home');U.more=true;rerender()", "go('till')", "go('search')", "go('spending')", "go('convert')", "go('settings')", "openSheet('edit',{})", "go('search');openSheet('item',{id:'bigas'});ACT.obsForm({dataset:{k:'bigas'}})"]:
        pg.evaluate(CLEAR); pg.evaluate(js); pg.wait_for_timeout(60)
        small += pg.evaluate("[...document.querySelectorAll('input:not([type=checkbox]):not([type=file]),textarea,select')].filter(e=>e.getClientRects().length&&parseFloat(getComputedStyle(e).fontSize)<16).map(e=>(e.id||e.dataset.f||e.className)+' '+getComputedStyle(e).fontSize)")
    ok(not small, f'every box is 16 px or more, so typing never zooms in by itself ({sorted(set(small))})')
    pg.evaluate(CLEAR)
    # at normal size one finger pulls to refresh and swipes a row; zoomed in it does neither
    pg.evaluate("go('spending')")
    row = '#spendList .sw'
    a = [pg.evaluate(PULL, ['#app h1', 0, 60]), pg.evaluate(PULL, [row, -60, 0])]
    pg.evaluate("closeSwipes();PTR.busy=false;ptrPaint(0);Object.defineProperty(visualViewport,'scale',{value:2,configurable:true});visualViewport.dispatchEvent(new Event('resize'))")
    z = [pg.evaluate(PULL, ['#app h1', 0, 60]), pg.evaluate(PULL, [row, -60, 0])]
    ok(a[0][0] and 'translateY' in a[0][1] and 'translateX' in a[1][1] and z == [[False, ''], [False, '']], f'zoomed in, pull to refresh and a row’s swipe wait ({a} → {z})')
    pg.evaluate("go('history')")
    drag = "(()=>{const m=document.querySelector('#app h1'),r=m.getBoundingClientRect();const P=(t,x)=>m.dispatchEvent(new PointerEvent(t,{bubbles:true,pointerId:7,pointerType:'touch',isPrimary:true,clientX:x,clientY:r.top+5}));P('pointerdown',30);P('pointermove',60);P('pointermove',120);const on=document.body.classList.contains('swiping');P('pointercancel',120);return on})()"
    ok(not pg.evaluate(drag) and pg.evaluate("getComputedStyle(document.querySelector('main')).touchAction") == 'manipulation', 'and so does the swipe back')
    pg.evaluate("openSheet('cbrate',{})"); pg.wait_for_timeout(60)
    sd = "(()=>{const b=document.querySelector('#layer .pk-sheet .shead h2'),r=b.getBoundingClientRect();const P=(t,y)=>b.dispatchEvent(new PointerEvent(t,{bubbles:true,pointerId:8,pointerType:'touch',isPrimary:true,clientX:r.left+5,clientY:y}));P('pointerdown',r.top+5);P('pointermove',r.top+30);P('pointermove',r.top+60);const on=document.querySelector('#layer .pk-sheet').classList.contains('pk-dragging');P('pointercancel',r.top+60);return on})()"
    z = pg.evaluate(sd)
    pg.evaluate("delete visualViewport.scale;visualViewport.dispatchEvent(new Event('resize'))")
    ok(not z and pg.evaluate(sd), 'and dragging a sheet, until the page is back to its normal size')
    pg.evaluate(CLEAR); pg.wait_for_timeout(60)
    ok(pg.evaluate("!document.documentElement.classList.contains('zoomed')") and pg.evaluate(drag), 'then the swipe back works again')
    pg.context.close()


# every line of text on show: its box, colour (with every opacity above it) and words. The words are then made see-through,
# so a screenshot shows just what's behind them
LINES = """root=>{const out=[],R=root==='sheet'?SCR.top():document.body;
 const col=(c,o)=>{const cv=col.c||(col.c=document.createElement('canvas').getContext('2d',{willReadFrequently:true}));cv.clearRect(0,0,1,1);cv.fillStyle=c;cv.fillRect(0,0,1,1);const d=cv.getImageData(0,0,1,1).data;return [d[0],d[1],d[2],d[3]/255*o]};
 const add=(el,r,c,txt)=>{if(r.width<2||r.height<4||r.left<0||r.top<0||r.right>innerWidth||r.bottom>innerHeight)return;
  let o=1;for(let e=el;e;e=e.parentElement){const s=getComputedStyle(e);o*=parseFloat(s.opacity);if(s.visibility==='hidden')return}
  if(o<0.05||!col(c,1)[3]||el.closest('[disabled],[aria-disabled=true],[aria-hidden=true],.sr,#scrid'))return;
  // a line only partly in view (scrolled under the edge of its sheet or column) is read once it's scrolled in
  for(let e=el.parentElement;e;e=e.parentElement){const oy=getComputedStyle(e).overflowY;if(oy!=='auto'&&oy!=='scroll'&&oy!=='hidden')continue;const q=e.getBoundingClientRect();if(r.top<q.top||r.bottom>q.bottom)return}
  // so is one half under the floating tab bar's rim
  const bar=document.querySelector('.pk-tabbar'),q=bar&&!bar.contains(el)&&bar.getBoundingClientRect();if(q&&q.width&&r.bottom>q.top&&r.top<q.bottom&&r.right>q.left&&r.left<q.right)return;
  const at=document.elementsFromPoint(r.left+r.width/2,r.top+r.height/2);const top=at[0];
  if(!top||!(el===top||el.contains(top)||top.contains(el)))return;
  out.push({x:r.left,y:r.top,w:r.width,h:r.height,c:col(c,o),t:txt.trim().slice(0,28),el:(el.closest('[class]')||el).getAttribute('class')||el.tagName})};
 const w=document.createTreeWalker(R,NodeFilter.SHOW_TEXT);let n;
 while(n=w.nextNode()){if(!n.data.trim()||n.parentElement.closest('script,style,select,noscript'))continue;const el=n.parentElement,s=getComputedStyle(el),g=document.createRange();g.selectNodeContents(n);
  const c=el.closest('svg')?s.fill:s.color;[...g.getClientRects()].slice(0,3).forEach(r=>add(el,r,c,n.data))}
 R.querySelectorAll('input:not([type=checkbox]):not([type=file]),textarea,select').forEach(e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect(),ph=!e.value&&e.placeholder;if(!e.value&&!ph)return;
  add(e,new DOMRect(r.left+4,r.top+r.height*.25,Math.max(4,r.width-8),r.height*.5),ph?getComputedStyle(e,'::placeholder').color:s.color,ph?e.placeholder:e.value)});
 const st=document.createElement('style');st.id='seeThrough';st.textContent='*,*::before,*::after,*::placeholder{color:transparent!important;-webkit-text-fill-color:transparent!important;caret-color:transparent!important;transition:none!important}svg text{fill:transparent!important}';document.head.append(st);return out}"""
# the contrast of each line with the picture behind it: the lowest tenth of the points under it, so a texture counts
MEASURE = """async([src,lines])=>{const im=new Image();im.src='data:image/png;base64,'+src;await im.decode();const cv=document.createElement('canvas');cv.width=im.width;cv.height=im.height;const k=im.width/innerWidth,x=cv.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0);
 const lin=v=>(v/=255)<=.04045?v/12.92:((v+.055)/1.055)**2.4,lum=c=>.2126*lin(c[0])+.7152*lin(c[1])+.0722*lin(c[2]);
 document.getElementById('seeThrough').remove();
 return lines.map(l=>{const W=Math.max(1,Math.round(l.w*k)),H=Math.max(1,Math.round(l.h*k)),d=x.getImageData(Math.round(l.x*k),Math.round(l.y*k),W,H).data,rs=[];
  for(let j=0;j<8;j++)for(let i=0;i<16;i++){const p=(Math.floor((j+.5)*H/8)*W+Math.floor((i+.5)*W/16))*4,bg=[d[p],d[p+1],d[p+2]],a=l.c[3],f=[0,1,2].map(q=>l.c[q]*a+bg[q]*(1-a)),A=lum(f),B=lum(bg);rs.push((Math.max(A,B)+.05)/(Math.min(A,B)+.05))}
  rs.sort((p,q)=>p-q);return [Math.round(rs[Math.floor(rs.length/10)]*100)/100,l.t,l.el]})}"""
# scroll on by most of a screen, the page or the sheet; false at the end
ON = "sheet=>{const s=sheet?(SCR.top().querySelector(':scope > .pk-sheet-body')||SCR.top()):(document.querySelector('#app .pfill .sl')||document.scrollingElement),at=s.scrollTop;s.scrollTop+=s.clientHeight*.7;return s.scrollTop>at+2}"
PAGES = {'home': "go('home')", 'home-more': "U.more=true;rerender()", 'till': "go('till');U.till={bill:'789.5',cash:'1000'};rerender()", 'till-short': "U.till={bill:'789.5',cash:'500'};rerender()",
         'till-drawer': "drawerSnap(true)", 'search': "go('search')", 'search-results': "U.q='rice';rerender()", 'spending': "U.q='';go('spending')", 'convert': "go('convert')", 'history': "go('history')", 'settings': "go('settings')", 'help': "go('help')"}


def pairs(pg, root):
    lines = pg.evaluate(LINES, root)
    shot = pg.screenshot(scale='css')
    return pg.evaluate(MEASURE, [base64.b64encode(shot).decode(), lines])


def contrast(b, t):
    ok = t.ok
    for name, w, h in SIZES:
        for sc in ('light', 'dark'):
            pg = t.page(b, w, h, sc, ctx_args={'contrast': 'more'}, **({'ua': None} if name == 'Mac' else {}))
            pg.evaluate("RESCUE=[{at:Date.now(),items:[{raw:'x'}],saved:true}]")
            pg.wait_for_function("document.documentElement.classList.contains('till-art')")  # the money's pictures are in
            low, n = {}, 0
            for scr, js in list(PAGES.items()) + list(SHEETS.items()):
                sheet = scr.startswith('sheet:')
                pg.evaluate(CLEAR)
                if sheet: pg.evaluate("go('home')")
                pg.evaluate(js); pg.wait_for_timeout(330 if scr == 'sheet:backup' else 60)
                for step in range(6):
                    got = pairs(pg, 'sheet' if sheet else 'page')
                    n += len(got)
                    for r, txt, el in got:
                        if r < 4.5: low[(scr, el, txt)] = min(r, low.get((scr, el, txt), 99))
                    if not pg.evaluate(ON, sheet): break
                    pg.wait_for_timeout(40)
                pg.evaluate("scrollTo(0,0)")
                if name == 'iPhone' and scr in ('home', 'till', 'sheet:purchase', 'sheet:calendar', 'sheet:erase'): t.shot(pg, f'contrast-{scr.replace(":", "-")}-{sc}')
                elif scr in ('home', 'till'): t.shot(pg, f'contrast-{name}-{scr}-{sc}')
            if os.environ.get('SUKI_CONTRAST_LIST'):
                for k, r in sorted(low.items()): print('   ', name, sc, r, *k, sep=' | ')
            ok(n > 300 and not low, f'{name}, {sc}, Increase Contrast: all {n} lines of text are at least 4.5:1 ({len(low)} aren’t: {[(r, *k) for k, r in sorted(low.items())][:6]})')
            pg.context.close()
    # off, Apple's own colours, as before (S07)
    for sc, want in (('light', ['#007aff', '#ff3b30', '#ffffff', '#6c6c72', '#a3a3a8']), ('dark', ['#0a84ff', '#ff453a', '#ffffff', '#98989f', '#5c5c61'])):
        pg = t.page(b, sc=sc)
        got = pg.evaluate("['--accent','--danger','--on-accent','--fg2','--fg3'].map(v=>getComputedStyle(document.documentElement).getPropertyValue(v).trim())")
        ok(got == want, f'without it, {sc} keeps its colours ({got})')
        pg.context.close()


def run(b, t):
    if wanted('focus'): focus(b, t)
    if wanted('erase'): erase(b, t)
    if wanted('zoom'): zoom(b, t)
    if wanted('contrast'): contrast(b, t)
