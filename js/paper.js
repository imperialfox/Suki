/* ===== Quick Till's paper and coins (Q49) =====
   What lies in the till drawer (gestures.js moves it, screens.js drawerCounts() says how full it is): worn notes held
   under a brushed steel clip, and worn coins lying in their cups, drawn on one canvas per compartment.
   - A note is a strip of 15 points held in the middle by its clip. The drawer's own speed and stops push the points and
     each note rests on the one under it, so a slow pull, a flick and a tap all look different. Nothing is a canned
     animation. New cash drops onto the pile. The numbers are the prototype's, which Ivan approved on Subtle
     (27 Dec 2026, "feels good, im happy with that").
   - Overflowing (from ₱50,000): loose notes at angles, a thicker stack, mounded coins and one rolled out of its cup.
     Shut, the ends of real notes show under the cash box (#tillPeek).
   - Smooth: the frame loop runs only while something moves, and the notes aren't drawn while the cash box covers them.
     Nothing here changes the layout.
   - Reduce Motion, or motion off: everything lies still, and is drawn once when it changes.
   - The pictures (img/, Suki's own drawings, never a real banknote's artwork) are fetched when the Till is first
     drawn, or once the app has settled, so they never hold up the launch. Until they're in, or if they can't be had,
     notes are plain colours, coins plain discs, and the buttons' and change row's money keeps its plain look
     (html.till-art turns the pictures on in app.css). */
const PAPER = {
  amount: 0.5, // how much it all moves: Subtle
  K: 19000, // stiffness between a note's points
  G: 30, // weight
  C: 7.5, // damping
  flutter: 8.5, // Hz
  wind: 15, // push from the drawer's speed
  jolt: 0.22, // push from its stops and starts
  maxLift: 13, // pt
  step: 0.004, // s, one step of the sums
  settle: 0.25, // s of quiet before the loop stops
  late: 22, // ms between frames: slower than this, the money gives way to the drawer (paperPace)
  behind: 38, // pt open: under this the notes are still behind the cash box
  prep: 350, // ms after the last change before a shut drawer's money is got ready
  preload: 2500, // ms after the app starts before the pictures are fetched, if the Till hasn't asked first
};
const PN = 15; // points along a note
const NOTE_INK = { 1000: ['#a6cfe6', '#0b4a5a'], 500: ['#f0cd58', '#3f4a12'], 100: ['#c9b2dc', '#3d2b60'], 50: ['#f2a59c', '#8a1b2c'] }; // --note-* in app.css
const COIN_R = { 20: 12.6, 10: 12.4, 5: 11.8, 1: 11.2, '25c': 9.6 };
// where each coin lies in its cup (across and down from the cup's middle), and which of its five drawings it uses
const COIN_LIE = [[-11, 9, 1], [11.5, 10, 2], [-1.5, 14.5, 0], [12, 16.5, 3], [-13, 16.5, 4]];
// overflowing: a mound that fills the cup, clear of the label, and one coin that has rolled out (by cup)
const COIN_MOUND = [[-12, 9, 1], [12, 9.5, 2], [0, 8, 4], [-16, 14, 3], [16, 14.5, 0], [-6, 13, 0], [7, 16, 2], [-1.5, 10.5, 1]];
const COIN_ROLLED = { 3: [35, 17, 1] };
// overflowing: where the notes that wouldn't fit under the clip ended up (across, up, turn)
const NOTE_LOOSE = {
  1000: [[-11, -7, -24], [13, -9, 19], [1, -11, -7]],
  500: [[12, -8, 23], [-12, -8, -16], [2, -11, 6]],
  100: [[-12, -9, -20], [12, -7, 25], [-1, -11, -8]],
  50: [[10, -9, -21], [-13, -7, 18], [4, -11, 9]],
};
// overflowing and shut: the notes caught under the cash box (note, place across, down, turn)
const NOTE_CAUGHT = [[1000, 0.125, 2, -6], [100, 0.355, 1.5, 7], [500, 0.6, 3, -4], [1000, 0.79, 0, 3], [50, 0.89, 2.5, -8]];

