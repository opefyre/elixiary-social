#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 002 gin-vs-vodka in HyperFrames from the beat config below.
Layers per beat: a clip (<video class="clip">, static in HTML) or a plate (free web-UI still) with a camera move, headlines
(Fredoka, clay squash entrance), label pills with leader lines (draw on the spoken word). Engine and timeline are INLINE
(HyperFrames renders external engine scripts blank). Audio: Emma (vo/timeline.json) + music t1 + real foley → out/cues.json
→ audio_balance --fix → mix.py → gates. --until renders only the first S seconds (the owner's first-5-seconds check)."""
import json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
ELX = os.path.join(IG, "skits/assets/sfx"); FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
def w(lid, word, n=1, end=False):
    s, e = next(c["speech"] for c in TL["lines"] if c["id"] == lid)
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() == word]
    return ws[n - 1]["e" if end else "s"]
L = {c["id"]: c["speech"] for c in TL["lines"]}

SCREEN = (343, 750, 416, 762, 16)   # the clay phone's screen rect (x, y, w, h, radius) — measured on img/raw/phone.png
# ---- beats (times from the word stamps; see storyboard.md) ----
KEN = os.path.expanduser("~/.claude/skills/brag/assets/sfx/impact")
B = {k: v for k, v in L.items()}
LOGO_T = round(B["b11"][1] + 0.25, 3)            # sonic logo right after the last word
LOGO_AUDIBLE = 0.79                              # logo-a-clink.wav is audible from 0.16 s to 0.79 s (> -45 dBFS)
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)     # hard end 0.25 s after the logo rings out (S5/AU6)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
CUT1 = w("b02", "spirit")                        # match-cut: the tree is inside the bottle → the spirit itself
C = lambda lid: round(B[lid][0] - 0.12, 3)       # each beat's cut lands just before its first word
LAYERS = [
  # b01 hook — the clip, the hook headline, the word-label
  {"id": "c0", "kind": "clip", "src": "clips/frame0.mp4", "t0": 0, "t1": CUT1},
  {"id": "h0", "kind": "head", "t0": 0.0, "t1": CUT1, "x": 64, "y": 990, "wd": 380, "align": "left", "size": 100,
   "html": "<span class='ln'>GIN =</span><span class='ln'>VODKA</span><span class='ln'>+ A <span class='a'>TREE</span></span>", "stagger": 0.09},
  {"id": "l0", "kind": "label", "t0": 0.25, "t1": 1.25, "text": "JUNIPER TREE", "x": 690, "y": 700, "line": [700, 735, 590, 640]},
  # b02 same spirit
  {"id": "p1", "kind": "plate", "src": "img/raw/pour.png", "t0": CUT1, "t1": C("b03"), "s0": 1.02, "s1": 1.08, "origin": "50% 62%", "kicks": [(w("b02", "clear"), 1.22, "45% 72%")]},
  {"id": "h1", "kind": "head", "t0": CUT1, "t1": C("b03"), "x": 610, "y": 330, "wd": 420, "align": "left", "size": 112, "html": "<span class='ln'>SAME</span><span class='ln a'>START</span>", "stagger": 0.08},
  {"id": "l1", "kind": "label", "t0": CUT1 + 0.12, "t1": C("b03"), "text": "SPIRIT", "x": 90, "y": 760, "line": [250, 830, 525, 880]},
  # b03 bottled plain = vodka (the tag writes on the blank label)
  {"id": "p2", "kind": "plate", "src": "img/raw/vodkafill.png", "t0": C("b03"), "t1": C("b04"), "s0": 1.0, "s1": 1.06, "origin": "50% 60%", "kicks": [(w("b03", "vodka") - 0.04, 1.16, "50% 64%")]},
  {"id": "t2", "kind": "tag", "on": "p2", "t0": w("b03", "vodka"), "t1": C("b04"), "cx": 545, "cy": 1240, "size": 90, "html": "VODKA"},
  # b04 gin = that spirit + plants (the second bottle's tag reads GIN)
  {"id": "p3", "kind": "plate", "src": "img/raw/plants.png", "t0": C("b04"), "t1": w("b05", "but") - 0.08, "s0": 1.0, "s1": 1.06, "origin": "50% 40%", "kicks": [(w("b04", "plants") - 0.04, 1.3, "50% 18%")]},
  {"id": "t3", "kind": "tag", "on": "p3", "t0": w("b04", "gin"), "t1": w("b05", "but") - 0.08, "cx": 540, "cy": 1340, "size": 120, "html": "GIN"},
  {"id": "h3", "kind": "head", "t0": w("b04", "plants"), "t1": w("b05", "but") - 0.08, "x": 48, "y": 600, "wd": 340, "align": "left", "size": 88, "html": "<span class='ln'>+</span><span class='ln a'>PLANTS</span>", "stagger": 0.06},
  # b05 the rule (style frame)
  {"id": "p4", "kind": "plate", "src": "img/raw/rule.png", "t0": w("b05", "but") - 0.08, "t1": C("b06"), "s0": 1.0, "s1": 1.06, "origin": "60% 80%", "dy": 140, "kicks": [(w("b05", "juniper") - 0.04, 1.25, "60% 72%")]},
  {"id": "h4", "kind": "head", "t0": w("b05", "by"), "t1": w("b05", "juniper") - 0.02, "x": 64, "y": 290, "wd": 400, "align": "left", "size": 84, "html": "<span class='ln'>BY LAW:</span><span class='ln a'>JUNIPER</span><span class='ln'>FIRST</span>", "stagger": w("b05", "taste") - w("b05", "by")},
  {"id": "l4", "kind": "label", "t0": w("b05", "juniper"), "t1": C("b06"), "text": "JUNIPER", "x": 80, "y": 760, "line": [200, 830, 520, 1330]},
  # b06 evergreen
  {"id": "p5", "kind": "plate", "src": "img/raw/treesnow.png", "t0": C("b06"), "t1": C("b07"), "s0": 1.0, "s1": 1.12, "origin": "70% 50%"},
  {"id": "h5", "kind": "head", "t0": w("b06", "evergreen"), "t1": C("b07"), "x": 70, "y": 330, "wd": 460, "align": "left", "size": 112, "html": "<span class='ln a'>GREEN</span><span class='ln'>ALL</span><span class='ln'>YEAR</span>", "stagger": 0.08},
  {"id": "l5", "kind": "label", "t0": w("b06", "evergreen") + 0.15, "t1": C("b07"), "text": "EVERGREEN TREE", "x": 70, "y": 740, "line": [300, 810, 800, 1080]},
  # b07 the surprise: berries are cones
  {"id": "p6", "kind": "plate", "src": "img/raw/berrycone2.png", "t0": C("b07"), "t1": C("b08"), "s0": 1.0, "s1": 1.1, "origin": "50% 60%", "scale": 1.2, "dy": -384},
  {"id": "h6", "kind": "head", "t0": w("b07", "blueberries"), "t1": C("b08"), "x": 90, "y": 300, "wd": 900, "size": 104, "html": "<span class='ln'>NOT BERRIES.</span><span class='ln a'>CONES.</span>", "stagger": w("b07", "cones") - w("b07", "blueberries")},
  {"id": "l6a", "kind": "label", "t0": w("b07", "blueberries") + 0.1, "t1": C("b08"), "text": "BERRY", "x": 150, "y": 820, "line": [250, 890, 300, 1050]},
  {"id": "l6b", "kind": "label", "t0": w("b07", "cones"), "t1": C("b08"), "text": "CONE", "x": 700, "y": 820, "line": [780, 890, 820, 1050]},
  # b08 crush → pine forest
  {"id": "c7", "kind": "clip", "src": "clips/crush.mp4", "t0": C("b08"), "t1": C("b08") + 1.7},
  {"id": "p7", "kind": "plate", "src": "img/raw/forest.png", "t0": C("b08") + 1.7, "t1": C("b09") - 0.3, "s0": 1.12, "s1": 1.0, "origin": "50% 70%"},
  {"id": "h7", "kind": "head", "t0": w("b08", "pine"), "t1": C("b09") - 0.3, "x": 90, "y": 300, "wd": 900, "size": 150, "html": "<span class='a'>PINE</span>"},
  # b09 the reveal: gin (music stops just before, comes back full on "gin")
  {"id": "p8", "kind": "plate", "src": "img/raw/ginice.png", "t0": C("b09") - 0.3, "t1": C("b10"), "s0": 1.0, "s1": 1.05, "origin": "40% 55%", "scale": 1.25, "dy": -420, "kicks": [(w("b09", "gin") - 0.04, 1.18, "40% 72%")]},
  {"id": "h8", "kind": "head", "t0": w("b09", "every"), "t1": C("b10"), "x": 64, "y": 232, "wd": 440, "align": "left", "size": 86, "html": "<span class='ln'>EVERY</span><span class='ln a'>GIN</span>", "stagger": w("b09", "gin") - w("b09", "every")},
  # b10 payoff: loop-back to frame 0, the tree inside the bottle
  {"id": "p9", "kind": "plate", "src": "img/raw/f0b.png", "t0": C("b10"), "t1": C("b11"), "s0": 1.06, "s1": 1.0, "origin": "50% 30%", "kicks": [(w("b10", "flavoured", 2) - 0.04, 1.18, "55% 22%")]},
  {"id": "h9a", "kind": "head", "cls": "card", "t0": w("b10", "gin"), "t1": w("b10", "flavoured", 2) - 0.02, "x": 150, "y": 1130, "wd": 780, "size": 84, "html": "<span class='ln'>GIN = FLAVOURED</span><span class='ln'>VODKA</span>", "stagger": 0.12},
  {"id": "h9", "kind": "head", "cls": "card", "t0": w("b10", "flavoured", 2), "t1": C("b11"), "x": 150, "y": 1130, "wd": 780, "size": 96, "html": "<span class='ln'>FLAVOURED</span><span class='ln'>WITH A <span class='a'>TREE</span></span>", "stagger": 0.12},
  # b11 button: the real app on a clay phone, then the logo
  {"id": "p10", "kind": "plate", "src": "img/raw/phone.png", "t0": C("b11"), "t1": END, "s0": 1.0, "s1": 1.0, "origin": "50% 50%"},
  {"id": "h10", "kind": "head", "t0": w("b11", "love"), "t1": w("b11", "tell") - 0.05, "x": 90, "y": 260, "wd": 900, "size": 96, "html": "<span class='ln'>LOVE IT?</span><span class='ln a'>HATE IT?</span>", "stagger": w("b11", "hate") - w("b11", "love")},
  {"id": "s10", "kind": "screen", "src": "img/app/home.png", "t0": w("b11", "elixiry") - 0.1, "t1": END},
  {"id": "g10", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T + 0.16, "t1": END, "cx": 540, "cy": 330, "wd": 300},
]
SFX = [  # (t, file, dB) — real recordings only; ≤ 2 uses per file (AU5)
  (0.0, f"{FK}/crinkle.wav", -27),                       # needles brushing as the tree is lowered (hook's first sound)
  (1.15, f"{ELX}/elx-glass-clink.wav", -24),             # the roots touch the bottle neck
  (CUT1 - 0.05, f"{ELX}/elx-pour-splash.wav", -23),      # the spirit pours
  (C("b03") + 0.05, f"{ELX}/elx-pour-splash.wav", -26),  # it fills the bottle
  (w("b04", "you"), f"{FK}/drip.wav", -22),              # plants drop into the spirit
  (w("b04", "plants") + 0.15, f"{FK}/drip.wav", -23),
  (w("b05", "juniper") - 0.05, f"{KEN}/impactWood_light_002.ogg", -18),   # accent: the sprig set down on wood
  (C("b06") + 0.1, f"{KEN}/footstep_snow_001.ogg", -24), # texture: snow under the tree
  (w("b07", "cones") - 0.02, f"{ELX}/elx-snap.wav", -22),                 # accent: the cone snaps into place
  (C("b08") + 0.45, f"{ELX}/elx-crunch.wav", -20),       # accent: the berry is crushed
  (w("b09", "gin") - 0.03, f"{ELX}/elx-ice-clink.wav", -12),               # HERO: gin over ice, on "gin"
  (w("b09", "gin") + 0.05, f"{ELX}/elx-pour-splash.wav", -999),            # (placeholder slot; removed below)
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -10),          # sonic logo
]
SFX = [x for x in SFX if x[2] > -100]
M0, MF = round(B["b01"][1] + 0.2, 3), 7.335      # music enters on the bar after the hook; MF = offset in the track at M0
MUSIC = [  # states: ENTERS → LIFT → THIN under the dense lines → FULL swell on the reveal → LIFT → HARD OUT. No STOP (owner,
           # 2026-10-26: the stop read as "a pause/break in the sounds"). Level changes are crossfades of the same aligned track.
  (M0, w("b05", "by"), -12), (w("b05", "by"), C("b07"), -9.5), (C("b07"), B["b09"][0] - 0.06, -24),
  (B["b09"][0] - 0.06, C("b11"), -5), (C("b11"), B["b11"][1] + 0.05, -10.5)]
