#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 036 glassware (Risograph zine, three inks red/orange/blue; engine from 029)
in HyperFrames. Ground: off-white riso paper plate; riso cut-outs (img/el, PAID Seedream → cutout.swift). In code (type is allowed):
Bricolage 800 single-ink tags, ✕/✓ ticks, a leader line, the riso caption ribbon. Engine INLINE.
Audio: bm_george (Kokoro) + music t1 + glass/paper/ice foley → cues → balance → mix (the music ride, AU7) → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"aperol": {"apparel"}, "highball": {"high"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper spells some names differently between runs
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LAST = "s07"
LOGO_T = round(B[LAST][1] + 0.1, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.05, 2)   # ≤ 25 s (review 2026-11-09)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
ICE2 = w("s02", "ice")
ESP = w("s03", "espresso"); NO3 = w("s03", "no"); STEM = w("s03", "stem"); HANDS = w("s03", "hands"); WARM = w("s03", "warm")
NEG = w("s04", "negroni"); ICE4 = w("s04", "ice"); SHORT = w("s04", "short"); ROCKS = w("s04", "rocks")
FIZZY = w("s05", "fizzy"); GIN = w("s05", "gin"); TALL = w("s05", "tall"); HIGH = w("s05", "highball")
APE = w("s06", "aperol"); WINE6 = w("s06", "wine"); BIG = w("s06", "big")
ICE7 = w("s07", "ice"); FIRST = w("s07", "first"); PICKS = w("s07", "picks")
LOGO_V = round(LOGO_T - 0.2, 3)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": src if "/" in src else E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "misreg", "noshadow": True}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
VIG = "radial-gradient(70% 55% at 50% 48%, rgba(47,93,168,0) 40%, rgba(47,93,168,.22) 100%)"   # blue-ink vignette on the peaks
ROW = [("coupe-em", 160, 250), ("rocks-negroni", 405, 260), ("highball-gt", 645, 175), ("wine-spritz", 890, 250)]   # (cut-out, cx, width), all stand on y 1180
C2, C3, C4, C5, C6, C7 = C("s02"), C("s03"), C("s04"), C("s05"), C("s06"), C("s07")

LAYERS = [
  {"id": "p1", "kind": "plate", "src": P + "paper.png", "t0": 0, "t1": END, "in": "none"},
  # s01 hook: frame 0 = the four drinks in their glasses, printing in out of register one by one; the question on top
  *[ob(f"r{i}", s, 0, C2, cx, wd, 1180, kicks=[(round(0.2 + 0.18 * i, 2), 1.08, "50% 100%")], **{"in": "none"}) for i, (s, cx, wd) in enumerate(ROW)],
  tg("h1", "ESPRESSO MARTINI · NEGRONI · SPRITZ", 0, C2, 540, 330, "", 44, -1.5),
  tg("h2", "WHICH GLASS?", 0, C2, 540, 450, "hot", 96, 1.5),
  # s02: the drinks go; four empty glasses; one big cube drops: ICE?
  ob("ge2", "glasses-empty", C2, C3, 540, 940, 1200, **{"in": "settle"}),
  ob("ic2", "ice-cube", ICE2 - 0.12, C3, 540, 330, cy=560, **{"in": "drop"}),
  tg("q2", "ICE?", ICE2 - 0.02, C3, 840, 380, "hot", 110, 4),
  # s03 AND: Espresso Martini, no ice → stem; the hand holds the stem
  ob("cp3", "coupe-em", C3, HANDS - 0.1, 540, 500, 1240, **{"in": "settle"}),
  tg("n3", "ESPRESSO MARTINI", ESP - 0.04, C4, 540, 300, "or", 66, -1.5),
  tg("x3", "NO ICE ✕", NO3 - 0.04, HANDS - 0.1, 820, 560, "", 56, 3),
  {"id": "ink3", "kind": "dim", "color": "rgba(47,93,168,.24)", "op": 1, "fi": 0.45, "fo": 0.5, "t0": NO3 - 0.05, "t1": STEM + 0.4},   # cold blue ink pass on "no ice"
  tg("s3", "STEM", STEM - 0.04, C4, 830, 1000, "hot", 72, -2),
  {"id": "ld3", "kind": "lead", "t0": STEM, "t1": HANDS - 0.1, "x1": 760, "y1": 1000, "x2": 560, "y2": 1060},
  ob("hd3", "hand-stem", HANDS - 0.1, C4, 600, 820, cy=780, **{"in": "slide"}),
  tg("w3", "BOWL STAYS COLD", WARM - 0.04, C4, 540, 1180, "", 52, -1),
  # s04 BUT: the cube drops, the Negroni lands on it — ON ICE, SHORT, ROCKS (peak 1)
  ob("ic4", "ice-cube", C4 + 0.15, ICE4 - 0.05, 540, 260, cy=900, moves=[(C4 + 0.6, 0.3, {"y": 160, "opacity": 0})], **{"in": "drop"}),
  ob("rk4", "rocks-negroni", C4, C5, 540, 620, 1250, kicks=[(ICE4 - 0.04, 1.05, "50% 80%")], **{"in": "drop"}),
  tg("n4", "NEGRONI", NEG - 0.04, C5, 540, 300, "or", 72, 1.5),
  tg("o4", "ON ICE ✓", ICE4 - 0.04, C5, 830, 520, "hot", 60, -3),
  tg("sh4", "SHORT", SHORT - 0.04, C5, 220, 560, "", 60, 2),
  tg("rk4t", "ROCKS GLASS", ROCKS - 0.04, C5, 540, 430, "hot", 72, -1),
  {"id": "vg4", "kind": "dim", "color": VIG, "op": 1, "fi": 0.45, "fo": 0.45, "t0": ICE4 - 0.05, "t1": C5},
  # s05 THEREFORE: tonic pours, bubbles rise, the glass springs tall — HIGHBALL
  ob("tp5", "tonic-pour", C5, GIN - 0.1, 690, 520, cy=520, **{"in": "slide", "out": "lift"}),
  ob("hb5", "highball-gt", C5 + 0.1, C6, 400, 280, 1250, moves=[(TALL - 0.04, 0.35, {"scale": 1.3})], **{"in": "settle"}),
  # ob("bb5", "bubbles", FIZZY - 0.06, TALL + 0.4, 450, 220, cy=950, moves=[(FIZZY, 1.6, {"y": -380, "opacity": 0.2})], **{"in": "pop"}),
  {"id": "ink5", "kind": "dim", "color": "rgba(47,93,168,.22)", "op": 1, "fi": 0.45, "fo": 0.5, "t0": FIZZY - 0.1, "t1": C6},   # a new riso ink layer prints over the frame (orange pass) for the G&T
  tg("f5", "FIZZY MIXER", FIZZY - 0.04, GIN - 0.1, 300, 560, "", 56, -2),
  tg("n5", "GIN & TONIC", GIN - 0.04, C6, 540, 300, "or", 72, -1.5),
  ob("rk5", "rocks-negroni", GIN - 0.08, C6, 790, 300, 1250, **{"in": "drop"}),   # the short glass beside it: the highball stands ~2x its height
  tg("t5", "TALL", TALL - 0.02, C6, 800, 520, "hot", 96, 3),
  tg("hb5t", "HIGHBALL", HIGH - 0.04, C6, 800, 700, "hot", 72, -2),
  # s06 reveal: the Spritz is wine on ice → a big wine glass (peak 2: slow push + vignette)
  ob("ws6", "wine-spritz", C6, C7, 520, 400, 1280, kicks=[(BIG - 0.04, 1.06, "50% 70%")], **{"in": "settle"}),
  # ob("bb6", "bubbles", APE + 0.3, WINE6 + 1.4, 560, 150, cy=760, moves=[(APE + 0.3, 1.6, {"y": -260, "opacity": 0.1})], **{"in": "pop"}),
  tg("n6", "APEROL SPRITZ", APE - 0.04, C7, 540, 250, "or", 72, 1.5),
  tg("w6", "WINE + ICE", WINE6 - 0.04, C7, 885, 760, "", 54, -3),
  tg("g6", "WINE GLASS", BIG - 0.04, C7, 540, 385, "hot", 84, -1),
  {"id": "vg6", "kind": "dim", "color": VIG, "op": 1, "fi": 0.5, "fo": 0.45, "t0": BIG - 0.08, "t1": C7},
  # s07 button: the frame-0 row returns; ✕ / ✓ ice ticks print over each glass; ICE FIRST; logo
  *[ob(f"e{i}", s, C7 + 0.06 * i, END, cx, wd, 1180) for i, (s, cx, wd) in enumerate(ROW)],
  tg("k0", "✕", ICE7 - 0.04, END, 160, 700, "ink", 110),
  *[tg(f"k{i}", "✓", ICE7 + 0.08 * i, END, cx, 700, "inkr", 110) for i, (s, cx, wd) in enumerate(ROW) if i],
  tg("f7", "ICE FIRST", FIRST - 0.04, LOGO_V, 540, 400, "hot", 110, -2),
  tg("f7b", "THE GLASS PICKS ITSELF", PICKS - 0.04, LOGO_V, 540, 540, "", 50, 1),
  # cameras: one push per beat onto the thing being named (P1)
  cam("cam1", 0, C2, ["p1", "r0", "r1", "r2", "r3"], [(0.05, 1.6, 1.08, 540, 1000)]),
  cam("cam2", C2, C3, ["p1", "ge2", "ic2"], [(ICE2 - 0.1, 0.35, 1.25, 540, 700)]),
  cam("cam3", C3, C4, ["p1", "cp3", "hd3"], [(ESP, 0.6, 1.12, 540, 800), (STEM - 0.1, 0.5, 1.25, 560, 1050), (HANDS - 0.1, 0.4, 1.0, 540, 960), (WARM, 0.5, 1.12, 560, 700)]),
  cam("cam4", C4, C5, ["p1", "ic4", "rk4"], [(NEG, 0.4, 1.0, 540, 960), (ICE4 - 0.05, 0.3, 1.15, 540, 1000), (ROCKS, 0.6, 1.05, 540, 960)]),
  cam("cam5", C5, C6, ["p1", "tp5", "hb5", "rk5"], [(C5 + 0.05, 0.35, 1.3, 690, 520), (FIZZY, 0.35, 1.0, 540, 960), (GIN - 0.1, 0.35, 1.3, 400, 1000), (TALL - 0.08, 0.3, 1.0, 540, 960)]),
  cam("cam6", C6, C7, ["p1", "ws6"], [(APE - 0.05, 0.35, 1.3, 520, 800), (WINE6 - 0.1, 0.35, 1.0, 540, 960), (BIG - 0.1, 0.5, 1.22, 520, 900)]),
  cam("cam7", C7, END, ["p1", "e0", "e1", "e2", "e3"], [(PICKS, 1.2, 1.05, 540, 1000)]),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_V, "t1": END, "cx": 540, "cy": 480, "wd": 200}
]

