"""asr_check.py <wav...> -> word error rate vs the intended line (catches mumbles, skipped/added words, artefacts that break words)."""
import sys, re, os, json
from faster_whisper import WhisperModel
import librosa
TEXT = {"L1": "The first Negroni? Barely any gin.", "L2": "But the man who made the first one",
        "L3": "Equal parts? That came decades later.", "L4": "Want yours made your way? Ask Elixiary."}
m = WhisperModel("medium.en", device="cpu", compute_type="int8")
norm = lambda s: re.sub(r"[^a-z ]", "", s.lower().replace("elixiary", "elixiary")).split()
def wer(r, h):
    d = [[i + j if i * j == 0 else 0 for j in range(len(h) + 1)] for i in range(len(r) + 1)]
    for i in range(1, len(r) + 1):
        for j in range(1, len(h) + 1):
            d[i][j] = min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + (r[i-1] != h[j-1]))
    return d[-1][-1] / len(r)
for p in sys.argv[1:]:
    lid = re.search(r"(L[1-4])", os.path.basename(p)).group(1)
    segs, _ = m.transcribe(librosa.load(p, sr=16000)[0], beam_size=5, language="en")
    hyp = " ".join(s.text for s in segs).strip()
    # brand word is often heard as "Elixiri/Elixery": score it separately
    r = [w for w in norm(TEXT[lid]) if w != "elixiary"]; h = [w for w in norm(hyp) if not w.startswith("elix") and not w.startswith("alix")]
    print(json.dumps(dict(file=p, asr=hyp, wer=round(wer(r, h), 2))), flush=True)
