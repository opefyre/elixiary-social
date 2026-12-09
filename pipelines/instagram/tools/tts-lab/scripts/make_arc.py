"""make_arc.py <out.wav> <L1.wav> <L2.wav> <L3.wav> <L4.wav>: trim, RMS-match (-20 dBFS), join with designed gaps (0.2 / 0.5 / 0.35 s)."""
import sys, numpy as np, librosa, soundfile as sf
SR = 44100; GAPS = [0.2, 0.5, 0.35]
out = []
for i, p in enumerate(sys.argv[2:6]):
    y, _ = librosa.load(p, sr=SR); y, _ = librosa.effects.trim(y, top_db=35)
    y = y * (10 ** (-20 / 20) / (np.sqrt(np.mean(y ** 2)) + 1e-9)); y = np.clip(y, -0.89, 0.89)
    out.append(y)
    if i < 3: out.append(np.zeros(int(GAPS[i] * SR)))
sf.write(sys.argv[1], np.concatenate(out), SR)
