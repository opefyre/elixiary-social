#!/usr/bin/env python3
"""prep_vo.py (048 v2): ElevenLabs takes (vo/el/<voice>.wav + .json, made with tools/voice/tts.py) -> one clip per line in vo/.
Cuts each line on its character alignment snapped to silence (tools/voice/cut.py logic), shrinks the hook's "..." pause to
0.12 s and speeds the hook up x1.40 (atempo, pitch kept) so it lands close to v1's pace (owner: v1 hook +5 % slower), then
m03/m04/m06/m07 come from the slower Marlow retake m2; levels every clip to about -16.5 dB mean with a -1.5 dBFS limiter (V5). Voices: c1 Jessica, c2 Callum, m Daniel (ids in credits.md)."""
import json, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); VO = os.path.join(HERE, "vo"); EL = os.path.join(VO, "el")
src = open(os.path.join(HERE, "../../tools/voice/cut.py")).read().split("if __name__")[0]
src = src.replace("def cut(take, phrase, out, pad=.04, tempo=None):", "def cut(take, phrase, out, pad=.04, tempo=None, start=0):").replace("i = s.find(phrase)", "i = s.find(phrase, start)")
exec(src)
mt = "".join(json.load(open(os.path.join(EL, "m.json")))["a"]["characters"])
JOBS = [("c1", "Got anything with vodka, beer... and Jägermeister?", "c01", 0), ("c1", "...okay, that's good.", "c02", 0), ("c2", "Peach. And carrot.", "c03", 0),
        ("m", "...Say less.", "m01", 0), ("m", "Say less.", "m02", mt.find("...Say less.") + 5), ("m2", "Every one of them ordered with one comment on our reel.", "m03", 0),
        ("m2", "Now they've got a drink with their name, and a seat here.", "m04", 0), ("m", "Most votes on Sunday wears the crown.", "m05", 0),
        ("m2", "So. What are you having?", "m06", 0), ("m2", "Comment yours, and I'll make you a recipe with your name, in our virtual bar.", "m07", 0)]
TEMPO = {"c01": 1.40, "m04": 0.92, "m06": 0.92}   # m2 = Marlow retake (eleven_v3, [slowly, dry]) for the pace gate V6
for take, phrase, lid, st in JOBS:
    raw = os.path.join(VO, lid + ".raw.wav"); cut(os.path.join(EL, take), phrase, raw, start=st)
    if lid == "c01":   # shrink the "..." pause (>= 0.2 s) to 0.12 s before the tempo change
        import numpy as np, soundfile as sf
        x, sr = sf.read(raw); f = int(sr * 0.01); e = np.array([np.sqrt(np.mean(x[i:i+f] ** 2)) for i in range(0, len(x) - f, f)]); on = e > 10 ** (-40 / 20); idx = np.where(on)[0]
        k = idx[0]; gaps = []
        while k < idx[-1]:
            if not on[k]:
                j = k
                while j < idx[-1] and not on[j]: j += 1
                if j - k >= 20: gaps.append((k, j))
                k = j
            k += 1
        for k, j in reversed(gaps): x = np.concatenate([x[:(k + 6) * f], x[(j - 6) * f:]])
        sf.write(raw, x, sr)
    mean = float(re.search(r"mean_volume: (-?[\d.]+)", subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", (f"atempo={TEMPO[lid]}," if lid in TEMPO else "") + "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr).group(1))
    af = (f"atempo={TEMPO[lid]}," if lid in TEMPO else "") + f"volume={-16.5 - mean:.2f}dB,alimiter=limit=0.84:level=0"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", af, "-ar", "44100", "-ac", "1", os.path.join(VO, lid + ".wav")], check=True); os.remove(raw)
