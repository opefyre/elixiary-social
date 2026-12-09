#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 022 daiquiri-build (photoreal bar macro, look.md; engine from 021)
in HyperFrames. Full-frame photo plates (img/raw → img/pl at 1080×1920) with real camera pushes and hard cuts on the foley
transients; type in code: Plus Jakarta Sans glass chips + an Inter glass caption rail (no borders, dark walnut palette).
s05/s06 are animated stills until the Kling clips land: set K1/K2 below to "clips/k1.mp4" / "clips/k2.mp4" (one line each)
and the clip covers its still plate (the plate stays under it as the fallback). Audio: bf_emma (Kokoro) + a whisper-thin t2
bed + bar foley (the rhythm) → cues → balance → mix (the music ride, AU7) → gates.
Missing stills use stand-in plates (# TEMP until <name>.png lands)."""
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
def size(p):
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

K1 = "clips/k1.mp4"   # the shake clip (MiniMax H3 Max); None = the animated still
K2 = "clips/k2.mp4"   # the strain clip; None = the animated still

LOGO_T = round(B["s07"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
P = "img/pl/"
ICE1 = w("s01", "ice"); GL1 = round(w("s01", "glass") - 0.05, 3); SHAKER = w("s02", "shaker"); GLASS2 = w("s02", "glass")
TWO = w("s03", "two"); THEN3 = w("s03", "then"); THREE3 = w("s03", "three"); LIME = w("s03", "lime")
THREE4 = w("s04", "three"); THEN4 = w("s04", "then"); TIN4 = w("s04", "tin"); ICE4 = w("s04", "ice")
HARD = w("s05", "hard"); COLD = w("s05", "cold")
STRAIN = w("s06", "strain"); STRAIGHT = w("s06", "straight"); CHILLED = w("s06", "chilled")
NEVER = w("s07", "never"); TIN7 = w("s07", "tin")
K2_END = round(CHILLED - 0.15, 3)   # k2.mp4 turns gloopy late: cut to the still on "chilled"
K1_END = round(COLD - 0.18, 3)   # k1.mp4 smears/melts from ~2.0 s in: cut back to the still on "cold" (clip used 0–1.9 s)
CUT_LIME = round(THEN3 - 0.06, 3); CUT_ICE = round(THEN4 - 0.06, 3)

def pl(i, src, t0, t1, push=(), crop=None, **k):   # a full-frame photo plate; push = camera moves (t, dur, scale, px, py)
    return dict({"id": i, "kind": "plate", "src": src, "t0": t0, "t1": t1, "moves": list(push), "crop": crop}, **k)
def chip(i, text, t0, t1, y=1170, x=540, cls=""): return {"id": i, "kind": "chip", "text": text, "t0": t0, "t1": t1, "x": x, "y": y, "cls": cls}
def clip(i, src, t0, t1, moves=()): return {"id": i, "kind": "clip", "src": src, "t0": t0, "t1": t1, "moves": list(moves)}

LAYERS = [
  # s01 hook: frame 0 moving — the coupe tips, ice spills; push in on the falling cubes; NO ICE on frame 0
  pl("p1", P + "frame0-v2.png", 0, GL1, [(0, GL1, 1.14, 520, 900), (ICE1 - 0.05, 0.12, 1.2, 560, 1000)]),
  pl("p1b", P + "frame0-alt.png", GL1, C("s02"), [(GL1, 0.7, 1.12, 420, 1200)]),   # second hook beat on "glass": the coupe on its side, ice dumped
  chip("c1", "NO <b>ICE</b>", 0, C("s02"), 330, 680, "big"),
  # s02: hard cut on the tin set down; push onto the tin on "shaker"
  pl("p2", P + "tin-coupe-v2.png", C("s02"), C("s03"), [(C("s02"), 0.9, 1.05, 540, 900), (SHAKER - 0.08, 0.35, 1.22, 450, 480), (GLASS2 - 0.1, 0.45, 1.18, 350, 900)], css="filter:sepia(.62) saturate(1.15) hue-rotate(-12deg) brightness(1.05)"),   # warm the cool cast to the amber shots
  chip("c2", "THE <b>SHAKER</b>", SHAKER - 0.03, C("s03")),
  # s03: rum pour → hard cut on the lime pour
  pl("p3", P + "pour-rum-v3.png", C("s03"), CUT_LIME, [(C("s03"), 0.3, 1.05, 540, 900), (TWO - 0.08, 0.4, 1.22, 420, 560), (THEN3 - 0.5, 0.4, 1.12, 600, 900)]),   # the jigger on "two ounces"
  chip("c3", "<b>2 OZ</b> WHITE RUM", TWO - 0.03, CUT_LIME),
  pl("p4", P + "pour-lime-v2.png", CUT_LIME, C("s04"), [(CUT_LIME, 0.2, 1.08, 400, 600), (LIME - 0.1, 0.6, 1.2, 860, 1450)]),
  chip("c4", "<b>¾ OZ</b> FRESH LIME", THREE3 - 0.03, C("s04")),
  # s04: syrup pour → hard cut on the ice into the TIN
  pl("p5", P + "pour-syrup-v2.png", C("s04"), CUT_ICE, [(C("s04"), 2.2, 1.16, 560, 1150)], css="filter:saturate(.55) brightness(1.06)"),   # syrup ribboning into the jigger, desaturated toward pale gold
  chip("c5", "<b>¾ OZ</b> SIMPLE SYRUP", THREE4 - 0.03, CUT_ICE, 420, 420),
  pl("p6", P + "ice.png", CUT_ICE, C("s05"), [(CUT_ICE, 0.25, 1.06, 560, 900), (TIN4 - 0.05, 0.3, 1.18, 560, 1250)]),
  chip("c6", "ICE IN THE <b>TIN</b>", TIN4 - 0.03, C("s05")),
  # s05 the turn: the shake — k1-start rocked at 8 Hz on the rattle + a push (animated still; clip K1 covers it when it lands)
  pl("p7", P + "k1-start.png", C("s05"), C("s06"), [(C("s05"), 0.25, 1.1, 540, 700), (HARD - 0.06, 0.12, 1.2, 540, 650), (COLD - 0.1, 0.5, 1.32, 560, 560)],
     shake=(C("s05") + 0.05, C("s06") - 0.12), css="filter:contrast(.9) brightness(1.06) saturate(.85) blur(.6px)"),   # softer, finer frost under ICE COLD
  chip("c7", "SHAKE <b>HARD</b>", HARD - 0.03, COLD - 0.12),
  chip("c7b", "ICE <b>COLD</b>", COLD - 0.12, C("s06")),
  # s06 reveal: the strain — push down onto the coupe (animated still; clip K2 covers it when it lands)
  pl("p8", P + "k2-start-v2.png", C("s06"), C("s07"), [(C("s06"), 0.3, 1.08, 760, 300), (STRAIGHT - 0.1, 0.7, 1.22, 600, 900), (CHILLED - 0.15, 0.9, 1.3, 585, 1200)]),
  pl("p8b", P + "k2-hold.png", C("s07"), C("s07"), [(0, 0.01, 1.22, 600, 900), (0, 0.9, 1.32, 560, 1150)]),   # the last clean frame of k2.mp4 (clip time 2.30 s), held to the s07 cut
  chip("c8", "CHILLED <b>GLASS</b>", CHILLED - 0.03, C("s07")),
  # s07 button: the finished coupe, no ice (loop-back to frame 0); logo
  pl("p9", P + "final-v2.png", C("s07"), END, [(C("s07"), 0.35, 1.08, 1080, 1920), (TIN7 - 0.1, 0.4, 1.13, 1080, 1920), (NEVER - 0.1, 0.35, 1.04, 540, 700)],
     css="filter:sepia(.2) saturate(1.05) brightness(1.03)"),   # grade: warm/pale green like the strain clip; the tin while "the ice stays in the tin"
  chip("c9a", "THE ICE STAYS IN THE <b>TIN</b>", C("s07") + 0.08, NEVER - 0.03, 420),   # display type up top so the rail stays off the tin
  chip("c9", "<b>NEVER</b> IN THE GLASS", NEVER - 0.03, END, 1170),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T, "t1": END, "cx": 880, "cy": 240, "wd": 120}
]
def _clip(pid, cid, src, end=None):   # the clip covers its still plate and keeps the plate's camera pushes (P1 picture change)
    k = next(i for i, l in enumerate(LAYERS) if l["id"] == pid); p = LAYERS[k]
    LAYERS.insert(k + 1, clip(cid, src, p["t0"], min(p["t1"], end or p["t1"]), [m for m in p["moves"] if m[0] > p["t0"] + 0.01]))
if K1: _clip("p7", "k1", K1, K1_END)   # then the animated still (shake) carries to the strain
if K2:
    _clip("p8", "k2", K2, K2_END)
    h = next(l for l in LAYERS if l["id"] == "p8b"); h["t0"] = K2_END; h["moves"] = [(K2_END + m[0], m[1], m[2], m[3], m[4]) for m in h["moves"]]
else: LAYERS[:] = [l for l in LAYERS if l["id"] != "p8b"]

SFX = [   # bar foley is the rhythm; every cut sits on a transient; ≤ 2 uses per file (AU5)
  (-0.36, f"{FK}/elx-ice-scatter.wav", -6),                              # hook event: ice clatters onto the wood
  (C("s02") - 0.02, f"{FK}/elx-bottle-set.wav", -12),                   # the tin set down hard
  (B["s02"][1] + 0.1, f"{FK}/elx-pour-splash.wav", -17),                # rum glug in the gap (J-cut into the pour)
  (CUT_LIME - 0.04, f"{FK}/elx-muddle.wav", -20),                       # lime squeeze
  (C("s04") - 0.04, f"{FK}/elx-caramel-drip.wav", -20),                 # syrup
  (GL1 - 0.03, f"{FK}/elx-ice-clink.wav", -18),                         # the cut to the dumped ice
  (CUT_ICE - 0.03, f"{FK}/elx-ice-clink.wav", -16),
  (ICE4 - 0.05, f"{FK}/elx-ice-drop-glass.wav", -11),                   # accent: ice cascade into the tin, rings into the gap
  (C("s05") - 0.05, f"{FK}/elx-shaker-rattle.wav", -11),                # HERO texture: the shake (4 s, fills to the strain)
  (C("s06") - 0.05, f"{FK}/elx-ice-crack.wav", -14),                    # the tin cracks open
  (CHILLED - 0.6, f"{FK}/elx-pour-splash.wav", -26),                    # hero: the fine strain into the chilled glass
  (C("s07") - 0.05, f"{FK}/elx-shaker-rattle-short.wav", -17),          # spent ice rattled in the tin
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(20.61 - (CHILLED - M0), 3)            # t2's hit (20.61 s) lands on "chilled"
MUSIC = [(M0, C("s03"), -26), (C("s03"), C("s04"), -24), (C("s04"), C("s05"), -27),        # ENTERS thin → BED → THIN
         (C("s05"), B["s05"][1] + 0.1, -20),                                                # LIFT under the shake
         (B["s05"][1] + 0.1, C("s06") + 0.2, -60), (C("s06") + 0.2, B["s06"][1] + 0.1, -15),   # AU3 dip in the gap, up into the reveal
         (B["s06"][1] + 0.1, LOGO_T, -12)]                                                  # FULL (thin under words), hard out on the logo
XF = 0.08

# ---- kinetic captions: the glass rail. Verbatim script text on the narrator's word stamps; phrase chunks ≤ 24 chars.
CAP_Y, CAP_MAX = 1330, 24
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
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(max(0.0, ws[0]["s"] - 0.06), 3), "words": ws} for i, (lid, ws) in enumerate(chunks)]
    NUM = {"2": "two", "¾": "three quarters", "oz": "ounces"}
    def dwords(t): return set(re.findall(r"[a-z0-9'-]+", " ".join(NUM.get(x, x) for x in t.lower().split())))
    heads = [(l["t0"], l["t1"], dwords(re.sub(r"<[^>]+>", "", l["text"]))) for l in LAYERS if l["kind"] == "chip"]
    STOP = {"a", "the", "an", "and", "is", "of", "to", "so", "it's", "that's", "has", "in", "with", "comes", "it", "you"}
    def shown(c):
        ws = {re.sub(r"[^a-z0-9'-]", "", x["w"].lower()) for x in c["words"]} - STOP
        on = set().union(*[hw for h0, h1, hw in heads if h0 < c["words"][-1]["e"] and h1 > c["t0"]])
        return ws <= on
    out = [c for c in out if not shown(c)]
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        ids = [l["id"] for l in TL["lines"]]; k = ids.index(c["lid"])
        nxl = C(ids[k + 1]) if k + 1 < len(ids) else UNTIL
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T + 0.14, nxl), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:PJS;src:url(assets/PlusJakartaSans-latin.woff2) format('woff2');font-weight:200 800;font-display:block}
@font-face{font-family:Inter;src:url(assets/Inter-latin.woff2) format('woff2');font-weight:100 900;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#2A1D15}
.lay{position:absolute;inset:0;visibility:hidden}.lay.pl{z-index:1}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}.lay.top{z-index:5}
.pw{position:absolute;inset:0;overflow:hidden}.pm{position:absolute;inset:0}.pb{position:absolute;left:0;top:0;width:1080px;height:1920px}
.ch{position:absolute;transform:translate(-50%,-50%)}
.pill{display:inline-block;font:500 54px/1 PJS,sans-serif;letter-spacing:.5px;color:#F2F4F1;white-space:nowrap;padding:22px 36px 24px;border-radius:999px;
  background:rgba(42,29,21,.42);-webkit-backdrop-filter:blur(22px) saturate(1.3);backdrop-filter:blur(22px) saturate(1.3);box-shadow:0 18px 40px rgba(0,0,0,.35)}
