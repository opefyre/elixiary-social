#!/usr/bin/env python3
"""build_vo.py: place the ElevenLabs (Callum) lines cut from vo/el/take1.wav on the reel clock with the designed gaps
(2.56 s ticking guess pause before each answer, owner rule 2026-11-20), write vo/master.wav and vo/timeline.json
(line cues + whisper word stamps). Needs numpy, soundfile, faster-whisper (any venv)."""
import json, os, subprocess, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); VO = os.path.join(HERE, "vo")
IDS = [l["id"] for l in json.load(open(os.path.join(VO, "lines.json")))]
GAP = {"s02": 0.35, "s03": 0.45, "s04": 2.56, "s05": 0.45, "s06": 2.56, "s07": 0.45, "s08": 2.56, "s09": 0.5, "s10": 2.56, "s11": 0.55}
START, TAIL = 0.10, 1.4
def voiced(x, sr):
    f = int(sr * 0.01); e = np.array([np.sqrt(np.mean(x[i:i+f] ** 2)) for i in range(0, len(x) - f, f)])
    on = np.where(e > 10 ** (-40 / 20))[0]; return on[0] * 0.01, (on[-1] + 1) * 0.01
cues, sr0, prev = [], None, None
for lid in IDS:
    x, sr = sf.read(os.path.join(VO, lid + ".wav")); sr0 = sr0 or sr; x = x.mean(1) if x.ndim > 1 else x
    a, b = voiced(x, sr)
    t = START - a if prev is None else prev + GAP[lid] - a
    cues.append({"id": lid, "t": round(t, 3), "file": f"vo/{lid}.wav", "speech": [round(t + a, 3), round(t + b, 3)]}); prev = t + b
dur = round(prev + TAIL, 2); m = np.zeros(int(dur * sr0) + 1)
for c in cues:
    x, _ = sf.read(os.path.join(HERE, c["file"])); x = x.mean(1) if x.ndim > 1 else x
    s = int(c["t"] * sr0); m[max(0, s):s + len(x)] += x[max(0, -s): len(m) - s]
sf.write(os.path.join(VO, "master.wav"), m, sr0)
from faster_whisper import WhisperModel
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(VO, "master.wav"), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(pcm, word_timestamps=True, language="en")
words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
json.dump({"duration": dur, "lines": cues, "words": words}, open(os.path.join(VO, "timeline.json"), "w"), indent=1)
for c in cues: print(c["id"], c["speech"])
print("duration", dur); print(" ".join(w["w"] for w in words))
