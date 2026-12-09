"""measure.py <ref.wav> <wav...>  -> JSON lines: duration, words/s, F0 median, p10-p90 range (st), speaker similarity to ref.
Run with .venv-chatterbox (parselmouth + Chatterbox VoiceEncoder, a Resemblyzer-style speaker embedder)."""
import sys, json, re, os, numpy as np, librosa, parselmouth, torch
from chatterbox.models.voice_encoder import VoiceEncoder
from huggingface_hub import hf_hub_download
from safetensors.torch import load_file
TEXT = {"L1": "The first Negroni? Barely any gin.", "L2": "But the man who made the first one",
        "L3": "Equal parts? That came decades later.", "L4": "Want yours made your way? Ask Elixiary."}
ve = VoiceEncoder(); ve.load_state_dict(load_file(hf_hub_download("ResembleAI/chatterbox", "ve.safetensors"))); ve.eval()
def emb(y, sr): return ve.embeds_from_wavs([y.astype(np.float32)], sr, as_spk=True)
ref, rsr = librosa.load(sys.argv[1], sr=16000); E = emb(ref, rsr)
def line_of(p):
    m = re.search(r"(L[1-4])", os.path.basename(p)); return m.group(1) if m else None
for p in sys.argv[2:]:
    y, sr = librosa.load(p, sr=None)
    yt, _ = librosa.effects.trim(y, top_db=35); dur = len(yt) / sr
    snd = parselmouth.Sound(yt.astype(np.float64), sr)
    f0 = snd.to_pitch_ac(time_step=0.01, pitch_floor=90, pitch_ceiling=500).selected_array["frequency"]; f0 = f0[f0 > 0]
    st = 12 * np.log2(f0 / np.median(f0)) if len(f0) else np.array([0.0])
    lid = line_of(p); nw = len(TEXT[lid].split()) if lid else None
    sim = float(emb(librosa.resample(y, orig_sr=sr, target_sr=16000), 16000) @ E)
    print(json.dumps(dict(file=p, dur=round(dur, 2), wps=round(nw / dur, 2) if nw else None, f0_med=round(float(np.median(f0)), 1) if len(f0) else None,
        range_st=round(float(np.percentile(st, 90) - np.percentile(st, 10)), 2), sd_st=round(float(np.std(st)), 2), spk_sim=round(sim, 3))), flush=True)
