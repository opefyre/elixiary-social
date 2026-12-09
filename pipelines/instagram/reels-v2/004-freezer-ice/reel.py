#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 004 freezer-ice (Flat-vector look; engine from 002/003) in HyperFrames from the beat config below.
Layers per beat: a plate (free web-UI flat-vector still) with a camera move and zoom kicks, headlines (Plus Jakarta Sans 800,
spring entrance), label pills with leader lines, and arrows (lines in code, allowed: 07 §4.7) drawn on the spoken word.
Engine and timeline are INLINE (HyperFrames renders external engine scripts blank). Audio: voice C (vo/timeline.json) +
music t2 + real/ElevenLabs foley → out/cues.json → audio_balance --fix → mix.py → gates. Captions: big word-by-word."""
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

NAVY, CREAM, ORANGE, RED = "#1E273A", "#FBF1E3", "#F79A3E", "#D7372B"
LOGO_T = round(B["b09"][1] + 0.25, 3)            # sonic logo right after the last word
LOGO_AUDIBLE = 0.79                              # logo-a-clink.wav is audible from 0.16 s to 0.79 s (> -45 dBFS)
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)     # hard end 0.25 s after the logo rings out (S5/AU6)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)       # each beat's cut lands just before its first word
TRAPPED = w("b02", "trapped")
LAYERS = [
  # b01 hook: a crystal-clear block lifted out of a small cooler; CLEAR AS BAR ICE
  {"id": "p0", "kind": "plate", "src": "img/raw/frame0.png", "t0": 0, "t1": C("b02"), "s0": 1.04, "s1": 1.1, "origin": "50% 45%", "lift": 60, "kicks": [(w("b01", "cooler") - 0.04, 1.14, "50% 40%")]},
  {"id": "h0", "kind": "head", "t0": 0.0, "t1": C("b02"), "x": 60, "y": 230, "wd": 960, "align": "center", "size": 118, "html": "<span class='ln'>CLEAR AS</span><span class='ln a'>BAR ICE</span>", "stagger": 0.12},
  {"id": "l0", "kind": "label", "t0": w("b01", "cooler"), "t1": C("b02"), "text": "COOLER", "x": 80, "y": 1740, "line": [200, 1740, 290, 1560]},
  # b02 the cloud = trapped air: your cloudy cube → cut open
  {"id": "p1", "kind": "plate", "src": "img/raw/cubes.png", "t0": C("b02"), "t1": TRAPPED - 0.04, "s0": 1.7, "s1": 1.82, "origin": "26% 76%"},
  {"id": "p2", "kind": "plate", "src": "img/raw/section.png", "t0": TRAPPED - 0.04, "t1": C("b03"), "s0": 1.0, "s1": 1.06, "origin": "50% 62%", "kicks": [(w("b02", "air") - 0.04, 1.18, "50% 62%")]},
  {"id": "h2", "kind": "head", "t0": TRAPPED - 0.04, "t1": C("b03"), "x": 60, "y": 260, "wd": 960, "align": "center", "size": 124, "html": "<span class='ln'>TRAPPED <span class='a'>AIR</span></span>"},
  {"id": "l2", "kind": "label", "t0": w("b02", "air"), "t1": C("b03"), "text": "AIR BUBBLES", "x": 600, "y": 820, "line": [700, 890, 560, 1150]},
  # b03 a freezer freezes from every side at once (arrows close in)
  {"id": "p3", "kind": "plate", "src": "img/raw/tray.png", "t0": C("b03"), "t1": C("b04"), "s0": 1.0, "s1": 1.07, "origin": "50% 58%", "kicks": [(w("b03", "once") - 0.04, 1.16, "50% 60%")]},
  {"id": "l3", "kind": "label", "t0": w("b03", "freezer"), "t1": C("b04"), "text": "FREEZER", "x": 70, "y": 470, "line": [190, 540, 260, 700]},
  {"id": "a3", "kind": "arrows", "t0": w("b03", "every"), "t1": C("b04"), "gap": 0.12, "list": [[150, 1060, 420, 1060], [1000, 1060, 760, 1060], [600, 560, 600, 790], [600, 1500, 600, 1290]]},
  {"id": "h3", "kind": "head", "t0": w("b03", "every"), "t1": C("b04"), "x": 60, "y": 220, "wd": 960, "align": "center", "size": 104, "html": "<span class='ln'>FROM EVERY <span class='a'>SIDE</span></span>"},
  # b04 so the air is pushed into the middle
  {"id": "p4", "kind": "plate", "src": "img/raw/section.png", "t0": C("b04"), "t1": C("b05"), "s0": 1.1, "s1": 1.14, "origin": "50% 64%", "kicks": [(w("b04", "middle") - 0.04, 1.35, "50% 64%")]},
  {"id": "a4", "kind": "arrows", "t0": w("b04", "pushed"), "t1": C("b05"), "gap": 0.06, "list": [[180, 1220, 380, 1220], [900, 1220, 700, 1220], [540, 900, 540, 1040], [540, 1560, 540, 1400]]},
  # b05 BUT: a small cooler of water in the same freezer, lid open
  {"id": "p5", "kind": "plate", "src": "img/raw/cooler.png", "t0": C("b05"), "t1": C("b06"), "s0": 1.0, "s1": 1.06, "origin": "50% 70%", "kicks": [(w("b05", "freezer") - 0.04, 0.9, "50% 50%"), (w("b05", "lid") - 0.04, 1.25, "70% 62%")]},
  {"id": "h5", "kind": "head", "t0": B["b05"][0], "t1": C("b06"), "x": 60, "y": 240, "wd": 960, "align": "center", "size": 130, "html": "<span class='ln'>THE <span class='a'>FIX</span></span>"},
  {"id": "l5a", "kind": "label", "t0": w("b05", "cooler"), "t1": C("b06"), "text": "SMALL COOLER", "x": 70, "y": 1000, "line": [200, 1070, 330, 1300]},
  {"id": "l5b", "kind": "label", "t0": w("b05", "lid"), "t1": C("b06"), "text": "LID OPEN", "x": 640, "y": 700, "line": [760, 770, 820, 900]},
  # b06 thick walls keep the cold out of the sides (cutaway; cold arrows stop at the walls)
  {"id": "p6", "kind": "plate", "src": "img/raw/cut-thin.png", "t0": C("b06"), "t1": C("b07"), "s0": 1.0, "s1": 1.05, "origin": "50% 72%", "kicks": [(w("b06", "thick") - 0.04, 1.2, "15% 76%"), (w("b06", "sides") - 0.04, 1.1, "50% 76%"), (w("b06b", "top") - 0.04, 1.15, "50% 62%")]},
  {"id": "l6", "kind": "label", "t0": w("b06", "thick"), "t1": w("b06b", "so") - 0.05, "text": "THICK WALLS", "x": 90, "y": 760, "line": [230, 830, 150, 1290]},
  {"id": "a6", "kind": "arrows", "t0": w("b06", "cold"), "t1": w("b06b", "so") - 0.05, "gap": 0.1, "blocked": True, "big": True, "list": [[20, 1420, 150, 1420], [1060, 1420, 960, 1420]]},
  {"id": "a6b", "kind": "arrows", "t0": w("b06b", "top"), "t1": C("b07"), "gap": 0, "big": True, "list": [[560, 1090, 560, 1400]]},
  {"id": "h6b", "kind": "head", "t0": w("b06b", "top"), "t1": C("b07"), "x": 60, "y": 240, "wd": 960, "align": "center", "size": 120, "html": "<span class='ln'>TOP <span class='a'>DOWN</span></span>"},
  # b07 reveal: this time the air goes to the bottom
  {"id": "p7", "kind": "plate", "src": "img/raw/cut-full.png", "t0": C("b07"), "t1": C("b08"), "s0": 1.0, "s1": 1.05, "origin": "50% 70%", "kicks": [(w("b07", "bottom") - 0.04, 1.25, "50% 80%")]},
  {"id": "l7", "kind": "label", "t0": w("b07", "air"), "t1": C("b08"), "text": "AIR BUBBLES", "x": 620, "y": 1000, "line": [740, 1070, 620, 1500]},
  {"id": "h7", "kind": "head", "t0": w("b07", "pushed"), "t1": C("b08"), "x": 60, "y": 260, "wd": 960, "align": "center", "size": 120, "html": "<span class='ln'>TO THE <span class='a'>BOTTOM</span></span>"},
  # b08 take the block out, cut off the cloudy part
  {"id": "p8", "kind": "plate", "src": "img/raw/saw.png", "t0": C("b08"), "t1": C("b09"), "s0": 1.1, "s1": 1.14, "origin": "60% 70%", "kicks": [(w("b08", "cut") - 0.04, 1.22, "62% 74%")]},
  {"id": "l8", "kind": "label", "t0": w("b08", "block"), "t1": C("b09"), "text": "BLOCK", "x": 140, "y": 560, "line": [250, 630, 330, 820]},
  {"id": "h8", "kind": "head", "t0": w("b08", "cut"), "t1": C("b09"), "x": 60, "y": 240, "wd": 960, "align": "center", "size": 124, "html": "<span class='ln'>CUT IT <span class='a'>OFF</span></span>"},
  # b09 payoff: clear all the way through (frame-0 callback: the clear cube in a glass)
  {"id": "p9", "kind": "plate", "src": "img/raw/glass.png", "t0": C("b09"), "t1": END, "s0": 1.0, "s1": 1.1, "origin": "50% 66%"},
  {"id": "h9", "kind": "head", "t0": w("b09", "clear"), "t1": END, "x": 60, "y": 240, "wd": 960, "align": "center", "size": 150, "html": "<span class='ln a'>CLEAR</span>"},
  {"id": "g9", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T + 0.16, "t1": END, "cx": 540, "cy": 560, "wd": 200},
]
SFX = [  # (t, file, dB) — real recordings + approved ElevenLabs effects; ≤ 2 uses per file (AU5)
  (0.02, f"{FK}/elx-ice-block-knock.wav", -12),                 # hook: the block knocks the cooler rim
  (w("b02", "trapped") - 0.06, f"{FK}/elx-ice-crack.wav", -18),  # the cube splits open
  (C("b03") + 0.02, f"{FK}/elx-fridge.wav", -22),               # freezer door
  (w("b03", "once") - 0.04, f"{FK}/ice-freeze.wav", -24),       # texture: freezing crackle
  (B["b05"][0] + 0.6, f"{FK}/elx-pour-splash.wav", -24),        # fill a cooler with water
  (w("b05", "lid") - 0.08, f"{FK}/elx-cooler-lid.wav", -18),
  (w("b06b", "down") - 0.05, f"{FK}/ice-freeze.wav", -22),      # ice growing down
  (w("b07", "pushed") - 0.05, f"{FK}/elx-soda-fizz.wav", -19),   # accent: the bubbles chased to the bottom
  (w("b08", "cut") - 0.05, f"{FK}/elx-ice-chisel.wav", -16),     # the cut
  (w("b09", "clear") - 0.04, f"{FK}/elx-ice-drop-glass.wav", -11),  # HERO: the clear cube into the glass
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -10),   # sonic logo
]
M0 = round(B["b01"][1] + 0.15, 3)
MF = round(29.08 - (B["b07"][0] - M0), 3)          # t2's strongest late hit (29.08 s in the track) lands on "This time"
MUSIC = [  # ENTERS thin under the why → LIFT at the turn → THIN before the reveal → FULL swell on "This time" → HARD OUT. No STOP.
  (M0, C("b05"), -17), (C("b05"), C("b06b"), -12), (C("b06b"), B["b07"][0] - 0.04, -26),
  (B["b07"][0] - 0.04, B["b09"][1] + 0.05, -6)]
XF = 0.08   # crossfade at each level change (same track time, linear fades sum flat)

# ---- kinetic captions: big word-by-word (004 experiment). Verbatim script text on the narrator's word stamps; one or two
# words at a time (≤ 13 chars), centre-low, big; each word springs in on its onset; the line's stressed word is orange.
# Hidden while display type shows the same words (13 §6).
CAP_Y, CAP_MAX = 1450, 13
RAIL_HIDE = {"b01"}                               # CLEAR AS BAR ICE + the picture carry the hook; muted it still reads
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
        cur = []
        for k, wd in enumerate(words):              # pairs of words up to 13 chars; a stressed word or punctuation ends a chunk
            if cur and (len(" ".join(x["w"] for x in cur + [wd])) > CAP_MAX or wd["hot"] or cur[-1]["hot"] or re.search(r"[,.:?!]$", cur[-1]["w"])):
                chunks.append((lid, cur)); cur = []
            cur.append(wd)
        if cur: chunks.append((lid, cur))
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(ws[0]["s"] - 0.04, 3), "words": ws} for i, (lid, ws) in enumerate(chunks) if lid not in RAIL_HIDE]
    heads = [(l["t0"], l["t1"], set(re.findall(r"[a-z']+", re.sub(r"<[^>]+>", " ", l["html"]).lower()))) for l in LAYERS if l["kind"] == "head"]
    def shown(c):
        ws = {re.sub(r"[^a-z']", "", x["w"].lower()) for x in c["words"]}
        return any(h0 < c["words"][-1]["e"] and h1 > c["t0"] and ws <= hw for h0, h1, hw in heads)
    out = [c for c in out if not shown(c)]
    for i, c in enumerate(out):                    # each chunk holds until the next starts (max 0.45 s after its last word)
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        c["t1"] = round(min(nxt - 0.01, c["words"][-1]["e"] + 0.45, LOGO_T + 0.14), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:PJS;src:url(assets/PlusJakartaSans-latin.woff2) format('woff2');font-weight:200 800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#1E273A}
.lay{position:absolute;inset:0;visibility:hidden}
.h{position:absolute;font:800 120px/.98 PJS,sans-serif;color:#FBF1E3;letter-spacing:-2px;text-shadow:0 6px 0 #1E273A,0 10px 28px rgba(10,14,25,.45)}
.h .ln{display:block}.h .a{color:#F79A3E}
.pill{position:absolute;font:800 40px/1 PJS,sans-serif;letter-spacing:1.5px;color:#1E273A;background:#FBF1E3;padding:14px 22px 12px;border-radius:40px;white-space:nowrap;box-shadow:0 6px 0 rgba(30,39,58,.55)}
svg.ln{position:absolute;inset:0}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;display:flex;justify-content:center;gap:0 26px;visibility:hidden;pointer-events:none}
.cap .cw{font:800 112px/1 PJS,sans-serif;letter-spacing:-2px;color:#FBF1E3;opacity:0;display:inline-block;transform-origin:50% 90%;white-space:nowrap;text-shadow:0 7px 0 #1E273A,0 0 2px #1E273A,0 12px 30px rgba(10,14,25,.6)}
.cap .cw.hot{color:#F79A3E}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(10,14,25,.35));pointer-events:none}
#grain{position:absolute;inset:-50%;opacity:.06;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none}"""

