#!/usr/bin/env python3
"""reel.py [--plate] [--snap t1,t2] [--no-render] [--debug]: build 044 the-bar v2 in HyperFrames.

PICTURE = one continuous REAL 3D camera move through the live WebGL bar (elixiary.com/the-bar), captured read-only by
capture_bar.cjs (three.js camera driven on a monotone spline, virtual clock, 180° shutter sub-frames at velocity peaks,
a real SpotLight on the empty stool). Overlays are anchored to world points: capture_bar.cjs writes their per-frame
screen positions to tracks.json, and every anchored overlay is set per frame from it.
  --plate  blend the captured sub-frames (scratchpad) into clips/bar.mp4 (all-intra) first.

Beat sheet (06 · 13; camera dial 4 Flowing, pacing 3; one take, no cuts — the camera carries every boundary):
| t (s)       | line | learns / emotion            | camera (capture_bar.cjs K)                 | focal element (overlay)                      | sound              |
| 0.00–2.30   | s01  | the promise / curiosity     | dolly in from the street into the bar      | hook glass panel "A cocktail named after you"| glass clink, room  |
| 2.30–5.60   | s02  | how: comment / orientation  | crane up + left over the tables            | comment card floats over a table (anchored)  | msg pop            |
| 5.60–7.90   | s03  | your ingredients / interest | push in to the counter                     | mango, chilli, tequila land on the counter   | 3 foley taps       |
| 7.90–11.30  | s04  | real drink + your name      | slow creep along the counter               | drink rises; glass name card @YOURNAME FIZZ  | ice, stamp         |
| 11.30–12.50 | s04  | your seat / pride           | orbit down to the empty stool              | the stool's spotlight (real light + beam)    | light switch       |
| 12.50–15.10 | s05  | votes / energy (peak 1)     | fast pull back + rise (shutter blur)       | vote ticks pop over the tables (no totals)   | bell, register     |
| 15.10–17.40 | s06  | top of the month (hero)     | crane to the counter                       | crown lands over your drink                  | cork pop (hero)    |
| 17.40–19.70 | s06  | recipe library (reveal)     | rise to the overhead reveal                | glass library card with your drink + name    | page flip          |
| 19.70–21.90 | s07  | the ask / button            | dive in to Marlow's face (head-tracked)    | "What's in yours?" + COMMENT YOUR INGREDIENTS| ice clink          |
| 21.90–23.13 | —    | brand                       | (held, under glass)                        | logo only, 420 px                            | sonic logo         |
Look (07, owner direction for Elixiary reels): dark tinted glass panels (backdrop blur, no borders, no hard offset shadows),
Plus Jakarta Sans 300–600 for display, Inter 400–600 for captions/labels, cream #FFF4E4 on ink glass, one amber accent #FFB65C.
Elements (08): real 3D bar (plates), PAID Seedream cut-outs (mango, chilli, tequila, drink, crown; credits.md); code draws
only type, glass panels, light beam, shadows, ticks. Copy only from the script (+ the brief's @YOURNAME FIZZ card and CTA).
Audio: unchanged chain — Kokoro af_heart (approved vo/) + music t3 + bar foley → cues → audio_balance --fix → mix.py (ride, AU7)."""
import json, os, re, shutil, struct, subprocess, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
FONTS = os.path.join(HERE, "..", "001-negroni", "samples", "shared", "fonts")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
SCR = os.environ.get("BAR_FRAMES", "/private/tmp/claude-501/-Users-aboshifb-Desktop-Personal-Projects-elixiary-social/2c3eefd9-f65a-4071-8b02-3659e2a2ff0c/scratchpad/bar/full")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
FPS = 30
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() == word]
    return ws[n - 1]["e" if end else "s"]

LAST = "s07"
LOGO_T = round(B[LAST][1] + 0.9, 3)
END = round(LOGO_T + 1.15, 2)
UNTIL = END
NAMED1 = w("s01", "named"); DROP2 = w("s02", "drop"); COMM2 = w("s02", "comments")
MANGO3 = w("s03", "mango"); CHILI3 = w("s03", "chili"); TEQ3 = w("s03", "tequila")
REAL4 = w("s04", "real"); NAME4 = w("s04", "name"); SEAT4 = w("s04", "seat")
DOORS5 = w("s05", "doors"); VOTE5 = w("s05", "vote"); WEEK5 = w("s05", "week")
TOP6 = w("s06", "top"); JOINS6 = w("s06", "joins"); LIB6 = w("s06", "library")
SO7 = w("s07", "so"); YOURS7 = w("s07", "yours")
C = lambda lid: round(B[lid][0] - 0.12, 3)

