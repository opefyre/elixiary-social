#!/usr/bin/env python3
"""reel.py [--snap t1,t2] [--no-render]: build 006 straight-up (Papercraft look, narrated by Emma reading the cards) in HyperFrames.
The cards ARE the script (script.md, verbatim): folded card tents (Bricolage Grotesque 800, fold shading) that fold up
(rotateX 88 → 0) on a fixed reading schedule (≤ 2.5 words/s + 0.6 s). Plates: free web-UI papercraft stills with pushes
and kicks; tags with leader lines. Audio: music t3 + library foley → out/cues.json → audio_balance --fix → mix.py → gates.
Engine and timeline INLINE (HyperFrames renders external engine scripts blank)."""
import json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")

# ---- the cards: (id, t0, t1) from script.md; text parsed verbatim from its Lines table ----
def cards():
    out = []
    for row in open(os.path.join(HERE, "script.md")).read().splitlines():
        m = re.match(r"\| (c\d\d\w?) \| ([\d.]+)–([\d.]+) \| (.+?) \|", row)
        if m: out.append({"id": m.group(1), "t0": float(m.group(2)), "t1": float(m.group(3)), "text": m.group(4)})
    return out
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
SP = {c["id"]: c["speech"] for c in TL["lines"]}
def w(lid, word, n=1):
    s0, e0 = SP[lid]
    ws = [x for x in TL["words"] if s0 - 0.25 <= x["s"] < e0 + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() == word]
    return ws[n - 1]["s"]
ON7 = json.load(open(os.path.join(HERE, "vo/c07_onsets.json")))   # real onsets in c07 (designed pauses shift Whisper stamps)
CARDS = cards(); ORDER = [c["id"] for c in CARDS]
ST = {i: (0.0 if i == "c01" else round(SP[i][0] - 0.15, 3)) for i in ORDER}       # each card lands just before its line
LOGO_T = round(SP["c08"][1] + 0.25, 3); END = round(LOGO_T + 0.79 + 0.25, 2)
T = {i: (ST[i], ST[ORDER[k + 1]] if k + 1 < len(ORDER) else END) for k, i in enumerate(ORDER)}
for c in CARDS: c["t0"], c["t1"] = T[c["id"]]
UNTIL = END

def card_html(text):   # *word* = accent; "straight up" struck on the rule card
    h = re.sub(r"\*(.+?)\*", r"<span class='a'>\1</span>", text.replace('"', "&ldquo;", 1).replace('"', "&rdquo;", 1) if text.count('"') == 2 else text)
    h = h.replace('&ldquo;straight up&rdquo; and ask', "<s>&ldquo;straight up&rdquo;<i class='strk'></i></s> and ask")
    h = h.replace("&ldquo;neat&rdquo;: poured from the bottle, room", "&ldquo;neat&rdquo;:<br>poured from the bottle,<br>room")
    h = h.replace("Save this for your next bar", "Save this for your<br>next bar")
    return h.replace('"', "&quot;")