.pill b{font-weight:700;color:#B8C94A}.big .pill{font-size:96px;padding:26px 56px 30px;font-weight:600}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 16px;padding:14px 30px 16px;border-radius:28px;background:rgba(20,14,10,.58);
  -webkit-backdrop-filter:blur(20px);backdrop-filter:blur(20px);transform-origin:50% 60%}
.cap .cw{font:500 56px/1.15 Inter,sans-serif;color:#F2F4F1;opacity:0;display:inline-block;white-space:nowrap}
.cap .cw.hot{color:#B8C94A;font-weight:600}
#grain{position:absolute;inset:-50%;opacity:.04;mix-blend-mode:overlay;background:url(assets/grain.png);pointer-events:none;z-index:7}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 55%,rgba(10,6,4,.45));pointer-events:none;z-index:4}"""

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
            if l.get("crop"):   # (x0, y0, width) in the plate's pixels → fills 1080 wide
                x0, y0, cw = l["crop"]; W, H = size(l["src"]); s = 1080 / cw
                st = f"left:{-x0 * s:.0f}px;top:{-y0 * s:.0f}px;width:{W * s:.0f}px;height:{H * s:.0f}px"
            else: st = ""
            parts.append(f'<div class="lay pl" id="{l["id"]}"><div class="pw"><div class="pm"><img class="pb" src="{src}" style="{st};{l.get('css', '')}"></div></div></div>')
        elif k == "chip":
            parts.append(f'<div class="lay top {l.get("cls", "")}" id="{l["id"]}"><div class="ch" style="left:{l["x"]}px;top:{l["y"]}px"><span class="pill">{l["text"]}</span></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "moves", "shake")} for l in LAYERS if l["t0"] < UNTIL])
    js = """
const tl = gsap.timeline({paused: true}); const CFG = %s; const END = %s; const CAPS = %s;
for (const l of CFG) {
  if (l.kind === 'clip') { const v = document.getElementById(l.id); tl.set(v, {scale: 1, x: 0, y: 0, transformOrigin: '50%% 50%%'}, l.t0);
    l.moves.forEach(([t, d, s, px, py]) => { if (t < l.t1) tl.to(v, {scale: s, x: (1 - s) * (px - 540), y: (1 - s) * (py - 960), duration: Math.min(d, l.t1 - t), ease: 'power2.inOut'}, t); }); continue; }
  const el = document.getElementById(l.id); const t1 = Math.min(l.t1, END);
  tl.set(el, {visibility: 'visible'}, l.t0); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1);
  if (l.kind === 'plate') {   // hard cut in; the camera pushes (zoom s about px, py)
    const pw = el.querySelector('.pw'), pm = el.querySelector('.pm');
    tl.set(pw, {scale: 1, x: 0, y: 0, transformOrigin: '50%% 50%%'}, l.t0);
    l.moves.forEach(([t, d, s, px, py]) => { if (t < t1) tl.to(pw, {scale: s, x: (1 - s) * (px - 540), y: (1 - s) * (py - 960), duration: Math.min(d, t1 - t), ease: 'power2.inOut'}, t); });
    if (l.shake) {   // 8 Hz rocking + jitter, synced to the rattle; amplitude swells; base scale hides the edges
      const [a, b] = l.shake; tl.set(pm, {scale: 1.06, transformOrigin: '50%% 40%%'}, l.t0);
      const n = Math.floor((b - a) * 16);
      for (let i = 0; i < n; i++) { const k = 0.6 + 0.4 * Math.sin(i / n * Math.PI); const sg = i %% 2 ? -1 : 1;
        tl.to(pm, {x: sg * 14 * k, y: (i %% 4 < 2 ? -1 : 1) * 10 * k, rotation: sg * 1.4 * k, duration: 1 / 16, ease: 'sine.inOut'}, a + i / 16); }
      tl.to(pm, {x: 0, y: 0, rotation: 0, duration: 0.1}, a + n / 16);
    }
  }
  if (l.kind === 'chip') {   // slide 24 px + fade 0.25 s on the word stamp
    const p = el.querySelector('.pill');
    if (l.t0 === 0) tl.fromTo(p, {scale: 1.08}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0);
    else tl.fromTo(p, {y: 24, opacity: 0}, {y: 0, opacity: 1, duration: 0.25, ease: 'power2.out', immediateRender: false}, l.t0);
    if (t1 < END) tl.to(p, {opacity: 0, duration: 0.1}, t1 - 0.1);
  }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {y: 16, opacity: 0}, {y: 0, opacity: 1, duration: 0.22, ease: 'power2.out', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => { const x = ws[i];
    if (w.s - 0.04 > c.t0) tl.fromTo(x, {opacity: 0}, {opacity: 0.65, duration: 0.12, immediateRender: false}, c.t0);
    tl.fromTo(x, {opacity: 0.65, y: 8}, {opacity: 1, y: 0, duration: 0.18, ease: 'power3.out', immediateRender: false}, Math.max(c.t0, w.s - 0.04)); });
  if (c.t1 < END) tl.to(rb, {opacity: 0, duration: 0.12, ease: 'power2.in'}, c.t1 - 0.12);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS))
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{" hot" if x["hot"] else ""}">{x["w"]}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>022 daiquiri build</title>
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
    for f in ("PlusJakartaSans-latin.woff2", "Inter-latin.woff2"): shutil.copy(os.path.join(SH, "fonts", f), a)
    for s in {l["src"] for l in LAYERS if "src" in l and l["t0"] < UNTIL}:
        if os.path.exists(os.path.join(HERE, s)): shutil.copy(os.path.join(HERE, s), a)
    page = html(); open(os.path.join(comp, "index.html"), "w").write(page)
    missing = sorted({m for m in re.findall(r'src="assets/([^"]+)"', page) if not os.path.exists(os.path.join(a, m))})
    if missing: sys.exit("missing assets: " + ", ".join(missing))

def cues():
    VOGAIN = {"s06": 2.0}   # the reveal is the narrator's strongest line (AU4)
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

def run(cmd, **k):
    print("$", " ".join(cmd[:6]), flush=True); r = subprocess.run(cmd, **k); r.check_returncode(); return r

if __name__ == "__main__":
    build()
    if "--snap" in sys.argv:
        run(["npx", "-y", "hyperframes@0.8.106", "snapshot", "comp", "--at", sys.argv[sys.argv.index("--snap") + 1], "-o", "snaps"], cwd=HERE); sys.exit()
    out = cues()
    if "--no-render" in sys.argv: sys.exit()
    if os.path.exists(os.path.join(out, "final.mp4")): os.remove(os.path.join(out, "final.mp4"))
    run(["npx", "-y", "hyperframes@0.8.106", "render", "comp", "-f", "30", "-q", "delivery", "--workers", "3", "-o", os.path.join(out, "video.mp4")], cwd=HERE)
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", HERE, "--duration", str(UNTIL), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.move(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    cj = json.load(open(os.path.join(out, "cues.json")))
    for c in cj:
        if c["file"].endswith("logo-a-clink.wav"): c["vol"] = -4
        if c["file"].endswith("elx-ice-scatter.wav") and c["t"] < 0: c.update(vol=-24, dur=0.75, fade_out=0.3)   # the hook transient (AU1): lands before the first word, ducked out under it
    json.dump(cj, open(os.path.join(out, "cues.json"), "w"), indent=1)
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0"])
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