TR = json.load(open(os.path.join(HERE, "tracks.json")))["frames"]
FOV = json.load(open(os.path.join(HERE, "tracks_fov.json")))   # per-frame vertical fov (deg) from capture_bar.cjs pose()
import math
def focal(n): return 960 / math.tan(math.radians(FOV[n]) / 2)   # px per metre at 1 m

# ---- anchored overlays: (id, anchor, t0, t1, world size in metres → px scale ref, offset px at scale 1)
# each = a .an wrapper set per frame to the anchor's screen point; scale = world_size * focal / dist / ref_px
ANCH = [
  # id,      anchor,   t0,               t1,              metres, ref px, dx, dy
  ("bub",   "bubble",  DROP2 - 0.10,     COMM2 + 0.02,     None, 1, -110, 0),
  ("i_m",   "mango",   MANGO3 - 0.30,    REAL4 + 0.30,    0.30, 300, 0, 0),
  ("i_c",   "chilli",  CHILI3 - 0.30,    REAL4 + 0.30,    0.32, 300, 0, 0),
  ("i_t",   "tequila", TEQ3 - 0.30,      REAL4 + 0.30,    0.40, 300, 0, 0),
  ("drk",   "drink",   REAL4 + 0.17,     DOORS5 + 0.4,    0.26, 400, 0, 0),
  ("seatg", "stool",   SEAT4 - 0.30,     DOORS5 + 0.60,   None, 1, 0, 0),
  ("v1", "v1", VOTE5 - 0.10, C("s06") + 0.2, None, 1, 0, -150), ("v2", "v2", VOTE5 + 0.10, C("s06") + 0.2, None, 1, 0, -150),
  ("v3", "v3", VOTE5 + 0.26, C("s06") + 0.2, None, 1, 0, -330), ("v4", "v4", VOTE5 + 0.44, C("s06") + 0.2, None, 1, 0, -150),
  ("v5", "v5", WEEK5 - 0.12, C("s06") + 0.2, None, 1, 0, -150), ("v6", "v6", WEEK5 + 0.06, C("s06") + 0.2, None, 1, 0, -150),
  ("drk2",  "drink",   TOP6 - 0.60,      LIB6 - 0.05,     0.26, 400, 0, 0),
  ("crw",   "crown",   TOP6 - 0.35,      LIB6 - 0.05,     0.90, 600, 0, 0),
]
def anchor_sets():
    out = {}
    for i, a, t0, t1, m, ref, dx, dy in ANCH:
        seq = []
        for n in range(max(0, int(t0 * FPS) - 1), min(int(END * FPS), int(t1 * FPS) + 2)):
            p = TR.get(str(n))
            if not p: continue
            x, y, front, dist = p[a]
            sc = (m * focal(n) / dist / ref) if m else 1
            seq.append([round(n / FPS - 0.002, 5), round(x + dx * sc, 2), round(y + dy * sc, 2), round(sc, 5), front])   # set just before the frame's seek time; sub-pixel
        out[i] = seq
    return out

# ---- display type (static glass panels; positions in the 1080x1920 frame, inside x 90–940, y 230–1480)
HOOK = [("A cocktail", ""), ("named after", ""), ("you", "hot")]

# ---- kinetic caption rail (13 kinetic-type §6): verbatim, on the word stamps, read-ahead at 38 %, current word amber;
# hidden where display type shows the line (s01 hook panel, s07 question).
CAP_Y, CAP_MAX = 1300, 24
RAIL_HIDE = {"s01", "s07"}
HOT = {"s02": "ingredients", "s04": "seat", "s05": "vote", "s06": "library"}
def captions():
    lines = json.load(open(os.path.join(HERE, "vo/lines.json"))); chunks = []
    norm = lambda t: re.sub(r"[^\w']", "", t).lower()
    for ln in lines:
        lid = ln["id"]; s, e = B[lid]
        if lid in RAIL_HIDE: continue
        stamps = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05]
        toks = re.findall(r"[\w'-]+[^\w\s'-]*", ln["text"])
        assert len(toks) == len(stamps), (lid, toks, [x["w"] for x in stamps])
        words = [{"w": t, "s": x["s"], "e": x["e"], "hot": norm(t) == HOT.get(lid)} for t, x in zip(toks, stamps)]
        phrases, cur = [], []
        for wd in words:
            cur.append(wd)
            if re.search(r"[,.:?!]$", wd["w"]) or wd["w"] == "Say...": phrases.append(cur); cur = []
        if cur: phrases.append(cur)
        def bal(ph):
            if len(" ".join(x["w"] for x in ph)) <= CAP_MAX or len(ph) < 2: return [ph]
            k = min(range(1, len(ph)), key=lambda i: max(len(" ".join(x["w"] for x in ph[:i])), len(" ".join(x["w"] for x in ph[i:]))))
            return bal(ph[:k]) + bal(ph[k:])
        for ph in [q for p in phrases for q in bal(p)]: chunks.append((lid, ph))
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(max(0.0, ws[0]["s"] - 0.10), 3), "words": ws} for i, (lid, ws) in enumerate(chunks)]
    ids = [l["id"] for l in TL["lines"]]
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else LOGO_T
        k = ids.index(c["lid"]); nxl = C(ids[k + 1]) if k + 1 < len(ids) else LOGO_T
        c["t1"] = round(min(nxt - 0.02, max(c["words"][-1]["e"] + 0.5, c["t0"] + 0.9), LOGO_T - 0.1, nxl + 0.1), 3)
    return out
