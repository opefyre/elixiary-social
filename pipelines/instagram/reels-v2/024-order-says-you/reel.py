#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 024 order-says-you (Neon at night, as 014; engine from 026) in HyperFrames.
Plates: one paid Seedream neon sign per drink on wet Florence brick (img/raw → prep_img.py → img/pl, full-bleed, sign fitted in the
safe box); small neon props keyed to alpha (img/el: camera, disco ball, moon). In code (type is allowed): PJS neon words with a white
core + the drink's own tube colour, neon pills, a dark caption rail (80 px, verbatim, hard cuts; captions spell "Aperol").
Audio: bf_isabella (Kokoro) + music t3 + rain bed + neon/bar foley → cues → balance → mix (the music ride, AU7) → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
NE = os.path.join(HERE, "..", "014-three-beans", "sfx")      # the neon strikes + rain bed made for 014 (same look)
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
LY = json.load(open(os.path.join(HERE, "img/layout.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"aperol": {"apparel"}, "margarita": {"margherita"}, "ten": {"10"}, "stool": {"barstool"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper spells some names differently between runs
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LOGO_T = round(B["s07"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
WHO = w("s01", "who"); PHOTO = w("s02", "photo"); BITTER = w("s03", "bitter"); YOU3 = w("s03", "you")
SALT = w("s04", "salt"); DANCING = w("s04", "dancing"); STOOL = w("s05", "stool"); TEN = w("s05", "ten")
VODKA = w("s06", "vodka"); COFFEE = w("s06", "coffee"); HOME = w("s06", "home"); FRIEND = w("s07", "friend")
SIGNS = LY["group"]["signs"]; BEANS = LY["espresso"]["beans"]; STOOLXY = LY["oldfashioned"]["stool"][0]
def hd(lid, rows, t0, t1, x=90, y=235, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)
def ob(i, src, t0, t1, cx, wd, cy, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "cy": cy, "in": "pop"}; d.update(k); return d
def pl(i, src, t0, t1, **k): return dict({"id": i, "kind": "plate", "src": P + src + ".png", "t0": t0, "t1": t1, "in": "none"}, **k)
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves, s0=1.0, p0=(540, 960)): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.03, s0, *p0)] + moves}
def glow(i, t0, t1, x, y, r, col, hole=0.5, soft=1.0): return {"id": i, "kind": "glow", "t0": t0, "t1": t1, "x": x, "y": y, "r": r, "col": col, "hole": hole, "soft": soft}

LAYERS = [
  # s01 hook, frame 0: all five neon signs lit on the wall; each buzzes left→right; YOUR ORDER = WHO YOU ARE readable at once
  pl("p1", "group", 0, C("s02")),
  *[{"id": f"fk{i}", "kind": "flk", "t0": 0, "t1": C("s02"), "x": x, "y": y, "r": 150, "at": round(0.12 + 0.17 * i, 3)} for i, (x, y) in enumerate(SIGNS)],
  hd("h1", [("YOUR ORDER", "wht", 124, 0), ("= WHO", "wht", 146, 0), ("YOU ARE", "wht", 146, 0)], 0, C("s02"), x=90, y=200),   # review: heavier, 1.3×, white
  cam("cam1", 0, C("s02"), ["p1"] + [f"fk{i}" for i in range(5)], [(0.05, C("s02") - 0.1, 1.2, 540, 1030)]),
  # s02 Aperol Spritz: the orange sign; the neon camera pops on "photo" with a 2-frame flash
  pl("p2", "spritz", C("s02"), C("s03"), **{"in": "whip"}),
  tg("t2", "APEROL SPRITZ", C("s02") + 0.02, C("s03"), 540, 262, "org bare", 92),
  ob("cm2", "camera", PHOTO - 0.08, C("s03"), 820, 280, 1040, **{"in": "pop"}),
  {"id": "fl2", "kind": "flash", "t0": PHOTO - 0.04, "t1": PHOTO + 0.2},
  cam("cam2", C("s02"), C("s03"), ["p2", "cm2"], [(C("s02") + 0.05, PHOTO - C("s02") - 0.2, 1.08, 515, 1000), (PHOTO - 0.06, 0.25, 1.0, 540, 960), (PHOTO + 0.3, C("s03") - PHOTO - 0.35, 1.06, 540, 960)]),
  # s03 Negroni (peak 1): whip in; the deep-red sign surges brighter + zoom kick on "you"
  pl("p3", "negroni", C("s03"), C("s04"), **{"in": "whip"}),
  tg("t3", "NEGRONI", C("s03") + 0.02, C("s04"), 540, 262, "red bare", 104),
  glow("g3", YOU3 - 0.04, C("s04"), 515, 830, 520, "255,59,59", 0.35, 0.9),
  cam("cam3", C("s03"), C("s04"), ["p3", "g3"], [(BITTER - 0.06, 0.6, 1.04, 515, 900), (YOU3 - 0.05, 0.1, 1.12, 515, 900), (YOU3 + 0.08, 0.3, 1.07, 515, 900)]),
  # s04 Margarita: lime sign; zoom kick on "salt" to the rim; the neon disco ball spins on for "dancing"
  pl("p4", "margarita", C("s04"), C("s05"), **{"in": "whip"}),
  tg("t4", "MARGARITA", C("s04") + 0.02, C("s05"), 540, 262, "lime bare", 104),
  cam("cam4", C("s04"), C("s05"), ["p4", "ds4"], [(SALT - 0.06, 0.3, 1.12, 515, 560), (DANCING - 0.2, 0.3, 1.0, 540, 960)]),
  ob("ds4", "disco", DANCING - 0.1, C("s05"), 230, 300, 1050, **{"in": "pop", "spin": True}),
  # s05 Old Fashioned (calm contrast): amber rocks glass + bar stool; slow drift, then a push to the stool on "stool"
  pl("p5", "oldfashioned", C("s05"), C("s06"), **{"in": "whip"}),
  tg("t5", "OLD FASHIONED", C("s05") + 0.02, C("s06"), 540, 262, "amb bare", 96),
  glow("g5", STOOL - 0.04, C("s06"), STOOLXY[0], STOOLXY[1] - 60, 330, "255,170,50", 0.4),   # the stool surges on "stool"
  tg("t5b", "10 YRS", TEN - 0.04, C("s06"), 790, 560, "amb", 84),
  cam("cam5", C("s05"), C("s06"), ["p5", "g5"], [(C("s05") + 0.05, STOOL - C("s05") - 0.3, 1.05, 500, 1000), (STOOL - 0.2, 0.5, 1.12, *STOOLXY), (TEN - 0.05, 0.6, 1.08, 540, 960)]),
  # s06 Espresso Martini (peak 2): the three beans glow one by one; push to the beans; the neon moon sets on "home"
  pl("p6", "espresso", C("s06"), C("s07"), **{"in": "whip"}),
  tg("t6", "ESPRESSO MARTINI", C("s06") + 0.02, C("s07"), 540, 262, "cof bare", 88),
  *[glow(f"gb{i}", t - 0.04, C("s07"), x, y, 170, "255,200,120", 0.32) for i, (t, (x, y)) in enumerate(zip((w("s06", "martini") + 0.3, VODKA, COFFEE), BEANS))],
  ob("mn6", "moon", HOME - 0.08, C("s07"), 800, 210, 1060, **{"in": "set"}),
  cam("cam6", C("s06"), C("s07"), ["p6", "gb0", "gb1", "gb2", "mn6"], [(C("s06") + 0.1, 1.0, 1.05, 540, 900), (VODKA - 0.04, 0.04, 2.6, *BEANS[1]), (VODKA + 0.8, 0.04, 1.0, 540, 960), (HOME - 0.3, 0.4, 1.03, 540, 960)]),
  # s07 button: the five-sign wall again (frame-0 echo), pulling back; logo
  pl("p7", "group", C("s07"), END, **{"in": "whip"}),
  *[{"id": f"fq{i}", "kind": "flk", "t0": C("s07"), "t1": END, "x": x, "y": y, "r": 150, "at": round(FRIEND + 0.1 * i, 3)} for i, (x, y) in enumerate(SIGNS)],
  hd("h7", [("SEND THIS TO", "wht", 92, 0), ("THE FRIEND", "hot", 112, 0), ("YOU THOUGHT OF", "wht", 92, 0)], C("s07"), END, x=90, y=230, solid=True),
  cam("cam7", C("s07"), END, ["p7"] + [f"fq{i}" for i in range(5)], [(C("s07") + 0.05, END - C("s07") - 0.1, 1.12, 540, 1030)], s0=1.0, p0=(540, 1030)),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T, "t1": END, "cx": 540, "cy": 1420, "wd": 170},
]

