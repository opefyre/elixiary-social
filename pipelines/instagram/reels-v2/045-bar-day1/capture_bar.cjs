// 045 the bar, day 1 (adapted from 044): REAL 3D camera through the live WebGL bar (elixiary.com/the-bar), read-only.
// three.js r170 is reached through its own devtools hook (window.__THREE_DEVTOOLS__ 'observe' events → the WebGLRenderer);
// renderer.render is wrapped so every perspective render uses OUR camera pose; time (performance.now, Date.now, rAF) is
// virtual, so each frame is stepped exactly 1/30 s (or 1/30/N for shutter sub-frames). Non-GET requests are aborted.
// usage: node capture_bar.cjs <outdir> [--from s] [--to s] [--every n] [--scale k] [--noblur]
// writes <outdir>/f%05d_<k>.png (k = sub-frame) and tracks.json (screen x,y of the anchors per frame) into this folder.
const puppeteer = require('/Users/aboshifb/Desktop/Personal/Projects/elixiary-social/.tools/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const OUT = process.argv[2]; const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? +process.argv[i + 1] : d; };
const TLv = JSON.parse(fs.readFileSync(path.join(__dirname, 'vo/timeline.json'))), SP = Object.fromEntries(TLv.lines.map(l => [l.id, l.speech]));
const FPS = 30, END = Math.round((SP.s07[1] + 0.6 + 1.15) * 100) / 100, FROM = arg('--from', 0), TO = arg('--to', END), EVERY = arg('--every', 1), SC = arg('--scale', 1);
const NOBLUR = process.argv.includes('--noblur');
const W = 1080, H = 1920;

// ---- shot plan (camera keys on the voice: vo/timeline.json word stamps) ------------------------------------------------
// [t, position, look-at target, fov]. s01 slow push high over the seated crowd · s02 glide down past the left tables toward
// the counter · s03 Marlow behind the counter (order cards) · s04 crane left onto the regulars' table (drink + crown) ·
// s05 slow pull back + rise over the room · s06 push down into the empty end stool (light on) · s07 up to Marlow's face.
const K = [
  [0.00, [-1.6, 7.6, 10.8], [-5.6, 0.6, 0.2], 52],
  [2.90, [-3.4, 4.9, 5.8], [-6.2, 0.8, -0.4], 50],
  [4.20, [-3.9, 2.9, 3.4], [-3.0, 1.1, -2.2], 48],
  [5.30, [-2.4, 2.05, 0.9], [-0.4, 1.35, -3.5], 45],
  [7.60, [-1.9, 1.85, 0.2], [-0.25, 1.35, -3.55], 42],
  [8.85, [-3.9, 3.6, 0.9], [-4.9, 1.0, -2.4], 44],
  [10.10, [-6.6, 5.0, -0.4], [-7.6, 0.85, -1.75], 44],
  [12.00, [-6.9, 4.7, -0.7], [-7.65, 0.85, -1.75], 42],
  [14.60, [-3.0, 4.6, 6.0], [-3.6, 0.6, -0.8], 48],
  [17.26, [-0.6, 6.0, 9.0], [-1.6, 0.4, -0.9], 50],
  [19.96, [-0.25, 1.50, 0.55], [-0.5, 0.74, -2.0], 42],
  [20.56, [-0.20, 1.42, 0.35], [-0.5, 0.80, -2.0], 41],
];
// monotone (PCHIP) map time → key index, then centripetal Catmull-Rom through the key poses: continuous velocity,
// no overshoot of a key in time, never a dead stop between keys.
function pchip(xs, ys) {
  const n = xs.length, h = [], d = [], m = new Array(n).fill(0);
  for (let i = 0; i < n - 1; i++) { h[i] = xs[i + 1] - xs[i]; d[i] = (ys[i + 1] - ys[i]) / h[i]; }
  m[0] = d[0] * 0.5; m[n - 1] = d[n - 2] * 0.6;
  for (let i = 1; i < n - 1; i++) { if (d[i - 1] * d[i] <= 0) m[i] = 0; else { const w1 = 2 * h[i] + h[i - 1], w2 = h[i] + 2 * h[i - 1]; m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i]); } }
  return x => { let i = Math.min(n - 2, Math.max(0, xs.findIndex((v, j) => j < n - 1 && x >= v && x <= xs[j + 1]))); if (x > xs[n - 1]) i = n - 2;
    const t = (x - xs[i]) / h[i], t2 = t * t, t3 = t2 * t;
    return (2 * t3 - 3 * t2 + 1) * ys[i] + (t3 - 2 * t2 + t) * h[i] * m[i] + (-2 * t3 + 3 * t2) * ys[i + 1] + (t3 - t2) * h[i] * m[i + 1]; };
}
const idx = pchip(K.map(k => k[0]), K.map((_, i) => i));
function cr(P, u) {   // centripetal Catmull-Rom over points P at parameter u in [0, n-1]
  const n = P.length, i = Math.min(n - 2, Math.max(0, Math.floor(u))), t = u - i;
  const p0 = P[Math.max(0, i - 1)], p1 = P[i], p2 = P[i + 1], p3 = P[Math.min(n - 1, i + 2)];
  const dist = (a, b) => Math.pow(Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) || 1e-4, 0.5);
  const t0 = 0, t1 = t0 + dist(p0, p1), t2 = t1 + dist(p1, p2), t3 = t2 + dist(p2, p3), tt = t1 + (t2 - t1) * t;
  const L = (a, b, ta, tb) => a.map((v, k) => (tb - tt) / (tb - ta) * v + (tt - ta) / (tb - ta) * b[k]);
  const A1 = L(p0, p1, t0, t1), A2 = L(p1, p2, t1, t2), A3 = L(p2, p3, t2, t3), B1 = L(A1, A2, t0, t2), B2 = L(A2, A3, t1, t3);
  return L(B1, B2, t1, t2);
}
function pose(t) {
  const u = Math.max(0, Math.min(K.length - 1, idx(t)));
  const p = cr(K.map(k => k[1]), u), tg = cr(K.map(k => k[2]), u);
  const i = Math.min(K.length - 2, Math.floor(u)), f = u - i, fov = K[i][3] + (K[i + 1][3] - K[i][3]) * (f * f * (3 - 2 * f));
  // operator hand: two slow incommensurate sines, ≤ 1.5 cm, never a twitch
  const dr = [Math.sin(t * 0.73 + 1.1) * 0.012 + Math.sin(t * 1.31) * 0.006, Math.sin(t * 0.61 + 0.4) * 0.009, 0];
  return {p: p.map((v, k) => v + dr[k]), t: tg, fov, roll: Math.sin(t * 0.37) * 0.004};
}
// shutter sub-frames: only where the camera travels fast (screen speed of the look-at point + position)
function shutterN(t) {
  const a = pose(t), z = pose(t + 1 / FPS), L = Math.hypot(...a.p.map((v, k) => v - a.t[k])) || 1;
  const sp = Math.hypot(...a.p.map((v, k) => v - z.p[k])) / L * 1000 + Math.hypot(...a.t.map((v, k) => v - z.t[k])) / L * 1000;
  return sp > 60 ? 5 : sp > 30 ? 3 : 1;
}
// v4 tail (owner 2026-11-23): from 19.75 s the dive ends on Marlow's face (the site's bartender), framed from the customer side,
// face at the frame's centre band (the "What's in yours?" panel sits above, the button below); thin-peak blend + slow creep in.
const TAIL = 20.11, TAIL1 = 21.46;   // shifted +0.36 s with the new line 5 (2026-11-24)
function tailPose(t) {
  const base = pose(t); if (t < TAIL) return base;
  const u = Math.min(1, (t - TAIL) / (TAIL1 - TAIL)), w = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
  const c = Math.max(0, (t - TAIL1) / (END - TAIL1));   // creep: 2.50 m → 2.25 m, small arc
  const off = [0.30 - 0.12 * c, 0.10 - 0.03 * c, 2.50 - 0.25 * c];
  return {tail: true, base, w, off, fov1: 36 - 2 * c, roll: base.roll, dt: 1 / FPS, p: base.p, t: base.t, fov: base.fov};
}
exports.tailPose = tailPose; exports.TAIL = TAIL;
exports.pose = pose; exports.K = K; exports.shutterN = shutterN; exports.FPS = FPS;