const clampTo = (x, a, b) => Math.max(a, Math.min(b, x));
// the same "random" every time, so each note and coin keeps its own look
const seeded = (s) => () => ((s = (s * 16807) % 2147483647) - 1) / 2147483646;

/* ----- the pictures ----- */
const ART = { notes: null, coins: null, asked: false };
function paperArt() {
  if (ART.asked) return;
  ART.asked = true;
  const get = (src) =>
    new Promise((ok, no) => {
      const i = new Image();
      i.onload = () => (i.decode ? i.decode().catch(() => {}) : Promise.resolve()).then(() => ok(i));
      i.onerror = no;
      i.src = src;
    });
  Promise.all(['img/till-notes.webp', 'img/till-coins.webp', 'img/till-change.webp'].map(get))
    .then(([n, c]) => {
      ART.notes = n;
      ART.coins = c;
      document.documentElement.classList.add('till-art');
      paperDraw(true);
    })
    .catch(() => {
      ART.asked = false; // no connection and no saved copy: plain money for now, asked for again next time
    });
}
window.addEventListener('load', () => setTimeout(paperArt, PAPER.preload));

/* ----- what's in the drawer ----- */
function newNote(v, j, drop) {
  const r = seeded(v * 7 + j * 131 + 11);
  for (let i = 0; i < 4; i++) r();
  const about = (a) => (r() * 2 - 1) * a;
  return {
    e: Float32Array.from({ length: PN }, (_, i) => (drop ? Math.abs(i - 7) * 1.5 : 0)), // each point's lift, pt
    v: new Float32Array(PN), // and its speed
    ox: about(2.4), rot: about(2.6), tilt: about(0.35), rip: 0.45 + r() * 0.6, ph: r() * 6.28, // how it lies
    side: [0.55 + r() * 0.75, 0.55 + r() * 0.75], fl: [r() * 6.28, r() * 6.28], yawK: about(1), // how each end catches the air
    s: 0, sv: 0, y: 0, yv: 0, // slip and twist under the clip
    n: 0.7 + r() * 0.6,
  };
}
const stacks = DRAWER_SLOTS.map((v) => ({ v, notes: [], cv: null, over: false }));
const cups = DRAWER_CUPS.map((k, ci) => ({
  k, n: 0, cv: null, over: false, sig: '',
  c: Array.from({ length: COIN_MOUND.length + 1 }, (_, j) => {
    const r = seeded(ci * 97 + j * 31 + 5);
    r();
    r();
    return { x: 0, xv: 0, y: 0, yv: 0, a: 0, av: 0, f: 0.6 + r() * 0.8, d: r() * 2 - 1 };
  }),
}));
const PM = { live: false, raf: 0, last: 0, h: 0, v: 0, dir: 0, t: 0, quiet: 0, dirty: true, idle: 0, key: '', turn: 0, every: 1, pace: null };

