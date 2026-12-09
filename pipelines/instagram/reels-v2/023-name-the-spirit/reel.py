#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 023 name-the-spirit (quiz No. 4; Botanical engraving; engine = 037 quiz,
restyled with 040/020's paper look). Plate: aged paper (020/009 img/pl/paper.png). Elements: engraved watercolour cut-outs (img/el):
agave, heart, still reused from 020; the rest paid Seedream 4.5 → cutout.swift (credits.md).
In code (type is allowed): IM Fell English italic, Playfair Display 800 numbers/stamps, the ink 3-2-1 ring, the paper caption strip.
Audio: am_adam (Kokoro) + music t1 + paper/glass foley (skits/assets/sfx) → out/cues.json → audio_balance --fix → mix.py (ride) → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"four": {"for"}, "sugarcane": {"sugar"}, "flavoured": {"flavored"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return max(ws[n - 1]["e" if end else "s"], s - 0.04)   # never before the line's own speech
def size(p):
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LOGO_T = round(B["s11"][1] + 0.25, 3)
END = round(LOGO_T + 1.65, 2)   # the logo holds >= 1.5 s
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
def fit(src, bw, bh): W, H = size(E + src + ".png"); s = min(bw / W, bh / H); return round(W * s), round(H * s)   # (wd, ht) inside a box
def hd(lid, rows, t0, t1, x=100, y=240, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "pop", "noshadow": True}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0, **k): return dict({"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}, **k)
def cam(i, t0, t1, ids, moves, o=(540, 960)): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, o[0], o[1])] + moves}
def gap(clue): a = round(B[clue][1] + 0.03, 3); return a, round(a + 2.5, 3)   # 2.5 s real time, 3-2-1 ~0.83 s each (owner 2026-11-20)

# ---- layout (y): number / ring / stamp band 230-430 · hero 470-1180 · pills 1175 · caption strip 1250-1357
RING_X, RING_Y, RING_D = 890, 330, 200
HERO = (470, 1170)          # clue hero box (top, bottom)
ANS = 1100                  # answer objects stand on this line
PILL_Y = 1182
def hero(i, src, t0, t1, bw=900, bh=700, **k):
    wd, ht = fit(src, bw, bh); return ob(i, src, t0, t1, 540, wd, cy=round((HERO[0] + HERO[1]) / 2), **k)
def pw(t, s): return len(t) * 0.62 * s + 60   # pill width estimate (Playfair 800 caps)
def prow(items, y, s=50):   # centred row of pills: [(text, t, cls)] → (text, at, x, y, cls)
    ws = [pw(t, s) for t, _, _ in items]; x = 540 - (sum(ws) + 24 * (len(ws) - 1)) / 2; out = []
    for (t, at, cls), wd in zip(items, ws): out.append((t, at, round(x + wd / 2), y, cls)); x += wd + 24
    return out

def rnd(n, q, a, heroes, ans, pills, objs, trap=False):
    """one round: big number + hero plant (clue) → ring 3-2-1 + paper darkens (pause) → stamp + answer objects + reason pills."""
    t0, t1 = C(q), C(f"s{int(a[1:]) + 1:02d}")
    g0, g1 = gap(q); ta = round(B[a][0] - 0.02, 3)
    L = [tg(f"n{n}", f"No. {n}", t0, ta, 235, 300, "num", 84, -3)]
    L += heroes
    L += [{"id": f"k{n}", "kind": "ring", "t0": g0, "t1": g1}]
    L += [{"id": f"dk{n}", "kind": "dim", "t0": g0, "t1": ta, "color": "#3A2A1C", "op": 0.28, "fi": 0.1, "fo": 0.05}]
    L += [{"id": f"tk{n}{k}", "kind": "dim", "t0": round(g0 + k * 2.5 / 3, 3), "t1": round(g0 + k * 2.5 / 3 + 0.3, 3), "color": "#2A2420", "op": 0.3, "fi": 0.03, "fo": 0.2} for k in range(3)]   # a dark beat on each tick
    if ans: L += [tg(f"a{n}", ans, ta, t1, 560, 318, "stamp", 92, -3, punch=True)]
    for r, (y, items) in enumerate(pills):
        for k, (txt, at, x, yy, c) in enumerate(prow(items, y)):
            L.append(tg(f"p{n}{r}{k}", txt, round(at - 0.04, 3), t1, x, yy, c, 50, (-1) ** k * 2))
    L += objs
    return L