CAPS = captions()

CSS = """@font-face{font-family:PJS;src:url(assets/PlusJakartaSans-latin.woff2) format('woff2');font-weight:200 800;font-display:block}
@font-face{font-family:Inter;src:url(assets/Inter-latin.woff2) format('woff2');font-weight:100 900;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0E0B0A}
#plate{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:0}
.lay{position:absolute;inset:0;visibility:hidden;pointer-events:none}
.an{position:absolute;left:0;top:0;width:0;height:0;will-change:transform}
.glass{background:rgba(16,11,9,.72);-webkit-backdrop-filter:blur(22px) saturate(1.25);backdrop-filter:blur(22px) saturate(1.25);
  box-shadow:0 24px 60px rgba(0,0,0,.38),inset 0 1px 0 rgba(255,255,255,.10);border-radius:34px}
.hook{position:absolute;left:96px;right:96px;top:250px;padding:40px 50px 46px;z-index:6}
.hook .r{display:block;font:300 104px/1.0 PJS,sans-serif;letter-spacing:-2px;color:#FFF4E4}
.hook .r.hot{font-weight:600;color:#FFB65C;font-size:150px;letter-spacing:-4px}
.ask{position:absolute;left:96px;right:96px;top:250px;padding:40px 50px 46px;z-index:6;text-align:center}
.ask .r{display:block;font:300 120px/1.0 PJS,sans-serif;letter-spacing:-3px;color:#FFF4E4}
.ask .r.hot{font-weight:600;color:#FFB65C}
.cta{position:absolute;left:50%;top:1330px;transform:translateX(-50%);white-space:nowrap;padding:32px 44px;z-index:6;border-radius:999px;
  font:600 46px/1 Inter,sans-serif;letter-spacing:.5px;color:#FFF4E4;display:flex;align-items:center;gap:16px}
.cta .ar{color:#FFB65C;font-weight:500}
.bubble{position:absolute;display:flex;align-items:center;gap:28px;padding:30px 44px 30px 30px;white-space:nowrap;border-radius:40px}
.bubble .av{width:112px;height:112px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FFD08A,#F08A24 55%,#C8481E);flex:none}
.bubble .u{display:block;font:600 40px/1.1 Inter,sans-serif;color:#FFB65C;letter-spacing:.5px}
.bubble .m{display:block;font:400 58px/1.15 Inter,sans-serif;color:#FFF4E4;margin-top:6px}
.bubble:after{content:"";position:absolute;left:96px;bottom:-26px;border:14px solid transparent;border-top:16px solid rgba(16,11,9,.72)}
.obj{position:absolute;transform-origin:50% 96.2%}
.obj img{display:block;width:100%;height:auto}
.cs{position:absolute;left:50%;bottom:1.2%;width:92%;height:5.2%;transform:translateX(-50%);border-radius:50%;
  background:radial-gradient(closest-side,rgba(30,10,3,.62),rgba(30,10,3,.25) 60%,rgba(30,10,3,0));z-index:-1}
.card{position:absolute;left:96px;right:96px;padding:40px 52px 46px}
.card .k{font:500 32px/1 Inter,sans-serif;letter-spacing:8px;color:rgba(255,244,228,.78);text-transform:uppercase}
.card .nm{font:600 92px/1.02 PJS,sans-serif;letter-spacing:-2px;color:#FFB65C;margin-top:18px}
.card .sub{font:400 40px/1.3 Inter,sans-serif;color:#FFF4E4;margin-top:16px}
.card .row{display:flex;align-items:center;gap:36px;margin-top:22px}.card .row img{height:250px;flex:none}
.beam{position:absolute;left:-210px;width:420px;mix-blend-mode:screen;transform-origin:50% 0;
  background:linear-gradient(180deg,rgba(255,214,150,.0),rgba(255,214,150,.32) 35%,rgba(255,200,120,.46));clip-path:polygon(44% 0,56% 0,100% 100%,0 100%);filter:blur(10px)}
.pool{position:absolute;left:-260px;top:-70px;width:520px;height:140px;border-radius:50%;mix-blend-mode:screen;
  background:radial-gradient(closest-side,rgba(255,210,140,.55),rgba(255,190,110,0))}
.tag{position:absolute;padding:20px 30px;border-radius:999px;font:600 42px/1 Inter,sans-serif;color:#FFF4E4;white-space:nowrap}
.tick{position:absolute;width:150px;height:150px;background:#FFB65C!important;box-shadow:0 14px 40px rgba(0,0,0,.45)!important;border-radius:50%;display:flex;align-items:center;justify-content:center}
.tick svg{width:84px;height:84px}
.cap{position:absolute;left:0;right:0;z-index:7;display:flex;justify-content:center;visibility:hidden}
.cap .rb{display:flex;gap:0 16px;padding:22px 36px 24px;border-radius:26px;background:rgba(16,11,9,.86)}
.cap .cw{font:600 58px/1.1 Inter,sans-serif;letter-spacing:-.3px;color:#FFF4E4;opacity:.38;display:inline-block;white-space:nowrap}
#endc{position:absolute;inset:0;z-index:9;visibility:hidden;background:rgba(14,10,9,.86);-webkit-backdrop-filter:blur(34px);backdrop-filter:blur(34px)}
#endc img{position:absolute;left:330px;top:750px;width:420px}
#grain{position:absolute;inset:-50%;opacity:.05;mix-blend-mode:overlay;pointer-events:none;z-index:8;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' seed='7'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>")}
#vig{position:absolute;inset:0;z-index:1;background:radial-gradient(120% 85% at 50% 46%,transparent 58%,rgba(0,0,0,.42))}
.dbg{position:absolute;left:0;top:0;width:12px;height:12px;margin:-6px 0 0 -6px;background:#0f0;z-index:20}"""