// anchors projected each frame for the overlays (world metres; y up)
const ANCHORS = {
  stool: [-0.5, 0.74, -2.0], stoolTop: [-0.5, 4.2, -1.7],
  c1: [-0.95, 1.15, -2.62], c2: [-0.55, 1.15, -2.62], marlow: [0, 1.0, -3.75],
  drink: [-7.15, 0.855, -2.2], crown: [-7.15, 1.35, -2.2], table: [-7.4, 0.855, -2.0],
};
exports.ANCHORS = ANCHORS; exports.END = END;
// the seat light: a real SpotLight added to the live scene (local only), on from "seat" to "doors", back for the ask
const SEAT = SP.s06[0] + 0.15, DOORS = END + 1, ASK = END + 1;
const ramp = (t, a, b) => Math.max(0, Math.min(1, (t - a) / (b - a)));
const spotI = t => { const on1 = ramp(t, SEAT, SEAT + 0.25) * (1 - ramp(t, DOORS - 0.05, DOORS + 0.35)); const k = on1; return k * k * (3 - 2 * k); };

if (require.main === module) (async () => {
  fs.mkdirSync(OUT, {recursive: true});
  const b = await puppeteer.launch({executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new',
    args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist', '--disable-background-timer-throttling', '--disable-renderer-backgrounding']});
  const p = await b.newPage(); await p.setViewport({width: Math.round(W * SC), height: Math.round(H * SC), deviceScaleFactor: 1});
  const blocked = [];
  await p.setRequestInterception(true);
  p.on('request', r => { if (r.method() !== 'GET') { blocked.push(r.method() + ' ' + r.url()); r.abort(); } else r.continue(); });
  await p.evaluateOnNewDocument(() => {
    const H = window.__H = {objs: [], virt: false, vt: 0, q: [], pose: null};
    const et = new EventTarget(); et.addEventListener('observe', e => H.objs.push(e.detail)); window.__THREE_DEVTOOLS__ = et;
    const pn = performance.now.bind(performance), dn = Date.now, raf = window.requestAnimationFrame.bind(window);
    performance.now = () => H.virt ? H.vt : pn(); Date.now = () => H.virt ? H.d0 + H.vt : dn();
    window.requestAnimationFrame = cb => { if (H.virt) { H.q.push(cb); return H.q.length; } return raf(cb); };
    H.goVirtual = () => { H.vt = pn(); H.d0 = dn() - H.vt; H.virt = true; };
    H.step = dt => { H.vt += dt; const q = H.q; H.q = []; q.forEach(cb => { try { cb(H.vt); } catch (e) { H.err = String(e); } }); };
  });
  await p.goto('https://elixiary.com/the-bar', {waitUntil: 'networkidle2', timeout: 120000});
  await p.addStyleTag({content: 'main.game > *:not(.scene-wrap), .toast, .hud, .map-ctl, .map-btn, .bar-live, .drawer, .drawer-backdrop, .bar3d-overlay, .event-toast, iframe {display:none!important}'});
  await new Promise(r => setTimeout(r, 7000));
  await p.evaluate(() => {
    const H = window.__H, r = H.objs.find(x => x.isWebGLRenderer), orig = r.render.bind(r);
    r.render = (sc, cam) => {
      if (cam.isPerspectiveCamera) { H.cam = cam; H.scene = sc;
        if (H.pose && H.pose.tail && H.head) {   // v4 tail: the push ends on Marlow's face, following his head (smoothed)
          const P = H.pose, V = cam.position.constructor, hp = H.head.getWorldPosition(new V()).add(new V(0, 0.07, 0.10));
          if (!H.hs) H.hs = hp.clone(); else H.hs.lerp(hp, 1 - Math.exp(-P.dt / 0.18));
          const s = [H.hs.x, H.hs.y, H.hs.z], end = s.map((v, i) => v + P.off[i]);
          P.p = P.base.p.map((v, i) => v + (end[i] - v) * P.w); P.t = P.base.t.map((v, i) => v + (s[i] + (i === 1 ? 0.20 : 0) - v) * P.w);
          P.fov = P.base.fov + (P.fov1 - P.base.fov) * P.w;   // aim above the head: the face sits below the question panel
          H.tailLog = {p: P.p, t: P.t, fov: P.fov, roll: P.roll, head: s}; }
        if (H.pose) { const P = H.pose; cam.position.set(...P.p); cam.up.set(0, 1, 0); cam.lookAt(...P.t); cam.rotateZ(P.roll || 0);
          cam.fov = P.fov; cam.updateProjectionMatrix(); cam.updateMatrixWorld(true); } }
      return orig(sc, cam);
    };
  });
  await new Promise(r => setTimeout(r, 1000));
  await p.evaluate(() => window.__H.goVirtual());
  await new Promise(r => setTimeout(r, 1500));
  await p.evaluate(() => new Promise(r => { const H = window.__H; for (let i = 0; i < 4; i++) H.step(1000 / 30); r(); }));
  await p.evaluate(() => {   // the seat spot, built from the scene's own classes
    const H = window.__H, sc = H.scene; let spot0 = null; sc.traverse(o => { if (o.isSpotLight && !spot0) spot0 = o; });
    const S = new spot0.constructor(0xffcf8a, 0, 9, 0.30, 0.55, 1.4); S.position.set(-0.5, 4.2, -1.7);
    const tgt = new spot0.target.constructor(); tgt.position.set(-0.5, 0.0, -2.0); sc.add(tgt); S.target = tgt; sc.add(S); H.seat = S;
  });
  await p.evaluate(() => { const H = window.__H, V = H.cam.position.constructor; let best = null, bd = 1e9;
    H.scene.traverse(o => { if (o.isBone && o.name === 'head') { const w = o.getWorldPosition(new V()), d = Math.hypot(w.x - 0.0, w.z + 3.75); if (d < bd) { bd = d; best = o; } } });
    H.head = best; H.headDist = bd; });
  console.log('marlow head bone found, distance from his home', await p.evaluate(() => window.__H.headDist.toFixed(2)));
  const tail = {};
  const tracks = fs.existsSync(path.join(__dirname, 'tracks.json')) && FROM > 0 ? JSON.parse(fs.readFileSync(path.join(__dirname, 'tracks.json'))) : {fps: FPS, w: W, h: H, frames: {}};
  const n0 = Math.round(FROM * FPS), n1 = Math.round(TO * FPS);
  // fast-forward the scene clock to FROM so partial captures match a full pass
  await p.evaluate(n => { for (let i = 0; i < n; i++) window.__H.step(1000 / 30); }, n0);
  const t0 = Date.now();
  for (let n = n0; n < n1; n++) {
    const t = n / FPS;
    // shutter: sub-frames only where the camera travels fast (screen speed of the look-at point + position)
    const N = NOBLUR ? 1 : t >= TAIL && t < TAIL + 1.5 ? 5 : shutterN(t);
    const doShot = (n - n0) % EVERY === 0;
    for (let k = 0; k < N; k++) {
      const ts = t + (k / N) * (0.5 / FPS);   // 180° shutter
      const P = tailPose(ts);
      const proj = await p.evaluate((P, dt, I, A, want) => {
        const H = window.__H; H.pose = P; H.seat.intensity = I * 160; H.step(dt);
        if (!want) return null;
        const c = H.cam, V = c.position.constructor, out = {};
        for (const [k, w] of Object.entries(A)) { const v = new V(...w).project(c); out[k] = [+((v.x + 1) / 2 * 1080).toFixed(1), +((1 - v.y) / 2 * 1920).toFixed(1), v.z < 1 ? 1 : 0,
          +(new V(...w).distanceTo(c.position)).toFixed(3)]; }
        return out;
      }, P, k === 0 ? 1000 / FPS - (N > 1 ? (N - 1) * (500 / FPS / N) : 0) : 500 / FPS / N, spotI(ts), ANCHORS, k === 0);
      if (k === 0) tracks.frames[n] = proj;
      if (P.tail) { const lg = await p.evaluate(() => window.__H.tailLog); (tail[n] = tail[n] || []).push(lg); }
      if (doShot) await p.screenshot({path: path.join(OUT, `f${String(n).padStart(5, '0')}_${k}.png`)});
    }
    if (n % 30 === 0) console.log(`t=${t.toFixed(2)} N=${N} ${((Date.now() - t0) / 1000).toFixed(0)}s`);
  }
  fs.writeFileSync(path.join(__dirname, 'tracks.json'), JSON.stringify(tracks));
  if (Object.keys(tail).length) fs.writeFileSync(path.join(__dirname, 'tail_pose.json'), JSON.stringify(tail));   // the in-page camera of the tail (all sub-frames)
  console.log('err', await p.evaluate(() => window.__H.err || 'none'), 'blocked', JSON.stringify(blocked));
  await b.close();
})();
