#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 029 bitters (Botanical engraving, look of 009/020; engine from 021)
in HyperFrames. Ground: aged-paper plate; engraved + watercolour specimen cut-outs (img/el, cutout.swift). In code (type is
allowed): IM Fell English italic labels, Playfair Display 800 counts and the ✕ mark, the paper-strip caption rail.
Engine INLINE. Audio: bf_emma (Kokoro) + music t1 + glass/paper foley → cues → balance → mix (the music ride, AU7) → gates.
TEMP: the s06 water jug is 009's (no water element in 029's set)."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"whiskey": {"whisky"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper spells some names differently between runs
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LOGO_T = round(B["s06"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
OUT = w("s02", "out"); SWEET = w("s02", "sweet"); WHISK2 = w("s02", "whiskey")
HERBS = w("s03", "herbs"); SPICES = w("s03", "spices"); SOAKED = w("s03", "soaked"); ALC = w("s03", "alcohol"); CONC = w("s03", "concentrated")
FEW = w("s04", "few"); DASHES = w("s04", "dashes"); SALT = w("s04", "salt")
BITTER = w("s05", "bitterness"); CUTS = w("s05", "cuts"); SUGAR5 = w("s05", "sugar"); PULLS = w("s05", "pulls")
WH6 = w("s06", "whiskey"); SU6 = w("s06", "sugar"); WA6 = w("s06", "water"); ICE6 = w("s06", "ice"); DA6 = w("s06", "dashes"); THATS = w("s06", "that's"); OF6 = w("s06", "fashioned")
LOGO_V = round(LOGO_T - 0.25, 3)
FLOOR = 1340                      # objects stand here; the caption rail sits below at CAP_Y
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": src if "/" in src else E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "ink", "noshadow": True}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
FLIP = "transform:scaleX(-1)"
VIG = "radial-gradient(70% 55% at 50% 48%, rgba(42,36,32,0) 35%, rgba(42,36,32,.30) 100%)"   # ink vignette (~15 % mean)     # the dasher bottle faces the glass

LAYERS = [
  {"id": "p1", "kind": "plate", "src": P + "paper.png", "t0": 0, "t1": END, "in": "none"},
  # s01 hook: frame 0 = the engraved Old Fashioned big + the bitters bottle tipping over it, a drop falling; camera already pushing
  ob("gl1", "glass-of", 0, C("s03"), 470, 560, 1180, **{"in": "none"}),
  ob("bt1", "bottle", 0, OUT + 0.25, 800, 300, cy=400, rot=-62, imgcss=FLIP, **{"in": "none", "out": "lift"}),
  ob("dr1", "drop", 0, 0.9, 640, 46, cy=500, moves=[(0.0, 0.85, {"y": 120, "opacity": 0})], **{"in": "none"}),
  tg("h1", "NEVER SKIP THE BITTERS", 0, C("s02"), 515, 280, "hot", 52, -1.5),
  tg("h2", "Old Fashioned", 0.6, C("s02"), 470, 1250, "it", 60),
  # s02: the bottle lifts away; BITTERS struck; what is left: WHISKEY + SUGAR
  tg("x2", "BITTERS", OUT, C("s03"), 760, 470, "strike", 60, 2),
  tg("su2", "SUGAR", SWEET - 0.04, C("s03"), 215, 700, "", 52, -2),
  tg("wh2", "WHISKEY", WHISK2 - 0.04, C("s03"), 830, 760, "", 52, 2),
  tg("sw2", "= SWEET WHISKEY", WHISK2 + 0.25, C("s03"), 515, 300, "hot", 60, -1),
  # s03 THEREFORE: the specimen plate (root · herb · peel · cinnamon) — each label inks in with the plate; they sink into the jar; CONCENTRATED
  ob("bo", "botanicals", C("s03"), C("s04"), 515, 860, cy=560, moves=[(SOAKED, 0.9, {"y": 300, "scale": 0.45, "opacity": 0})]),
  tg("lb1", "root", C("s03") + 0.1, SOAKED, 175, 880, "it", 76), tg("lb2", "herb", C("s03") + 0.18, SOAKED, 395, 880, "it", 76),
  tg("lb3", "peel", C("s03") + 0.26, SOAKED, 615, 880, "it", 76), tg("lb4", "spice", C("s03") + 0.34, SOAKED, 845, 880, "it", 76),
  ob("jr3", "jar", SOAKED - 0.05, C("s04"), 540, 360, 1290),
  tg("al3", "strong alcohol", ALC, C("s04"), 540, 520, "it", 76),
  tg("cc3", "CONCENTRATED", CONC - 0.04, C("s04"), 515, 300, "hot", 64, -1.5),
  # s04 BUT: the dasher tips (fully in frame), drops fall, 1 · 2 · 3 counted; a small salt shaker for "the way you salt food"
  ob("bt4", "bottle", C("s04"), C("s05"), 590, 340, cy=600, rot=-48, imgcss=FLIP, kicks=[(DASHES - 0.04, 1.04, "50% 50%")], **{"in": "settle"}),
  ob("d41", "drop", FEW - 0.06, FEW + 0.5, 330, 50, cy=760, moves=[(FEW, 0.45, {"y": 240, "opacity": 0})], **{"in": "none"}),
  ob("d42", "drop", DASHES - 0.04, DASHES + 0.3, 330, 50, cy=760, moves=[(DASHES, 0.3, {"y": 240, "opacity": 0})], **{"in": "none"}),
  ob("d43", "drop", DASHES + 0.28, DASHES + 0.8, 330, 50, cy=760, moves=[(DASHES + 0.3, 0.45, {"y": 240, "opacity": 0})], **{"in": "none"}),
  tg("n1", "1", FEW - 0.04, C("s05"), 420, 1050, "num", 150), tg("n2", "2", DASHES - 0.02, C("s05"), 540, 1100, "num", 150),
  tg("n3", "3", DASHES + 0.3, C("s05"), 660, 1050, "num", 150),
  {"id": "vg4", "kind": "dim", "color": VIG, "op": 1, "fi": 0.2, "fo": 0.35, "t0": DASHES - 0.05, "t1": SALT - 0.1},   # ink vignette on peak 1
  tg("fd4", "A FEW DASHES", C("s04") + 0.18, C("s05"), 515, 300, "hot", 64, -1.5),
  ob("sa4", "salt", SALT - 0.1, C("s05"), 820, 190, cy=820, **{"in": "settle"}),
  tg("sl4", "like salt", SALT - 0.04, C("s05"), 820, 1000, "it", 52),
  # s05 reveal: the soaked cube drops INTO the glass; push in 1.5x on it, pull back; BITTERS · SUGAR · WHISKEY leader lines converge on "pulls"
  ob("gl5", "glass-empty", C("s05"), C("s06"), 515, 440, 1290, **{"in": "settle"}),
  ob("cb5", "cube", C("s05") + 0.1, C("s06"), 515, 160, cy=1180, kicks=[(CUTS - 0.04, 1.04, "50% 60%")], **{"in": "drop"}),
  tg("t5a", "BITTERS", SUGAR5 - 0.06, C("s06"), 285, 460, "", 76, -2),
  tg("t5b", "SUGAR", SUGAR5 - 0.04, C("s06"), 790, 460, "", 76, 2),
  tg("t5w", "WHISKEY", PULLS - 0.05, C("s06"), 520, 610, "", 76, 0),
  {"id": "ld1", "kind": "lead", "t0": PULLS, "t1": C("s06"), "x1": 290, "y1": 515, "x2": 515, "y2": 1165},
  {"id": "ld2", "kind": "lead", "t0": PULLS + 0.08, "t1": C("s06"), "x1": 520, "y1": 665, "x2": 515, "y2": 1165},
  {"id": "ld3", "kind": "lead", "t0": PULLS + 0.16, "t1": C("s06"), "x1": 785, "y1": 515, "x2": 515, "y2": 1165},
  {"id": "vg5", "kind": "dim", "color": VIG, "op": 1, "fi": 0.25, "fo": 0.35, "t0": CUTS - 0.08, "t1": PULLS - 0.05},   # ink vignette on the reveal
  {"id": "vg5b", "kind": "dim", "color": VIG, "op": 1, "fi": 0.25, "fo": 0.35, "t0": PULLS + 0.55, "t1": C("s06") + 0.35},   # ink vignette on "together"
  tg("t5c", "CUTS", CUTS - 0.04, PULLS - 0.05, 515, 290, "hot", 72, -1.5),
  tg("t5d", "TOGETHER", PULLS + 0.1, C("s06"), 515, 290, "hot", 64, 1.5),
  # s06 button: one large element drops INTO the glass per spoken word, labelled beside the glass; the glass fills as it goes
  ob("g6e", "glass-empty", C("s06"), THATS - 0.12, 515, 440, 1290, **{"in": "none"}),
  {"id": "fl6", "kind": "fill", "src": E + "glass-empty.png", "t0": C("s06"), "t1": THATS - 0.12, "cx": 515, "wd": 440, "by": 1290,
   "levels": [(WH6 + 0.2, 0.45, 72, 0.55), (WA6 + 0.2, 0.35, 66, 0.5), (ICE6 + 0.2, 0.35, 60, 0.5), (DA6 + 0.5, 0.4, 60, 0.8)]},   # (t, dur, inset top %, opacity): amber wash rises (code overlay, masked to the glass)
  ob("cb6", "cube", C("s06"), THATS - 0.12, 515, 160, cy=1180, **{"in": "none"}),
  ob("ic6", "ice", DA6 - 0.1, THATS - 0.12, 555, 190, cy=1040, **{"in": "drop"}),
  ob("i1", "whiskey-bottle", WH6 - 0.08, SU6 - 0.08, 515, 300, cy=560, hmax=360, moves=[(SU6 - 0.34, 0.26, {"y": 560, "scale": 0.3, "opacity": 0})], **{"in": "pop"}),
  ob("i2", "cube", SU6 - 0.08, WA6 - 0.08, 515, 280, cy=560, moves=[(WA6 - 0.34, 0.26, {"y": 560, "scale": 0.3, "opacity": 0})], **{"in": "pop"}),
  ob("i3", "../009-first-cocktail/img/el/water.png", WA6 - 0.08, ICE6 - 0.08, 515, 360, cy=560, hmax=330, moves=[(ICE6 - 0.34, 0.26, {"y": 560, "scale": 0.3, "opacity": 0})], **{"in": "pop"}),   # 009's jug (owner OK)
  ob("i4", "ice", ICE6 - 0.08, DA6 - 0.1, 515, 280, cy=560, moves=[(DA6 - 0.36, 0.26, {"y": 520, "scale": 0.75, "opacity": 0})], **{"in": "pop"}),
  ob("i5", "bottle", DA6 - 0.08, THATS - 0.12, 600, 300, cy=580, rot=-48, imgcss=FLIP, **{"in": "pop"}),
  ob("i5d", "drop", DA6 + 0.2, DA6 + 0.8, 450, 50, cy=640, moves=[(DA6 + 0.25, 0.5, {"y": 420, "opacity": 0})], **{"in": "none"}),
  ob("i5e", "drop", DA6 + 0.5, THATS - 0.12, 450, 50, cy=640, moves=[(DA6 + 0.55, 0.5, {"y": 420, "opacity": 0})], **{"in": "none"}),
  tg("l1", "whiskey", WH6, SU6 - 0.08, 860, 900, "it", 76), tg("l2", "sugar", SU6, WA6 - 0.08, 860, 900, "it", 76),
  tg("l3", "water", WA6, ICE6 - 0.08, 860, 900, "it", 76), tg("l4", "ice", ICE6, DA6 - 0.08, 860, 900, "it", 76),
  tg("l5", "dashes", DA6, THATS - 0.12, 860, 900, "it", 76),
  ob("gl6", "glass-of", THATS - 0.12, END, 515, 540, 1040, **{"in": "settle"}),
  tg("t6", "OLD FASHIONED", OF6 - 0.04, END, 515, 300, "hot", 64, -1.5),
  # cameras: one push per beat onto the thing being named (P1)
  cam("cam1", 0, C("s02"), ["p1", "gl1", "bt1", "dr1", "h2"], [(0.05, 1.0, 1.2, 600, 700), (1.3, 0.8, 1.3, 470, 950)]),
  cam("cam2", C("s02"), C("s03"), ["p1", "gl1", "h2"], [(C("s02") + 0.05, 0.5, 1.0, 540, 960), (OUT + 0.3, 0.5, 1.2, 700, 700), (SWEET - 0.1, 0.6, 1.25, 400, 1000), (WHISK2 - 0.05, 0.4, 1.25, 700, 1000)]),
  cam("cam3", C("s03"), C("s04"), ["p1", "bo", "lb1", "lb2", "lb3", "lb4", "jr3", "al3"], [(HERBS - 0.1, 0.5, 1.12, 300, 600), (SPICES - 0.1, 0.5, 1.12, 730, 600), (SOAKED - 0.1, 0.8, 1.0, 540, 960), (ALC - 0.1, 0.4, 1.22, 540, 1000), (ALC + 0.7, 0.4, 1.0, 540, 960), (CONC - 0.1, 0.6, 1.15, 540, 1000), (B["s03"][1] - 0.2, 0.4, 1.45, 540, 1100)]),
  cam("cam4", C("s04"), C("s05"), ["p1", "bt4", "d41", "d42", "d43", "n1", "n2", "n3", "sa4", "sl4"], [(C("s04") + 0.1, 0.4, 1.15, 540, 760), (C("s04") + 0.6, 0.4, 1.0, 540, 960), (FEW - 0.1, 0.4, 1.12, 520, 900), (DASHES + 0.25, 0.3, 1.25, 540, 950), (SALT - 0.1, 0.5, 1.2, 760, 900), (B["s04"][1] - 0.1, 0.4, 1.0, 540, 960)]),
  cam("cam5", C("s05"), C("s06"), ["p1", "gl5", "cb5", "t5a", "t5b", "t5w", "ld1", "ld2", "ld3"], [(C("s05") + 0.15, 0.45, 1.5, 515, 1150), (SUGAR5 - 0.3, 0.4, 1.0, 540, 960), (PULLS + 0.5, 0.5, 1.05, 515, 900), (B["s05"][1] - 0.1, 0.4, 1.0, 540, 960)]),
  cam("cam6", C("s06"), END, ["p1", "g6e", "fl6", "cb6", "ic6", "i1", "i2", "i3", "i4", "i5", "i5d", "i5e", "gl6"], [(WH6 - 0.1, 0.3, 1.12, 515, 950), (SU6 - 0.1, 0.3, 1.0, 540, 960), (WA6 - 0.1, 0.3, 1.12, 515, 950), (ICE6 - 0.1, 0.3, 1.0, 540, 960), (DA6 - 0.1, 0.3, 1.12, 515, 950), (THATS - 0.12, 0.3, 1.0, 540, 960), (THATS + 0.3, 1.4, 1.15, 515, 800)]),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_V, "t1": END, "cx": 540, "cy": 1180, "wd": 200}
]

SFX = [
  (0.02, f"{FK}/drip.wav", -18),                                          # hero-lite: a dash hits the glass
  (0.08, f"{FK}/glass-clink.wav", -24),
  (OUT - 0.05, f"{FK}/elx-bottle-set.wav", -18),                           # the bottle lifts away
  (C("s03") + 0.05, f"{FK}/elx-page-flip.wav", -18),                       # paper turn to the specimen plate
  (SOAKED + 0.3, f"{FK}/elx-jar-pop.wav", -22),
  (FEW - 0.04, f"{FK}/elx-glass-clink.wav", -22), (DASHES - 0.02, f"{FK}/elx-glass-clink.wav", -22), (DASHES + 0.3, f"{FK}/drip.wav", -18),   # peak 1: three ticks
  (SALT - 0.06, f"{FK}/elx-salt-shaker-snap.wav", -18),
  (CUTS - 0.04, f"{FK}/elx-crunch.wav", -14),                              # peak 2: the cube crunch
  (WH6 - 0.06, f"{FK}/elx-pour-splash.wav", -22),
  (ICE6 - 0.04, f"{FK}/elx-ice-drop-glass.wav", -18),
  (THATS - 0.1, f"{FK}/elx-paper-unfold.wav", -22),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(32.89 - (OF6 - M0), 3)              # t1's strongest hit (32.89 s) lands on "Fashioned"
MUSIC = [(M0, C("s03"), -19), (C("s03"), C("s04"), -21),                    # ENTERS → BED (thin under the dense line)
         (C("s04"), C("s05"), -16),                                          # LIFT (peak 1)
         (C("s05"), B["s05"][1] + 0.05, -21), (B["s05"][1] + 0.05, C("s06"), -11),   # THIN → swell in the gap after the reveal
         (C("s06"), LOGO_T, -9)]                                            # FULL; hard out on the logo
XF = 0.08

# ---- kinetic captions: the paper-strip rail (Botanical engraving, as 009/020). Verbatim script text on the narrator's word stamps;
# phrase chunks ≤ 24 chars; the phrase shows faded to read ahead, each word rises on its onset, the stressed word is red.
# Hidden while display type on screen shows the same content words (13 §6).
CAP_Y, CAP_MAX = 1335, 22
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
    heads += [(l["t0"], l["t1"], dwords(l["text"])) for l in LAYERS if l["kind"] == "tab" and l.get("size", 46) >= 58 and l.get("cls") == "hot"]   # only big headline type hides a chunk (not labels)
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
    for a_, b_ in zip(out, out[1:]):   # no caption-free frame between chunks: the next one starts as the last one leaves
        if 0 < b_["t0"] - a_["t1"] < 0.5: a_["t1"] = round(b_["t0"] - 0.01, 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:Fell;src:url(assets/IMFellEnglish-Italic.woff2) format('woff2');font-style:italic;font-display:block}
@font-face{font-family:Play;src:url(assets/PlayfairDisplay-800.woff2) format('woff2');font-weight:800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#EFE6D0}
.lay{position:absolute;inset:0;visibility:hidden}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}.lay.top{z-index:5}.lay.dm{z-index:2}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.pf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(30px);transform:scale(1.2)}
.ow{position:absolute}.sh{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:multiply}
.tb{display:inline-block;font:italic 400 46px/1.05 Fell,serif;color:#2A2420;background:rgba(247,240,225,.92);padding:10px 26px 12px;border:2px solid #7C6A55;border-radius:2px;white-space:nowrap;text-align:center;
 box-shadow:3px 4px 0 rgba(42,36,32,.18)}
.tb.it{background:transparent;border:none;box-shadow:none;color:#2A2420;text-shadow:0 0 12px #EFE6D0,0 0 4px #EFE6D0}
.tb.hot{font:800 46px/1 Play,serif;letter-spacing:.02em;background:#9E1F1A;color:#F7F0E1;border-color:#9E1F1A}
.tb.num{font:800 46px/1 Play,serif;background:transparent;border:none;box-shadow:none;color:#9E1F1A;text-shadow:0 0 14px #EFE6D0}
.tb.mark{font:800 46px/1 Play,serif;background:transparent;border:none;box-shadow:none;color:#9E1F1A;opacity:.9}
.tb.strike{text-decoration:line-through;text-decoration-color:#9E1F1A;text-decoration-thickness:6px}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:6px}
.hd .tb{transform-origin:50% 0}
.tg{position:absolute;transform:translate(-50%,-50%)}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 18px;padding:8px 28px 12px;background:rgba(247,240,225,.95);border-top:2px solid #7C6A55;border-bottom:2px solid #7C6A55;transform-origin:50% 60%}
.cap .cw{font:italic 400 84px/1.15 Fell,serif;color:#2A2420;opacity:0;display:inline-block;transform-origin:50% 80%;white-space:nowrap}
.cap .cw.hot{color:#9E1F1A}
#grain{position:absolute;inset:-50%;opacity:.06;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none;z-index:7}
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
        elif k == "fill":   # an amber wash masked to the glass cut-out; its top edge rises by clip-path (code overlay)
            W, H = size(l["src"]); ht = l["wd"] * H / W; u = f'url(assets/{os.path.basename(l["src"])})'
            parts.append(f'<div class="lay obj" id="{l["id"]}" style="z-index:3"><div style="position:absolute;left:{l["cx"] - l["wd"] / 2:.0f}px;top:{l["by"] - ht:.0f}px;width:{l["wd"]}px;height:{ht:.0f}px;background:linear-gradient(180deg,#C98A3A,#9A5A1E);mix-blend-mode:multiply;opacity:0;clip-path:inset(100% 0 0 0);-webkit-mask-image:{u};mask-image:{u};-webkit-mask-size:100% 100%;mask-size:100% 100%"></div></div>')
        elif k == "lead":   # a leader line (code lines are allowed): draws from the tag to the point
            import math; l["len"] = round(math.hypot(l["x2"] - l["x1"], l["y2"] - l["y1"]))
            parts.append(f'<div class="lay top" id="{l["id"]}" style="z-index:4"><svg width="1080" height="1920" style="position:absolute;inset:0"><line x1="{l["x1"]}" y1="{l["y1"]}" x2="{l["x2"]}" y2="{l["y2"]}" stroke="#7C6A55" stroke-width="4" stroke-dasharray="{l["len"]}" stroke-dashoffset="{l["len"]}"/><circle cx="{l["x2"]}" cy="{l["y2"]}" r="11" fill="#9E1F1A"/></svg></div>')
        elif k == "dim":
            parts.append(f'<div class="lay dm" id="{l["id"]}"><div style="position:absolute;inset:0;background:{l["color"]};opacity:0"></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids", "op", "fi", "fo", "shrink", "snap", "len", "levels")} for l in LAYERS if l["t0"] < UNTIL])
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
    if (l.shrink) { tl.to(t, {scale: 0.7, y: 0, duration: 0.45, ease: 'back.out(1.6)'}, l.shrink); tl.to(t.querySelector('.face'), {color: '#9E1F1A', duration: 0.2}, l.shrink); }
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
  if (l.kind === 'fill') (l.levels || []).forEach(([t, d, p, o]) => tl.to(el.firstElementChild, {clipPath: 'inset(' + p + '%% 0 0 0)', opacity: o, duration: d, ease: 'power2.out'}, t));
  if (l.kind === 'lead') { tl.fromTo(el.querySelector('line'), {strokeDashoffset: l.len}, {strokeDashoffset: 0, duration: 0.4, ease: 'power2.out', immediateRender: false}, l.t0); tl.fromTo(el.querySelector('circle'), {scale: 0, transformOrigin: '50%% 50%%'}, {scale: 1, duration: 0.2, ease: 'back.out(3)', immediateRender: false}, l.t0 + 0.35); }
  if (l.kind === 'label') tl.fromTo(el.firstElementChild, {opacity: 0, scale: 1.3}, {opacity: 1, scale: 1, duration: 0.25, ease: 'back.out(2)', immediateRender: false}, l.t0);
  if (l.kind === 'dim') { const d = el.firstElementChild; tl.fromTo(d, {opacity: 0}, {opacity: l.op, duration: l.fi, immediateRender: false}, l.t0); if (t1 < END) tl.to(d, {opacity: 0, duration: l.fo}, t1 - l.fo); }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // the clay ribbon: squash in, words rise on their stamps, active word blue, squash out
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {scaleX: 0.85, scaleY: 0.85, opacity: 0}, {scaleX: 1, scaleY: 1, opacity: 1, duration: 0.1, ease: 'back.out(2.2)', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => { const x = ws[i];
    if (w.s - 0.04 > c.t0) tl.fromTo(x, {opacity: 0}, {opacity: 0.75, duration: 0.06, immediateRender: false}, c.t0);   // the chunk reads at once
    tl.fromTo(x, {opacity: 0.75, y: 6}, {opacity: 1, y: 0, duration: 0.1, ease: 'power3.out', immediateRender: false}, Math.max(c.t0, w.s - 0.04));
    if (!w.hot) { tl.fromTo(x, {color: '#9E1F1A', scaleY: 0.86, scaleX: 1.08}, {color: '#9E1F1A', scaleY: 1, scaleX: 1, duration: 0.14, ease: 'back.out(3)', immediateRender: false}, w.s);
      tl.to(x, {color: '#2A2420', duration: 0.12}, Math.max(w.s + 0.15, w.e)); }
    else tl.fromTo(x, {scale: 1.25}, {scale: 1.08, duration: 0.22, ease: 'back.out(2.6)', immediateRender: false}, w.s); });
  if (c.t1 < END) tl.to(rb, {scaleX: 0.85, scaleY: 0.6, opacity: 0, duration: 0.12, ease: 'power2.in'}, c.t1 - 0.12);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{' hot' if x['hot'] else ''}">{x['w']}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>029 bitters</title>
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
    VOGAIN = {"s06": 2.0}   # the reveal is the narrator's strongest line (AU4)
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

def cap(f):   # 14 §5 step 5: grain looks overshoot IG's 25 Mbps → x264 CRF 16, maxrate 20M, BT.709, audio copied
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
