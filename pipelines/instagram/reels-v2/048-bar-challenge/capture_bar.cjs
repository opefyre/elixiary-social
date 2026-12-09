// 048 "Say less": REAL camera through the live WebGL bar (elixiary.com/the-bar), read-only (non-GET aborted, UI + name tags hidden).
// Boot, virtual clock and render hook as 045-047. NEW: the reel is a list of SHOTS (cuts between them). Each shot maps a reel
// window [r0, r1) onto a SCENE time s0 (seconds of virtual clock after boot) — the scene is deterministic (two scout runs agreed
// within 2.2 cm), so the live bar's own ordering loop is used: a guest walks up to the counter, stands, Marlow walks over and
// stays still in front of them. Camera keys are [dt from shot start, pos, aim, fov]; pos/aim are absolute world metres or
// {rel: headIndex, off: [x,y,z]} (relative to a character's head bone, smoothed 0.25 s). Head indices from the scout:
// Marlow-relative offsets are in HIS frame (z = where his face points, from the mouth bone; clamped +-57 deg, smoothed 0.6 s).
// 0 = Marlow, 14 and 15 = the two walking guests used as Customer 1 / Customer 2.
// usage: node capture_bar.cjs <outdir> [--shots S1,S2] [--every n] [--scale k] [--noblur]
// writes <outdir>/f%05d_<k>.png (reel frame, sub-frame), <outdir>/clearance_<shots>.json, <outdir>/cam_<shots>.json, tracks_<shots>.json
const puppeteer = require('/Users/aboshifb/Desktop/Personal/Projects/elixiary-social/.tools/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path');
const TLv = JSON.parse(fs.readFileSync(path.join(__dirname, 'vo/timeline.json')));
const FPS = 30, END = TLv.duration;
const M = 0, C1 = 14, C2 = 15;
const R = (h, o) => ({rel: h, off: o});
// reel times of the cuts follow the script (script.md t column) and the voice clock
const SHOTS = [
  {id: 'S1', r0: 0.00, s0: 14.40, K: [[0, [1.9, 1.95, 1.3], [-0.9, 1.15, -2.9], 50], [2.9, [1.45, 1.8, 0.55], [-0.6, 1.2, -2.9], 46]]},          // guest walks up to the counter, Marlow behind it
  {id: 'S2', r0: 2.90, s0: 20.40, lock: true, K: [[0, R(M, [-0.75, 0.10, 1.70]), R(M, [0, 0.0, 0]), 40], [1.4, R(M, [-0.55, 0.08, 1.25]), R(M, [0, 0.0, 0]), 36]]},   // "freeze": slow push on his face
  {id: 'S3a', r0: 4.30, s0: 42.30, lock: true, K: [[0, R(M, [-0.5, 0.15, 1.5]), R(M, [0, -0.4, 0.2]), 44], [1.07, R(M, [-0.42, 0.13, 1.38]), R(M, [0, -0.4, 0.2]), 42]]},   // his hands at work
    {id: 'S3b', r0: 5.37, s0: 22.87, K: [[0, R(M, [-0.7, 0.25, 1.9]), R(M, [0, -0.3, 0.2]), 44], [1.06, R(M, [-0.6, 0.22, 1.75]), R(M, [0, -0.3, 0.2]), 42]]},
  {id: 'S3c', r0: 6.43, s0: 23.93, K: [[0, [1.5, 1.35, -2.25], R(M, [0, -0.1, 0]), 46], [1.07, [1.3, 1.32, -2.3], R(M, [0, -0.1, 0]), 42]]},
      {id: 'S4', r0: 7.50, s0: 25.20, K: [[0, [-0.6, 1.85, 0.6], [0.6, 1.2, -2.6], 44], [1.5, [-0.4, 1.8, 0.2], [0.6, 1.2, -2.6], 40]]},   // Customer 1 at the counter, Marlow serving (room side)
    {id: 'S5', r0: 9.00, s0: 21.35, K: [[0, [2.9, 1.9, 1.4], R(C2, [0, -0.2, -0.6]), 46], [1.45, [2.6, 1.8, 0.9], R(C2, [0, -0.2, -0.6]), 44]]},   // Customer 2 walks up (room side)
  {id: 'S6', r0: 10.45, s0: 30.25, K: [[0, R(M, [-0.82, 0.1, 1.4]), R(M, [0, -0.05, 0]), 42], [1.15, R(M, [-0.75, 0.1, 1.3]), R(M, [0, -0.05, 0]), 41]]},   // Marlow, no reaction
    {id: 'S7a', r0: 11.60, s0: 31.40, K: [[0, R(M, [0.55, 0.05, 1.6]), R(M, [0, -0.2, 0.2]), 46], [0.9, R(M, [0.48, 0.05, 1.5]), R(M, [0, -0.2, 0.2]), 44]]},
  {id: 'S7b', r0: 12.50, s0: 32.30, K: [[0, R(M, [-0.1, 0.62, 1.4]), R(M, [0, -0.55, 0.45]), 48], [0.9, R(M, [-0.08, 0.58, 1.34]), R(M, [0, -0.55, 0.45]), 46]]},
    {id: 'S8', r0: 13.40, s0: 33.20, K: [[0, [0.9, 3.4, 1.6], [0.5, 1.0, -3.2], 50], [3.9, [0.3, 4.9, 6.8], [0.0, 0.7, -1.4], 56], [7.45, [0.0, 6.2, 10.6], [0.0, 0.5, -0.8], 58]]},   // pull back over the full bar (phone beat rides on it)
    {id: 'S10', r0: 20.85, s0: 40.65, K: [[0, [-9.6, 4.0, 0.6], [-7.4, 0.9, -2.0], 48], [3.0, [-9.0, 3.3, -0.3], [-7.4, 0.9, -2.05], 40]]},   // crane onto the regulars' table
  {id: 'S11a', r0: 23.75, s0: 54.00, K: [[0, R(M, [0.2, 0.1, 1.9]), R(M, [0, 0.0, 0]), 40], [4.5, R(M, [0.15, 0.08, 1.55]), R(M, [0, 0.0, 0]), 37]]},   // Marlow to camera
  {id: 'S11b', r0: 28.25, s0: 44.00, K: [[0, [-1.4, 2.0, 0.6], R(M, [0, -0.1, 0]), 44], [END - 28.25, [-1.1, 1.9, 0.1], R(M, [0, -0.1, 0]), 40]]},   // Marlow at work behind the bar, seen from the room (under the CTA)
];
SHOTS.forEach((s, i) => s.r1 = i + 1 < SHOTS.length ? SHOTS[i + 1].r0 : END);
exports.SHOTS = SHOTS; exports.END = END; exports.FPS = FPS;
const ease = u => u * u * (3 - 2 * u);
function keyAt(K, dt) {   // 2 keys: smoothstep; 3 keys: ease in on the first leg, ease out on the last (same slope at the join)
  let i = 0; while (i < K.length - 2 && dt > K[i + 1][0]) i++; const a = K[i], b = K[i + 1] || a;
  const u = b === a ? 0 : Math.max(0, Math.min(1, (dt - a[0]) / (b[0] - a[0])));
  return {a, b, u: K.length > 2 ? (i === 0 ? u * u * 0.5 + u * 0.5 : u * (1.5 - 0.5 * u)) : ease(u)}; }
