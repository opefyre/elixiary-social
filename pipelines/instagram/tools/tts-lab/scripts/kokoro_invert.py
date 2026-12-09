"""Learn a Kokoro 'emotion delta' for bf_emma from a reference recording of an emotional read of the same sentence.
Optimises only the prosody half (dims 128:256) of Emma's style row so Kokoro's predicted F0 contour + length match the reference
(pitch tracked with Praat). The timbre half is untouched, so the voice stays Emma. The learned delta (s_opt - s_emma) is saved
and can be added to Emma's style for OTHER sentences (transfer test).
usage: kokoro_invert.py <ref.wav> "<same text>" <name> [steps]"""
import sys, os, numpy as np, torch, parselmouth, librosa, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__))
import kokoro_emotion as KE
ref, text, name = sys.argv[1], sys.argv[2], sys.argv[3]; steps = int(sys.argv[4]) if len(sys.argv) > 4 else 150
M, P = KE.M, KE.P
for p_ in M.parameters(): p_.requires_grad_(False)
E = KE.voice("bf_emma")
ps = next(iter(P(text, voice=E, speed=0.85))).phonemes
ids = torch.LongTensor([[0, *[M.vocab[c] for c in ps if c in M.vocab], 0]])
s0 = E[len(ps) - 1].clone()                                   # (1,256)
# reference pitch contour (semitones re 100 Hz) over its voiced span, plus its length
y, sr = librosa.load(ref, sr=24000); y, _ = librosa.effects.trim(y, top_db=35)
f = parselmouth.Sound(y.astype(np.float64), sr).to_pitch_ac(time_step=0.0125, pitch_floor=90, pitch_ceiling=500).selected_array["frequency"]
vi = np.nonzero(f)[0]; f = f[vi[0]:vi[-1] + 1]; tgt_v = f > 0
tgt_st = np.where(tgt_v, 12 * np.log2(np.maximum(f, 1) / 100), 0)
tgt_len = len(y) / sr
# Kokoro's predicted length includes edge silence and pauses that trimming removes: add the baseline's untrimmed-minus-trimmed offset
_b = next(iter(P(text, voice=E, speed=0.85))).audio.numpy(); _bt, _ = librosa.effects.trim(_b, top_db=35)
tgt_len = tgt_len + (len(_b) - len(_bt)) / 24000
tgt_sd = float(np.std(tgt_st[tgt_v]))
speed = 0.85
L = torch.full((1,), ids.shape[-1], dtype=torch.long); mask = torch.gt(torch.arange(L.max()).unsqueeze(0) + 1, L.unsqueeze(1))
with torch.no_grad():
    d_en = M.bert_encoder(M.bert(ids, attention_mask=(~mask).int())).transpose(-1, -2)
    t_en = M.text_encoder(ids, L, mask)
def run(sp, grad=True):
    s = sp
    d = M.predictor.text_encoder(d_en, s, L, mask); x, _ = M.predictor.lstm(d)
    dur = torch.sigmoid(M.predictor.duration_proj(x)).sum(axis=-1) / speed
    pd = torch.round(dur.detach()).clamp(min=1).long().squeeze()
    idx = torch.repeat_interleave(torch.arange(ids.shape[1]), pd)
    aln = torch.zeros((ids.shape[1], idx.shape[0])); aln[idx, torch.arange(idx.shape[0])] = 1; aln = aln.unsqueeze(0)
    F0, N = M.predictor.F0Ntrain(d.transpose(-1, -2) @ aln, s)
    return dur, F0[0], N, aln
pros = s0[:, 128:].clone().requires_grad_(True)
opt = torch.optim.Adam([pros], lr=0.01)
frame_s = None
for it in range(steps):
    dur, F0, N, aln = run(pros)
    if frame_s is None: frame_s = (tgt_len * 0) + 1  # placeholder
    v = (F0 > 60).detach().numpy(); vi = np.nonzero(v)[0]
    span = F0[vi[0]:vi[-1] + 1]
    # resample target contour to the predicted span length
    tt = np.interp(np.linspace(0, len(tgt_st) - 1, len(span)), np.arange(len(tgt_st)), tgt_st)
    tv = np.interp(np.linspace(0, len(tgt_v) - 1, len(span)), np.arange(len(tgt_v)), tgt_v.astype(float)) > 0.5
    mk = torch.tensor(tv & v[vi[0]:vi[-1] + 1])
    pst = 12 * torch.log2(span.clamp(min=1) / 100)
    l_f0 = ((pst - torch.tensor(tt, dtype=torch.float32))[mk] ** 2).mean()
    # length: total predicted frames (Kokoro: 1 duration unit = 600 samples at 24 kHz = 25 ms)
    l_len = ((dur.sum() * 0.025 - tgt_len) ** 2)
    l_reg = ((pros - s0[:, 128:]) ** 2).mean()
    l_sd = (pst[mk].std() - tgt_sd) ** 2
    loss = l_f0 + 3 * l_sd + 20 * l_len + 20 * l_reg
    opt.zero_grad(); loss.backward(); opt.step()
    if it % 25 == 0 or it == steps - 1:
        print(f"it {it} sd {pst[mk].std().item():.2f}/{tgt_sd:.2f} f0 {l_f0.item():.2f} st^2  len {dur.sum().item()*0.025:.2f}s/{tgt_len:.2f}s  reg {l_reg.item():.4f}", flush=True)
delta = (pros.detach() - s0[:, 128:])
os.makedirs("samples/kokoro_invert", exist_ok=True); torch.save(delta, f"samples/kokoro_invert/delta_{name}.pt")
def apply(scale):
    V = E.clone(); V[..., 128:] = V[..., 128:] + scale * delta; return V
for sc in (1.0,):
    a, _ = KE.synth(text, apply(sc)); KE.save(f"samples/kokoro_invert/kinv_L1_{name}_fit.wav", a)
for lid, t in {"L3": "Equal parts? That came decades later.", "L4": "Want yours made your way? Ask Elixiary."}.items():
    for sc in (0.6, 1.0):
        a, _ = KE.synth(t, apply(sc)); KE.save(f"samples/kokoro_invert/kinv_{lid}_{name}_transfer{int(sc*100)}.wav", a)
print("done")
