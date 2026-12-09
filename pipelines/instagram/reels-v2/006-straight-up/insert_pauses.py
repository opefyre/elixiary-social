#!/usr/bin/env python3
"""insert_pauses.py: add designed silence after given words inside a line take (vo/<id>.wav), at the word's end (Whisper
word stamps), so a list or a clause reads clearly for non-native listeners. Run after kokoro_reel.py, before build_vo.py
(build_vo keeps pauses that match punctuation). PAUSES = {line: [(word, n-th occurrence, seconds)]}."""
import os, re, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
import whisperx
HERE = os.path.dirname(os.path.abspath(__file__)); VO = os.path.join(HERE, "vo")
PAUSES = {"c07": [("neat", 1, 0.35), ("up", 1, 0.35)], "c02": [("bars", 1, 0.25)]}
m = WhisperModel("small.en", device="cpu", compute_type="int8")
for lid, plan in PAUSES.items():
    p = os.path.join(VO, lid + ".wav"); x, sr = sf.read(p); x = x.mean(1) if x.ndim > 1 else x
    segs, _ = m.transcribe(whisperx.load_audio(p), word_timestamps=True, language="en")
    ws = [w for s in segs for w in s.words]
    cuts = []
    for word, n, sec in plan:
        hits = [w for w in ws if re.sub(r"[^\w']", "", w.word).lower() == word]
        cuts.append((hits[n - 1].end, sec))
    for t, sec in sorted(cuts, reverse=True):
        i = int(t * sr); x = np.concatenate([x[:i], np.zeros(int(sec * sr)), x[i:]])
    sf.write(p, x, sr); print(lid, [(round(t, 2), s) for t, s in cuts])
