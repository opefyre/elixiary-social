#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 032 Gin & Tonic ratio (Flat-vector explainer, Basics No. 4; look of 017,
engine from 026) in HyperFrames. Plate: the navy bar with a cream spotlight (img/pl/navy.png, paid Seedream still); flat-vector
cut-outs (img/el, paid Seedream stills → cutout.swift; the gin bottle keyed by hand). In code (type/lines are allowed): PJS 800
tags, the 1 : 2–3 ratio bracket, the caption ribbon. Engine INLINE. Audio: af_heart (Kokoro) + music t1 + glass/ice foley → cues
→ balance → mix (the music ride, AU7) → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
KEN = os.path.expanduser("~/.claude/skills/brag/assets/sfx/impact")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"tonics": {"tonics"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper spells some names differently between runs ("Aperol" → "apparel")
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LOGO_T = round(B["s06"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + 1.3, 2)   # the end card holds 1.3 s (its own beat)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
FLOOR = 1205                     # glasses stand on the cream spotlight (plate lifted 225 px: captions sit below at CAP_Y)
WRONG = w("s01", "wrong"); POURED = w("s01", "poured")
ONE2 = w("s02", "one"); GIN2 = w("s02", "gin"); TWO2 = w("s02", "two"); TONIC2 = w("s02", "tonic")
OVER = w("s03", "over"); BUT3 = w("s03", "but"); WATERED = w("s03", "watered"); DOWN = w("s03", "down", end=True)
TALL = w("s04", "tall"); PACKED = w("s04", "packed"); ICE = w("s04", "ice"); COLD = w("s04", "cold")
GIN5 = w("s05", "gin"); FIRST = w("s05", "first"); TONIC5 = w("s05", "tonic"); GENTLY = w("s05", "gently"); FIZZ = w("s05", "fizz")
LIME = w("s06", "lime"); ONE6 = w("s06", "one"); TWO6 = w("s06", "two")
LOGO_V = round(B["s06"][1] + 0.08, 3)   # the end card fades in right after the last word
def hd(lid, rows, t0, t1, x=90, y=240, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "pop", "noshadow": False}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
def sg(i, t0, t1, x, y0, y1, color="#FBF1E3"):   # a ratio bracket segment (code line, allowed): grows up from y1 to y0 beside the glass
    return {"id": i, "kind": "seg", "t0": t0, "t1": t1, "x": x, "y0": y0, "y1": y1, "color": color}
def st(i, t0, t1, x, y0, y1, wd=16, rot=0):   # a pour stream (code motion on the real glass): grows down from y0 to y1, thins out at t1
    return {"id": i, "kind": "stream", "t0": t0, "t1": t1, "x": x, "y0": y0, "y1": y1, "wd": wd, "rot": rot}
def bb(i, t0, t1, x0, x1, y0, y1, n=18):   # rising bubbles inside a glass box (code particles on the real glass)
    return {"id": i, "kind": "bub", "t0": t0, "t1": t1, "x0": x0, "x1": x1, "y0": y0, "y1": y1, "n": n}
# glass_gt (liquid ~12 %–86 % of the cut-out's height, measured)
GX, GW = 470, 340; GH = GW * 2090 / 932; GT0 = FLOOR - GH; LIQ0, LIQ1 = GT0 + GH * 0.12, GT0 + GH * 0.86
G1 = LIQ1 - (LIQ1 - LIQ0) / 3.5                 # 1 : 2.5 (the middle of 2–3)
BX = GX + GW / 2 + 36                          # the bracket stands right of the glass
SX, SW = 470, 300; SH_ = SW * 1959 / 859; ST0 = FLOOR - SH_; SL0, SL1 = ST0 + SH_ * 0.24, ST0 + SH_ * 0.90   # glass_gin: fizz 24–33 %, gin 33–90 % (measured)
ST1 = ST0 + SH_ * 0.33                          # the hook's thin tonic band on top of the gin
IX, IW = 520, 340; IH = IW * 2063 / 929; IT0 = FLOOR - IH   # glass_ice (s04–s05); glass_gin / glass_gt over it at the same height
GGW = 859 / 1959                                # glass_gin width per height
BOT_W = 330; BOT_H = BOT_W * 1567 / 1239; BOT_CX = IX - (0.955 - 0.5) * BOT_W; BOT_CY = IT0 + 30 - BOT_H / 2   # gin_full: its stream (x 95.5 %) ends on the rim
STREAM_X, STREAM_Y = IX, IT0 + 20             # the code stream carries the bottle's stream down to the settling gin
LAYERS = [
  {"id": "p1", "kind": "plate", "src": P + "navy.png", "t0": 0, "t1": END, "in": "none", "dy": -225},   # spotlight lifted to y ~1200
  # s01 hook: frame 0 shows the error — a tall gin layer, a thin tonic cap; red bracket TOO MUCH GIN from frame 0
  ob("st1", "glass_gin", 0, C("s02"), SX, SW, by=FLOOR, **{"in": "none", "kicks": [(WRONG - 0.04, 1.06, "50% 100%")]}),
  sg("b1t", 0, C("s02"), SX + SW / 2 + 30, SL0, ST1 - 6),
  sg("b1", 0, C("s02"), SX + SW / 2 + 30, ST1, SL1, "#D7372B"),
  tg("t1t", "TONIC", 0, C("s02"), SX + SW / 2 + 140, (SL0 + ST1) / 2, "", 40, 0),
  tg("t1g", "GIN", 0, C("s02"), SX + SW / 2 + 130, (ST1 + SL1) / 2, "red", 64, 0),
  hd("h1", [("MOST G&Ts ARE", "", 78, 0), ("POURED WRONG", "red", 86, 0)], 0, C("s02"), x=80, y=200),
  cam("cam1", 0, C("s02"), ["p1", "st1", "b1", "b1t", "t1g", "t1t"], [(0.05, 1.6, 1.05, 560, 1000), (WRONG - 0.06, 0.25, 1.08, 560, 980)]),
  # s02 truth: the G&T; the bracket builds 1 GIN (bottom, "one part gin") then 2–3 TONIC (top, on "two or three")
  ob("gt2", "glass_gt", C("s02"), C("s03"), GX, GW, by=FLOOR, **{"in": "settle"}),
  sg("b2a", C("s02") + 0.1, C("s03"), BX, G1, LIQ1, "#F79A3E"),
  tg("t2a", "1 GIN", C("s02") + 0.16, C("s03"), BX + 120, (G1 + LIQ1) / 2, "hot", 56, 0),
  sg("b2b", TWO2 - 0.04, C("s03"), BX, LIQ0, G1 - 10),
  tg("t2b", "2–3 TONIC", TWO2 - 0.02, C("s03"), BX + 160, (LIQ0 + G1) / 2, "", 56, 0),
  hd("h2", [("1 : 2–3", "hot", 120, 0)], TONIC2 + 0.1, C("s03"), x=90, y=220),
  cam("cam2", C("s02"), C("s03"), ["p1", "gt2", "b2a", "b2b", "t2a", "t2b"], [(ONE2 - 0.1, 0.6, 1.06, 640, 950), (TONIC2 - 0.1, 0.5, 1.0, 540, 960)]),
  # s03 BUT (peak 1): TOO STRONG lands with its glass; WATERY slides in 0.45 s later; the right G&T pops in between (no mid-air drop)
  ob("st3", "glass_strong", C("s03"), C("s04"), 240, 250, by=FLOOR, **{"in": "slide"}),
  tg("t3a", "TOO STRONG", C("s03") + 0.12, C("s04"), 250, 420, "red", 50, -3),
  ob("wa3", "glass_watery", C("s03") + 0.45, C("s04"), 830, 260, by=FLOOR, **{"in": "slide"}),
  tg("t3b", "WATERY", C("s03") + 0.5, C("s04"), 830, 470, "", 50, 3),
  ob("gt3", "glass_gt", DOWN - 0.45, C("s04"), 540, 250, by=FLOOR, **{"in": "settle"}),
  tg("t3c", "1 : 2–3 ✓", DOWN - 0.3, C("s04"), 540, 560, "hot", 66, 0),
  cam("cam3", C("s03"), C("s04"), ["p1", "st3", "wa3", "gt3"], [(C("s03") + 0.05, 0.4, 1.04, 400, 950), (WATERED - 0.15, 0.35, 1.04, 680, 950), (DOWN - 0.2, 0.3, 1.0, 540, 960)]),
  # s04 THEREFORE 1: the clear tall glass settles, packed to the rim with full-size ice; a last handful drops in on "ice"
  ob("gi4", "glass_ice", C("s04"), C("s06"), IX, IW, by=FLOOR, **{"in": "settle"}),
  ob("ic4", "ice", ICE - 0.08, ICE + 0.32, IX, 340, cy=IT0 + 40, **{"in": "drop", "noshadow": True, "out": "fade"}),
  tg("t4", "GLASS FULL OF ICE", PACKED - 0.04, C("s05"), 540, 290, "", 62, -1.5),
  tg("t4b", "COLD", COLD - 0.04, C("s05"), 850, 620, "hot", 56, 4),
  cam("cam4", C("s04"), C("s05"), ["p1", "gi4", "ic4"], [(TALL - 0.1, 0.6, 1.08, IX, 900), (COLD - 0.1, 0.4, 1.0, 540, 960)]),
  # s05 THEREFORE 2 (peak 2): the gin bottle tips in from the left and a gin stream falls into the glass; then a tonic stream runs
  # down the inside wall and the level rises smoothly (2.6 s); bubbles rise through it on "fizz"
  ob("gb5", "gin_full", GIN5 - 0.14, TONIC5 - 0.1, BOT_CX, BOT_W, cy=BOT_CY, **{"in": "swing", "out": "lift", "noshadow": True}),
  st("sg5", GIN5 + 0.02, TONIC5 - 0.3, STREAM_X, STREAM_Y, FLOOR - IH * 0.12, 14, 0),
  ob("gl5", "glass_gin", GIN5 + 0.2, C("s06"), IX, IH * GGW, by=FLOOR, **{"in": "fill", "fill": 1.0, "fill0": 100, "fill1": 59}),
  tg("t5a", "GIN FIRST", FIRST - 0.04, C("s06"), 850, 580, "hot", 54, -2),
  st("ston5", TONIC5 - 0.35, FIZZ - 0.1, IX + IW / 2 - 52, 0, IT0 + IH * 0.8, 22, 0),
  ob("gt5", "glass_gt", TONIC5 - 0.3, C("s06"), IX, IH * 932 / 2090, by=FLOOR, **{"in": "fill", "fill": 2.0, "fill0": 100, "fill1": 0}),
  bb("bu5", TONIC5 + 0.3, C("s06"), IX - IW / 2 + 45, IX + IW / 2 - 45, IT0 + IH * 0.16, IT0 + IH * 0.86, 40),
  tg("t5b", "TONIC, SLOWLY", GENTLY - 0.04, C("s06"), 840, 740, "", 50, 2),
  cam("cam5", C("s05"), C("s06"), ["p1", "gi4", "gb5", "sg5", "gl5", "ston5", "gt5", "bu5"], [(GIN5 - 0.1, 0.5, 1.05, 420, 760), (TONIC5 - 0.1, 0.6, 1.08, IX, 900), (FIZZ - 0.1, 0.4, 1.0, 540, 960)]),
  # s06 button: the lime lands on the rim; the 1 : 2–3 bracket returns; bubbles keep rising
  ob("gt6", "glass_gt", C("s06"), LOGO_T, GX, GW, by=FLOOR, **{"in": "none"}),
  bb("bu6", C("s06"), LOGO_T, GX - GW / 2 + 50, GX + GW / 2 - 50, LIQ0 + 30, LIQ1 - 10, 32),
  ob("li6", "lime", LIME - 0.12, LOGO_T, GX + GW / 2 - 30, 210, cy=GT0 + 30, **{"in": "drop", "rot": -18}),
  sg("b6a", ONE6 - 0.04, LOGO_T, BX, G1, LIQ1, "#F79A3E"),
  sg("b6b", TWO6 - 0.04, LOGO_T, BX, LIQ0, G1 - 10),
  hd("h6", [("1 : 2–3", "hot", 120, 0)], ONE6 - 0.04, LOGO_T, x=90, y=220),
  cam("cam6", C("s06"), LOGO_T, ["p1", "gt6", "bu6", "li6", "b6a", "b6b"], [(C("s06") + 0.05, 0.4, 1.08, 560, 700), (ONE6 - 0.1, 0.6, 1.0, 540, 960)]),
  # end card (its own beat): navy wash, the logo large in the middle
  {"id": "dm7", "kind": "dim", "color": "#1E273A", "t0": LOGO_V - 0.05, "t1": END, "op": 0.96, "fi": 0.3, "fo": 0.1},
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_V, "t1": END, "cx": 540, "cy": 900, "wd": 560}
]

SFX = [
  (0.02, f"{FK}/elx-ice-drop-glass.wav", -16),                            # hook: ice clatter
  (0.35, f"{FK}/elx-pour-splash.wav", -20),                               # → the gin pour
  (WRONG - 0.04, f"{KEN}/impactGlass_light_002.ogg", -16),                # the glass kicks on "wrong"
  (C("s02") + 0.05, f"{FK}/elx-bottle-set.wav", -20),                     # the G&T sets down
  (ONE2 - 0.04, f"{KEN}/impactGlass_light_001.ogg", -22), (TWO2 - 0.04, f"{KEN}/impactGlass_light_003.ogg", -22),   # glass taps per level
  (C("s03") + 0.02, f"{KEN}/impactSoft_heavy_000.ogg", -18),              # the whip to the two wrong glasses
  (C("s03") + 0.45, f"{FK}/elx-bottle-set.wav", -18),
  (DOWN - 0.12, f"{KEN}/impactGlass_medium_000.ogg", -14),                # peak 1: the right glass lands
  (C("s04") + 0.05, f"{FK}/elx-ice-drop-glass.wav", -21), (ICE - 0.06, f"{FK}/elx-ice-clink.wav", -22),   # ice
  (GIN5 + 0.02, f"{FK}/elx-pour-splash.wav", -17),                        # gin glug
  (TONIC5 - 0.05, f"{FK}/elx-soda-fizz.wav", -7),                         # peak 2: the slow tonic fizz
  (round(B["s05"][1] + 0.04, 3), f"{FK}/elx-soda-fizz.wav", -9),          # fizz carries the gap
  (LIME - 0.06, f"{KEN}/impactSoft_medium_001.ogg", -18),                 # lime set-down
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(32.89 - (DOWN - M0), 3)              # t1's strongest hit lands on peak 1 ("watered down")
MUSIC = [(M0, C("s03"), -19), (C("s03"), B["s03"][1] + 0.1, -16),        # ENTERS → BED → LIFT on the turn
         (B["s03"][1] + 0.1, C("s05"), -24),                                # BED (thin) under the ice
         (C("s05"), TONIC5 - 0.1, -22), (TONIC5 - 0.1, B["s05"][1] + 0.1, -25),   # BED → LIFT on the pour (fizz SFX carries it; AU7 ≥ 12)
         (B["s05"][1] + 0.1, C("s06") + 0.06, -8),                          # swell in the gap only
         (C("s06") + 0.06, B["s06"][1] + 0.1, -20),                         # under the button: well below the voice (AU7)
         (B["s06"][1] + 0.1, LOGO_T, -10)]                                  # short lift into the logo, hard out
XF = 0.08

# ---- kinetic captions: the white ribbon (Isometric diorama, as 010). Verbatim script text on the narrator's word stamps;
# phrase chunks ≤ 24 chars; the phrase shows faded to read ahead, each word rises on its onset, the stressed word is red.
# Hidden while display type on screen shows the same content words (13 §6).
CAP_Y, CAP_MAX = 1290, 18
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
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(max(0.0, ws[0]["s"] - 0.06), 3), "words": ws} for i, (lid, ws) in enumerate(chunks)]
    for i in range(1, len(out)):   # a chunk lands up to 0.3 s before its first word (after the previous chunk's last word): it reads in full before it is spoken
        if out[i]["lid"] == out[i - 1]["lid"]: out[i]["t0"] = round(max(out[i - 1]["words"][-1]["e"] + 0.02, out[i]["t0"] - 0.3), 3)   # never < 0: GSAP shifts the whole timeline to fit a negative child
    NUM = {"2": "two", "1": "one", "3": "three"}   # display numbers/units read as the spoken words
    def dwords(t): return set(re.findall(r"[a-z0-9'-]+", " ".join(NUM.get(x, x) for x in t.lower().split())))
    heads = [(l["t0"], l["t1"], dwords(" ".join(r[0] for r in l["rows"]))) for l in LAYERS if l["kind"] == "head"]
    heads += [(l["t0"], l["t1"], dwords(l["text"])) for l in LAYERS if l["kind"] == "tab" and l.get("size", 46) >= 58 and True]   # only big headline type hides a chunk (not labels)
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
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_V, nxl), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:PJS;src:url(assets/PlusJakartaSans-latin.woff2) format('woff2');font-weight:200 800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#1E273A}
.lay{position:absolute;inset:0;visibility:hidden}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}.lay.top{z-index:5}.lay.dm{z-index:2}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.pf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(30px) brightness(.9);transform:scale(1.2)}
.ow{position:absolute}.sh{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 14px 10px rgba(8,12,24,.35))}
.tb{display:inline-block;font:800 46px/1 PJS,sans-serif;letter-spacing:-.01em;color:#1E273A;background:#FBF1E3;padding:14px 28px 14px;border-radius:14px;white-space:nowrap;text-align:center;
 box-shadow:6px 7px 0 #0B1020}
.tb.hot{background:#F79A3E;color:#1E273A}.tb.red{background:#D7372B;color:#FBF1E3}.tb.ok{background:#FBF1E3;color:#1E273A;outline:6px solid #F79A3E}
.tb.x{background:#FBF1E3;color:#D7372B;text-decoration:line-through;text-decoration-thickness:6px}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:14px;perspective:900px}
.hd .tb{padding:14px 32px 14px;transform-origin:50% 0}
.tg{position:absolute;transform:translate(-50%,-50%)}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 36px;padding:12px 30px 12px;border-radius:18px;background:rgba(251,241,227,.95);
 box-shadow:5px 6px 0 #0B1020;transform-origin:50% 60%}
.cap .cw{font:800 80px/1.2 PJS,sans-serif;color:#1E273A;opacity:0;display:inline-block;transform-origin:50% 80%;white-space:nowrap}
.cap .cw.hot{color:#D7372B}
.strm{position:absolute;border-radius:10px;background:linear-gradient(90deg,#7FBFE6,#B6DDF3,#7FBFE6);transform-origin:50% 0}
.bubs i{position:absolute;border-radius:50%;background:rgba(255,255,255,.92);opacity:0;box-shadow:inset -2px -2px 0 rgba(140,180,205,.5)}
.lay.dm{z-index:5}
.sg{position:absolute;width:30px;border:solid;border-width:8px 8px 8px 0;border-radius:0 6px 6px 0;transform-origin:50% 100%}
#grain{position:absolute;inset:-50%;opacity:.06;mix-blend-mode:overlay;background:url(assets/grain.png);pointer-events:none;z-index:7}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(8,12,24,.35));pointer-events:none;z-index:4}"""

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
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px;transform-origin:50% 90%;rotate:{l.get("rot", 0)}deg">{'<div class="sh"></div>' if "by" in l and l["src"] != E + "ledge.png" and not l.get("noshadow") else ""}<img class="ob" src="assets/{os.path.basename(l["src"])}" style="{l.get('imgcss', '')}">{tint(l)}</div></div></div>')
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
        elif k == "seg":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="sg" style="left:{l["x"]:.0f}px;top:{l["y0"]:.0f}px;height:{l["y1"] - l["y0"]:.0f}px;border-color:{l["color"]}"></div></div>')
        elif k == "stream":
            parts.append(f'<div class="lay obj" id="{l["id"]}" style="z-index:4"><div class="strm" style="left:{l["x"] - l["wd"] / 2:.0f}px;top:{l["y0"]:.0f}px;width:{l["wd"]}px;height:{l["y1"] - l["y0"]:.0f}px;rotate:{l["rot"]}deg"></div></div>')
        elif k == "bub":
            import random; rnd = random.Random(l["id"])
            dots = "".join(f'<i style="left:{rnd.uniform(l["x0"], l["x1"]):.0f}px;top:{l["y1"]:.0f}px;width:{(d := rnd.choice([14, 18, 22, 26]))}px;height:{d}px"></i>' for _ in range(l["n"]))
            parts.append(f'<div class="lay obj bubs" id="{l["id"]}" style="z-index:4" data-rise="{l["y1"] - l["y0"]:.0f}">{dots}</div>')
        elif k == "dim":
            parts.append(f'<div class="lay dm" id="{l["id"]}"><div style="position:absolute;inset:0;background:{l["color"]};opacity:0"></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids", "op", "fi", "fo", "shrink", "snap", "fill", "fill0", "fill1", "y0", "y1")} for l in LAYERS if l["t0"] < UNTIL])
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
    if (l.out === 'drop' && t1 < END) tl.to(im, {y: 900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.out === 'lift' && t1 < END) tl.to(im, {y: -900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.in === 'fill') tl.fromTo(im, {clipPath: 'inset(' + (l.fill0 ?? 100) + '%% 0 0 0)'}, {clipPath: 'inset(' + (l.fill1 ?? 0) + '%% 0 0 0)', duration: l.fill || 0.9, ease: 'sine.inOut', immediateRender: false}, l.t0);   // the tonic rises from the bottom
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
  if (l.kind === 'stream') { const g = el.firstElementChild; tl.fromTo(g, {scaleY: 0}, {scaleY: 1, duration: 0.28, ease: 'power2.in', immediateRender: false}, l.t0);
    tl.to(g, {scaleX: 0.15, opacity: 0, duration: 0.25, ease: 'power2.in'}, t1 - 0.25); }
  if (l.kind === 'bub') { const rise = +el.dataset.rise; el.querySelectorAll('i').forEach((b, i) => { const d = 1.1 + (i %% 5) * 0.18, t = l.t0 + (i * 0.137) %% d;
    for (let k = t; k < t1; k += d) tl.fromTo(b, {y: 0, opacity: 0}, {y: -rise, opacity: 0.95, duration: Math.min(d, t1 - k), ease: 'none', immediateRender: false}, k); }); }
  if (l.kind === 'seg') { const g = el.firstElementChild; if (l.t0 > 0) tl.fromTo(g, {scaleY: 0}, {scaleY: 1, duration: 0.3, ease: 'back.out(1.6)', immediateRender: false}, l.t0); }
  if (l.kind === 'label') tl.fromTo(el.firstElementChild, {opacity: 0, scale: 1.3}, {opacity: 1, scale: 1, duration: 0.25, ease: 'back.out(2)', immediateRender: false}, l.t0);
  if (l.kind === 'dim') { const d = el.firstElementChild; tl.fromTo(d, {opacity: 0}, {opacity: l.op, duration: l.fi, immediateRender: false}, l.t0); if (t1 < END) tl.to(d, {opacity: 0, duration: l.fo}, t1 - l.fo); }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // the clay ribbon: squash in, words rise on their stamps, active word blue, squash out
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {scaleX: 0.94, scaleY: 0.94, opacity: 1}, {scaleX: 1, scaleY: 1, opacity: 1, duration: 0.1, ease: 'back.out(2.2)', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => { const x = ws[i];
    tl.set(x, {opacity: 1}, c.t0);   // the chunk reads at once (no fade frame)
    tl.fromTo(x, {opacity: 1, y: 6}, {opacity: 1, y: 0, duration: 0.1, ease: 'power3.out', immediateRender: false}, Math.max(c.t0, w.s - 0.04));
    if (!w.hot) { tl.fromTo(x, {color: '#D7372B', scaleY: 0.86, scaleX: 1.08}, {color: '#D7372B', scaleY: 1, scaleX: 1, duration: 0.14, ease: 'back.out(3)', immediateRender: false}, w.s);
      tl.to(x, {color: '#1E273A', duration: 0.12}, Math.max(w.s + 0.15, w.e)); }
    else tl.fromTo(x, {scale: 1.25}, {scale: 1.08, duration: 0.22, ease: 'back.out(2.6)', immediateRender: false}, w.s); });
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{' hot' if x['hot'] else ''}">{x['w']}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>032 gin tonic ratio</title>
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
    shutil.copy(os.path.join(SH, "fonts/PlusJakartaSans-latin.woff2"), a)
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
    VOGAIN = {"s02": 1.5, "s03": -0.5, "s04": -2.0, "s05": -0.5, "s06": 3.0}   # the ratio line (the reveal) is the strongest (AU4)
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
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0", "--under", "18"])   # music 18 LU under the voice (review 2026-11-09: AU7 margin); AAC adds ~0.6 dB over the limiter (S2)
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