LAYERS = [
  # plates (free papercraft stills): cuts on the cards, pushes, kicks on the key words
  {"id": "p0", "kind": "plate", "src": "img/raw/f0.png", "t0": 0.0, "t1": T["c03"][0], "s0": 1.04, "s1": 1.12, "origin": "50% 66%", "lift": 50,
   "kicks": [(T["c02"][0], 1.12, "50% 70%"), (w("c02", "bars"), 1.3, "28% 70%"), (w("c02", "different"), 1.3, "70% 64%")]},
  {"id": "p2L", "kind": "plate", "src": "img/raw/pour.png", "t0": w("c02", "bars"), "t1": T["c03"][0], "s0": 1.0, "s1": 1.06, "origin": "25% 70%", "clip": "inset(0 545px 0 0)", "dx": -300, "kicks": [(w("c02", "two", 2), 1.12, "25% 72%")]},
  {"id": "p2R", "kind": "plate", "src": "img/raw/coupe.png", "t0": w("c02", "bars"), "t1": T["c03"][0], "s0": 1.0, "s1": 1.06, "origin": "75% 70%", "clip": "inset(0 0 0 545px)", "dx": 270, "kicks": [(w("c02", "drinks"), 1.12, "75% 62%")]},
  {"id": "dv", "kind": "divider", "t0": w("c02", "bars"), "t1": T["c03"][0]},
  {"id": "p3", "kind": "plate", "src": "img/raw/pour.png", "t0": T["c03"][0], "t1": T["c04"][0], "s0": 1.35, "s1": 1.42, "origin": "55% 85%", "kicks": [(w("c03", "room"), 1.1, "55% 80%")]},
  {"id": "p4", "kind": "plate", "src": "img/raw/stir.png", "t0": T["c04"][0], "t1": w("c04", "served") - 0.05, "s0": 1.0, "s1": 1.08, "origin": "50% 66%"},
  {"id": "p4b", "kind": "plate", "src": "img/raw/coupe.png", "t0": w("c04", "served") - 0.05, "t1": T["c05"][0], "s0": 1.0, "s1": 1.08, "origin": "50% 66%", "kicks": [(w("c04", "ice", 2), 1.12, "50% 66%")]},
  {"id": "p5", "kind": "plate", "src": "img/raw/rocks.png", "t0": T["c05"][0], "t1": T["c06"][0], "s0": 1.0, "s1": 1.08, "origin": "50% 66%", "kicks": [(w("c05", "rocks"), 1.15, "50% 68%")]},
  {"id": "p6", "kind": "plate", "src": "img/raw/three.png", "t0": T["c06"][0], "t1": END, "s0": 1.0, "s1": 1.0, "origin": "50% 66%", "dx": 22,
   "kicks": [(w("c06", "ask"), 1.06, "50% 60%")]},
  # c07: each name cuts to its own glass, full frame; back to the labelled row on the save card
  {"id": "p7n", "kind": "plate", "src": "img/raw/pour.png", "t0": ON7["neat"] - 0.05, "t1": ON7["up"] - 0.05, "s0": 1.35, "s1": 1.4, "origin": "55% 85%"},
  {"id": "p7u", "kind": "plate", "src": "img/raw/coupe.png", "t0": ON7["up"] - 0.05, "t1": w("c07", "rocks") - 0.05, "s0": 1.0, "s1": 1.05, "origin": "50% 66%"},
  {"id": "p7r", "kind": "plate", "src": "img/raw/rocks.png", "t0": w("c07", "rocks") - 0.05, "t1": T["c08"][0], "s0": 1.0, "s1": 1.06, "origin": "50% 66%"},
  # tags (card tents on leader lines) — show-the-word
  {"id": "l3", "kind": "label", "t0": w("c03", "neat"), "t1": T["c04"][0], "text": "NEAT · ROOM TEMP", "x": 60, "y": 1160, "line": [300, 1250, 420, 1400]},
  {"id": "l4", "kind": "label", "t0": T["c04"][0] + 0.3, "t1": w("c04", "served") - 0.05, "text": "STIRRED WITH ICE", "x": 440, "y": 1160, "line": [740, 1250, 640, 1400]},
  {"id": "l4b", "kind": "label", "t0": w("c04", "served"), "t1": T["c05"][0], "text": "UP · COLD · NO ICE", "x": 60, "y": 1160, "line": [300, 1230, 470, 1020]},
  {"id": "l5", "kind": "label", "t0": w("c05", "rocks"), "t1": T["c06"][0], "text": "ON THE ROCKS", "x": 520, "y": 1160, "line": [760, 1250, 640, 1400]},
  {"id": "l7a", "kind": "label", "t0": T["c08"][0] + 0.1, "t1": END, "text": "NEAT", "x": 92, "y": 1300, "line": [192, 1300, 192, 1235], "small": True},
  {"id": "l7b", "kind": "label", "t0": T["c08"][0] + 0.25, "t1": END, "text": "UP", "x": 517, "y": 610, "line": [567, 685, 570, 780], "small": True},
  {"id": "l7c", "kind": "label", "t0": T["c08"][0] + 0.4, "t1": END, "text": "ON THE ROCKS", "x": 610, "y": 1470, "line": [915, 1470, 915, 1425], "small": True},
  {"id": "g8", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T + 0.16, "t1": END, "cx": 540, "cy": 1720, "wd": 150},
] + [{"id": c["id"], "kind": "card", "t0": c["t0"], "t1": {"c06": T["c08"][0], "c07": T["c08"][0], "c08": END}.get(c["id"], c["t1"]), "html": card_html(c["text"]),
      "y": 170 if c["id"] != "c07" else 430, "size": 108 if c["id"] == "c01" else (86 if c["id"] != "c07" else 84)} for c in CARDS]

