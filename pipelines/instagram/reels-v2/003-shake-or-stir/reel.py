#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 003 shake-or-stir (Swiss typographic look; engine from 002) in HyperFrames from the beat config below.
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

SCREEN = (213, 212, 644, 1316, 30)   # the phone screen below the notch (x, y, w, h, radius) — measured on img/raw/phone.png
# ---- beats (times from the word stamps; see storyboard.md) ----
KEN = os.path.expanduser("~/.claude/skills/brag/assets/sfx/impact")
B = {k: v for k, v in L.items()}
LOGO_T = round(B["b12"][1] + 0.25, 3)            # sonic logo right after the last word
LOGO_AUDIBLE = 0.79                              # logo-a-clink.wav is audible from 0.16 s to 0.79 s (> -45 dBFS)
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)     # hard end 0.25 s after the logo rings out (S5/AU6)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)       # each beat's cut lands just before its first word
STIR1 = w("b02", "stir"); SHAKE_T = w("b10", "shake")
LAYERS = [
  # b01 hook: the tuxedo, the shaker (Kling clip); SHAKEN? WRONG.
  {"id": "c0", "kind": "clip", "src": "clips/frame0.mp4", "t0": 0, "t1": STIR1},
  {"id": "h0", "kind": "head", "t0": 0.0, "t1": STIR1, "x": 500, "y": 250, "wd": 560, "align": "left", "size": 124, "html": "<span class='ln'>SHAKEN?</span><span class='ln a'>WRONG.</span>", "stagger": w("b01", "wrong") - 0.05},
  {"id": "l0", "kind": "label", "t0": 0.2, "t1": 1.3, "text": "SHAKER", "x": 70, "y": 330, "line": [180, 395, 260, 520]},
  {"id": "l0b", "kind": "label", "t0": w("b01", "martini"), "t1": STIR1, "text": "MARTINI", "x": 700, "y": 1200, "line": [800, 1265, 880, 1400]},
  # b02 the official recipe: stir
  {"id": "p1", "kind": "plate", "src": "img/raw/stir.png", "t0": STIR1, "t1": C("b03"), "s0": 1.02, "s1": 1.1, "origin": "62% 60%"},
  {"id": "h1", "kind": "head", "t0": STIR1, "t1": C("b03"), "x": 64, "y": 250, "wd": 600, "align": "left", "size": 120, "html": "<span class='ln'>THE RECIPE:</span><span class='ln a'>STIR</span>", "stagger": 0.1},
  # b03 shaking = air bubbles
  {"id": "p2", "kind": "plate", "src": "img/raw/bubbles.png", "t0": C("b03"), "t1": C("b04"), "s0": 1.0, "s1": 1.08, "origin": "50% 60%", "kicks": [(w("b03", "bubbles") - 0.04, 1.2, "50% 55%")]},
  {"id": "h2", "kind": "head", "t0": w("b03", "air"), "t1": C("b04"), "x": 64, "y": 250, "wd": 600, "align": "left", "size": 130, "html": "<span class='ln'>AIR <span class='a'>IN</span></span>"},
  {"id": "l2", "kind": "label", "t0": w("b03", "bubbles"), "t1": C("b04"), "text": "AIR BUBBLES", "x": 560, "y": 760, "line": [700, 830, 560, 1050]},
  # b04 cloudy + frothy (the shaken glass)
  {"id": "p3", "kind": "plate", "src": "img/raw/clearcloudy2.png", "t0": C("b04"), "t1": C("b05"), "s0": 1.0, "s1": 1.06, "origin": "70% 60%", "kicks": [(w("b04", "cloudy") - 0.04, 1.35, "76% 47%")]},
  {"id": "h3", "kind": "head", "t0": w("b04", "cloudy"), "t1": C("b05"), "x": 64, "y": 250, "wd": 700, "align": "left", "size": 120, "html": "<span class='ln'>CLOUDY</span><span class='ln a'>+ FROTHY</span>", "stagger": w("b04", "frothy") - w("b04", "cloudy")},
  {"id": "l3", "kind": "label", "t0": w("b04", "frothy"), "t1": C("b05"), "text": "FROTH", "x": 120, "y": 600, "line": [230, 665, 660, 720]},
  # b05 fine for a daiquiri (lime juice is cloudy anyway)
  {"id": "p4", "kind": "plate", "src": "img/raw/daiquiri3.png", "t0": C("b05"), "t1": C("b06"), "s0": 1.02, "s1": 1.08, "origin": "50% 62%", "kicks": [(w("b05", "lime") - 0.04, 1.3, "28% 78%")]},
  {"id": "h4", "kind": "head", "t0": w("b05", "fine"), "t1": C("b06"), "x": 64, "y": 250, "wd": 700, "align": "left", "size": 120, "html": "<span class='ln'>FINE <span class='a'>HERE</span></span>"},
  {"id": "l4a", "kind": "label", "t0": w("b05", "daiquiri"), "t1": C("b06"), "text": "DAIQUIRI", "x": 90, "y": 700, "line": [220, 765, 560, 860]},
  {"id": "l4b", "kind": "label", "t0": w("b05", "lime"), "t1": C("b06"), "text": "LIME JUICE", "x": 80, "y": 1180, "line": [200, 1245, 300, 1440]},
  # b06 BUT: a martini is only gin and vermouth, both clear
  {"id": "p5", "kind": "plate", "src": "img/raw/bottles.png", "t0": C("b06"), "t1": C("b07"), "s0": 1.0, "s1": 1.08, "origin": "50% 55%"},
  {"id": "l5a", "kind": "label", "t0": w("b06", "gin"), "t1": C("b07"), "text": "GIN", "x": 80, "y": 560, "line": [150, 625, 320, 760]},
  {"id": "l5b", "kind": "label", "t0": w("b06", "vermouth"), "t1": C("b07"), "text": "VERMOUTH", "x": 650, "y": 760, "line": [760, 825, 800, 1000]},
  {"id": "h5", "kind": "head", "t0": w("b06", "both"), "t1": C("b07"), "x": 64, "y": 250, "wd": 900, "align": "left", "size": 120, "html": "<span class='ln'>BOTH <span class='a'>CLEAR</span></span>"},
  # b07 stirring adds no air → clear
  {"id": "p6", "kind": "plate", "src": "img/raw/clear.png", "t0": C("b07"), "t1": C("b08"), "s0": 1.0, "s1": 1.08, "origin": "50% 62%"},
  {"id": "h6", "kind": "head", "t0": w("b07", "air"), "t1": C("b08"), "x": 64, "y": 250, "wd": 800, "align": "left", "size": 120, "html": "<span class='ln'>NO AIR</span><span class='ln a'>= CLEAR</span>", "stagger": w("b07", "clear") - w("b07", "air")},
  {"id": "l6", "kind": "label", "t0": w("b07", "stirring"), "t1": C("b08"), "text": "MARTINI", "x": 640, "y": 1150, "line": [720, 1150, 560, 850]},
  # b08 the rule: clear vs cloudy side by side
  {"id": "p7", "kind": "plate", "src": "img/raw/clearcloudy2.png", "t0": C("b08"), "t1": C("b09"), "s0": 1.0, "s1": 1.06, "origin": "50% 62%"},
  {"id": "h7", "kind": "head", "t0": w("b08", "rule"), "t1": C("b09"), "x": 90, "y": 250, "wd": 900, "align": "center", "size": 140, "html": "<span class='ln'>THE <span class='a'>RULE</span></span>"},
  # b09 if it's all clear → stir (back to the stirring shot)
  {"id": "p8", "kind": "plate", "src": "img/raw/stir.png", "t0": C("b09"), "t1": C("b10"), "s0": 1.0, "s1": 1.04, "origin": "70% 70%", "kicks": [(w("b09", "stir") - 0.04, 1.3, "75% 72%")]},
  {"id": "h8", "kind": "head", "t0": w("b09", "if"), "t1": C("b10"), "x": 64, "y": 250, "wd": 700, "align": "left", "size": 130, "html": "<span class='ln'>ALL CLEAR?</span><span class='ln a'>STIR.</span>", "stagger": w("b09", "stir") - w("b09", "if")},
  # b10 juice, cream or egg → shake
  {"id": "p9", "kind": "plate", "src": "img/raw/jce.png", "t0": C("b10"), "t1": SHAKE_T - 0.04, "s0": 1.0, "s1": 1.05, "origin": "50% 65%"},
  {"id": "l9a", "kind": "label", "t0": w("b10", "juice"), "t1": SHAKE_T - 0.04, "text": "JUICE", "x": 110, "y": 940, "line": [200, 1005, 230, 1240]},
  {"id": "l9b", "kind": "label", "t0": w("b10", "cream"), "t1": SHAKE_T - 0.04, "text": "CREAM", "x": 450, "y": 840, "line": [560, 905, 570, 1200]},
  {"id": "l9c", "kind": "label", "t0": w("b10", "egg"), "t1": SHAKE_T - 0.04, "text": "EGG", "x": 790, "y": 940, "line": [850, 1005, 860, 1250]},
  # "Shake." → the shaker again
  {"id": "c9", "kind": "clip", "src": "clips/shake2.mp4", "t0": SHAKE_T - 0.04, "t1": C("b11")},
  {"id": "h9", "kind": "head", "t0": SHAKE_T - 0.04, "t1": C("b11"), "x": 500, "y": 250, "wd": 560, "align": "left", "size": 150, "html": "<span class='ln a'>SHAKE.</span>"},
  # b11 callback: Bond's martini comes out cloudy
  {"id": "p10", "kind": "plate", "src": "img/raw/clearcloudy2.png", "t0": C("b11"), "t1": C("b12"), "s0": 1.0, "s1": 1.05, "origin": "72% 62%", "kicks": [(w("b11", "cloudy") - 0.04, 1.3, "76% 47%")]},
  {"id": "h10", "kind": "head", "t0": w("b11", "bond"), "t1": C("b12"), "x": 64, "y": 250, "wd": 900, "align": "left", "size": 120, "html": "<span class='ln'>BOND'S MARTINI:</span><span class='ln a'>CLOUDY.</span>", "stagger": w("b11", "cloudy") - w("b11", "bond")},
  # b12 button: the real Elixiary Dry Martini recipe, scrolling to "Stir well."
  {"id": "p11", "kind": "plate", "src": "img/raw/phone.png", "t0": C("b12"), "t1": END, "s0": 1.0, "s1": 1.0, "origin": "50% 50%"},
  {"id": "s11", "kind": "screen", "src": "img/app/recipe-phone.png", "t0": C("b12"), "t1": END, "scroll": [0, 919, w("b12", "recipe"), w("b12", "stir") - 0.1]},
  {"id": "l11", "kind": "label", "t0": w("b12", "stir"), "t1": END, "text": "STIR WELL.", "x": 560, "y": 900, "line": [600, 900, 388, 694]},
  {"id": "g11", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T + 0.16, "t1": END, "cx": 935, "cy": 300, "wd": 200},
]
FK2 = FK
SFX = [  # (t, file, dB) — real recordings + approved ElevenLabs effects; ≤ 2 uses per file (AU5)
  (0.0, f"{FK}/elx-shaker-rattle.wav", -15),            # hook: the shaker (ElevenLabs, approved)
  (STIR1 - 0.05, f"{FK}/elx-bar-spoon-stir.wav", -21),   # the official recipe: stir
  (w("b03", "bubbles") - 0.1, f"{ELX}/elx-soda-fizz.wav", -25),
  (w("b06", "gin") - 0.04, f"{KEN}/impactWood_light_002.ogg", -18),   # accent: bottle set down
  (C("b07") + 0.05, f"{FK}/elx-bar-spoon-stir.wav", -27),            # texture: stirring, quiet
  (w("b09", "stir") - 0.03, f"{ELX}/elx-ice-clink.wav", -12),          # HERO: ice in the mixing glass on "stir"
  (SHAKE_T - 0.04, f"{FK}/elx-shaker-rattle.wav", -16),               # accent: the shaker on "shake"
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -10),    # sonic logo
]
M0, MF = round(B["b01"][1] + 0.2, 3), 4.711       # t3 enters on the bar after the hook; MF = offset in the track at M0
MUSIC = [  # ENTERS → LIFT on the BUT → THIN under the clear/rule set-up → FULL swell into the rule → LIFT → HARD OUT. No STOP.
  (M0, C("b06"), -15), (C("b06"), C("b07"), -12), (C("b07"), B["b09"][0] - 0.06, -24),
  (B["b09"][0] - 0.06, C("b12"), -8), (C("b12"), B["b12"][1] + 0.05, -13)]
