#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 027 tequila-mezcal (Soft 3D clay, What's the difference? No. 4;
series look of 002/008/026; engine from 026) in HyperFrames. Plate: the empty blush clay studio (img/pl/blush.png from
img/raw/pl_blush.png); clay cut-outs (img/el, paid Seedream stills -> cutout.swift; smoke keyed from img/raw/el_smoke_v2.png;
agave-a/b/c cut from img/raw/el_agave_row.png). In code (type and lines are allowed): Fredoka cream pill tags, the nesting rings,
map dots, the red cross, the clay-ribbon caption rail. Engine INLINE. Audio: am_michael (Kokoro) + music t1 + clay/glass foley
-> cues -> balance -> mix (the music ride, AU7) -> gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
KEN = os.path.expanduser("~/.claude/skills/brag/assets/sfx/impact")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"thirty": {"30"}, "pit": {"pitch"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper writes "30" and "pitch roasted"
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LOGO_T = round(B["s06"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
FLOOR = 1380                     # props sit low, just behind the caption rail top (no bare band, review 2026-11-09)
HIDES = w("s01", "hides")
TEQ2 = w("s02", "tequila"); ONE2 = w("s02", "one"); MEZ2 = w("s02", "mezcal"); SPIRIT = w("s02", "spirit")
THIRTY = w("s03", "thirty"); MOSTLY3 = w("s03", "mostly"); OAXACA = w("s03", "oaxaca"); PIT = w("s03", "pit"); SMOKY = w("s03", "smoky")
ONE4 = w("s04", "one"); BLUE = w("s04", "blue"); MOSTLY4 = w("s04", "mostly"); JALISCO = w("s04", "jalisco")
STEAMED = w("s05", "steamed"); NO5 = w("s05", "no"); SMOKE5 = w("s05", "smoke")
HIDES6 = w("s06", "hides"); BUT6 = w("s06", "but"); TEQ6 = w("s06", "tequila")
LOGO_V = LOGO_T
MAP = (540, 900, 1000)            # map cut-out: centre x, centre y, width (1986x1502 source)
def mpt(fx, fy):                 # a point on the map as page px
    cx, cy, wd = MAP; ht = wd * 1502 / 1986; return round(cx - wd / 2 + fx * wd), round(cy - ht / 2 + fy * ht)
def hd(lid, rows, t0, t1, x=90, y=240, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "pop", "noshadow": True}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
def ring(i, t0, t1, cx, cy, r, col="#FFF4EA", wdt=16, built=False): return {"id": i, "kind": "ring", "t0": t0, "t1": t1, "cx": cx, "cy": cy, "r": r, "col": col, "wdt": wdt, "built": built}
def dot(i, t0, t1, fx, fy): x, y = mpt(fx, fy); return {"id": i, "kind": "dot", "t0": t0, "t1": t1, "x": x, "y": y}
def ptag(i, text, t0, t1, fx, fy): x, y = mpt(fx, fy); return tg(i, text, t0, t1, x, y - 120, "hot", 64, -2)   # the place name sits on its dot
def cross(i, t0, t1, cx, cy, s=260): return {"id": i, "kind": "cross", "t0": t0, "t1": t1, "cx": cx, "cy": cy, "s": s}
JAL, OAX = (0.36, 0.62), (0.60, 0.81)
S2, S3, S4, S5, S6 = C("s02"), C("s03"), C("s04"), C("s05"), C("s06")
MAP3 = round(MOSTLY3 - 0.1, 3); PIT3 = round(PIT - 0.08, 3); MAP4 = round(MOSTLY4 - 0.1, 3)
AG = round(MEZ2 - 0.12, 3)       # the agave takes over from the bottle
END6 = round(BUT6 - 0.14, 3)     # the nest hands over to the Margarita
ROW = [("ra", "agave-a", 270, 300, 1040), ("rb", "agave-b", 540, 240, 1020), ("rc", "agave-c", 810, 290, 1040),
       ("rd", "agave-green", 270, 370, FLOOR), ("rg", "agave-blue", 540, 390, FLOOR), ("rf", "agave-green", 810, 350, FLOOR)]   # hero size ~120 %

LAYERS = [
  {"id": "p1", "kind": "plate", "src": P + "blush.png", "t0": 0, "t1": END, "in": "none"},
  # s01 hook: frame 0 - the clay Margarita big, the tequila bottle peeking from behind it; pills MARGARITA / HIDES A MEZCAL
  ob("tb1", "tequila-bottle", 0, AG + 0.05, 330, 300, by=FLOOR - 40, **{"in": "none", "moves": [(0.1, 0.6, {"x": -40, "rotation": -6}), (HIDES - 0.05, 0.25, {"x": -70, "rotation": -10}), (S2, 0.4, {"x": 330, "rotation": 0, "scale": 1.25})]}),
  ob("mg1", "margarita", 0, AG + 0.05, 580, 700, by=FLOOR, **{"in": "none", "kicks": [(HIDES - 0.04, 1.06, "50% 100%")], "moves": [(S2, 0.4, {"x": -330, "scale": 0.55})]}),
  hd("h1", [("MARGARITA", "", 92, -1), ("HIDES A MEZCAL", "hot", 88, 1)], 0, S2, x=90, y=235),
  cam("cam1", 0, AG + 0.05, ["p1", "tb1", "mg1"], [(0.1, 1.9, 1.08, 560, 1100), (S2, 0.4, 1.0, 540, 960)]),
  tg("t2a", "TEQUILA", TEQ2 - 0.04, AG + 0.05, 660, 420, "", 80, -2),
  tg("t2b", "IS A MEZCAL", ONE2 - 0.04, AG + 0.05, 620, 530, "hot", 80, 2),
  # s02b: one green agave pops centre; the ring draws round it; MEZCAL = ANY AGAVE SPIRIT
  ob("ag2", "agave-green", AG, S3 + 0.05, 540, 600, cy=840, **{"in": "pop"}),
  ring("rg2", AG + 0.1, S3 + 0.05, 540, 830, 400),
  tg("t2c", "MEZCAL =", AG + 0.05, S3, 540, 300, "", 80, -2),
  tg("t2d", "ANY AGAVE SPIRIT", round(w("s02", "any") - 0.04, 3), S3, 540, 1285, "hot", 72, 1.5),
  cam("cam2", AG, S3 + 0.05, ["ag2", "rg2"], [(AG + 0.05, 0.05, 1.12, 540, 840), (AG + 0.1, 1.4, 1.0, 540, 840)]),
  # s03: six agaves spring in (back row, front row); 30+ ; map OAXACA ; the pit glows, smoke curls; SMOKY
] + [ob(i, s, S3, MAP3 + 0.05, cx, wd, by=by, **{"in": "pop"}) for k, (i, s, cx, wd, by) in enumerate(ROW)] + [
  tg("t3a", "30+ AGAVES", THIRTY - 0.04, MAP3, 540, 330, "hot", 92, -2),
  cam("cam3", S3, MAP3 + 0.05, ["p1"] + [r[0] for r in ROW], [(S3 + 0.1, 0.9, 1.0, 540, 960), (THIRTY - 0.06, 0.3, 1.14, 540, 1150)]),
  ob("mp3", "map", MAP3, PIT3 + 0.05, MAP[0], MAP[2], cy=MAP[1], **{"in": "pop"}),
  dot("d3", OAXACA - 0.04, PIT3, *OAX), ptag("t3o", "OAXACA", OAXACA - 0.04, PIT3, *OAX),
  cam("cam3b", MAP3, PIT3 + 0.05, ["mp3", "d3", "t3o"], [(MAP3 + 0.02, round(OAXACA - MAP3 + 0.1, 3), 1.55, mpt(*OAX)[0], mpt(*OAX)[1])]),
  ob("pt3", "pit", PIT3, S4 + 0.05, 540, 880, by=FLOOR, **{"in": "pop"}),
  ob("sm3", "smoke", round(PIT + 0.35, 3), S4 + 0.05, 560, 240, cy=470, **{"in": "rise"}),
  tg("t3c", "PIT-ROASTED", PIT - 0.04, S4, 540, 300, "", 72, -2),
  tg("t3d", "SMOKY", SMOKY - 0.04, S4, 830, 470, "hot", 84, 4),
  cam("cam3c", PIT3, S4 + 0.05, ["p1", "pt3", "sm3"], [(PIT3 + 0.05, 0.05, 1.18, 540, 1100), (PIT3 + 0.1, 1.4, 1.0, 540, 960)]),
  # s04 BUT (peak 1): the row is back; on "one" five agaves drop away, the blue agave stays and grows; ONLY 1 / BLUE AGAVE; map JALISCO
] + [ob(i + "4", s, S4, round(ONE4 + 0.3, 3), cx, wd, by=by, **{"in": "none", "out": "drop"}) for (i, s, cx, wd, by) in ROW if i != "rg"] + [
  ob("bl4", "agave-blue", S4, MAP4 + 0.05, 540, 390, by=FLOOR, **{"in": "none", "moves": [(ONE4 + 0.1, 0.45, {"scale": 1.9, "y": -300})]}),
  tg("t4a", "ONLY 1", ONE4 - 0.04, MAP4, 540, 300, "hot", 96, -2),
  tg("t4b", "BLUE AGAVE", BLUE - 0.04, MAP4, 540, 420, "", 80, 2),
  cam("cam4", S4, MAP4 + 0.05, ["p1", "ra4", "rb4", "rc4", "rd4", "rf4", "bl4"], [(S4 + 0.05, 0.05, 1.12, 540, 1150), (S4 + 0.1, 0.6, 1.0, 540, 960), (ONE4 - 0.04, 0.12, 1.1, 540, 1100), (ONE4 + 0.1, 0.4, 1.0, 540, 960)]),
  ob("mp4", "map", MAP4, S5 + 0.05, MAP[0], MAP[2], cy=MAP[1], **{"in": "pop"}),
  dot("d4", JALISCO - 0.04, S5, *JAL), ptag("t4j", "JALISCO", JALISCO - 0.04, S5, *JAL),
  cam("cam4b", MAP4, S5 + 0.05, ["mp4", "d4", "t4j"], [(MAP4 + 0.02, round(JALISCO - MAP4 + 0.1, 3), 1.55, mpt(*JAL)[0], mpt(*JAL)[1])]),
  # s05 reveal (peak 2): the brick oven, steam; STEAMED; the smoke curl gets a red cross; NO SMOKE
  ob("ov5", "oven-r", S5, S6 + 0.05, 570, 860, by=FLOOR - 30, **{"in": "pop"}),
  ob("pn5", "pina", round(S5 + 0.25, 3), S6 + 0.05, 230, 340, by=FLOOR + 10, **{"in": "drop"}),
  tg("t5a", "STEAMED", STEAMED - 0.04, S6, 540, 320, "hot", 96, -2),
  ob("sm5", "smoke", round(NO5 - 0.35, 3), S6 + 0.05, 860, 200, cy=600, **{"in": "pop"}),
  cross("x5", NO5 - 0.04, S6 + 0.05, 860, 600, 240),
  tg("t5b", "NO SMOKE", SMOKE5 - 0.04, S6, 540, 440, "", 72, 2),
  cam("cam5", S5, S6 + 0.05, ["p1", "ov5", "pn5"], [(S5 + 0.05, 0.3, 1.0, 540, 960), (STEAMED - 0.08, 0.5, 1.06, 570, 1000), (NO5 - 0.3, 0.4, 1.0, 540, 960)]),
  # s06 button: the nest (big MEZCAL ring of agaves, small TEQUILA ring slides inside), then pull back to the Margarita (frame-0 echo)
  ring("rg6", S6, END6 + 0.05, 540, 860, 450, built=True),
  tg("t6a", "MEZCAL", S6 + 0.05, END6, 540, 380, "", 84, -2),
  ob("a6a", "agave-a", S6, END6 + 0.05, 320, 240, cy=730, **{"in": "pop"}),
  ob("a6b", "agave-c", S6, END6 + 0.05, 560, 240, cy=610, **{"in": "pop"}),
  ob("a6c", "agave-b", S6, END6 + 0.05, 330, 200, cy=1030, **{"in": "pop"}),
  ob("a6d", "agave-green", S6, END6 + 0.05, 780, 250, cy=740, **{"in": "pop"}),
  ring("rs6", round(HIDES6 - 0.1, 3), END6 + 0.05, 650, 1030, 180, "#C8322B", 14, built=True),
  ob("bl6", "agave-blue", round(HIDES6 - 0.1, 3), END6 + 0.05, 650, 270, cy=1030, **{"in": "swing"}),
  tg("t6b", "TEQUILA", HIDES6 + 0.1, END6, 650, 1255, "hot", 64, 2),
  cam("cam6", S6, END6 + 0.05, ["rg6", "a6a", "a6b", "a6c", "a6d", "rs6", "bl6"], [(S6 + 0.05, 0.05, 1.1, 540, 900), (S6 + 0.1, 1.2, 1.0, 540, 900)]),
  ob("mg6", "margarita", END6, END, 540, 680, by=FLOOR, **{"in": "settle", "kicks": [(TEQ6 - 0.04, 1.06, "50% 100%")]}),
  tg("t6c", "NOT EVERY MEZCAL", END6, END, 540, 300, "", 76, -1.5),
  tg("t6d", "IS TEQUILA", END6, END, 540, 410, "hot", 84, 1.5),
  cam("cam6b", END6, END, ["p1", "mg6"], [(END6 + 0.05, 0.05, 1.15, 540, 1100), (END6 + 0.1, 0.5, 1.0, 540, 960), (TEQ6 - 0.06, 0.4, 1.1, 540, 1100), (TEQ6 + 0.36, round(END - TEQ6 - 0.36, 3), 1.2, 540, 1100)]),   # keeps moving to the end
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_V, "t1": END, "cx": 540, "cy": 1460, "wd": 150}
]

SFX = [
  (0.02, f"{KEN}/impactSoft_heavy_000.ogg", -14), (0.04, f"{KEN}/impactGlass_light_002.ogg", -16),   # hook spike: clay thud + glass clink
  (S2 + 0.05, f"{FK}/elx-bottle-set.wav", -18),                          # the bottle slides out
  (AG, f"{KEN}/impactSoft_medium_001.ogg", -18),                         # the agave pops
  (S3 + 0.02, f"{KEN}/impactSoft_medium_000.ogg", -20), (S3 + 0.34, f"{KEN}/impactSoft_medium_002.ogg", -20), (S3 + 0.66, f"{KEN}/impactSoft_medium_003.ogg", -20),   # clay pops x3
  (MAP3, f"{KEN}/impactSoft_medium_004.ogg", -20),                       # map lands
  (PIT3, f"{FK}/sizzle.wav", -20),                                       # ember crackle
  (ONE4 + 0.05, f"{KEN}/impactSoft_heavy_001.ogg", -15), (ONE4 + 0.02, f"{KEN}/impactGlass_light_001.ogg", -16),   # peak 1: the row drops, one glass tick
  (MAP4, f"{KEN}/impactSoft_heavy_002.ogg", -20),
  (S5 + 0.02, f"{KEN}/impactSoft_heavy_003.ogg", -18),                   # the oven lands
  (STEAMED - 0.08, f"{FK}/elx-espresso-steam.wav", -12),                 # hero: steam hiss on "steamed"
  (NO5 - 0.04, f"{KEN}/impactGeneric_light_000.ogg", -18),               # the cross stamps
  (S6 + 0.05, f"{KEN}/impactSoft_heavy_004.ogg", -20),                   # the nest
  (HIDES6 - 0.1, f"{KEN}/impactGlass_light_003.ogg", -18),               # the tequila ring slides in
  (END6 + 0.05, f"{FK}/glass-clink.wav", -14),                           # the Margarita returns
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(32.89 - (STEAMED - M0), 3)            # t1's strongest hit lands on the reveal ("steamed")
MUSIC = [(M0, S3, -19), (S3, S4, -20),                                       # ENTERS -> BED (thin under the dense s03)
         (S4, B["s04"][1] + 0.1, -16),                                       # LIFT on the turn (peak 1)
         (B["s04"][1] + 0.1, B["s05"][1] + 0.05, -24),                       # THIN under the reveal line
         (B["s05"][1] + 0.05, LOGO_T, -3)]                                   # the swell in the gap after the reveal, FULL to the end; hard out on the logo
XF = 0.08

# ---- kinetic captions: the white ribbon (Isometric diorama, as 010). Verbatim script text on the narrator's word stamps;
# phrase chunks ≤ 24 chars; the phrase shows faded to read ahead, each word rises on its onset, the stressed word is red.
# Hidden while display type on screen shows the same content words (13 §6).
CAP_Y, CAP_MAX = 1362, 18   # rail bottom = 1480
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
        if out[i]["lid"] == out[i - 1]["lid"]: out[i]["t0"] = round(max(out[i - 1]["words"][-1]["e"] + 0.1, out[i]["t0"] - 0.3), 3)   # never < 0: GSAP shifts the whole timeline to fit a negative child
    NUM = {"2": "two", "1": "one", "3": "three", "30+": "thirty"}   # display numbers/units read as the spoken words
    def dwords(t): return set(re.findall(r"[a-z0-9'-]+", " ".join(NUM.get(x, x) for x in t.lower().split())))
    heads = [(l["t0"], l["t1"], dwords(" ".join(r[0] for r in l["rows"]))) for l in LAYERS if l["kind"] == "head"]
    heads += [(l["t0"], l["t1"], dwords(l["text"])) for l in LAYERS if l["kind"] == "tab" and l.get("size", 46) >= 58]   # only big headline type hides a chunk (not labels)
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

CSS = """@font-face{font-family:Fredoka;src:url(assets/Fredoka-600.woff2) format('woff2');font-weight:600;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#F2C9B8}
.lay{position:absolute;inset:0;visibility:hidden}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}.lay.top{z-index:5}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.pf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(30px) brightness(.95);transform:scale(1.2)}
.ow{position:absolute}.sh{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 10px 8px rgba(90,40,30,.22)) drop-shadow(10px 28px 30px rgba(90,40,30,.20))}
.tb{display:inline-block;font:600 46px/1 Fredoka,sans-serif;color:#3A2A26;background:#FFF4EA;padding:14px 30px 12px;border-radius:999px;white-space:nowrap;
 box-shadow:0 7px 0 rgba(58,42,38,.16),0 18px 34px rgba(58,42,38,.22)}
.tb.hot{background:#C8322B;color:#FFF4EA}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:14px;perspective:900px}
.hd .tb{padding:14px 34px 12px;transform-origin:50% 0}
.tg{position:absolute;transform:translate(-50%,-50%)}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 26px;padding:14px 38px 12px;border-radius:56px;background:rgba(255,244,234,.94);
 box-shadow:0 6px 0 rgba(58,42,38,.14),0 14px 34px rgba(58,42,38,.22);transform-origin:50% 60%}
.cap .cw{font:600 80px/1.15 Fredoka,sans-serif;color:#3A2A26;opacity:0;display:inline-block;transform-origin:50% 80%;white-space:nowrap}
.cap .cw.hot{color:#C8322B}
#grain{position:absolute;inset:-50%;opacity:.05;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none;z-index:7}
.rgw{position:absolute;inset:0;overflow:visible}
.md{position:absolute;width:132px;height:132px;margin:-66px 0 0 -66px;border-radius:50%;background:#C8322B;border:18px solid #FFF4EA;box-shadow:0 6px 14px rgba(58,42,38,.3)}
.xx{position:absolute}.xx i{position:absolute;left:0;top:50%;width:100%;height:34px;margin-top:-17px;border-radius:17px;background:#C8322B;box-shadow:0 6px 0 rgba(58,42,38,.18)}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(58,42,38,.18));pointer-events:none;z-index:4}"""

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
        elif k == "dim":
            parts.append(f'<div class="lay dm" id="{l["id"]}"><div style="position:absolute;inset:0;background:{l["color"]};opacity:0"></div></div>')
        elif k == "ring":
            parts.append(f'<div class="lay obj" id="{l["id"]}" style="z-index:3"><svg class="rgw" width="1080" height="1920"><circle cx="{l["cx"]}" cy="{l["cy"]}" r="{l["r"]}" fill="none" stroke="{l["col"]}" stroke-width="{l["wdt"]}" stroke-linecap="round" transform="rotate(-90 {l["cx"]} {l["cy"]})" pathLength="1" stroke-dasharray="1" stroke-dashoffset="{0 if l["built"] else 1}"/></svg></div>')
        elif k == "dot":
            parts.append(f'<div class="lay obj" id="{l["id"]}" style="z-index:4"><div class="md" style="left:{l["x"]}px;top:{l["y"]}px"></div></div>')
        elif k == "cross":
            s_ = l["s"]; parts.append(f'<div class="lay obj" id="{l["id"]}" style="z-index:4"><div class="xx" style="left:{l["cx"] - s_ / 2}px;top:{l["cy"] - s_ / 2}px;width:{s_}px;height:{s_}px"><i style="transform:rotate(45deg)"></i><i style="transform:rotate(-45deg)"></i></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids", "op", "fi", "fo", "shrink", "snap", "built")} for l in LAYERS if l["t0"] < UNTIL])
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
    if (l.in === 'pop') { tl.fromTo(im, {scale: 1.3, y: 34}, {scale: 1, y: 0, duration: 0.3, ease: 'expo.out', immediateRender: false}, l.t0); }   // solid at once: no see-through fade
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
  if (l.kind === 'label') tl.fromTo(el.firstElementChild, {opacity: 0, scale: 1.3}, {opacity: 1, scale: 1, duration: 0.25, ease: 'back.out(2)', immediateRender: false}, l.t0);
  if (l.kind === 'dim') { const d = el.firstElementChild; tl.fromTo(d, {opacity: 0}, {opacity: l.op, duration: l.fi, immediateRender: false}, l.t0); if (t1 < END) tl.to(d, {opacity: 0, duration: l.fo}, t1 - l.fo); }
  if (l.kind === 'ring' && !l.built) tl.fromTo(el.querySelector('circle'), {attr: {'stroke-dashoffset': 1}}, {attr: {'stroke-dashoffset': 0}, duration: 0.5, ease: 'power2.inOut', immediateRender: false}, l.t0);
  if (l.kind === 'dot') { const d = el.firstElementChild; tl.fromTo(d, {scale: 2.2}, {scale: 1, duration: 0.3, ease: 'back.out(2.4)', immediateRender: false}, l.t0); }
  if (l.kind === 'cross') { const d = el.firstElementChild; tl.fromTo(d, {scale: 1.6, rotation: -10}, {scale: 1, rotation: 0, duration: 0.18, ease: 'power4.in', immediateRender: false}, l.t0); }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // the clay ribbon: squash in, words rise on their stamps, active word blue, squash out
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {scaleX: 0.85, scaleY: 0.85, opacity: 0}, {scaleX: 1, scaleY: 1, opacity: 1, duration: 0.1, ease: 'back.out(2.2)', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => { const x = ws[i];
    if (w.s - 0.04 > c.t0) tl.fromTo(x, {opacity: 0}, {opacity: 1, duration: 0.06, immediateRender: false}, c.t0);   // the chunk reads at once
    tl.fromTo(x, {opacity: 1, y: 6}, {opacity: 1, y: 0, duration: 0.1, ease: 'power3.out', immediateRender: false}, Math.max(c.t0, w.s - 0.04));
    if (!w.hot) { tl.fromTo(x, {color: '#C8322B', scaleY: 0.86, scaleX: 1.08}, {color: '#C8322B', scaleY: 1, scaleX: 1, duration: 0.14, ease: 'back.out(3)', immediateRender: false}, w.s);
      tl.to(x, {color: '#3A2A26', duration: 0.12}, Math.max(w.s + 0.15, w.e)); }
    else tl.fromTo(x, {scale: 1.25}, {scale: 1.08, duration: 0.22, ease: 'back.out(2.6)', immediateRender: false}, w.s); });
  if (c.t1 < END) tl.to(rb, {scaleX: 0.85, scaleY: 0.6, opacity: 0, duration: 0.06, ease: 'power2.in'}, c.t1 - 0.06)   // out only after the last word: the active line never fades mid-word;
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{' hot' if x['hot'] else ''}">{x['w']}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>027 tequila mezcal</title>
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
    shutil.copy(os.path.join(SH, "fonts/Fredoka-600.woff2"), a)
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
    VOGAIN = {"s05": 0.5, "s06": 3.0, "s03": -1.0, "s04": -2.0}   # s06 carries the loudest window (AU4 65-90 %); the dense s03 sits back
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
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0"])   # AAC adds ~0.6 dB over the limiter (S2)
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