SFX = [  # (t, file, dB) — library foley; ≤ 2 uses per file (AU5)
  (0.04, f"{FK}/glass-clink.wav", -14),                                # hook: the hand stops over the two glasses
  (T["c02"][0], f"{FK}/elx-paper-unfold.wav", -22),                    # a card folds up
  (T["c03"][0] + 0.2, f"{FK}/elx-pour-splash.wav", -16),               # neat: the pour
  (T["c04"][0] + 0.1, f"{FK}/elx-bar-spoon-stir.wav", -17),            # up: stirred with ice
  (w("c04", "served") - 0.1, f"{FK}/elx-ice-clink.wav", -20),                # ice strained out
  (T["c05"][0] + 0.15, f"{FK}/elx-ice-drop-glass.wav", -12),           # on the rocks: ice drops
  (T["c06"][0], f"{FK}/elx-paper-unfold.wav", -18),                    # the rule card
  (ON7["up"], f"{FK}/elx-glass-clink.wav", -18),               # the three names
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -10),    # sonic logo
]
M0 = round(SP["c01"][1] + 0.15, 3)                  # narrated again: music enters after the hook words (06 §2.4)
MF = round(21.72 - (T["c06"][0] - M0), 3)            # t3's hit at 21.72 s lands on the rule card
MUSIC = [  # ENTERS → BED → LIFT on "up" (peak 1) → BED → THIN before the rule → FULL on the rule → BED → HARD OUT
  (M0, T["c03"][0], -17), (T["c03"][0], T["c04"][0], -14), (T["c04"][0], T["c05"][0], -11), (T["c05"][0], T["c06"][0] - 1.0, -15),
  (T["c06"][0] - 1.0, T["c06"][0], -22), (T["c06"][0], T["c08"][0], -8), (T["c08"][0], LOGO_T + 0.05, -13)]
XF = 0.08

CSS = """@font-face{font-family:Brico;src:url(assets/BricolageGrotesque.woff2) format('woff2');font-weight:200 800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#2f5e3c;perspective:1400px}
.lay{position:absolute;inset:0;visibility:hidden}.lay.top{z-index:5}
.tent{position:absolute;left:60px;width:960px;display:flex;justify-content:center;transform-origin:50% 100%}
.tent .face{position:relative;font:800 74px/1.08 Brico,sans-serif;font-stretch:80%;letter-spacing:-1px;color:#25221d;text-align:center;
  padding:30px 38px 34px;border-radius:6px;background:linear-gradient(180deg,#fff9ee 0%,#f4ead7 58%,#e3d6bd 100%);
  box-shadow:0 2px 0 #d2c3a6,0 18px 30px rgba(20,30,20,.35)}
.tent .face:after{content:"";position:absolute;left:0;right:0;bottom:0;height:9px;background:linear-gradient(180deg,rgba(0,0,0,.0),rgba(0,0,0,.12));border-radius:0 0 6px 6px}
.tent .a{color:#d0482c}.tent s{text-decoration:none;position:relative;color:#8f8676}.tent .strk{position:absolute;left:-3%;right:-3%;top:48%;height:8px;background:#d0482c;transform:rotate(-4deg) scaleX(0);transform-origin:0 50%;border-radius:4px}
.pill{position:absolute;font:800 56px/1 Brico,sans-serif;font-stretch:85%;letter-spacing:1px;color:#25221d;background:linear-gradient(180deg,#fff9ee,#eadfc9);padding:14px 22px 12px;border-radius:5px;white-space:nowrap;box-shadow:0 10px 18px rgba(20,30,20,.35)}
.pill.small{font-size:54px}
svg.ln{position:absolute;inset:0}
.logo{position:absolute}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(0,0,0,.25));pointer-events:none}
#grain{position:absolute;inset:-50%;opacity:.05;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none}"""

