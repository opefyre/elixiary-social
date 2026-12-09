"""kokoro_reel.py: production narration with the approved emotion presets (11-voice §2.7). Emma's timbre half is kept; the
delivery half and pitch curve follow the line's preset; the beat sheet's speed wins over the preset speed.
Usage (from tools/tts-lab): .venv-kokoro/bin/python scripts/kokoro_reel.py <episode>/vo/lines.json <episode>/vo
lines.json: [{"id": "b01", "text": "...", "preset": "intrigued", "speed": 0.95, "pitch_st": 0, "voice": "bf_emma", "donor": "af_sarah"}, ...]
pitch_st: semitone level from the beat's energy (2 → -1, 3 → 0, 4 → +1); delivery stays neutral on non-preset lines."""
import sys, os, json, zlib, torch
sys.argv, _args = sys.argv[:1], sys.argv[1:]
from kokoro_emotion import synth, styled, shape, voice, save  # loads the model once
PRE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kokoro_emo_presets.json")))
lines, out = json.load(open(_args[0])), _args[1]
VOICES = {}
for L in lines:
    vname = L.get("voice", "bf_emma"); E = VOICES.setdefault(vname, voice(vname))   # narrator (timbre half kept)
    pre = dict(PRE[L.get("preset", "neutral")])
    if L.get("donor") and pre.get("pros"):        # delivery donor override, e.g. a male donor for a male narrator
        pre["pros"] = {L["donor"]: list(pre["pros"].values())[0]}
    kw = shape(pre); kw["speed"] = L.get("speed", kw.get("speed", 0.85))
    if "pitch_st" in L: kw["f0_st"] = kw.get("f0_st", 0.0) + L["pitch_st"]   # beat-energy pitch level (06 energy column)
    torch.manual_seed(int(zlib.crc32(L["id"].encode())))   # per-line seed: changing one line never changes the others (005)
    a, ps = synth(L.get("tts", L["text"]).replace("*", ""), styled(E, pre), lang=vname[0], **kw)   # "tts": the spoken text with misaki phoneme markup; "text" stays clean for captions   # af_/am_ → American G2P, bf_/bm_ → British
    save(os.path.join(out, L["id"] + ".wav"), a)
    print(L["id"], L.get("preset", "neutral"), kw["speed"], f"{len(a)/24000:.2f}s", ps)