SFX = [
  (0.0, f"{NE}/neon-on.wav", -15),                                        # hook spike: the wall buzzes on
  (0.0, f"{NE}/rain-bed.wav", -33),                                       # texture: rain in the alley (whole reel)
  (C("s02") + 0.02, f"{NE}/neon-on2.wav", -19),                           # the spritz sign strikes
  (PHOTO - 0.06, f"{FK}/elx-camera-shutter.wav", -13),                    # accent 1: the shutter
  (C("s03") + 0.02, f"{NE}/neon-on3.wav", -19),
  (YOU3 - 0.05, f"{NE}/neon-on.wav", -13),                                # accent 2 (peak 1): the red surge
  (C("s04") + 0.02, f"{NE}/neon-on2.wav", -20),
  (SALT - 0.05, f"{FK}/elx-salt-shaker-snap.wav", -16),                   # texture: salt rattle
  (C("s05") + 0.02, f"{NE}/neon-on3.wav", -21),
  (C("s05") + 0.35, f"{FK}/elx-ice-clink.wav", -17),                      # ice in the rocks glass
  (C("s06") + 0.02, f"{FK}/elx-lights-click.wav", -18),
  (COFFEE - 0.3, f"{FK}/elx-espresso-steam.wav", -12),                    # HERO (peak 2): the espresso hiss around "coffee"
  (C("s07") + 0.02, f"{FK}/elx-glass-clink.wav", -20),                    # the wall returns
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(19.04 - (HOME - M0), 3)              # t3's strongest hit (19.04 s) lands on "home"
MUSIC = [(M0, C("s03"), -19),                                            # ENTERS → BED
         (C("s03"), C("s05"), -15),                                      # LIFT (peaks 1 + the dancing)
         (C("s05"), B["s05"][1] + 0.05, -23),                            # THIN: the calm Old Fashioned
         (B["s05"][1] + 0.05, B["s06"][0] + 0.05, -34),                  # the dip: the music falls away in the gap before the reveal (AU3)
         (B["s06"][0] + 0.05, B["s06"][1] + 0.05, -14),                  # → FULL under the Espresso Martini
         (B["s06"][1] + 0.05, C("s07") + 0.05, -6),                      # the late-gap swell after "home"
         (C("s07") + 0.05, LOGO_T, -15)]                                 # the button; hard out on the logo
XF = 0.08

# ---- captions: a dark neon rail, 80 px, verbatim script text on the narrator's word stamps; chunks ≤ 18 chars; hard cuts in and out;
# words are dim until spoken (hard step); the stressed word glows amber. Hidden where display type shows the same content words (13 §6).
CAP_Y, CAP_MAX = 1360, 13
RAIL_HIDE = {"s01", "s07"}   # the hook and the button are on the headline   # the hook is on the headline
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
    for i in range(1, len(out)):   # a chunk lands up to 0.3 s before its first word (after the previous chunk's last word)
        if out[i]["lid"] == out[i - 1]["lid"]: out[i]["t0"] = round(max(out[i - 1]["words"][-1]["e"] + 0.02, out[i]["t0"] - 0.3), 3)
    dwords = lambda t: set(re.findall(r"[a-z0-9'-]+", t.lower()))
    heads = [(l["t0"], l["t1"], dwords(" ".join(r[0] for r in l["rows"]))) for l in LAYERS if l["kind"] == "head"]
    heads += [(l["t0"], l["t1"], dwords(l["text"])) for l in LAYERS if l["kind"] == "tab" and l.get("size", 46) >= 58]
    STOP = {"a", "the", "an", "and", "is", "of", "to", "so", "it's", "in", "with", "it"}
    def shown(c):   # hidden when every content word is on screen in display type (13 §6)
        ws = {re.sub(r"[^a-z0-9'-]", "", x["w"].lower()) for x in c["words"]} - STOP
        on = set().union(*[hw for h0, h1, hw in heads if h0 < c["words"][-1]["e"] and h1 > c["t0"]])
        return bool(ws) and ws <= on
    out = [c for c in out if not shown(c)]
    ids = [l["id"] for l in TL["lines"]]
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        k = ids.index(c["lid"]); nxl = C(ids[k + 1]) if k + 1 < len(ids) else UNTIL   # never past the next spoken line's cut
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T, nxl), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

