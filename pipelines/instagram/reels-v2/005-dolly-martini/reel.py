#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 005 dolly-martini (Aperitivo poster look; engine from 002–004) in HyperFrames.
Layers per beat: a clip or a plate (free web-UI Cappiello-style still) with a camera move and zoom kicks, plate parts revealed
on their words (clip-path), headlines (Anton, cream with a red litho offset, `paste` entrance: drop and settle), label tags
with leader lines and arrows (lines in code, allowed). Engine and timeline INLINE. Audio: voice A (af_heart) + music t1 +
foley → out/cues.json → audio_balance --fix → mix.py → gates. Captions: poster type (cream on a red litho band)."""
import json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
def w(lid, word, n=1, end=False):
    s, e = next(c["speech"] for c in TL["lines"] if c["id"] == lid)
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() == word]
    return ws[n - 1]["e" if end else "s"]
L = {c["id"]: c["speech"] for c in TL["lines"]}
B = dict(L)

BLACK, CREAM, RED, ORANGE, YELLOW = "#0F0D0B", "#F4E7C9", "#D8352A", "#EE8A2A", "#F5C842"
LOGO_T = round(B["b09"][1] + 0.25, 3)            # sonic logo right after the last word
LOGO_AUDIBLE = 0.79                              # logo-a-clink.wav is audible from 0.16 s to 0.79 s (> -45 dBFS)
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)     # hard end 0.25 s after the logo rings out (S5/AU6)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)       # each beat's cut lands just before its first word
LAYERS = [
  # b01 hook: the three pours (Kling clip); THAT'S A DIRTY MARTINI. readable on frame 0
  {"id": "c0", "kind": "clip", "src": "clips/frame0.mp4", "t0": 0, "t1": C("b01b")},
  {"id": "h0", "kind": "head", "t0": 0.0, "t1": w("b01b", "country") - 0.05, "x": 60, "y": 200, "wd": 960, "align": "center", "size": 132, "html": "<span class='ln'>THAT'S A</span><span class='ln a'>DIRTY MARTINI.</span>"},
  {"id": "l0a", "kind": "label", "t0": w("b01", "vodka"), "t1": C("b01b"), "text": "VODKA", "x": 60, "y": 500, "line": [180, 590, 240, 760], "big": True},
  {"id": "l0b", "kind": "label", "t0": w("b01", "tea"), "t1": C("b01b"), "text": "TEA", "x": 840, "y": 930, "line": [900, 930, 880, 830], "big": True},
  {"id": "l0c", "kind": "label", "t0": w("b01", "pickle"), "t1": C("b01b"), "text": "PICKLE JUICE", "x": 520, "y": 1190, "line": [760, 1290, 820, 1440], "big": True},
  # b01b the finished drink + a generic cookbook; DOLLY PARTON'S DIRT ROAD MARTINI (no likeness anywhere)
  {"id": "p1", "kind": "plate", "src": "img/raw/drink.png", "t0": C("b01b"), "t1": C("b02"), "s0": 1.06, "s1": 1.12, "origin": "50% 62%", "kicks": [(w("b01b", "dolly") - 0.04, 1.12, "50% 60%")]},
  {"id": "h1", "kind": "head", "t0": w("b01b", "country"), "t1": C("b02"), "x": 60, "y": 200, "wd": 960, "align": "center", "size": 104, "html": "<span class='ln sm'>COUNTRY SINGER</span><span class='ln'>DOLLY PARTON'S</span><span class='ln a'>DIRT ROAD MARTINI</span>", "stagger": w("b01b", "dolly") - w("b01b", "country")},
  # b02 a normal one: vodka · vermouth · olive brine, each revealed on its word
  {"id": "h2", "kind": "head", "t0": B["b02"][0], "t1": C("b03"), "x": 60, "y": 220, "wd": 960, "align": "center", "size": 120, "html": "<span class='ln'>A NORMAL</span><span class='ln a'>DIRTY MARTINI</span>", "stagger": 0.25},
  {"id": "p2", "kind": "plate", "src": "img/raw/three.png", "t0": C("b02"), "t1": C("b03"), "s0": 1.0, "s1": 1.02, "origin": "50% 70%",
   "kicks": [(w("b02", "vodka") - 0.04, 1.7, "25% 68%"), (w("b02", "vermouth") - 0.04, 1.7, "49% 68%"), (w("b02", "olive") - 0.04, 1.7, "74% 75%")]},
  {"id": "l2a", "kind": "label", "t0": w("b02", "vodka"), "t1": w("b02", "vermouth") - 0.06, "text": "VODKA", "x": 380, "y": 1040, "line": [460, 1110, 266, 1305]},
  {"id": "l2b", "kind": "label", "t0": w("b02", "vermouth"), "t1": w("b02", "olive") - 0.06, "text": "VERMOUTH", "x": 640, "y": 1000, "line": [720, 1070, 533, 1305]},
  {"id": "l2c", "kind": "label", "t0": w("b02", "brine"), "t1": C("b03"), "text": "OLIVE BRINE", "x": 620, "y": 1150, "line": [790, 1230, 800, 1440]},
  # b03 her recipe swaps two of those: the whole row, arrows at the two that change
  {"id": "p3", "kind": "plate", "src": "img/raw/three.png", "t0": C("b03"), "t1": C("b04"), "s0": 1.0, "s1": 1.05, "origin": "50% 65%", "kicks": [(w("b03", "two") - 0.04, 1.12, "62% 68%")]},
  {"id": "h3", "kind": "head", "t0": w("b03", "swaps"), "t1": C("b04"), "x": 60, "y": 220, "wd": 960, "align": "center", "size": 150, "html": "<span class='ln'>2 <span class='a'>SWAPS</span></span>"},
  {"id": "a3", "kind": "arrows", "t0": w("b03", "two"), "t1": C("b04"), "gap": 0.12, "list": [[540, 640, 540, 860], [900, 640, 900, 860]]},
  # b04 vermouth → unsweetened tea
  {"id": "p4", "kind": "plate", "src": "img/raw/teajug.png", "t0": C("b04"), "t1": C("b04b"), "s0": 1.08, "s1": 1.13, "origin": "50% 62%", "kicks": [(w("b04", "vermouth") - 0.04, 1.1, "50% 60%")]},
  {"id": "h4", "kind": "head", "t0": B["b04"][0], "t1": C("b04b"), "x": 60, "y": 220, "wd": 960, "align": "center", "size": 120, "html": "<span class='ln'><s>VERMOUTH</s></span><span class='ln a'>&rarr; TEA</span>", "stagger": w("b04", "vermouth") - B["b04"][0]},
  {"id": "l4", "kind": "label", "t0": w("b04", "unsweetened"), "t1": C("b04b"), "text": "UNSWEETENED TEA", "x": 60, "y": 1330, "line": [240, 1330, 380, 1180]},
  # b04b a bitter taste
  {"id": "p4b", "kind": "plate", "src": "img/raw/teaglass.png", "t0": C("b04b"), "t1": C("b05"), "s0": 1.0, "s1": 1.08, "origin": "50% 62%", "filter": "sepia(0.35) brightness(1.95) saturate(1.35)"},
  {"id": "h4b", "kind": "head", "t0": w("b04b", "bitter"), "t1": C("b05"), "x": 60, "y": 220, "wd": 960, "align": "center", "size": 150, "html": "<span class='ln a'>BITTER</span>"},
  # b05 olive brine → brine from giardiniera (peak 1)
  {"id": "p5", "kind": "plate", "src": "img/raw/jar.png", "t0": C("b05"), "t1": C("b06"), "s0": 1.4, "s1": 1.45, "origin": "50% 10%", "kicks": [(w("b05", "giardiniera") - 0.04, 1.15, "50% 62%"), (w("b05b", "vegetables") - 0.04, 1.3, "50% 40%")]},
  {"id": "h5", "kind": "head", "t0": B["b05"][0], "t1": C("b05b"), "x": 60, "y": 220, "wd": 960, "align": "center", "size": 112, "html": "<span class='ln'><s>OLIVE BRINE</s></span><span class='ln a'>&rarr; PICKLE BRINE</span>", "stagger": w("b05", "uses") - B["b05"][0]},
  {"id": "l5", "kind": "label", "t0": w("b05", "giardiniera"), "t1": C("b06"), "text": "GIARDINIERA", "x": 70, "y": 1330, "line": [240, 1330, 380, 1180]},
  {"id": "h5b", "kind": "head", "t0": w("b05b", "pickled"), "t1": C("b06"), "x": 60, "y": 220, "wd": 960, "align": "center", "size": 112, "html": "<span class='ln'>ITALIAN</span><span class='ln a'>PICKLED VEGETABLES</span>"},
  # b06 so it tastes like a dirty martini, but more sour and a little spicy
  {"id": "p6", "kind": "plate", "src": "img/raw/drink.png", "t0": C("b06"), "t1": C("b07"), "s0": 1.35, "s1": 1.45, "origin": "50% 62%", "kicks": [(w("b06", "sour") - 0.04, 1.15, "50% 60%"), (w("b06", "spicy") - 0.04, 1.25, "50% 58%")]},
  {"id": "h6a", "kind": "head", "t0": B["b06"][0], "t1": w("b06", "sour") - 0.05, "x": 60, "y": 220, "wd": 960, "align": "center", "size": 120, "html": "<span class='ln'>STILL A</span><span class='ln a'>DIRTY MARTINI</span>", "stagger": 0.2},
  {"id": "f6", "kind": "flash", "t0": w("b06", "spicy") - 0.02, "t1": w("b06", "spicy") + 0.45},
  {"id": "h6", "kind": "head", "t0": w("b06", "sour"), "t1": C("b07"), "x": 60, "y": 220, "wd": 960, "align": "center", "size": 150, "html": "<span class='ln'>SOUR</span><span class='ln a'>+ SPICY</span>", "stagger": w("b06", "spicy") - w("b06", "sour")},
  # b07 stir equal parts vodka and tea with ice, plus a spoonful of brine (the spec)
  {"id": "p7", "kind": "plate", "src": "img/raw/stir.png", "t0": C("b07"), "t1": C("b07b"), "s0": 1.0, "s1": 1.06, "origin": "50% 62%", "kicks": [(w("b07", "stir") - 0.04, 1.15, "50% 70%"), (w("b07", "tea") - 0.04, 1.3, "45% 72%"), (w("b07a", "brine") - 0.04, 1.18, "50% 60%")]},
  {"id": "h7", "kind": "head", "t0": w("b07", "vodka"), "t1": C("b07b"), "x": 60, "y": 200, "wd": 960, "align": "center", "size": 104, "html": "<span class='ln'>60 ML VODKA</span><span class='ln'>60 ML TEA</span><span class='ln a'>7 ML BRINE</span>", "stagger": [0, w("b07", "tea") - w("b07", "vodka"), w("b07a", "spoonful") - w("b07", "vodka")]},
  {"id": "l7", "kind": "label", "t0": w("b07", "stir"), "t1": C("b07b"), "text": "STIR WITH ICE", "x": 640, "y": 1180, "line": [800, 1250, 560, 1360]},
  # b07b then strain it over fresh ice (peak 2, hero)
  {"id": "p7b", "kind": "plate", "src": "img/raw/strain.png", "t0": C("b07b"), "t1": C("b08"), "s0": 1.0, "s1": 1.1, "origin": "50% 66%"},
  # b08 an olive and a few pieces from the jar
  {"id": "p8", "kind": "plate", "src": "img/raw/pick.png", "t0": C("b08"), "t1": C("b09"), "s0": 1.0, "s1": 1.06, "origin": "50% 50%", "kicks": [(w("b08", "pieces") - 0.04, 1.15, "50% 50%")]},
  {"id": "h8", "kind": "head", "t0": w("b08", "olive"), "t1": C("b09"), "x": 60, "y": 220, "wd": 960, "align": "center", "size": 130, "html": "<span class='ln'>+ OLIVE</span><span class='ln a'>+ PICKLED VEG</span>", "stagger": w("b08", "pieces") - w("b08", "olive")},
  # b09 send it (callback to the finished drink)
  {"id": "c9", "kind": "clip", "src": "clips/frame0-long.mp4", "t0": C("b09"), "t1": END},
  {"id": "h9", "kind": "head", "t0": w("b09", "friend"), "t1": END, "x": 60, "y": 200, "wd": 960, "align": "center", "size": 104, "html": "<span class='ln'>SEND IT TO YOUR</span><span class='ln a'>DIRTY-MARTINI FRIEND</span>", "stagger": w("b09", "dirty") - w("b09", "friend")},
  {"id": "g9", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T + 0.16, "t1": END, "cx": 540, "cy": 610, "wd": 190},
]
SFX = [  # (t, file, dB) — real recordings + approved ElevenLabs effects; ≤ 2 uses per file (AU5)
  (0.02, f"{FK}/elx-pour-splash.wav", -13),                       # hook: the pours
  (w("b02", "vodka") - 0.04, f"{FK}/elx-bottle-set.wav", -17),     # accent 1: the bottle lands
  (C("b04") + 0.02, f"{FK}/elx-page-flip.wav", -26),              # texture: a page turns to the recipe
  (w("b05", "giardiniera") - 0.1, f"{FK}/elx-jar-pop.wav", -15),   # accent 2: the jar lid
  (C("b07") + 0.05, f"{FK}/elx-bar-spoon-stir.wav", -21),         # texture: stirring
  (w("b07b", "fresh") - 0.06, f"{FK}/elx-ice-drop-glass.wav", -11), # HERO: over fresh ice
  (w("b07b", "strain") - 0.02, f"{FK}/elx-pour-splash.wav", -20),  # the strain
  (w("b08", "olive") - 0.03, f"{FK}/glass-clink.wav", -18),        # accent 3: the pick taps the glass
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -10), # sonic logo
]
FRESH = w("b07b", "fresh")
M0 = round(max(B["b01"][1] + 0.15, FRESH - 32.89), 3)          # t1's strongest hit (32.89 s in the track) lands on "fresh"
MF = round(32.89 - (FRESH - M0), 3)
MUSIC = [  # ENTERS under b01b → BED at the swaps → LIFT at the stranger swap (peak 1) → BED on the taste → THIN under the numbers → FULL on "fresh ice" → BED → HARD OUT
  (M0, C("b03"), -18), (C("b03"), C("b05"), -15), (C("b05"), C("b06"), -12), (C("b06"), C("b07"), -15), (C("b07"), FRESH - 0.06, -24),
  (FRESH - 0.06, C("b09"), -8), (C("b09"), B["b09"][1] + 0.05, -14)]
XF = 0.08   # crossfade at each level change (same track time, linear fades sum flat)

# ---- kinetic captions: poster type (005 experiment). Verbatim script text on the narrator's word stamps; phrase chunks
# (≤ 22 chars, one line) on a cream litho band with a red offset; the phrase shows faded to read ahead, each word lands on its onset, the
# active word turns red, the line's stressed word stays red. Hidden on b01/b01b (the title carries them) and wherever
# display type shows the same words (13 §6).
CAP_Y, CAP_MAX = 1470, 22
RAIL_HIDE = {"b01", "b01b"}
def stress_words():
    out = {}
    for row in open(os.path.join(HERE, "script.md")).read().splitlines():
        m = re.match(r"\| (b\d\d\w?) \| [^|]+ \| (.+?) \|", row)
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
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(ws[0]["s"] - 0.06, 3), "words": ws} for i, (lid, ws) in enumerate(chunks)]
    heads = [(l["t0"], l["t1"], set(re.findall(r"[a-z']+", re.sub(r"<[^>]+>", " ", l["html"]).lower()))) for l in LAYERS if l["kind"] == "head"]
    def shown(c):
        ws = {re.sub(r"[^a-z']", "", x["w"].lower()) for x in c["words"]}
        return any(h0 < c["words"][-1]["e"] and h1 > c["t0"] and ws <= hw for h0, h1, hw in heads)
    out = [c for c in out if not shown(c)]
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T + 0.14), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:Anton;src:url(assets/Anton.woff2) format('woff2');font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0F0D0B}
.lay{position:absolute;inset:0;visibility:hidden}.lay.top{z-index:5}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.h{position:absolute;font:400 120px/1.0 Anton,sans-serif;color:#F4E7C9;text-transform:uppercase;letter-spacing:1px;text-shadow:7px 7px 0 #D8352A}
.h .ln{display:block}.h .a{color:#F5C842}.h .sm{font-size:.55em;letter-spacing:6px;color:#F4E7C9;text-shadow:4px 4px 0 #D8352A;margin-bottom:6px}
.h s{text-decoration:none;position:relative;color:#bfb39a}.h s:after{content:"";position:absolute;left:-4%;right:-4%;top:52%;height:.09em;background:#D8352A;transform:rotate(-3deg)}
.pill{position:absolute;font:400 44px/1 Anton,sans-serif;letter-spacing:2px;color:#0F0D0B;background:#F4E7C9;padding:12px 20px 10px;white-space:nowrap;box-shadow:5px 5px 0 #D8352A}
svg.ln{position:absolute;inset:0}
.pill.big{font-size:66px;padding:14px 24px 12px;box-shadow:7px 7px 0 #D8352A}
.fl{position:absolute;inset:0;background:#D8352A;mix-blend-mode:screen;opacity:0}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 18px;padding:12px 26px 8px;background:#F4E7C9;box-shadow:7px 7px 0 #D8352A;transform:rotate(-1.2deg)}
.cap .cw{font:400 76px/1.1 Anton,sans-serif;letter-spacing:1px;text-transform:uppercase;color:#0F0D0B;opacity:0;display:inline-block;white-space:nowrap}
.cap .cw.hot{color:#D8352A}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(0,0,0,.4));pointer-events:none}
#grain{position:absolute;inset:-50%;opacity:.09;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none}"""

