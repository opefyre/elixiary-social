#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 040 mojito-mint-slap (Botanical engraving, look of 009/020; engine from 035) in HyperFrames.
Ground: the aged-paper plate (img/pl/paper.png, reused from 009/020); PAID Seedream 4.5 engraved + watercolour cut-outs (img/el, cutout.swift)
and one full plate (img/pl leaf_macro). In code (type is allowed): IM Fell English italic tags, Playfair Display 800 hot tags and
the red ✕, gold scent halos, the paper-strip caption rail at y 1250. Engine and timeline INLINE.
Audio: am_michael (Kokoro) + music t1 + paper/leaf/hand foley (skits/assets/sfx) → out/cues.json → audio_balance --fix → mix.py (ride, AU7) → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"chlorophyll": {"chlorophyl", "chlorophil"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper spells some names differently between runs
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LAST = "s06"
LOGO_T = round(B[LAST][1] + 0.12, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + 1.0, 2)                     # end card = logo only, held ~1.1 s
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
FLOOR = 1215                                     # objects stand above the caption rail
C2, C3, C4, C5, C6 = C("s02"), C("s03"), C("s04"), C("s05"), C("s06")
SLAP = w("s01", "slap"); MOJ = w("s01", "mojito")
MINT2 = w("s02", "mint"); INSIDE = w("s02", "inside"); SPRIG = w("s02", "sprig"); UNDER = w("s02", "under"); NOSE = w("s02", "nose"); SIP = w("s02", "sip")
SMELL3 = w("s03", "smell"); LOCKED = w("s03", "locked"); OILS3 = w("s03", "oils")
CRUSH = w("s04", "crush"); TEAR = w("s04", "tear"); CHLORO = w("s04", "chlorophyll"); BITTER = w("s04", "bitter")
CLAP = w("s05", "clap"); ONCE = w("s05", "once"); OILS5 = w("s05", "oils"); LEAF5 = w("s05", "leaf"); WHOLE = w("s05", "whole")
HANDS6 = w("s06", "hands"); MINT6 = w("s06", "mint"); RIGHT = w("s06", "right")
def hd(lid, rows, t0, t1, x=90, y=230, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "pop", "noshadow": True}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
def glow(i, t0, t1, x, y, r): return {"id": i, "kind": "glow", "t0": t0, "t1": t1, "x": x, "y": y, "r": r, "hole": 0.35}
CLAPMV = [(SLAP - 0.12, 0.12, {"scaleX": 0.62}), (SLAP, 0.3, {"scaleX": 1.0, "ease": "back.out(2.5)"})]   # the hands close on "slap"
SHAKE4 = [(CRUSH + 0.02 + 0.07 * k, 0.07, {"x": (-22 if k % 2 else 22), "rotation": (-5 if k % 2 else 5), "scale": 0.94}) for k in range(5)]
WCX, WCY, WW = 540, 520, 860   # the whole leaf + its scent wisps in the payoff

LAYERS = [
  {"id": "p1", "kind": "plate", "src": P + "paper.png", "t0": 0, "t1": END, "in": "none"},
  # s01 hook: open hands over the Mojito; they close on "slap"; WHY SLAP / MOJITO MINT? on the lower head
  ob("h0", "hands_open", 0, C2, 540, 900, cy=420, **{"in": "none", "moves": CLAPMV, "out": "lift"}),
  ob("m0", "mojito", 0, C2, 540, 300, by=FLOOR, **{"in": "none"}),
  hd("h1", [("Why do bartenders slap", "it", 64, 0), ("MOJITO MINT?", "hot", 104, 0)], 0, C2, x=110, y=1250),
  cam("cam1", 0, C2, ["p1", "h0", "m0"], [(0.05, 0.7, 1.06, 540, 800), (SLAP - 0.02, 0.1, 1.14, 540, 700), (SLAP + 0.1, 0.5, 1.08, 540, 760)]),
  # s02 foreshadow: the big Mojito; push into the muddled leaves (NOT THIS) → up to the sprig → the nose at the rim
  ob("m2", "mojito", C2, UNDER - 0.1, 540, 450, by=FLOOR, **{"in": "settle"}),
  tg("t2a", "NOT THIS", C2, SPRIG - 0.12, 880, 1100, "hot strike", 66, 3),
  tg("t2b", "THE SPRIG ON TOP", SPRIG - 0.04, UNDER - 0.1, 540, 160, "", 64, -1.5),
  cam("cam2", C2, UNDER - 0.1, ["p1", "m2"], [(MINT2 - 0.1, 0.35, 1.3, 440, 1000), (SPRIG - 0.12, 0.4, 1.3, 540, 420)]),
  ob("ns", "nose_mojito", UNDER - 0.1, C3, 420, 640, by=FLOOR, **{"in": "settle"}),   # the full Mojito, sprig under the nose (face bleeds off the left edge)
  tg("t2c", "UNDER YOUR NOSE", UNDER - 0.06, C3, 420, 170, "hot", 66, -2),
  cam("cam2b", UNDER - 0.1, C3, ["ns"], [(NOSE - 0.1, 0.5, 1.12, 420, FLOOR)]),
  # s03 mechanism: the specimen plate; push to the gold oil glands, OILS = SMELL
  {"id": "p3", "kind": "plate", "src": P + "leaf_macro.png", "t0": C3, "t1": C4, "in": "none"},
  tg("t3a", "SMELL", SMELL3 - 0.04, OILS3 - 0.05, 540, 170, "", 70, -2),
  tg("t3b", "OILS = SMELL", OILS3 - 0.04, C4, 540, 170, "hot", 84, -2),
  *[glow(f"g3{k}", OILS3 - 0.04 + 0.08 * k, C4, x, y, 70) for k, (x, y) in enumerate([(473, 632), (637, 665), (668, 879), (385, 1050), (520, 760)])],
  cam("cam3", C3, C4, ["p3", "g30", "g31", "g32", "g33", "g34"], [(C3 + 0.1, 1.0, 1.08, 540, 900), (LOCKED - 0.06, 0.4, 1.32, 540, 800), (OILS3 - 0.06, 0.3, 1.5, 540, 760)]),
  # s04 BUT: a fresh sprig is crushed (shake) → the torn, bruised leaf; CHLOROPHYLL; red BITTER stamp (peak 1)
  ob("s4", "sprig", C4, TEAR - 0.06, 540, 620, cy=700, **{"in": "settle", "moves": SHAKE4}),
  tg("t4a", "CRUSH", C4 + 0.05, TEAR - 0.06, 540, 170, "hot", 84, -2),
  ob("lt", "leaf_torn", TEAR - 0.06, C5, 540, 860, cy=700, **{"in": "slap"}),
  tg("t4b", "TORN", TEAR - 0.02, CHLORO - 0.1, 540, 170, "hot", 84, 2),
  tg("t4c", "CHLOROPHYLL", CHLORO - 0.04, C5, 540, 170, "", 76, -1.5),
  tg("t4d", "BITTER", BITTER - 0.04, C5, 540, 1110, "hot", 100, -4),
  cam("cam4", C4, C5, ["p1", "s4", "lt"], [(CRUSH - 0.05, 0.12, 1.12, 540, 700), (TEAR - 0.06, 0.1, 1.0, 540, 960), (CHLORO - 0.08, 0.5, 1.22, 640, 700), (BITTER - 0.06, 0.12, 1.0, 540, 960)]),
  # s05 THEREFORE / reveal: hands open → CLAP (hero plate) → whole leaf with gold scent vs the small torn leaf ✕ (peak 2)
  # the clap from the side: A (hands apart, sprig between) → hands push in → hard cut to B (palms pressed, leaves out top and bottom) + flash → C (hands open, sprig whole)
  ob("ca_l", "clap_a_l", C5, CLAP - 0.02, 223, 326, cy=700, **{"in": "settle", "moves": [(CLAP - 0.12, 0.1, {"x": 120, "ease": "power4.in"})]}),
  ob("ca_r", "clap_a_r", C5, CLAP - 0.02, 857, 326, cy=700, **{"in": "settle", "moves": [(CLAP - 0.12, 0.1, {"x": -120, "ease": "power4.in"})]}),
  ob("ca_s", "sprig", C5, CLAP - 0.02, 540, 230, cy=640, **{"in": "settle"}),
  ob("cb", "clap_b", CLAP - 0.02, CLAP + 0.4, 540, 1240, cy=760, **{"in": "none"}),
  {"id": "fl5", "kind": "flash", "t0": CLAP - 0.02, "t1": CLAP + 0.16},
  ob("cc", "clap_c", CLAP + 0.4, OILS5 - 0.12, 540, 960, cy=700, **{"in": "none"}),
  tg("t5a", "CLAP ONCE", C5 + 0.05, OILS5 - 0.12, 540, 170, "hot", 92, -2),
  ob("lw", "leaf_wisps", OILS5 - 0.12, C6, WCX, WW, cy=WCY, **{"in": "settle"}),
  tg("t5b", "OILS OUT", OILS5 - 0.04, C6, 540, 110, "hot", 70, -1.5),
  ob("lt5", "leaf_torn", LEAF5 - 0.08, C6, 280, 320, cy=1110, **{"in": "pop"}),
  tg("x5", "✕", LEAF5 - 0.02, C6, 280, 1110, "mark", 180, -4),
  tg("t5c", "LEAF WHOLE", WHOLE - 0.04, C6, 760, 1090, "", 64, 2),
  cam("cam5", C5, C6, ["p1", "ca_l", "ca_r", "ca_s", "cb", "cc"], [(C5 + 0.05, 0.3, 1.04, 540, 700), (CLAP - 0.02, 0.04, 1.12, 540, 700), (CLAP + 0.02, 0.3, 1.04, 540, 700), (CLAP + 0.4, OILS5 - 0.6 - CLAP, 1.15, 540, 640), (OILS5 - 0.14, 0.02, 1.0, 540, 960)]),
  # s06 button: open palms with the sprig; MINTY HANDS → the Mojito returns (frame-0 echo); then the logo end card alone
  ob("pm", "palms", C6, MINT6 + 0.25, 540, 960, cy=720, **{"in": "settle"}),
  tg("t6a", "MINTY HANDS?", C6 + 0.05, RIGHT - 0.04, 540, 170, "hot", 88, -2),
  ob("m6", "mojito", MINT6 + 0.25, LOGO_T - 0.1, 540, 380, by=FLOOR, **{"in": "drop"}),
  tg("t6b", "DONE RIGHT", RIGHT - 0.04, LOGO_T - 0.1, 540, 170, "hot", 88, 1.5),
  cam("cam6", C6, LOGO_T - 0.1, ["p1", "pm", "m6"], [(C6 + 0.1, 1.2, 1.1, 640, 560), (MINT6 + 0.25, 0.05, 1.0, 540, 960), (MINT6 + 0.3, 1.2, 1.08, 540, FLOOR)]),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T - 0.1, "t1": END, "cx": 540, "cy": 900, "wd": 380}
]

