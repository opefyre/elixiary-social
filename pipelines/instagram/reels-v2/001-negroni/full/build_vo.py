#!/usr/bin/env python3
"""build_vo.py: place Emma's ten lines on the reel timeline, write vo/master.wav, word times (whisper) and assets timing JS.
Gaps are designed: 0.7 s silence before the twist (l07) and 0.6 s before the CTA (l10). Run with the vrolen venv."""
import json, os, subprocess, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); VO = os.path.join(HERE, "vo")
GAP = {"l02": 0.55, "l03": 0.35, "l04": 0.35, "l05": 0.3, "l06": 0.35, "l07": 0.7, "l08": 0.35, "l09": 0.45, "l10": 0.6}
TAIL = 1.6
def voiced(x, sr):
    f = int(sr * 0.01); e = np.array([np.sqrt(np.mean(x[i:i+f] ** 2)) for i in range(0, len(x) - f, f)])
    on = np.where(e > 10 ** (-40 / 20))[0]; return on[0] * 0.01, (on[-1] + 1) * 0.01
t, cues, sr0 = 0.25, [], None
for i in range(1, 11):
    lid = f"l{i:02d}"; x, sr = sf.read(os.path.join(VO, lid + ".wav")); sr0 = sr0 or sr
    if x.ndim > 1: x = x.mean(1)
    a, b = voiced(x, sr)
    if lid != "l01": t = prev_end + GAP[lid] - a
    cues.append({"id": lid, "t": round(t, 3), "file": f"vo/{lid}.wav", "speech": [round(t + a, 3), round(t + b, 3)]})
    prev_end = t + b
dur = round(prev_end + TAIL, 2)
m = np.zeros(int(dur * sr0) + 1)
for c in cues:
    x, sr = sf.read(os.path.join(HERE, c["file"])); x = x.mean(1) if x.ndim > 1 else x
    s = int(c["t"] * sr0); m[s:s + len(x)] += x[: len(m) - s]
sf.write(os.path.join(VO, "master.wav"), m, sr0)
from faster_whisper import WhisperModel
import whisperx
model = WhisperModel("small.en", device="cpu", compute_type="int8")
segs, _ = model.transcribe(whisperx.load_audio(os.path.join(VO, "master.wav")), word_timestamps=True, language="en")
words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
json.dump({"duration": dur, "lines": cues, "words": words}, open(os.path.join(VO, "timeline.json"), "w"), indent=1)
print("duration", dur); [print(c["id"], c["speech"]) for c in cues]; print(len(words), "words")
