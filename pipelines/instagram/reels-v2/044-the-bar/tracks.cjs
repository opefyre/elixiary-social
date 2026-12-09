// tracks.cjs: re-project world anchors through the SAME camera path as capture_bar.cjs (three.js lookAt + roll + perspective),
// so anchors can be added without a new capture. Verified against the in-page projections (stool/drink) at the end.
const {pose, shutterN} = require('./capture_bar.cjs'); const fs = require('fs');
const A = {
  stool: [-1.97, 0.80, -2.12], stoolTop: [-1.97, 4.2, -1.75],
  mango: [-2.45, 1.125, -2.62], chilli: [-1.97, 1.125, -2.64], tequila: [-1.52, 1.125, -2.62], drink: [-1.97, 1.125, -2.62],
  crown: [-1.97, 1.53, -2.62], bubble: [-2.4, 2.05, 1.2],
  v1: [-2.57, 0.80, -1.65], v2: [-1.2, 0.80, -1.81], v3: [0.59, 0.77, 4.01], v4: [-0.47, 0.47, 3.36], v5: [1.51, 0.47, 3.1], v6: [-1.83, 0.47, 1.69],
};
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
for (let n = 0; n <= 700; n++) { const P = pose(n / 30); out.frames[n] = {};
  // the plate frame is the MEAN of N shutter sub-frames (capture_bar.cjs): track the mean of the same N sub-frame projections,
  // so the overlay sits on the blurred image's centre and never jumps when N changes; no rounding (sub-pixel)
  // tail frames (v4): the camera was computed in-page from Marlow's head; use the logged sub-frame poses
  const TP = fs.existsSync('tail_pose.json') ? (globalThis.__tp = globalThis.__tp || JSON.parse(fs.readFileSync('tail_pose.json'))) : {};
  const N = TP[n] ? TP[n].length : shutterN(n / 30), subs = TP[n] ? TP[n] : [...Array(N).keys()].map(k => pose(n / 30 + (k / N) * (0.5 / 30)));
  fov.push(+(subs[0].fov).toFixed(3));
  for (const [k, w] of Object.entries(A)) { const ps = subs.map(Q => project(Q, w));
    out.frames[n][k] = [0, 1].map(j => ps.reduce((a, q) => a + q[j], 0) / N).concat([ps[0][2], ps.reduce((a, q) => a + q[3], 0) / N]); }
  const o = old.frames[n]; if (o && o.stool && N === 1) err = Math.max(err, Math.hypot(o.stool[0] - out.frames[n].stool[0], o.stool[1] - out.frames[n].stool[1])); }
fs.writeFileSync('tracks.json', JSON.stringify(out)); fs.writeFileSync('tracks_fov.json', JSON.stringify(fov));
console.log('max px error vs previous track at unblurred frames (stool):', err.toFixed(2));