SFX = [
  (0.0, f"{FK}/elx-page-flip.wav", -18),                                  # frame 0: the plate lands
  (SLAP - 0.02, f"{FK}/elx-skin-slap.wav", -8),                           # hook transient: the clap on "slap"
  (C2 + 0.02, f"{FK}/elx-ice-clink.wav", -18),
  (MINT2 - 0.05, f"{FK}/elx-muddle.wav", -22),
  (UNDER - 0.1, f"{FK}/elx-paper-slap.wav", -20),
  (NOSE - 0.05, f"{FK}/elx-sniff.wav", -14), (SIP - 0.02, f"{FK}/elx-sip.wav", -18),
  (C3 + 0.02, f"{FK}/elx-paper-unfold.wav", -20),
  (OILS3 - 0.05, f"{FK}/glass-clink.wav", -24),
  (CRUSH - 0.02, f"{FK}/elx-muddle.wav", -14),                            # accent (peak 1): the crush
  (TEAR - 0.06, f"{FK}/plastic-rip.wav", -16),
  (BITTER - 0.04, f"{FK}/elx-rubber-stamp.wav", -8),
  (CLAP - 0.02, f"{FK}/elx-skin-slap.wav", -4),                            # HERO (peak 2): the clap
  (OILS5 - 0.08, f"{FK}/elx-sniff.wav", -16),
  (LEAF5 - 0.08, f"{FK}/elx-pen-scratch.wav", -18),
  (C6 + 0.02, f"{FK}/elx-paper-tap.wav", -20),
  (MINT6 + 0.25, f"{FK}/elx-ice-drop-glass.wav", -16),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(32.89 - (OILS5 - M0), 3)              # t1's strongest hit (32.89 s) lands on "the oils wake"
MUSIC = [(M0, C3, -20), (C3, C4, -16),                                  # ENTERS → LIFT
         (C4, B["s04"][1] + 0.05, -20),                                 # THIN (anticipation)
         (B["s04"][1] + 0.05, C5 + 0.3, -26),                           # dip before the reveal (music keeps playing)
         (C5 + 0.3, OILS5 - 0.15, -20),                                 # THIN under the clap line
         (OILS5 - 0.15, C6, -13),                                       # FULL swell into "the oils wake"
         (C6, LOGO_T, -12)]                                             # hard out on the logo
XF = 0.08

# ---- kinetic captions: paper-tab rail. Verbatim script text on the word stamps; phrase chunks (≤ 22 chars) as rows of small
# cream paper tabs; the phrase shows faded to read ahead, each word lands on its onset, the stressed word is a red tab.
# Hidden where display type shows the same words (13 §6).
CAP_Y, CAP_MAX = 1255, 20
RAIL_HIDE = {"s01"}   # the hook head shows the question
def stress_words():
    out = {}
    for row in open(os.path.join(HERE, "script.md")).read().splitlines():
        m = re.match(r"\| (s\d\d\w?) \| [^|]+ \| (.+?) \|", row)
        if m and "*" in m.group(2): out[m.group(1)] = re.sub(r"[^\w']", "", re.findall(r"\*+([^*]+)\*+", m.group(2))[0]).lower()
    return out
def captions():
    lines = json.load(open(os.path.join(HERE, "vo/lines.json"))); hot = stress_words(); chunks = []
    norm = lambda t: re.sub(r"[^\w']", "", t).lower()
    for ln in lines:
        lid = ln["id"]; s, e = B[lid]
        stamps = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05]
        toks = re.findall(r"[\w'-]+[^\w\s'-]*", ln["text"])
        while len(stamps) > len(toks):
            k = next((i for i in range(len(stamps)) if i >= len(toks) or norm(stamps[i]["w"]) != norm(toks[i])), len(stamps) - 1)
            if k + 1 < len(stamps): stamps[k + 1] = dict(stamps[k + 1], s=stamps[k]["s"])
            del stamps[k]
        while len(stamps) < len(toks):
            k = next((i for i in range(len(toks)) if i >= len(stamps) or norm(stamps[i]["w"]) != norm(toks[i])), len(stamps))
            t0 = stamps[k - 1]["e"] if k > 0 else s; t1 = stamps[k]["s"] if k < len(stamps) else e
            stamps.insert(k, {"w": toks[k], "s": round(t0, 3), "e": round(max(t1, t0 + 0.12), 3)})
        words = [{"w": t, "s": x["s"], "e": x["e"], "hot": norm(t) == hot.get(lid)} for t, x in zip(toks, stamps)]
        phrases, cur = [], []
        for wd in words:
            cur.append(wd)
            if re.search(r"[,.:?!]$", wd["w"]): phrases.append(cur); cur = []
        if cur: phrases.append(cur)
        def bal(ph):
            if len(" ".join(x["w"] for x in ph)) <= CAP_MAX or len(ph) < 2: return [ph]
            k = min(range(1, len(ph)), key=lambda i: max(len(" ".join(x["w"] for x in ph[:i])), len(" ".join(x["w"] for x in ph[i:]))))
            return bal(ph[:k]) + bal(ph[k:])
        for ph in [q for p in phrases for q in bal(p)]:
            if lid not in RAIL_HIDE: chunks.append((lid, ph))
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(max(0.0, ws[0]["s"] - 0.06), 3), "words": ws} for i, (lid, ws) in enumerate(chunks)]   # never < 0: GSAP shifts the whole timeline to fit a negative child
    heads = [(l["t0"], l["t1"], set(re.findall(r"[a-z0-9'-]+", " ".join(r[0] for r in l["rows"]).lower()))) for l in LAYERS if l["kind"] == "head"] + [(l["t0"], l["t1"], set(re.findall(r"[a-z0-9'-]+", l["text"].lower()))) for l in LAYERS if l["kind"] == "tab"]
    STOP = {"a", "the", "an", "and", "is", "in", "your", "that", "with", "but", "it", "its", "so", "if", "you", "did", "like", "or"}
    def shown(c):   # hidden when every content word is on screen in display type (13 §6)
        ws = {re.sub(r"[^a-z0-9'-]", "", x["w"].lower()) for x in c["words"]} - STOP
        on = set().union(*[hw for h0, h1, hw in heads if h0 < c["words"][-1]["e"] and h1 > c["t0"]])   # every display word on screen meanwhile
        return bool(ws) and ws <= on   # an all-stopword chunk is never "shown"
    out = [c for c in out if not shown(c)]
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        ids = [l["id"] for l in TL["lines"]]; k = ids.index(c["lid"])
        nxl = C(ids[k + 1]) if k + 1 < len(ids) else UNTIL   # never past the next spoken line's cut (even when its captions are hidden)
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, B[LAST][1] + 0.3, nxl), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:Fell;src:url(assets/IMFellEnglish-Italic.woff2) format('woff2');font-style:italic;font-display:block}
@font-face{font-family:Play;src:url(assets/PlayfairDisplay-800.woff2) format('woff2');font-weight:800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#EFE6D0}
.lay{position:absolute;inset:0;visibility:hidden}.lay.top{z-index:5}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.pf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(30px);transform:scale(1.2)}
.ow{position:absolute}.sh{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:multiply}
.tb{display:inline-block;font:italic 400 46px/1.05 Fell,serif;color:#2A2420;background:#F7F0E1;padding:10px 26px 12px;border:2px solid #7C6A55;border-radius:2px;white-space:nowrap;text-align:center;box-shadow:3px 4px 0 rgba(42,36,32,.18)}
.tb.it{background:transparent;border:none;box-shadow:none;text-shadow:0 0 12px #EFE6D0,0 0 4px #EFE6D0}
.tb.hot{font:800 46px/1 Play,serif;letter-spacing:.02em;background:#9E1F1A;color:#F7F0E1;border-color:#9E1F1A}
.tb.mark{font:800 46px/1 Play,serif;background:transparent;border:none;box-shadow:none;color:#9E1F1A;padding:0}
.tb.strike{text-decoration:line-through;text-decoration-color:#F7F0E1;text-decoration-thickness:6px}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:8px}
.tg{position:absolute;transform:translate(-50%,-50%)}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 18px;padding:10px 30px 14px;background:#F7F0E1;border-top:2px solid #7C6A55;border-bottom:2px solid #7C6A55}
.cap .cw{font:italic 400 72px/1.15 Fell,serif;color:#2A2420;background:none;border:none;box-shadow:none;padding:0;opacity:0}
.cap .cw.hot{color:#9E1F1A}
#grain{position:absolute;inset:-50%;opacity:.06;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none;z-index:7}
.lay.gl{z-index:4;mix-blend-mode:multiply}.glo{position:absolute;border-radius:50%}
#p1 .pb{left:-66px !important;top:-118px !important;width:1212px !important;height:2155px !important}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 62%,rgba(60,40,20,.18));pointer-events:none;z-index:4}"""

SLIDE = 0.0   # one continuous set: no outgoing-box overlap (it double-exposed the beats)
CUTS = {C(k) for k in B}
SLIDES = [l["t0"] for l in LAYERS if l["kind"] == "plate" and l.get("in") in ("slide", "whip")]
for l in LAYERS:
    if l["kind"] in ("obj", "phone"):
        for c0 in SLIDES:
            if c0 <= l["t0"] < c0 + 0.3: l["t0"] = round(c0 + 0.3, 3)
for l in LAYERS:   # the outgoing box (plate + its objects) stays up under the incoming plate until that one has slid in on top
    if l["kind"] in ("plate", "obj", "cam") and l["t1"] < END and l["t1"] in CUTS and not l.get("out"): l["t1"] = round(l["t1"] + SLIDE, 3)

def obj_box(l):
    W, H = size(l["src"]); wd = l["wd"]; ht = wd * H / W
    if l.get("hmax") and ht > l["hmax"]: ht = l["hmax"]; wd = ht * W / H
    cy = l["by"] - ht / 2 if "by" in l else l["cy"]
    return l["cx"] - wd / 2, cy - ht / 2, wd, ht

def tint(l):   # a colour multiplied over the cut-out, masked to its own shape (caramel dye keeps the clay texture)
    if not l.get("tint"): return ""
    u = f'url(assets/{os.path.basename(l["src"])})'
    return f'<div style="position:absolute;inset:0;background:{l["tint"]};mix-blend-mode:multiply;opacity:.85;-webkit-mask-image:{u};mask-image:{u};-webkit-mask-size:100% 100%;mask-size:100% 100%"></div>'

def tab(text, cls="", size=46, rot=0, extra=""):
    return f'<span class="tb {cls}" style="font-size:{size}px;transform:rotate({rot}deg);{extra}">{text}</span>'

def html():
    parts = []
    for l in LAYERS:
        if l["t0"] >= UNTIL: continue
        k = l["kind"]; n0 = len(parts)
        if k == "plate":
            src = f'assets/{os.path.basename(l["src"])}'
            parts.append(f'<div class="lay pl" id="{l["id"]}"><div class="pw"><img class="pf" src="{src}"><img class="pb" src="{src}" style="top:{l.get("dy", 0)}px;width:{1080 * l.get("zoom", 1):.0f}px;height:{1920 * l.get("zoom", 1):.0f}px"></div></div>')
        elif k == "obj":
            x, y, wd, ht = obj_box(l)
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px;transform-origin:50% 90%;rotate:{l.get("rot", 0)}deg">{'<div class="sh"></div>' if "by" in l and l["src"] != E + "ledge.png" and not l.get("noshadow") else ""}<img class="ob" src="assets/{os.path.basename(l["src"])}" style="{l.get('imgcss', '')}">{tint(l)}</div></div></div>')
        elif k == "head":
            rows = "".join(tab(t, c, s, r) for t, c, s, r in l["rows"])
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="hd" style="left:{l["x"]}px;top:{l["y"]}px">{rows}</div></div>')
        elif k == "tab":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="tg" style="left:{l["x"]}px;top:{l["y"]}px">{tab(l["text"], l.get("cls", ""), l.get("size", 46), l.get("rot", 0))}</div></div>')
        elif k == "list":
            rows = "".join(f'<div class="rw" style="margin-bottom:{l["gap"] - 84}px"><span class="nm">{i + 1}</span>{tab(m.upper(), "", 56, (-1) ** i * 1.2)}</div>' for i, m in enumerate(l["items"]))
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="ml" style="left:{l["x"]}px;top:{l["y"]}px">{rows}</div></div>')
        elif k == "phone":
            x, y, wd, ht = obj_box(l); sx, sy, sw, sh = SCREEN
            frames = sorted(f for f in os.listdir(os.path.join(HERE, "img/app")) if f.startswith("hero_"))
            imgs = "".join(f'<img src="assets/{f}">' for f in frames)
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px">'
                         f'<img class="ob" src="assets/{os.path.basename(l["src"])}"><div class="scr" style="left:{sx * wd:.0f}px;top:{sy * ht:.0f}px;width:{sw * wd:.0f}px;height:{sh * ht:.0f}px">{imgs}</div></div></div></div>')
        elif k == "label":
            b = next(x for x in LAYERS if x["id"] == l["bottle"]); x, y, wd, ht = obj_box(b); fx, fy, fw, fh = LABEL
            parts.append(f'<div class="lay obj" id="{l["id"]}" style="z-index:4"><div class="lbl" style="left:{x + fx * wd:.0f}px;top:{y + fy * ht:.0f}px;width:{fw * wd:.0f}px;height:{fh * ht:.0f}px">{l["text"]}</div></div>')
        elif k == "glow":
            parts.append(f'<div class="lay gl" id="{l["id"]}"><div class="glo" style="left:{l["x"] - l["r"]}px;top:{l["y"] - l["r"]}px;width:{2 * l["r"]}px;height:{2 * l["r"]}px;opacity:{l.get('soft', 1)};background:radial-gradient(circle,rgba(230,180,40,0) 0%,rgba(230,180,40,.25) {l['hole'] * 60:.0f}%,rgba(214,160,30,.55) {l['hole'] * 100:.0f}%,rgba(214,160,30,0) 92%)"></div></div>')   # a warm halo AROUND the bean: its own pixels stay untouched
        elif k == "flash":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div style="position:absolute;inset:0;background:#FFFDF6"></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids")} for l in LAYERS if l["t0"] < UNTIL])
    nframes = len([f for f in os.listdir(os.path.join(HERE, "img/app")) if f.startswith("hero_")]) if os.path.isdir(os.path.join(HERE, "img/app")) else 0
    js = """
const tl = gsap.timeline({paused: true});
const flick = (x, t) => [[0, 0], [0.001, .9], [0.04, .15], [0.08, 1], [0.11, .4], [0.15, 1]].forEach(([d, o]) => tl.set(x, {opacity: o}, Math.max(0, t + d)));   // a neon tube striking
 const CFG = %s; const END = %s; const CAPS = %s; const NF = %s;
for (const l of CFG) {
  const el = document.getElementById(l.id); const t1 = Math.min(l.t1, END);
  tl.set(el, {visibility: 'visible'}, l.t0); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1);
  if (l.kind === 'plate') {
    const pw = el.querySelector('.pw');
    if (l.in === 'slide' || l.in === 'whip') { tl.set(el, {zIndex: 4}, l.t0); tl.set(el, {zIndex: 1}, l.t0 + 0.33); }   // slides in OVER the outgoing box, then drops behind its own objects
    if (l.in === 'slide') tl.fromTo(pw, {xPercent: 100, rotation: 2}, {xPercent: 0, rotation: 0, duration: 0.32, ease: 'power3.out', immediateRender: false}, l.t0);   // the next paper box slides in
    if (l.in === 'whip') tl.fromTo(pw, {xPercent: 100, scale: 1.15}, {xPercent: 0, scale: 1, duration: 0.24, ease: 'expo.out', immediateRender: false}, l.t0);
    tl.fromTo(el.querySelector('.pb'), {scale: 1}, {scale: 1.045, duration: Math.max(0.5, t1 - l.t0), ease: 'none', immediateRender: false}, l.t0);   // slow push
    (l.kicks || []).forEach(([t, sc, o]) => { tl.to(pw, {scale: sc, rotation: 1.2, transformOrigin: o, duration: 0.08, ease: 'power2.out'}, t); tl.to(pw, {scale: 1, rotation: 0, duration: 0.35, ease: 'back.out(2)'}, t + 0.08); });
  }
  if (l.kind === 'obj' || l.kind === 'phone') {
    const im = el.querySelector('.ow'), mo = el.querySelector('.mo');
    if (l.in === 'settle') tl.fromTo(im, {scale: 1.1, y: -60}, {scale: 1, y: 0, duration: 0.45, ease: 'back.out(1.6)', immediateRender: false}, l.t0);
    if (l.in === 'slide') tl.fromTo(im, {x: 1100}, {x: 0, duration: 0.3, ease: 'power3.out', immediateRender: false}, l.t0);
    if (l.in === 'pop') tl.fromTo(im, {scale: 1.3, y: 34, opacity: 0}, {scale: 1, y: 0, opacity: 1, duration: 0.3, ease: 'expo.out', immediateRender: false}, l.t0);
    if (l.in === 'drop') tl.fromTo(im, {y: -1000}, {y: 0, duration: 0.42, ease: 'back.out(1.5)', immediateRender: false}, l.t0);
    if (l.in === 'rise') tl.fromTo(im, {y: 900}, {y: 0, duration: 0.45, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'slap') tl.fromTo(im, {scale: 1.45, opacity: 0}, {scale: 1, opacity: 1, duration: 0.14, ease: 'power4.in', immediateRender: false}, l.t0);
    if (l.in === 'roll') tl.fromTo(im, {x: -320, rotation: -4}, {x: 0, rotation: 0, duration: 0.45, ease: 'power2.out', immediateRender: false}, l.t0);
    if (l.in === 'swing') tl.fromTo(im, {x: 500, y: -300, rotation: 20}, {x: 0, y: 0, rotation: 0, duration: 0.4, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'burst') { tl.fromTo(im, {scale: 0.12, opacity: 0, transformOrigin: '0%% 100%%'}, {scale: 1, opacity: 1, duration: 0.42, ease: 'expo.out', immediateRender: false}, l.t0);
      tl.to(im, {y: 60, duration: Math.max(0.5, t1 - l.t0 - 0.42), ease: 'sine.in'}, l.t0 + 0.42); }
    if (l.recoil) { tl.to(im, {x: -40, rotation: -3, duration: 0.07, ease: 'power3.out'}, l.recoil); tl.to(im, {x: 0, rotation: 0, duration: 0.4, ease: 'back.out(2)'}, l.recoil + 0.07); }
    if (l.out === 'drop' && t1 < END) tl.to(im, {y: 900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.out === 'lift' && t1 < END) tl.to(im, {y: -900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.in === 'fill') tl.fromTo(im, {clipPath: 'inset(100%% 0 0 0)'}, {clipPath: 'inset(0%% 0 0 0)', duration: 0.9, ease: 'power1.inOut', immediateRender: false}, l.t0);   // the dark rum rises from the bottom
    if (!['burst', 'slap', 'fill'].includes(l.in)) tl.fromTo(mo, {y: 0}, {y: -8, duration: Math.max(0.5, t1 - l.t0), ease: 'steps(' + Math.max(2, Math.round((t1 - l.t0) * 6)) + ')', immediateRender: false}, l.t0);   // paper idle on twos
    (l.moves || []).forEach(([t, d, p]) => { if (t < t1) tl.to(im, Object.assign({duration: d, ease: 'power2.inOut'}, p), t); });
    (l.kicks || []).forEach(([t, sc, o]) => { tl.to(el, {scale: sc, transformOrigin: o, duration: 0.12, ease: 'power2.out'}, t); tl.to(el, {scale: 1, duration: 0.4, ease: 'power2.inOut'}, t + 0.12); });
    if (l.kind === 'phone' && NF) { const ims = el.querySelectorAll('.scr img');
      tl.fromTo(im, {y: 420, rotation: 4}, {y: 0, rotation: 0, duration: 0.24, ease: 'back.out(1.4)', immediateRender: false}, l.t0);   // rises fast: the box is never empty
      tl.set(ims[0], {opacity: 1}, l.t0); const dt = (l.type1 - l.type0) / Math.max(1, ims.length - 1);
      ims.forEach((x, i) => { if (i) { tl.set(x, {opacity: 1}, l.type0 + i * dt); tl.set(ims[i - 1], {opacity: 0}, l.type0 + i * dt); } }); }
  }
  if (l.kind === 'head') {
    const ls = el.querySelectorAll('.tb');
    if (l.t0 === 0) ls.forEach(x => tl.fromTo(x, {scale: 1.04}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0));   // the hook reads on frame 0 (lit from the first frame)
    else ls.forEach((x, i) => tl.fromTo(x, {scale: 1.4}, {scale: 1, duration: 0.22, ease: 'back.out(2)', immediateRender: false}, l.t0 + i * (l.stagger || 0)));
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'tab') {
    tl.fromTo(el.querySelector('.tb'), {scale: 1.15}, {scale: 1, duration: 0.2, ease: 'back.out(2.2)', immediateRender: false}, l.t0);   // a pop, never a fade
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'list') {
    el.querySelectorAll('.rw').forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0);
      tl.fromTo(x, {opacity: 0, rotationX: -85}, {opacity: 1, rotationX: 0, duration: 0.3, ease: 'back.out(1.8)', immediateRender: false}, l.t0 + i * l.stagger); });
  }
  if (l.kind === 'cam') { const els = l.ids.map(i => document.getElementById(i)).filter(Boolean);   // zoom s about (px, py): scale from the centre + the matching shift
    l.moves.forEach(([t, d, s, px, py]) => tl.to(els, {scale: s, x: (1 - s) * (px - 540), y: (1 - s) * (py - 960), transformOrigin: '50%% 50%%', duration: d, ease: 'power2.inOut'}, t)); }
  if (l.kind === 'glow') { const g = el.firstElementChild; tl.fromTo(g, {opacity: 0}, {opacity: 1, duration: 0.25, immediateRender: false}, l.t0); tl.fromTo(g, {scale: 0.85}, {scale: 1.08, duration: 0.6, ease: 'sine.inOut', yoyo: true, repeat: Math.max(1, Math.floor((t1 - l.t0) / 0.6) - 1), immediateRender: false}, l.t0 + 0.15); }
  if (l.kind === 'label') tl.fromTo(el.firstElementChild, {opacity: 0, scale: 1.3}, {opacity: 1, scale: 1, duration: 0.25, ease: 'back.out(2)', immediateRender: false}, l.t0);
  if (l.kind === 'flash') tl.fromTo(el.firstElementChild, {opacity: 0.75}, {opacity: 0, duration: 0.15, ease: 'power2.out', immediateRender: false}, l.t0);   // the impact flash (no box behind it)
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // paper-tab rail: words land on their stamps, faded ahead, the stressed word is a red tab
  const el = document.getElementById(c.id), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  c.words.forEach((w, i) => { const x = ws[i];
    tl.set(x, {opacity: 1}, c.t0);   // the whole phrase is on the strip from its first frame: the box is never empty
    const t = Math.max(0, c.t0, w.s - 0.04);   // each word still lifts on its stamp
    tl.fromTo(x, {y: 10}, {y: 0, duration: 0.12, ease: 'power3.out', immediateRender: false}, t); });
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(tab(x["w"], "hot cw" if x["hot"] else "cw", 72, 0) for i, x in enumerate(c["words"])) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>040 mojito mint slap</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{UNTIL}">
{chr(10).join(parts)}
<div id="vig"></div><div id="grain"></div>
{caps}
</div>
<script>{js}</script>
</body></html>"""

LABEL = (0.08, 0.48, 0.76, 0.32)   # the blank clay label inside clear.png (left, top, width, height) — measured on the cut-out
SCREEN = (0.156, 0.155, 0.704, 0.685)   # the phone's white glass inside phone.png (left, top, width, height as fractions) — measured on the cut-out

def build():
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
    shutil.copy(os.path.join(SH, "fonts/IMFellEnglish-Italic.woff2"), a); shutil.copy(os.path.join(SH, "fonts/PlayfairDisplay-800.woff2"), a)
    srcs = [l["src"] for l in LAYERS if "src" in l and l["t0"] < UNTIL]
    for s in srcs:
        if os.path.exists(os.path.join(HERE, s)): shutil.copy(os.path.join(HERE, s), a)
    if any(l["kind"] == "phone" and l["t0"] < UNTIL for l in LAYERS):
        for f in os.listdir(os.path.join(HERE, "img/app")):
            if f.startswith("hero_"): shutil.copy(os.path.join(HERE, "img/app", f), a)
    page = html(); open(os.path.join(comp, "index.html"), "w").write(page)
    missing = sorted({m for m in re.findall(r'src="assets/([^"]+)"', page) if not os.path.exists(os.path.join(a, m))})
    if missing: sys.exit("missing assets: " + ", ".join(missing))

def cues():
    VOGAIN = {"s05": 1.0, "s06": 1.5}   # the reveal is the narrator's strongest line (AU4)
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": VOGAIN.get(x["id"], 0), "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t1-explainer-warm.mp3")
    for i, (a0, a1, v) in enumerate(MUSIC):
        if a0 >= UNTIL: continue
        first, last = i == 0, i == len(MUSIC) - 1 or MUSIC[i + 1][0] >= UNTIL
        s0 = a0 if first else a0 - XF / 2; s1 = min(a1, UNTIL) if last else a1 + XF / 2
        c.append({"file": mf, "t": round(s0, 3), "from": round(MF + s0 - M0, 3), "dur": round(s1 - s0, 3), "vol": v,
                  "fade_in": 0.05 if first else XF, "fade_out": 0.04 if last else XF, "bus": "music"})
    c += [{"file": f, "t": round(t, 3), "vol": v, "bus": "sfx"} for t, f, v in SFX if t < UNTIL]
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True); json.dump(c, open(os.path.join(out, "cues.json"), "w"), indent=1); return out

def cap(f):   # 14 §5 step 5: grain overshoots IG's 25 Mbps → x264 CRF 16, maxrate 20M, BT.709, audio copied
    t = f + ".cap.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", f, "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "16", "-maxrate", "20M", "-bufsize", "40M",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-c:a", "copy", "-movflags", "+faststart", t])
    os.replace(t, f)

def run(cmd, **k):
    print("$", " ".join(cmd[:6]), flush=True); r = subprocess.run(cmd, **k); r.check_returncode(); return r

if __name__ == "__main__":
    build()
    if "--snap" in sys.argv:
        run(["npx", "-y", "hyperframes@0.8.106", "snapshot", "comp", "--at", sys.argv[sys.argv.index("--snap") + 1], "-o", "snaps"], cwd=HERE); sys.exit()
    out = cues()
    if "--no-render" in sys.argv: sys.exit()
    if os.path.exists(os.path.join(out, "final.mp4")): os.remove(os.path.join(out, "final.mp4"))   # a failed render never passes stale gates
    run(["npx", "-y", "hyperframes@0.8.106", "render", "comp", "-f", "30", "-q", "delivery", "--workers", "3", "-o", os.path.join(out, "video.mp4")], cwd=HERE)
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", HERE, "--duration", str(UNTIL), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.move(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    cj = json.load(open(os.path.join(out, "cues.json")))   # the sonic logo is a designed hard end: exempt from the balancer's trims
    for c in cj:
        if c["file"].endswith("logo-a-clink.wav"): c["vol"] = -4
    json.dump(cj, open(os.path.join(out, "cues.json"), "w"), indent=1)
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0"])   # AAC adds ~0.6 dB over the limiter (S2)
    cap(os.path.join(out, "final.mp4"))
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