exports.keyAt = keyAt;

if (require.main === module) (async () => {
  const OUT = process.argv[2]; const arg = (k, d) => { const i = process.argv.indexOf(k); return i > 0 ? process.argv[i + 1] : d; };
  const EVERY = +arg('--every', 1), SC = +arg('--scale', 1), NOBLUR = process.argv.includes('--noblur');
  const want = arg('--shots', SHOTS.map(s => s.id).join(',')).split(','), run = SHOTS.filter(s => want.includes(s.id)).sort((a, b) => a.s0 - b.s0);
  fs.mkdirSync(OUT, {recursive: true});
  const b = await puppeteer.launch({executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new',
    args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist', '--disable-background-timer-throttling', '--disable-renderer-backgrounding']});
  const p = await b.newPage(); await p.setViewport({width: Math.round(1080 * SC), height: Math.round(1920 * SC), deviceScaleFactor: 1});
  const blocked = []; await p.setRequestInterception(true);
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
  await p.evaluate(() => { const H = window.__H, r = H.objs.find(x => x.isWebGLRenderer), orig = r.render.bind(r);
    r.render = (sc, cam) => { if (cam.isPerspectiveCamera) { H.cam = cam; H.scene = sc;
        if (H.pose) { const P = H.pose, V = cam.position.constructor;
          const res = q => { if (Array.isArray(q)) return q; const s = H.sm[q.rel]; let o = q.off;
            if (q.rel === 0 && H.myaw !== undefined) { const c = Math.cos(H.myaw), sn = Math.sin(H.myaw); o = [o[0] * c + o[2] * sn, o[1], -o[0] * sn + o[2] * c]; }   // Marlow offsets follow where his face points
            return [s.x + o[0], s.y + o[1], s.z + o[2]]; };
          const A = [res(P.a.p), res(P.a.t)], B2 = [res(P.b.p), res(P.b.t)], u = P.u;
          const pp = A[0].map((v, i) => v + (B2[0][i] - v) * u), tt = A[1].map((v, i) => v + (B2[1][i] - v) * u), fov = P.a.fov + (P.b.fov - P.a.fov) * u;
          const dr = [Math.sin(P.t * 0.73 + 1.1) * 0.010, Math.sin(P.t * 0.61 + 0.4) * 0.008, 0];
          cam.position.set(pp[0] + dr[0], pp[1] + dr[1], pp[2]); cam.up.set(0, 1, 0); cam.lookAt(...tt); cam.rotateZ(Math.sin(P.t * 0.37) * 0.004);
          cam.fov = fov; cam.updateProjectionMatrix(); cam.updateMatrixWorld(true); H.camLog = {p: [cam.position.x, cam.position.y, cam.position.z], t: tt, fov}; } }
      return orig(sc, cam); }; });
  await new Promise(r => setTimeout(r, 1000));
  await p.evaluate(() => window.__H.goVirtual()); await new Promise(r => setTimeout(r, 1500));
  await p.evaluate(() => { for (let i = 0; i < 4; i++) window.__H.step(1000 / 30); });
  await p.evaluate(() => { const H = window.__H, V = H.cam.position.constructor; H.heads = []; H.scene.traverse(o => { if (o.isBone && o.name === 'head') H.heads.push(o); });
    H.mouth = (() => { let b = null, d = 9; const h0 = H.heads[0].getWorldPosition(new V()); H.scene.traverse(o => { if (o.name === 'mouth') { const x = o.getWorldPosition(new V()).distanceTo(h0); if (x < d) { d = x; b = o; } } }); return b; })();
    H.smooth = dt => { { const a = H.mouth.getWorldPosition(new V()), h = H.heads[0].getWorldPosition(new V()); const y = Math.max(-1.0, Math.min(1.0, Math.atan2(a.x - h.x, a.z - h.z)));
        if (H.myaw === undefined || H.reset) H.myaw = y; else H.myaw += (y - H.myaw) * (1 - Math.exp(-dt / 0.6)); }   // facing yaw (clamped to the room front, +-57 deg), smoothed 0.6 s
 H.sm = H.sm || []; H.heads.forEach((o, i) => { const w = o.getWorldPosition(new V()); if (!H.sm[i] || H.reset) H.sm[i] = w; else H.sm[i].lerp(w, 1 - Math.exp(-dt / 0.25)); }); H.reset = false; };
    let bx = null; H.scene.traverse(o => { if (o.isMesh && !bx && o.geometry) { o.geometry.computeBoundingBox(); bx = o.geometry.boundingBox.constructor; } });
    H.boxes = []; H.scene.traverse(o => { if (!o.isMesh || o.isSkinnedMesh) return; let q = o, skin = false; while (q) { if (q.isBone || (q.children || []).some(c => c.isBone)) { skin = true; break; } q = q.parent; } if (skin) return;
      const b = new bx().setFromObject(o), sz = [b.max.x - b.min.x, b.max.y - b.min.y, b.max.z - b.min.z]; if (Math.max(...sz) > 3.5 || Math.max(...sz) < 0.05) return; H.boxes.push([b.min.x, b.min.y, b.min.z, b.max.x, b.max.y, b.max.z, o.name || o.parent?.name || '?']); });
    H.bones = []; H.scene.traverse(o => { if (o.isBone && /^(head|chest|hips)$/.test(o.name)) H.bones.push(o); }); });
  const clear = {}, cams = {}, tracks = {}; let sceneN = 0; const t0 = Date.now(), tag = want.join('-');
  for (const S of run) {
    const nS = Math.round(S.s0 * FPS), n0 = Math.round(S.r0 * FPS), n1 = Math.round(S.r1 * FPS);
    // advance the scene clock to the shot's scene time (heads smoothed on the way so the follow starts settled)
    await p.evaluate(k => { const H = window.__H; H.reset = true; for (let i = 0; i < k; i++) { H.step(1000 / 30); if (k - i < 40) H.smooth(1 / 30); } if (H.reset) H.smooth(1 / 30); }, nS - sceneN); sceneN = nS;
    if (S.waitStill) {   // the live loop's timing drifts run to run: start the shot once Marlow has just stopped, facing the room
      const w = await p.evaluate(() => { const H = window.__H, V = H.cam.position.constructor; let still = 0, k = 0, prev = H.heads[0].getWorldPosition(new V());
        let moved = false; for (; k < 1800 && still < 12; k++) { H.step(1000 / 30); H.smooth(1 / 30); const h = H.heads[0].getWorldPosition(new V()), a = H.mouth.getWorldPosition(new V());
          const yaw = Math.atan2(a.x - h.x, a.z - h.z), sp = h.distanceTo(prev) * 30; if (sp > 0.4) moved = true; still = moved && sp < 0.05 && Math.abs(yaw) < 0.25 ? still + 1 : 0; prev = h; }   // he has just walked over and stopped
        return k; }); sceneN += w; console.log('waitStill: started', w, 'frames later'); }
    for (let n = n0; n < n1; n++) {
      const N = NOBLUR ? 1 : 3;   // 180-degree shutter, 3 sub-frames everywhere (cheap at this length)
      for (let k = 0; k < N; k++) {
        const dt = (n - n0) / FPS + (k / N) * (0.5 / FPS); let ka = keyAt(S.K, dt);
        if (S.lock && !S.locked) { S.locked = await p.evaluate(K => { const H = window.__H; const r = q => { if (Array.isArray(q)) return q; const s = H.sm[q.rel]; let o = q.off;
            if (q.rel === 0 && H.myaw !== undefined) { const c = Math.cos(H.myaw), sn = Math.sin(H.myaw); o = [o[0] * c + o[2] * sn, o[1], -o[0] * sn + o[2] * c]; } return [s.x + o[0], s.y + o[1], s.z + o[2]]; };
            return K.map(k => r(k[1])); }, S.K); S.K = S.K.map((k, i) => [k[0], S.locked[i], k[2], k[3]]); ka = keyAt(S.K, dt); }
        const P = {t: n / FPS, u: ka.u, a: {p: ka.a[1], t: ka.a[2], fov: ka.a[3]}, b: {p: ka.b[1], t: ka.b[2], fov: ka.b[3]}};
        const step = k === 0 ? 1000 / FPS - (N - 1) * (500 / FPS / N) : 500 / FPS / N;
        const info = await p.evaluate((P, st, wantLog) => { const H = window.__H; H.pose = P; H.step(st); H.smooth(st / 1000);
          if (!wantLog) return null; const c = H.cam, V = c.position.constructor, cp = c.position; let bd = 1e9;
          for (const o of H.bones) bd = Math.min(bd, o.getWorldPosition(new V()).distanceTo(cp));
          const m = 0.12, inside = H.boxes.filter(b => cp.x > b[0] - m && cp.x < b[3] + m && cp.y > b[1] - m && cp.y < b[4] + m && cp.z > b[2] - m && cp.z < b[5] + m).map(b => b[6]);
          let fd = 1e9; for (const b of H.boxes) { const dx = Math.max(b[0] - cp.x, 0, cp.x - b[3]), dy = Math.max(b[1] - cp.y, 0, cp.y - b[4]), dz = Math.max(b[2] - cp.z, 0, cp.z - b[5]); fd = Math.min(fd, Math.hypot(dx, dy, dz)); }
          const pr = i => { const v = H.heads[i].getWorldPosition(new V()).add(new V(0, 0.32, 0)).project(c); return [+((v.x + 1) / 2 * 1080).toFixed(1), +((1 - v.y) / 2 * 1920).toFixed(1), v.z < 1 ? 1 : 0]; };
          return {cl: [+bd.toFixed(2), inside, +fd.toFixed(2)], cam: H.camLog, tr: {m: pr(0), c1: pr(14), c2: pr(15)}}; }, P, step, k === 0);
        if (k === 0) { clear[n] = info.cl; cams[n] = info.cam; tracks[n] = info.tr; }
        if ((n - n0) % EVERY === 0) await p.screenshot({path: path.join(OUT, `f${String(n).padStart(5, '0')}_${k}.png`)});
      }
      sceneN++;
      if (n % 30 === 0) console.log(`${S.id} reel t=${(n / FPS).toFixed(2)} ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
  }
  fs.writeFileSync(path.join(OUT, `clearance_${tag}.json`), JSON.stringify(clear));
  fs.writeFileSync(path.join(OUT, `cam_${tag}.json`), JSON.stringify(cams));
  fs.writeFileSync(path.join(OUT, `tracks_${tag}.json`), JSON.stringify(tracks));
  console.log('err', await p.evaluate(() => window.__H.err || 'none'), 'blocked', JSON.stringify(blocked));
  await b.close();
})();