GLOW = {"wht": "255,240,230", "": "255,59,59", "hot": "255,181,71", "org": "255,122,26", "red": "255,40,40", "lime": "150,240,70", "amb": "255,170,50", "cof": "220,160,100"}
CSS = """@font-face{font-family:PJS;src:url(assets/PlusJakartaSans-latin.woff2) format('woff2');font-weight:200 800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#16121B}
.lay{position:absolute;inset:0;visibility:hidden}.lay.top{z-index:5}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;top:0;width:1080px;height:1920px}
.ow{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%}
.tb{display:inline-block;font:300 46px/1.02 PJS,sans-serif;letter-spacing:.01em;color:#FFF3EE;white-space:nowrap;padding:4px 10px}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:6px}
.tg{position:absolute;transform:translate(-50%,-50%)}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 22px;padding:10px 30px 16px;border-radius:22px;background:rgba(14,11,18,.72)}
.cap .cw{font:400 112px/1.1 PJS,sans-serif;color:#FFF3EE;opacity:1;white-space:nowrap;text-shadow:0 0 3px #fff,0 0 14px rgba(255,59,59,.75)}
.cap .cw.hot{color:#FFF6E0;text-shadow:0 0 3px #fff,0 0 14px #FFB547,0 0 30px rgba(255,181,71,.8)}
#grain{position:absolute;inset:-50%;opacity:.07;mix-blend-mode:overlay;background:url(assets/grain.png);pointer-events:none;z-index:7}
.lay.gl{z-index:4;mix-blend-mode:screen}.glo{position:absolute;border-radius:50%}
.lay.fk{z-index:2}.fko{position:absolute;border-radius:50%;opacity:0;background:radial-gradient(circle,rgba(14,11,18,.92) 30%,rgba(14,11,18,0) 70%)}
.lay.fl{z-index:8}.lay.fl div{position:absolute;inset:0;background:#fff;opacity:0}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 55%,rgba(8,6,10,.5));pointer-events:none;z-index:4}"""
CSS += f"\n.tb{{text-shadow:0 0 4px #fff,0 0 14px rgb({GLOW['']}),0 0 34px rgb({GLOW['']}),0 0 70px rgba({GLOW['']},.55)}}" + \
       "".join(f"\n.tb.{k}{{text-shadow:0 0 4px #fff,0 0 14px rgb({v}),0 0 34px rgb({v}),0 0 70px rgba({v},.55)}}" for k, v in GLOW.items() if k) + \
       "\n.tb.hot,.tg .tb.bare{font-weight:400}.tb.wht{font-weight:600;color:#fff}"

