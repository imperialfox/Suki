"""Q31 · a slow start never loses data. The audit's slow-storage case (F1, M01), kept: Suki's storage takes 4 s to answer
after a reload, longer than the launch screen waits (BOOT.CAP, 0.25 s since Q44). Home must say it's loading, not that nothing is
spent; a purchase logged meanwhile is added to the loaded ones, never saved over them; the open tab redraws when the
data lands; and a restore or Erase changes nothing until then.
Q44 · the converter first: it works meanwhile on the copy of the last rate ('suki:rateSeen'), and the totals and Recent
fill in around a box being typed in."""
import datetime as dt
from harness import BROWSER, RATE, READ, SEED, day, ready, sample

# 'test:slowdb' (milliseconds): reads from Suki's storage answer only once that long has passed since the page started
# and the test has called __releaseReads() (or after 20 s), as on a phone just restarted. Waiting for the test as well
# keeps a slower machine from running out the delay before the checks. Storage itself opens at once and writes go
# straight in, so on 2.33 a save in that time replaced the stored list (4 purchases became 1)
SLOW = """(()=>{let ms=0;try{ms=+localStorage.getItem('test:slowdb')||0}catch(e){}if(!ms)return;
 let open=false;const q=[],go=()=>{open=true;q.splice(0).forEach(f=>f())};
 window.__releaseReads=()=>setTimeout(go,Math.max(0,ms-performance.now()));setTimeout(go,20000);
 const get=IDBObjectStore.prototype.get;
 IDBObjectStore.prototype.get=function(){const r=get.apply(this,arguments);
  if(open||this.transaction.db.name!=='suki-db')return r;
  let fn=null;Object.defineProperty(r,'onsuccess',{configurable:true,get(){return fn},set(f){fn=f}});
  r.addEventListener('success',e=>{const f=()=>fn&&fn.call(r,e);open?f():q.push(f)});return r}})()"""
# counts every moment Home's empty state shows, from when the launch screen has gone
WATCH = """()=>{window.__empty=0;setInterval(()=>{const a=document.getElementById('app');if(a&&/Nothing spent yet|No purchases yet/.test(a.innerText))window.__empty++},50)}"""


def landed(pg):
    """Let the held reads answer (no sooner than 4 s after the reload) and wait for the data to land."""
    pg.evaluate("__releaseReads()")
    pg.wait_for_function("READY", timeout=15000)


def slow_reload(pg, ms=4000):
    pg.evaluate(f"localStorage.setItem('test:slowdb','{ms}')")
    pg.reload()
    ready(pg, loaded=False)
    pg.evaluate(WATCH)


