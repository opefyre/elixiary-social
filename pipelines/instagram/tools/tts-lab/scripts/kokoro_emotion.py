"""Kokoro-82M (PyTorch `kokoro` 0.9.4) emotion experiments for bf_emma.
Kokoro's 256-d style vector = [0:128] decoder/timbre + [128:256] prosody predictor (duration, F0, energy).
Levers tested: full voice blends, prosody-half swaps (Emma timbre, other voice's delivery), prosody-half extrapolation,
in-model F0/energy reshaping between the predictor and the decoder, misaki stress markup."""
import sys, os, json, numpy as np, torch, soundfile as sf
from misaki import espeak as _e  # noqa: the pip espeakng-loader dylib has a broken data path on macOS; use Homebrew espeak-ng
from phonemizer.backend.espeak.wrapper import EspeakWrapper
EspeakWrapper.set_library('/opt/homebrew/lib/libespeak-ng.dylib'); EspeakWrapper.set_data_path(None)
from kokoro import KPipeline
torch.manual_seed(0)
P = KPipeline(lang_code="b", repo_id="hexgrad/Kokoro-82M")
M = P.model
SR = 24000
PIPES = {"b": P}
def pipe(lang):   # G2P per accent (a = American, b = British), one shared model; lang = the voice name's first letter
    if lang not in PIPES: PIPES[lang] = KPipeline(lang_code=lang, repo_id="hexgrad/Kokoro-82M", model=M)
    return PIPES[lang]

def voice(name): return P.load_voice(name).clone()  # (510,1,256)

def synth(text, pack, speed=0.85, f0_k=1.0, f0_st=0.0, end_st=0.0, end_frac=0.3, n_k=1.0, n_db=0.0, lang="b"):
    """f0_k: scale of pitch excursions around the utterance mean (log domain); f0_st: global shift (semitones);
    end_st: extra semitones ramped in over the last end_frac of the line (+ rise, - fall); n_k/n_db: energy curve scale/offset."""
    out = []
    for r in pipe(lang)(text, voice=pack, speed=speed):
        ps = r.phonemes
        ids = torch.LongTensor([[0, *[M.vocab[c] for c in ps if c in M.vocab], 0]])
        ref_s = pack[len(ps) - 1]
        audio = forward(ids, ref_s, speed, f0_k, f0_st, end_st, end_frac, n_k, n_db)
        out.append(audio.numpy())
    return np.concatenate(out), ps

@torch.no_grad()
def forward(input_ids, ref_s, speed, f0_k, f0_st, end_st, end_frac, n_k, n_db):
    self = M
    L = torch.full((1,), input_ids.shape[-1], dtype=torch.long)
    mask = torch.gt(torch.arange(L.max()).unsqueeze(0) + 1, L.unsqueeze(1))
    d_en = self.bert_encoder(self.bert(input_ids, attention_mask=(~mask).int())).transpose(-1, -2)
    s = ref_s[:, 128:]
    d = self.predictor.text_encoder(d_en, s, L, mask)
    x, _ = self.predictor.lstm(d)
    dur = torch.sigmoid(self.predictor.duration_proj(x)).sum(axis=-1) / speed
    pd = torch.round(dur).clamp(min=1).long().squeeze()
    idx = torch.repeat_interleave(torch.arange(input_ids.shape[1]), pd)
    aln = torch.zeros((input_ids.shape[1], idx.shape[0])); aln[idx, torch.arange(idx.shape[0])] = 1; aln = aln.unsqueeze(0)
    en = d.transpose(-1, -2) @ aln
    F0, N = self.predictor.F0Ntrain(en, s)
    # ---- emotion shaping inside the model ----
    v = F0 > 60
    if v.any():
        lf = torch.log(F0.clamp(min=1)); mu = lf[v].mean()
        lf2 = mu + f0_k * (lf - mu) + f0_st * np.log(2) / 12
        T = F0.shape[-1]; vi = torch.nonzero(v[0]).squeeze(-1); start = int(vi[0] + (vi[-1] - vi[0]) * (1 - end_frac))
        ramp = torch.zeros(T); ramp[start:] = torch.linspace(0, 1, T - start); lf2 = lf2 + end_st * np.log(2) / 12 * ramp
        F0 = torch.where(v, torch.exp(lf2), F0)
    N = N.mean() + n_k * (N - N.mean()) + n_db
    t_en = self.text_encoder(input_ids, L, mask)
    return self.decoder(t_en @ aln, F0, N, ref_s[:, :128]).squeeze()

def styled(E, pre):
    """pre['pros'] = {'af_sarah': 0.5}: replace that share of Emma's prosody half with the donor's (timbre half stays Emma)."""
    V = E.clone()
    for dn, w in pre.get("pros", {}).items():
        V[..., 128:] = (1 - w) * V[..., 128:] + w * voice(dn)[..., 128:]
    return V