def obj_box(l):
    W, H = size(l["src"]); wd = l["wd"]; ht = wd * H / W
    return l["cx"] - wd / 2, l["cy"] - ht / 2, wd, ht

def tab(text, cls="", size=46, rot=0):
    return f'<span class="tb {cls}" style="font-size:{size}px;transform:rotate({rot}deg)">{text}</span>'

def html():
    parts = []
    for l in LAYERS:
        if l["t0"] >= UNTIL: continue
        k = l["kind"]; n0 = len(parts)
        if k == "plate":
            parts.append(f'<div class="lay pl" id="{l["id"]}"><div class="pw"><img class="pb" src="assets/{os.path.basename(l["src"])}"></div></div>')
        elif k == "obj":
            x, y, wd, ht = obj_box(l)
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px"><img class="ob" src="assets/{os.path.basename(l["src"])}"></div></div></div>')
        elif k == "head":
            rows = "".join(tab(t, c, s, r) for t, c, s, r in l["rows"])
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="hd" style="left:{l["x"]}px;top:{l["y"]}px">{rows}</div></div>')
        elif k == "tab":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="tg" style="left:{l["x"]}px;top:{l["y"]}px">{tab(l["text"], l.get("cls", ""), l.get("size", 46), l.get("rot", 0))}</div></div>')
        elif k == "glow":
            c = l["col"]
            parts.append(f'<div class="lay gl" id="{l["id"]}"><div class="glo" style="left:{l["x"] - l["r"]}px;top:{l["y"] - l["r"]}px;width:{2 * l["r"]}px;height:{2 * l["r"]}px;opacity:{l["soft"]};background:radial-gradient(circle,rgba({c},0) 0%,rgba({c},.2) {l["hole"] * 50:.0f}%,rgba({c},.58) {l["hole"] * 100:.0f}%,rgba({c},.16) {l["hole"] * 100 + 22:.0f}%,rgba({c},0) 95%)"></div></div>')
        elif k == "flk":
            parts.append(f'<div class="lay fk" id="{l["id"]}"><div class="fko" style="left:{l["x"] - l["r"]}px;top:{l["y"] - l["r"] * 1.6:.0f}px;width:{2 * l["r"]}px;height:{l["r"] * 3.2:.0f}px"></div></div>')
        elif k == "flash":
            parts.append(f'<div class="lay fl" id="{l["id"]}"><div></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "moves", "ids", "at", "spin", "solid")} for l in LAYERS if l["t0"] < UNTIL])
    js = """
const tl = gsap.timeline({paused: true});
const flick = (x, t) => [[0, 0], [0.001, .9], [0.04, .15], [0.08, 1], [0.11, .4], [0.15, 1]].forEach(([d, o]) => tl.set(x, {opacity: o}, Math.max(0, t + d)));   // a neon tube striking
const CFG = %s; const END = %s; const CAPS = %s;
for (const l of CFG) {
  const el = document.getElementById(l.id); const t1 = Math.min(l.t1, END);
  tl.set(el, {visibility: 'visible'}, l.t0); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1);
  if (l.kind === 'plate') {
    const pw = el.querySelector('.pw');
    if (l.in === 'whip') { tl.fromTo(pw, {xPercent: 22, scale: 1.12, filter: 'blur(10px)'}, {xPercent: 0, scale: 1, filter: 'blur(0px)', duration: 0.2, ease: 'expo.out', immediateRender: false}, l.t0); }   // a hard whip: the new sign is on screen at once
    tl.fromTo(el.querySelector('.pb'), {scale: 1}, {scale: 1.04, duration: Math.max(0.5, t1 - l.t0), ease: 'none', immediateRender: false}, l.t0);   // slow push on wet brick
  }
  if (l.kind === 'obj') {
    const im = el.querySelector('.ow');
    if (l.in === 'pop') tl.fromTo(im, {scale: 1.35}, {scale: 1, duration: 0.25, ease: 'expo.out', immediateRender: false}, l.t0);   // solid from its first frame
    if (l.in === 'set') tl.fromTo(im, {y: -120, scale: 1.1}, {y: 0, scale: 1, duration: 0.4, ease: 'power3.out', immediateRender: false}, l.t0);
    flick(el.querySelector('.ob'), l.t0 + 0.02);
    if (l.spin) tl.fromTo(im, {rotation: -25}, {rotation: 25, duration: Math.max(0.5, t1 - l.t0), ease: 'none', immediateRender: false}, l.t0);
  }
  if (l.kind === 'head') {
    const ls = el.querySelectorAll('.tb');
    if (l.t0 === 0 || l.solid) ls.forEach(x => tl.fromTo(x, {scale: 1.04}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0));   // lit from the first frame
    else ls.forEach((x, i) => flick(x, l.t0 + i * (l.stagger || 0)));
  }
  if (l.kind === 'tab') flick(el.querySelector('.tb'), l.t0);
  if (l.kind === 'flk') { const d = el.firstElementChild; [[0, .85], [0.05, .2], [0.09, .8], [0.14, 0]].forEach(([dt, o]) => tl.set(d, {opacity: o}, l.at + dt)); }   // the sign buzzes (dips and relights)
  if (l.kind === 'flash') { const d = el.firstElementChild; tl.set(d, {opacity: 1}, l.t0); tl.set(d, {opacity: .95}, l.t0 + 0.034); tl.set(d, {opacity: .55}, l.t0 + 0.067); tl.set(d, {opacity: .25}, l.t0 + 0.1); tl.set(d, {opacity: 0}, l.t0 + 0.134); }   // a full-frame camera flash
  if (l.kind === 'cam') { const els = l.ids.map(i => document.getElementById(i)).filter(Boolean);
    l.moves.forEach(([t, d, s, px, py]) => tl.to(els, {scale: s, x: (1 - s) * (px - 540), y: (1 - s) * (py - 960), transformOrigin: '50%% 50%%', duration: d, ease: 'power2.inOut'}, t)); }
  if (l.kind === 'glow') { const g = el.firstElementChild; flick(g, l.t0); tl.fromTo(g, {scale: 0.9}, {scale: 1.06, duration: 0.6, ease: 'sine.inOut', yoyo: true, repeat: Math.max(1, Math.floor((t1 - l.t0) / 0.6) - 1), immediateRender: false}, l.t0 + 0.15); }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // hard cuts: the chunk is up at once; each word lights fully on its stamp
  const el = document.getElementById(c.id), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); if (c.t1 < END) tl.set(el, {visibility: 'hidden'}, c.t1);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS))
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{" hot" if x["hot"] else ""}">{x["w"]}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>024 order says you</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{UNTIL}">
{chr(10).join(parts)}
<div id="vig"></div><div id="grain"></div>
{caps}
</div>
<script>{js}</script>
</body></html>"""

def build():
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
    shutil.copy(os.path.join(SH, "fonts/PlusJakartaSans-latin.woff2"), a)
    for s in {l["src"] for l in LAYERS if "src" in l and l["t0"] < UNTIL}:
        shutil.copy(os.path.join(HERE, s), a)
    page = html(); open(os.path.join(comp, "index.html"), "w").write(page)
    missing = sorted({m for m in re.findall(r'src="assets/([^"]+)"', page) if not os.path.exists(os.path.join(a, m))})
    if missing: sys.exit("missing assets: " + ", ".join(missing))

VOGAIN = {"s06": 4.0, "s05": -1.5}   # the Espresso Martini read lifts over the calm Old Fashioned (AU3 lift, AU4)   # the Espresso Martini line is the strongest read (AU4)
def cues():
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": VOGAIN.get(x["id"], 0), "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t3-generator-upbeat.mp3")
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
