#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 043 your-cocktail (Aperitivo poster look of 034; engine from 041) in HyperFrames.
Ground: solid black; PAID Seedream 4.5 Cappiello-style stills: plates (img/pl) and cut-outs (img/el, cutout.swift --crop).
In code (type/shapes allowed): Anton heads/tags (cream, red offset), the recipe CARD, comment bubble, page frame, link tag, the CTA bar
COMMENT YOUR INGREDIENTS (0.9 s → logo), the cream caption ribbon (034).
Audio: af_bella (Kokoro) + music t2 + glass/paper/pour foley (skits/assets/sfx) → out/cues.json → audio_balance --fix → mix.py (ride, AU7) → gates."""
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

LAST = "s06"
LOGO_T = round(B[LAST][1] + 0.12, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + 1.2, 2)                     # end card = logo only, held ≥ 1.2 s
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
FLOOR = 1215                                     # objects stand above the caption rail
C2, C3, C4, C5, C6 = C("s02"), C("s03"), C("s04"), C("s05"), C("s06")
NAME1 = w("s01", "name")
GIN2 = w("s02", "gin"); VER2 = w("s02", "vermouth"); POUR = round(B["s02"][1] + 0.1, 3)
REAL3 = w("s03", "real"); AROUND3 = w("s03", "around")
YOU4 = w("s04", "you")
PUB5 = w("s05", "publish"); LINK5 = w("s05", "link")
YOURS6 = w("s06", "yours")
CTA_T0 = 0.9
def hd(lid, rows, t0, t1, x=90, y=240, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "pop", "noshadow": True}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
def pl(i, src, t0, t1, **k): return dict({"id": i, "kind": "plate", "src": P + src + ".png", "t0": t0, "t1": t1, "in": "none"}, **k)
def cd(i, t0, t1, x, y, wd, html, cls="card", rot=0): return {"id": i, "kind": "card", "t0": t0, "t1": t1, "x": x, "y": y, "wd": wd, "html": html, "cls": cls, "rot": rot}
BLANK = '<p class="hn">@YOURNAME\'S</p><p class="nm">________</p>'
RECIPE = '<p class="hn">@YOURNAME\'S</p><p class="nm">________</p><ul><li>GIN</li><li>DRY VERMOUTH</li><li>ORANGE PEEL</li><li>STIRRED</li></ul>'
NAMED = '<p class="hn">@YOURNAME\'S</p><p class="nm hot">VELVET HOUR</p><ul><li>GIN</li><li>DRY VERMOUTH</li><li>ORANGE PEEL</li><li>STIRRED</li></ul>'
BUBBLE = '<span class="av"></span><span class="bt"><b>@yourname</b><br>gin + vermouth</span>'
LAYERS = [
  # s01 hook: the hero coupe on black (frame 0) + the question; the blank card drops on "name"
  ob("g0", "hero-glass", 0, GIN2 - 0.06, 290, 440, by=1340, **{"in": "none", "moves": [(0.0, 1.2, {"rotation": -2}), (1.2, 1.0, {"rotation": 1.5})]}),
  hd("h1", [("A COCKTAIL", "big", 170, -1), ("WITH YOUR NAME?", "big hot", 122, 1)], 0, C2, x=60, y=240, center=True),
  dict(cd("k1", NAME1 - 0.06, GIN2 - 0.06, 760, 1010, 400, BLANK, rot=4), zoom=1.3),
  cam("cam1", 0, GIN2 - 0.06, ["g0"], [(0.05, 2.0, 1.05, 300, 1100)]),
  # s02 the ask + the example: comment bubble → gin → vermouth; then the pour plate in the gap
  cd("b2", C2, POUR, 540, 470, 960, BUBBLE, cls="bubble", rot=-1.5),
  tg("t2", "YOUR COMMENT", C2 + 0.08, POUR, 540, 290, "hot", 70, -2),
  ob("gn", "gin", GIN2 - 0.06, POUR, 300, 330, by=FLOOR, **{"in": "rise", "imgcss": "filter:saturate(.12) brightness(1.18)"}),
  ob("vm", "vermouth", VER2 - 0.06, POUR, 770, 380, by=FLOOR, **{"in": "rise"}),
  pl("p2", "pour", POUR, C3 + 0.6, zoom=1.0),
  tg("t2b", "WE WRITE IT", POUR + 0.08, C3 + 0.6, 540, 300, "", 72, -2),
  cam("cam2", POUR, C3 + 0.6, ["p2"], [(POUR + 0.05, 1.6, 1.1, 540, 1100)]),
  # s03 a real cocktail: stir macro → mixing glass + the recipe card
  pl("p3", "stir-macro", C3 + 0.6, AROUND3 - 0.05),
  tg("t3", "A REAL RECIPE", C3 + 0.64, AROUND3 - 0.05, 540, 300, "hot", 76, -2),
  cam("cam3", C3 + 0.6, AROUND3 - 0.05, ["p3"], [(C3 + 0.65, 1.0, 1.12, 540, 960)]),
  ob("mx", "mixing-glass", AROUND3 - 0.05, C4, 200, 300, by=FLOOR, **{"in": "settle"}),
  dict(cd("k3", AROUND3, C4, 640, 720, 450, RECIPE, rot=-3), zoom=1.45),
  # s04 the reward: celebrate plate + the NAMED card stamps on "you" (peak)
  pl("p4", "celebrate", C4, C5, dy=120),
  dict(cd("k4", C4 + 0.05, C5, 540, 620, 740, NAMED.replace("VELVET HOUR", "________"), rot=-2), zoom=1.22),
  dict(cd("k4b", YOU4 - 0.06, C5, 540, 620, 740, NAMED, rot=-2), zoom=1.22),
  cam("cam4", C4, C5, ["p4"], [(C4 + 0.05, 1.2, 1.08, 540, 1300)]),
  # s05 published + link: the card as a page (tag RECIPE PAGE) → the envelope flies, the link pill lands under the comment
  dict(cd("k5", C5, C6, 540, 660, 620, '<p class="bar">RECIPE PAGE</p>' + NAMED, cls="card page", rot=0), zoom=1.45),
  ob("en", "envelope", LINK5 - 0.3, C6, 800, 300, cy=1160, **{"in": "swing"}),
  tg("t5", "YOUR LINK →", LINK5 - 0.04, C6, 360, 1160, "hot", 84, -3),
  # s06 the ask again: hero glass + the blank card again; the question
  ob("g6", "hero-glass", C6, LOGO_T - 0.1, 290, 440, by=1340, **{"in": "settle"}),
  hd("h6", [("WHAT'S IN", "big", 170, -1), ("YOURS?", "big hot", 190, 1)], C6, LOGO_T - 0.1, x=60, y=230, center=True),
  dict(cd("k6", C6 + 0.1, LOGO_T - 0.1, 750, 1030, 400, BLANK, rot=4), zoom=1.3),
  # CTA bar: always on from 0.9 s to the logo; bigger for the last ask
  tg("cta", "COMMENT YOUR INGREDIENTS", CTA_T0, C6, 540, 1418, "hot", 84, 0),
  tg("cta2", "COMMENT YOUR INGREDIENTS ↓", C6, LOGO_T - 0.1, 540, 1418, "hot", 84, 0),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T - 0.1, "t1": END, "cx": 540, "cy": 900, "wd": 420}
]

SFX = [
  (0.0, f"{FK}/elx-glass-clink.wav", -24),                                 # frame 0: the coupe
  (NAME1 - 0.06, f"{FK}/elx-paper-slap.wav", -20),                         # hook transient: the card drops on "name"
  (C2 + 0.02, f"{FK}/elx-paper-tap.wav", -18),                             # the comment lands
  (GIN2 - 0.06, f"{FK}/elx-bottle-set.wav", -18), (VER2 - 0.06, f"{FK}/elx-bottle-set.wav", -20),
  (POUR + 0.02, f"{FK}/elx-pour-splash.wav", -14),                         # the pour (voice gap)
  (C3 + 0.6, f"{FK}/elx-bar-spoon-stir.wav", -18),
  (AROUND3 - 0.05, f"{FK}/elx-ice-clink.wav", -20),
  (C4 + 0.02, f"{FK}/elx-cork-pop-confetti.wav", -12),                     # the celebration
  (YOU4 - 0.06, f"{FK}/elx-rubber-stamp.wav", -9),                         # PEAK: the name stamps
  (C5 + 0.02, f"{FK}/elx-page-flip.wav", -12),
  (LINK5 - 0.3, f"{FK}/elx-envelope-slide.wav", -8),
  (C6 + 0.02, f"{FK}/elx-glass-clink.wav", -12),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(20.61 - (YOU4 - M0), 3)              # t2's hit at 20.61 s lands on "you" (the name stamp)
MUSIC = [(M0, POUR, -20),                                                # ENTERS under the ask
         (POUR, C3, -13),                                                # swell in the pour gap (no voice)
         (C3, C4, -18),                                                  # LIFT
         (C4, C5 + 0.3, -12),                                            # FULL: the reward
         (C5 + 0.3, C6, -9),                                             # FULL: published + link (AU4 peak window)
         (C6, LOGO_T, -10)]                                              # FULL → hard out on the logo

XF = 0.08


# ---- kinetic captions: paper-tab rail. Verbatim script text on the word stamps; phrase chunks (≤ 22 chars) as rows of small
# cream paper tabs; the phrase shows faded to read ahead, each word lands on its onset, the stressed word is a red tab.
# Hidden where display type shows the same words (13 §6).
CAP_Y, CAP_MAX = 1250, 20
RAIL_HIDE = {"s01", "s06"}   # the hook head and the end head show the question   # the hook head shows the question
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
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(max(0.0, C(lid), ws[0]["s"] - 0.06), 3), "words": ws} for i, (lid, ws) in enumerate(chunks)]   # never < 0: GSAP shifts the whole timeline to fit a negative child
    heads = [(l["t0"], l["t1"], set(re.findall(r"[a-z0-9'-]+", " ".join(r[0] for r in l["rows"]).lower()))) for l in LAYERS if l["kind"] == "head"] + [(l["t0"], l["t1"], set(re.findall(r"[a-z0-9'-]+", l["text"].lower()))) for l in LAYERS if l["kind"] == "tab"]
    STOP = {"a", "the", "an", "and", "is", "in", "your", "that", "with", "but", "it", "its", "so", "if", "you", "did", "like", "or", "do", "want", "on"}
    def shown(c):   # hidden when every content word is on screen in display type (13 §6)
        ws = {re.sub(r"[^a-z0-9'-]", "", x["w"].lower()) for x in c["words"]} - STOP
        on = set().union(*[hw for h0, h1, hw in heads if h0 <= c["t0"] + 0.15 and h1 >= c["words"][-1]["e"] - 0.1])   # only display type on screen for the whole chunk hides it (an empty rail never)   # every display word on screen meanwhile
        return bool(ws) and ws <= on   # an all-stopword chunk is never "shown"
    out = [c for c in out if not shown(c)]
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        ids = [l["id"] for l in TL["lines"]]; k = ids.index(c["lid"])
        nxl = C(ids[k + 1]) if k + 1 < len(ids) else UNTIL   # never past the next spoken line's cut (even when its captions are hidden)
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T - 0.1, nxl), 3)   # end card = logo only
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:Anton;src:url(assets/Anton.woff2) format('woff2');font-display:block}
@font-face{font-family:PJS;src:url(assets/PlusJakartaSans-latin.woff2) format('woff2');font-weight:200 800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0E0B0A}
.lay{position:absolute;inset:0;visibility:hidden}.lay.top{z-index:5}.lay.obj{z-index:3}.lay.pl{z-index:1}.lay.cdl{z-index:4}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px;object-fit:cover}
.pf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(30px) brightness(.6);transform:scale(1.2)}
.ow{position:absolute}.sh{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%}
.tb{display:inline-block;font:400 46px/1 Anton,sans-serif;letter-spacing:2px;color:#0F0D0B;background:#F4E7C9;padding:12px 22px 8px;white-space:nowrap;box-shadow:6px 6px 0 #D8352A;text-transform:uppercase}
.tb.hot{background:#D8352A;color:#F4E7C9;box-shadow:6px 6px 0 #0F0D0B}
.tb.big{background:none;box-shadow:none;padding:0;color:#F4E7C9;text-shadow:7px 7px 0 #D8352A;line-height:1}
.tb.big.hot{color:#F08A24;text-shadow:6px 6px 0 #C8281E}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:10px}
.tg{position:absolute;transform:translate(-50%,-50%)}
.logo{position:absolute}
.cdw{position:absolute;transform:translate(-50%,-50%)}
.card{background:#F4E7C9;box-shadow:12px 12px 0 #D8352A;padding:34px 40px 36px;color:#0F0D0B;font-family:Anton,sans-serif;text-transform:uppercase}
.card .hn{font:700 40px/1.1 PJS,sans-serif;letter-spacing:1px;color:#5A2E20}
.card .nm{font:400 92px/1.05 Anton,sans-serif;letter-spacing:2px;margin-top:6px}
.card .nm.hot{color:#D8352A}
.card ul{list-style:none;padding:0;margin:22px 0 0;border-top:4px solid #0F0D0B;padding-top:16px}
.card li{font:400 44px/1.35 Anton,sans-serif;letter-spacing:2px}
.card.page{padding-top:0;border:6px solid #0F0D0B}
.card .bar{font:400 40px/1 Anton,sans-serif;letter-spacing:3px;background:#D8352A;color:#F4E7C9;margin:0 -40px 26px;padding:18px 40px 14px}
.bubble{display:flex;align-items:center;gap:26px;background:#FFFFFF;border-radius:44px;padding:28px 40px;box-shadow:10px 10px 0 #D8352A}
.bubble .av{width:130px;height:130px;border-radius:50%;background:linear-gradient(135deg,#F08A24,#D8352A);flex:none}
.bubble .bt{font:500 74px/1.15 PJS,sans-serif;color:#0F0D0B;white-space:nowrap}.bubble .bt b{font-weight:800}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 18px;padding:12px 26px 8px;background:#F4E7C9;box-shadow:7px 7px 0 #D8352A;transform:rotate(-1.2deg)}
.cap .cw{font:400 74px/1.1 Anton,sans-serif;letter-spacing:1px;text-transform:uppercase;color:#0F0D0B;opacity:0;display:inline-block;white-space:nowrap;background:none;box-shadow:none;padding:0}
.cap .cw.hot{color:#D8352A;background:none;box-shadow:none}
#grain{position:absolute;inset:-50%;opacity:.07;mix-blend-mode:screen;background:url(assets/grain.png);pointer-events:none;z-index:7}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(0,0,0,.35));pointer-events:none;z-index:4}"""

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
    return f'<div style="position:absolute;inset:0;background:{l["tint"]};mix-blend-mode:multiply;opacity:.85;-webkit-mask-image:{u};mask-image:{u};-webkit-mask-size:100% 100%;mask-size:100% 100%"></div>'