# hook / end grid: four plants 2x2, each in a 440 x 300 box, one "?" (then the spirit's name) under each
GRID = [("agave", 285, 705), ("sugarcane", 795, 705), ("grapes", 285, 1060), ("juniper", 795, 1060)]   # cells 450 x 350 between the title (ends ~500) and the caption rail (1250)
GB = (450, 345)
def gridobjs(tag, t0, t1, inn):
    out = []
    for i, (s, cx, cy) in enumerate(GRID):
        bw, bh = GB
        wd, ht = fit(s, bw, bh); out.append(ob(f"{tag}{i}", s, t0, t1, cx, wd, cy=cy, **{"in": inn}))
    return out
QY = lambda cy: cy + 128   # end names sit on the base of each plant; "?" discs sit in the top-right corner of each cell
NAMES = ["TEQUILA", "RUM", "BRANDY", "GIN"]

H1 = round(B["s01"][0], 3)
SW = C("s02")
HEART = round(w("s03", "heart") - 0.04, 3)
A1, A2, A3 = round(B["s04"][0] - 0.02, 3), round(B["s06"][0] - 0.02, 3), round(B["s08"][0] - 0.02, 3)
GIN = round(B["s10"][0] - 0.02, 3); MADE = round(w("s10", "made") - 0.04, 3); PLAIN = round(w("s10", "plain") - 0.04, 3); FLAV = round(w("s10", "flavoured") - 0.04, 3)
TRAP = round(w("s09", "trap") - 0.04, 3); JUN = round(w("s09", "juniper") - 0.04, 3)
def side(i, src, t0, t1, cx, bh, bw=520, by=ANS, **k): wd, ht = fit(src, bw, bh); return ob(i, src, t0, t1, cx, wd, by=by, **k)