TICK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="#1A110C" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def size(p):
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

def html(debug=False):
    A = anchor_sets()
    obj = lambda src, wpx: f'<div class="obj" style="width:{wpx}px"><img src="assets/{src}.png"><div class="cs"></div></div>'
    inner = {
      "bub": '<div class="bubble glass"><span class="av"></span><span><span class="u">@yourname</span><span class="m">mango, chilli, tequila</span></span></div>',
      "i_m": obj("mango", 300), "i_c": obj("chilli", 300), "i_t": obj("tequila", 300), "drk": obj("drink", 400), "drk2": obj("drink", 400),
      "seatg": '<div class="beam" style="top:-1300px;height:1300px"></div><div class="pool"></div><div class="tag glass" style="top:-330px">@yourname</div>',
      "crw": f'<div class="obj" style="width:600px"><img src="assets/crown.png"></div>',
    }
    for k in ("v1", "v2", "v3", "v4", "v5", "v6"): inner[k] = f'<div class="tick glass">{TICK}</div>'
    parts = ['<video id="plate" class="clip" src="assets/bar.mp4" data-start="0" data-duration="%s" muted playsinline></video>' % END, '<div id="vig"></div>']
    for i, a, t0, t1, *_ in ANCH:
        z = 3 if i.startswith(("seat",)) else 5
        parts.append(f'<div class="lay" id="{i}" style="z-index:{z}"><div class="an">{inner[i]}</div></div>')
    parts.append('<div class="lay" id="hook" style="visibility:visible;z-index:6"><div class="hook glass">' + "".join(f'<span class="r {c}">{t}</span>' for t, c in HOOK) + '</div></div>')
    parts.append(f'<div class="lay" id="namec" style="z-index:6"><div class="card glass" style="top:290px"><div class="k">your name goes on it</div><div class="nm">@YOURNAME FIZZ</div><div class="sub">mango · chilli · tequila</div></div></div>')
    parts.append(f'<div class="lay" id="libc" style="z-index:6"><div class="card glass" style="top:430px"><div class="k">recipe library</div><div class="row"><img src="assets/drink.png"><div><div class="nm" style="margin-top:0;font-size:84px">@YOURNAME FIZZ</div><div class="sub">under your name</div></div></div></div></div>')
    parts.append('<div class="lay" id="ask" style="z-index:6"><div class="ask glass"><span class="r">What\'s in</span><span class="r hot">yours?</span></div></div>')
    parts.append('<div class="lay" id="cta" style="z-index:6"><div class="cta glass">COMMENT YOUR INGREDIENTS <span class="ar">↓</span></div></div>')
    parts.append('<div id="endc"><img src="assets/elixiary_logo.png"></div><div id="grain"></div>')
    if debug: parts.append('<div class="dbg" id="dbg1"></div><div class="dbg" id="dbg2" style="background:#f0f"></div>')
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb glass">' + "".join(f'<span class="cw{" hot" if x["hot"] else ""}">{x["w"]}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    dbg = {}
    if debug:
        for nm, a in (("dbg1", "crown"), ("dbg2", "drink")):
            dbg[nm] = [[max(0, round(int(n) / FPS - 0.002, 5)), round(p[a][0], 2), round(p[a][1], 2)] for n, p in sorted(TR.items(), key=lambda kv: int(kv[0])) if p and int(n) < int(END * FPS)]
    W = dict(NAMED1=NAMED1, DROP2=DROP2, MANGO3=MANGO3, CHILI3=CHILI3, TEQ3=TEQ3, REAL4=REAL4, NAME4=NAME4, SEAT4=SEAT4, DOORS5=DOORS5,
             VOTE5=VOTE5, WEEK5=WEEK5, TOP6=TOP6, JOINS6=JOINS6, LIB6=LIB6, SO7=SO7, YOURS7=YOURS7, C3=C("s03"), C4=C("s04"), C5=C("s05"),
             C6=C("s06"), C7=C("s07"), LOGO=LOGO_T, END=END)
    js = """
const tl = gsap.timeline({paused: true});
const W = %s, ANCH = %s, CAPS = %s, DBG = %s, END = W.END;
const EO = 'expo.out', EIN = 'power3.in', THIN = 'power4.inOut';
const $ = s => document.querySelector(s);
const show = (el, t0, t1) => { tl.set(el, {visibility: 'visible'}, Math.max(0, t0)); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1); };
// anchored overlays: the wrapper rides the tracked screen point of its world anchor, frame by frame
for (const [id, seq] of Object.entries(ANCH)) {
  const lay = document.getElementById(id), an = lay.querySelector('.an');
  if (!seq.length) continue;
  for (const [t, x, y, s, f] of seq) tl.set(an, {x, y, scale: s, autoAlpha: f ? 1 : 0, force3D: true}, Math.max(0, t));
}
for (const [id, seq] of Object.entries(DBG)) { const d = document.getElementById(id); for (const [t, x, y] of seq) tl.set(d, {x, y}, t); }
const lay = id => document.getElementById(id), inn = id => lay(id).querySelector('.an').firstElementChild;
// centring offsets as GSAP percents (a CSS translate() would be baked into px by GSAP before the images have a height)
gsap.set('.an .obj', {xPercent: -50, yPercent: -96.2}); gsap.set('.an .bubble, .an .tag', {xPercent: -50, yPercent: -100}); gsap.set('.an .tick', {xPercent: -50, yPercent: -50});
// s01 hook: on screen and readable at frame 0; the hero word swells on its stamp; panel exits by dissolving into the move
const hr = document.querySelectorAll('#hook .r');
tl.fromTo('#hook .hook', {y: 26}, {y: 0, duration: 1.2, ease: 'power2.out', immediateRender: false}, 0);
tl.fromTo(hr[2], {scale: 0.92, transformOrigin: '0%% 80%%'}, {scale: 1, duration: 0.5, ease: EO, immediateRender: false}, 1.10);
tl.to('#hook .hook', {y: -60, scale: 0.94, autoAlpha: 0, filter: 'blur(10px)', duration: 0.34, ease: EIN}, 2.05);
show(lay('hook'), 0, 2.42);
// s02 comment card: drifts in from the street side, settles over the table, gently floats; left behind by the push
const ANCH_T = %s;
show(lay('bub'), ANCH_T.bub[0], ANCH_T.bub[1]);
tl.fromTo(inn('bub'), {x: 160, y: 60, scale: 0.94, autoAlpha: 0}, {x: 0, y: 0, scale: 1, autoAlpha: 1, duration: 0.55, ease: EO, immediateRender: false}, W.DROP2 - 0.10);
tl.to(inn('bub'), {y: -16, duration: 0.7, ease: 'sine.inOut', yoyo: true, repeat: 1}, W.DROP2 + 0.5);
tl.to(inn('bub'), {x: -120, y: -60, scale: 0.9, autoAlpha: 0, duration: 0.26, ease: EIN}, ANCH_T.bub[1] - 0.27);
// s03 ingredients land on the counter on their words (drop with squash, contact shadow grows)
[['i_m', W.MANGO3], ['i_c', W.CHILI3], ['i_t', W.TEQ3]].forEach(([id, t], i) => {
  show(lay(id), ANCH_T[id][0], ANCH_T[id][1]); const o = inn(id);
  tl.fromTo(o, {y: -520, rotation: (i - 1) * 8, autoAlpha: 0}, {y: 0, rotation: 0, autoAlpha: 1, duration: 0.30, ease: 'power3.in', immediateRender: false}, t - 0.30);
  tl.to(o, {scaleY: 0.9, scaleX: 1.08, duration: 0.06, ease: 'power2.out'}, t);
  tl.to(o, {scaleY: 1, scaleX: 1, duration: 0.32, ease: 'back.out(2)'}, t + 0.06);
  tl.fromTo(o.querySelector('.cs'), {scale: 0.3, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: EO, immediateRender: false}, t - 0.12);
  // "real drink": each ingredient is pulled into the glass (converges to the drink's point, shrinks to zero)
  tl.to(o, {x: [180, 0, -180][i] * 1.0, y: -40, scale: 0, autoAlpha: 0, duration: 0.42, ease: EIN}, W.REAL4 - 0.12 + i * 0.05);
});
// s04 the drink rises out of the counter where they met; name card; seat light
show(lay('drk'), ANCH_T.drk[0], ANCH_T.drk[1]);
tl.fromTo(inn('drk'), {y: 60, scale: 0.9, autoAlpha: 0}, {y: 0, scale: 1, autoAlpha: 1, duration: 0.5, ease: EO, immediateRender: false}, W.REAL4 + 0.18);
tl.to(inn('drk'), {rotation: 1.2, duration: 1.3, ease: 'sine.inOut', yoyo: true, repeat: 1}, W.REAL4 + 0.7);
const nc = $('#namec .card');
show(lay('namec'), W.NAME4 - 0.16, W.SEAT4 - 0.10);
tl.fromTo(nc, {y: 90, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.5, ease: EO, immediateRender: false}, W.NAME4 - 0.16);
tl.fromTo('#namec .nm', {letterSpacing: '8px'}, {letterSpacing: '-2px', duration: 0.7, ease: EO, immediateRender: false}, W.NAME4 - 0.10);
tl.to(nc, {y: -120, autoAlpha: 0, duration: 0.26, ease: EIN}, W.SEAT4 - 0.36);
show(lay('seatg'), ANCH_T.seatg[0], ANCH_T.seatg[1]);
const sg = lay('seatg');
tl.fromTo(sg.querySelector('.beam'), {opacity: 0, scaleX: 0.6}, {opacity: 1, scaleX: 1, duration: 0.35, ease: 'power2.out', immediateRender: false}, W.SEAT4 - 0.06);
tl.fromTo(sg.querySelector('.pool'), {opacity: 0, scale: 0.7}, {opacity: 1, scale: 1, duration: 0.35, ease: 'power2.out', immediateRender: false}, W.SEAT4 - 0.04);
tl.fromTo(sg.querySelector('.tag'), {y: 30, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.4, ease: EO, immediateRender: false}, W.SEAT4 + 0.10);
tl.to(sg.querySelectorAll('.beam,.pool,.tag'), {opacity: 0, duration: 0.3, ease: EIN}, W.DOORS5 - 0.05);
// s05 votes: ticks pop over the tables as the room opens up (no totals)
['v1', 'v2', 'v3', 'v4', 'v5', 'v6'].forEach((id, i) => { show(lay(id), ANCH_T[id][0], ANCH_T[id][1]); const o = inn(id);
  tl.fromTo(o, {scale: 0.92, y: 40, autoAlpha: 0}, {scale: 1, y: 0, autoAlpha: 1, duration: 0.34, ease: 'back.out(2.2)', immediateRender: false}, ANCH_T[id][0] + 0.1);
  tl.to(o, {y: -14, duration: 0.9, ease: 'sine.inOut', yoyo: true, repeat: 1}, ANCH_T[id][0] + 0.5);
  tl.to(o, {scale: 0.5, autoAlpha: 0, duration: 0.22, ease: EIN}, ANCH_T[id][1] - 0.24 + i * 0.02); });
show(lay('drk2'), ANCH_T.drk2[0], ANCH_T.drk2[1]);
tl.fromTo(inn('drk2'), {y: 50, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.45, ease: EO, immediateRender: false}, ANCH_T.drk2[0]);
tl.to(inn('drk2'), {autoAlpha: 0, scale: 0.6, duration: 0.3, ease: EIN}, W.LIB6 - 0.38);
// s06 the crown lands over your drink (hero), then flies into the library card's corner as the camera rises
show(lay('crw'), ANCH_T.crw[0], ANCH_T.crw[1]);
tl.fromTo(inn('crw'), {y: -700, rotation: -12, autoAlpha: 0}, {y: 0, rotation: 0, autoAlpha: 1, duration: 0.42, ease: 'power3.in', immediateRender: false}, W.TOP6 - 0.38);
tl.to(inn('crw'), {scaleY: 0.92, scaleX: 1.06, duration: 0.06}, W.TOP6 + 0.04);
tl.to(inn('crw'), {scaleY: 1, scaleX: 1, duration: 0.4, ease: 'back.out(2.4)'}, W.TOP6 + 0.10);
tl.to(inn('crw'), {rotation: -3, duration: 0.8, ease: 'sine.inOut', yoyo: true, repeat: 1}, W.TOP6 + 0.6);
tl.to(inn('crw'), {y: -260, scale: 0.4, autoAlpha: 0, duration: 0.34, ease: EIN}, W.LIB6 - 0.40);
const lc = $('#libc .card');
show(lay('libc'), W.LIB6 - 0.36, W.C7 + 0.05);
tl.fromTo(lc, {y: 120, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.6, ease: EO, immediateRender: false}, W.LIB6 - 0.36);
tl.fromTo('#libc .row img', {scale: 0.85, rotation: -6}, {scale: 1, rotation: 0, duration: 0.7, ease: EO, immediateRender: false}, W.LIB6 - 0.24);
tl.to(lc, {y: -40, duration: 1.3, ease: 'sine.inOut'}, W.LIB6 + 0.3);
tl.to(lc, {y: -260, autoAlpha: 0, duration: 0.3, ease: EIN}, W.C7 - 0.25);
// s07 the ask: the camera dives in to Marlow (the bar's bartender) — his face sits between the question and the button
show(lay('ask'), W.SO7 - 0.06, W.LOGO);
const ar = document.querySelectorAll('#ask .r');
tl.fromTo('#ask .ask', {y: 60, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.5, ease: EO, immediateRender: false}, W.SO7 - 0.06);
tl.fromTo(ar[1], {scale: 0.9}, {scale: 1, duration: 0.5, ease: EO, immediateRender: false}, W.YOURS7 - 0.04);
show(lay('cta'), W.SO7 - 0.06, W.LOGO);
tl.fromTo('#cta .cta', {y: 40, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.45, ease: EO, immediateRender: false}, W.SO7 - 0.06);
tl.to('#cta .ar', {y: 10, duration: 0.45, ease: 'sine.inOut', yoyo: true, repeat: 3}, W.SO7 + 0.5);
// end card: logo only
tl.set('#endc', {visibility: 'visible'}, W.LOGO);
tl.fromTo('#endc', {opacity: 0}, {opacity: 1, duration: 0.14, ease: 'power2.out', immediateRender: false}, W.LOGO);
tl.fromTo('#endc img', {scale: 0.94}, {scale: 1, duration: 0.6, ease: EO, immediateRender: false}, W.LOGO);
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
// caption rail: phrase at 38 %%, each word to full ink on its stamp, the current word amber, line accent word stays amber
for (const c of CAPS) { const el = document.getElementById(c.id), ws = el.querySelectorAll('.cw'), rb = el.querySelector('.rb');
  show(el, c.t0, c.t1);
  tl.fromTo(rb, {y: 10}, {y: 0, duration: 0.18, ease: EO, immediateRender: false}, c.t0);   // the panel is fully there from its first frame
  c.words.forEach((w, i) => { const x = ws[i], t = Math.max(c.t0, w.s - 0.05);
    tl.to(x, {opacity: 1, color: '#FFB65C', duration: 0.08, ease: 'power2.out'}, t);
    if (!w.hot) tl.to(x, {color: '#FFF4E4', duration: 0.2, ease: 'power1.out'}, Math.max(t + 0.1, w.e)); }); }
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (json.dumps(W), json.dumps(A), json.dumps(CAPS), json.dumps(dbg), json.dumps({i: [t0, t1] for i, a, t0, t1, *_ in ANCH}))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>044 the bar</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{END}">
{chr(10).join(parts)}
{caps}
</div>
<script>document.fonts.ready.then(() => {{ {js} }});</script>
</body></html>"""

