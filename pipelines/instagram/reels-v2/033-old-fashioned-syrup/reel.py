#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 033 old-fashioned-syrup (Papercraft models, Bar math No. 4; engine from 039)
in HyperFrames. Ground: the clean cutting mat (img/raw/mat-clean.png, cropped and tinted in code); papercraft cut-outs
(img/el: Seedream 4.5 paid stills → cutout.swift; jigger, glass, peel, spoon reused from 039). In code (type is allowed):
Bricolage 800 card tents (1 : 1 · 2 : 1 · 2 OZ · ¼ OZ · 1 TSP), cream tabs, the cheat card, the cream caption ribbon.
Audio: af_heart (Kokoro) + music t2 + paper/bar foley → cues → balance → mix (the music ride, AU7) → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LOGO_T = round(B["s07"][1] + 0.6, 3); LOGO_AUDIBLE = 0.79
LOGO_V = round(LOGO_T - 0.25, 3)
END = round(LOGO_T + 1.2, 2)     # the logo holds alone >= 1.0 s
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
MAT = 1200                       # objects stand here; the caption rail sits below (CAP_Y)
TY = 250                         # tents at the top of the safe zone
HALF1 = w("s01", "half"); IN1 = w("s01", "in")
SIMPLE = w("s02", "simple"); ONE2 = w("s02", "one"); SUGAR2 = w("s02", "sugar"); WATER = w("s02", "water")
RICH3 = w("s03", "rich"); TWO3 = w("s03", "two"); DOUBLE = w("s03", "double")
TWICE = w("s04", "twice"); POUR4 = w("s04", "pour"); HALF4 = w("s04", "half"); CUT4 = w("s04", "cut")
OUNCES = w("s05", "ounces"); BOURB = w("s05", "bourbon"); DASHES = w("s05", "dashes"); BITTERS = w("s05", "bitters")
QUARTER = w("s06", "quarter"); SIMPLE6 = w("s06", "simple"); OR6 = w("s06", "or"); TEASP = w("s06", "teaspoon"); RICH6 = w("s06", "rich")
STIR = w("s07", "stir"); ICE = w("s07", "ice"); ORANGE = w("s07", "orange"); PEEL = w("s07", "peel"); SAME = w("s07", "same")
S2, S3, S4, S5, S6, S7 = C("s02"), C("s03"), C("s04"), C("s05"), C("s06"), C("s07")
def ob(i, src, t0, t1, cx, wd, by=MAT, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "pop", "noshadow": True}
    d.update({"by": by} if cy is None else {"cy": cy}); d.update(k); return d
GHOST = ""
def tn(i, html_, t0, t1, y, size=150, x=540, **k):
    return dict({"id": i, "kind": "tent", "t0": t0, "t1": t1, "html": html_, "y": y, "size": size, "x": x}, **k)
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
def lab(i, txt, t0, t1, x, y, size=46, rot=0, cls=""): return tg(i, txt, t0, t1, x, y, cls, size, rot)
def tilt(t, r, hold=0.6): return [(t - 0.1, 0.22, {"rotation": r}), (t + hold, 0.22, {"rotation": 0})]
AMBER, CREAM, DARK = "#C98A3A", "#F2E8D5", "#4A2412"
GLASS_IN = (28, 92)               # liquid band inside glass.png (measured in 039)
BH = 600                          # bottle height s02–s04

