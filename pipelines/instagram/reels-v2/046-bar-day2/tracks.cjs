// tracks.cjs: re-project world anchors through the SAME camera path as capture_bar.cjs (three.js lookAt + roll + perspective),
// so anchors can be added without a new capture. Verified against the in-page projections (stool/drink) at the end.
const {pose, shutterN} = require('./capture_bar.cjs'); const fs = require('fs');
const {K} = require('./capture_bar.cjs');
const A = {...require('./capture_bar.cjs').ANCHORS};
// 046: the order cards stand on the counter top (y 1.15; the surface runs back to z ~ -3.3, checked with markers on f00120/f00210).
// Positions solved against this capture's logged camera so each whole card stays inside x 90-940 / y 230-1480 and off Marlow's face.
Object.assign(A, {c1: [-0.44, 1.15, -2.56], c2: [0.56, 1.15, -2.9], c3: [0.78, 1.15, -3.1]});
const sub = (a, b) => a.map((v, i) => v - b[i]), dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const nrm = a => { const l = Math.hypot(...a); return a.map(v => v / l); };
function project(P, w) {
  const z = nrm(sub(P.p, P.t)); let x = nrm(cross([0, 1, 0], z)); let y = cross(z, x);
  const c = Math.cos(P.roll || 0), s = Math.sin(P.roll || 0); [x, y] = [x.map((v, i) => c * v + s * y[i]), y.map((v, i) => -s * x[i] + c * v)];
  const d = sub(w, P.p), xc = dot(d, x), yc = dot(d, y), zc = dot(d, z), th = Math.tan(P.fov * Math.PI / 360);
  return [((xc / -zc) / (th * 9 / 16) + 1) / 2 * 1080, (1 - (yc / -zc) / th) / 2 * 1920, zc < 0 ? 1 : 0, Math.hypot(...d)];
}
const old = JSON.parse(fs.readFileSync('tracks.json')); const out = {fps: 30, w: 1080, h: 1920, frames: {}}, fov = [];
let err = 0;
const NEND = Math.round(require('./capture_bar.cjs').END * 30);
for (let n = 0; n <= NEND; n++) { const P = pose(n / 30); out.frames[n] = {};
  // the plate frame is the MEAN of N shutter sub-frames (capture_bar.cjs): track the mean of the same N sub-frame projections,
  // so the overlay sits on the blurred image's centre and never jumps when N changes; no rounding (sub-pixel)
  // tail frames (v4): the camera was computed in-page from Marlow's head; use the logged sub-frame poses
  const TP = fs.existsSync('tail_pose.json') ? (globalThis.__tp = globalThis.__tp || JSON.parse(fs.readFileSync('tail_pose.json'))) : {};
  const N = TP[n] ? TP[n].length : shutterN(n / 30), subs = TP[n] ? TP[n] : [...Array(N).keys()].map(k => pose(n / 30 + (k / N) * (0.5 / 30)));
  fov.push(+(subs[0].fov).toFixed(3));
  for (const [k, w] of Object.entries(A)) { const ps = subs.map(Q => project(Q, w));
    out.frames[n][k] = [0, 1].map(j => ps.reduce((a, q) => a + q[j], 0) / N).concat([ps[0][2], ps.reduce((a, q) => a + q[3], 0) / N]); }
  const o = old.frames[n]; if (o && o[n] !== undefined) {} if (o && o.stool && N === 1 && !TP[n]) err = Math.max(err, Math.hypot(o.stool[0] - out.frames[n].stool[0], o.stool[1] - out.frames[n].stool[1])); }
fs.writeFileSync('tracks.json', JSON.stringify(out)); fs.writeFileSync('tracks_fov.json', JSON.stringify(fov));
console.log('max px error vs previous track at unblurred frames (stool):', err.toFixed(2));