// a drawing layer over a compartment, in its own units (W across), centred in a wider iPad slot
function paperLayer(host, x, y, w, h, W) {
  let c = host.querySelector(':scope > canvas');
  const dpr = Math.min(3, Math.max(2, devicePixelRatio || 2)),
    k = Math.min(host.clientWidth / W, 1.12),
    off = (host.clientWidth - k * W) / 2,
    pw = Math.round(w * k * dpr),
    ph = Math.round(h * k * dpr);
  if (!c) host.appendChild((c = document.createElement('canvas')));
  if (c.width !== pw || c.height !== ph || c.off !== off) {
    c.off = off;
    c.width = pw;
    c.height = ph;
    c.style.cssText = 'left:' + (off + x * k) + 'px;top:' + y * k + 'px;width:' + w * k + 'px;height:' + h * k + 'px';
  }
  c.u = k * dpr;
  c.x0 = -x;
  c.y0 = -y;
  return c;
}
// match the fullness gauge. drop: new notes fall onto the pile. False when there's no drawer to fill
function paperSync(drop) {
  const tray = $('tillTray');
  if (!tray) return false;
  const k = drawerCounts(tillTotal());
  paperPeek(k.over); // on an iPhone on its side too, where there's no drawer
  if (!tray.clientWidth) return false;
  tray.querySelectorAll('.tslot').forEach((s, i) => {
    const st = stacks[i];
    st.cv = paperLayer(s, -14, -24, 108, 78, 80);
    st.over = k.over;
    st.notes.length = Math.min(st.notes.length, k.slots[i]);
    while (st.notes.length < k.slots[i]) st.notes.push(newNote(st.v, st.notes.length, drop && MOTION.on()));
  });
  tray.querySelectorAll('.tcup').forEach((s, i) => {
    const c = cups[i];
    c.cv = paperLayer(s, -14, -10, 96, 48, 68);
    c.over = k.over;
    c.n = k.cups[i] + (k.over && i in COIN_ROLLED ? 1 : 0);
    c.sig = '';
  });
  PM.key = JSON.stringify(k);
  return true;
}

/* ----- how it moves ----- */
const BEND = Array.from({ length: PN }, (_, i) => (Math.abs(i - 7) / 7) * 2.6);
const BSIN = BEND.map(Math.sin),
  BCOS = BEND.map(Math.cos);
// V and A: the drawer's speed and how hard it's stopping or starting. Returns how much is still moving
function paperPhysics(dt, V, A) {
  const { K, G, C, amount: g, step: h, maxLift } = PAPER,
    jolt = clampTo(Math.abs(A), 0, 26000) * PAPER.jolt,
    wind = clampTo(Math.abs(V), 0, 900) * PAPER.wind * (V < 0 ? 1.9 : 1),
    shove = clampTo(A, -9000, 9000);
  PM.dir += (clampTo(V / 260, -1, 1) - PM.dir) * Math.min(1, dt * 14);
  let moving = 0;
  for (let t = 0; t < dt; t += h) {
    const end = t + h >= dt;
    PM.t += h;
    for (const st of stacks) {
      const n = st.notes.length;
      for (let j = 0; j < n; j++) {
        const p = st.notes[j],
          { e, v } = p,
          q = n > 1 ? j / (n - 1) : 1, // the higher in the pile, the looser
          loose = (0.3 + 0.7 * q * q) * p.n * g;
        // each end flaps at its own rate
        for (let sd = 0; sd < 2; sd++) {
          const wave = PM.t * 6.283 * PAPER.flutter * (0.8 + 0.4 * p.side[sd]) + p.fl[sd],
            sn = Math.sin(wave) * 0.9,
            cs = Math.cos(wave) * 0.9,
            catches = loose * p.side[sd];
          for (let i = sd ? 7 : 0; i < (sd ? PN : 7); i++) {
            const au = Math.abs(i - 7) / 7;
            if (au < 0.2) {
              e[i] = v[i] = 0; // under the clip
              continue;
            }
            const l = i ? e[i - 1] : e[i],
              r = i < PN - 1 ? e[i + 1] : e[i];
            v[i] += (K * (l - 2 * e[i] + r) - G * e[i] - C * v[i] + catches * au * (jolt + wind * (1 + sn * BCOS[i] - cs * BSIN[i]))) * h;
          }
        }
        const below = j ? st.notes[j - 1].e : null;
        for (let i = 0; i < PN; i++) {
          let y = e[i] + v[i] * h;
          const under = below ? below[i] - 0.25 : -0.3; // a note can't pass through the one below
          if (y < under) {
            y = under;
            if (v[i] < 0) v[i] *= -0.12;
          }
          if (y > maxLift) {
            y = maxLift;
            if (v[i] > 0) v[i] = 0;
          }
          e[i] = y;
          if (end) moving += (Math.abs(v[i]) + Math.abs(y)) * 0.02;
        }
        // the whole note slips and twists a little under the clip
        const a = -shove * loose;
        p.sv += (a * 0.1 - 400 * p.s - 12 * p.sv) * h;
        p.s = clampTo(p.s + p.sv * h, -3.2, 3.2);
        p.yv += (a * 0.1 * p.yawK - 380 * p.y - 12 * p.yv) * h;
        p.y = clampTo(p.y + p.yv * h, -6, 6);
        if (end) moving += (Math.abs(p.sv) + Math.abs(p.yv)) * 0.05;
      }
    }
    for (const c of cups) {
      for (let j = 0; j < c.n; j++) {
        const o = c.c[j],
          a = -shove * g * o.f;
        o.yv += (a * 0.07 - 900 * o.y - 26 * o.yv) * h;
        o.y = clampTo(o.y + o.yv * h, -2.4, 2.4);
        o.xv += (a * 0.035 * o.d - 700 * o.x - 24 * o.xv) * h;
        o.x += o.xv * h;
        o.av += (a * 0.12 * o.d - 700 * o.a - 20 * o.av) * h;
        o.a += o.av * h;
        if (end) moving += Math.abs(o.yv) * 0.1;
      }
    }
  }
  return moving;
}

