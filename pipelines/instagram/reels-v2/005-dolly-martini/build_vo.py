#!/usr/bin/env python3
"""build_vo.py: place the narrator's lines on the reel clock with the beat sheet's designed gaps (storyboard.md "Gap before"),
write vo/master.wav and vo/timeline.json (line cues + whisper word stamps). Run with the vrolen venv."""
import json, os, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); VO = os.path.join(HERE, "vo")
IDS = [l["id"] for l in json.load(open(os.path.join(VO, "lines.json")))]
GAP = {"b01b": 0.25, "b02": 0.3, "b03": 0.3, "b04": 0.35, "b04b": 0.2, "b05": 0.4, "b05b": 0.2, "b06": 0.35, "b07": 0.4, "b07a": 0.2, "b07b": 0.35, "b08": 0.2, "b08b": 0.12, "b09": 0.4}
START, TAIL = 0.10, 1.4   # first word at 0.10 s; tail holds the sonic logo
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
KEEP = {"b04"}   # owner-approved take by ear (005 "tea" fix G): used exactly as heard, never tightened
for l in json.load(open(os.path.join(VO, "lines.json"))):
    if l["id"] not in KEEP: print("tightened", l["id"], tighten(l["id"], l["text"]))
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
import whisperx
segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(whisperx.load_audio(os.path.join(VO, "master.wav")), word_timestamps=True, language="en")
words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
json.dump({"duration": dur, "lines": cues, "words": words}, open(os.path.join(VO, "timeline.json"), "w"), indent=1)
for c in cues: print(c["id"], c["speech"])
print("duration", dur); print(" ".join(w["w"] for w in words))
