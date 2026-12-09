#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 037 name-the-family (quiz No. 3; Flat-vector explainer; engine = 042 v2
final). Plate: the navy bar (042's img/pl) and flat-vector serves + props (img/el), paid Seedream 4.5 → cutout.swift.
In code (type is allowed): Plus Jakarta Sans 800 chips/pills, round numbers, the 3-2-1 ring, the caption ribbon. Engine INLINE.
Audio: am_adam (Kokoro) + music t3 + bar foley → out/cues.json → audio_balance --fix → mix.py (ride) → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"four": {"for"}, "margarita's": {"margaritas", "margarita's"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LOGO_T = round(B["s11"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + 1.65, 2)   # the logo holds >= 1.5 s
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
BAR = 1380   # plate raised 220 px: room for big hero glasses
def top(src, wd): W, H = size(E + src + ".png"); return BAR - wd * H / W
def hd(lid, rows, t0, t1, x=100, y=240, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "pop", "noshadow": True}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0, **k): return dict({"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}, **k)
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
RING_X, RING_Y = 145, 700   # left of the serve, under the chips: never over a glass
def gap(clue): a = round(B[clue][1] + 0.03, 3); return a, round(a + 2.5, 3)   # 2.5 s real time, 3-2-1 ~0.83 s each (owner 2026-11-20)
# the three family chips: same colour every round, up from s02 until the end of the trap reveal, two rows inside x 90-940
CHIPS = [("SOUR", 300, 400, "sour"), ("HIGHBALL", 720, 400, "hb"), ("SPIRIT-FORWARD", 540, 510, "sf")]   # 72 px (1.5x)
def chips(tag, t0, t1, pop=True): return [dict(tg(f"ch{tag}{k}", name, t0, t1, x, y, cls, 72, 0), **({} if pop else {"still": True})) for k, (name, x, y, cls) in enumerate(CHIPS)]
def pw(t, s): return len(t) * 0.66 * s + 56   # pill width estimate (PJS 800 caps)
def prow(items, y, s=46):   # centred row of pills: [(text, t, cls)] → x centres
    ws = [pw(t, s) for t, _, _ in items]; x = 540 - (sum(ws) + 24 * (len(ws) - 1)) / 2; out = []
    for (t, at, cls), wd in zip(items, ws): out.append((t, at, round(x + wd / 2), y, cls)); x += wd + 24
    return out
def rnd(n, q, a, src, wd, name, ans, rows, props=(), cx=540, big=False, extra=()):
    """one round: the serve rises with its number and name; the three chips + ring 3-2-1 in the pause; the right family stamps above the glass; reason pills replace the chips."""
    t0, t1 = C(q), C(f"s{int(a[1:]) + 1:02d}")
    g0, g1 = gap(q); tp = top(src, wd); ta = round(B[a][0] + 0.02, 3)
    L = [ob(f"r{n}", src, t0, t1, cx, wd, by=BAR, **{"in": "pop", "kicks": [(ta, 1.06, "50% 100%")]}),
         tg(f"n{n}", f"#{n}", t0, t1, 540 if n < 4 else 200, 250, "hot" if n < 4 else "red", 96, -3),
         tg(f"nm{n}", name, round(t0 + 0.05, 3), ta, cx, round(tp - 80), "", 50, 2, still=True),
         dict({"id": f"k{n}", "kind": "ring", "t0": g0, "t1": g1}, **({"x": 470, "y": 250} if big else {}))]   # trap: the ring sits between #4 and TRAP, clear of both glasses
    if n > 1: L += chips(n, t0, ta, pop=False)   # the chips never leave between an answer and the next question's pop: no empty frame
    cls = {"HIGHBALL": "hb", "SOUR": "sour", "SPIRIT-FORWARD": "sf"}[ans]
    fs = 80 if big else 64; sy = round(tp - 70 - (fs + 28) / 2)   # 70 px clear of the rim / garnish / pick
    L += [tg(f"a{n}", ans + " ✓", ta, t1, 540 if big else cx, sy, cls, fs, -3, punch=True)]
    for r, (y, items) in enumerate(rows):
        for k, (txt, at, x, yy, c) in enumerate(prow(items, {450: 390, 560: 480}.get(y, y))):
            L.append(tg(f"p{n}{r}{k}", txt, round(at - 0.04, 3), t1, x, yy, c, 46, (-1) ** k * 2))
    for k, (s, at, x, wdp) in enumerate(props):
        L.append(ob(f"o{n}{k}", s, round(at - 0.04, 3), t1, x, wdp, by=BAR))
    L += list(extra)
    L += [{"id": f"dk{n}", "kind": "dim", "t0": g0, "t1": ta, "color": "#05070D", "op": 0.45, "fi": 0.1, "fo": 0.05},
          *[{"id": f"tk{n}{k}", "kind": "dim", "t0": round(g0 + k * 2.5 / 3, 3), "t1": round(g0 + k * 2.5 / 3 + 0.3, 3), "color": "#F79A3E", "op": 0.35, "fi": 0.03, "fo": 0.2} for k in range(3)],
          {"id": f"wm{n}", "kind": "dim", "t0": ta, "t1": round(ta + 0.7, 3), "color": "#D7372B" if big else "#F79A3E", "op": 0.65, "fi": 0.04, "fo": 0.3}]
    px = 540 if big else cx   # the trap pair zooms together about the centre: both glasses stay the same size
    L += [cam(f"cm{n}", t0, t1, [f"r{n}", f"nm{n}", f"a{n}"] + (["mg4", "mg4t"] if big else []) + [f"o{n}{k}" for k in range(len(props))], [(t0 + 0.4, 0.6, 1.04 if big else 1.05, px, BAR)] + ([(round(w(q, 'manhattan') - 0.04, 3), 0.25, 1.2, px, BAR), (round(w(q, 'manhattan') + 0.5, 3), 0.3, 1.0, px, BAR)] if big else []) + [(g0, 2.1, 1.0 if big else 1.06, px, BAR), (round(B[a][0] - 0.32, 3), 0.26, 1.0, px, BAR), (round((B[a][0] + B[a][1]) / 2, 3), 0.35, 1.08, px, BAR), (B[a][1] - 0.4, 0.3, 1.0, px, BAR)])]
    return L

def wfor(src, ht): W, H = size(E + src + ".png"); return round(ht * W / H)   # width that gives this height
RH = 340   # the hook / end row: four glasses the same height, spread across the bar
ROW = [(125, "gin-tonic", "GIN &<br>TONIC"), (355, "old-fashioned", "OLD<br>FASHIONED"), (625, "margarita", "MARGARITA"), (890, "manhattan", "MANHATTAN")]
ROW = [(x, s, wfor(s, RH), nm) for x, s, nm in ROW]
_x = 540 - (sum(r[2] for r in ROW) + 20 * 3) / 2; _r = []
for x, s, wd, nm in ROW: _r.append((round(_x + wd / 2), s, wd, nm)); _x += wd + 20
ROW = _r   # packed and centred across the bar, nothing off-screen
FAM = ["HIGHBALL", "SPIRIT-<br>FORWARD", "SOUR", "SPIRIT-<br>FORWARD"]; FCL = ["hb", "sf", "sour", "sf"]
def lx(x, txt, fs): wd = pw(max(txt.split("<br>"), key=len), fs); return round(min(max(x, 90 + wd / 2), 990 - wd / 2))   # keep a label on screen
TH = 560   # the trap pair: the SAME height (the Margarita cut-out is wider for its lime wheel)
MW, MGW = wfor("manhattan", TH), wfor("margarita", TH)
MG = round(w("s09", "margarita's") - 0.04, 3)
LAYERS = [
  {"id": "p1", "kind": "plate", "src": P + "bar.png", "t0": 0, "t1": END, "in": "none", "dy": -220},
  # s01 hook: the four in a row, each named; the dare (owner's wording)
  *[ob(f"w{i}", s, 0, C("s03"), x, wd, by=BAR, **{"in": "none"}) for i, (x, s, wd, nm) in enumerate(ROW)],
  *[tg(f"t{i}", nm, 0, C("s03"), lx(x, nm, 38), round(BAR - RH - (75 if i % 2 == 0 else 195)), "", 38, (-1) ** i * 2) for i, (x, s, wd, nm) in enumerate(ROW)],   # one label per glass, rows alternate: no overlap
  hd("h1", [("ONLY BARTENDERS CAN", "", 64, 0), ("SORT THESE 4", "hot", 104, 0)], 0, C("s02"), x=90, y=230),
  cam("cam1", 0, C("s03"), ["w0", "w1", "w2", "w3", "t0", "t1", "t2", "t3"], [(0.0, 0.05, 1.12, 540, BAR), (0.05, 2.2, 1.0, 540, BAR), (C("s02"), 1.9, 1.08, 540, BAR)]),
  *[tg(f"ch0{k}", name, round(w("s02", wd) - 0.04, 3), round(B["s04"][0] + 0.02, 3), x, y, cls, 72, 0) for k, ((name, x, y, cls), wd) in enumerate(zip(CHIPS, ["sour", "highball", "spirit"]))],   # each chip lands on its word
  *rnd(1, "s03", "s04", "gin-tonic", wfor("gin-tonic", 600), "GIN & TONIC", "HIGHBALL", [(450, [("SPIRIT", w("s04", "spirit"), ""), ("+ FIZZY MIXER", w("s04", "fizzy"), "")])]),
  *rnd(2, "s05", "s06", "old-fashioned", 470, "OLD FASHIONED", "SPIRIT-FORWARD",
       [(450, [("WHISKEY", w("s06", "whiskey"), ""), ("SUGAR", w("s06", "sugar"), ""), ("BITTERS", w("s06", "bitters"), "")]), (560, [("JUICE", w("s06", "juice"), "x")])],
       props=[("whiskey-bottle", w("s06", "whiskey"), 175, 110), ("sugar-bitters", w("s06", "sugar"), 880, 150)]),
  *rnd(3, "s07", "s08", "margarita", wfor("margarita", 640), "MARGARITA", "SOUR",
       [(450, [("TEQUILA", w("s08", "tequila"), ""), ("LIME JUICE", w("s08", "lime"), "")]), (560, [("ORANGE LIQUEUR", w("s08", "orange"), "")])],
       props=[("lime-half", w("s08", "lime"), 170, 140), ("orange-slice", w("s08", "orange"), 905, 130)]),
  # round 4: the trap (peak 1 on "trap"); the Margarita stands beside the Manhattan, same glass, same size, through the whole pause
  {"id": "dm4", "kind": "dim", "t0": round(w("s09", "trap") - 0.04, 3), "t1": round(B["s10"][0] + 0.02, 3), "color": "#05070D", "op": 0.72, "fi": 0.08, "fo": 0.05},
  tg("trp", "TRAP", round(w("s09", "trap") - 0.04, 3), round(B["s10"][0] + 0.02, 3), 800, 250, "red", 96, 4),
  ob("mg4", "margarita", MG, round(B["s10"][0] + 0.02, 3), 765, MGW, by=BAR, **{"in": "pop"}),
  tg("mg4t", "MARGARITA", MG, round(B["s10"][0] + 0.02, 3), 750, round(top("margarita", MGW) - 80), "", 50, 2),
  *rnd(4, "s09", "s10", "manhattan", MW, "MANHATTAN", "SPIRIT-FORWARD",
       [(450, [("WHISKEY", w("s10", "whiskey"), ""), ("+ VERMOUTH", w("s10", "vermouth"), "")]), (560, [("JUICE", w("s10", "juice"), "x")])],
       props=[("old-fashioned", w("s10", "whiskey"), 770, 330)], cx=285, big=True, extra=[   # the Old Fashioned comes back beside it: same family
          {"id": "jx", "kind": "dim", "t0": round(w("s10", "juice") - 0.04, 3), "t1": round(w("s10", "juice") + 0.5, 3), "color": "#D7372B", "op": 0.4, "fi": 0.04, "fo": 0.25}]),
  # s11 button: all four back in a row with their families; the score; then logo only
  *[ob(f"e{i}", s, C("s11"), END, x, wd, by=BAR, **{"in": "pop"}) for i, (x, s, wd, nm) in enumerate(ROW)],
  *[tg(f"ef{i}", FAM[i], round(C("s11") + 0.15 + i * 0.12, 3), LOGO_T, lx(x, FAM[i], 52), round(BAR - RH - (80 if i % 2 == 0 else 205)), FCL[i], 52, (-1) ** i * 3) for i, (x, s, wd, nm) in enumerate(ROW)],   # just the family, 52 px, one per glass, rows alternate
  tg("sc", "4/4 ?", round(w("s11", "all") - 0.04, 3), LOGO_T, 540, 330, "hot", 110, -3),
  cam("cam11", C("s11"), END, ["e0", "e1", "e2", "e3"], [(C("s11") + 0.2, 1.0, 1.04, 540, BAR)]),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T, "t1": END, "cx": 540, "cy": 560, "wd": 300},
]

SFX = [
  (0.04, f"{FK}/elx-bottle-set.wav", -16), (0.3, f"{FK}/elx-glass-clink.wav", -20), (0.75, f"{FK}/elx-glass-clink.wav", -20),
  (w("s02", "sour") - 0.02, f"{FK}/elx-paper-slap.wav", -18),
  (C("s03") + 0.05, f"{FK}/plate-down.wav", -18),
  (gap("s03")[0], f"{FK}/elx-countdown-ticktock-a.wav", -12), (B["s04"][0], f"{FK}/elx-rubber-stamp.wav", -10),
  (C("s05") + 0.05, f"{FK}/elx-ice-clink.wav", -14),
  (gap("s05")[0], f"{FK}/elx-countdown-ticktock-b.wav", -12), (B["s06"][0], f"{FK}/elx-rubber-stamp.wav", -10),
  (C("s07") + 0.05, f"{FK}/elx-ice-clink.wav", -16),
  (gap("s07")[0], f"{FK}/elx-countdown-ticktock-a.wav", -12), (B["s08"][0], f"{FK}/elx-paper-slap.wav", -10),
  (round(w("s09", "trap", end=True) + 0.02, 3), f"{FK}/elx-ice-block-knock.wav", -2, 0.42),   # peak 1: in the breath after "trap"
  (gap("s09")[0], f"{FK}/elx-countdown-ticktock-b.wav", -15),
  (B["s10"][0], f"{FK}/elx-glass-smash.wav", -12), (B["s10"][0], f"{FK}/plate-down.wav", -4), (B["s10"][0] + 0.01, f"{FK}/elx-bottle-set.wav", -6),   # HERO (peak 2)
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(47.65 - (B["s10"][0] - M0), 3)   # t3's hit lands on the trap stamp
def pause(clue): a, b = gap(clue); return (round(a + 0.05, 3), round(b - 0.02, 3))
P1, P2, P3, P4 = pause("s03"), pause("s05"), pause("s07"), pause("s09")
MUSIC = [(M0, P1[0], -17), (P1[0], P1[1], -24), (P1[1], P2[0], -16), (P2[0], P2[1], -24),
         (P2[1], P3[0], -14), (P3[0], P3[1], -19), (P3[1], C("s09"), -14),
         (C("s09"), P4[1], -30),
         (P4[1], B["s10"][1] + 0.35, -4), (B["s10"][1] + 0.35, LOGO_T - 0.1, -15), (LOGO_T - 0.1, END, -20)]   # a low tail under the logo hold (no dead air)
XF = 0.08

# ---- kinetic captions: the clay ribbon (series house style, 002). Verbatim script text on Emma's word stamps; phrase chunks
# ≤ 24 chars on one cream ribbon; the phrase shows faded to read ahead, each word rises on its onset, the stressed word is blue.
# Hidden where display type shows the same words (13 §6).
CAP_Y, CAP_MAX = 1412, 20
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
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(max(0.0, ws[0]["s"] - 0.06), 3), "words": ws} for i, (lid, ws) in enumerate(chunks)]   # never < 0: GSAP shifts the whole timeline to fit a negative child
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
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T + 0.14, nxl), 3)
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
.tb.sour{background:#F79A3E;color:#1E273A}.tb.hb{background:#FBF1E3;color:#1E273A}.tb.sf{background:#D7372B;color:#FBF1E3}
.tb.x{background:#FBF1E3;color:#1E273A;text-decoration:line-through;text-decoration-color:#D7372B;text-decoration-thickness:6px}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:14px;perspective:900px}
.hd .tb{padding:14px 32px 14px;transform-origin:50% 0}
.tg{position:absolute;transform:translate(-50%,-50%)}
.logo{position:absolute}
.rg{position:absolute;width:230px;height:230px;transform:translate(-50%,-50%);border-radius:50%;background:#FBF1E3;box-shadow:7px 8px 0 #0B1020}
.rg svg{position:absolute;inset:0;transform:rotate(-90deg)}.rg .d{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:800 150px/1 PJS,sans-serif;color:#1E273A;opacity:0}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 24px;padding:12px 30px 12px;border-radius:18px;background:rgba(251,241,227,.95);
 box-shadow:5px 6px 0 #0B1020;transform-origin:50% 60%}
.cap .cw{font:800 60px/1.2 PJS,sans-serif;color:#1E273A;opacity:0;display:none;transform-origin:50% 80%;white-space:nowrap}
.cap .cw.hot{color:#D7372B;margin:0 10px}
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
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="rg" style="left:{l.get("x", RING_X)}px;top:{l.get("y", RING_Y)}px"><svg viewBox="0 0 230 230"><circle cx="115" cy="115" r="100" fill="none" stroke="#F79A3E" stroke-width="20" stroke-dasharray="628.3" stroke-linecap="round"/></svg>' + "".join(f'<span class="d">{d}</span>' for d in "321") + '</div></div>')
        elif k == "dim":
            parts.append(f'<div class="lay dm" id="{l["id"]}"><div style="position:absolute;left:0;right:0;top:0;height:{BAR - 140}px;background:{l["color"]};opacity:0;-webkit-mask-image:linear-gradient(#000 80%,transparent);mask-image:linear-gradient(#000 80%,transparent)"></div></div>')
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
    tl.fromTo(el.querySelector('circle'), {strokeDashoffset: 0}, {strokeDashoffset: 628.3, duration: t1 - l.t0, ease: 'none', immediateRender: false}, l.t0);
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
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>037 name the family</title>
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
    VOGAIN = {}
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": VOGAIN.get(x["id"], 0), "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t3-generator-upbeat.mp3")
    c.append({"file": mf, "t": 0.0, "from": 0.0, "dur": 0.1, "vol": -90, "bus": "music"})   # stems.py: a music bus that starts late is cut short at the end by that start (music was ending 2.36 s early); a silent anchor at 0, FIRST in the bus, keeps it full length
    for i, (a0, a1, v, *fr) in enumerate(MUSIC):
        if a0 >= UNTIL: continue
        first, last = i == 0, i == len(MUSIC) - 1 or MUSIC[i + 1][0] >= UNTIL
        s0 = a0 if first else a0 - XF / 2; s1 = min(a1, UNTIL) if last else a1 + XF / 2
        c.append({"file": mf, "t": round(s0, 3), "from": round(fr[0] + s0 - a0 if fr else MF + s0 - M0, 3), "dur": round(s1 - s0, 3), "vol": v,
                  "fade_in": 0.05 if first else XF, "fade_out": 0.04 if last else XF, "bus": "music"})
    c += [dict({"file": x[1], "t": round(x[0], 3), "vol": x[2], "bus": "sfx"}, **({"dur": x[3], "fade_out": 0.08} if len(x) > 3 else {})) for x in SFX if x[0] < UNTIL]   # a 4th field trims a long effect to its gap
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
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0", "--under", "18"])   # AAC adds ~0.6 dB over the limiter (S2)
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL), "--breaths", str(round(gap("s09")[0] + 1.67, 2))])   # designed breath before the reveal
