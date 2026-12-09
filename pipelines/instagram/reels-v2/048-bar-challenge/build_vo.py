#!/usr/bin/env python3
"""build_vo.py (048; v2 = ElevenLabs clips from prep_vo.py): place the dialogue on the reel clock. Each line starts at its script time (script.md "t") or, if the
previous line is still running, GAP after it. The two silent build beats (4.3-7.5 s, 11.6-13.5 s) are kept as written.
Writes vo/master.wav and vo/timeline.json (line cues + speaker + faster-whisper word stamps). Run with the vrolen venv."""
import json, os, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); VO = os.path.join(HERE, "vo")
LINES = json.load(open(os.path.join(VO, "lines.json")))
AT = {"c01": 0.04, "m01": 3.1, "c02": 7.5, "c03": 9.0, "m02": 10.45, "m03": 13.4, "m04": 17.22, "m05": 21.07, "m06": 24.13, "m07": 26.01}   # v2: lines start on the v1 cuts (the captured shots are keyed to them)
GAP = {"m04": 0.45, "m05": 0.2, "m06": 0.45, "m07": 0.3}
TAIL = 1.5
def voiced(x, sr):
    f = int(sr * 0.01); e = np.array([np.sqrt(np.mean(x[i:i+f] ** 2)) for i in range(0, len(x) - f, f)])
    on = np.where(e > 10 ** (-40 / 20))[0]; return on[0] * 0.01, (on[-1] + 1) * 0.01
SHRINK = {}   # v2: prep_vo.py shapes the ElevenLabs clips   # Kokoro breathes 0.27 s after "Sunday" (no punctuation there: V2): that pause shrinks to 0.12 s
def shrink(lid, keep):
    p = os.path.join(VO, lid + ".wav"); x, sr = sf.read(p); f = int(sr * 0.01)
    e = np.array([np.sqrt(np.mean(x[i:i+f] ** 2)) for i in range(0, len(x) - f, f)]); on = e > 10 ** (-40 / 20); idx = np.where(on)[0]
    k = idx[0]; cut = []
    while k < idx[-1]:
        if not on[k]:
            j = k
            while j < idx[-1] and not on[j]: j += 1
            if j - k >= 20: cut.append((k, j))
            k = j
        k += 1
    for k, j in reversed(cut):
        n = int(keep * 100); x = np.concatenate([x[:(k + n // 2) * f], x[(j - n // 2) * f:]])
    sf.write(p, x, sr); return len(cut)
for lid, keep in SHRINK.items(): print("shrunk", lid, shrink(lid, keep))
cues, sr0, prev = [], None, -1.0
for l in LINES:
    lid = l["id"]; x, sr = sf.read(os.path.join(VO, lid + ".wav")); sr0 = sr0 or sr; x = x.mean(1) if x.ndim > 1 else x
    a, b = voiced(x, sr)
    s = max(AT[lid], prev + GAP.get(lid, 0.12))
    t = s - a
    cues.append({"id": lid, "speaker": l["speaker"], "voice": l["voice"], "t": round(t, 3), "file": f"vo/{lid}.wav", "speech": [round(s, 3), round(t + b, 3)]}); prev = t + b
# v2: VO_DUR=32.09 = the captured plate
dur = float(os.environ.get("VO_DUR", round(prev + TAIL, 2))); m = np.zeros(int(dur * sr0) + 1)
for c in cues:
    x, _ = sf.read(os.path.join(HERE, c["file"])); x = x.mean(1) if x.ndim > 1 else x
    s = int(c["t"] * sr0); m[max(0, s):s + len(x)] += x[max(0, -s): len(m) - s]
sf.write(os.path.join(VO, "master.wav"), m, sr0)
from faster_whisper import WhisperModel
import whisperx
segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(whisperx.load_audio(os.path.join(VO, "master.wav")), word_timestamps=True, language="en", initial_prompt="Jägermeister, Marlow. Say less. Most votes on Sunday wears the crown. Comment yours.")
words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
words = [w for w in words if any(c["speech"][0] - 0.3 <= w["s"] < c["speech"][1] + 0.05 for c in cues)]   # drop whisper's hallucinated tail
for w in words:   # whisper stamps short lines early: clamp each word into its line's voiced span, keep order
    c = min(cues, key=lambda c: 0 if c["speech"][0] - 0.3 <= w["s"] < c["speech"][1] + 0.05 else 9)
    w["line"] = c["id"]; w["s"] = round(min(max(w["s"], c["speech"][0]), c["speech"][1] - 0.05), 3); w["e"] = round(min(max(w["e"], w["s"] + 0.05), c["speech"][1]), 3)
json.dump({"duration": dur, "lines": cues, "words": words}, open(os.path.join(VO, "timeline.json"), "w"), indent=1, ensure_ascii=False)
for c in cues: print(c["id"], c["speech"])
print("duration", dur); print(" | ".join(f'{w["w"]}@{w["s"]}' for w in words))
