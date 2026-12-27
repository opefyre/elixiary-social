#!/usr/bin/env python3
"""build_vo.py: place the narrator's lines on the reel clock with the beat sheet's designed gaps (storyboard.md "Gap before"),
write vo/master.wav and vo/timeline.json (line cues + whisper word stamps). Run with the vrolen venv."""
import json, os, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); VO = os.path.join(HERE, "vo")
IDS = [l["id"] for l in json.load(open(os.path.join(VO, "lines.json")))]
GAP = {"s02": 0.35, "s03": 2.56, "s04": 0.45, "s05": 2.56, "s06": 0.45, "s07": 2.56, "s08": 0.5, "s09": 2.56, "s10": 0.55, "s11": 2.56}   # the 3-2-1 guessing pause before each answer (017 grammar)
START, TAIL = 0.03, 1.4
def voiced(x, sr):
    f = int(sr * 0.01); e = np.array([np.sqrt(np.mean(x[i:i+f] ** 2)) for i in range(0, len(x) - f, f)])
    on = np.where(e > 10 ** (-40 / 20))[0]; return on[0] * 0.01, (on[-1] + 1) * 0.01
def tighten(lid, text):   # V2: a pause the punctuation doesn't call for (Kokoro breathes mid-phrase) shrinks to 0.15 s
    p = os.path.join(VO, lid + ".wav"); x, sr = sf.read(p); x = x.mean(1) if x.ndim > 1 else x
    f = int(sr * 0.01); e = np.array([np.sqrt(np.mean(x[i:i+f] ** 2)) for i in range(0, len(x) - f, f)]); on = e > 10 ** (-40 / 20)
    idx = np.where(on)[0]; a, b = idx[0], idx[-1]; gaps, k = [], a
    while k < b:
        if not on[k]:
            j = k
            while j < b and not on[j]: j += 1
            if j - k >= 25: gaps.append((k, j))
            k = j
        k += 1
    keep = len(__import__("re").findall(r"[,:;.?!](?!\s*$)", text.strip()))   # internal punctuation only
    gaps = sorted(gaps, key=lambda g: g[1] - g[0], reverse=True)[keep:]
    for k, j in sorted(gaps, reverse=True):
        x = np.concatenate([x[:k * f + 7 * f], x[j * f - 8 * f:]])
    sf.write(p, x, sr); return len(gaps)
for l in json.load(open(os.path.join(VO, "lines.json"))):
    if "take" not in l: print("tightened", l["id"], tighten(l["id"], l["text"]))   # an approved take is never re-cut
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
import subprocess as _sp
segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(np.frombuffer(_sp.run(["ffmpeg","-loglevel","error","-i",os.path.join(VO,"master.wav"),"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32), word_timestamps=True, language="en")
words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
json.dump({"duration": dur, "lines": cues, "words": words}, open(os.path.join(VO, "timeline.json"), "w"), indent=1)
for c in cues: print(c["id"], c["speech"])
print("duration", dur); print(" ".join(w["w"] for w in words))
