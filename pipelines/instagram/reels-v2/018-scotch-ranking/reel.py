#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 018 scotch-ranking (Risograph zine; engine from 021 ← 019)
in HyperFrames. Ground: warm riso paper (img/pl/paper.png = img/raw/paper.png, black bars cropped, 1080x1920). Riso bottle
cut-outs (img/el, free web UI → cutout.swift): JW = square bottle tinted teal, rivals = round bottle tinted pink (CSS filter on
the cut-out). Towers are bottles scaled to sales (px per million cases). In code (type is allowed): Bricolage 800 two-ink tags,
the counter, the dashed gap line, the riso caption ribbon. Engine INLINE. Audio: bm_george (Kokoro) + music t1 + paper/bottle
foley → cues → balance → mix (the music ride, AU7) → gates. Missing cut-outs use stand-ins (# TEMP until <name>.png lands)."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"ballantines": {"balanteens"}, "20": {"twenty"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper spells some names differently between runs
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LAST = "s06"
LOGO_T = round(B[LAST][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
BASE = 1250                      # towers stand here (caption ribbon sits below at CAP_Y)
PXM = 41.0                       # px per million nine-litre cases (20.3M → 832 px)
JX, RX = 270, 520                # JW tower / rivals tower centres
TAGX = 625                       # brand chips start here, beside the rivals' tower
TEAL = "hue-rotate(-115deg) saturate(1.25) brightness(1.05)"   # purple riso ink → teal (JW)
PINK = "hue-rotate(35deg) saturate(1.35) brightness(1.08)"     # purple riso ink → fluorescent pink (rivals)
EIGHT = w("s02", "eight"); SECOND = w("s02", "second"); OVER = w("s02", "over"); CASES = w("s02", "cases")
TWO = w("s03", "two"); BALL = w("s03", "ballantines"); NINE = w("s03", "9"); HALF = w("s03", "half")
THREE = w("s04", "three"); FOUR = w("s04", "four"); PILE = w("s04", "pile"); SHORTER = w("s04", "shorter")
FOUR5 = w("s05", "four"); PASS = w("s05", "pass")
SELL = w("s02", "sell"); TICKS = [round(SELL + i / 7, 3) for i in range(8)]   # 1→8 in one second
def ob(i, src, t0, t1, cx, h, by=BASE, cy=None, ink=None, **k):   # a cut-out sized by HEIGHT (towers are heights)
    W_, H_ = size(E + src + ".png")
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": round(h * W_ / H_, 1), "in": "pop", "noshadow": True}
    d.update({"by": by} if cy is None else {"cy": cy})
    if ink: d["imgcss"] = f"filter:{ink}"
    d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": [], "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
H = lambda m: round(m * PXM)     # tower segment height for m million cases
hJW, hBA, hCH, hBW, hDE = H(20.3), H(9.1), H(4.7), H(3.4), H(3.2)
hDEv = hDE + 75                  # Dewar's drawn taller so the pass is visible (chips keep the true numbers)
tBA = BASE - hBA; tCH = tBA - hCH; tBW = tCH - hBW; tDE = tBW - hDE   # each rival lands on the previous one's top
S3, S6 = C("s03"), C("s06")

def side(i, name, val, t0, t1, mid, size=44):   # a brand chip BESIDE its bottle (left-anchored at TAGX): name over value
    return [dict(tg(i + "n", name, t0, t1, TAGX, mid - 34, "pk", size, -1.5), al=1), dict(tg(i + "v", val, t0 + 0.06, t1, TAGX, mid + 36, "hot", size, 1.5), al=1)]
GHOST = "filter:hue-rotate(35deg) saturate(.4) brightness(1.5);opacity:.35"
LAYERS = [
  {"id": "p0", "kind": "plate", "src": P + "paper.png", "t0": 0, "t1": END, "in": "none",
   "kicks": [(C("s02"), 1.03, "50% 50%"), (S3, 1.04, "50% 40%"), (S6, 1.03, "50% 50%")]},   # paper-feed jolts on the cuts
  # s01 hook: frame 0 = tall teal bottle over a row of small pink ones, misregistered → snaps; WHY No. 1?
  tg("h1", "WHY No.&nbsp;1?", 0, C("s02"), 540, 290, "ink", 124, -2),
  ob("jw0", "bottle-square", 0, OVER + 0.2, 540, 860, ink=TEAL, **{"in": "misreg", "out": "lift",
     "moves": [(C("s02") + 0.05, 0.45, {"x": -235, "scale": 0.84})]}),
  *[ob(f"pk{i}", "bottle-round", 0, C("s02") + 0.2, x, 260, ink=PINK, **{"in": "misreg", "out": "fade"}) for i, x in enumerate((185, 320, 760, 895))],
  # s02: a row of 8 small teal bottles; on "sell every second" the counter ticks 1→8 in ONE second and each tick pops a bottle off
  {"id": "cn", "kind": "count", "t0": EIGHT - 0.05, "t1": OVER - 0.05, "x": 745, "y": 600, "size": 330, "steps": TICKS},
  tg("ps", "/ SECOND", EIGHT + 0.1, OVER - 0.05, 745, 850, "hot", 64, -2),
  *[ob(f"e{i}", "bottle-square", round(C("s02") + 0.3 + 0.03 * i, 3), round(TICKS[i] + 0.25, 3), 545 + 56 * i, 200, by=1240, ink=TEAL, **{"in": "pop", "out": "lift"}) for i in range(8)],
  # then a wall of teal bottles (TEMP until case.png lands); 20.3M CASES; #1 stamp
  *[ob(f"wl{r}{c}", "bottle-square", round(OVER - 0.02 + 0.035 * (r * 4 + c), 3), S3, 210 + 220 * c, 270, by=1230 - 290 * r, ink=TEAL, **{"in": "drop"})   # TEMP until case.png lands
    for r in range(3) for c in range(4)],
  tg("cs", "20.3M CASES", w("s02", "20") - 0.04, S3, 470, 300, "ink", 92, -1.5),
  ob("st1", "stamp", CASES - 0.04, S3, 845, 0, cy=300, **{"wd": 210, "in": "slap"}),
  tg("st1t", "#1", CASES, S3, 845, 300, "pinkink", 96, -8),
  # s03 BUT: two towers — JW 20.3 (teal) vs BALLANTINE'S 9.1 (pink); ½ stamp on "nine million"; on "half" a ghost 2nd Ballantine's
  ob("jw", "bottle-square", S3, S6, JX, hJW, ink=TEAL, **{"in": "drop", "out": "fade"}),
  tg("jwn", "JOHNNIE WALKER", S3 + 0.15, S6, JX, BASE - hJW * 0.5, "", 38, -1.5),
  tg("jwv", "20.3M", S3 + 0.25, S6, JX, BASE - hJW * 0.5 + 72, "hot", 52, 1.5),
  tg("no2", "No. 2", TWO - 0.04, BALL - 0.05, RX + 120, 1120, "ink", 110, -2),
  ob("ba", "bottle-round", BALL - 0.1, S6, RX, hBA, ink=PINK, **{"in": "drop", "out": "fade"}),
  *side("ba1", "BALLANTINE'S", "9.1M", BALL, HALF - 0.05, BASE - hBA / 2),
  ob("st2", "stamp", NINE - 0.04, C("s04"), 790, 0, cy=560, **{"wd": 240, "in": "slap"}),
  tg("st2t", "½", NINE, C("s04"), 790, 560, "pinkink", 160, -8),
  ob("gh", "bottle-round", HALF - 0.04, C("s04"), RX + 175, hBA, **{"in": "pop", "imgcss": GHOST}),   # ghost: two Ballantine's ≈ one JW
  *side("ba2", "BALLANTINE'S", "9.1M", C("s04"), S6, BASE - hBA / 2),
  # s04 THEREFORE: CHIVAS 4.7 and BLACK & WHITE 3.4 drop onto the short tower; 17.2M; then the gap between two dashed lines: −3.1M SHORT
  ob("ch", "bottle-round", THREE - 0.1, S6, RX, hCH, by=tBA, ink=PINK, **{"in": "drop", "out": "fade"}),
  *side("ch", "CHIVAS", "4.7M", THREE, S6, tBA - hCH / 2),
  ob("bw", "bottle-round", FOUR - 0.1, S6, RX, hBW, by=tCH, ink=PINK, **{"in": "drop", "out": "fade"}),
  *side("bw", "BLACK &amp; WHITE", "3.4M", FOUR, S6, tCH - hBW / 2),
  dict(tg("sum", "= 17.2M", PILE - 0.04, SHORTER - 0.12, TAGX, BASE - 50, "hot", 56, -2), al=1),
  {"id": "gap", "kind": "line", "t0": SHORTER - 0.08, "t1": S6, "x0": JX - 120, "x1": 940, "y": BASE - hJW, "flash": PASS - 0.02},
  {"id": "gap2", "kind": "line", "t0": SHORTER - 0.02, "t1": FOUR5 - 0.1, "x0": RX - 110, "x1": 940, "y": tBW},
  tg("gpt", "−3.1M SHORT", SHORTER, C("s05"), 735, (BASE - hJW + tBW) / 2, "pk", 60, -1.5),
  # s05 reveal: DEWAR'S drops (drawn taller than scale so the pass reads; its chip carries the true 3.2M) and the pile rises past JW's cap line
  ob("de", "bottle-round", FOUR5 - 0.1, S6, RX, hDEv, by=tBW, ink=PINK, **{"in": "drop", "out": "fade"}),
  *side("de", "DEWAR'S", "3.2M", FOUR5, S6, tBW - hDEv / 2 + 20),
  tg("res", "20.4 &gt; 20.3", PASS - 0.04, S6, 540, 262, "hot", 74, -2),
  # s06 button: YOUR SCOTCH IN THE TOP 10? + the top-10 list in two inks; the frame-0 teal bottle echoes; logo
  tg("yr", "YOUR SCOTCH IN THE TOP TEN?", w("s06", "your") - 0.04, END, 540, 285, "ink", 70, -1.5),
  {"id": "ls", "kind": "list", "t0": S6 + 0.05, "t1": END, "x": 100, "y": 380, "gap": 112, "stagger": 0.055, "fs": 58,
   "items": ["JOHNNIE WALKER 20.3", "BALLANTINE'S 9.1", "CHIVAS REGAL 4.7", "BLACK &amp; WHITE 3.4", "DEWAR'S 3.2",
             "WILLIAM LAWSON'S 3.2", "BUCHANAN'S 2.3", "LABEL 5 2.3", "J&amp;B 2.2", "SIR EDWARD'S 2.1"]},
  ob("jw6", "bottle-square", S6 + 0.1, END, 860, 420, by=1180, ink=TEAL, **{"in": "rise"}),
  # cameras: one move per beat onto what is named (P1 picture change; one focal element per beat); ids filled below
  cam("cam1", 0, C("s02"), [(0.05, 1.9, 1.08, 540, BASE)]),
  cam("cam2", C("s02"), S3, [(EIGHT - 0.1, 0.5, 1.1, 640, 1000), (SELL - 0.05, 0.35, 1.2, 760, 1100), (TICKS[-1] + 0.1, 0.4, 1.0, 540, 1100), (OVER - 0.06, 0.05, 1.3, 540, 1230), (OVER + 0.05, 1.2, 1.0, 540, 1230), (CASES - 0.05, 0.3, 1.1, 760, 1230), (CASES + 0.6, 0.5, 1.0, 540, 1230)]),
  cam("cam3", S3, C("s04"), [(BALL - 0.2, 0.45, 1.16, 760, 1000), (NINE + 0.4, 0.45, 1.16, JX + 30, 1000), (HALF - 0.1, 0.4, 1.0, 540, 1000)]),
  cam("cam4", C("s04"), C("s05"), [(THREE - 0.15, 0.45, 1.16, 760, 1000), (PILE - 0.25, 0.45, 1.16, JX + 30, 1000), (SHORTER - 0.15, 0.45, 1.0, 540, 1000)]),
  cam("cam5", C("s05"), S6, [(C("s05") + 0.1, 0.45, 1.16, 760, 1000), (FOUR5 + 0.35, 0.45, 1.0, 540, 1000), (PASS - 0.04, 0.12, 1.05, 540, BASE), (PASS + 0.12, 0.6, 1.0, 540, BASE)]),
  cam("cam6", S6, END, [(S6 + 0.2, 2.2, 1.03, 540, 900)]),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T, "t1": END, "cx": 860, "cy": 1310, "wd": 150}

]
for l in LAYERS:   # the pass is the single focal element: every brand chip dims while 20.4 > 20.3 lands
    if l["kind"] == "tab" and re.match(r"(ba2|ch|bw|de)[nv]$|jw[nv]$", l["id"]): l["dimAt"] = round(PASS - 0.04, 3)
for c in LAYERS:   # each camera moves every picture layer alive in its window (tags stay glued to their bottles)
    if c["kind"] == "cam":
        c["ids"] = [l["id"] for l in LAYERS if l["kind"] in ("plate", "obj", "tab", "count", "line", "list") and l["t0"] < c["t1"] and l["t1"] > c["t0"]]

SFX = [
  (0.02, f"{FK}/elx-paper-slap.wav", -18),                                # frame 0: the paper feed jolt (riso drum thunk)
  (0.05, f"{FK}/elx-bottle-set.wav", -16),                                # + the bottle lands (hook spike)
  (EIGHT - 0.05, f"{FK}/elx-paper-tap.wav", -20),                         # the counter starts
  (OVER - 0.04, f"{FK}/plate-down.wav", -20),                             # the wall stacks up (texture)
  (CASES - 0.05, f"{FK}/elx-rubber-stamp.wav", -16),                      # #1 stamp
  (S3, f"{FK}/elx-page-flip.wav", -18),                                   # hard paper-feed cut
  (BALL - 0.06, f"{FK}/elx-bottle-set.wav", -16),                         # Ballantine's lands
  (HALF - 0.05, f"{FK}/elx-rubber-stamp.wav", -13),                       # peak 1: ½ stamp (accent)
  (THREE - 0.06, f"{FK}/glass-clink.wav", -19),                           # bottle-on-bottle clinks
  (FOUR - 0.06, f"{FK}/elx-glass-clink.wav", -19),
  (SHORTER - 0.08, f"{FK}/elx-pen-scratch.wav", -22),                     # the gap line draws
  (FOUR5 - 0.06, f"{FK}/elx-ice-block-knock.wav", -18),                   # Dewar's lands
  (PASS - 0.05, f"{FK}/plate-down.wav", -11),                             # hero: heavy glass clunk…
  (PASS - 0.03, f"{FK}/elx-paper-slap.wav", -15),                         # …+ paper slap
  (S6 + 0.05, f"{FK}/printer.wav", -24),                                  # the list prints
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
MUSICF = "music/t1-explainer-warm.mp3"
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(32.89 - (PASS - M0), 3)              # t1's strongest hit (32.89 s) lands on "pass"
MUSIC = [(M0, S3, -19),                                                                      # ENTERS after "Scotch" → BED
         (S3, C("s04"), -15),                                                                # LIFT through the BUT (peak 1)
         (C("s04"), B["s04"][1] + 0.1, -22),                                                 # THIN under the stacking
         (B["s04"][1] + 0.1, C("s05") + 0.2, -8),                                            # swell in the gap before the reveal
         (C("s05") + 0.2, B["s05"][1] + 0.1, -12), (B["s05"][1] + 0.1, LOGO_T, -4)]         # FULL; hard out on the logo
XF = 0.08

XF = 0.08

# ---- kinetic captions: the white ribbon (Isometric diorama, as 010). Verbatim script text on the narrator's word stamps;
# phrase chunks ≤ 24 chars; the phrase shows faded to read ahead, each word rises on its onset, the stressed word is red.
# Hidden while display type on screen shows the same content words (13 §6).
CAP_Y, CAP_MAX = 1340, 24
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
    NUM = {"2": "two", "1": "one", "3": "three", "10": "ten"}   # display numbers/units read as the spoken words
    def dwords(t): return set(re.findall(r"[a-z0-9'-]+", " ".join(NUM.get(x, x) for x in t.lower().split())))
    heads = [(l["t0"], l["t1"], dwords(" ".join(r[0] for r in l["rows"]))) for l in LAYERS if l["kind"] == "head"]
    heads += [(l["t0"], l["t1"], dwords(l["text"])) for l in LAYERS if l["kind"] == "tab"]
    heads += [(l["t0"], l["t1"], dwords(re.sub(r"<[^>]+>", "", l["html"]))) for l in LAYERS if l["kind"] == "tent"]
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
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T + 0.14, nxl), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()


# Riso inks: teal #0f9a9e, fluorescent pink #ff4f8b, overprint purple #4b2a6b, paper #f4ecdb. Type: Bricolage 800 stretch 78 %
# uppercase, two-ink wrap (one ink + a misregistered second ink as an offset shadow); tags single-ink.
CSS = """@font-face{font-family:Brico;src:url(assets/BricolageGrotesque.woff2) format('woff2');font-weight:200 800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#f4ecdb;perspective:1400px}
.lay{position:absolute;inset:0;visibility:hidden}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}.lay.top{z-index:5}.lay.dm{z-index:2}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.wash{position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 45%,rgba(255,250,238,.0) 0%,rgba(120,90,60,.10) 100%)}
.ow{position:absolute}.sh{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%}
.tb{display:inline-block;font:800 46px/1 Brico,sans-serif;font-stretch:78%;letter-spacing:0;text-transform:uppercase;color:#f4ecdb;background:#0f9a9e;padding:12px 20px 10px;white-space:nowrap;mix-blend-mode:multiply}
.tb.pk{background:#ff4f8b}
.tb.hot{background:#4b2a6b;color:#f4ecdb}
.tb.ink{background:none;color:#0f9a9e;padding:0;text-shadow:5px 4px 0 rgba(255,79,139,.9);mix-blend-mode:multiply}
.tb.pinkink{background:none;color:#ff4f8b;padding:0;mix-blend-mode:multiply}
.tg{position:absolute;transform:translate(-50%,-50%)}.tg.l{transform:translate(0,-50%)}
.cnt{position:absolute;transform:translate(-50%,-50%)}.cnt span{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);opacity:0;font:800 330px/1 Brico,sans-serif;font-stretch:78%;color:#0f9a9e;text-shadow:9px 7px 0 rgba(255,79,139,.9);mix-blend-mode:multiply}
.gl{position:absolute;height:0;border-top:7px dashed #4b2a6b;transform-origin:0 50%}
.ml{position:absolute}.rw{display:flex;align-items:center;gap:18px;height:84px}
.nm{font:800 60px/1 Brico,sans-serif;font-stretch:78%;color:#ff4f8b;width:70px;text-align:right;mix-blend-mode:multiply}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 22px;padding:14px 34px 18px;background:#fbf5e8;box-shadow:6px 5px 0 rgba(15,154,158,.85);transform-origin:50% 60%}
.cap .cw{font:800 64px/1.1 Brico,sans-serif;font-stretch:80%;text-transform:uppercase;color:#2b2140;opacity:0;display:inline-block;transform-origin:50% 80%;white-space:nowrap}
.cap .cw.hot{color:#ff4f8b}
#grain{position:absolute;inset:-50%;opacity:.07;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none;z-index:7}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 65%,rgba(60,40,20,.12));pointer-events:none;z-index:4}"""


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
                st = f"left:{-x0 * k:.0f}px;top:{-y0 * k:.0f}px;width:{W * k:.0f}px;height:{H * k:.0f}px"
            else: st = f'top:{l.get("dy", 0)}px;height:{1920 - min(0, l.get("dy", 0))}px'
            parts.append(f'<div class="lay pl" id="{l["id"]}"><div class="pw"><img class="pb" src="{src}" style="{st}"><div class="wash"></div></div></div>')
        elif k == "obj":
            x, y, wd, ht = obj_box(l)
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px;transform-origin:50% 90%;rotate:{l.get("rot", 0)}deg">{'<div class="sh"></div>' if "by" in l and l["src"] != E + "ledge.png" and not l.get("noshadow") else ""}<img class="ob" src="assets/{os.path.basename(l["src"])}" style="{l.get('imgcss', '')}">{tint(l)}</div></div></div>')
        elif k == "head":
            rows = "".join(tab(t, c, s, r) for t, c, s, r in l["rows"])
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="hd" style="left:{l["x"]}px;top:{l["y"]}px">{rows}</div></div>')
        elif k == "tent":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="tn" style="left:{l["x"]}px;top:{l["y"]}px"><div class="face" style="font-size:{l["size"]}px">{l["html"]}</div></div></div>')
        elif k == "tab":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="tg{' l' if l.get('al') else ''}" style="left:{l["x"]}px;top:{l["y"]}px">{tab(l["text"], l.get("cls", ""), l.get("size", 46), l.get("rot", 0))}</div></div>')
        elif k == "list":
            rows = "".join(f'<div class="rw" style="margin-bottom:{l["gap"] - 84}px"><span class="nm">{i + 1}</span>{tab(m, 'pk' if i else '', l.get('fs', 46), (-1) ** i * 1.2)}</div>' for i, m in enumerate(l["items"]))
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="ml" style="left:{l["x"]}px;top:{l["y"]}px">{rows}</div></div>')
        elif k == "count":
            digits = "".join(f'<span>{i + 1}</span>' for i in range(len(l["steps"])))
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="cnt" style="left:{l["x"]}px;top:{l["y"]}px">{digits}</div></div>')
        elif k == "line":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="gl" style="left:{l["x0"]}px;top:{l["y"]}px;width:{l["x1"] - l["x0"]}px"></div></div>')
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
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids", "op", "fi", "fo", "shrink", "steps", "flash", "dimAt")} for l in LAYERS if l["t0"] < UNTIL])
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
    if (l.in === 'misreg') { tl.fromTo(im, {x: -16, y: 10}, {x: 0, y: 0, duration: 0.24, ease: 'steps(3)', immediateRender: false}, l.t0);   // riso misregistration snaps into register
      tl.fromTo(im, {scale: 1.06}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, l.t0); }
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
    if (l.t0 === 0) tl.fromTo(t, {scale: 1.04}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0);
    else { tl.set(t, {rotationX: 88, opacity: 0}, l.t0); tl.to(t, {rotationX: 0, opacity: 1, duration: 0.36, ease: 'back.out(1.8)'}, l.t0); }
    if (l.shrink) tl.to(t, {scale: 0.62, duration: 0.4, ease: 'back.out(2)'}, l.shrink);
    if (t1 < END) tl.to(t, {rotationX: -70, opacity: 0, duration: 0.16, ease: 'power2.in'}, t1 - 0.16);
  }
  if (l.kind === 'tab') {
    if (l.t0 === 0) tl.fromTo(el.querySelector('.tb'), {scale: 1.12}, {scale: 1, duration: 0.3, ease: 'back.out(2.4)', immediateRender: false}, 0);   // frame 0 is never blank: visible at once, a pulse only
    else { const tb = el.querySelector('.tb'); tl.fromTo(tb, {scaleX: 0.5, scaleY: 0.7}, {scaleX: 1, scaleY: 1, duration: 0.26, ease: 'back.out(2.4)', immediateRender: false}, l.t0);
      tl.fromTo(tb, {opacity: 0}, {opacity: 1, duration: 0.06, immediateRender: false}, l.t0); }   // readable within 2 frames
    if (l.dimAt) tl.to(el, {opacity: 0.45, duration: 0.15, ease: 'power2.out'}, l.dimAt);
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'count') { const ds = el.querySelectorAll('.cnt span');   // the counter ticks 1 → N
    l.steps.forEach((t, i) => { tl.set(ds[i], {opacity: 1}, t); if (i) tl.set(ds[i - 1], {opacity: 0}, t);
      tl.fromTo(ds[i], {scale: 1.25}, {scale: 1, duration: 0.18, ease: 'back.out(2.5)', immediateRender: false}, t); }); }
  if (l.kind === 'line') { const g = el.querySelector('.gl'); tl.fromTo(g, {scaleX: 0}, {scaleX: 1, duration: 0.4, ease: 'power2.out', immediateRender: false}, l.t0);
    if (l.flash) { tl.to(g, {borderTopColor: '#ff4f8b', scaleY: 2.4, duration: 0.08, ease: 'power2.out'}, l.flash); tl.to(g, {scaleY: 1, duration: 0.4, ease: 'back.out(2)'}, l.flash + 0.08);
      tl.fromTo(el, {opacity: 1}, {opacity: 0.35, duration: 0.06, yoyo: true, repeat: 3, immediateRender: false}, l.flash); } }
  if (l.kind === 'list') {
    el.querySelectorAll('.rw').forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0);
      tl.fromTo(x, {opacity: 0, rotationX: -85}, {opacity: 1, rotationX: 0, duration: 0.3, ease: 'back.out(1.8)', immediateRender: false}, l.t0 + i * l.stagger); });
  }
  if (l.kind === 'cam') { const els = l.ids.map(i => document.getElementById(i)).filter(Boolean);   // zoom s about (px, py): scale from the centre + the matching shift
    l.moves.forEach(([t, d, s, px, py]) => tl.to(els, {scale: s, x: (1 - s) * (px - 540), y: (1 - s) * (py - 960), transformOrigin: '50%% 50%%', duration: d, ease: 'power2.inOut'}, t)); }
  if (l.kind === 'label') tl.fromTo(el.firstElementChild, {opacity: 0, scale: 1.3}, {opacity: 1, scale: 1, duration: 0.25, ease: 'back.out(2)', immediateRender: false}, l.t0);
  if (l.kind === 'dim') { const d = el.firstElementChild; tl.fromTo(d, {opacity: 0}, {opacity: l.op, duration: l.fi, immediateRender: false}, l.t0); if (t1 < END) tl.to(d, {opacity: 0, duration: l.fo}, t1 - l.fo); }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const [ci, c] of CAPS.entries()) {   // never an empty ribbon: every word shows at 30 %% from the pill's first frame; back-to-back chunks swap with no squash-out
  const nx = CAPS[ci + 1];   // the riso ribbon: squash in, words rise on their stamps, active word blue, squash out
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {scaleX: 0.55, scaleY: 0.7, opacity: 0}, {scaleX: 1, scaleY: 1, opacity: 1, duration: 0.22, ease: 'back.out(2.2)', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => { const x = ws[i];
    if (w.s - 0.04 > c.t0) tl.set(x, {opacity: 0.3}, c.t0);
    tl.fromTo(x, {opacity: 0.3, y: 10}, {opacity: 1, y: 0, duration: 0.16, ease: 'power3.out', immediateRender: false}, Math.max(c.t0, w.s - 0.04));
    if (!w.hot) { tl.fromTo(x, {color: '#ff4f8b', scaleY: 0.86, scaleX: 1.08}, {color: '#ff4f8b', scaleY: 1, scaleX: 1, duration: 0.14, ease: 'back.out(3)', immediateRender: false}, w.s);
      tl.to(x, {color: '#2b2140', duration: 0.12}, Math.max(w.s + 0.15, w.e)); }
    else tl.fromTo(x, {scale: 1.25}, {scale: 1.08, duration: 0.22, ease: 'back.out(2.6)', immediateRender: false}, w.s); });
  if (c.t1 < END && !(nx && nx.t0 - c.t1 < 0.1)) tl.to(rb, {scaleX: 0.85, scaleY: 0.6, opacity: 0, duration: 0.12, ease: 'power2.in'}, c.t1 - 0.12);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{' hot' if x['hot'] else ''}">{x['w']}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>018 scotch ranking</title>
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
    VOGAIN = {"s05": 2.0}   # the reveal is the narrator's strongest line (AU4)
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": VOGAIN.get(x["id"], 0), "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, MUSICF)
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
    if "--remix" not in sys.argv:   # --remix: reuse out/video.mp4 (audio-only changes)
        run(["npx", "-y", "hyperframes@0.8.106", "render", "comp", "-f", "30", "-q", "delivery", "--workers", "3", "-o", os.path.join(out, "video.mp4")], cwd=HERE)
        v = os.path.join(out, "video.mp4"); mb = os.path.getsize(v) * 8 / 1e6 / UNTIL
        if mb > 23:   # riso grain/halftone blows the bitrate: cap (14 §5)
            run(["ffmpeg", "-y", "-v", "error", "-i", v, "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "16", "-maxrate", "20M", "-bufsize", "40M",
                 "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", "-an", v + ".cap.mp4"]); os.replace(v + ".cap.mp4", v)
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", HERE, "--duration", str(UNTIL), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.move(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    cj = json.load(open(os.path.join(out, "cues.json")))   # the sonic logo is a designed hard end: exempt from the balancer's trims
    for c in cj:
        if c["file"].endswith("logo-a-clink.wav"): c["vol"] = -4
    json.dump(cj, open(os.path.join(out, "cues.json"), "w"), indent=1)
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0"])   # AAC adds ~0.6 dB over the limiter (S2)
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
