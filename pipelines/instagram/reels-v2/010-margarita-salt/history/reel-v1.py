#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 010 margarita-salt (Isometric diorama look; engine from 009)
in HyperFrames. Ground: a soft sky gradient. Objects: isometric miniatures on floating tiles (free web-UI sheets →
cutout.swift) placed by centre and width, with `pop` / drop / cut entrances and moves. In code (type is allowed): the hook
and section heads, white-pill tags on leader lines, the taste meter (BITTER / SWEET / SOUR rows with level bars), the wipe
mask that clears the salt rim. Captions: a clay-ribbon rail on the narrator's word stamps. Engine and timeline INLINE.
Audio: af_bella + music t2 + foley → out/cues.json → audio_balance --fix → mix.py → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() == word]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

SKY, INK, GREEN, AMBER, PLUM = "#E8EEF0", "#1F2A30", "#2F7A57", "#F5C451", "#3B2F4A"
LOGO_T = round(B["s07"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)       # each beat's cut lands just before its first word
PINCH = w("s06b", "pinch")                       # the reveal word: hero sound + music hit land here
E = "img/el/"
METER = {"x": 120, "y": 300, "row": 120}         # taste meter: rows of [icon] NAME [bar]

LAYERS = [
  # s01 hook: the salted margarita lands at scale; MARGARITA SALT / isn't for saltiness reads on frame 0
  {"id": "g1", "kind": "obj", "src": E + "glass_salted.png", "t0": 0, "t1": C("s03"), "cx": 540, "cy": 1160, "wd": 840, "in": "settle",
   "moves": [(C("s02"), 0.45, {"y": -390, "scale": 0.52})],
   "kicks": [(w("s01", "isn't") - 0.05, 1.16, "50% 38%"), (w("s01", "salty") - 0.05, 1.0, "50% 38%"), (w("s02", "tastes") - 0.05, 1.08, "50% 50%")]},
  {"id": "h1", "kind": "head", "t0": 0, "t1": C("s02"), "y": 236, "size": 118, "html": "<span class='ln a'>MARGARITA SALT</span><span class='ln pl'><b>isn't</b> for saltiness</span>"},
  # s02 everything else in the glass: three ingredient tiles pop round the glass on "changes / everything / glass"
  {"id": "h2", "kind": "head", "t0": w("s02", "changes"), "t1": C("s03"), "y": 236, "size": 96, "html": "<span class='ln'>IT CHANGES</span><span class='ln a'>EVERY TASTE</span>", "stagger": w("s02", "everything") - w("s02", "changes")},
  {"id": "i1", "kind": "obj", "src": E + "tequila.png", "t0": w("s02", "everything"), "t1": C("s03"), "cx": 200, "cy": 1130, "wd": 300, "hmax": 400, "in": "pop", "kicks": [(w("s02", "tastes") - 0.05, 1.08, "50% 50%")]},
  {"id": "i2", "kind": "obj", "src": E + "lime.png", "t0": w("s02", "everything") + 0.18, "t1": C("s03"), "cx": 540, "cy": 1250, "wd": 260, "hmax": 230, "in": "pop", "kicks": [(w("s02", "tastes") - 0.05, 1.08, "50% 50%")]},
  {"id": "i3", "kind": "obj", "src": E + "liqueur.png", "t0": w("s02", "everything") + 0.36, "t1": C("s03"), "cx": 870, "cy": 1130, "wd": 300, "hmax": 400, "in": "pop", "kicks": [(w("s02", "tastes") - 0.05, 1.08, "50% 50%")]},
  {"id": "t1", "kind": "tag", "t0": w("s02", "everything") + 0.25, "t1": C("s03"), "text": "Tequila", "x": 200, "y": 1340},
  {"id": "t2", "kind": "tag", "t0": w("s02", "everything") + 0.43, "t1": C("s03"), "text": "Lime", "x": 540, "y": 1420},
  {"id": "t3", "kind": "tag", "t0": w("s02", "everything") + 0.61, "t1": C("s03"), "text": "Orange liqueur", "x": 830, "y": 1340},
  # s03 cut to the tongue tile; the lime and the liqueur hop on; only the liqueur lights BITTER (full bar)
  {"id": "tg", "kind": "obj", "src": E + "tongue.png", "t0": C("s03"), "t1": C("s06"), "cx": 540, "cy": 1180, "wd": 900, "in": "cut",
   "kicks": [(w("s03", "bitterness") - 0.05, 1.1, "50% 50%"), (C("s04"), 1.22, "60% 45%"), (w("s04", "down") - 0.05, 1.0, "50% 50%"), (w("s04", "tongue") - 0.05, 1.32, "45% 55%"), (w("s05", "sweet") - 0.05, 1.0, "50% 50%")]},
  {"id": "l3", "kind": "obj", "src": E + "lime.png", "t0": C("s03") + 0.15, "t1": C("s04"), "cx": 330, "cy": 1000, "wd": 250, "hmax": 270, "in": "drop"},
  {"id": "q3", "kind": "obj", "src": E + "liqueur.png", "t0": w("s03", "liqueur"), "t1": C("s04"), "cx": 760, "cy": 930, "wd": 270, "hmax": 380, "in": "drop",
   "kicks": [(w("s03", "bitterness") - 0.05, 1.12, "70% 50%")]},
  {"id": "m", "kind": "meter", "t0": w("s03", "bitterness") - 0.05, "t1": C("s06"),
   "rows": [{"name": "Bitter", "icon": E + "liqueur.png", "col": PLUM, "t": w("s03", "bitterness") - 0.05, "lv": [(w("s03", "bitterness"), 0.92), (w("s04", "down") - 0.1, 0.18)]},
            {"name": "Sweet", "icon": E + "liqueur.png", "col": AMBER, "t": w("s05", "sweet") - 0.08, "lv": [(w("s05", "sweet"), 0.5), (w("s05", "more") - 0.05, 0.86)]},
            {"name": "Sour", "icon": E + "lime.png", "col": GREEN, "t": w("s05", "sour") - 0.08, "lv": [(w("s05", "sour"), 0.5), (w("s05", "more") - 0.05, 0.82)]}],
   "kicks": [(w("s04", "down") - 0.12, 1.04, "50% 10%"), (w("s04", "tongue") - 0.05, 1.0, "20% 10%")]},
  # taste tint: the ground takes the colour of the active taste (bitter plum → sky when the salt lands → sweet amber → sour green)
  {"id": "gb", "kind": "ground", "t0": w("s03", "bitterness") - 0.05, "t1": w("s04", "down") - 0.02, "col": "#4A3B5C"},
  {"id": "gs", "kind": "ground", "t0": w("s05", "sweet") - 0.05, "t1": w("s05", "sour") - 0.03, "col": "#F6DE9A"},
  {"id": "gr", "kind": "ground", "t0": w("s05", "sour") - 0.05, "t1": C("s06"), "col": "#BFE3C8"},
  # s04 BUT (peak 1): the salt cellar tips over the tongue; the BITTER bar drops on "down"
  {"id": "sc", "kind": "obj", "src": E + "cellar.png", "t0": C("s04"), "t1": C("s05") + 0.3, "cx": 760, "cy": 860, "wd": 340, "hmax": 360, "in": "drop",
   "moves": [(w("s04", "salt") + 0.1, 0.35, {"rotation": -18}), (C("s05"), 0.3, {"y": -700})]},
  {"id": "t4", "kind": "tag", "t0": w("s04", "salt"), "t1": C("s05"), "text": "Salt", "x": 520, "y": 840, "line": [580, 840, 640, 860]},
  {"id": "t5", "kind": "tag", "t0": w("s04", "tongue") - 0.05, "t1": C("s06"), "text": "Tongue", "x": 260, "y": 960, "line": [330, 990, 430, 1120]},
  # s06 back to the glass: SALT RIM on the rim, then the salt wipes off (the clean glass revealed under a moving mask)
  {"id": "g6c", "kind": "obj", "src": E + "glass_clean.png", "t0": C("s06"), "t1": C("s06b"), "cx": 540, "cy": 1090, "wd": 860, "in": "cut"},
  {"id": "g6", "kind": "obj", "src": E + "glass_salted.png", "t0": C("s06"), "t1": C("s06b"), "cx": 540, "cy": 1090, "wd": 860, "in": "cut", "wipe": w("s06", "rim") - 0.05},
  {"id": "h6", "kind": "head", "t0": C("s06") + 0.05, "t1": C("s06b"), "y": 250, "size": 110, "html": "<span class='ln'>NO RIM</span><span class='ln a'>NEEDED</span>", "stagger": 0.2},
  {"id": "t6", "kind": "tag", "t0": w("s06", "need") - 0.05, "t1": B["s06"][1] + 0.15, "text": "Salt rim", "x": 850, "y": 590, "line": [880, 622, 930, 760]},
  # s06b reveal (peak 2): a pinch of salt drops into the open shaker; A PINCH IN THE SHAKER = A SALT RIM
  {"id": "gk", "kind": "ground", "t0": C("s06b"), "t1": C("s07"), "col": "#2F7A57"},
  {"id": "sk", "kind": "obj", "src": E + "shaker.png", "t0": C("s06b"), "t1": C("s07"), "cx": 540, "cy": 1170, "wd": 640, "hmax": 760, "in": "cut",
   "kicks": [(PINCH - 0.05, 1.22, "50% 30%"), (w("s06b", "same") - 0.05, 0.92, "50% 50%")]},
  {"id": "pn", "kind": "obj", "src": E + "pinch.png", "t0": C("s06b") + 0.2, "t1": C("s07"), "cx": 523, "cy": 540, "wd": 360, "hmax": 380, "in": "drop",
   "moves": [(PINCH - 0.1, 0.4, {"y": 120}), (w("s06b", "same") - 0.05, 0.45, {"x": 700, "y": -200})]},
  {"id": "t7", "kind": "tag", "t0": PINCH, "t1": C("s07"), "text": "A small pinch", "x": 235, "y": 760},
  {"id": "t8", "kind": "tag", "t0": w("s06b", "shaker") - 0.05, "t1": C("s07"), "text": "Shaker", "x": 250, "y": 1080, "line": [330, 1080, 400, 1080]},
  {"id": "h7", "kind": "head", "t0": w("s06b", "same") - 0.05, "t1": C("s07"), "y": 236, "size": 80, "light": True, "html": "<span class='ln'>A PINCH IN THE SHAKER</span><span class='ln a'>= A SALT RIM</span>", "stagger": 0.25},
  # s07 button: the margarita back on its tile (frame-0 echo), clean rim; the title says what the voice says
  {"id": "g8", "kind": "obj", "src": E + "glass_clean.png", "t0": C("s07"), "t1": END, "cx": 540, "cy": 1210, "wd": 780, "in": "settle"},
  {"id": "h8", "kind": "head", "t0": C("s07"), "t1": END, "y": 236, "size": 96, "html": "<span class='ln'>SAVE THIS FOR YOUR</span><span class='ln a'>NEXT MARGARITA</span>", "stagger": 0.2},
  {"id": "g9", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T + 0.16, "t1": END, "cx": 540, "cy": 515, "wd": 120},
]

SFX = [  # (t, file, dB) — library foley + three ElevenLabs effects (sprinkle, rim wipe, shaker snap); ≤ 2 uses per file (AU5)
  (0.02, f"{FK}/elx-salt-sprinkle.wav", -13),                        # hook: salt crystals patter as the glass lands
  (0.10, f"{FK}/elx-glass-clink.wav", -18),                          # the glass set down
  (w("s02", "everything") - 0.04, f"{FK}/elx-snap.wav", -22),        # tiles pop (light)
  (w("s03", "liqueur") - 0.02, f"{FK}/elx-bottle-set.wav", -18),     # the liqueur lands on the tongue tile
  (w("s04", "salt") + 0.05, f"{FK}/elx-salt-pour.wav", -14),         # accent: the salt rains (peak 1)
  (w("s06", "rim") - 0.12, f"{FK}/elx-rim-wipe-short.wav", -15),               # transition: the rim wipes clean
  (PINCH - 0.35, f"{FK}/elx-salt-shaker-snap.wav", -6),              # HERO: grains ring in the shaker, the cap snaps (peak at +1.4 s)
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -10),   # sonic logo
]
M0 = round(B["s01"][1] + 0.12, 3)                 # music enters after the hook words
MF = round(16.38 - (PINCH - M0), 3)               # t2's strong hit (16.38 s) lands on "pinch"
MUSIC = [  # ENTERS → SPARSE → BED → LIFT (peak 1) → BED → THIN (anticipation) → FULL on "pinch" → BED → HARD OUT
  (M0, C("s03"), -19), (C("s03"), C("s04"), -16), (C("s04"), C("s05"), -11), (C("s05"), C("s06"), -15),
  (C("s06"), PINCH - 0.06, -26), (PINCH - 0.06, C("s07"), -7), (C("s07"), B["s07"][1] + 0.05, -14)]