def html():
    parts = []
    for l in LAYERS:
        if l["kind"] == "plate":
            cl = f' style="clip-path:{l["clip"]}"' if l.get("clip") else ""
            parts.append(f'<div class="lay" id="{l["id"]}"{cl}><div class="kk" style="position:absolute;inset:0"><div class="mv" style="position:absolute;inset:0;transform-origin:{l.get("origin","50% 50%")}"><img src="assets/{os.path.basename(l["src"])}" style="position:absolute;left:{l.get("dx", 0)}px;top:0;width:1080px;height:1920px"></div></div></div>')
        elif l["kind"] == "divider":
            parts.append(f'<div class="lay" id="{l["id"]}"><div style="position:absolute;left:536px;top:0;width:8px;height:1920px;background:#fff9ee;box-shadow:0 0 18px rgba(0,0,0,.35)"></div></div>')
        elif l["kind"] == "card":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="tent" style="top:{l["y"]}px"><div class="face" style="font-size:{l["size"]}px;{"text-transform:uppercase;" if l["id"] == "c01" else ""}">{l["html"]}</div></div></div>')
        elif l["kind"] == "label":
            a, b, c, d = l["line"]
            parts.append(f'<div class="lay top" id="{l["id"]}"><svg class="ln" viewBox="0 0 1080 1920"><line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#fff9ee" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/><circle cx="{c}" cy="{d}" r="11" fill="#d0482c" stroke="#fff9ee" stroke-width="4"/></svg><div class="pill{" small" if l.get("small") else ""}" style="left:{l["x"]}px;top:{l["y"]}px">{l["text"]}</div></div>')
        elif l["kind"] == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "s0", "s1", "kicks", "lift")} for l in LAYERS])
    js = """
const tl = gsap.timeline({paused: true}); const CFG = %s; const END = %s;
for (const l of CFG) {
  const el = document.getElementById(l.id); const t1 = Math.min(l.t1, END);
  tl.set(el, {visibility: 'visible'}, l.t0); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1);
  if (l.kind === 'plate') {
    const mv = el.querySelector('.mv');
    tl.fromTo(mv, {scale: l.s0, y: l.lift || 0}, {scale: l.s1, y: 0, duration: t1 - l.t0, ease: 'sine.inOut', immediateRender: false}, l.t0);
    if (l.t0 > 0) tl.fromTo(el.querySelector('.kk'), {y: 40, opacity: 0.4}, {y: 0, opacity: 1, duration: 0.22, ease: 'power3.out', immediateRender: false}, l.t0);
    (l.kicks || []).forEach(([t, sc, o]) => { if (t < t1) tl.fromTo(el.querySelector('.kk'), {scale: 1, transformOrigin: o}, {scale: sc, transformOrigin: o, duration: 0.2, ease: 'back.out(2)', immediateRender: false}, t); });
  }
  if (l.kind === 'card') {   // fold: the tent folds up from the mat; frame 0's card is already up
    const t = el.querySelector('.tent');
    if (l.t0 === 0) tl.fromTo(t, {scale: 1.04}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0);
    else { tl.set(t, {rotationX: 88, opacity: 0}, l.t0); tl.to(t, {rotationX: 0, opacity: 1, duration: 0.42, ease: 'back.out(1.8)'}, l.t0); }
    if (t1 < END) tl.to(t, {rotationX: -70, opacity: 0, duration: 0.18, ease: 'power2.in'}, t1 - 0.18);
    const k = el.querySelector('.strk'); if (k) tl.fromTo(k, {scaleX: 0}, {scaleX: 1, duration: 0.35, ease: 'power2.out', immediateRender: false}, l.t0 + 0.7);
  }
  if (l.kind === 'label') {
    tl.fromTo(el.querySelector('.pill'), {rotationX: 80, opacity: 0}, {rotationX: 0, opacity: 1, duration: 0.3, ease: 'back.out(1.8)', immediateRender: false}, l.t0);
    tl.fromTo(el.querySelector('line'), {attr: {'stroke-dashoffset': 1}}, {attr: {'stroke-dashoffset': 0}, duration: 0.3, ease: 'power2.out', immediateRender: false}, l.t0 + 0.08);
    tl.fromTo(el.querySelector('circle'), {scale: 0, transformOrigin: '50%% 50%%'}, {scale: 1, duration: 0.2, ease: 'back.out(3)', immediateRender: false}, l.t0 + 0.32);
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.16}, t1 - 0.16);
  }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, END)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>006 straight up</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{END}">
{chr(10).join(parts)}
<div id="vig"></div><div id="grain"></div>
</div>
<script>{js}</script>
</body></html>"""

def build():
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "fonts/BricolageGrotesque.woff2"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
    for l in LAYERS:
        if "src" in l and os.path.exists(os.path.join(HERE, l["src"])): shutil.copy(os.path.join(HERE, l["src"]), a)
    open(os.path.join(comp, "index.html"), "w").write(html())

def cues():
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": 0, "bus": "vo"} for x in TL["lines"]]
    mf = os.path.join(IG, "music/t3-generator-upbeat.mp3")
    for i, (a0, a1, v) in enumerate(MUSIC):
        first, last = i == 0, i == len(MUSIC) - 1
        s0 = a0 if first else a0 - XF / 2; s1 = a1 if last else a1 + XF / 2
        c.append({"file": mf, "t": round(s0, 3), "from": round(MF + s0 - M0, 3), "dur": round(s1 - s0, 3), "vol": v,
                  "fade_in": 0.05 if first else XF, "fade_out": 0.04 if last else XF, "bus": "music"})
    c += [{"file": f, "t": round(t, 3), "vol": v, "bus": "sfx"} for t, f, v in SFX]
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
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", HERE, "--duration", str(END), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.move(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE])
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(END)])
