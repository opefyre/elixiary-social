// camera_check.cjs (048): per-frame camera speed (position m/s, aim m/s, turn deg/s) from the REAL logged camera of every shot
// (cam_*.json from capture_bar.cjs), skipping the cuts between shots, against 045's maxima (5.82 / 5.60 / 56.9);
// plus the per-frame clearance log (nearest character bone, nearest furniture, frames inside furniture).
// usage: node camera_check.cjs <capture_dir>   → qa/camera.json
const c = require('./capture_bar.cjs'), fs = require('fs'), path = require('path');
const dir = process.argv[2], cam = {}, C = {};
for (const f of fs.readdirSync(dir)) { if (/^cam_.*\.json$/.test(f)) Object.assign(cam, JSON.parse(fs.readFileSync(path.join(dir, f)))); if (/^clearance_.*\.json$/.test(f)) Object.assign(C, JSON.parse(fs.readFileSync(path.join(dir, f)))); }
const N = Math.round(c.END * 30), cuts = c.SHOTS.map(s => Math.round(s.r0 * 30));
const sub = (a, b) => a.map((v, i) => v - b[i]), len = a => Math.hypot(...a), nrm = a => a.map(v => v / len(a));
let mp = [0], ma = [0], mt = [0], missing = 0;
for (let n = 1; n < N; n++) { if (cuts.includes(n)) continue; const A = cam[n - 1], B = cam[n]; if (!A || !B) { missing++; continue; }
  const vp = len(sub(B.p, A.p)) * 30, va = len(sub(B.t, A.t)) * 30, d1 = nrm(sub(A.t, A.p)), d2 = nrm(sub(B.t, B.p));
  const tr = Math.acos(Math.min(1, d1.reduce((s, v, i) => s + v * d2[i], 0))) * 180 / Math.PI * 30;
  if (vp > mp[0]) mp = [vp, n / 30]; if (va > ma[0]) ma = [va, n / 30]; if (tr > mt[0]) mt = [tr, n / 30]; }
const out = {frames_logged: Object.keys(cam).length, frames_missing: missing, pos_max_ms: [+mp[0].toFixed(2), +(mp[1] || 0).toFixed(2)], aim_max_ms: [+ma[0].toFixed(2), +(ma[1] || 0).toFixed(2)],
  turn_max_dps: [+mt[0].toFixed(1), +(mt[1] || 0).toFixed(2)], limits: [5.82, 5.60, 56.9], cuts_s: c.SHOTS.map(s => s.r0)};
out.speed_pass = mp[0] <= 5.82 && ma[0] <= 5.60 && mt[0] <= 56.9 && missing === 0;
let pp = [9e9], fp = [9e9], inside = [];
for (const [n, [bd, ins, fd]] of Object.entries(C)) { if (bd < pp[0]) pp = [bd, n / 30]; if (fd < fp[0]) fp = [fd, n / 30]; if (ins.length) inside.push(+(n / 30).toFixed(2)); }
out.clearance = {frames: Object.keys(C).length, nearest_person_bone_m: pp, nearest_furniture_m: fp, frames_inside_furniture: inside.length, inside_at_s: inside.slice(0, 20)};
out.clearance_pass = inside.length === 0 && pp[0] >= 0.5;
fs.mkdirSync('qa', {recursive: true}); fs.writeFileSync('qa/camera.json', JSON.stringify(out, null, 1)); console.log(JSON.stringify(out));