LAYERS = [
  {"id": "p1", "kind": "plate", "src": P + "paper.png", "t0": 0, "t1": END, "in": "none"},
  # s01 hook: the four plants big, one "?" each; the rule as the headline (frame 0 reads alone)
  *gridobjs("g", 0, C("s03"), "none"),
  *[tg(f"q{i}", "?", 0, C("s03"), cx + 180, cy - 140, "q", 76, (-1) ** i * 4) for i, (s, cx, cy) in enumerate(GRID)],
  hd("h1", [("NAME THE SPIRIT", "hot", 94, -1), ("FROM ITS PLANT", "num", 94, 0)], 0, C("s03"), x=62, y=232, stagger=0),
  cam("cam1", 0, C("s03"), ["g0", "g1", "g2", "g3"], [(0.05, 1.2, 1.01, 540, 1235), (round(w("s01", "four") - 0.04, 3), 0.1, 1.03, 540, 1235), (round(w("s01", "four") + 0.1, 3), 0.5, 1.01, 540, 1235), (round(w("s02", "plant") - 0.04, 3), 0.1, 1.03, 540, 1235), (round(w("s02", "plant") + 0.1, 3), 0.4, 1.0, 540, 1235)], o=(540, 1235)),
  {"id": "fx1", "kind": "dim", "t0": round(w("s01", "four") - 0.04, 3), "t1": round(w("s01", "four") + 0.3, 3), "color": "#2A2420", "op": 0.3, "fi": 0.03, "fo": 0.2},   # a dark beat on the dare word
  {"id": "fx2", "kind": "dim", "t0": round(w("s02", "plant") - 0.04, 3), "t1": round(w("s02", "plant") + 0.3, 3), "color": "#2A2420", "op": 0.3, "fi": 0.03, "fo": 0.2},
  # round 1: agave → its giant heart; TEQUILA; agave + a clear bottle
  *rnd(1, "s03", "s04", [hero("r1", "agave", C("s03"), HEART, **{"in": "up"}),
                         hero("r1h", "heart", HEART, A1, bw=780, bh=620, **{"in": "pop"})],
       "TEQUILA ✓", [(PILL_Y, [("ONLY BLUE AGAVE", w("s04", "only"), "")])],
       [side("o10", "agave", A1, C("s05"), 300, 380, bw=430), tg("ar1", "→", A1, C("s05"), 590, 880, "ar", 110),
        side("o11", "tequila-bottle", A1, C("s05"), 800, 600)]),
  cam("cm1", C("s03"), A1, ["r1", "r1h"], [(C("s03") + 0.3, 2.0, 1.07, 540, 820), (HEART, 0.05, 1.0, 540, 820), (HEART + 0.05, 2.0, 1.06, 540, 820), (gap("s03")[0], 2.4, 0.98, 540, 820)], o=(540, 820)),
  cam("cm1b", A1, C("s05"), ["o10", "o11", "ar1"], [(A1 + 0.3, 0.5, 1.03, 540, ANS), (round(w("s04", "only") - 0.04, 3), 0.1, 1.08, 540, ANS), (round(w("s04", "only") + 0.1, 3), 0.6, 1.02, 540, ANS)], o=(540, ANS)),
  # round 2: sugarcane; RUM; cane + amber bottle + molasses jar on its word
  *rnd(2, "s05", "s06", [hero("r2", "sugarcane", C("s05"), A2, bh=720, **{"in": "up"})],
       "RUM ✓", [(PILL_Y, [("CANE JUICE", w("s06", "juice"), ""), ("MOLASSES", w("s06", "molasses"), "")])],
       [side("o20", "sugarcane", A2, C("s07"), 275, 540, bw=360), side("o21", "rum-bottle", A2, C("s07"), 600, 470, bw=250),
        side("o22", "molasses", round(w("s06", "molasses") - 0.04, 3), C("s07"), 875, 300, bw=250)]),
  cam("cm2", C("s05"), A2, ["r2"], [(C("s05") + 0.3, 2.1, 1.07, 540, 820), (gap("s05")[0], 2.4, 0.98, 540, 820)], o=(540, 820)),
  cam("cm2b", A2, C("s07"), ["o20", "o21", "o22"], [(A2 + 0.2, 0.4, 1.03, 540, ANS), (round(w("s06", "juice") - 0.04, 3), 0.1, 1.08, 540, ANS), (round(w("s06", "juice") + 0.1, 3), 0.5, 1.0, 540, ANS)], o=(540, ANS)),
  # round 3: white grapes; BRANDY; grapes + snifter, the copper still on "distilled"
  *rnd(3, "s07", "s08", [hero("r3", "grapes", C("s07"), A3, **{"in": "up"})],
       "BRANDY ✓", [(PILL_Y, [("DISTILLED", w("s08", "distilled"), ""), ("WHITE WINE", w("s08", "white"), "")])],
       [side("o30", "grapes", A3, C("s09"), 255, 400, bw=330), side("o31", "brandy", A3, C("s09"), 560, 500, bw=240),
        side("o32", "still", round(w("s08", "distilled") - 0.04, 3), C("s09"), 835, 360, bw=260)]),
  cam("cm3", C("s07"), A3, ["r3"], [(C("s07") + 0.3, 1.9, 1.07, 540, 820), (gap("s07")[0], 2.4, 0.98, 540, 820)], o=(540, 820)),
  cam("cm3b", A3, C("s09"), ["o30", "o31", "o32"], [(A3 + 0.2, 0.4, 1.03, 540, ANS), (round(w("s08", "distilled") - 0.04, 3), 0.1, 1.08, 540, ANS), (round(w("s08", "distilled") + 0.1, 3), 0.5, 1.0, 540, ANS)], o=(540, ANS)),
  # round 4: the trap (peak 1 on "trap"): paper darkens, TRAP; juniper; GIN? → MADE FROM JUNIPER ✕ → PLAIN SPIRIT + JUNIPER (peak 2)
  {"id": "jx", "kind": "dim", "t0": MADE, "t1": round(MADE + 0.5, 3), "color": "#9E1F1A", "op": 0.35, "fi": 0.04, "fo": 0.25},
  {"id": "dm4", "kind": "dim", "t0": TRAP, "t1": GIN, "color": "#3A2A1C", "op": 0.38, "fi": 0.08, "fo": 0.05},
  tg("trp", "TRAP", TRAP, GIN, 560, 300, "red", 84, 4),
  *rnd(4, "s09", "s10", [hero("r4", "juniper", JUN, PLAIN, bh=600, **{"in": "pop"})], None,
       [(PILL_Y, [("MADE FROM JUNIPER ✕", MADE + 0.04, "x")])], []),
  tg("gq", "GIN?", GIN, C("s11"), 560, 330, "stamp big", 140, -4, punch=True),
  side("o40", "juniper", PLAIN, C("s11"), 290, 330, bw=430), tg("ar4", "+", FLAV, C("s11"), 560, 900, "ar", 120),
  side("o41", "gin-glass", PLAIN, C("s11"), 790, 470, bw=360),
  tg("pp0", "PLAIN SPIRIT", PLAIN, C("s11"), 540, PILL_Y, "", 50, -2),
  tg("pp1", "FLAVOURED WITH JUNIPER ✓", FLAV, C("s11"), 540, PILL_Y - 0, "ok", 50, 2),
  cam("cm4", JUN, PLAIN, ["r4"], [(JUN + 0.2, 0.6, 1.08, 540, 820), (TRAP + 0.6, 0.25, 1.0, 540, 820), (gap("s09")[0], 2.4, 1.06, 540, 820), (GIN, 0.08, 1.14, 540, 820), (GIN + 0.1, 0.4, 1.04, 540, 820), (MADE, 0.3, 0.98, 540, 820)], o=(540, 820)),
  cam("cm4b", PLAIN, C("s11"), ["o40", "o41", "ar4"], [(PLAIN, 0.02, 1.1, 540, ANS), (PLAIN + 0.03, 0.4, 1.0, 540, ANS), (FLAV, 0.1, 1.1, 540, ANS), (FLAV + 0.12, 0.6, 1.0, 540, ANS)], o=(540, ANS)),
  # s11 button: the four plants again, each named; score; then logo only
  *gridobjs("e", C("s11"), LOGO_T, "pop"),
  *[tg(f"en{i}", NAMES[i], round(C("s11") + 0.15 + i * 0.12, 3), LOGO_T, cx, QY(cy), "red" if i == 3 else "", 50, (-1) ** i * 3) for i, (s, cx, cy) in enumerate(GRID)],
  tg("sc", "4/4 ?", round(w("s11", "caught") - 0.04, 3), LOGO_T, 540, 360, "red", 150, -3, punch=True),
  cam("cam11", C("s11"), LOGO_T, ["e0", "e1", "e2", "e3"], [(C("s11") + 0.2, 1.6, 1.02, 540, 1235)], o=(540, 1235)),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T, "t1": END, "cx": 540, "cy": 800, "wd": 340},
]
# the "TRAP" pill and No. 4 sit together: No. 4 at 190, TRAP at 470 (widths 230 / 330)
# the s10 pills: the ✕ pill leaves when PLAIN SPIRIT arrives; FLAVOURED replaces PLAIN SPIRIT on its word
for l in LAYERS:
    if l["id"] == "p400": l["t1"] = PLAIN
    if l["id"] == "pp0": l["t1"] = FLAV
    if l["id"] == "n4": l["t0"] = C("s09")
    if l["id"] == "r4": l["t0"] = C("s09")   # the juniper is the clue from the number on