def plate():   # blend the 180° shutter sub-frames into one frame each, encode all-intra
    import numpy as np
    from PIL import Image
    tmp = os.path.join(SCR, "..", "blend"); os.makedirs(tmp, exist_ok=True)
    n_end = int(round(END * FPS))
    for n in range(n_end):
        subs = sorted(glob.glob(os.path.join(SCR, f"f{n:05d}_*.png")))
        if not subs: subs = sorted(glob.glob(os.path.join(SCR, f"f{n - 1:05d}_*.png")))
        acc = None
        for s in subs:
            a = np.asarray(Image.open(s).convert("RGB"), dtype=np.float32)
            acc = a if acc is None else acc + a
        Image.fromarray(np.clip(acc / len(subs) + 0.5, 0, 255).astype(np.uint8)).save(os.path.join(tmp, f"b{n:05d}.png"))
    os.makedirs(os.path.join(HERE, "clips"), exist_ok=True)
    run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i", os.path.join(tmp, "b%05d.png"), "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-crf", "15", "-g", "1", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", os.path.join(HERE, "clips/bar.mp4")])
    shutil.rmtree(tmp)

def build(debug=False):
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(sorted(glob.glob(os.path.expanduser("~/.npm/_npx/*/node_modules/hyperframes/dist/vendor/npm/gsap@*/dist/gsap.min.js")))[0], a)
    for f in ("PlusJakartaSans-latin.woff2", "Inter-latin.woff2"): shutil.copy(os.path.join(FONTS, f), a)
    for f in ("mango", "chilli", "tequila", "drink", "crown"): shutil.copy(os.path.join(HERE, "img/el", f + ".png"), a)
    shutil.copy(os.path.join(HERE, "..", "..", "..", "..", "elixiary_logo.png"), a)
    shutil.copy(os.path.join(HERE, "clips/bar.mp4"), a)
    page = html(debug); open(os.path.join(comp, "index.html"), "w").write(page)
    missing = sorted({m for m in re.findall(r'src="assets/([^"]+)"', page) if not os.path.exists(os.path.join(a, m))})
    if missing: sys.exit("missing assets: " + ", ".join(missing))

