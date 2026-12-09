// 047 the bar, day 3 (adapted from 046): REAL 3D camera through the live WebGL bar (elixiary.com/the-bar), read-only.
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

// ---- shot plan 047 (camera keys on the voice: vo/timeline.json). [t, position, look-at target, fov].
// s01 the room seen in the phone, push in as the screen opens to full frame · s02/s03 high glide over the seated crowd ·
// s04 push to one seated regular with a drink (stays ~3 m off) · s05 rise under the comment box, land on the regulars' seats · s06 the regulars' table ·
// CUT1 before s07: the empty chair (lit) · CUT2 on "What's": room side in front of Marlow, head-tracked face tail.
// v2: keys from 9.0 s on shifted +0.40 s (the breath before s04 grew 0.35 -> 0.75 s)
const K = [
  [0.00, [-0.8, 4.85, 7.7], [-2.5, 0.8, -1.5], 55],
  [1.10, [-0.95, 4.75, 7.3], [-2.6, 0.8, -1.5], 54],
  [2.40, [-1.9, 4.45, 6.3], [-4.2, 0.8, -1.2], 53],
  [3.80, [-4.3, 4.3, 5.5], [-7.0, 0.9, -0.6], 52],
  [5.30, [-6.2, 4.1, 4.6], [-8.0, 0.9, -1.2], 52],
  [6.90, [-6.8, 3.6, 2.6], [-7.6, 1.0, -1.9], 50],
  [9.40, [-5.9, 3.2, 1.0], [-7.0, 1.1, -2.6], 47],
  [11.60, [-5.3, 2.9, 0.2], [-6.89, 1.2, -2.85], 44],
  [13.70, [-4.5, 3.95, 1.0], [-7.0, 1.0, -1.9], 48],      // v3 (owner: beat 5 = commenting): rise back under the comment box
  [15.30, [-4.65, 3.7, -0.2], [-7.2, 0.9, -2.0], 44],      // "your seat shows up here": land on the regulars' seats
  [16.35, [-4.7, 3.6, -0.5], [-7.3, 0.9, -2.1], 42],
  [18.75, [-4.95, 3.45, -0.75], [-7.3, 0.9, -2.1], 39.5],
];
const TLw = TLv.words, wstamp = (lid, word) => { const [s, e] = SP[lid]; const x = TLw.find(q => q.s >= s - 0.25 && q.s < e + 0.05 && q.w.toLowerCase().replace(/[^a-z']/g, '') === word); return x.s; };
const CUT = Math.round((SP.s07[0] - 0.12) * 30) / 30;            // CUT1: the empty chair
const CUT2 = Math.round((wstamp('s07', "what's") - 0.10) * 30) / 30;   // CUT2: Marlow
const KC = [
  [CUT, [-4.55, 1.78, 3.25], [-5.17, 0.62, 1.16], 48],
  [CUT2, [-4.72, 1.62, 2.85], [-5.17, 0.62, 1.16], 46],   // take 2: the empty chair among the regulars (take 1's chair sat on Marlow's walk path: 0.47 m)
];
const K2 = [
  [CUT2, [1.35, 1.55, 2.5], [-0.88, 1.6, 1.3], 37],   // take 2: base = where the face track starts (take 1 swung 144 deg/s from the room side)
  [CUT2 + 1.2, [2.6, 1.55, 3.6], [0.8, 1.6, 2.1], 36],
  [CUT2 + 2.2, [3.4, 1.55, 4.0], [1.7, 1.6, 2.45], 35],
];
exports.CUT = CUT; exports.CUT2 = CUT2;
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
const idx = pchip(K.map(k => k[0]), K.map((_, i) => i)), idx2 = pchip(K2.map(k => k[0]), K2.map((_, i) => i)), idxc = pchip(KC.map(k => k[0]), KC.map((_, i) => i));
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
  const KK = t >= CUT2 ? K2 : t >= CUT ? KC : K, ix = t >= CUT2 ? idx2 : t >= CUT ? idxc : idx;
  const u = Math.max(0, Math.min(KK.length - 1, ix(Math.min(t, KK[KK.length - 1][0]))));
  const p = cr(KK.map(k => k[1]), u), tg = cr(KK.map(k => k[2]), u);
  const i = Math.min(KK.length - 2, Math.floor(u)), f = u - i, fov = KK[i][3] + (KK[i + 1][3] - KK[i][3]) * (f * f * (3 - 2 * f));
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
// FOLLOW (046): Marlow walks behind the counter, so s01-s04 frame him by his head bone (smoothed in-page), like 045's tail.
// [t, camera offset from the head (m), aim offset from the head (m), fov]; Catmull-Rom on a PCHIP clock, then blend out to
// the keyed pull back. Every followed sub-frame's real camera is logged to tail_pose.json for tracks.cjs.
const FK = [
  [0.00, [-1.25, 0.42, 3.5], [-0.30, -0.22, 0], 44],
  [1.70, [-1.05, 0.38, 3.1], [-0.28, -0.20, 0], 42],
  [3.00, [-0.40, 0.14, 2.0], [-0.05, -0.04, 0], 38],
  [4.70, [0.65, 0.42, 3.1], [0.28, -0.20, 0], 43],
  [6.40, [0.45, 0.42, 3.2], [0.15, -0.20, 0], 43],
  [7.70, [-0.95, 0.44, 3.2], [-0.30, -0.22, 0], 43],
  [8.90, [-1.10, 0.60, 3.6], [-0.30, -0.25, 0], 44],
];
const fidx = pchip(FK.map(k => k[0]), FK.map((_, i) => i));
const F_OUT0 = -2, F_OUT1 = -1;   // 047: no head follow before the tail
function fk(t) { const u = Math.max(0, Math.min(FK.length - 1, fidx(Math.min(t, FK[FK.length - 1][0])))); const i = Math.min(FK.length - 2, Math.floor(u)), f = u - i;
  return {off: cr(FK.map(k => k[1]), u), aim: cr(FK.map(k => k[2]), u), fov1: FK[i][3] + (FK[i + 1][3] - FK[i][3]) * (f * f * (3 - 2 * f))}; }
const TAIL = CUT2 - 0.005, TAIL1 = CUT2 - 0.004;   // take 2: face-tracked from the cut's first frame (no swing in)   // v2: the base glides over the room's heads to above the counter front, then the head track takes over   // s07 starts 17.28; the head-tracked push ends on his face by 'surprise'
function tailPose(t) {
  const base = pose(t);
  if (t < F_OUT1) { const u = t < F_OUT0 ? 0 : (t - F_OUT0) / (F_OUT1 - F_OUT0), w = 1 - u * u * (3 - 2 * u), o = fk(t);
    return {tail: true, base, w, off: o.off, aim: o.aim, fov1: o.fov1, roll: base.roll, dt: 1 / FPS, p: base.p, t: base.t, fov: base.fov}; }
  if (t < TAIL) return base;
  const u = Math.min(1, (t - TAIL) / (TAIL1 - TAIL)), w = u * u * (3 - 2 * u);   // 046: smoothstep (peak speed 1.5x the mean, 045's cubic was 3x)
  const c = Math.max(0, (t - TAIL1) / (END - TAIL1));   // creep: 2.50 m → 2.25 m, small arc
  const off = [0.30 - 0.12 * c, 0.10 - 0.03 * c, 2.50 - 0.25 * c];
  return {tail: true, face: true, base, w, off, aim: [0, 0.20, 0], fov1: 41 - 2 * c, roll: base.roll, dt: 1 / FPS, p: base.p, t: base.t, fov: base.fov};
}
exports.tailPose = tailPose; exports.TAIL = TAIL;
exports.pose = pose; exports.K = K; exports.shutterN = shutterN; exports.FPS = FPS;

// anchors projected each frame for the overlays (world metres; y up)
const ANCHORS = {marlow: [-0.5, 1.0, -3.75], person: [-6.89, 1.42, -2.85], table: [-7.4, 0.855, -2.0], chair: [-5.17, 0.55, 1.16]};
exports.ANCHORS = ANCHORS; exports.END = END;

const ramp = (t, a, b) => Math.max(0, Math.min(1, (t - a) / (b - a)));
const spotI = t => t >= CUT && t < CUT2 ? Math.min(1, (t - CUT) / 0.35) : 0;   // 047: the empty seat lit (script beat 7)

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
          if (!H.hs || H.vt - (H.hsT || 0) > 400) H.hs = hp.clone(); else H.hs.lerp(hp, 1 - Math.exp(-P.dt / 0.30)); H.hsT = H.vt;
          const s = [H.hs.x, H.hs.y, H.hs.z]; let off = P.off;
          if (P.face && H.mouth) {   // v2: swing the tail camera round to where his face points (mouth - head, horizontal), within +-55 deg of the room front
            const m = H.mouth.getWorldPosition(new V()), hh = H.head.getWorldPosition(new V()); let yaw = Math.atan2(m.x - hh.x, m.z - hh.z);
            yaw = Math.max(-0.96, Math.min(0.96, yaw)); if (H.yaw === undefined || H.vt - (H.yawT || 0) > 400) H.yaw = yaw; else H.yaw += (yaw - H.yaw) * (1 - Math.exp(-P.dt / 0.6)); H.yawT = H.vt;
            const c = Math.cos(H.yaw), sn = Math.sin(H.yaw); off = [P.off[0] * c + P.off[2] * sn, P.off[1], -P.off[0] * sn + P.off[2] * c]; }
          if (P.face) { const k = 1 + 0.9 * (1 - P.w); off = [off[0] * k, off[1] + 0.35 * (1 - P.w), off[2] * k]; }   // v2: arrive from further back and a little higher, never over his head
          const end = s.map((v, i) => v + off[i]);
          P.p = P.base.p.map((v, i) => v + (end[i] - v) * P.w); P.t = P.base.t.map((v, i) => v + (s[i] + P.aim[i] - v) * P.w);
          P.fov = P.base.fov + (P.fov1 - P.base.fov) * (P.face ? P.w * P.w : P.w);   // aim above the head: the face sits below the question panel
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
    const S = new spot0.constructor(0xffcf8a, 0, 9, 0.30, 0.55, 1.4); S.position.set(-5.0, 4.2, 1.6);
    const tgt = new spot0.target.constructor(); tgt.position.set(-5.17, 0.0, 1.16); sc.add(tgt); S.target = tgt; sc.add(S); H.seat = S;
  });
  await p.evaluate(() => { const H = window.__H, V = H.cam.position.constructor; let best = null, bd = 1e9;
    H.scene.traverse(o => { if (o.isBone && o.name === 'head') { const w = o.getWorldPosition(new V()), d = Math.hypot(w.x - 0.0, w.z + 3.75); if (d < bd) { bd = d; best = o; } } });
    H.head = best; H.headDist = bd; let mb = null, md = 1e9; const hp = best.getWorldPosition(new V());
    H.scene.traverse(o => { if (o.name === 'mouth') { const d = o.getWorldPosition(new V()).distanceTo(hp); if (d < md) { md = d; mb = o; } } }); H.mouth = mb; });
  await p.evaluate(() => { const H = window.__H, B = H.cam.position.constructor; H.boxes = [];   // static furniture boxes (skip skinned people, floor/walls/ceiling)
    const Box3 = Object.getPrototypeOf(H.scene).constructor; let bx = null; H.scene.traverse(o => { if (o.isMesh && !bx && o.geometry) { o.geometry.computeBoundingBox(); bx = o.geometry.boundingBox.constructor; } });
    H.scene.traverse(o => { if (!o.isMesh || o.isSkinnedMesh) return; let q = o, skin = false; while (q) { if (q.isBone || (q.children || []).some(c => c.isBone)) { skin = true; break; } q = q.parent; } if (skin) return;
      const b = new bx().setFromObject(o), sz = [b.max.x - b.min.x, b.max.y - b.min.y, b.max.z - b.min.z]; if (Math.max(...sz) > 3.5 || Math.max(...sz) < 0.05) return; H.boxes.push([b.min.x, b.min.y, b.min.z, b.max.x, b.max.y, b.max.z, o.name || o.parent?.name || '?']); });
    H.bones = []; H.scene.traverse(o => { if (o.isBone && /^(head|chest|hips)$/.test(o.name)) H.bones.push(o); }); });
  console.log('furniture boxes', await p.evaluate(() => window.__H.boxes.length), 'character bones', await p.evaluate(() => window.__H.bones.length));
  if (process.argv.includes('--probe')) {   // 047: dump people (head bones), chairs/stools and render stills at poses from probe_poses.json
    const info = await p.evaluate(() => { const H = window.__H, V = H.cam.position.constructor, heads = [];
      H.scene.traverse(o => { if (o.isBone && o.name === 'head') { const w = o.getWorldPosition(new V()); heads.push([+w.x.toFixed(2), +w.y.toFixed(2), +w.z.toFixed(2)]); } });
      const names = {}; H.boxes.forEach(b => { names[b[6]] = (names[b[6]] || 0) + 1; });
      return {heads, names, cam: [H.cam.position.x, H.cam.position.y, H.cam.position.z], boxes: H.boxes.map(b => b.map(v => typeof v === 'number' ? +v.toFixed(2) : v))}; });
    fs.writeFileSync(path.join(OUT, 'scene.json'), JSON.stringify(info));
    const PP = fs.existsSync(path.join(OUT, 'probe_poses.json')) ? JSON.parse(fs.readFileSync(path.join(OUT, 'probe_poses.json'))) : [];
    for (const [nm, P] of PP) { await p.evaluate(P => { const H = window.__H; H.pose = P; H.step(1000 / 30); }, P); await p.screenshot({path: path.join(OUT, nm + '.png')}); }
    await b.close(); return;
  }
  const clear = {};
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
    const N = NOBLUR ? 1 : t >= TAIL && t < TAIL + 1.5 ? 5 : t < F_OUT1 ? 3 : shutterN(t);
    const doShot = (n - n0) % EVERY === 0;
    for (let k = 0; k < N; k++) {
      const ts = t + (k / N) * (0.5 / FPS);   // 180° shutter
      const P = tailPose(ts);
      const proj = await p.evaluate((P, dt, I, A, want) => {
        const H = window.__H; P.dt = dt / 1000; H.pose = P; H.seat.intensity = I * 45; H.step(dt);
        if (!want) return null;
        const c = H.cam, V = c.position.constructor, out = {};
        for (const [k, w] of Object.entries(A)) { const v = new V(...w).project(c); out[k] = [+((v.x + 1) / 2 * 1080).toFixed(1), +((1 - v.y) / 2 * 1920).toFixed(1), v.z < 1 ? 1 : 0,
          +(new V(...w).distanceTo(c.position)).toFixed(3)]; }
        return out;
      }, P, k === 0 ? 1000 / FPS - (N > 1 ? (N - 1) * (500 / FPS / N) : 0) : 500 / FPS / N, spotI(ts), ANCHORS, k === 0);
      if (k === 0) tracks.frames[n] = proj;
      if (k === 0) clear[n] = await p.evaluate(() => { const H = window.__H, c = H.cam.position, V = c.constructor; let bd = 1e9;
        for (const o of H.bones) bd = Math.min(bd, o.getWorldPosition(new V()).distanceTo(c));
        const m = 0.12, inside = H.boxes.filter(b => c.x > b[0] - m && c.x < b[3] + m && c.y > b[1] - m && c.y < b[4] + m && c.z > b[2] - m && c.z < b[5] + m).map(b => b[6]);
        let fd = 1e9, fn = ''; for (const b of H.boxes) { const dx = Math.max(b[0] - c.x, 0, c.x - b[3]), dy = Math.max(b[1] - c.y, 0, c.y - b[4]), dz = Math.max(b[2] - c.z, 0, c.z - b[5]); const d = Math.hypot(dx, dy, dz); if (d < fd) { fd = d; fn = b[6]; } }
        return [+bd.toFixed(2), inside, +fd.toFixed(2), fn]; });
      if (P.tail) { const lg = await p.evaluate(() => window.__H.tailLog); (tail[n] = tail[n] || []).push(lg); }
      if (doShot) await p.screenshot({path: path.join(OUT, `f${String(n).padStart(5, '0')}_${k}.png`)});
    }
    if (n % 30 === 0) console.log(`t=${t.toFixed(2)} N=${N} ${((Date.now() - t0) / 1000).toFixed(0)}s`);
  }
  fs.writeFileSync(path.join(__dirname, 'tracks.json'), JSON.stringify(tracks));
  fs.writeFileSync(path.join(OUT, 'clearance.json'), JSON.stringify(clear));   // nearest character bone (m) + furniture boxes the camera is inside
  if (Object.keys(tail).length) fs.writeFileSync(path.join(__dirname, 'tail_pose.json'), JSON.stringify(tail));   // the in-page camera of the tail (all sub-frames)
  console.log('err', await p.evaluate(() => window.__H.err || 'none'), 'blocked', JSON.stringify(blocked));
  await b.close();
})();