LAYERS = [
  {"id": "p0", "kind": "plate", "src": "img/raw/mat-clean.png", "crop": (230, 400, 2420), "tint": "#3E7F5B", "contrast": 2.2, "t0": 0, "t1": END, "in": "none"},
  # s01 hook: the Old Fashioned and the rich syrup on the mat; NEVER ✕ ½ from frame 0; a ½ card lands on "in", ✕ on "half"
  ob("h_of", "oldfashioned", 0, S2, 360, 520, **{"in": "none", "out": "drop"}),
  ob("h_rb", "rich", 0, S2, 820, 300, hmax=560, **{"in": "none", "out": "drop"}),
  tn("c01", "NEVER CUT IT <span class='a'>IN ½</span>", 0, S2, TY, 96),
  tg("h_half", "½", IN1 - 0.05, S2, 820, 560, "", 150, -6),
  tg("h_x", "✕", HALF1 - 0.03, S2, 820, 560, "hot", 150, 4),
  # s02 simple 1 : 1 — bottle, one stack of sugar, one jug of water
  ob("sb", "simple", S2, S3 + 0.25, 220, 300, hmax=BH, **{"in": "rise", "out": "drop"}),
  lab("l_sb", "SIMPLE", SIMPLE - 0.03, S3, 220, MAT - BH * 0.36, 50, -3),
  tn("n11", "1 : 1", ONE2 - 0.05, S3, TY, 150),
  ob("c1", "cubes", S2 + 0.15, S4 + 0.2, 470, 210, **{"in": "drop", "out": "drop"}),
  lab("l_c1", "SUGAR", SUGAR2 - 0.05, S4, 470, 880, 44, 2),
  ob("wj", "water", S2 + 0.3, S4 + 0.2, 905, 220, **{"in": "drop", "out": "drop"}),
  lab("l_wj", "WATER", WATER - 0.05, S4, 905, 860, 44, -2),
  # s03 rich 2 : 1 — the rich bottle replaces simple; a second sugar stack on "double"
  ob("rb", "rich", S3, S4 + 0.25, 220, 300, hmax=BH, **{"in": "rise", "out": "drop"}),
  lab("l_rb", "RICH", RICH3 - 0.03, S4, 220, MAT - BH * 0.36, 54, -3, "hot"),
  tn("n21", "2 : 1", TWO3 - 0.05, S4, TY, 150),
  ob("c2", "cubes", DOUBLE - 0.12, S4 + 0.2, 680, 210, **{"in": "drop", "out": "drop"}),
  lab("l_c2", "×2 SUGAR", DOUBLE - 0.03, S4, 680, 880, 44, -2, "hot"),
  # s04 BUT: the rich bottle over the jigger; NOT 2× SWEETER; the half-filled cup gets the ✕
  ob("rb4", "rich", S4, S5, 330, 300, hmax=640, origin="50% 30%", **{"in": "pop", "out": "drop", "moves": tilt(POUR4, 48, 0.45)}),
  ob("jg", "jigger", S4 + 0.15, S5, 770, 400, hmax=600, **{"in": "rise", "out": "drop",
     "fills": [(AMBER, 25, 46, "up", POUR4 + 0.05, POUR4 + 0.45, None, None)]}),
  {"id": "dm4", "kind": "dim", "t0": TWICE - 0.2, "t1": CUT4 - 0.05, "color": "#0c1a10", "op": 0.45, "fi": 0.2, "fo": 0.2},
  tn("n4", "NOT <span class='a'>2×</span> SWEETER", TWICE - 0.05, S5, TY, 110),
  tg("t4h", "½ ✕", HALF4 - 0.05, S5, 770, 520, "hot", 110, 4),
  # s05 base: bourbon pours into the ice glass (2 OZ), then two dashes of bitters
  ob("gl", "glass", S5, S6, 420, 470, fills=[(AMBER, 52, 92, "up", BOURB - 0.1, BOURB + 0.6, None, None), (DARK, 46, 52, "up", DASHES, BITTERS + 0.3, None, None)],
     **{"in": "pop", "out": "drop"}),
  ob("bb", "bourbon", S5 + 0.05, DASHES - 0.3, 770, 300, hmax=620, origin="50% 30%", **{"in": "slide", "out": "lift", "moves": tilt(BOURB - 0.15, -50, 0.75)}),
  {"id": "st1", "kind": "strm", "t0": BOURB - 0.05, "t1": BOURB + 0.65, "x": 545, "y0": 600, "y1": 900, "c": "#B5651D", "w": 92},
  tn("n5", "2 OZ", OUNCES - 0.05, S6, TY, 150),
  ob("bt", "bitters", DASHES - 0.3, S6, 760, 230, hmax=560, origin="50% 30%", **{"in": "drop", "out": "lift", "moves": tilt(DASHES, -45, 0.25) + tilt(BITTERS, -45, 0.25)}),
  tg("t5d", "2 DASHES", DASHES, S6, 820, 560, "hot", 60, 3),
  {"id": "st2", "kind": "strm", "t0": DASHES + 0.05, "t1": DASHES + 0.35, "x": 560, "y0": 640, "y1": 880, "c": DARK, "w": 44},
  {"id": "st3", "kind": "strm", "t0": BITTERS + 0.05, "t1": BITTERS + 0.35, "x": 560, "y0": 640, "y1": 880, "c": DARK, "w": 44},
  # s06 payoff: split — simple ¼ OZ in the jigger ‖ rich 1 TSP on the bar spoon
  ob("j6", "jigger", S6, S7, 300, 380, hmax=620, **{"in": "rise", "out": "drop", "fills": [(CREAM, 4, 46, "up", QUARTER, QUARTER + 0.5, None, None)]}),
  ob("sb6", "simple", S6 + 0.1, S7, 120, 200, hmax=400, **{"in": "pop", "out": "drop"}),
  tn("n6a", "¼ OZ", QUARTER - 0.05, S7, TY, 140, 290),
  lab("l6a", "SIMPLE", SIMPLE6 - 0.03, S7, 290, 470, 50, -2),
  tg("t6or", "OR", OR6 - 0.04, S7, 540, 760, "hot", 64, 0),
  ob("sp6", "spoon", S6 + 0.2, S7, 770, 200, hmax=720, **{"in": "drop", "out": "drop"}),
  ob("rb6", "rich", S6 + 0.3, S7, 955, 200, hmax=400, **{"in": "pop", "out": "drop"}),
  tn("n6b", "1 TSP", TEASP - 0.05, S7, TY, 140, 800),
  lab("l6b", "RICH", RICH6 - 0.03, S7, 800, 470, 54, 2, "hot"),
  # s07 button: stir, ice, peel, then two equal Old Fashioneds and the cheat card; then the logo alone
  ob("g7", "glass", S7, PEEL, 540, 520, fills=[(AMBER, 46, 92, "up", S7, S7 + 0.05, None, None)], **{"in": "pop"}),
  ob("sp7", "spoon", S7 + 0.05, ICE + 0.1, 600, 200, cy=760, hmax=620, origin="50% 90%",
     **{"in": "drop", "out": "lift", "moves": [(STIR - 0.1, 0.18, {"rotation": -12}), (STIR + 0.08, 0.18, {"rotation": 12}), (STIR + 0.26, 0.18, {"rotation": -8}), (STIR + 0.44, 0.15, {"rotation": 0})]}),
  ob("ic7", "ice", ICE - 0.15, PEEL, 540, 240, cy=690, **{"in": "drop"}),
  ob("pe7", "peel", ORANGE - 0.15, PEEL, 660, 300, cy=640, **{"in": "drop"}),
  ob("of1", "oldfashioned", PEEL, LOGO_V, 540, 560, **{"in": "pop", "moves": [(PEEL + 0.3, 0.35, {"x": -250, "scale": 0.8})]}),
  ob("of2", "oldfashioned", PEEL + 0.3, LOGO_V, 790, 448, **{"in": "slide"}),
  lab("e1", "¼ OZ SIMPLE", PEEL + 0.45, LOGO_V, 290, 680, 48, -2),
  lab("e2", "1 TSP RICH", PEEL + 0.6, LOGO_V, 790, 680, 48, 2, "hot"),
  tn("cheat", "SIMPLE <span class='a'>¼ OZ</span><br>RICH <span class='a'>1 TSP</span>", SAME - 0.05, LOGO_V, TY, 104),
  cam("cam1", 0, S2, ["p0", "h_of", "h_rb"], [(0.05, 1.8, 1.06, 540, 1000)]),
  cam("cam2", S2, S4, ["p0", "sb", "l_sb", "c1", "l_c1", "wj", "l_wj", "rb", "l_rb", "c2", "l_c2"], [(SIMPLE - 0.1, 0.35, 1.14, 260, 1000), (ONE2 + 0.1, 0.35, 1.0, 540, 960), (WATER - 0.1, 0.35, 1.1, 800, 1000), (S3 - 0.05, 0.3, 1.14, 260, 1000), (TWO3 + 0.1, 0.35, 1.0, 540, 960), (DOUBLE - 0.1, 0.35, 1.12, 640, 1000), (S4 - 0.3, 0.25, 1.0, 540, 960)]),
  {"id": "dm3", "kind": "dim", "t0": S3, "t1": TWO3 + 0.1, "color": "#0c1a10", "op": 0.5, "fi": 0.1, "fo": 0.3},
  cam("cam5", S5, S6, ["p0", "gl", "bb", "bt", "st1", "st2", "st3"], [(BOURB - 0.3, 0.35, 1.12, 560, 900), (DASHES - 0.3, 0.3, 1.0, 540, 960), (BITTERS - 0.1, 0.3, 1.1, 600, 900), (S6 - 0.3, 0.2, 1.0, 540, 960)]),
  cam("cam7", S7, LOGO_V, ["p0", "g7", "sp7", "ic7", "pe7"], [(S7 + 0.05, 0.4, 1.12, 540, 900), (PEEL - 0.2, 0.25, 1.0, 540, 960)]),
  cam("cam4", S4, S5, ["p0", "rb4", "jg"], [(TWICE - 0.15, 0.35, 1.08, 600, 900), (HALF4 - 0.2, 0.3, 1.0, 540, 960)]),
  cam("cam6", S6, S7, ["p0", "j6", "sb6", "sp6", "rb6"], [(QUARTER - 0.15, 0.3, 1.06, 300, 960), (TEASP - 0.2, 0.3, 1.06, 780, 960), (RICH6 + 0.3, 0.3, 1.0, 540, 960)]),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_V, "t1": END, "cx": 540, "cy": 820, "wd": 320}
]

