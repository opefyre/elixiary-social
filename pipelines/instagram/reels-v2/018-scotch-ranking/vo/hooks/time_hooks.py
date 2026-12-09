"""time_hooks.py: word stamps for each voiced hook, first word placed at 0.10 s (04 §2). Run with the vrolen venv (copied from 019)."""
import json, os, glob, numpy as np, soundfile as sf, whisperx
from faster_whisper import WhisperModel
D = os.path.dirname(os.path.abspath(__file__)); m = WhisperModel("small.en", device="cpu", compute_type="int8"); out = {}
for p in sorted(glob.glob(os.path.join(D, "h*.wav"))):
    x, sr = sf.read(p); x = x.mean(1) if x.ndim > 1 else x; f = int(sr * .01)
    e = np.array([np.sqrt(np.mean(x[i:i+f] ** 2)) for i in range(0, len(x) - f, f)]); a = np.where(e > 10 ** (-40 / 20))[0][0] * .01
    segs, _ = m.transcribe(whisperx.load_audio(p), word_timestamps=True, language="en")
    w = [[x.word.strip(), round(x.start - a + .10, 2), round(x.end - a + .10, 2)] for s in segs for x in s.words]
    out[os.path.basename(p)] = {"onset": a, "words": w}; print(os.path.basename(p), " ".join(f"{t}@{s}-{e}" for t, s, e in w))
json.dump(out, open(os.path.join(D, "timing.json"), "w"), indent=1)
