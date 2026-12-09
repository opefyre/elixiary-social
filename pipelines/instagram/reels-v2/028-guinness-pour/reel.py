#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 028 guinness-pour (Editorial collage, look of 015; engine from 029)
in HyperFrames. Ground: one torn-paper plate (img/pl, paid Seedream 4.5, cropped to its blank centre). Halftone-collage cut-outs
(img/el: cutout.swift subject lift or a circle mask on the raw, then tools/whiteedge.py). In code (type is allowed): Archivo 800
cream/red paper scraps slapped on crooked, the N2/CO2 pie, the 3/4 fill line, the 119.5 s stamp, the caption ribbon. Engine INLINE.
Audio: bm_lewis (Kokoro) + music t1 + pour/paper foley → cues → balance → mix (the music ride, AU7) → gates."""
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
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LOGO_T = round(B["s06"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
PAUSE = w("s02", "pause"); BUILDS = w("s02", "builds"); CREAMY2 = w("s02", "creamy")
POURS = w("s03", "pours"); NITRO = w("s03", "nitrogen"); BUB3 = w("s03", "bubbles"); TINY = w("s03", "tiny")
SLOWLY = w("s04", "slowly"); SURGES = w("s04", "surges"); STORM = w("s04", "storm")
THREE = w("s05", "three"); ANGLE = w("s05", "angle"); LEFT = w("s05", "left"); SETTLE = w("s05", "settle")
FILL = w("s06", "fill"); BRIM = w("s06", "brim"); CREAMY6 = w("s06", "creamy"); N119 = w("s06", "119"); SECS = w("s06", "seconds")
LOGO_V = round(LOGO_T - 0.25, 3)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": src if "/" in src else E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "slap", "noshadow": True}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
VIG = "radial-gradient(70% 55% at 50% 48%, rgba(60,38,20,0) 35%, rgba(60,38,20,.30) 100%)"

LAYERS = [
  {"id": "p1", "kind": "plate", "src": P + "paper.png", "t0": 0, "t1": END, "in": "none"},
  # s01 hook: frame 0 = the surging pint big and tilted, red 2:00 scrap taped beside it; camera already pushing
  ob("ps1", "surge2", 0, C("s02"), 540, 600, 1300, rot=-4, **{"in": "none"}),
  tg("h1", "WHY 2 MINUTES", 0, C("s02"), 520, 250, "hot", 76, -2),
  tg("h2", "FOR A GUINNESS?", 0, C("s02"), 520, 360, "", 64, 1.5),
  tg("h3", "2:00", 0, C("s02"), 560, 1450, "hot", 88, 5),
  # s02: the settled pint slaps in; push from its body into the head; THE PAUSE → CREAMY HEAD
  ob("pt2", "pint_settled", C("s02"), C("s03"), 540, 500, 1330),
  tg("pa2", "THE PAUSE", PAUSE - 0.04, CREAMY2 - 0.06, 540, 260, "hot", 72, -2),
  tg("ch2", "CREAMY HEAD", CREAMY2 - 0.04, C("s03"), 540, 260, "hot", 72, 1.5),
  {"id": "ld2", "kind": "lead", "t0": CREAMY2, "t1": C("s03"), "x1": 540, "y1": 310, "x2": 540, "y2": 420},
  # s03 THEREFORE 1: the tap + the N2/CO2 torn pie; then tiny stout bubbles next to big lager bubbles
  ob("tp3", "tap", C("s03"), BUB3 - 0.12, 300, 300, 1300),
  tg("ni3", "NITROGEN", NITRO - 0.04, BUB3 - 0.12, 700, 330, "hot", 72, -2),
  {"id": "pie3", "kind": "pie", "t0": NITRO + 0.1, "t1": BUB3 - 0.12, "x": 720, "y": 760, "r": 190},
  tg("pn3", "N₂ 75%", NITRO + 0.25, BUB3 - 0.12, 720, 1010, "", 56, -1.5),
  tg("pc3", "CO₂ 25%", NITRO + 0.4, BUB3 - 0.12, 720, 1100, "hot", 48, 1.5),
  ob("bt3", "bubbles_tiny", BUB3 - 0.12, C("s04"), 290, 520, cy=760, rot=-3),
  ob("bb3", "bubbles_big", TINY - 0.3, C("s04"), 800, 400, cy=800, rot=4),
  tg("tt3", "GUINNESS · N₂", BUB3, C("s04"), 290, 1070, "hot", 52, -2),
  tg("lg3", "LAGER · CO₂", TINY - 0.25, C("s04"), 800, 1050, "", 52, 2),
  tg("tb3", "TINY BUBBLES", TINY - 0.04, C("s04"), 540, 330, "", 64, -1.5),
  # s04 BUT (peak 1): the surge fills the frame; snap zoom on "slowly", drift down with the bubbles, shudder on "surges" and "storm"
  ob("sm4", "surge2", C("s04"), C("s05"), 540, 540, 1460, kicks=[(SURGES - 0.04, 1.03, "50% 50%"), (STORM - 0.04, 1.04, "50% 60%")], **{"in": "none"}),
  {"id": "cs4", "kind": "cascade", "of": "sm4", "t0": C("s04") + 0.12, "t1": C("s05"), "box": (0.0994, 0.8994, 0.1499, 0.6597), "kicks": [(SURGES - 0.04, 1.03, "50% 50%"), (STORM - 0.04, 1.04, "50% 60%")]},
  {"id": "wl4", "kind": "cascade", "of": "sm4", "t0": C("s04") + 0.12, "t1": C("s05"), "box": (0.06, 0.30, 0.12, 0.92), "tile_src": "wallbub_tile.png", "mask": "wallL_mask.png", "tsize": (196, 900), "speed": 3.0, "kicks": [(SURGES - 0.04, 1.03, "50% 50%"), (STORM - 0.04, 1.04, "50% 60%")]},
  {"id": "wr4", "kind": "cascade", "of": "sm4", "t0": C("s04") + 0.12, "t1": C("s05"), "box": (0.70, 0.94, 0.12, 0.92), "tile_src": "wallbub_tile.png", "mask": "wallR_mask.png", "tsize": (196, 900), "speed": 2.6, "kicks": [(SURGES - 0.04, 1.03, "50% 50%"), (STORM - 0.04, 1.04, "50% 60%")]},
  tg("sl4", "SLOWLY", SLOWLY - 0.04, SURGES - 0.06, 540, 290, "hot", 80, -2),
  tg("su4", "THE SURGE", SURGES - 0.04, C("s05"), 540, 290, "hot", 80, 2),
  {"id": "vg4", "kind": "dim", "color": VIG, "op": 1, "fi": 0.2, "fo": 0.35, "t0": SURGES - 0.05, "t1": B["s04"][1]},
  # s05 THEREFORE 2: the hand tilts the glass under the tap (3/4 · 45°); match-cut to the upright pint settling + the stopwatch
  ob("pa5", "pour_angle", C("s05"), LEFT - 0.1, 560, 800, 1320),
  tg("q5", "¾", THREE - 0.04, LEFT - 0.1, 230, 520, "hot", 130, -4),
  tg("a5", "45°", ANGLE - 0.04, LEFT - 0.1, 860, 1180, "hot", 96, 5),
  ob("p35", "settle2", LEFT - 0.1, C("s06"), 400, 440, 1320, **{"in": "settle"}),
  ob("ck5", "clock", LEFT - 0.05, C("s06"), 830, 300, cy=760, kicks=[(SETTLE - 0.04, 1.08, "50% 50%"), (SETTLE + 0.46, 1.08, "50% 50%")]),
  {"id": "ld5", "kind": "lead", "t0": LEFT, "t1": C("s06"), "x1": 640, "y1": 690, "x2": 160, "y2": 690},
  tg("st5", "SETTLE", SETTLE - 0.04, C("s06"), 540, 300, "hot", 80, -2),
  # s06 reveal: the glass stands under the tap, the head domes over the rim; big red 119.5 s stamp on "seconds"
  ob("pt6", "pint_settled", C("s06"), LOGO_V, 540, 480, 1360, moves=[(CREAMY6, 2.2, {"scaleY": 1.04, "transformOrigin": "50% 100%"})], **{"in": "settle"}),
  tg("br6", "TO THE BRIM", BRIM - 0.04, N119 - 0.1, 540, 190, "hot", 76, -2),
  dict(tg("n6", "119½ s", N119 - 0.04, LOGO_V, 540, 190, "hot", 140, -5), slam=True),
  # cameras: one push per beat onto the thing being named (P1)
  cam("cam1", 0, C("s02"), ["p1", "ps1"], [(0.05, 1.0, 1.08, 540, 900), (1.2, 0.9, 1.14, 540, 760)]),
  cam("cam2", C("s02"), C("s03"), ["p1", "pt2"], [(C("s02") + 0.05, 0.5, 1.0, 540, 960), (PAUSE + 0.1, 0.6, 1.35, 540, 700), (BUILDS - 0.1, 0.7, 2.1, 540, 490), (CREAMY2 - 0.05, 0.6, 2.7, 540, 480)]),
  cam("cam3", C("s03"), C("s04"), ["p1", "tp3", "pie3", "bt3", "bb3"], [(POURS - 0.1, 0.5, 1.15, 300, 900), (NITRO - 0.1, 0.5, 1.1, 720, 760), (BUB3 - 0.1, 0.4, 1.0, 540, 960), (TINY - 0.1, 0.4, 1.1, 540, 860)]),
  cam("cam4", C("s04"), C("s05"), ["p1", "sm4", "cs4", "wl4", "wr4"], [(C("s04") + 0.1, 0.3, 1.0, 540, 960), (SLOWLY - 0.3, 0.8, 1.12, 540, 960), (SLOWLY + 0.5, 1.8, 1.1, 540, 1100), (STORM - 0.5, 0.9, 1.12, 540, 1050)]),
  cam("cam5", C("s05"), C("s06"), ["p1", "pa5", "p35", "ck5", "ld5"], [(C("s05") + 0.1, 0.5, 1.15, 500, 800), (THREE - 0.1, 0.4, 1.25, 420, 1000), (ANGLE - 0.1, 0.4, 1.0, 540, 960), (LEFT - 0.05, 0.6, 1.1, 540, 900)]),
  cam("cam6", C("s06"), LOGO_V, ["p1", "pt6"], [(FILL - 0.1, 0.5, 1.1, 540, 900), (BRIM - 0.1, 0.5, 1.25, 540, 700), (CREAMY6 - 0.1, 0.5, 1.0, 540, 1200), (N119 - 0.5, 0.01, 1.0, 540, 1200), (N119 - 0.45, LOGO_V - N119 + 0.2, 1.18, 540, 1200)]),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_V, "t1": END, "cx": 540, "cy": 900, "wd": 440}
]

SFX = [
  (0.0, f"{FK}/elx-bottle-set.wav", -16),                                  # hook: the tap handle clunk
  (0.05, f"{FK}/elx-pour-splash.wav", -16),                               # the stout hits the glass
  (C("s02") + 0.02, f"{FK}/elx-paper-slap.wav", -16),
  (C("s03") + 0.02, f"{FK}/elx-paper-slap.wav", -18),
  (NITRO + 0.05, f"{FK}/scissors.wav", -20),                               # the pie is cut
  (TINY - 0.32, f"{FK}/elx-soda-fizz.wav", -22),
  (C("s04") + 0.02, f"{FK}/elx-foam-burst.wav", -20),                      # peak 1: the surge
  (SURGES - 0.05, f"{FK}/elx-pour-splash.wav", -16),
  (C("s05") + 0.02, f"{FK}/elx-paper-tap.wav", -18),
  (LEFT - 0.1, f"{FK}/elx-stopwatch.wav", -20),
  (FILL - 0.1, f"{FK}/elx-kettle-pour-mug.wav", -22),
  (BRIM - 0.05, f"{FK}/elx-bottle-set.wav", -9),                          # hero: the pint set down on "brim"
  (N119 - 0.04, f"{FK}/elx-rubber-stamp.wav", -5),                        # peak 2: the 119.5 s stamp
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(32.89 - (SECS - M0), 3)              # t1's strongest hit (32.89 s) lands on "seconds"
MUSIC = [(M0, C("s03"), -19), (C("s03"), C("s04"), -21),                    # ENTERS → BED (thin under the dense line)
         (C("s04"), C("s05"), -19),                                          # LIFT (peak 1)
         (C("s05"), B["s05"][1] + 0.05, -22), (B["s05"][1] + 0.05, C("s06"), -11),   # THIN → swell in the gap before the reveal
         (C("s06"), B["s06"][1] + 0.05, -16), (B["s06"][1] + 0.05, LOGO_T, -7)]                                            # FULL; hard out on the logo
XF = 0.08

# ---- kinetic captions: the paper-scrap rail (Editorial collage, as 015). Verbatim script text on the narrator's word stamps;
# phrase chunks ≤ 20 chars; the phrase shows faded to read ahead, each word rises on its onset, the stressed word is red.
# Hidden while display type on screen shows the same content words (13 §6).
CAP_Y, CAP_MAX = 1400, 20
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
        sp = [norm(x["w"]) for x in words]   # the spoken number reads as one figure on the rail: "119½ seconds."
        for i in range(len(sp) - 5):
            if sp[i:i + 6] == ["one", "hundred", "nineteen", "and", "a", "half"]:
                words[i:i + 6] = [{"w": "119½", "s": words[i]["s"], "e": words[i + 5]["e"], "hot": False}]; break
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
    NUM = {"2": "two", "1": "one", "3": "three", "¾": "three quarters"}   # display numbers/units read as the spoken words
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

CSS = """@font-face{font-family:Archivo;src:url(assets/Archivo.woff2) format('woff2');font-weight:100 900;font-display:block}
@font-face{font-family:Anton;src:url(assets/Anton.woff2) format('woff2');font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#EFE6D6}
.lay{position:absolute;inset:0;visibility:hidden}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}.lay.top{z-index:5}.lay.dm{z-index:2}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.ow{position:absolute}.sh{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(3px 4px 2px rgba(43,25,12,.45)) drop-shadow(16px 24px 22px rgba(43,25,12,.30))}
.tb{display:inline-block;font:800 46px/1 Archivo,sans-serif;letter-spacing:-.01em;color:#151313;background:#F6EBD9;padding:12px 24px 14px;border-radius:3px;white-space:nowrap;
 box-shadow:0 5px 0 rgba(26,18,12,.35),0 14px 22px rgba(26,18,12,.35)}