/* ----- how it's drawn ----- */
// a note's shape: the lift of its back and front edge at u (0 to 1 along it)
const ALONG = Array.from({ length: PN * 2 - 1 }, (_, i) => {
  const u = i / (PN * 2 - 2),
    w = Math.abs(2 * u - 1);
  return { u, w22: Math.pow(w, 2.2), near: Math.min(1, w * 2.4), dog: 3.4 * Math.pow(Math.max(0, (u - 0.8) / 0.2), 2) };
});
const SHAPES = Array.from({ length: TILL_FULL.overSheets + 1 }, () => ALONG.map(() => [0, 0, 0])); // one each, and one for the peek
function noteShape(P, p, amp, top, dir) {
  ALONG.forEach(({ u, w22, near, dog }, i) => {
    const a = i >> 1,
      e = i & 1 ? (p.e[a] + p.e[a + 1]) / 2 : p.e[a],
      rest = amp * w22 * (1 + p.tilt * (2 * u - 1)) + p.rip * Math.sin(u * 7 + p.ph) * near,
      o = P[i];
    o[0] = u;
    o[1] = rest + e * (0.82 - 0.3 * dir);
    o[2] = rest * 0.96 + e * (0.82 + 0.38 * dir) + p.rip * 0.4 * Math.sin(u * 11 + p.ph * 2) + (top ? dog : 0); // the top note's corner is dog-eared
  });
  return P;
}
const NOTE_H = 25.5,
  NOTE_W = 66;
