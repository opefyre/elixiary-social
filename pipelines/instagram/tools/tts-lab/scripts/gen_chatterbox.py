"""Chatterbox (original, MIT) emotion tests cloned from the neutral Emma reference. Run from tts-lab with .venv-chatterbox."""
import sys, time, json, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
dev = "mps" if torch.backends.mps.is_available() else "cpu"
t0 = time.time(); m = ChatterboxTTS.from_pretrained(device=dev); print("load", dev, round(time.time()-t0, 1), "s")
REF = sys.argv[1] if len(sys.argv) > 1 else "refs/emma_ref.wav"
OUT = sys.argv[2] if len(sys.argv) > 2 else "samples/chatterbox"
L = {"L1": "The first Negroni? Barely any gin.", "L2": "But the man who made the first one...",
     "L3": "Equal parts? That came decades later.", "L4": "Want yours made your way? Ask Elixiary."}
# (id, line, emotion label, exaggeration, cfg_weight, temperature)
JOBS = [
  ("L1_neutral", "L1", "neutral", 0.5, 0.5, 0.8), ("L1_curious", "L1", "curious/teasing", 0.7, 0.35, 0.8),
  ("L2_neutral", "L2", "neutral", 0.5, 0.5, 0.8), ("L2_tense", "L2", "tension (slow, low)", 0.45, 0.25, 0.7),
  ("L3_neutral", "L3", "neutral", 0.5, 0.5, 0.8), ("L3_satisfied", "L3", "satisfied reveal", 0.35, 0.3, 0.7),
  ("L4_neutral", "L4", "neutral", 0.5, 0.5, 0.8), ("L4_warm", "L4", "warm bright button", 0.75, 0.4, 0.8),
  # exaggeration sweep on the hook
  ("L1_exag0.25", "L1", "sweep", 0.25, 0.5, 0.8), ("L1_exag0.9", "L1", "sweep", 0.9, 0.35, 0.8), ("L1_exag1.2", "L1", "sweep", 1.2, 0.3, 0.8),
]
only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
log = []
for jid, lid, emo, ex, cfg, temp in JOBS:
    if only and jid not in only: continue
    for seed in (1, 2):
        torch.manual_seed(seed)
        t = time.time()
        wav = m.generate(L[lid], audio_prompt_path=REF, exaggeration=ex, cfg_weight=cfg, temperature=temp)
        dt = time.time() - t; dur = wav.shape[-1] / m.sr
        fn = f"{OUT}/cb_{jid}_s{seed}.wav"; ta.save(fn, wav, m.sr)
        log.append(dict(file=fn, line=lid, emotion=emo, exaggeration=ex, cfg_weight=cfg, temperature=temp, seed=seed, gen_s=round(dt, 2), audio_s=round(dur, 2)))
        print(fn, f"gen {dt:.1f}s for {dur:.2f}s audio (RTF {dt/dur:.2f})", flush=True)
json.dump(log, open(f"{OUT}/gen_log.json", "w"), indent=1)