# ---- sound (unchanged chain; hits moved onto the new picture events)
SFX = [
  (0.0, f"{FK}/elx-bar-cheer.wav", -26),                                   # frame 0: the room from the street
  (0.02, f"{FK}/elx-glass-clink.wav", -16),                                # hook transient
  (1.10, f"{FK}/elx-lights-click.wav", -20),                               # crossing into the bar
  (DROP2 - 0.02, f"{FK}/elx-msg-pop.wav", -18),                            # the comment lands
  (MANGO3 - 0.02, f"{FK}/elx-paper-tap.wav", -16), (CHILI3 - 0.02, f"{FK}/elx-snap.wav", -18),
  (TEQ3 - 0.02, f"{FK}/elx-bottle-set.wav", -14),
  (REAL4 + 0.18, f"{FK}/elx-ice-drop-glass.wav", -16),
  (NAME4 - 0.10, f"{FK}/elx-rubber-stamp.wav", -12),
  (SEAT4 - 0.06, f"{FK}/elx-light-switch.wav", -14),
  (DOORS5 - 0.02, f"{FK}/elx-pub-bell.wav", -10),
  (VOTE5 - 0.06, f"{FK}/elx-register.wav", -16),
  (TOP6 - 0.02, f"{FK}/elx-cork-pop-confetti.wav", -10),                   # PEAK: the crown lands
  (LIB6 - 0.36, f"{FK}/elx-page-flip.wav", -12),
  (SO7 + 0.02, f"{FK}/elx-ice-clink.wav", -16),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.1, 3)