def run(b, t):
    ok = t.ok
    pg = t.page(b, w=375, h=812, init=SLOW)
    ok(pg.evaluate("READY&&D.purchases.length") == 4, 'a normal start loads the 4 saved purchases at once')

    # 1. Home while loading, and a purchase logged meanwhile
    slow_reload(pg)
    ok(pg.evaluate("!READY"), 'the launch screen goes before the slow storage has answered')
    ok(pg.locator('.sumcard.loading').count() == 1 and 'Loading your purchases' in pg.inner_text('.sumcard'),
       'Home’s card says it’s loading your purchases')
    ok('Nothing spent yet' not in pg.inner_text('#app') and 'No purchases yet' not in pg.inner_text('#app'),
       'and never shows the empty state while loading')
    r = pg.evaluate("async()=>{window.__held=null;save('purchases').then(ok=>window.__held=ok);const safe=await keepSafetyCopy('erase');await new Promise(r=>setTimeout(r,200));return [READY,window.__held,safe]}")
    ok(r[0] is False and r[1] is None, 'a save while loading is held, not written')
    ok(r[2] is False, 'a restore or Erase can’t start while loading, so nothing changes')
    pg.fill('#home-item', 'Halo-halo'); pg.fill('#home-price', '95'); pg.click('form[data-form=home] .cta')
    pg.wait_for_function("D.purchases.some(p=>p.item==='Halo-halo')")
    ok(pg.evaluate("!READY&&D.purchases.length===1"), 'a purchase is logged while still loading')
    t.shot(pg, 'loading-375-light')
    landed(pg)
    pg.wait_for_function("window.__held===true", timeout=5000)
    ok(True, 'and answers once the real save has happened')
    pg.wait_for_function("!document.querySelector('.sumcard.loading')", timeout=5000)
    ok(pg.evaluate("D.purchases.length") == 5 and pg.evaluate("D.purchases[0].item") == 'Halo-halo',
       'when the data lands, the purchase logged meanwhile is added to the 4 saved ones, newest first')
    ok(pg.locator('.sumcard .door').count() == 2 and '₱3,301.50' in pg.inner_text('.sumcard'), 'and Home redraws with the full total')
    ok(pg.evaluate("window.__empty") == 0, 'Home never showed the empty state on the way')
    ok(len(pg.evaluate(READ, 'purchases')) == 5, 'storage holds all 5')
    pg.evaluate("localStorage.removeItem('test:slowdb')")
    pg.reload(); ready(pg)
    items = pg.evaluate("D.purchases.map(p=>p.item)")
    ok(len(items) == 5 and 'Halo-halo' in items and 'Chickenjoy bucket' in items, 'after a reload: 4 saved purchases plus 1 logged during the delay are 5')

    # 2. Undo while loading takes it back out, and nothing is added twice
    slow_reload(pg)
    pg.fill('#home-item', 'Taho'); pg.fill('#home-price', '20'); pg.click('form[data-form=home] .cta')
    pg.wait_for_function("D.purchases.some(p=>p.item==='Taho')")
    pg.evaluate("()=>{undoSave(D.purchases.find(p=>p.item==='Taho').id)}")
    ok(pg.evaluate("!READY"), 'Undo while still loading')
    landed(pg)
    pg.wait_for_timeout(300)
    items = pg.evaluate("D.purchases.map(p=>p.item)")
    ok(len(items) == 5 and 'Taho' not in items and len(pg.evaluate(READ, 'purchases')) == 5, 'Undo while loading leaves the 5, with no copy')

    # 3. The open tab redraws when the data lands: Spending, and Home while a box has the cursor
    slow_reload(pg)
    pg.evaluate("go('spending')")
    landed(pg)
    pg.wait_for_function("document.getElementById('app').innerText.includes('Chickenjoy bucket')", timeout=5000)
    ok(True, 'Spending, opened while loading, redraws with your purchases when they land')
    pg.evaluate("go('home')")
    slow_reload(pg)
    pg.focus('#home-item'); pg.keyboard.type('Ube')
    landed(pg)
    pg.wait_for_function("!document.querySelector('.sumcard.loading')", timeout=5000)
    ok(pg.input_value('#home-item') == 'Ube' and pg.evaluate("document.activeElement.id") == 'home-item',
       'typing while the data lands keeps the cursor and what was typed')
    pg.keyboard.type(' halaya')
    ok(pg.input_value('#home-item') == 'Ube halaya', 'and typing carries on in the same box')

    # 4. A price note and a learned word added while loading are kept too
    slow_reload(pg)
    pg.evaluate("""()=>{D.observations.push({id:'oq',itemId:'bigas',itemName:'Bigas',price:50,date:localISO(),location:'',venue:'',note:''});
      D.learned.push({id:'kalesa',word:'kalesa',category:'Transport',label:'kalesa'});save('observations','learned')}""")
    ok(pg.evaluate("!READY"), 'a price note and a learned word added while still loading')
    landed(pg)
    pg.wait_for_timeout(300)
    ok(pg.evaluate("D.observations.length") == 3 and len(pg.evaluate(READ, 'observations')) == 3, 'a price note added while loading joins the 2 saved ones')
    ok(pg.evaluate("D.learned.some(w=>w.word==='kalesa')") and any(w['word'] == 'kalesa' for w in pg.evaluate(READ, 'learned')), 'and so does a learned word')
    pg.evaluate("localStorage.removeItem('test:slowdb')")
    pg.context.close()

    # 5. Dark mode screenshot of the loading line, for the phone check's comparison
    pg = t.page(b, w=375, h=812, sc='dark', init=SLOW)
    slow_reload(pg)
    t.shot(pg, 'loading-375-dark')
    landed(pg)
    pg.context.close()

    converter_first(b, t)


SEEN = "JSON.parse(localStorage.getItem('suki:rateSeen')||'null')"
# when the converter on Tools first showed 100 pounds in pesos with the launch screen on its way out, in ms since the page started
FIRST = """window.__conv=0;new MutationObserver(()=>{if(__conv)return;const o=document.getElementById('tconv-out'),s=document.getElementById('splash');
 if(o&&/7,412/.test(o.textContent)&&(!s||s.classList.contains('out')))__conv=performance.now()}).observe(document,{subtree:true,childList:true,attributes:true});"""