def shape(pre): return {k: v for k, v in pre.items() if k not in ("pros", "note")}

def save(path, a):
    os.makedirs(os.path.dirname(path), exist_ok=True); sf.write(path, a, SR)

if __name__ == "__main__":
    mode = sys.argv[1]
    E = voice("bf_emma")
    if mode == "survey":   # pitch range of every English voice on L1 to find expressive prosody donors
        names = [n for n in sorted(os.listdir(os.path.dirname(P.load_single_voice.__code__.co_filename)))] if False else None
        from huggingface_hub import list_repo_files
        vs = sorted(f[7:-3] for f in list_repo_files("hexgrad/Kokoro-82M") if f.startswith("voices/") and f[7] in "ab")
        for n in vs:
            a, _ = synth("The first Negroni? Barely any gin.", voice(n)); save(f"samples/kokoro_survey/{n}_L1.wav", a)
        print(" ".join(vs))
    elif mode == "style":  # style-vector variants of the hook line
        txt = "The first Negroni? Barely any gin."; out = "samples/kokoro_style"
        donors = sys.argv[2].split(",")
        mean_p = torch.stack([voice(n) for n in ["bf_emma", "bf_isabella", "bf_alice", "bf_lily", "af_heart", "af_bella", "af_sarah", "af_nicole"]]).mean(0)
        variants = {"A_baseline_emma": E}
        for dn in donors:
            D = voice(dn)
            variants[f"B_fullblend_emma60_{dn}40"] = 0.6 * E + 0.4 * D
            pv = E.clone(); pv[..., 128:] = D[..., 128:]; variants[f"C_prosodyswap_{dn}"] = pv
            pv = E.clone(); pv[..., 128:] = E[..., 128:] + 1.5 * (D[..., 128:] - E[..., 128:]); variants[f"D_prosody_extrap150_{dn}"] = pv
        for a_ in (1.0, 2.0):
            pv = E.clone(); pv[..., 128:] = E[..., 128:] + a_ * (E[..., 128:] - mean_p[..., 128:]); variants[f"E_prosody_awayfrommean{int(a_*100)}"] = pv
        pv = E.clone(); pv[..., 128:] = 1.5 * E[..., 128:]; variants["F_prosody_scale150"] = pv
        pv = E.clone(); pv[..., :128] = 1.15 * E[..., :128]; variants["G_timbre_scale115"] = pv
        for k, pk in variants.items():
            a, _ = synth(txt, pk); save(f"{out}/{k}_L1.wav", a)
        print(list(variants))
    elif mode == "f0":     # in-model F0/energy presets per beat
        out = "samples/kokoro_f0"
        L = {"L1": "The first Negroni? Barely any gin.", "L2": "But the man who made the first one...",
             "L3": "Equal parts? That came decades later.", "L4": "Want yours made your way? Ask Elixiary."}
        PRE = json.load(open("scripts/kokoro_presets.json"))
        jobs = [("L1", "neutral"), ("L1", "curious"), ("L1", "playful"), ("L1", "surprised"),
                ("L2", "neutral"), ("L2", "tense"), ("L2", "intrigued"),
                ("L3", "neutral"), ("L3", "satisfied"), ("L4", "neutral"), ("L4", "warm"), ("L4", "playful")]
        for lid, emo in jobs:
            a, ps = synth(L[lid], E, **PRE[emo]); save(f"{out}/kf0_{lid}_{emo}.wav", a)
            print(lid, emo, PRE[emo], ps)
    elif mode == "emo":    # v2 presets: prosody-half mix from an expressive donor (Emma timbre kept) + in-model F0 shaping + speed
        out = "samples/kokoro_emo"; PRE = json.load(open("scripts/kokoro_emo_presets.json"))
        L = {"L1": "The first Negroni? Barely any gin.", "L2": "But the man who made the first one...",
             "L3": "Equal parts? That came decades later.", "L4": "Want yours made your way? Ask Elixiary."}
        jobs = [("L1", e) for e in PRE] + [("L2", "tense"), ("L2", "intrigued"), ("L3", "satisfied"), ("L4", "warm"), ("L4", "playful")]
        for lid, emo in jobs:
            a, _ = synth(L[lid], styled(E, PRE[emo]), **shape(PRE[emo])); save(f"{out}/kemo_{lid}_{emo}.wav", a); print(lid, emo, PRE[emo])
    elif mode == "stress":
        out = "samples/kokoro_stress"
        for k, t in {"plain": "The first Negroni? Barely any gin.", "stress": "The first Negroni? [Barely](+2) any [gin](+1).",
                     "destress": "The [first](-1) Negroni? Barely any gin."}.items():
            a, ps = synth(t, E); save(f"{out}/kst_L1_{k}.wav", a); print(k, ps)