MF = round(19.04 - (TOP6 - M0), 3)
MUSIC = [(M0, C("s03"), -18), (C("s03"), C("s04"), -15), (C("s04"), C("s05"), -17), (C("s05"), C("s06"), -13), (C("s06"), LIB6, -11), (LIB6, C("s07"), -9), (C("s07"), LOGO_T, -10)]
XF = 0.08

def cues():
    VOGAIN = {"s06": 2.0, "s07": 2.0}
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": VOGAIN.get(x["id"], 0), "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t3-generator-upbeat.mp3")
    for i, (a0, a1, v) in enumerate(MUSIC):
        first, last = i == 0, i == len(MUSIC) - 1
        s0 = a0 if first else a0 - XF / 2; s1 = min(a1, UNTIL) if last else a1 + XF / 2
        c.append({"file": mf, "t": round(s0, 3), "from": round(MF + s0 - M0, 3), "dur": round(s1 - s0, 3), "vol": v,
                  "fade_in": 0.05 if first else XF, "fade_out": 0.04 if last else XF, "bus": "music"})
    c += [{"file": f, "t": round(t, 3), "vol": v, "bus": "sfx"} for t, f, v in SFX if t < UNTIL]
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True); json.dump(c, open(os.path.join(out, "cues.json"), "w"), indent=1); return out

def cap(f):
    t = f + ".cap.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", f, "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "16", "-maxrate", "20M", "-bufsize", "40M",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-c:a", "copy", "-movflags", "+faststart", t])
    os.replace(t, f)

def run(cmd, **k):
    print("$", " ".join(cmd[:6]), flush=True); r = subprocess.run(cmd, **k); r.check_returncode(); return r

if __name__ == "__main__":
    if "--plate" in sys.argv: plate()
    build("--debug" in sys.argv)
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
    json.dump(cj, open(os.path.join(out, "cues.json"), "w"), indent=1)
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0"])
    cap(os.path.join(out, "final.mp4"))
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