.tb.hot{background:#C9281F;color:#F6EBD9}
.tg{position:absolute;transform:translate(-50%,-50%)}
.pie{position:absolute;border-radius:50%;background:conic-gradient(#151313 0 75%,#C9281F 75% 100%);box-shadow:0 6px 0 rgba(26,18,12,.3),0 18px 26px rgba(26,18,12,.35);border:10px solid #FCFAF5;clip-path:polygon(0 3%,8% 0,30% 2%,55% 0,80% 3%,100% 0,98% 30%,100% 60%,97% 100%,70% 98%,40% 100%,12% 97%,0 100%,2% 60%)}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 16px;padding:10px 28px 14px;background:#F6EBD9;border-radius:3px;box-shadow:0 5px 0 rgba(26,18,12,.3),0 14px 22px rgba(26,18,12,.3);transform:rotate(-1deg);transform-origin:50% 60%}
.cap .cw{font:800 66px/1.1 Archivo,sans-serif;letter-spacing:-.01em;color:#151313;opacity:0;display:inline-block;transform-origin:50% 80%;white-space:nowrap}
.cap .cw.hot{color:#C9281F}
#grain{position:absolute;inset:-50%;opacity:.08;mix-blend-mode:overlay;background:url(assets/grain.png);pointer-events:none;z-index:7}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 58%,rgba(43,25,12,.28));pointer-events:none;z-index:4}"""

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
            parts.append(f'<div class="lay top" id="{l["id"]}" style="z-index:4"><svg width="1080" height="1920" style="position:absolute;inset:0"><line x1="{l["x1"]}" y1="{l["y1"]}" x2="{l["x2"]}" y2="{l["y2"]}" stroke="#151313" stroke-width="4" stroke-dasharray="{l["len"]}" stroke-dashoffset="{l["len"]}"/><circle cx="{l["x2"]}" cy="{l["y2"]}" r="11" fill="#C9281F"/></svg></div>')
        elif k == "cascade":   # a real bubble texture from the surge still, scrolled DOWN inside the glass (the Guinness cascade), masked to the glass
            o = next(x for x in LAYERS if x["id"] == l["of"]); x, y, wd, ht = obj_box(o); bx0, bx1, by0, by1 = l["box"]
            tile, mask, (tw, th) = l.get("tile_src", "cascade_tile.png"), l.get("mask", "cascade_mask.png"), l.get("tsize", (716, 1486))
            bw = (bx1 - bx0) * wd; l["tile"] = round(bw * th / tw, 1)
            parts.append(f'<div class="lay obj" id="{l["id"]}" style="z-index:3"><div class="cw0" style="position:absolute;left:{x + bx0 * wd:.0f}px;top:{y + by0 * ht:.0f}px;width:{bw:.0f}px;height:{(by1 - by0) * ht:.0f}px;background:url(assets/{tile}) 0 0/100% auto repeat-y;mix-blend-mode:{l.get("blend", "normal")};-webkit-mask-image:url(assets/{mask});mask-image:url(assets/{mask});-webkit-mask-size:100% 100%;mask-size:100% 100%"></div></div>')
        elif k == "pie":   # the N2/CO2 torn pie (code overlay)
            parts.append(f'<div class="lay top" id="{l["id"]}" style="z-index:4"><div class="pie" style="left:{l["x"] - l["r"]}px;top:{l["y"] - l["r"]}px;width:{2 * l["r"]}px;height:{2 * l["r"]}px"></div></div>')
        elif k == "dim":
            parts.append(f'<div class="lay dm" id="{l["id"]}"><div style="position:absolute;inset:0;background:{l["color"]};opacity:0"></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids", "op", "fi", "fo", "shrink", "snap", "len", "levels", "tile", "speed", "slam")} for l in LAYERS if l["t0"] < UNTIL])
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
    (l.kicks || []).forEach(([t, sc, o]) => { tl.to(el, {scale: sc, transformOrigin: o, duration: 0.35, ease: 'sine.inOut'}, t); tl.to(el, {scale: 1, duration: 0.7, ease: 'sine.inOut'}, t + 0.35); });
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
    if (l.shrink) { tl.to(t, {scale: 0.7, y: 0, duration: 0.45, ease: 'back.out(1.6)'}, l.shrink); tl.to(t.querySelector('.face'), {color: '#C9281F', duration: 0.2}, l.shrink); }
    if (t1 < END) tl.to(t, {rotationX: -70, opacity: 0, duration: 0.16, ease: 'power2.in'}, t1 - 0.16);
  }
  if (l.kind === 'tab' && l.slam) { const tb = el.querySelector('.tb');
    tl.fromTo(tb, {scale: 2.2, opacity: 0}, {scale: 0.94, opacity: 1, duration: 0.16, ease: 'power4.in', immediateRender: false}, l.t0);
    tl.to(tb, {scale: 1, duration: 0.35, ease: 'back.out(3)'}, l.t0 + 0.16); tl.to(el, {rotation: 1.5, duration: 0.5, ease: 'sine.inOut', yoyo: true, repeat: 1, transformOrigin: '50%% 12%%'}, l.t0 + 0.2); }
  else if (l.kind === 'tab') {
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
  if (l.kind === 'cascade') { const c = el.firstElementChild; tl.fromTo(c, {opacity: 0}, {opacity: 1, duration: 0.25, immediateRender: false}, l.t0);
    tl.fromTo(c, {backgroundPositionY: '0px'}, {backgroundPositionY: (l.tile * (l.speed || 1)) + 'px', duration: t1 - l.t0, ease: 'none', immediateRender: false}, l.t0);
    (l.kicks || []).forEach(([t, sc, o]) => { tl.to(el, {scale: sc, transformOrigin: o, duration: 0.35, ease: 'sine.inOut'}, t); tl.to(el, {scale: 1, duration: 0.7, ease: 'sine.inOut'}, t + 0.35); }); }
  if (l.kind === 'pie') { const p = el.firstElementChild; tl.fromTo(p, {scale: 1.4, rotation: -20, opacity: 0}, {scale: 1, rotation: -4, opacity: 1, duration: 0.18, ease: 'power4.in', immediateRender: false}, l.t0); }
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
    if (!w.hot) { tl.fromTo(x, {color: '#C9281F', scaleY: 0.86, scaleX: 1.08}, {color: '#C9281F', scaleY: 1, scaleX: 1, duration: 0.14, ease: 'back.out(3)', immediateRender: false}, w.s);
      tl.to(x, {color: '#151313', duration: 0.12}, Math.max(w.s + 0.15, w.e)); }
    else tl.fromTo(x, {scale: 1.25}, {scale: 1.08, duration: 0.22, ease: 'back.out(2.6)', immediateRender: false}, w.s); });
  if (c.t1 < END) tl.to(rb, {scaleX: 0.85, scaleY: 0.6, opacity: 0, duration: 0.12, ease: 'power2.in'}, c.t1 - 0.12);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{' hot' if x['hot'] else ''}">{x['w']}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>028 guinness pour</title>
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
    shutil.copy(os.path.join(SH, "fonts/Archivo.woff2"), a); shutil.copy(os.path.join(SH, "fonts/Anton.woff2"), a)
    srcs = [l["src"] for l in LAYERS if "src" in l and l["t0"] < UNTIL]
    for s in srcs:
        if os.path.exists(os.path.join(HERE, s)): shutil.copy(os.path.join(HERE, s), a)
    if any(l["kind"] == "phone" and l["t0"] < UNTIL for l in LAYERS):
        for f in os.listdir(os.path.join(HERE, "img/app")):
            if f.startswith("hero_"): shutil.copy(os.path.join(HERE, "img/app", f), a)
    for f in ("cascade_tile.png", "cascade_mask.png", "wallbub_tile.png", "wallL_mask.png", "wallR_mask.png"): shutil.copy(os.path.join(HERE, E, f), a)
    page = html(); open(os.path.join(comp, "index.html"), "w").write(page)
    missing = sorted({m for m in re.findall(r'src="assets/([^"]+)"', page) if not os.path.exists(os.path.join(a, m))})
    if missing: sys.exit("missing assets: " + ", ".join(missing))

def cues():
    VOGAIN = {"s06": 3.0, "s04": -1.0}   # the reveal is the narrator's strongest line (AU4)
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