XF = 0.08   # crossfade at each level change (same track time, linear fades sum flat)

# ---- kinetic captions: the clay ribbon (owner 2026-10-26: "something like a subtitle, but not traditional", for non-native
# viewers). Verbatim script text on Emma's word stamps; phrase chunks ≤ 26 chars, one line; active word juniper blue with a
# clay squash; the line's stressed word stays blue. The whole phrase shows faded (30 %) so readers can read ahead. Hidden while display type shows the same words (13 §6).
RAIL_Y, RAIL_TOP_Y, RAIL_MAX = 1410, 300, 28
RAIL_HIDE = {"b01"}                             # SHAKEN? WRONG. carries the hook
RAIL_HIDE_PHRASES = set()
RAIL_TOP = set()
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
        norm = lambda t: re.sub(r"[^\w']", "", t).lower()
        while len(stamps) > len(toks):           # the transcriber heard a stray extra word (e.g. "To the rule"): drop the
            k = next((i for i in range(len(stamps)) if i >= len(toks) or norm(stamps[i]["w"]) != norm(toks[i])), len(stamps) - 1)
            nxt = stamps[k + 1] if k + 1 < len(stamps) else None   # first mismatch, keeping its start on the next word
            if nxt: nxt = dict(nxt, s=stamps[k]["s"]); stamps[k + 1] = nxt
            del stamps[k]
        while len(stamps) < len(toks):           # the transcriber dropped a word (e.g. "Every"): give it the gap before its neighbour
            k = next((i for i in range(len(toks)) if i >= len(stamps) or norm(stamps[i]["w"]) != norm(toks[i])), len(stamps))
            t0 = stamps[k - 1]["e"] if k > 0 else max(s - 0.02, (stamps[0]["s"] - 0.35) if stamps else s)
            t1 = stamps[k]["s"] if k < len(stamps) else e
            stamps.insert(k, {"w": toks[k], "s": round(t0, 3), "e": round(max(t1, t0 + 0.12), 3)})
        assert len(stamps) == len(toks), (lid, toks, [x["w"] for x in stamps])
        words = [{"w": t, "s": x["s"], "e": x["e"], "hot": re.sub(r"[^\w']", "", t).lower() == hot.get(lid)} for t, x in zip(toks, stamps)]
        phrases, cur = [], []                    # break on punctuation, then keep each phrase to one line
        for wd in words:
            cur.append(wd)
            if re.search(r"[,.:?!]$", wd["w"]): phrases.append(cur); cur = []
        if cur: phrases.append(cur)
        merged = []                              # a short comma phrase joins the next one when both fit on one line
        for ph in phrases:
            if merged and merged[-1][-1]["w"].endswith(",") and len(" ".join(x["w"] for x in merged[-1] + ph)) <= RAIL_MAX:
                merged[-1] = merged[-1] + ph
            else:
                merged.append(ph)
        phrases = merged
        def bal(ph):                             # too long for one line → two even halves at a word boundary
            if len(" ".join(x["w"] for x in ph)) <= RAIL_MAX or len(ph) < 2: return [ph]
            k = min(range(1, len(ph)), key=lambda i: max(len(" ".join(x["w"] for x in ph[:i])), len(" ".join(x["w"] for x in ph[i:]))))
            return bal(ph[:k]) + bal(ph[k:])
        split = [q for ph in phrases for q in bal(ph)]
        for k, ph in enumerate(split):
            if lid in RAIL_HIDE or (lid, k) in RAIL_HIDE_PHRASES: continue
            chunks.append({"id": f"cap_{lid}_{k}", "t0": round(ph[0]["s"] - 0.06, 3), "y": RAIL_TOP_Y if lid in RAIL_TOP else RAIL_Y, "words": ph})
    heads = [(l["t0"], l["t1"], set(re.findall(r"[a-z']+", re.sub(r"<[^>]+>", " ", l["html"]).lower()))) for l in LAYERS if l["kind"] in ("head", "tag")]
    def shown(c):                                # 13 §6: never caption words that display type already shows at that moment
        ws = {re.sub(r"[^a-z']", "", x["w"].lower()) for x in c["words"]}
        return any(h0 < c["words"][-1]["e"] and h1 > c["t0"] and ws <= hw for h0, h1, hw in heads)
    chunks = [c for c in chunks if not shown(c)]
    for i, c in enumerate(chunks):               # each phrase holds until the next one starts (max 0.6 s after its last word)
        nxt = chunks[i + 1]["t0"] if i + 1 < len(chunks) else UNTIL
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T + 0.14), 3)   # clear before the logo pops in
    return [c for c in chunks if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:Archivo;src:url(assets/Archivo.woff2) format('woff2');font-weight:100 900;font-stretch:62% 125%;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#121212}
.lay{position:absolute;inset:0;visibility:hidden}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;filter:grayscale(1) contrast(1.15)}
.plate{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.mv img{filter:grayscale(1) contrast(1.15)}
.h{position:absolute;font:900 120px/.92 Archivo,sans-serif;font-stretch:80%;color:#121212;text-transform:uppercase;letter-spacing:-1px}
.h .ln{display:table;background:#F2EFE8;padding:10px 18px 4px;margin-bottom:8px}.h .a{color:#E1251B}
.h[style*="center"] .ln{margin-left:auto;margin-right:auto}
.pill{position:absolute;font:800 40px/1 Archivo,sans-serif;font-stretch:85%;text-transform:uppercase;letter-spacing:1px;color:#F2EFE8;background:#121212;padding:14px 20px 12px;border-radius:3px;white-space:nowrap}
svg.ln{position:absolute;inset:0}
.h.card .ln{background:#F2EFE8}
.tag{position:absolute;width:800px;text-align:center;font:900 110px/1 Archivo,sans-serif;font-stretch:80%;color:#121212;letter-spacing:1px}
.scr{position:absolute;overflow:hidden;background:#fff}.scr img{width:100%;display:block}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 14px;padding:10px 24px 6px;border-radius:3px;background:#F2EFE8;transform-origin:50% 50%}
.cap .cw{font:800 58px/1.15 Archivo,sans-serif;font-stretch:85%;color:#121212;opacity:0;display:inline-block;transform-origin:50% 80%;white-space:nowrap}
.cap .cw.hot{color:#E1251B}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 55%,rgba(0,0,0,.35));pointer-events:none}
#grain{position:absolute;inset:-50%;opacity:.08;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none}"""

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
            clip = f'clip-path:{l["clip"]};' if l.get("clip") else ""
            parts.append(f'<div class="lay" id="{l["id"]}" style="{clip}">{fill}<div class="kk" style="position:absolute;inset:0"><div class="mv" style="position:absolute;inset:0;transform-origin:{l.get("origin","50% 50%")}"><img src="assets/{os.path.basename(l["src"])}" style="position:absolute;left:{(1080 - wd) / 2 + l.get("dx", 0)}px;top:{dy}px;width:{wd}px;height:{ht}px;{feather}">{kids}</div></div></div>')
        elif l["kind"] == "dim":
            parts.append(f'<div class="lay" id="{l["id"]}" style="clip-path:{l["clip"]}"><div style="position:absolute;inset:0;background:#000"></div></div>')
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
            parts.append(f'<div class="lay" id="{l["id"]}"><svg class="ln" viewBox="0 0 1080 1920"><line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#E1251B" stroke-width="5" stroke-linecap="square" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/><circle cx="{c}" cy="{d}" r="9" fill="#E1251B" stroke="#F2EFE8" stroke-width="3"/></svg><div class="pill" style="left:{l["x"]}px;top:{l["y"]}px">{l["text"]}</div></div>')
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "s0", "s1", "stagger", "kicks", "scroll")} for l in LAYERS if l["t0"] < UNTIL])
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
    ls.forEach((x, i) => tl.fromTo(x, {y: 60, opacity: 0}, {y: 0, opacity: 1, duration: 0.12, ease: 'expo.out', immediateRender: false}, l.t0 + i * (l.stagger || 0)));
  }
  if (l.kind === 'tag' || l.kind === 'logo') {
    tl.fromTo(el.firstElementChild, {y: 50, opacity: 0}, {y: 0, opacity: 1, duration: 0.12, ease: 'expo.out', immediateRender: false}, l.t0);
  }
  if (l.kind === 'screen') {
    tl.fromTo(el.firstElementChild, {opacity: 0, scale: 0.96}, {opacity: 1, scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, l.t0);
    if (l.scroll) tl.fromTo(el.querySelector('img'), {y: -l.scroll[0]}, {y: -l.scroll[1], duration: l.scroll[3] - l.scroll[2], ease: 'power2.inOut', immediateRender: false}, l.scroll[2]);
  }
  if (l.kind === 'dim') {
    tl.fromTo(el.firstElementChild, {opacity: 0}, {opacity: 0.6, duration: 0.18, ease: 'power1.out', immediateRender: false}, l.t0);
  }
  if (l.kind === 'label') {
    tl.fromTo(el.querySelector('.pill'), {x: -30, opacity: 0}, {x: 0, opacity: 1, duration: 0.12, ease: 'expo.out', immediateRender: false}, l.t0);
    tl.fromTo(el.querySelector('line'), {attr: {'stroke-dashoffset': 1}}, {attr: {'stroke-dashoffset': 0}, duration: 0.3, ease: 'power2.out', immediateRender: false}, l.t0 + 0.08);
    tl.fromTo(el.querySelector('circle'), {scale: 0, transformOrigin: '50%% 50%%'}, {scale: 1, duration: 0.2, ease: 'back.out(3)', immediateRender: false}, l.t0 + 0.32);
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.18, ease: 'power1.in'}, t1 - 0.18);
  }
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // the clay ribbon: squash in, words rise on their stamps, active word blue, squash out
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {y: 40, opacity: 0}, {y: 0, opacity: 1, duration: 0.12, ease: 'expo.out', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => {
    const x = ws[i];
    if (w.s - 0.04 > c.t0) tl.fromTo(x, {opacity: 0}, {opacity: 0.3, duration: 0.12, immediateRender: false}, c.t0);   // the phrase shows faded: read ahead
    tl.fromTo(x, {opacity: 0.3, y: 10}, {opacity: 1, y: 0, duration: 0.16, ease: 'power3.out', immediateRender: false}, Math.max(c.t0, w.s - 0.04));
    if (!w.hot) {
      tl.fromTo(x, {color: '#E1251B', y: 8}, {color: '#E1251B', y: 0, duration: 0.1, ease: 'expo.out', immediateRender: false}, w.s);
      tl.to(x, {color: '#121212', duration: 0.08}, Math.max(w.s + 0.15, w.e));
    } else {
      tl.fromTo(x, {scale: 1.18}, {scale: 1.04, duration: 0.14, ease: 'expo.out', immediateRender: false}, w.s);
    }
  });
  if (c.t1 < END) tl.to(rb, {opacity: 0, duration: 0.06}, c.t1 - 0.06);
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
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "fonts/Archivo.woff2"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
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
