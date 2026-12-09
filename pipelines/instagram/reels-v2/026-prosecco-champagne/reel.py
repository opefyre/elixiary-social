#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 026 prosecco-champagne (Soft 3D clay, What's the difference? No. 3;
series look of 002/008; engine from 021) in HyperFrames. Plate: the empty clay pedestal set (img/pl/set.png from img/raw/set.png);
clay cut-outs (img/el, paid Seedream stills → cutout.swift). In code (type is allowed): Fredoka cream pill tags, the clay-ribbon
caption rail (captions spell "Aperol"; the VO uses phonetic markup). Engine INLINE. Audio: af_bella (Kokoro) + music t1 + glass/clay
foley → cues → balance → mix (the music ride, AU7) → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
KEN = os.path.expanduser("~/.claude/skills/brag/assets/sfx/impact")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"aperol": {"apparel"}, "year": {"year"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper spells some names differently between runs ("Aperol" → "apparel")
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LOGO_T = round(B["s08"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
FLOOR = 1350                     # props stand on the clay pedestal here (the caption ribbon sits below at CAP_Y)
APEROL1 = w("s01", "aperol"); CHAMP1 = w("s01", "champagne")
BUBBLES2 = w("s02", "bubbles")
FRENCH = w("s03", "french"); BUBBLES3 = w("s03", "bubbles"); BOTTLE = w("s03", "bottle"); YEAST = w("s03", "yeast"); YEAR = w("s03", "year")
BREAD = w("s04", "bread"); TOAST = w("s04", "toast")
ITALIAN = w("s05", "italian"); BUBBLES5 = w("s05", "bubbles"); STEEL = w("s05", "steel"); TANK = w("s05", "tank"); FAST = w("s05", "fast")
FRESH = w("s06", "fresh"); PEAR = w("s06", "pear"); APPLE = w("s06", "apple")
APEROL7 = w("s07", "aperol"); SPRITZ7 = w("s07", "spritz"); THREE = w("s07", "three"); PROSECCO7 = w("s07", "prosecco")
SAVE = w("s08", "save"); TOAST8 = w("s08", "toast")
LOGO_V = LOGO_T                  # the logo tail holds ~1.0 s (review 2026-11-09)
def hd(lid, rows, t0, t1, x=90, y=240, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "pop", "noshadow": True}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}

LAYERS = [
  {"id": "p1", "kind": "plate", "src": P + "set.png", "t0": 0, "t1": END, "in": "none"},   # the clay pedestal: top surface y ~1240-1500
  # s01 hook: frame 0 — the Spritz centre-left, a Champagne bottle popping toward it (cork foam), pills APEROL SPRITZ / NEVER CHAMPAGNE
  ob("sp1", "spritz", 0, C("s02"), 390, 430, by=FLOOR, **{"in": "none", "kicks": [(APEROL1 - 0.04, 1.06, "50% 100%")]}),
  ob("cp1", "champ-pop", 0, C("s02"), 800, 420, cy=930, **{"in": "none", "moves": [(0.05, 0.5, {"rotation": -12, "x": -40}), (CHAMP1 - 0.06, 0.18, {"rotation": -22, "x": -90}), (CHAMP1 + 0.14, 0.4, {"rotation": -14, "x": -60})]}),
  hd("h1", [("APEROL SPRITZ", "", 84, 0), ("NEVER CHAMPAGNE", "hot", 82, 0)], 0, C("s02"), x=90, y=235),
  cam("cam1", 0, C("s02"), ["p1", "sp1", "cp1"], [(0.1, 2.0, 1.07, 540, 1200), (CHAMP1 - 0.06, 0.25, 1.16, 640, 1050)]),
  # s02: the two-shot — Champagne left, Prosecco right; push in on "bubbles"
  ob("ch2", "champ", C("s02"), C("s03"), 310, 300, by=FLOOR, imgcss="filter:brightness(.82) saturate(1.25) drop-shadow(0 10px 8px rgba(90,40,30,.22)) drop-shadow(10px 28px 30px rgba(90,40,30,.20))", **{"in": "slide"}),   # Champagne: bigger, darker
  ob("pr2", "prosecco", round(C("s02") + 0.12, 3), C("s03"), 770, 220, by=FLOOR, imgcss="filter:brightness(1.12) saturate(.7) drop-shadow(0 10px 8px rgba(90,40,30,.22)) drop-shadow(10px 28px 30px rgba(90,40,30,.20))", **{"in": "slide"}),   # Prosecco: paler, smaller
  tg("t2a", "CHAMPAGNE", C("s02") + 0.05, C("s03"), 310, 420, "hot", 76, -2),
  tg("t2b", "PROSECCO", C("s02") + 0.17, C("s03"), 770, 560, "", 76, 2),
  cam("cam2", C("s02"), C("s03"), ["p1", "ch2", "pr2"], [(BUBBLES2 - 0.08, 0.4, 1.28, 540, 1000)]),
  # s03 THEREFORE 1: the Champagne cut-away (bubbles + yeast inside); FRANCE · IN THE BOTTLE · 15 MONTHS ON YEAST
  ob("cc3", "champ-cut", C("s03"), C("s04"), 540, 330, by=FLOOR, **{"in": "settle", "kicks": [(YEAST - 0.04, 1.04, "50% 100%")]}),
  tg("t3a", "FRANCE", FRENCH - 0.04, YEAST - 0.06, 540, 300, "", 66, -2),
  tg("t3b", "IN THE BOTTLE", BOTTLE - 0.04, YEAST - 0.06, 540, 400, "hot", 62, -2),
  tg("t3c", "15 MONTHS ON YEAST", YEAST - 0.04, C("s04"), 540, 245, "hot", 62, -1.5),   # clear of the bottle (top ~305 at the push)
  tg("t3d", "YEAST", YEAST - 0.04, C("s04"), 845, 1215, "", 60, 3),          # points at the settled layer in the base,
  cam("cam3", C("s03"), C("s04"), ["p1", "cc3"], [(C("s03") + 0.1, 1.2, 1.08, 540, 1000), (BUBBLES3 - 0.08, 0.35, 1.25, 540, 900), (BOTTLE - 0.08, 0.35, 1.0, 540, 960), (YEAST - 0.1, 0.4, 1.15, 540, 1350)]),
  # s04 result: bread + toast pop beside the bottle
  ob("ch4", "champ", C("s04"), C("s05"), 250, 210, by=FLOOR, **{"in": "settle"}),
  ob("br4", "bread", round(C("s04") + 0.35, 3), C("s05"), 660, 420, by=1290, **{"in": "pop"}),
  ob("to4", "toast", TOAST - 0.06, C("s05"), 760, 330, by=FLOOR + 10, **{"in": "drop"}),
  tg("t4", "BREAD + TOAST", round(C("s04") + 0.45, 3), C("s05"), 540, 520, "", 66, -2),
  cam("cam4", C("s04"), C("s05"), ["p1", "ch4", "br4", "to4"], [(C("s04") + 0.05, 0.3, 1.12, 560, 1150), (BREAD - 0.08, 0.35, 1.0, 540, 960), (TOAST - 0.04, 0.3, 1.15, 700, 1200)]),
  # s05 BUT (peak 1): whip to Italy — the Prosecco bottle, then the big steel tank lands on "steel"
  ob("pr5", "prosecco", C("s05"), STEEL - 0.1, 540, 300, by=FLOOR, **{"in": "pop"}),   # solid at once; hard cut to the tank
  tg("t5a", "ITALY", ITALIAN - 0.04, C("s06"), 540, 330, "", 66, 2),
  ob("tk5", "tank", STEEL - 0.1, C("s06"), 540, 760, by=FLOOR, **{"in": "drop", "kicks": [(TANK - 0.02, 1.05, "50% 100%")]}),
  tg("t5b", "IN A TANK", TANK - 0.04, C("s06"), 540, 470, "hot", 72, -2),
  tg("t5c", "FAST", FAST - 0.04, C("s06"), 820, 600, "hot", 60, 4),
  cam("cam5", C("s05"), C("s06"), ["p1", "pr5", "tk5"], [(C("s05") + 0.05, 0.3, 1.1, 540, 1100), (BUBBLES5 - 0.08, 0.35, 1.2, 540, 1150), (STEEL - 0.12, 0.3, 1.0, 540, 960)]),
  # s06 result: pear + green apple bounce in beside the Prosecco bottle (the apple sits BEHIND the pear: each cut-out carries a sliver of the other)
  ob("pr6", "prosecco", C("s06"), C("s07"), 250, 230, by=FLOOR, **{"in": "settle"}),
  ob("ap6", "apple", APPLE - 0.06, C("s07"), 840, 330, by=FLOOR, **{"in": "drop"}),
  ob("pe6", "pear", PEAR - 0.06, C("s07"), 640, 300, by=FLOOR, **{"in": "pop"}),
  tg("t6", "FRESH", FRESH - 0.04, C("s07"), 540, 400, "hot", 76, -2),
  tg("t6b", "PEAR + APPLE", PEAR - 0.04, C("s07"), 700, 760, "", 56, 2),
  cam("cam6", C("s06"), C("s07"), ["p1", "pr6", "ap6", "pe6"], [(C("s06") + 0.05, 0.4, 1.15, 300, 1150), (PEAR - 0.1, 0.35, 1.0, 540, 960)]),
  # s07 reveal: Prosecco pours into the Spritz (echo of frame 0); 3 PROSECCO · 2 APEROL · 1 SODA
  ob("se7", "spritz-empty", C("s07"), C("s08"), 540, 440, by=FLOOR, **{"in": "settle"}),
  ob("sf7", "spritz", SPRITZ7 - 0.1, C("s08"), 540, 440 * 990 / 1022, by=FLOOR, **{"in": "fill"}),   # the drink fills the glass from the bottom
  ob("po7", "pour", C("s07") + 0.15, THREE - 0.15, 760, 600, cy=560, **{"in": "pop", "out": "lift", "rot": -8}),
  hd("h7", [("3  PROSECCO", "hot", 70, -1), ("2  APEROL", "", 60, 1), ("1  SODA", "", 60, -1)], THREE - 0.04, C("s08"), x=100, y=235, stagger=0.18),
  cam("cam7", C("s07"), C("s08"), ["p1", "se7", "sf7", "po7"], [(C("s07") + 0.1, 0.5, 1.12, 640, 1000), (SPRITZ7 - 0.1, 0.5, 1.0, 540, 960), (THREE - 0.1, 0.4, 1.12, 540, 1250)]),
  # s08 button: two flutes clink above the Spritz; logo
  ob("sp8", "spritz", C("s08"), END, 540, 280, by=1320, **{"in": "none"}),   # the Spritz steps back under the toast
  ob("fl8", "flutes", C("s08"), END, 540, 400, cy=600, **{"in": "drop", "kicks": [(TOAST8 - 0.04, 1.08, "50% 50%")]}),
  tg("t8", "SAVE CHAMPAGNE", TOAST8 - 0.3, END, 540, 240, "hot", 72, -1.5),
  tg("t8b", "FOR THE TOAST", TOAST8 - 0.18, END, 540, 340, "hot", 72, 1.5),
  cam("cam8", C("s08"), END, ["p1", "sp8", "fl8"], [(C("s08") + 0.05, 0.05, 1.12, 540, 900), (C("s08") + 0.1, 1.4, 1.0, 540, 960)]),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_V, "t1": END, "cx": 540, "cy": 1420, "wd": 170}
]

SFX = [
  (0.04, f"{FK}/elx-cork-pop-confetti.wav", -14),                         # hook spike: the cork pops toward the Spritz
  (APEROL1 - 0.04, f"{KEN}/impactGlass_light_002.ogg", -18),              # the Spritz kicks
  (C("s02") + 0.05, f"{FK}/elx-bottle-set.wav", -18), (C("s02") + 0.17, f"{FK}/elx-bottle-set.wav", -20),   # the two bottles slide in
  (BUBBLES2 - 0.06, f"{FK}/elx-soda-fizz.wav", -24),                      # fizz texture
  (C("s03") + 0.05, f"{KEN}/impactSoft_medium_001.ogg", -18),             # the cut-away settles
  (BOTTLE - 0.06, f"{KEN}/impactGlass_light_001.ogg", -16),               # bottle clink on "bottle"
  (TOAST - 0.06, f"{FK}/elx-crunch.wav", -20),                            # toast crunch
  (C("s05") + 0.02, f"{KEN}/impactSoft_heavy_000.ogg", -16),              # the whip lands
  (STEEL - 0.1, f"{KEN}/impactMetal_heavy_000.ogg", -13),                  # peak 1: the steel tank thunks down
  (TANK + 0.1, f"{FK}/elx-foam-burst.wav", -20),                          # fizz rush
  (PEAR - 0.06, f"{KEN}/impactSoft_medium_002.ogg", -18), (APPLE - 0.06, f"{KEN}/impactSoft_medium_003.ogg", -18),   # clay bounces
  (C("s07") + 0.2, f"{FK}/elx-pour-splash.wav", -12),                     # hero: the pour
  (SPRITZ7 - 0.06, f"{FK}/elx-ice-clink.wav", -12),                       # ice crackle as it fills
  (round(B["s07"][1] + 0.04, 3), f"{FK}/elx-soda-fizz.wav", -18),        # the Spritz fizzes in the gap before the button (no dead air)
  (C("s08") + 0.3, f"{KEN}/impactGlass_light_003.ogg", -18),              # the flutes land
  (TOAST8 - 0.04, f"{FK}/glass-clink.wav", -14),                          # the clink
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(32.89 - (THREE - M0), 3)              # t1's strongest hit lands on the reveal ("three parts Prosecco")
MUSIC = [(M0, C("s03"), -19), (C("s03"), C("s04"), -18), (C("s04"), C("s05"), -19),          # ENTERS → BED (thin under the dense s03)
         (C("s05"), B["s05"][1] + 0.1, -14),                                                 # LIFT on the turn (peak 1)
         (B["s05"][1] + 0.1, B["s06"][1] + 0.05, -17), (B["s06"][1] + 0.05, C("s07") + 0.08, -24),   # LIFT → THIN, a dip before the payoff
         (C("s07") + 0.08, LOGO_T, -3)]                                                      # the swell lands on the reveal (FULL); hard out on the logo
XF = 0.08

# ---- kinetic captions: the white ribbon (Isometric diorama, as 010). Verbatim script text on the narrator's word stamps;
# phrase chunks ≤ 24 chars; the phrase shows faded to read ahead, each word rises on its onset, the stressed word is red.
# Hidden while display type on screen shows the same content words (13 §6).
CAP_Y, CAP_MAX = 1372, 18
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
            elif (lid, norm(wd["w"])) in {("s03", "rests")}: phrases.append(cur); cur = []   # "on the yeast" reads in full before the yeast beat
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
    heads += [(l["t0"], l["t1"], dwords(l["text"])) for l in LAYERS if l["kind"] == "tab" and l.get("size", 46) >= 58 and l["id"] != "t3c"]   # the yeast line stays on the rail (review 2026-11-09)   # only big headline type hides a chunk (not labels)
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
.tb.hot{background:#3E5C8A;color:#FFF4EA}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:14px;perspective:900px}
.hd .tb{padding:14px 34px 12px;transform-origin:50% 0}
.tg{position:absolute;transform:translate(-50%,-50%)}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 26px;padding:14px 38px 12px;border-radius:56px;background:rgba(255,244,234,.94);
 box-shadow:0 6px 0 rgba(58,42,38,.14),0 14px 34px rgba(58,42,38,.22);transform-origin:50% 60%}
.cap .cw{font:600 80px/1.15 Fredoka,sans-serif;color:#3A2A26;opacity:0;display:inline-block;transform-origin:50% 80%;white-space:nowrap}
.cap .cw.hot{color:#3E5C8A}
#grain{position:absolute;inset:-50%;opacity:.05;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none;z-index:7}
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
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids", "op", "fi", "fo", "shrink", "snap")} for l in LAYERS if l["t0"] < UNTIL])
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
    if (!w.hot) { tl.fromTo(x, {color: '#3E5C8A', scaleY: 0.86, scaleX: 1.08}, {color: '#3E5C8A', scaleY: 1, scaleX: 1, duration: 0.14, ease: 'back.out(3)', immediateRender: false}, w.s);
      tl.to(x, {color: '#3A2A26', duration: 0.12}, Math.max(w.s + 0.15, w.e)); }
    else tl.fromTo(x, {scale: 1.25}, {scale: 1.08, duration: 0.22, ease: 'back.out(2.6)', immediateRender: false}, w.s); });
  if (c.t1 < END) tl.to(rb, {scaleX: 0.85, scaleY: 0.6, opacity: 0, duration: 0.12, ease: 'power2.in'}, c.t1 - 0.12);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{' hot' if x['hot'] else ''}">{x['w']}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>026 prosecco champagne</title>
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
    VOGAIN = {"s07": 3.5, "s03": -1.0, "s05": -2.0}   # the reveal is the strongest line (AU4); the dense s03 sits back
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