def html():
    parts = []
    for l in LAYERS:
        if l["t0"] >= UNTIL: continue
        if l["kind"] == "clip":
            parts.append(f'<video id="{l["id"]}" class="clip" src="assets/{os.path.basename(l["src"])}" data-start="{l["t0"]:.3f}" data-duration="{min(l["t1"], UNTIL) - l["t0"]:.3f}" muted playsinline></video>')
        elif l["kind"] == "plate":
            cl = f' style="clip-path:{l["clip"]}"' if l.get("clip") else ""
            parts.append(f'<div class="lay" id="{l["id"]}"{cl}><div class="kk" style="position:absolute;inset:0"><div class="mv" style="position:absolute;inset:0;transform-origin:{l.get("origin","50% 50%")}"><img src="assets/{os.path.basename(l["src"])}" style="position:absolute;left:0;top:0;width:1080px;height:1920px;{('filter:' + l['filter']) if l.get('filter') else ''}"></div></div></div>')
        elif l["kind"] == "flash":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="fl"></div></div>')
        elif l["kind"] == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        elif l["kind"] == "head":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="h" style="left:{l["x"]}px;top:{l["y"]}px;width:{l["wd"]}px;text-align:{l.get("align","center")};font-size:{l["size"]}px">{l["html"]}</div></div>')
        elif l["kind"] == "label":
            a, b, c, d = l["line"]
            parts.append(f'<div class="lay top" id="{l["id"]}"><svg class="ln" viewBox="0 0 1080 1920"><line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{CREAM}" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/><circle cx="{c}" cy="{d}" r="11" fill="{ORANGE}" stroke="{CREAM}" stroke-width="4"/></svg><div class="pill{' big' if l.get('big') else ''}" style="left:{l["x"]}px;top:{l["y"]}px">{l["text"]}</div></div>')
        elif l["kind"] == "arrows":
            sw, hd = (30, 58) if l.get("big") else (22, 42); col = RED if l.get("blocked") else ORANGE; g = []
            for i, (x1, y1, x2, y2) in enumerate(l["list"]):
                import math
                ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
                bar = f'<rect x="-6" y="{-hd}" width="12" height="{hd * 2}" rx="6" fill="{CREAM}" class="stop"/>' if l.get("blocked") else ""
                g.append(f'<g class="ar"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" style="filter:drop-shadow(0 5px 0 rgba(30,39,58,.7))"/>'
                         f'<g transform="translate({x2},{y2}) rotate({ang:.1f})"><path class="hd" d="M{-hd},{-hd * 0.8} L4,0 L{-hd},{hd * 0.8} Z" fill="{col}" stroke="{CREAM}" stroke-width="4" stroke-linejoin="round"/>{bar}</g></g>')
            parts.append(f'<div class="lay top" id="{l["id"]}"><svg class="ln" viewBox="0 0 1080 1920">{"".join(g)}</svg></div>')
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "s0", "s1", "stagger", "kicks", "gap", "lift", "blocked", "paste", "noiris")} for l in LAYERS if l["t0"] < UNTIL])
    js = """
const tl = gsap.timeline({paused: true}); const CFG = %s; const END = %s; const CAPS = %s;
for (const l of CFG) {
  const el = document.getElementById(l.id); const t1 = Math.min(l.t1, END);
  if (l.kind === 'clip') continue;   // the engine plays <video class="clip"> by data-start/duration
  tl.set(el, {visibility: 'visible'}, l.t0); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1);
  if (l.kind === 'plate') {
    const mv = el.querySelector('.mv');
    tl.fromTo(mv, {scale: l.s0, y: l.lift || 0}, {scale: l.s1, y: 0, duration: t1 - l.t0, ease: 'sine.inOut', immediateRender: false}, l.t0);
    if (l.paste) tl.fromTo(mv, {y: -60, rotation: -2, opacity: 0}, {y: 0, rotation: 0, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);   // paste: drop and settle
    else if (l.t0 > 0 && !l.noiris) tl.fromTo(el.querySelector('.kk'), {y: -40}, {y: 0, duration: 0.24, ease: 'back.out(2)', immediateRender: false}, l.t0);   // poster cut: the new sheet drops in
    (l.kicks || []).forEach(([t, sc, o]) => { if (t < t1) tl.fromTo(el.querySelector('.kk'), {scale: 1, transformOrigin: o}, {scale: sc, transformOrigin: o, duration: 0.18, ease: 'back.out(2.2)', immediateRender: false}, t); });
  }
  if (l.kind === 'head') {
    const ls = el.querySelectorAll('.ln');
    if (l.t0 === 0) { ls.forEach(x => tl.fromTo(x, {scale: 1.06}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0)); }   // the hook reads on frame 0
    else ls.forEach((x, i) => { const d = Array.isArray(l.stagger) ? (l.stagger[i] || 0) : i * (l.stagger || 0); tl.set(x, {opacity: 0}, l.t0); tl.fromTo(x, {y: -50, rotation: -2, opacity: 0}, {y: 0, rotation: 0, opacity: 1, duration: 0.28, ease: 'back.out(2.2)', immediateRender: false}, l.t0 + d); });   // paste
  }
  if (l.kind === 'flash') { tl.fromTo(el.firstElementChild, {opacity: 0}, {opacity: 0.45, duration: 0.06, immediateRender: false}, l.t0); tl.to(el.firstElementChild, {opacity: 0, duration: 0.35, ease: 'power2.out'}, l.t0 + 0.08); }
  if (l.kind === 'logo') {
    tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
  }
  if (l.kind === 'label') {
    tl.fromTo(el.querySelector('.pill'), {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.26, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
    tl.fromTo(el.querySelector('line'), {attr: {'stroke-dashoffset': 1}}, {attr: {'stroke-dashoffset': 0}, duration: 0.3, ease: 'power2.out', immediateRender: false}, l.t0 + 0.08);
    tl.fromTo(el.querySelector('circle'), {scale: 0, transformOrigin: '50%% 50%%'}, {scale: 1, duration: 0.2, ease: 'back.out(3)', immediateRender: false}, l.t0 + 0.32);
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.16, ease: 'power1.in'}, t1 - 0.16);
  }
  if (l.kind === 'arrows') {
    el.querySelectorAll('.ar').forEach((a, i) => {
      const t = l.t0 + i * l.gap;
      tl.fromTo(a.querySelector('line'), {attr: {'stroke-dashoffset': 1}}, {attr: {'stroke-dashoffset': 0}, duration: 0.28, ease: 'power2.out', immediateRender: false}, t);
      tl.fromTo(a.querySelector('.hd'), {scale: 0, transformOrigin: '50%% 50%%'}, {scale: 1, duration: 0.2, ease: 'back.out(3)', immediateRender: false}, t + 0.2);
      const st = a.querySelector('.stop'); if (st) tl.fromTo(st, {scaleY: 0, transformOrigin: '50%% 50%%'}, {scaleY: 1, duration: 0.18, ease: 'back.out(3)', immediateRender: false}, t + 0.3);
    });
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.14}, t1 - 0.14);
  }
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // poster rail: band drops in, phrase faded, words land on their stamps, active word yellow
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {y: -30, opacity: 0}, {y: 0, opacity: 1, duration: 0.14, ease: 'back.out(2)', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => {
    const x = ws[i];
    if (w.s - 0.04 > c.t0) tl.fromTo(x, {opacity: 0}, {opacity: 0.35, duration: 0.1, immediateRender: false}, c.t0);
    tl.fromTo(x, {opacity: 0.35, y: -8}, {opacity: 1, y: 0, duration: 0.14, ease: 'power3.out', immediateRender: false}, Math.max(c.t0, w.s - 0.04));
    if (!w.hot) { tl.fromTo(x, {color: '#D8352A'}, {color: '#D8352A', duration: 0.05, immediateRender: false}, w.s); tl.to(x, {color: '#0F0D0B', duration: 0.08}, Math.max(w.s + 0.15, w.e)); }
  });
  if (c.t1 < END) tl.to(rb, {opacity: 0, duration: 0.06}, c.t1 - 0.06);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>005 dolly martini</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{UNTIL}">
{chr(10).join(parts)}
<div id="vig"></div><div id="grain"></div>
{chr(10).join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{" hot" if x["hot"] else ""}">{x["w"]}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)}
</div>
<script>{js}</script>
</body></html>"""

def build():
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "fonts/Anton.woff2"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
    for l in LAYERS:
        if "src" in l and l["t0"] < UNTIL and os.path.exists(os.path.join(HERE, l["src"])): shutil.copy(os.path.join(HERE, l["src"]), a)
    open(os.path.join(comp, "index.html"), "w").write(html())

def cues():
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": 0, "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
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
    run(["npx", "-y", "hyperframes@0.8.106", "render", "comp", "-f", "30", "-q", "delivery", "--workers", "3", "-o", os.path.join(out, "video.mp4")], cwd=HERE)
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", HERE, "--duration", str(UNTIL), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.move(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE])
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