SFX = [   # each file at most twice (AU5)
  (0.02, f"{FK}/elx-page-flip.wav", -24), (B["s01"][1] - 0.4, f"{FK}/elx-paper-tap.wav", -24),
  (SW + 0.02, f"{FK}/elx-paper-slap.wav", -22),
  (C("s03") + 0.03, f"{FK}/elx-page-flip.wav", -20), (HEART, f"{FK}/elx-paper-unfold.wav", -20),
  (gap("s03")[0], f"{FK}/elx-countdown-ticktock-a.wav", -12), (B["s04"][0], f"{FK}/elx-rubber-stamp.wav", -10), (A1 + 0.05, f"{FK}/elx-bottle-set.wav", -20),
  (C("s05") + 0.03, f"{FK}/elx-snap.wav", -20),
  (gap("s05")[0], f"{FK}/elx-countdown-ticktock-b.wav", -12), (B["s06"][0], f"{FK}/elx-paper-slap.wav", -10), (w("s06", "molasses"), f"{FK}/elx-bottle-set.wav", -22),
  (C("s07") + 0.03, f"{FK}/elx-paper-unfold.wav", -20),
  (gap("s07")[0], f"{FK}/elx-countdown-ticktock-a.wav", -12), (B["s08"][0], f"{FK}/elx-rubber-stamp.wav", -10), (w("s08", "distilled"), f"{FK}/glass-clink.wav", -22),
  (C("s09") + 0.03, f"{FK}/elx-paper-tap.wav", -20),
  (round(w("s09", "trap", end=True) + 0.02, 3), f"{FK}/elx-ice-block-knock.wav", -2, 0.42),   # peak 1: in the breath after "trap"
  (gap("s09")[0], f"{FK}/elx-countdown-ticktock-b.wav", -15),
  (B["s10"][0], f"{FK}/plate-down.wav", -2), (B["s10"][0] + 0.01, f"{FK}/elx-ice-block-knock.wav", -4, 0.5),   # HERO (peak 2): GIN?
  (MADE + 0.04, f"{FK}/elx-snap.wav", -14), (PLAIN + 0.04, f"{FK}/elx-ice-drop-glass.wav", -16),
  (C("s11") + 0.03, f"{FK}/elx-ice-clink.wav", -20),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(32.89 - (B["s10"][0] - M0), 3)   # t1's strongest hit (32.89 s) lands on the GIN? stamp
def pause(clue): a, b = gap(clue); return (round(a + 0.05, 3), round(b - 0.02, 3))
P1, P2, P3, P4 = pause("s03"), pause("s05"), pause("s07"), pause("s09")
MUSIC = [(M0, P1[0], -17), (P1[0], P1[1], -24), (P1[1], P2[0], -16), (P2[0], P2[1], -24),
         (P2[1], P3[0], -14), (P3[0], P3[1], -19), (P3[1], C("s09"), -14),
         (C("s09"), P4[1], -30),
         (P4[1], B["s10"][1] + 0.35, -4), (B["s10"][1] + 0.35, LOGO_T - 0.1, -15), (LOGO_T - 0.1, END, -20)]
XF = 0.08

# ---- kinetic captions: the clay ribbon (series house style, 002). Verbatim script text on Emma's word stamps; phrase chunks
# ≤ 24 chars on one cream ribbon; the phrase shows faded to read ahead, each word rises on its onset, the stressed word is blue.
# Hidden where display type shows the same words (13 §6).
CAP_Y, CAP_MAX = 1250, 20
RAIL_HIDE = set()   # review: every spoken line is captioned   # the dare is on the headline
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
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(max(0.0, ws[0]["s"] - 0.06, B[lid][0] - 0.06), 3), "words": ws} for i, (lid, ws) in enumerate(chunks)]   # never < 0: GSAP shifts the whole timeline to fit a negative child
    NUM = {"#1": "number one", "#2": "number two", "#3": "number three", "#4": "number four", "4": "four", "4/4": "four"}
    def dwords(t): return set(re.findall(r"[\w'-]+", " ".join(NUM.get(x, x) for x in t.lower().split())))
    heads = [(l["t0"], l["t1"], dwords(" ".join(r[0] for r in l["rows"]))) for l in LAYERS if l["kind"] == "head"]
    heads += [(l["t0"], l["t1"], dwords(l["text"])) for l in LAYERS if l["kind"] == "tab"]
    STOP = {"a", "the", "an", "and", "is", "of", "to", "so", "it's", "that's", "has", "in", "with", "comes"}   # "up in Scotland." stays: a tag of one word must not swallow the end of a phrase
    def shown(c):   # hidden when every content word is on screen in display type (13 §6)
        ws = {re.sub(r"[^\w'-]", "", x["w"].lower()) for x in c["words"]} - STOP
        on = set().union(*[hw for h0, h1, hw in heads if h0 < c["words"][-1]["e"] and h1 > c["t0"]])   # all display type on screen with the chunk
        return ws <= on
    out = [c for c in out if not shown(c)] if False else out   # review: never hide a line
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        ids = [l["id"] for l in TL["lines"]]; k = ids.index(c["lid"])
        nxl = C(ids[k + 1]) if k + 1 < len(ids) else UNTIL   # never past the next spoken line's cut (even when its captions are hidden)
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T - 0.02, nxl), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:Fell;src:url(assets/IMFellEnglish-Italic.woff2) format('woff2');font-style:italic;font-display:block}
@font-face{font-family:Play;src:url(assets/PlayfairDisplay-800.woff2) format('woff2');font-weight:800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#EFE6D0}
.lay{position:absolute;inset:0;visibility:hidden}.lay.top{z-index:5}.lay.dm{z-index:2}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.pf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(30px);transform:scale(1.2)}
#p1 .pb{left:-66px !important;top:-118px !important;width:1212px !important;height:2155px !important}
.ow{position:absolute}.sh{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 10px 8px rgba(42,36,32,.22))}
.tb{display:inline-block;font:800 50px/1 Play,serif;letter-spacing:.02em;color:#2A2420;background:#F7F0E1;padding:14px 28px 16px;border:3px solid #2A2420;border-radius:3px;white-space:nowrap;text-align:center;box-shadow:4px 5px 0 rgba(42,36,32,.35)}
.tb.it{font:italic 400 64px/1.05 Fell,serif;letter-spacing:0;background:transparent;border:none;box-shadow:none;padding:0 6px}
.tb.hot,.tb.red{background:#9E1F1A;color:#F7F0E1;border-color:#9E1F1A}
.tb.num{background:#2A2420;color:#F7F0E1;border-color:#2A2420}
.tb.q{background:#2A2420;color:#F7F0E1;border-radius:50%;width:76px;height:76px;padding:0;line-height:76px;font-size:54px !important;border:3px solid #F7F0E1}
.tb.stamp{background:#F7F0E1;color:#9E1F1A;border:7px solid #9E1F1A;box-shadow:none}
.tb.stamp.big{border-width:10px;padding:10px 40px 18px}
.tb.ar{background:transparent;border:none;box-shadow:none;color:#2A2420;padding:0}
.tb.ok{background:#2A2420;color:#F7F0E1}
.tb.x{background:#F7F0E1;color:#2A2420;text-decoration:line-through;text-decoration-color:#9E1F1A;text-decoration-thickness:7px;border-color:#9E1F1A}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:16px;perspective:900px}
.hd .tb{transform-origin:50% 0}
.tg{position:absolute;transform:translate(-50%,-50%)}
.logo{position:absolute}
.rg{position:absolute;width:200px;height:200px;transform:translate(-50%,-50%);border-radius:50%;background:#F7F0E1;box-shadow:4px 5px 0 rgba(42,36,32,.35)}
.rg svg{position:absolute;inset:0;width:200px;height:200px;transform:rotate(-90deg)}.rg .d{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:800 120px/1 Play,serif;color:#2A2420;opacity:0;padding-bottom:12px}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 20px;padding:8px 30px 14px;background:#F7F0E1;border-top:3px solid #2A2420;border-bottom:3px solid #2A2420;transform-origin:50% 60%}
.cap .cw{font:italic 400 76px/1.15 Fell,serif;color:#2A2420;opacity:0;display:none;transform-origin:50% 80%;white-space:nowrap}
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
            parts.append(f'<div class="lay pl" id="{l["id"]}"><div class="pw"><img class="pf" src="{src}"><img class="pb" src="{src}" style="top:{l.get("dy", 0)}px;height:{1920 - min(0, l.get("dy", 0))}px"></div></div>')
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
        elif k == "ring":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="rg" style="left:{RING_X}px;top:{RING_Y}px"><svg viewBox="0 0 230 230"><circle cx="115" cy="115" r="98" fill="none" stroke="#2A2420" stroke-width="16" stroke-dasharray="615.8" stroke-linecap="round"/></svg>' + "".join(f'<span class="d">{d}</span>' for d in "321") + '</div></div>')
        elif k == "dim":
            parts.append(f'<div class="lay dm" id="{l["id"]}"><div style="position:absolute;left:0;right:0;top:0;bottom:0;background:{l["color"]};opacity:0"></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px">''</div></div>')   # logo only (house style)
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids", "op", "fi", "fo", "punch", "still")} for l in LAYERS if l["t0"] < UNTIL])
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
    if (l.in === 'pop') { tl.fromTo(im, {scale: 1.12, y: 20}, {scale: 1, y: 0, duration: 0.22, ease: 'expo.out', immediateRender: false}, l.t0); }
    if (l.in === 'drop') tl.fromTo(im, {y: -1000}, {y: 0, duration: 0.42, ease: 'back.out(1.5)', immediateRender: false}, l.t0);
    if (l.in === 'up') tl.fromTo(im, {y: 380, scale: 0.9}, {y: 0, scale: 1, duration: 0.3, ease: 'expo.out', immediateRender: false}, l.t0);   // a short real rise: on screen from its first frame
    if (l.in === 'rise') tl.fromTo(im, {y: 900}, {y: 0, duration: 0.45, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'slap') { tl.fromTo(im, {scale: 1.45}, {scale: 1, duration: 0.14, ease: 'power4.in', immediateRender: false}, l.t0); tl.fromTo(im, {opacity: 0}, {opacity: 1, duration: 0.05, immediateRender: false}, l.t0); }
    if (l.in === 'roll') tl.fromTo(im, {x: -320, rotation: -4}, {x: 0, rotation: 0, duration: 0.45, ease: 'power2.out', immediateRender: false}, l.t0);
    if (l.in === 'swing') tl.fromTo(im, {x: 500, y: -300, rotation: 20}, {x: 0, y: 0, rotation: 0, duration: 0.4, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'burst') { tl.fromTo(im, {scale: 0.12, opacity: 0, transformOrigin: '0%% 100%%'}, {scale: 1, opacity: 1, duration: 0.42, ease: 'expo.out', immediateRender: false}, l.t0);
      tl.to(im, {y: 60, duration: Math.max(0.5, t1 - l.t0 - 0.42), ease: 'sine.in'}, l.t0 + 0.42); }
    if (l.recoil) { tl.to(im, {x: -40, rotation: -3, duration: 0.07, ease: 'power3.out'}, l.recoil); tl.to(im, {x: 0, rotation: 0, duration: 0.4, ease: 'back.out(2)'}, l.recoil + 0.07); }
    if (l.out === 'drop' && t1 < END) tl.to(im, {y: 900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.out === 'lift' && t1 < END) tl.to(im, {y: -900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.in === 'fill') tl.fromTo(im, {clipPath: 'inset(100%% 0 0 0)'}, {clipPath: 'inset(0%% 0 0 0)', duration: 0.9, ease: 'power1.inOut', immediateRender: false}, l.t0);   // the dark rum rises from the bottom
    if (!['burst', 'slap', 'fill'].includes(l.in)) tl.fromTo(mo, {y: 0}, {y: -8, duration: Math.max(0.5, t1 - l.t0), ease: 'sine.inOut', immediateRender: false}, l.t0);   // gentle clay idle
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
  if (l.kind === 'tab') {
    if (l.t0 === 0) tl.fromTo(el.querySelector('.tb'), {scale: 1.12}, {scale: 1, duration: 0.3, ease: 'back.out(2.4)', immediateRender: false}, 0);   // frame 0 is never blank: visible at once, a pulse only
    else if (l.still) {}   // stays put: no entrance (the stage never jumps)
    else if (l.punch) { const tb = el.querySelector('.tb');   // the hero stamp: slams in from 2.6x, overshoots, holds
      tl.fromTo(tb, {scale: 1.15}, {scale: 1, duration: 0.12, ease: 'power3.in', immediateRender: false}, l.t0);
      tl.to(tb, {scale: 1.08, duration: 0.07, ease: 'power2.out'}, l.t0 + 0.12); tl.to(tb, {scale: 1, duration: 0.3, ease: 'back.out(3)'}, l.t0 + 0.19); }
    else { const tb = el.querySelector('.tb'); tl.fromTo(tb, {scaleX: 0.5, scaleY: 0.7}, {scaleX: 1, scaleY: 1, duration: 0.26, ease: 'back.out(2.4)', immediateRender: false}, l.t0); }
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
  if (l.kind === 'ring') { const rg = el.querySelector('.rg'), ds = el.querySelectorAll('.d'), d = (t1 - l.t0) / 3;
    tl.fromTo(rg, {scale: 0.5}, {scale: 1, duration: 0.18, ease: 'back.out(2.4)', immediateRender: false}, l.t0);
    tl.fromTo(el.querySelector('circle'), {strokeDashoffset: 0}, {strokeDashoffset: 615.8, duration: t1 - l.t0, ease: 'none', immediateRender: false}, l.t0);
    ds.forEach((x, i) => { tl.set(x, {opacity: 1}, l.t0 + i * d); tl.fromTo(x, {scale: 1.4}, {scale: 1, duration: 0.14, ease: 'back.out(3)', immediateRender: false}, l.t0 + i * d); if (i < 2) tl.set(x, {opacity: 0}, l.t0 + (i + 1) * d); }); }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.85}, {scale: 1, duration: 0.25, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // the clay ribbon: squash in, words rise on their stamps, active word blue, squash out
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {scaleX: 0.85, scaleY: 0.85}, {scaleX: 1, scaleY: 1, duration: 0.14, ease: 'back.out(2.2)', immediateRender: false}, c.t0);   // review: no opacity ramps anywhere in the rail
  c.words.forEach((w, i) => { const x = ws[i];
    const on = i === 0 ? c.t0 : Math.max(c.t0, w.s - 0.04);
    tl.set(x, {display: 'inline-block', opacity: 1}, on); tl.fromTo(x, {y: 8}, {y: 0, duration: 0.12, ease: 'power3.out', immediateRender: false}, on);
    if (w.hot) tl.fromTo(x, {scale: 1.25}, {scale: 1.08, duration: 0.22, ease: 'back.out(2.6)', immediateRender: false}, w.s); });

}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{' hot' if x['hot'] else ''}">{x['w']}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>023 name the spirit</title>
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
    VOGAIN = {"s01": -2.5, "s10": 1.0}   # AU4: the reveal, not the hook, is the loudest 3 s
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": VOGAIN.get(x["id"], 0), "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t1-explainer-warm.mp3")
    c.append({"file": mf, "t": 0.0, "from": 0.0, "dur": 0.1, "vol": -90, "bus": "music"})   # stems.py: a music bus that starts late is cut short at the end by that start (music was ending 2.36 s early); a silent anchor at 0, FIRST in the bus, keeps it full length
    for i, (a0, a1, v, *fr) in enumerate(MUSIC):
        if a0 >= UNTIL: continue
        first, last = i == 0, i == len(MUSIC) - 1 or MUSIC[i + 1][0] >= UNTIL
        s0 = a0 if first else a0 - XF / 2; s1 = min(a1, UNTIL) if last else a1 + XF / 2
        c.append({"file": mf, "t": round(s0, 3), "from": round(fr[0] + s0 - a0 if fr else MF + s0 - M0, 3), "dur": round(s1 - s0, 3), "vol": v,
                  "fade_in": 0.05 if first else XF, "fade_out": 0.04 if last else XF, "bus": "music"})
    c += [dict({"file": x[1], "t": round(x[0], 3), "vol": x[2], "bus": "sfx"}, **({"dur": x[3], "fade_out": 0.08} if len(x) > 3 else {})) for x in SFX if x[0] < UNTIL]   # a 4th field trims a long effect to its gap
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True); json.dump(c, open(os.path.join(out, "cues.json"), "w"), indent=1); return out

def check():   # layout lessons as asserts: stamps 60 px clear of objects, ring and tags never on an object, 60 px margins, key y 230-1480
    def box(l):
        if l["kind"] == "obj": x, y, wd, ht = obj_box(l); return x, y, x + wd, y + ht
        if l["kind"] == "ring": r = 100; return RING_X - r, RING_Y - r, RING_X + r, RING_Y + r
        if l["kind"] == "tab":
            t = l["text"]; s = l["size"]; wd = 76 if l["cls"] == "q" else (len(t) * 0.62 * s + 60 if l["cls"] != "ar" else s * 0.7); ht = 76 if l["cls"] == "q" else s + 40
            return l["x"] - wd / 2, l["y"] - ht / 2, l["x"] + wd / 2, l["y"] + ht / 2
    bad = []
    ls = [l for l in LAYERS if l["kind"] in ("obj", "ring", "tab")]
    for l in ls:
        b = box(l)
        if b[0] < 60 or b[2] > 1020 or b[1] < 180 or b[3] > 1240: bad.append(f"margin {l['id']} {[round(v) for v in b]}")
    for a in ls:
        if a["kind"] == "obj" or re.match(r"(q|en)\d", a["id"]): continue
        need = 60 if "stamp" in a.get("cls", "") else 8
        for o in ls:
            if o["kind"] != "obj" or o["t0"] >= a["t1"] or a["t0"] >= o["t1"]: continue
            A, O = box(a), box(o)
            if A[0] < O[2] + need and O[0] < A[2] + need and A[1] < O[3] + need and O[1] < A[3] + need: bad.append(f"clear {a['id']}~{o['id']}")
    for x in bad: print("CHECK", x)
    return bad

def run(cmd, **k):
    print("$", " ".join(cmd[:6]), flush=True); r = subprocess.run(cmd, **k); r.check_returncode(); return r

if __name__ == "__main__":
    check(); build()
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
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0", "--under", "18"])   # AAC adds ~0.6 dB over the limiter (S2)
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL), "--breaths", str(round(gap("s09")[0] + 1.67, 2)), "--json", os.path.join(HERE, "qa/gates.json")])   # designed breath before the reveal