XF = 0.08

# ---- kinetic captions: clay-ribbon variant. Verbatim script text on the word stamps; phrase chunks (≤ 24 chars, one line) on
# a white rounded ribbon; the phrase shows faded to read ahead, each word lands on its onset, the active word turns green, the
# line's stressed word stays green. Hidden where display type shows the same words (13 §6).
CAP_Y, CAP_MAX = 1500, 24
RAIL_HIDE = {"s01"}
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
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(ws[0]["s"] - 0.06, 3), "words": ws} for i, (lid, ws) in enumerate(chunks)]
    heads = [(l["t0"], l["t1"], set(re.findall(r"[a-z0-9'-]+", re.sub(r"<[^>]+>", " ", l["html"]).lower()))) for l in LAYERS if l["kind"] == "head"]
    STOP = {"a", "the"}
    def shown(c):   # hidden when every content word is on screen in display type (13 §6)
        ws = {re.sub(r"[^a-z0-9'-]", "", x["w"].lower()) for x in c["words"]} - STOP
        return any(h0 < c["words"][-1]["e"] and h1 > c["t0"] and ws <= hw for h0, h1, hw in heads)
    out = [c for c in out if not shown(c)]
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T + 0.14), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:PJS;src:url(assets/PlusJakartaSans-latin.woff2) format('woff2');font-weight:200 800;font-display:block}
@font-face{font-family:Inter;src:url(assets/Inter-latin.woff2) format('woff2');font-weight:100 900;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(120% 75% at 50% 42%,#F4F7F8 0%,#E8EEF0 55%,#D7E1E5 100%)}
.lay{position:absolute;inset:0;visibility:hidden}.lay.top{z-index:5}.lay.obj{z-index:3}
.ow{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 22px 22px rgba(31,42,48,.18))}
.h{position:absolute;left:50px;width:980px;text-align:center;font:800 120px/1.02 PJS,sans-serif;color:#1F2A30;letter-spacing:-1px}
.h .ln{display:block;white-space:nowrap}.h .a{color:#2F7A57}.h.lt{color:#fff}.h.lt .a{color:#F5C451}
.h .pl{display:inline-block;margin-top:18px;font:600 .42em/1 Inter,sans-serif;letter-spacing:2px;text-transform:uppercase;background:#fff;color:#1F2A30;border-radius:60px;padding:16px 34px;box-shadow:0 10px 24px rgba(31,42,48,.14)}
.h .pl b{color:#C2452D;font-weight:800}
.tg{position:absolute;transform:translate(-50%,-50%);font:600 40px/1 Inter,sans-serif;letter-spacing:2px;text-transform:uppercase;color:#1F2A30;background:#fff;border-radius:50px;padding:14px 28px;white-space:nowrap;box-shadow:0 8px 20px rgba(31,42,48,.16)}
svg.ln{position:absolute;inset:0}
.mt{position:absolute;width:840px;background:rgba(255,255,255,.88);border-radius:34px;padding:22px 30px;box-shadow:0 16px 36px rgba(31,42,48,.16)}
.mr{display:flex;align-items:center;gap:22px;height:96px;overflow:hidden}.mr img{width:74px;height:74px;object-fit:contain}
.mr span{width:190px;font:700 44px/1 PJS,sans-serif;color:#1F2A30;text-transform:uppercase;letter-spacing:1px}
.mr .br{flex:1;height:34px;border-radius:20px;background:rgba(31,42,48,.1);overflow:hidden}.mr .br i{display:block;height:100%;width:100%;border-radius:20px;transform:scaleX(0);transform-origin:0 50%}
.mr .ar{width:44px;font:800 44px/1 PJS,sans-serif;text-align:center}
.wp{position:absolute;inset:0}.gd{position:absolute;inset:0}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 16px;padding:14px 34px 18px;background:#fff;border-radius:40px;box-shadow:0 10px 24px rgba(31,42,48,.18)}
.cap .cw{font:700 68px/1.1 PJS,sans-serif;color:#1F2A30;opacity:0;display:inline-block;white-space:nowrap}
.cap .cw.hot{color:#2F7A57}
#grain{position:absolute;inset:-50%;opacity:.025;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none;z-index:7}"""

def obj_box(l):
    W, H = size(l["src"]); wd = l["wd"]; ht = wd * H / W
    if l.get("hmax") and ht > l["hmax"]: ht = l["hmax"]; wd = ht * W / H
    return l["cx"] - wd / 2, l["cy"] - ht / 2, wd, ht

def html():
    parts = []
    for l in LAYERS:
        if l["t0"] >= UNTIL: continue
        k = l["kind"]
        if k == "obj":
            x, y, wd, ht = obj_box(l)
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px;transform-origin:50% 90%"><img class="ob" src="assets/{os.path.basename(l["src"])}"></div></div></div>')
        elif k == "head":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="h{" lt" if l.get("light") else ""}" style="top:{l["y"]}px;font-size:{l["size"]}px">{l["html"]}</div></div>')
        elif k == "tag":
            ln = ""
            if l.get("line"):
                a, b, c, d = l["line"]
                ln = f'<svg class="ln" viewBox="0 0 1080 1920"><line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{INK}" stroke-width="4" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/><circle cx="{c}" cy="{d}" r="11" fill="{GREEN}" stroke="#fff" stroke-width="4"/></svg>'
            parts.append(f'<div class="lay top" id="{l["id"]}">{ln}<div class="tg" style="left:{l["x"]}px;top:{l["y"]}px">{l["text"]}</div></div>')
        elif k == "meter":
            rows = "".join(f'<div class="mr" data-i="{i}"><img src="assets/{os.path.basename(r["icon"])}"><span>{r["name"]}</span><div class="br"><i style="background:{r["col"]}"></i></div><b class="ar" style="color:{r["col"]}"></b></div>' for i, r in enumerate(l["rows"]))
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="mt" style="left:{METER["x"]}px;top:{METER["y"]}px">{rows}</div></div>')
        elif k == "ground":
            parts.append(f'<div class="lay" id="{l["id"]}" style="z-index:1"><div class="gd" style="background:radial-gradient(120% 75% at 50% 45%,{l["col"]} 0%,{l["col"]} 55%,{l["col"]}dd 100%)"></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "moves", "kicks", "rows", "wipe", "line")} for l in LAYERS if l["t0"] < UNTIL])
    js = """
const tl = gsap.timeline({paused: true}); const CFG = %s; const END = %s; const CAPS = %s;
for (const l of CFG) {
  const el = document.getElementById(l.id); const t1 = Math.min(l.t1, END);
  tl.set(el, {visibility: 'visible'}, l.t0); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1);
  if (l.kind === 'obj') {
    const im = el.querySelector('.ow'), mo = el.querySelector('.mo');
    if (l.in === 'settle') tl.fromTo(im, {scale: 1.1, y: -60}, {scale: 1, y: 0, duration: 0.45, ease: 'back.out(1.6)', immediateRender: false}, l.t0);
    if (l.in === 'pop') tl.fromTo(im, {scale: 1.3, y: 34, opacity: 0}, {scale: 1, y: 0, opacity: 1, duration: 0.3, ease: 'expo.out', immediateRender: false}, l.t0);
    if (l.in === 'drop') tl.fromTo(im, {y: -900}, {y: 0, duration: 0.42, ease: 'back.out(1.5)', immediateRender: false}, l.t0);
    if (l.in === 'cut') tl.fromTo(im, {scale: 1.06}, {scale: 1, duration: 0.35, ease: 'power2.out', immediateRender: false}, l.t0);
    tl.fromTo(mo, {y: 0}, {y: -10, duration: Math.max(0.5, t1 - l.t0), ease: 'sine.inOut', immediateRender: false}, l.t0);   // idle float
    (l.moves || []).forEach(([t, d, p]) => { if (t < t1) tl.to(im, Object.assign({duration: d, ease: 'power2.inOut'}, p), t); });
    (l.kicks || []).forEach(([t, sc, o]) => tl.to(el, {scale: sc, transformOrigin: o, duration: 0.4, ease: 'power2.inOut'}, t));
    if (l.wipe) tl.fromTo(im, {clipPath: 'inset(0 0 0 0%%)'}, {clipPath: 'inset(0 0 0 100%%)', duration: 0.35, ease: 'power2.inOut', immediateRender: false}, l.wipe);
  }
  if (l.kind === 'head') {
    const ls = el.querySelectorAll('.ln');
    if (l.t0 === 0) ls.forEach(x => tl.fromTo(x, {scale: 1.06}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0));   // the hook reads on frame 0
    else ls.forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0); tl.fromTo(x, {opacity: 0, y: 34, scale: 1.12}, {opacity: 1, y: 0, scale: 1, duration: 0.3, ease: 'expo.out', immediateRender: false}, l.t0 + i * (l.stagger || 0)); });   // pop
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.14}, t1 - 0.14);
  }
  if (l.kind === 'tag') {
    tl.fromTo(el.querySelector('.tg'), {opacity: 0, scale: 0.6}, {opacity: 1, scale: 1, duration: 0.28, ease: 'back.out(2.4)', immediateRender: false}, l.t0);
    const ln = el.querySelector('line'); if (ln) { tl.fromTo(ln, {attr: {'stroke-dashoffset': 1}}, {attr: {'stroke-dashoffset': 0}, duration: 0.3, ease: 'power2.out', immediateRender: false}, l.t0 + 0.05);
      tl.fromTo(el.querySelector('circle'), {scale: 0, transformOrigin: '50%% 50%%'}, {scale: 1, duration: 0.2, ease: 'back.out(3)', immediateRender: false}, l.t0 + 0.3); }
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.14}, t1 - 0.14);
  }
  if (l.kind === 'meter') {
    const mt = el.querySelector('.mt'), rs = el.querySelectorAll('.mr');
    tl.fromTo(mt, {opacity: 0, y: -40}, {opacity: 1, y: 0, duration: 0.3, ease: 'expo.out', immediateRender: false}, l.t0);
    l.rows.forEach((r, i) => {
      const row = rs[i], bar = row.querySelector('.br i'), ar = row.querySelector('.ar');
      if (i > 0) { tl.set(row, {opacity: 0, height: 0}, 0); tl.fromTo(row, {opacity: 0, height: 0, x: -30}, {opacity: 1, height: 96, x: 0, duration: 0.25, ease: 'expo.out', immediateRender: false}, r.t); }
      else tl.fromTo(row, {opacity: 0, x: -30}, {opacity: 1, x: 0, duration: 0.25, ease: 'expo.out', immediateRender: false}, r.t);
      let prev = 0; r.lv.forEach(([t, v]) => { tl.fromTo(bar, {scaleX: prev}, {scaleX: v, duration: 0.45, ease: 'power3.out', immediateRender: false}, t);
        tl.set(ar, {textContent: v > prev ? '\\u25B2' : '\\u25BC'}, t); prev = v; });
    });
    (l.kicks || []).forEach(([t, sc, o]) => tl.to(el, {scale: sc, transformOrigin: o, duration: 0.3, ease: 'power2.inOut'}, t));
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.14}, t1 - 0.14);
  }
  if (l.kind === 'ground') { tl.fromTo(el.firstElementChild, {opacity: 0}, {opacity: 1, duration: 0.12, immediateRender: false}, l.t0); }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // clay ribbon: pops in, phrase faded, words land on their stamps, active word green
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {y: 20, scale: 0.92, opacity: 0}, {y: 0, scale: 1, opacity: 1, duration: 0.16, ease: 'back.out(2)', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => {
    const x = ws[i];
    if (w.s - 0.04 > c.t0) tl.fromTo(x, {opacity: 0}, {opacity: 0.32, duration: 0.1, immediateRender: false}, c.t0);
    tl.fromTo(x, {opacity: 0.32, y: 8}, {opacity: 1, y: 0, duration: 0.14, ease: 'power3.out', immediateRender: false}, Math.max(c.t0, w.s - 0.04));
    if (!w.hot) { tl.fromTo(x, {color: '#2F7A57'}, {color: '#2F7A57', duration: 0.05, immediateRender: false}, w.s); tl.to(x, {color: '#1F2A30', duration: 0.08}, Math.max(w.s + 0.15, w.e)); }
  });
  if (c.t1 < END) tl.to(rb, {opacity: 0, duration: 0.06}, c.t1 - 0.06);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>010 margarita salt</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{UNTIL}">
{chr(10).join(parts)}
<div id="grain"></div>
{chr(10).join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{" hot" if x["hot"] else ""}">{x["w"]}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)}
</div>
<script>{js}</script>
</body></html>"""

def build():
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
    for f in ("PlusJakartaSans-latin.woff2", "Inter-latin.woff2"): shutil.copy(os.path.join(SH, "fonts", f), a)
    srcs = [l["src"] for l in LAYERS if "src" in l and l["t0"] < UNTIL] + [r["icon"] for l in LAYERS if l["kind"] == "meter" for r in l["rows"]]
    for s in srcs:
        if os.path.exists(os.path.join(HERE, s)): shutil.copy(os.path.join(HERE, s), a)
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
    if os.path.exists(os.path.join(out, "final.mp4")): os.remove(os.path.join(out, "final.mp4"))   # a failed render never passes stale gates
    run(["npx", "-y", "hyperframes@0.8.106", "render", "comp", "-f", "30", "-q", "delivery", "--workers", "3", "-o", os.path.join(out, "video.mp4")], cwd=HERE)
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", HERE, "--duration", str(UNTIL), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.move(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE])
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