SFX = [
  (0.0, f"{FK}/elx-paper-slap.wav", -14),                                 # frame 0: hook spike
  (HALF1 - 0.04, f"{FK}/plastic-rip.wav", -17),                           # the ✕ on "half"
  (S2 + 0.05, f"{FK}/elx-bottle-set.wav", -18),
  (SUGAR2 - 0.06, f"{FK}/elx-paper-tap.wav", -18), (WATER - 0.08, f"{FK}/elx-paper-unfold.wav", -20),
  (S3 + 0.05, f"{FK}/elx-bottle-set.wav", -20), (DOUBLE - 0.06, f"{FK}/elx-paper-tap.wav", -17),
  (TWICE - 0.08, f"{FK}/elx-paper-slap.wav", -16),                         # peak 1
  (POUR4 + 0.02, f"{FK}/elx-caramel-drip.wav", -18), (HALF4 - 0.05, f"{FK}/elx-page-flip.wav", -18),
  (BOURB - 0.05, f"{FK}/elx-pour-splash.wav", -18),
  (DASHES + 0.05, f"{FK}/drip.wav", -18), (BITTERS + 0.05, f"{FK}/drip.wav", -19),
  (QUARTER + 0.02, f"{FK}/elx-kettle-pour-mug.wav", -20), (TEASP + 0.05, f"{FK}/elx-caramel-drip.wav", -18),
  (STIR - 0.12, f"{FK}/elx-bar-spoon-stir.wav", -16), (ICE - 0.05, f"{FK}/elx-ice-drop-glass.wav", -16),
  (ORANGE - 0.08, f"{FK}/elx-paper-unfold.wav", -19), (SAME - 0.06, f"{FK}/elx-glass-clink.wav", -19),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(20.61 - (S6 - M0), 3)          # the track's lift (20.61 s in t2, as 039) lands on the payoff line
MUSIC = [(M0, S3, -19), (S3, S4, -18),
         (S4, B["s04"][1] + 0.1, -16),
         (B["s04"][1] - 0.15, S5 + 0.2, -60), (S5 + 0.2, S6, -17), (S6, B["s06"][1] + 0.1, -15),
         (B["s06"][1] + 0.1, LOGO_T, -6)]

XF = 0.08
XF = 0.08

# ---- kinetic captions: the white ribbon (Isometric diorama, as 010). Verbatim script text on the narrator's word stamps;
# phrase chunks ≤ 24 chars; the phrase shows faded to read ahead, each word rises on its onset, the stressed word is red.
# Hidden while display type on screen shows the same content words (13 §6).
CAP_Y, CAP_MAX = 1245, 22
RAIL_HIDE = {"s01"}   # the hook is on the headline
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
    NUM = {"2": "two", "1": "one", "3": "three"}   # display numbers/units read as the spoken words
    def dwords(t): return set(re.findall(r"[a-z0-9'-]+", " ".join(NUM.get(x, x) for x in t.lower().split())))
    heads = [(l["t0"], l["t1"], dwords(" ".join(r[0] for r in l["rows"]))) for l in LAYERS if l["kind"] == "head"]
    heads += [(l["t0"], l["t1"], dwords(l["text"])) for l in LAYERS if l["kind"] == "tab" and l.get("size", 46) >= 58 and "<br>" not in l["text"]]   # only big headline type hides a chunk (not labels)
    heads += [(l["t0"], l["t1"], dwords(re.sub(r"<[^>]+>", "", l["html"]))) for l in LAYERS if l["kind"] == "tent" and not re.fullmatch(r"\s*\d\s*", l["html"])]   # number cards never hide the spoken numbers
    STOP = {"a", "the", "an", "and", "is", "of", "to", "so", "it's", "that's", "has", "in", "with", "comes", "it", "you"}   # "up in Scotland." stays: a tag of one word must not swallow the end of a phrase
    def shown(c):   # hidden when every content word is on screen in display type (13 §6)
        ws = {re.sub(r"[^a-z0-9'-]", "", x["w"].lower()) for x in c["words"]} - STOP
        on = set().union(*[hw for h0, h1, hw in heads if h0 < c["words"][-1]["e"] and h1 > c["t0"]])   # all display type on screen with the chunk
        return ws <= on
    out = [c for c in out if not shown(c)]
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        ids = [l["id"] for l in TL["lines"]]; k = ids.index(c["lid"])
        nxl = C(ids[k + 1]) if k + 1 < len(ids) else UNTIL   # never past the next spoken line's cut (even when its captions are hidden)
        c["t1"] = round(min(nxt, LOGO_V), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:Brico;src:url(assets/BricolageGrotesque.woff2) format('woff2');font-weight:200 800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#2f5e3c;perspective:1400px}
.lay{position:absolute;inset:0;visibility:hidden}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}.lay.top{z-index:5}.lay.dm{z-index:2}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.pf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(30px);transform:scale(1.2)}
.wash{position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 48%,rgba(47,94,60,.35) 0%,rgba(30,62,42,.55) 100%)}
.ow{position:absolute}.sh{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 22px 20px rgba(10,25,15,.45))}
.tn{position:absolute;transform:translateX(-50%);transform-origin:50% 100%}
.tn .face{position:relative;font:800 74px/1.0 Brico,sans-serif;font-stretch:80%;letter-spacing:-1px;color:#25221d;text-align:center;white-space:nowrap;
  padding:26px 40px 30px;border-radius:6px;background:linear-gradient(180deg,#fff9ee 0%,#f4ead7 58%,#e3d6bd 100%);
  box-shadow:0 2px 0 #d2c3a6,0 18px 30px rgba(20,30,20,.35)}
.tn .face:after{content:"";position:absolute;left:0;right:0;bottom:0;height:9px;background:linear-gradient(180deg,rgba(0,0,0,.0),rgba(0,0,0,.12));border-radius:0 0 6px 6px}
.tn .a{color:#d0482c}
.tb{display:inline-block;font:800 46px/1 Brico,sans-serif;font-stretch:85%;letter-spacing:1px;color:#25221d;background:linear-gradient(180deg,#fff9ee,#eadfc9);padding:14px 22px 12px;border-radius:5px;white-space:nowrap;box-shadow:0 10px 18px rgba(20,30,20,.35)}
.tb.hot{background:#d0482c;color:#fff9ee}
.tg{position:absolute;transform:translate(-50%,-50%)}
.logo{position:absolute}.st{position:absolute;width:68px;border-radius:3px;box-shadow:0 6px 10px rgba(10,25,15,.3);transform-origin:50% 0}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 34px;padding:14px 34px 18px;background:linear-gradient(180deg,#fff9ee,#eadfc9);border-radius:8px;box-shadow:0 12px 22px rgba(20,30,20,.35);transform-origin:50% 60%}
.cap .cw{font:800 74px/1.1 Brico,sans-serif;font-stretch:85%;color:#25221d;opacity:1;display:inline-block;transform-origin:50% 80%;white-space:nowrap}
.cap .cw.hot{color:#d0482c}
#grain{position:absolute;inset:-50%;opacity:.05;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none;z-index:7}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(0,0,0,.25));pointer-events:none;z-index:4}"""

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
    return f'<div style="position:absolute;inset:0;background:{l["tint"]};mix-blend-mode:multiply;opacity:.85;-webkit-mask-image:{u};mask-image:{u};-webkit-mask-size:100% 100%;mask-size:100% 100%;{l.get("imgcss", "")}"></div>'

def fills(l):   # liquid inside a cup: the cut-out's own shape (mask) cut to the cup's band; clip-path animates the level
    out = ""
    for i, f in enumerate(l.get("fills", [])):
        u = f'url(assets/{os.path.basename(l["src"])})'
        out += f'<div id="{l["id"]}_f{i}" style="position:absolute;inset:0;background:{f[0]};opacity:.9;mix-blend-mode:multiply;-webkit-mask-image:{u};mask-image:{u};-webkit-mask-size:100% 100%;mask-size:100% 100%;clip-path:inset(100% 0 0 0)"></div>'
    return out

def tab(text, cls="", size=46, rot=0, extra=""):
    return f'<span class="tb {cls}" style="font-size:{size}px;transform:rotate({rot}deg);{extra}">{text}</span>'

def html():
    parts = []
    for l in LAYERS:
        if l["t0"] >= UNTIL: continue
        k = l["kind"]; n0 = len(parts)
        if k == "clip":
            t1 = min(l["t1"], UNTIL)
            parts.append(f'<video id="{l["id"]}" class="clip" src="assets/{os.path.basename(l["src"])}" data-start="{l["t0"]:.3f}" data-duration="{t1 - l["t0"]:.3f}" muted playsinline></video>'); continue
        if k == "plate":
            src = f'assets/{os.path.basename(l["src"])}'
            if l.get("crop"):   # (x0, y0, width) in the raw image's pixels → fills 1080 wide
                x0, y0, cw = l["crop"]; W, H = size(l["src"]); k = 1080 / cw
                st = f"left:{-x0 * k:.0f}px;top:{-y0 * k:.0f}px;width:{W * k:.0f}px;height:{H * k:.0f}px;filter:contrast({l.get('contrast', 1)})"
            else: st = f'top:{l.get("dy", 0)}px;height:{1920 - min(0, l.get("dy", 0))}px'
            tw = f'<div style="position:absolute;inset:0;background:{l["tint"]};mix-blend-mode:multiply;opacity:.65"></div>' if l.get("tint") else ""
            parts.append(f'<div class="lay pl" id="{l["id"]}"><div class="pw"><img class="pb" src="{src}" style="{st}">{tw}<div class="wash"></div></div></div>')
        elif k == "obj":
            x, y, wd, ht = obj_box(l)
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px;transform-origin:{l.get("origin", "50% 90%")};rotate:{l.get("rot", 0)}deg">{'<div class="sh"></div>' if "by" in l and l["src"] != E + "ledge.png" and not l.get("noshadow") else ""}<img class="ob" src="assets/{os.path.basename(l["src"])}" style="{l.get('imgcss', '')}">{tint(l)}{fills(l)}</div></div></div>')
        elif k == "head":
            rows = "".join(tab(t, c, s, r) for t, c, s, r in l["rows"])
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="hd" style="left:{l["x"]}px;top:{l["y"]}px">{rows}</div></div>')
        elif k == "tent":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="tn" style="left:{l["x"]}px;top:{l["y"]}px"><div class="face" style="font-size:{l["size"]}px;{GHOST if l.get("ghost") else ""}">{l["html"]}</div></div></div>')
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
        elif k == "strm":   # a paper stream: a cream-to-colour card strip with a fold line, drops from the cup into the shaker
            parts.append(f'<div class="lay obj" id="{l["id"]}" style="z-index:4"><div class="st" style="left:{l["x"] - l.get("w", 68) / 2}px;width:{l.get("w", 68)}px;top:{l["y0"]}px;height:{l["y1"] - l["y0"]}px;background:linear-gradient(90deg,{l["c"]} 0 48%,rgba(0,0,0,.12) 48% 52%,{l["c"]} 52%)"></div></div>')
        elif k == "dim":
            parts.append(f'<div class="lay dm" id="{l["id"]}"><div style="position:absolute;inset:0;background:{l["color"]};opacity:0"></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids", "op", "fi", "fo", "shrink", "snap", "fills", "hl")} for l in LAYERS if l["t0"] < UNTIL])
    nframes = len([f for f in os.listdir(os.path.join(HERE, "img/app")) if f.startswith("hero_")]) if os.path.isdir(os.path.join(HERE, "img/app")) else 0
    js = """
const tl = gsap.timeline({paused: true}); const CFG = %s; const END = %s; const CAPS = %s; const NF = %s;
for (const l of CFG) {
  if (l.kind === 'clip') continue;   // the engine plays <video class="clip"> by data-start/duration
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
    if (l.in === 'ink') tl.fromTo(im, {opacity: 0, filter: 'blur(8px)'}, {opacity: 1, filter: 'blur(0px)', duration: 0.42, ease: 'power2.out', immediateRender: false}, l.t0);
    if (l.in === 'slide') tl.fromTo(im, {x: 260, opacity: 0.6}, {x: 0, opacity: 1, duration: 0.35, ease: 'power3.out', immediateRender: false}, l.t0);
    if (l.in === 'pop') { tl.fromTo(im, {scale: 1.3, y: 34}, {scale: 1, y: 0, duration: 0.3, ease: 'expo.out', immediateRender: false}, l.t0); tl.fromTo(im, {opacity: 0}, {opacity: 1, duration: 0.06, immediateRender: false}, l.t0); }
    if (l.in === 'flip') tl.fromTo(im, {rotationY: -90}, {rotationY: 0, duration: 0.2, ease: 'power2.out', immediateRender: false}, l.t0);   // a card flip in place
    if (l.in === 'fold') { tl.fromTo(im, {rotationX: 88, transformOrigin: '50%% 100%%'}, {rotationX: 0, duration: 0.4, ease: 'back.out(1.8)', immediateRender: false}, l.t0); }
    if (l.out === 'flip' && t1 < END) tl.to(im, {rotationY: 90, duration: 0.14, ease: 'power2.in'}, t1 - 0.14);
    if (l.in === 'drop') tl.fromTo(im, {y: -1000}, {y: 0, duration: 0.42, ease: 'back.out(1.5)', immediateRender: false}, l.t0);
    if (l.in === 'rise') tl.fromTo(im, {y: 900}, {y: 0, duration: 0.45, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'slap') { tl.fromTo(im, {scale: 1.45}, {scale: 1, duration: 0.14, ease: 'power4.in', immediateRender: false}, l.t0); tl.fromTo(im, {opacity: 0}, {opacity: 1, duration: 0.05, immediateRender: false}, l.t0); }
    if (l.in === 'roll') tl.fromTo(im, {x: -320, rotation: -4}, {x: 0, rotation: 0, duration: 0.45, ease: 'power2.out', immediateRender: false}, l.t0);
    if (l.in === 'swing') tl.fromTo(im, {x: 500, y: -300, rotation: 20}, {x: 0, y: 0, rotation: 0, duration: 0.4, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'burst') { tl.fromTo(im, {scale: 0.12, opacity: 0, transformOrigin: '0%% 100%%'}, {scale: 1, opacity: 1, duration: 0.42, ease: 'expo.out', immediateRender: false}, l.t0);
      tl.to(im, {y: 60, duration: Math.max(0.5, t1 - l.t0 - 0.42), ease: 'sine.in'}, l.t0 + 0.42); }
    if (l.recoil) { tl.to(im, {x: -40, rotation: -3, duration: 0.07, ease: 'power3.out'}, l.recoil); tl.to(im, {x: 0, rotation: 0, duration: 0.4, ease: 'back.out(2)'}, l.recoil + 0.07); }
    if (l.out === 'fade' && t1 < END) tl.to(im, {opacity: 0, scale: 1.15, duration: 0.35, ease: 'power2.in'}, t1 - 0.35);
    if (l.out === 'slideoff' && t1 < END) tl.to(im, {x: 1150, rotation: 14, duration: 0.3, ease: 'power2.in'}, t1 - 0.3);
    if (l.out === 'drop' && t1 < END) tl.to(im, {y: 900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.out === 'lift' && t1 < END) tl.to(im, {y: -900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.in === 'fill') tl.fromTo(im, {clipPath: 'inset(100%% 0 0 0)'}, {clipPath: 'inset(0%% 0 0 0)', duration: 0.9, ease: 'power1.inOut', immediateRender: false}, l.t0);   // the dark rum rises from the bottom
    if (!['burst', 'slap', 'fill', 'ink'].includes(l.in)) tl.fromTo(mo, {y: 0}, {y: -8, duration: Math.max(0.5, t1 - l.t0), ease: 'sine.inOut', immediateRender: false}, l.t0);   // gentle clay idle
    (l.moves || []).forEach(([t, d, p]) => { if (t < t1) tl.to(im, Object.assign({duration: d, ease: 'power2.inOut'}, p), t); });
    (l.kicks || []).forEach(([t, sc, o]) => { tl.to(el, {scale: sc, transformOrigin: o, duration: 0.12, ease: 'power2.out'}, t); tl.to(el, {scale: 1, duration: 0.4, ease: 'power2.inOut'}, t + 0.12); });
    if (l.kind === 'phone' && NF) { const ims = el.querySelectorAll('.scr img');
      tl.fromTo(im, {y: 420, rotation: 4}, {y: 0, rotation: 0, duration: 0.24, ease: 'back.out(1.4)', immediateRender: false}, l.t0);   // rises fast: the box is never empty
      tl.set(ims[0], {opacity: 1}, l.t0); const dt = (l.type1 - l.type0) / Math.max(1, ims.length - 1);
      ims.forEach((x, i) => { if (i) { tl.set(x, {opacity: 1}, l.type0 + i * dt); tl.set(ims[i - 1], {opacity: 0}, l.type0 + i * dt); } }); }
  }
  if (l.kind === 'head') {
    const ls = el.querySelectorAll('.tb');
    if (l.t0 === 0) ls.forEach(x => tl.fromTo(x, {scale: 1.06}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0));   // the hook reads on frame 0
    else ls.forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0); tl.fromTo(x, {opacity: 0, rotationX: -85}, {opacity: 1, rotationX: 0, duration: 0.34, ease: 'back.out(1.8)', immediateRender: false}, l.t0 + i * (l.stagger || 0)); });   // tab flips up
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'tent') {   // fold: the tent folds up from the mat; frame 0's tent is already up
    const t = el.querySelector('.tn');
    if (l.snap) {}   // snaps straight into the final row
    else if (l.t0 === 0) tl.fromTo(t, {scale: 1.04}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0);
    else { tl.set(t, {rotationX: 88, opacity: 0}, l.t0); tl.to(t, {rotationX: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.8)'}, l.t0); }
    if (l.shrink) { tl.to(t, {scale: 0.7, y: 0, duration: 0.45, ease: 'back.out(1.6)'}, l.shrink); tl.to(t.querySelector('.face'), {color: '#d0482c', duration: 0.2}, l.shrink); }
    if (t1 < END) tl.to(t, {rotationX: -70, opacity: 0, duration: 0.16, ease: 'power2.in'}, t1 - 0.16);
  }
  if (l.kind === 'tab') {
    if (l.t0 === 0) tl.fromTo(el.querySelector('.tb'), {scale: 1.12}, {scale: 1, duration: 0.3, ease: 'back.out(2.4)', immediateRender: false}, 0);   // frame 0 is never blank: visible at once, a pulse only
    else { const tb = el.querySelector('.tb'); tl.fromTo(tb, {scaleX: 0.5, scaleY: 0.7}, {scaleX: 1, scaleY: 1, duration: 0.26, ease: 'back.out(2.4)', immediateRender: false}, l.t0);
      tl.fromTo(tb, {opacity: 0}, {opacity: 1, duration: 0.06, immediateRender: false}, l.t0); }   // readable within 2 frames
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'list') {
    el.querySelectorAll('.rw').forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0);
      tl.fromTo(x, {opacity: 0, rotationX: -85}, {opacity: 1, rotationX: 0, duration: 0.3, ease: 'back.out(1.8)', immediateRender: false}, l.t0 + i * l.stagger); });
  }
  if (l.kind === 'cam') { const els = l.ids.map(i => document.getElementById(i)).filter(Boolean);   // zoom s about (px, py): scale from the centre + the matching shift
    l.moves.forEach(([t, d, s, px, py]) => tl.to(els, {scale: s, x: (1 - s) * (px - 540), y: (1 - s) * (py - 960), transformOrigin: '50%% 50%%', duration: d, ease: 'power2.inOut'}, t)); }
  if (l.kind === 'obj' && l.fills) l.fills.forEach((f, i) => { const fe = document.getElementById(l.id + '_f' + i); const [c, a, b, m, f0, f1, d0, d1] = f;
    const full = m === 'up' ? 'inset(' + a + '%% 0 ' + (100 - b) + '%% 0)' : 'inset(' + a + '%% 0 ' + (100 - b) + '%% 0)';
    const empty = m === 'up' ? 'inset(' + b + '%% 0 ' + (100 - b) + '%% 0)' : 'inset(' + a + '%% 0 ' + (100 - a) + '%% 0)';
    tl.fromTo(fe, {clipPath: empty}, {clipPath: full, duration: f1 - f0, ease: 'power1.inOut', immediateRender: false}, f0);
    if (d0 !== null) tl.to(fe, {clipPath: empty, duration: d1 - d0, ease: 'power1.in'}, d0); });
  if (l.kind === 'strm') { const st = el.querySelector('.st');
    tl.fromTo(st, {scaleY: 0, transformOrigin: '50%% 0%%'}, {scaleY: 1, duration: 0.14, ease: 'power2.in', immediateRender: false}, l.t0);
    tl.to(st, {scaleY: 0, transformOrigin: '50%% 100%%', duration: 0.14, ease: 'power2.in'}, t1 - 0.15); }
  if (l.kind === 'tent' && l.hl) l.hl.forEach(([a, b]) => { const fc = el.querySelector('.face');
    tl.set(fc, {color: '#fff9ee', backgroundImage: 'linear-gradient(180deg,#d0482c,#b23a22)'}, a); tl.fromTo(fc, {scale: 1}, {scale: 1.12, duration: 0.15, ease: 'back.out(2)', immediateRender: false}, a);
    tl.set(fc, {color: '#25221d', backgroundImage: 'linear-gradient(180deg,#fff9ee 0%%,#f4ead7 58%%,#e3d6bd 100%%)', scale: 1}, b); });
  if (l.kind === 'label') tl.fromTo(el.firstElementChild, {opacity: 0, scale: 1.3}, {opacity: 1, scale: 1, duration: 0.25, ease: 'back.out(2)', immediateRender: false}, l.t0);
  if (l.kind === 'dim') { const d = el.firstElementChild; tl.fromTo(d, {opacity: 0}, {opacity: l.op, duration: l.fi, immediateRender: false}, l.t0); if (t1 < END) tl.to(d, {opacity: 0, duration: l.fo}, t1 - l.fo); }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // the clay ribbon: squash in, words rise on their stamps, active word blue, squash out
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {scaleX: 0.92, scaleY: 0.92, opacity: 1}, {scaleX: 1, scaleY: 1, opacity: 1, duration: 0.1, ease: 'back.out(2.2)', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => { const x = ws[i];
    tl.fromTo(x, {opacity: 1, y: 6}, {opacity: 1, y: 0, duration: 0.1, ease: 'power3.out', immediateRender: false}, Math.max(c.t0, w.s - 0.04));
    if (!w.hot) { tl.fromTo(x, {color: '#d0482c', scaleY: 0.86, scaleX: 1.08}, {color: '#d0482c', scaleY: 1, scaleX: 1, duration: 0.14, ease: 'back.out(3)', immediateRender: false}, w.s);
      tl.to(x, {color: '#25221d', duration: 0.12}, Math.max(w.s + 0.15, w.e)); }
    else tl.fromTo(x, {scale: 1.25}, {scale: 1.08, duration: 0.22, ease: 'back.out(2.6)', immediateRender: false}, w.s); });
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{' hot' if x['hot'] else ''}">{x['w']}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>033 old fashioned syrup</title>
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
    shutil.copy(os.path.join(SH, "fonts/BricolageGrotesque.woff2"), a)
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
    VOGAIN = {"s04": -2.0, "s06": 4.0, "s07": 2.0}   # the button carries the loudest 3 s (AU4: 65–90 %)
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": VOGAIN.get(x["id"], 0), "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t2-recipes-soft.mp3")
    for i, (a0, a1, v) in enumerate(MUSIC):
        if a0 >= UNTIL: continue
        first, last = i == 0, i == len(MUSIC) - 1 or MUSIC[i + 1][0] >= UNTIL
        s0 = a0 if first else a0 - XF / 2; s1 = min(a1, UNTIL) if last else a1 + XF / 2
        c.append({"file": mf, "t": round(s0, 3), "from": round(MF + s0 - M0, 3), "dur": round(s1 - s0, 3), "vol": v,
                  "fade_in": 0.05 if first else XF, "fade_out": 0.04 if last else XF, "bus": "music"})
    c += [{"file": f, "t": round(t, 3), "vol": v, "bus": "sfx"} for t, f, v in SFX if t < UNTIL]
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True); json.dump(c, open(os.path.join(out, "cues.json"), "w"), indent=1); return out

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
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])

