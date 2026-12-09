#!/usr/bin/env python3
"""prep_vo.py: cut the ten script lines out of the ElevenLabs take vo/el/take1 (tools/voice/autocut.py, envelope-guided),
speed the hook up 1.12x (atempo, pitch kept; 056 v2), level each clip to about -16.5 dB mean with a -1.5 dBFS limiter, write vo/lines.json."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); VO = os.path.join(HERE, "vo"); EL = os.path.join(VO, "el")
rows = [re.sub(r"^\[[^\]]*\]\s*", "", l.strip()) for l in open(os.path.join(EL, "lines.txt")) if l.strip()][:10]
ids = [f"s{i + 1:02d}" for i in range(10)]
subprocess.run([sys.executable, os.path.join(HERE, "../../tools/voice/autocut.py"), os.path.join(EL, "take1"),
                json.dumps([[t, os.path.join(VO, i + ".raw.wav")] for t, i in zip(rows, ids)])], check=True)
TEMPO = {"s01": 1.12}
import numpy as np, soundfile as sf   # the take's filler "Cheers." ends up in s10's span: cut s10 at its last pause of >= 0.25 s
x10, sr10 = sf.read(os.path.join(VO, "s10.raw.wav")); f10 = int(sr10 * 0.01)
on10 = np.array([np.sqrt(np.mean(x10[i:i + f10] ** 2)) for i in range(0, len(x10) - f10, f10)]) > 10 ** (-42 / 20)
k = len(on10) - 1
while k > 0 and not on10[k]: k -= 1
while k > 0 and on10[k]: k -= 1   # back through "Cheers."
j = k
while j > 0 and not on10[j]: j -= 1
if k - j >= 25: x10 = x10[:(j + 8) * f10]; x10[-int(sr10 * .05):] *= np.linspace(1, 0, int(sr10 * .05)); sf.write(os.path.join(VO, "s10.raw.wav"), x10, sr10); print("s10: filler cut at", round((j + 8) / 100, 2))
for i in ids:
    raw = os.path.join(VO, i + ".raw.wav"); pre = f"atempo={TEMPO[i]}," if i in TEMPO else ""
    mean = float(re.search(r"mean_volume: (-?[\d.]+)", subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", pre + "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr).group(1))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", pre + f"volume={-16.5 - mean:.2f}dB,alimiter=limit=0.84:level=0", "-ar", "44100", "-ac", "1", os.path.join(VO, i + ".wav")], check=True); os.remove(raw)
json.dump([{"id": i, "text": t, "take": "el/take1"} for i, t in zip(ids, rows)], open(os.path.join(VO, "lines.json"), "w"), indent=1)
# 061: autocut's s02 span ran into "A coupe." (3.97-8.48); recut by hand at the silence (7.24-7.76 s, below -50 dB)
x = os.path.join(VO, "s02.raw.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "3.97", "-to", "7.30", "-i", os.path.join(EL, "take1.wav"), "-af", "afade=t=in:d=0.01,afade=t=out:st=3.28:d=0.05", "-ar", "44100", "-ac", "1", x], check=True)
mean = float(re.search(r"mean_volume: (-?[\d.]+)", subprocess.run(["ffmpeg", "-hide_banner", "-i", x, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr).group(1))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", x, "-af", f"volume={-16.5 - mean:.2f}dB,alimiter=limit=0.84:level=0", "-ar", "44100", "-ac", "1", os.path.join(VO, "s02.wav")], check=True); os.remove(x)