XF = 0.08   # crossfade at each level change: both copies sit on the same track time, so linear fades sum flat (no dip)[1] + 0.05, -10.5)]

# ---- kinetic captions: the clay ribbon (owner 2026-10-26: "something like a subtitle, but not traditional", for non-native
# viewers). Verbatim script text on Emma's word stamps; phrase chunks ≤ 26 chars, one line; active word juniper blue with a
# clay squash; the line's stressed word stays blue. The whole phrase shows faded (30 %) so readers can read ahead. Hidden while display type shows the same words (13 §6).
RAIL_Y, RAIL_TOP_Y, RAIL_MAX = 1410, 300, 28
RAIL_HIDE = {"b01", "b10"}                      # the hook headline and the payoff card already say these words
RAIL_HIDE_PHRASES = {("b11", 0)}                # "Love it or hate it?" = the LOVE IT? HATE IT? headline
RAIL_TOP = {"b11"}                              # the app beat: the rail moves to the top so the real screen stays clear
def stress_words():
    out = {}
    for row in open(os.path.join(HERE, "script.md")).read().splitlines():
        m = re.match(r"\| (b\d\d) \| [^|]+ \| (.+?) \|", row)
        if m and "*" in m.group(2): out[m.group(1)] = re.sub(r"[^\w']", "", re.findall(r"\*+([^*]+)\*+", m.group(2))[0]).lower()
    return out