def html():
    parts = []
    for l in LAYERS:
        if l["t0"] >= UNTIL: continue
        if l["kind"] == "plate":
            parts.append(f'<div class="lay" id="{l["id"]}"><div class="kk" style="position:absolute;inset:0"><div class="mv" style="position:absolute;inset:0;transform-origin:{l.get("origin","50% 50%")}"><img src="assets/{os.path.basename(l["src"])}" style="position:absolute;left:0;top:0;width:1080px;height:1920px"></div></div></div>')
        elif l["kind"] == "logo":
            parts.append(f'<div class="lay" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        elif l["kind"] == "head":
            parts.append(f'<div class="lay" id="{l["id"]}"><div class="h" style="left:{l["x"]}px;top:{l["y"]}px;width:{l["wd"]}px;text-align:{l.get("align","center")};font-size:{l["size"]}px">{l["html"]}</div></div>')
        elif l["kind"] == "label":
            a, b, c, d = l["line"]
            parts.append(f'<div class="lay" id="{l["id"]}"><svg class="ln" viewBox="0 0 1080 1920"><line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{CREAM}" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/><circle cx="{c}" cy="{d}" r="11" fill="{ORANGE}" stroke="{CREAM}" stroke-width="4"/></svg><div class="pill" style="left:{l["x"]}px;top:{l["y"]}px">{l["text"]}</div></div>')
        elif l["kind"] == "arrows":
            sw, hd = (30, 58) if l.get("big") else (22, 42); col = RED if l.get("blocked") else ORANGE; g = []
            for i, (x1, y1, x2, y2) in enumerate(l["list"]):
                import math
                ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
                bar = f'<rect x="-6" y="{-hd}" width="12" height="{hd * 2}" rx="6" fill="{CREAM}" class="stop"/>' if l.get("blocked") else ""
                g.append(f'<g class="ar"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" style="filter:drop-shadow(0 5px 0 rgba(30,39,58,.7))"/>'
                         f'<g transform="translate({x2},{y2}) rotate({ang:.1f})"><path class="hd" d="M{-hd},{-hd * 0.8} L4,0 L{-hd},{hd * 0.8} Z" fill="{col}" stroke="{CREAM}" stroke-width="4" stroke-linejoin="round"/>{bar}</g></g>')
            parts.append(f'<div class="lay" id="{l["id"]}"><svg class="ln" viewBox="0 0 1080 1920">{"".join(g)}</svg></div>')
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "s0", "s1", "stagger", "kicks", "gap", "lift", "blocked")} for l in LAYERS if l["t0"] < UNTIL])
    js = """
const tl = gsap.timeline({paused: true}); const CFG = %s; const END = %s; const CAPS = %s;
for (const l of CFG) {
  const el = document.getElementById(l.id); const t1 = Math.min(l.t1, END);
  tl.set(el, {visibility: 'visible'}, l.t0); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1);
  if (l.kind === 'plate') {
    const mv = el.querySelector('.mv');
    tl.fromTo(mv, {scale: l.s0, y: l.lift || 0}, {scale: l.s1, y: 0, duration: t1 - l.t0, ease: 'sine.inOut', immediateRender: false}, l.t0);
    if (l.t0 > 0) tl.fromTo(el, {clipPath: 'circle(30%% at 50%% 55%%)'}, {clipPath: 'circle(80%% at 50%% 55%%)', duration: 0.22, ease: 'power3.out', immediateRender: false}, l.t0);   // iris cut
    (l.kicks || []).forEach(([t, sc, o]) => { if (t < t1) tl.fromTo(el.querySelector('.kk'), {scale: 1, transformOrigin: o}, {scale: sc, transformOrigin: o, duration: 0.18, ease: 'back.out(2.2)', immediateRender: false}, t); });
  }
  if (l.kind === 'head') {
    const ls = el.querySelectorAll('.ln');
    if (l.t0 === 0) { ls.forEach(x => tl.fromTo(x, {scale: 1.06}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0)); }   // the hook reads on frame 0
    else ls.forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0); tl.fromTo(x, {y: 50, scale: 0.85, opacity: 0}, {y: 0, scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0 + i * (l.stagger || 0)); });
  }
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
for (const c of CAPS) {   // big word-by-word: each word springs in on its onset; the stressed word is orange
  const el = document.getElementById(c.id), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  c.words.forEach((w, i) => tl.fromTo(ws[i], {opacity: 0, y: 30, scale: 0.7}, {opacity: 1, y: 0, scale: 1, duration: 0.22, ease: 'back.out(2.2)', immediateRender: false}, Math.max(c.t0, w.s - 0.04)));
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>004 freezer ice</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{UNTIL}">
{chr(10).join(parts)}
<div id="vig"></div><div id="grain"></div>
{chr(10).join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px">' + "".join(f'<span class="cw{" hot" if x["hot"] else ""}">{x["w"]}</span>' for x in c["words"]) + '</div>' for c in CAPS)}
</div>
<script>{js}</script>
</body></html>"""

def build():
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "fonts/PlusJakartaSans-latin.woff2"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
    for l in LAYERS:
        if "src" in l and l["t0"] < UNTIL and os.path.exists(os.path.join(HERE, l["src"])): shutil.copy(os.path.join(HERE, l["src"]), a)
    open(os.path.join(comp, "index.html"), "w").write(html())

def cues():
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": 0, "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t2-recipes-soft.mp3")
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