const noteX = (u, z) => 33 + (u - 0.5) * NOTE_W * (1 - Math.max(0, z) * 0.0055); // a lifted end draws in
// the note's colour, already darkened, so it's one fill and not two
const SHADED = {};
function shaded(v, a) {
  const k = v + '|' + a;
  if (!SHADED[k]) {
    const c = [1, 3, 5].map((i) => parseInt(NOTE_INK[v][0].slice(i, i + 2), 16)),
      d = [30, 20, 40];
    SHADED[k] = 'rgb(' + c.map((n, i) => Math.round(n * (1 - a) + d[i] * a)) + ')';
  }
  return SHADED[k];
}
// a note's printed face at the size it's drawn, made once: shrinking the big picture for every strip is slow
const FACES = {};
function noteFace(v, u) {
  const w = Math.round(NOTE_W * u),
    h = Math.round(NOTE_H * u);
  let c = FACES[v];
  if (c && c.width === w) return c;
  c = FACES[v] = document.createElement('canvas');
  c.width = w;
  c.height = h;
  const x = c.getContext('2d');
  x.imageSmoothingQuality = 'high';
  x.drawImage(ART.notes, 0, DRAWER_SLOTS.indexOf(v) * 204, 528, 204, 0, 0, w, h);
  return c;
}
function noteOutline(x, P, dy, by) {
  const N = P.length - 1;
  x.beginPath();
  x.moveTo(noteX(0, P[0][1]), dy - P[0][1]);
  for (let i = by; i <= N; i += by) x.lineTo(noteX(P[i][0], P[i][1]), dy - P[i][1]);
  for (let i = N; i >= 0; i -= by) x.lineTo(noteX(P[i][0], P[i][2]), NOTE_H - P[i][2] + dy);
  x.closePath();
}
// one note, already placed. printed: its face shows; gap: how far it stands off the one below; by: how fine the bend is
function drawNote(x, P, v, printed, shade, gap, by) {
  noteOutline(x, P, 0.7 + Math.min(3, gap * 0.5), 2);
  x.fillStyle = 'rgba(20,16,30,' + (0.2 - Math.min(0.09, gap * 0.02)).toFixed(2) + ')';
  x.fill();
  noteOutline(x, P, 0, printed ? 1 : 2);
  x.fillStyle = shaded(v, printed ? 0 : shade);
  x.fill();
  if (printed) {
    // the printed face, bent in strips
    if (ART.notes) {
      const face = noteFace(v, x.canvas.u || 2),
        m = x.getTransform();
      for (let i = 0; i < P.length - 1; i += by) {
        const [u0, b0, f0] = P[i],
          [u1, b1] = P[i + by],
          xa = noteX(u0, b0);
        x.transform(noteX(u1, b1) - xa, b0 - b1, 0, NOTE_H - f0 + b0, xa, -b0);
        x.drawImage(face, u0 * face.width, 0, (u1 - u0) * face.width, face.height, 0, 0, 1.015, 1);
        x.setTransform(m);
      }
    }
    // light from the top left, by the note's own slope, as one soft gradient along it
    const g = x.createLinearGradient(0, 0, NOTE_W, 0);
    for (let i = 1; i < P.length - 1; i += by > 2 ? 9 : 3) {
      const a = P[i - 1],
        b = P[i + 1],
        l = clampTo((-(b[1] + b[2] - a[1] - a[2]) / 2 / ((b[0] - a[0]) * NOTE_W)) * 0.62 - shade, -0.42, 0.5);
      g.addColorStop(P[i][0], l > 0 ? 'rgba(255,255,255,' + l.toFixed(3) + ')' : 'rgba(18,10,40,' + (-l * 0.8).toFixed(3) + ')');
    }
    noteOutline(x, P, 0, 1);
    x.fillStyle = g;
    x.fill();
  }
  x.strokeStyle = NOTE_INK[v][1];
  x.globalAlpha = 0.42;
  x.lineWidth = 0.28;
  x.stroke();
  x.globalAlpha = 1;
  if (!printed) return;
  // the lit front edge
  x.beginPath();
  P.forEach((o, i) => x[i ? 'lineTo' : 'moveTo'](noteX(o[0], o[2]), NOTE_H - o[2] - 0.25));
  x.strokeStyle = 'rgba(255,255,255,.42)';
  x.lineWidth = 0.3;
  x.stroke();
}
const stops = (g, list) => (list.forEach((s) => g.addColorStop(...s)), g);
const raised = (p) => Math.max(p.e[0], p.e[PN - 1]) > 1.2 || Math.abs(p.y) > 1.5;
function drawStack(st) {
  const c = st.cv,
    n = st.notes.length;
  if (!c) return;
  const x = c.getContext('2d'),
    turn = Math.PI / 180,
    base = () => x.setTransform(c.u, 0, 0, c.u, c.x0 * c.u, c.y0 * c.u);
  x.setTransform(1, 0, 0, 1, 0, 0);
  x.clearRect(0, 0, c.width, c.height);
  if (!n) return;
  const loose = st.over ? 3 : 0,
    m = n - loose, // the notes the clip holds
    thick = 0.5 + (st.over ? 0.95 : 0.75) * m;
  // the pile's shadow on the slot's floor
  base();
  x.translate(0, 36);
  x.scale(1, 0.17);
  x.fillStyle = stops(x.createRadialGradient(40, 0, 2, 40, 0, 36), [[0, 'rgba(0,0,0,.5)'], [0.75, 'rgba(0,0,0,.34)'], [1, 'rgba(0,0,0,0)']]);
  x.fillRect(0, -36, 80, 72);
  let prev = null;
  st.notes.forEach((p, j) => {
    const out = j < loose,
      q = out ? 0.9 : m > 1 ? (j - loose) / (m - 1) : 1,
      top = j === n - 1,
      P = noteShape(SHAPES[j], p, out ? 3.2 : 0.3 + (3.7 + (st.over ? 2.6 : 0)) * q, top, PM.dir),
      N = P.length - 1,
      gap = prev ? Math.max(0, (P[0][1] - prev[0][1] + P[N][1] - prev[N][1]) / 2) : 1;
    base();
    if (out) {
      const [lx, ly, lr] = NOTE_LOOSE[st.v][j];
      x.translate(40 + lx, 20.6 + ly + p.s * 1.5);
      x.rotate((lr + p.y * 1.6) * turn);
    } else {
      x.translate(40, 20.6 - thick * q + p.s);
      x.rotate((p.rot * (top ? 0.35 : st.over ? 1.7 : 1) + p.y) * turn);
    }
    x.translate(-33 + (top || out ? 0 : p.ox * (st.over ? 1.6 : 1)), -9);
    const printed = out || top || (j === n - 2 && raised(st.notes[n - 1])); // only the faces that can be seen
    drawNote(x, P, st.v, printed, out ? 0.1 : printed ? 0 : j % 2 ? 0.17 : 0.05, out ? 1.5 : gap, out ? 7 : 2);
    prev = out ? null : P;
  });
  // the clip: plain brushed steel
  base();
  const y = 11 - thick,
    up = st.over ? 6 : 0,
    bar = (a, b, w, h, r, f) => {
      x.beginPath();
      if (x.roundRect) x.roundRect(a, b, w, h, r);
      else x.rect(a, b, w, h);
      x.fillStyle = f;
      x.fill();
    };
  bar(38.7, -3 - up, 5, y + 19 + up, 1.5, 'rgba(0,0,0,.25)');
  bar(37.5, -4 - up, 5, y + 19 + up, 1.5, stops(x.createLinearGradient(37.5, 0, 42.5, 0), [[0, '#6f6d6a'], [0.35, '#c9c6c0'], [0.6, '#a9a6a1'], [1, '#64625f']]));
  bar(28.3, y + 13.3, 24, 5, 2.5, 'rgba(0,0,0,.28)');
  bar(28, y + 12, 24, 4.6, 2.3, stops(x.createLinearGradient(0, y + 12, 0, y + 16.6), [[0, '#d9d6d0'], [0.45, '#b3b0aa'], [1, '#7c7a76']]));
}
// a coin's soft shadow, drawn once and stamped
let coinShadow = null;
function shadowStamp() {
  if (coinShadow) return coinShadow;
  coinShadow = document.createElement('canvas');
  coinShadow.width = coinShadow.height = 96;
  const x = coinShadow.getContext('2d');
  x.fillStyle = stops(x.createRadialGradient(48, 48, 26, 48, 48, 47), [[0, 'rgba(0,0,0,.6)'], [1, 'rgba(0,0,0,0)']]);
  x.fillRect(0, 0, 96, 96);
  return coinShadow;
}
function drawCup(c, ci) {
  const v = c.cv;
  if (!v) return;
  const sig = c.n + (c.over ? 'o' : '') + (ART.coins ? 'p' : '') + c.c.slice(0, c.n).map((o) => '|' + Math.round(o.x * 12) + ',' + Math.round(o.y * 12) + ',' + Math.round(o.a * 5)).join('');
  if (sig === c.sig) return; // nothing moved: leave it
  c.sig = sig;
  const x = v.getContext('2d'),
    r = COIN_R[c.k],
    s = r * 2.08,
    rolled = c.over && COIN_ROLLED[ci];
  x.setTransform(1, 0, 0, 1, 0, 0);
  x.clearRect(0, 0, v.width, v.height);
  x.imageSmoothingQuality = 'high';
  for (let i = 0; i < c.n; i++) {
    const j = rolled ? (i + c.n - 1) % c.n : i, // the coin that rolled out lies lowest, so it's drawn first
      L = c.over ? (j === COIN_MOUND.length ? rolled : COIN_MOUND[j]) : COIN_LIE[j],
      o = c.c[j],
      mirror = !c.over && ci % 2 ? -1 : 1;
    x.setTransform(v.u, 0, 0, v.u, v.x0 * v.u, v.y0 * v.u);
    x.translate(34 + L[0] * mirror + o.x, L[1] + 1 + o.y);
    x.drawImage(shadowStamp(), 0.6 - r * 1.18, 1.9 - r * 0.99, r * 2.36, r * 1.98);
    x.rotate((o.a * Math.PI) / 180);
    if (ART.coins) x.drawImage(ART.coins, ci * 136, ((L[2] + ci) % 5) * 136, 136, 136, -s / 2, -s / 2, s, s);
    else {
      x.beginPath();
      x.ellipse(0, 0, r * 0.95, r * 0.8, 0, 0, 7);
      x.fillStyle = ci ? '#b9b5ad' : '#b08a55';
      x.fill();
    }
  }
}
// overflowing with the drawer shut: the ends of real notes, caught under the cash box
function paperPeek(over) {
  const c = $('tillPeek') && $('tillPeek').querySelector('canvas'),
    w = c ? c.clientWidth : 0;
  if (!over || !w || (c.w === w && c.art === !!ART.notes)) return;
  const dpr = Math.min(3, Math.max(2, devicePixelRatio || 2)),
    k = 0.94 * dpr,
    x = c.getContext('2d');
  c.w = w;
  c.u = k;
  c.art = !!ART.notes;
  c.width = w * dpr;
  c.height = 22 * dpr;
  NOTE_CAUGHT.forEach(([v, at, dy, rot], i) => {
    const p = newNote(v, i + 3);
    p.rip = 0.9;
    x.setTransform(k, 0, 0, k, w * at * dpr, (13.5 + dy) * dpr);
    x.rotate((rot * Math.PI) / 180);
    x.translate(-33, -NOTE_H);
    drawNote(x, noteShape(SHAPES[SHAPES.length - 1], p, 1.5, i % 2, 0), v, true, 0, 1.6, 2);
  });
  // the cash box's shadow on them
  x.setTransform(dpr, 0, 0, dpr, 0, 0);
  x.globalCompositeOperation = 'source-atop';
  x.fillStyle = stops(x.createLinearGradient(0, 5, 0, 15), [[0, 'rgba(10,8,25,.6)'], [1, 'rgba(10,8,25,0)']]);
  x.fillRect(0, 0, w, 22);
  x.globalCompositeOperation = 'source-over';
}
function paperPaint() {
  const all = !PM.live || PM.dirty,
    turn = (i) => all || (PM.turn + i) % PM.every === 0;
  PM.turn++;
  if (DR.h > PAPER.behind || all) stacks.forEach((st, i) => turn(i) && drawStack(st));
  PM.dirty = false;
  cups.forEach((c, i) => turn(i) && drawCup(c, i));
}
// the drawer itself must never stutter, so on a device that can't keep up, the notes and coins give way first: each is
// drawn every second frame, or every fourth. Only if that helps: where frames are slow for another reason (Low Power
// Mode's 30 a second) it goes straight back to drawing them all
function paperPace(gap) {
  const p = PM.pace;
  p.sum += gap;
  if (++p.n < 4) return;
  const now = p.sum / p.n;
  p.sum = p.n = 0;
  if (p.was && now > p.was * 0.85) {
    PM.every /= 2;
    p.stop = true;
  }
  p.was = 0;
  if (p.stop || now < PAPER.late || PM.every >= 4) return;
  p.was = now;
  PM.every *= 2;
}