OFFLINE = "if(localStorage.getItem('test:offline'))Object.defineProperty(navigator,'onLine',{get:()=>false})"
CONV = {'v': 1, 'conv': {'top': 'gbp', 'last': 'gbp', 'v': '100'}}


def ago(hours):
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=hours)).isoformat()


def rate(value, hours):
    return {'value': value, 'date': day(0), 'cachedAt': ago(hours), 'source': 'Frankfurter (ECB)'}


def seed(pg, data, seen=None, **ls):
    """Suki's storage and the copy of the rate, as an earlier launch would have left them."""
    import json
    keep = {'suki:onboard': json.dumps({'welcome': True, 'tips': False, 'seen': {}}), 'suki:tools': json.dumps(CONV), **ls}
    if seen is not None: keep['suki:rateSeen'] = seen if isinstance(seen, str) else json.dumps(seen)
    pg.evaluate(SEED, dict(data, __ls={k: v for k, v in keep.items() if v is not None}))


def converter_first(b, t):
    ok = t.ok
    asked = []
    pg = t.page(b, w=375, h=812, init=';'.join((SLOW, FIRST, OFFLINE)), rate_opts={'log': asked})

    # 6. The converter before the data
    ok(pg.evaluate(SEEN)['value'] == RATE and pg.evaluate(SEEN) == pg.evaluate("D.rate"), 'loading a rate keeps a copy of it in suki:rateSeen')
    ok('rateSeen' not in pg.evaluate("backupJSON(new Date())"), 'which isn’t in backups')
    seed(pg, sample(), rate(RATE, 1))
    slow_reload(pg)
    pg.wait_for_function("__conv>0")
    took = pg.evaluate("__conv")
    ok(took < 1000 and pg.evaluate("!READY"), f'with storage held back 4 s, the converter gives the right answer {took:.0f} ms after the page starts (2.45 waited 2.5 s for no rate)')
    pg.fill('#tconv-in', '200')
    ok('14,824' in pg.inner_text('#tconv-out') and pg.evaluate("!READY"), 'and works out what’s typed, still before the data')
    pg.evaluate("document.activeElement.blur()")

    # 7. The data lands around the box being typed in: the box itself is never replaced
    def typing(pg, box, size):
        slow_reload(pg, 1000)
        top = "s=>document.querySelector(s).getBoundingClientRect().top"
        rest = pg.evaluate("s=>{const e=document.querySelector(s);e.focus();e.__mine=1;window.__blurs=0;e.addEventListener('blur',()=>__blurs++);return e.getBoundingClientRect().top}", box)
        pg.keyboard.type('12'); pg.keyboard.press('ArrowLeft')
        # measured once typed: a longer amount takes a smaller size (fitConv), which in WebKit moves the box by itself
        before = pg.evaluate(top, box)
        val, caret = pg.input_value(box), pg.evaluate("document.activeElement.selectionStart")
        landed(pg)
        pg.wait_for_function("!document.querySelector('.sumcard.loading')", timeout=5000)
        ok('₱3,206.50' in pg.inner_text('.sums') and 'Chickenjoy bucket' in pg.inner_text('#app') and 'Loading your' not in pg.inner_text('#app'),
           f'{size}, {box}: the totals and Recent fill in while it has the cursor')
        ok(pg.evaluate("s=>{const e=document.querySelector(s);return !!e.__mine&&document.activeElement===e&&__blurs===0}", box) and pg.input_value(box) == val
           and pg.evaluate("document.activeElement.selectionStart") == caret, f'{size}, {box}: the box is untouched, cursor and all')
        after = pg.evaluate(top, box)
        ok(abs(after - before) < 1, f'{size}, {box}: and hasn’t moved ({rest:.1f} px down at rest, {before:.1f} typed in, {after:.1f} with the data in)')
        pg.keyboard.type('3')
        ok(pg.input_value(box) == val[:caret] + '3' + val[caret:], f'{size}, {box}: typing carries on')
        ok(pg.locator('.nudge, .quietline').count() == 0, f'{size}, {box}: the backup reminder waits')
        pg.evaluate("document.activeElement.blur()")
        pg.wait_for_selector('.nudge, .quietline', timeout=5000)
        ok(pg.evaluate("s=>!document.querySelector(s).__mine", box), f'{size}, {box}: and comes with the full redraw once the box is left')
        ok(pg.locator('#app .sums').count() == 1 and pg.locator('#app .grp.tiled').count() == 1 and pg.locator('#app [data-name="undefined"]').count() == 0, f'{size}, {box}: with one of everything')

    seed(pg, sample(), rate(RATE, 1))
    typing(pg, '#tconv-in', 'iPhone')
    seed(pg, sample(), rate(RATE, 1))
    typing(pg, '#home-price', 'iPhone')
    ip = t.page(b, w=1180, h=820, init=SLOW)
    seed(ip, sample(), rate(RATE, 1))
    typing(ip, '#tconv-in', 'iPad')
    ip.context.close()

    # 8. The copy never replaces a newer saved rate
    waited = []

    def start(data, seen, **ls):
        seed(pg, data, seen, **ls)
        del asked[:]
        slow_reload(pg, 500)
        early = pg.evaluate("D.rate&&D.rate.value")
        # nothing fetched yet, unless a slow machine has already run past BOOT.KNOW
        waited.append(pg.evaluate("performance.now()") > 2400 or not asked)
        landed(pg)
        pg.wait_for_timeout(300)
        saved = pg.evaluate(READ, 'rate')
        return early, pg.evaluate("D.rate&&D.rate.value"), saved and saved['value'], (pg.evaluate(SEEN) or {}).get('value')

    d = sample()
    d['rate'] = rate(75, 1)
    ok(start(d, rate(70, 5)) == (70, 75, 75, 75), 'an older copy gives way to the saved rate when it lands, and is brought up to date')
    ok('7,500' in pg.inner_text('#tconv-out'), 'and the converter’s answer follows')
    d['rate'] = rate(75, 5)
    ok(start(d, rate(70, 1)) == (70, 70, 70, 70), 'a newer copy (a save that never finished) is kept and saved')
    d['rate'] = rate(75, 1)
    for bad, why in (('{not json', 'unreadable'), ('{"value":70}', 'undated'), ('{"value":-1,"cachedAt":"2026-12-22T10:00:00Z"}', 'impossible')):
        ok(start(d, bad, **{'test:offline': '1'}) == (None, 75, 75, 75), f'an {why} copy isn’t used, and the saved rate replaces it')
    start(d, None)
    ok(waited[-1], 'with no copy, the saved rate is waited for before a new one is fetched')

    # 9. What used to start with the data already in still happens on a slow start
    d = sample()
    d['purchases'][1].update(rateAtPurchase=70, gbpAtPurchase=0.19, rateEstimated=True)
    start(d, rate(RATE, 1))
    pg.wait_for_function("!D.purchases.some(p=>p.rateEstimated)", timeout=5000)
    ok(True, 'an “estimated” purchase gets its day’s rate once the data lands')
    seed(pg, sample(), rate(RATE, 1), **{'suki:onboard': '{"welcome":false,"tips":false,"seen":{}}'})
    slow_reload(pg, 1500)
    pg.wait_for_timeout(400)
    ok(pg.evaluate("!READY&&!U.sheet"), 'the welcome doesn’t show while it isn’t known whether anything is saved')
    pg.evaluate("exportBackup()")
    pg.wait_for_timeout(500)
    ok(pg.evaluate("U.sheet==='backup'&&!U.sd.file"), 'a backup isn’t made before the data is in')
    landed(pg)
    pg.wait_for_function("U.sd.file", timeout=5000)
    ok(pg.evaluate("U.sd.file.text().then(x=>JSON.parse(x).purchases.length)") == 4, 'and then holds all 4 purchases')
    pg.evaluate("closeSheet()"); pg.wait_for_timeout(500)
    ok(pg.evaluate("!U.sheet"), 'nor does the welcome show once they’re in')

    # 10. Erase clears the copy with the rate
    pg.evaluate("localStorage.removeItem('test:slowdb');eraseYes()")
    pg.wait_for_function("!localStorage.getItem('suki:rateSeen')", timeout=5000)
    ok(pg.evaluate("D.rate") is None, 'Erase clears the copy with the rate')
    pg.context.close()