def tab(text, cls="", size=46, rot=0, extra=""):
    return f'<span class="tb {cls}" style="font-size:{size}px;transform:rotate({rot}deg);{extra}">{text}</span>'

def html():
    parts = []
    for l in LAYERS:
        if l["t0"] >= UNTIL: continue
        k = l["kind"]; n0 = len(parts)
        if k == "plate":
            src = f'assets/{os.path.basename(l["src"])}'
            parts.append(f'<div class="lay pl" id="{l["id"]}"><div class="pw"><img class="pf" src="{src}"><img class="pb" src="{src}" style="top:{l.get("dy", 0)}px;width:{1080 * l.get("zoom", 1):.0f}px;height:{1920 * l.get("zoom", 1):.0f}px"></div></div>')
        elif k == "obj":
            x, y, wd, ht = obj_box(l)
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px;transform-origin:50% 90%;rotate:{l.get("rot", 0)}deg">{'<div class="sh"></div>' if "by" in l and l["src"] != E + "ledge.png" and not l.get("noshadow") else ""}<img class="ob" src="assets/{os.path.basename(l["src"])}" style="{l.get('imgcss', '')}">{tint(l)}</div></div></div>')
        elif k == "head":
            rows = "".join(tab(t, c, s, r) for t, c, s, r in l["rows"])
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="hd" style="left:{l["x"]}px;top:{l["y"]}px{';right:60px;align-items:center' if l.get('center') else ''}">{rows}</div></div>')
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
        elif k == "glow":
            parts.append(f'<div class="lay gl" id="{l["id"]}"><div class="glo" style="left:{l["x"] - l["r"]}px;top:{l["y"] - l["r"]}px;width:{2 * l["r"]}px;height:{2 * l["r"]}px;opacity:{l.get('soft', 1)};background:radial-gradient(circle,rgba(230,180,40,0) 0%,rgba(230,180,40,.25) {l['hole'] * 60:.0f}%,rgba(214,160,30,.55) {l['hole'] * 100:.0f}%,rgba(214,160,30,0) 92%)"></div></div>')   # a warm halo AROUND the bean: its own pixels stay untouched
        elif k == "flash":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div style="position:absolute;inset:0;background:#FFFDF6"></div></div>')
        elif k == "card":
            parts.append(f'<div class="lay cdl" id="{l["id"]}"><div class="cdw" style="left:{l["x"]}px;top:{l["y"]}px;width:{l["wd"]}px;transform:translate(-50%,-50%) scale({l.get('zoom', 1)})"><div class="cdi"><div class="{l["cls"]}" style="transform:rotate({l["rot"]}deg)">{l["html"]}</div></div></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids")} for l in LAYERS if l["t0"] < UNTIL])
    nframes = len([f for f in os.listdir(os.path.join(HERE, "img/app")) if f.startswith("hero_")]) if os.path.isdir(os.path.join(HERE, "img/app")) else 0
    js = """
const tl = gsap.timeline({paused: true});
const flick = (x, t) => [[0, 0], [0.001, .9], [0.04, .15], [0.08, 1], [0.11, .4], [0.15, 1]].forEach(([d, o]) => tl.set(x, {opacity: o}, Math.max(0, t + d)));   // a neon tube striking
 const CFG = %s; const END = %s; const CAPS = %s; const NF = %s;
for (const l of CFG) {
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
    if (l.in === 'slide') tl.fromTo(im, {x: 1100}, {x: 0, duration: 0.3, ease: 'power3.out', immediateRender: false}, l.t0);
    if (l.in === 'pop') tl.fromTo(im, {scale: 1.3, y: 34, opacity: 0}, {scale: 1, y: 0, opacity: 1, duration: 0.3, ease: 'expo.out', immediateRender: false}, l.t0);
    if (l.in === 'drop') tl.fromTo(im, {y: -1000}, {y: 0, duration: 0.42, ease: 'back.out(1.5)', immediateRender: false}, l.t0);
    if (l.in === 'rise') tl.fromTo(im, {y: 900}, {y: 0, duration: 0.45, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'slap') tl.fromTo(im, {scale: 1.45, opacity: 0}, {scale: 1, opacity: 1, duration: 0.14, ease: 'power4.in', immediateRender: false}, l.t0);
    if (l.in === 'roll') tl.fromTo(im, {x: -320, rotation: -4}, {x: 0, rotation: 0, duration: 0.45, ease: 'power2.out', immediateRender: false}, l.t0);
    if (l.in === 'swing') tl.fromTo(im, {x: 500, y: -300, rotation: 20}, {x: 0, y: 0, rotation: 0, duration: 0.4, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'burst') { tl.fromTo(im, {scale: 0.12, opacity: 0, transformOrigin: '0%% 100%%'}, {scale: 1, opacity: 1, duration: 0.42, ease: 'expo.out', immediateRender: false}, l.t0);
      tl.to(im, {y: 60, duration: Math.max(0.5, t1 - l.t0 - 0.42), ease: 'sine.in'}, l.t0 + 0.42); }
    if (l.recoil) { tl.to(im, {x: -40, rotation: -3, duration: 0.07, ease: 'power3.out'}, l.recoil); tl.to(im, {x: 0, rotation: 0, duration: 0.4, ease: 'back.out(2)'}, l.recoil + 0.07); }
    if (l.out === 'drop' && t1 < END) tl.to(im, {y: 900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.out === 'lift' && t1 < END) tl.to(im, {y: -900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.in === 'fill') tl.fromTo(im, {clipPath: 'inset(100%% 0 0 0)'}, {clipPath: 'inset(0%% 0 0 0)', duration: 0.9, ease: 'power1.inOut', immediateRender: false}, l.t0);   // the dark rum rises from the bottom
    if (!['burst', 'slap', 'fill'].includes(l.in)) tl.fromTo(mo, {y: 0}, {y: -8, duration: Math.max(0.5, t1 - l.t0), ease: 'steps(' + Math.max(2, Math.round((t1 - l.t0) * 6)) + ')', immediateRender: false}, l.t0);   // paper idle on twos
    (l.moves || []).forEach(([t, d, p]) => { if (t < t1) tl.to(im, Object.assign({duration: d, ease: 'power2.inOut'}, p), t); });
    (l.kicks || []).forEach(([t, sc, o]) => { tl.to(el, {scale: sc, transformOrigin: o, duration: 0.12, ease: 'power2.out'}, t); tl.to(el, {scale: 1, duration: 0.4, ease: 'power2.inOut'}, t + 0.12); });
    if (l.kind === 'phone' && NF) { const ims = el.querySelectorAll('.scr img');
      tl.fromTo(im, {y: 420, rotation: 4}, {y: 0, rotation: 0, duration: 0.24, ease: 'back.out(1.4)', immediateRender: false}, l.t0);   // rises fast: the box is never empty
      tl.set(ims[0], {opacity: 1}, l.t0); const dt = (l.type1 - l.type0) / Math.max(1, ims.length - 1);
      ims.forEach((x, i) => { if (i) { tl.set(x, {opacity: 1}, l.type0 + i * dt); tl.set(ims[i - 1], {opacity: 0}, l.type0 + i * dt); } }); }
  }
  if (l.kind === 'head') {
    const ls = el.querySelectorAll('.tb');
    if (l.t0 === 0) ls.forEach(x => tl.fromTo(x, {scale: 1.04}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0));   // the hook reads on frame 0 (lit from the first frame)
    else ls.forEach((x, i) => tl.fromTo(x, {scale: 1.4}, {scale: 1, duration: 0.22, ease: 'back.out(2)', immediateRender: false}, l.t0 + i * (l.stagger || 0)));
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'card') tl.fromTo(el.querySelector('.cdi'), {scale: 1.25, y: -40}, {scale: 1, y: 0, duration: 0.24, ease: 'back.out(2.2)', immediateRender: false}, l.t0);   // drops on, never fades
  if (l.kind === 'tab') {
    tl.fromTo(el.querySelector('.tb'), {scale: 1.15}, {scale: 1, duration: 0.2, ease: 'back.out(2.2)', immediateRender: false}, l.t0);   // a pop, never a fade
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'list') {
    el.querySelectorAll('.rw').forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0);
      tl.fromTo(x, {opacity: 0, rotationX: -85}, {opacity: 1, rotationX: 0, duration: 0.3, ease: 'back.out(1.8)', immediateRender: false}, l.t0 + i * l.stagger); });
  }
  if (l.kind === 'cam') { const els = l.ids.map(i => document.getElementById(i)).filter(Boolean);   // zoom s about (px, py): scale from the centre + the matching shift
    l.moves.forEach(([t, d, s, px, py]) => tl.to(els, {scale: s, x: (1 - s) * (px - 540), y: (1 - s) * (py - 960), transformOrigin: '50%% 50%%', duration: d, ease: 'power2.inOut'}, t)); }
  if (l.kind === 'glow') { const g = el.firstElementChild; tl.fromTo(g, {opacity: 0}, {opacity: 1, duration: 0.25, immediateRender: false}, l.t0); tl.fromTo(g, {scale: 0.85}, {scale: 1.08, duration: 0.6, ease: 'sine.inOut', yoyo: true, repeat: Math.max(1, Math.floor((t1 - l.t0) / 0.6) - 1), immediateRender: false}, l.t0 + 0.15); }
  if (l.kind === 'label') tl.fromTo(el.firstElementChild, {opacity: 0, scale: 1.3}, {opacity: 1, scale: 1, duration: 0.25, ease: 'back.out(2)', immediateRender: false}, l.t0);
  if (l.kind === 'flash') tl.fromTo(el.firstElementChild, {opacity: 0.75}, {opacity: 0, duration: 0.15, ease: 'power2.out', immediateRender: false}, l.t0);   // the impact flash (no box behind it)
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // paper-tab rail: words land on their stamps, faded ahead, the stressed word is a red tab
  const el = document.getElementById(c.id), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  c.words.forEach((w, i) => { const x = ws[i];
    tl.set(x, {opacity: 1}, c.t0);   // the whole phrase is on the strip from its first frame: the box is never empty
    const t = Math.max(0, c.t0, w.s - 0.04);   // each word still lifts on its stamp
    tl.fromTo(x, {y: 10}, {y: 0, duration: 0.12, ease: 'power3.out', immediateRender: false}, t); });
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(tab(x["w"], "hot cw" if x["hot"] else "cw", 72, 0) for i, x in enumerate(c["words"])) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>043 your cocktail</title>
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
    shutil.copy(os.path.join(SH, "fonts/Anton.woff2"), a); shutil.copy(os.path.join(SH, "fonts/PlusJakartaSans-latin.woff2"), a)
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
    VOGAIN = {"s05": 1.5, "s06": 3.0}   # the payoff + the ask carry the loudest window (AU4); the hook a touch lower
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

def cap(f):   # 14 §5 step 5: grain overshoots IG's 25 Mbps → x264 CRF 16, maxrate 20M, BT.709, audio copied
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
