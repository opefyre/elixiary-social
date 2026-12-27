#!/usr/bin/env python3
"""prep_vo.py: cut the eleven script lines out of the ElevenLabs take vo/el/take1 (quietest point between neighbouring lines, found from the
take's character stamps), speed the hook up 1.12x (pitch kept), level each clip to -16.5 dB mean with a limiter, write vo/lines.json."""
import json, os, re, subprocess, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); VO = os.path.join(HERE, "vo"); EL = os.path.join(VO, "el")
rows = [re.sub(r"^\[[^\]]*\]\s*", "", l.strip()) for l in open(os.path.join(EL, "lines.txt")) if l.strip()]   # the last one is the filler "Cheers."
a = json.load(open(os.path.join(EL, "take1.json")))["a"]; s = "".join(a["characters"]); st = a["character_start_times_seconds"]; en = a["character_end_times_seconds"]
x, sr = sf.read(os.path.join(EL, "take1.wav")); x = x.mean(1) if x.ndim > 1 else x
f = int(sr * 0.02); E = np.array([np.sqrt(np.mean(x[i:i + f] ** 2)) for i in range(0, len(x) - f, f // 2)]); H = f // 2 / sr; on = E > 10 ** (-42 / 20)
pos, k = [], 0
for r in rows: i = s.index(r, k); k = i + len(r); pos.append((st[i], en[k - 1]))
def silence(t0, t1):   # middle of the longest quiet stretch around the gap between two lines
    i0, i1 = int(max(0, t0) / H), int(min(len(x) / sr - 0.05, t1) / H); best = (0, (i0 + i1) // 2); run = 0
    for i in range(i0, i1 + 1):
        run = 0 if i >= len(on) or on[i] else run + 1
        if run > best[0]: best = (run, i - run // 2)
    return best[1] * H, best[0] * H
cuts = [0.0]
for (a0, a1), (b0, b1) in zip(pos, pos[1:]): c, g = silence(a1 - 0.25, b0 + 0.25); cuts.append(c); print(f"cut {c:.2f} quiet {g:.2f}s")
out = []
for j, r in enumerate(rows[:11]):
    i = f"s{j + 1:02d}"; y = x[int(cuts[j] * sr):int(cuts[j + 1] * sr)].copy(); n = int(sr * .01)
    e = np.array([np.sqrt(np.mean(y[q:q + n] ** 2)) for q in range(0, len(y) - n, n)]); v = np.where(e > 10 ** (-40 / 20))[0]
    y = y[max(0, v[0] * n - int(.06 * sr)):min(len(y), (v[-1] + 1) * n + int(.1 * sr))]; y[:441] *= np.linspace(0, 1, 441); z = int(.05 * sr); y[-z:] *= np.linspace(1, 0, z)
    raw = os.path.join(VO, i + ".raw.wav"); sf.write(raw, y, sr); pre = "atempo=1.12," if j == 0 else ""
    mean = float(re.search(r"mean_volume: (-?[\d.]+)", subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", pre + "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr).group(1))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", pre + f"volume={-16.5 - mean:.2f}dB,alimiter=limit=0.84:level=0", "-ar", "44100", "-ac", "1", os.path.join(VO, i + ".wav")], check=True); os.remove(raw)
    out.append({"id": i, "text": r, "take": "el/take1"})
json.dump(out, open(os.path.join(VO, "lines.json"), "w"), indent=1)