/* ----- when it runs ----- */
function paperStep(dt) {
  if (dt < 0.0005) return;
  const V = clampTo((DR.h - PM.h) / dt, -2600, 2600),
    A = clampTo((V - PM.v) / dt, -30000, 30000);
  PM.h = DR.h;
  PM.v = V;
  const moving = paperPhysics(dt, V, A);
  paperPaint();
  PM.quiet = moving < 0.35 && Math.abs(V) < 2 ? PM.quiet + dt : 0;
  const shut = DR.h <= 0 && !DR.open && !DR.raf && !DR.drag;
  if (PM.quiet > PAPER.settle || (shut && PM.quiet > 0.05)) PM.live = false;
}
function paperFrame(now) {
  const real = PM.last ? Math.min(0.05, (now - PM.last) / 1000) : 1 / 60;
  if (PM.last) paperPace(now - PM.last);
  PM.last = now;
  paperStep(real / (MOTION.speed() || 1));
  PM.raf = PM.live ? requestAnimationFrame(paperFrame) : 0;
}
function paperWake() {
  if (PM.live || !paperSync()) return;
  Object.assign(PM, { live: true, quiet: 0, last: 0, v: 0, every: Math.max(1, PM.every / 2), pace: { sum: 0, n: 0, was: 0, stop: false } });
  PM.raf = requestAnimationFrame(paperFrame);
}
// the drawer is about to move from `from` (gestures.js drawerSet)
function paperMoved(from) {
  if (MOTION.on()) {
    if (!PM.live) PM.h = from;
    paperWake();
  } else if (from < 1 && DR.h >= 1) paperDraw(); // still, so once is enough
}
// the cash handed over changed (events.js fillDrawer)
function paperFill() {
  if (PM.key === JSON.stringify(drawerCounts(tillTotal()))) return; // it looks the same
  if (DR.h > 1) {
    if (!paperSync(true)) return;
    PM.dirty = true;
    paperPaint();
    if (MOTION.on()) paperWake();
    return;
  }
  // shut, nothing in it can be seen: only the peek is wanted now. The rest is got ready once the typing stops, so
  // opening it has nothing to catch up on
  PM.dirty = true;
  paperPeek(tillOverloaded());
  paperPrep();
}
function paperPrep() {
  clearTimeout(PM.idle);
  PM.idle = setTimeout(() => {
    if (!PM.live && DR.h < 1 && PM.dirty) paperDraw();
  }, PAPER.prep);
}
// draw it all as it stands
function paperDraw(fresh) {
  if (fresh) PM.dirty = true;
  if (paperSync()) paperPaint();
}
// a redraw of the page: whatever was moving stops, and the new drawer is got ready (ui.js render())
function paperReset() {
  cancelAnimationFrame(PM.raf);
  Object.assign(PM, { live: false, raf: 0, h: 0, v: 0, dir: 0, dirty: true, key: '' });
  stacks.forEach((st) => {
    st.cv = null;
    st.notes.forEach((p) => {
      p.e.fill(0);
      p.v.fill(0);
      p.s = p.sv = p.y = p.yv = 0;
    });
  });
  cups.forEach((c) => {
    c.cv = null;
    c.c.forEach((o) => Object.assign(o, { x: 0, xv: 0, y: 0, yv: 0, a: 0, av: 0 }));
  });
}
function paperTill() {
  paperArt();
  paperPeek(tillOverloaded());
  paperPrep();
}
// Chrome draws a tilted layer soft, so there the drawer is drawn at the screen's own sharpness and scaled back
// (app.css, html.crisp). Safari has no need of it
function paperCrisp() {
  const z = /Chrome\//.test(navigator.userAgent) ? clampTo(Math.round(devicePixelRatio || 1), 1, 3) : 1;
  document.documentElement.classList.toggle('crisp', z > 1);
  document.documentElement.style.setProperty('--z', z);
}
paperCrisp();
window.addEventListener('resize', () => {
  paperCrisp();
  if (U.tab === 'till') paperDraw(true);
});