def captions():
    lines = json.load(open(os.path.join(HERE, "vo/lines.json"))); hot = stress_words(); chunks = []
    for ln in lines:
        lid = ln["id"]; s, e = B[lid]
        stamps = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05]
        toks = re.findall(r"[\w']+[^\w\s']*", ln["text"])
        if len(stamps) == len(toks) - 1:        # the transcriber merged two script words (e.g. "blue berries")
            for i, x in enumerate(stamps):
                if re.sub(r"\W", "", x["w"]).lower() == re.sub(r"\W", "", toks[i] + toks[i + 1]).lower():
                    mid = round((x["s"] + x["e"]) / 2, 3)
                    stamps[i:i + 1] = [{"w": toks[i], "s": x["s"], "e": mid}, {"w": toks[i + 1], "s": mid, "e": x["e"]}]; break
        assert len(stamps) == len(toks), (lid, toks, [x["w"] for x in stamps])
        words = [{"w": t, "s": x["s"], "e": x["e"], "hot": re.sub(r"[^\w']", "", t).lower() == hot.get(lid)} for t, x in zip(toks, stamps)]
        phrases, cur = [], []                    # break on punctuation, then keep each phrase to one line
        for wd in words:
            cur.append(wd)
            if re.search(r"[,.:?!]$", wd["w"]): phrases.append(cur); cur = []
        if cur: phrases.append(cur)
        def bal(ph):                             # too long for one line → two even halves at a word boundary
            if len(" ".join(x["w"] for x in ph)) <= RAIL_MAX or len(ph) < 2: return [ph]
            k = min(range(1, len(ph)), key=lambda i: max(len(" ".join(x["w"] for x in ph[:i])), len(" ".join(x["w"] for x in ph[i:]))))
            return bal(ph[:k]) + bal(ph[k:])
        split = [q for ph in phrases for q in bal(ph)]
        for k, ph in enumerate(split):
            if lid in RAIL_HIDE or (lid, k) in RAIL_HIDE_PHRASES: continue
            chunks.append({"id": f"cap_{lid}_{k}", "t0": round(ph[0]["s"] - 0.06, 3), "y": RAIL_TOP_Y if lid in RAIL_TOP else RAIL_Y, "words": ph})
    for i, c in enumerate(chunks):               # each phrase holds until the next one starts (max 0.6 s after its last word)
        nxt = chunks[i + 1]["t0"] if i + 1 < len(chunks) else UNTIL
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T + 0.14), 3)   # clear before the logo pops in
    return [c for c in chunks if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:Fredoka;src:url(assets/Fredoka-600.woff2) format('woff2');font-weight:600;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#F2C9B8}
.lay{position:absolute;inset:0;visibility:hidden}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.plate{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.h{position:absolute;font:600 110px/1.0 Fredoka,sans-serif;color:#3A2A26;letter-spacing:-1px}.h .a{color:#3E5C8A}.h .ln{display:block}
.pill{position:absolute;font:600 42px/1 Fredoka,sans-serif;color:#FFF4EA;background:#3E5C8A;padding:16px 26px 14px;border-radius:40px;white-space:nowrap;
 box-shadow:0 6px 0 rgba(58,42,38,.18),0 14px 30px rgba(58,42,38,.18)}
svg.ln{position:absolute;inset:0}
.h.card{background:#FFF4EA;border-radius:36px;padding:28px 20px 22px;box-shadow:0 8px 0 rgba(58,42,38,.16),0 20px 40px rgba(58,42,38,.2)}
.tag{position:absolute;width:800px;text-align:center;font:600 110px/1 Fredoka,sans-serif;color:#3A2A26;letter-spacing:2px}
.scr{position:absolute;overflow:hidden;background:#fff}.scr img{width:100%;display:block}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 14px;padding:12px 30px 10px;border-radius:40px;background:rgba(255,244,234,.94);
 box-shadow:0 6px 0 rgba(58,42,38,.14),0 14px 34px rgba(58,42,38,.22);transform-origin:50% 60%}
.cap .cw{font:600 56px/1.2 Fredoka,sans-serif;color:#3A2A26;opacity:0;display:inline-block;transform-origin:50% 80%;white-space:nowrap}
.cap .cw.hot{color:#3E5C8A}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(58,42,38,.18));pointer-events:none}
#grain{position:absolute;inset:-50%;opacity:.05;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none}"""

def child(l):   # a tag drawn on an object (inside its plate's moving group when "on" is set)
    return f'<div class="lay" id="{l["id"]}"><div class="tag" style="left:{l["cx"] - 400}px;top:{l["cy"] - l["size"] * 0.5}px;font-size:{l["size"]}px">{l["html"]}</div></div>'

def html():
    parts = []
    for l in LAYERS:
        if l["t0"] >= UNTIL or l.get("on"): continue
        t1 = min(l["t1"], UNTIL)
        if l["kind"] == "clip":
            parts.append(f'<video id="{l["id"]}" class="clip" src="assets/{os.path.basename(l["src"])}" data-start="{l["t0"]:.3f}" data-duration="{t1 - l["t0"]:.3f}" muted playsinline></video>')
        elif l["kind"] == "plate":
            sc, dy = l.get("scale", 1.0), l.get("dy", 0); wd, ht = 1080 * sc, 1920 * sc
            feather = "-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 140px);mask-image:linear-gradient(to bottom,transparent 0,#000 140px);" if dy > 0 else ""
            fill = f'<img class="plate" src="assets/{os.path.basename(l["src"])}" style="filter:blur(40px);transform:scale(1.15)">' if dy > 0 else ""
            kids = "".join(child(c) for c in LAYERS if c.get("on") == l["id"] and c["t0"] < UNTIL)
            parts.append(f'<div class="lay" id="{l["id"]}">{fill}<div class="kk" style="position:absolute;inset:0"><div class="mv" style="position:absolute;inset:0;transform-origin:{l.get("origin","50% 50%")}"><img src="assets/{os.path.basename(l["src"])}" style="position:absolute;left:{(1080 - wd) / 2}px;top:{dy}px;width:{wd}px;height:{ht}px;{feather}">{kids}</div></div></div>')
        elif l["kind"] == "tag" and not l.get("on"):
            parts.append(child(l))
        elif l["kind"] == "screen":
            x, y, sw, sh, r = SCREEN
            parts.append(f'<div class="lay" id="{l["id"]}"><div class="scr" style="left:{x}px;top:{y}px;width:{sw}px;height:{sh}px;border-radius:{r}px"><img src="assets/{os.path.basename(l["src"])}"></div></div>')
        elif l["kind"] == "logo":
            parts.append(f'<div class="lay" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        elif l["kind"] == "head":
            parts.append(f'<div class="lay" id="{l["id"]}"><div class="h {l.get("cls","")}" style="left:{l["x"]}px;top:{l["y"]}px;width:{l["wd"]}px;text-align:{l.get("align","center")};font-size:{l["size"]}px">{l["html"]}</div></div>')
        elif l["kind"] == "label":
            a, b, c, d = l["line"]
            parts.append(f'<div class="lay" id="{l["id"]}"><svg class="ln" viewBox="0 0 1080 1920"><line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#3A2A26" stroke-width="4" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/><circle cx="{c}" cy="{d}" r="9" fill="#FFF4EA" stroke="#3A2A26" stroke-width="4"/></svg><div class="pill" style="left:{l["x"]}px;top:{l["y"]}px">{l["text"]}</div></div>')
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "s0", "s1", "stagger", "kicks")} for l in LAYERS if l["t0"] < UNTIL])
    js = """
const tl = gsap.timeline({paused: true}); const CFG = %s; const END = %s; const CAPS = %s;
for (const l of CFG) {
  const el = document.getElementById(l.id); const t1 = Math.min(l.t1, END);
  if (l.kind === 'clip') continue;   // the engine plays <video class="clip"> by data-start/duration
  tl.set(el, {visibility: 'visible'}, l.t0); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1);
  if (l.kind === 'plate') {
    tl.fromTo(el.querySelector('.mv'), {scale: l.s0}, {scale: l.s1, duration: t1 - l.t0, ease: 'sine.inOut', immediateRender: false}, l.t0);
    tl.fromTo(el.querySelector('.mv'), {filter: 'blur(14px)'}, {filter: 'blur(0px)', duration: 0.16, ease: 'power2.out', immediateRender: false}, l.t0);
    (l.kicks || []).forEach(([t, sc, o]) => { if (t < t1) tl.fromTo(el.querySelector('.kk'), {scale: 1, transformOrigin: o}, {scale: sc, transformOrigin: o, duration: 0.16, ease: 'power3.out', immediateRender: false}, t); });
  }
  if (l.kind === 'head') {
    const ls = el.querySelectorAll('.ln').length ? el.querySelectorAll('.ln') : [el.querySelector('.h')];
    ls.forEach((x, i) => tl.fromTo(x, {scaleX: 1.25, scaleY: 0.7, y: 40, opacity: 0}, {scaleX: 1, scaleY: 1, y: 0, opacity: 1, duration: 0.32, ease: 'back.out(2.4)', immediateRender: false}, l.t0 + i * (l.stagger || 0)));
  }
  if (l.kind === 'tag' || l.kind === 'logo') {
    tl.fromTo(el.firstElementChild, {scaleX: 1.3, scaleY: 0.6, opacity: 0}, {scaleX: 1, scaleY: 1, opacity: 1, duration: 0.34, ease: 'back.out(2.6)', immediateRender: false}, l.t0);
  }
  if (l.kind === 'screen') {
    tl.fromTo(el.firstElementChild, {opacity: 0, scale: 0.96}, {opacity: 1, scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, l.t0);
  }
  if (l.kind === 'label') {
    tl.fromTo(el.querySelector('.pill'), {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.28, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
    tl.fromTo(el.querySelector('line'), {attr: {'stroke-dashoffset': 1}}, {attr: {'stroke-dashoffset': 0}, duration: 0.3, ease: 'power2.out', immediateRender: false}, l.t0 + 0.08);
    tl.fromTo(el.querySelector('circle'), {scale: 0, transformOrigin: '50%% 50%%'}, {scale: 1, duration: 0.2, ease: 'back.out(3)', immediateRender: false}, l.t0 + 0.32);
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.18, ease: 'power1.in'}, t1 - 0.18);
  }
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // the clay ribbon: squash in, words rise on their stamps, active word blue, squash out
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {scaleX: 0.55, scaleY: 0.7, opacity: 0}, {scaleX: 1, scaleY: 1, opacity: 1, duration: 0.22, ease: 'back.out(2.2)', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => {
    const x = ws[i];
    if (w.s - 0.04 > c.t0) tl.fromTo(x, {opacity: 0}, {opacity: 0.3, duration: 0.12, immediateRender: false}, c.t0);   // the phrase shows faded: read ahead
    tl.fromTo(x, {opacity: 0.3, y: 10}, {opacity: 1, y: 0, duration: 0.16, ease: 'power3.out', immediateRender: false}, Math.max(c.t0, w.s - 0.04));
    if (!w.hot) {
      tl.fromTo(x, {color: '#3E5C8A', scaleY: 0.86, scaleX: 1.08}, {color: '#3E5C8A', scaleY: 1, scaleX: 1, duration: 0.14, ease: 'back.out(3)', immediateRender: false}, w.s);
      tl.to(x, {color: '#3A2A26', duration: 0.12}, Math.max(w.s + 0.15, w.e));
    } else {
      tl.fromTo(x, {scale: 1.25}, {scale: 1.08, duration: 0.22, ease: 'back.out(2.6)', immediateRender: false}, w.s);
    }
  });
  if (c.t1 < END) tl.to(rb, {scaleX: 0.85, scaleY: 0.6, opacity: 0, duration: 0.12, ease: 'power2.in'}, c.t1 - 0.12);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>002 gin vs vodka</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{UNTIL}">
{chr(10).join(parts)}
<div id="vig"></div><div id="grain"></div>
{chr(10).join(f'<div class="cap" id="{c["id"]}" style="top:{c["y"]}px"><div class="rb">' + "".join(f'<span class="cw{" hot" if x["hot"] else ""}">{x["w"]}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)}
</div>
<script>{js}</script>
</body></html>"""

def build():
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "fonts/Fredoka-600.woff2"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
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