SFX = [
  (0.02, f"{FK}/elx-paper-slap.wav", -18),                                 # frame 0: paper feed thunk
  (0.04, f"{FK}/elx-glass-clink.wav", -22), (0.2, f"{FK}/glass-clink.wav", -24), (0.38, f"{FK}/elx-glass-clink.wav", -24), (0.56, f"{FK}/glass-clink.wav", -24),
  (ICE2 - 0.06, f"{FK}/elx-ice-block-knock.wav", -16),                     # one cube clunk
  (C3 + 0.02, f"{FK}/elx-page-flip.wav", -20),
  (STEM - 0.04, f"{FK}/elx-ice-clink.wav", -24),
  (C4 + 0.25, f"{FK}/elx-ice-drop-glass.wav", -16),                         # peak 1: ice into the rocks glass
  (ROCKS - 0.04, f"{FK}/elx-rubber-stamp.wav", -18),
  (FIZZY - 0.1, f"{FK}/elx-soda-fizz.wav", -20),
  (TALL - 0.04, f"{FK}/elx-paper-tap.wav", -18),
  (C6 + 0.02, f"{FK}/elx-page-flip.wav", -20),
  (BIG - 0.06, f"{FK}/elx-ice-clink.wav", -14),                            # peak 2 (hero): the big wine glass ring
  (ICE7 - 0.04, f"{FK}/elx-paper-tap.wav", -20), (FIRST - 0.04, f"{FK}/elx-rubber-stamp.wav", -18),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(32.89 - (BIG - M0), 3)              # t1's strongest hit (32.89 s) lands on "big"
MUSIC = [(M0, C3, -19), (C3, C4, -21),                                     # ENTERS → BED (thin under the dense line)
         (C4, C5, -16),                                                     # LIFT (peak 1)
         (C5, C6, -19),                                                     # BED
         (C6, B["s06"][1] + 0.05, -21), (B["s06"][1] + 0.05, C7, -11),      # THIN → swell in the gap after the reveal
         (C7, LOGO_T, -9)]                                                  # FULL; hard out on the logo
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
    NUM = {"&": "and"}   # display numbers/units read as the spoken words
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

CSS = """@font-face{font-family:Brico;src:url(assets/BricolageGrotesque.woff2) format('woff2');font-weight:200 800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#F4ECDB;perspective:1400px}
.lay{position:absolute;inset:0;visibility:hidden}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}.lay.top{z-index:5}.lay.dm{z-index:2}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.ow{position:absolute}.sh{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:multiply}
.tb{display:inline-block;font:800 46px/1 Brico,sans-serif;font-stretch:78%;letter-spacing:0;text-transform:uppercase;color:#F4ECDB;background:#2F5DA8;padding:12px 22px 10px;white-space:nowrap;mix-blend-mode:multiply}
.tb.hot{background:#E8412C}
.tb.or{background:#FF8A1E;color:#2B1E1A}
.tb.ink{background:none;color:#2F5DA8;padding:0;text-shadow:5px 4px 0 rgba(232,65,44,.85)}
.tb.inkr{background:none;color:#E8412C;padding:0;text-shadow:5px 4px 0 rgba(47,93,168,.85)}
.tg{position:absolute;transform:translate(-50%,-50%)}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 22px;padding:14px 34px 18px;background:#FBF5E8;box-shadow:6px 5px 0 rgba(47,93,168,.85);transform-origin:50% 60%}
.cap .cw{font:800 64px/1.1 Brico,sans-serif;font-stretch:80%;text-transform:uppercase;color:#2B1E1A;opacity:0;display:inline-block;transform-origin:50% 80%;white-space:nowrap}
.cap .cw.hot{color:#E8412C}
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
            parts.append(f'<div class="lay top" id="{l["id"]}" style="z-index:4"><svg width="1080" height="1920" style="position:absolute;inset:0"><line x1="{l["x1"]}" y1="{l["y1"]}" x2="{l["x2"]}" y2="{l["y2"]}" stroke="#2F5DA8" stroke-width="4" stroke-dasharray="{l["len"]}" stroke-dashoffset="{l["len"]}"/><circle cx="{l["x2"]}" cy="{l["y2"]}" r="11" fill="#E8412C"/></svg></div>')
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
    if (l.in === 'misreg') { tl.fromTo(im, {x: -16, y: 10}, {x: 0, y: 0, duration: 0.24, ease: 'steps(3)', immediateRender: false}, l.t0); tl.fromTo(im, {opacity: 0}, {opacity: 1, duration: 0.05, immediateRender: false}, l.t0); }   // riso misregistration snaps into register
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
    if (l.shrink) { tl.to(t, {scale: 0.7, y: 0, duration: 0.45, ease: 'back.out(1.6)'}, l.shrink); tl.to(t.querySelector('.face'), {color: '#E8412C', duration: 0.2}, l.shrink); }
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
  if (l.kind === 'dim') { const d = el.firstElementChild; tl.fromTo(d, {opacity: 0}, {opacity: l.op, duration: l.fi, ease: 'sine.inOut', immediateRender: false}, l.t0); if (t1 < END) tl.to(d, {opacity: 0, duration: l.fo, ease: 'sine.inOut'}, t1 - l.fo); }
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
    if (!w.hot) { tl.fromTo(x, {color: '#E8412C', scaleY: 0.86, scaleX: 1.08}, {color: '#E8412C', scaleY: 1, scaleX: 1, duration: 0.14, ease: 'back.out(3)', immediateRender: false}, w.s);
      tl.to(x, {color: '#2B1E1A', duration: 0.12}, Math.max(w.s + 0.15, w.e)); }
    else tl.fromTo(x, {scale: 1.25}, {scale: 1.08, duration: 0.22, ease: 'back.out(2.6)', immediateRender: false}, w.s); });
  if (c.t1 < END) tl.to(rb, {scaleX: 0.85, scaleY: 0.6, opacity: 0, duration: 0.12, ease: 'power2.in'}, c.t1 - 0.12);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{' hot' if x['hot'] else ''}">{x['w']}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>036 glassware</title>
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
