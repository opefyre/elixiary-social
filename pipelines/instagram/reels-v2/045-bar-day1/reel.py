#!/usr/bin/env python3
"""reel.py [--plate] [--snap t1,t2] [--no-render] [--debug]: build 045 The Bar, Day 1 in HyperFrames (adapted from 044).

PICTURE = one continuous REAL 3D camera move through the live WebGL bar (elixiary.com/the-bar), captured read-only by
capture_bar.cjs (virtual clock, monotone spline, 180-degree shutter sub-frames, a real SpotLight on the empty end stool,
head-tracked tail on Marlow). Overlays ride world anchors re-projected by tracks.cjs (tracks.json, sub-pixel).
  --plate  blend the captured sub-frames (BAR_FRAMES dir) into clips/bar.mp4 (all-intra) first.

Beat sheet (script.md v1, approved 2026-11-24):
| s01 | slow push high over the seated regulars        | hook glass panel (the line, verbatim)              |
| s02 | glide down past the tables to the counter      | caption rail                                       |
| s03 | Marlow behind the counter                      | two order cards stand on the counter (ingredients) |
| s04 | crane onto the regulars' table, steep          | drink lands on the table, crown above it, "Week ends in 5 days" |
| s05 | slow pull back + rise over the room            | prize card                                         |
| s06 | push down into the empty end stool (real light)| caption rail                                       |
| s07 | up to Marlow's face (head-tracked)             | "What's in yours?" + COMMENT YOUR INGREDIENTS; sonic logo |
Audio: Kokoro af_heart + music t3 + bar foley -> cues -> audio_balance --fix -> mix.py (ride, AU7)."""
import json, os, re, shutil, struct, subprocess, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
FONTS = os.path.join(HERE, "..", "001-negroni", "samples", "shared", "fonts")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
SCR = os.environ.get("BAR_FRAMES", "")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
FPS = 30
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() == word]
    return ws[n - 1]["e" if end else "s"]

LAST = "s07"
LOGO_T = round(B[LAST][1] + 0.6, 3)
END = round(B[LAST][1] + 0.6 + 1.15, 2)   # same formula as capture_bar.cjs
UNTIL = END
COMM1 = w("s01", "comment"); ONE1 = w("s01", "one"); BART2 = w("s02", "bartender")
MARLOW3 = w("s03", "marlow"); EACH3 = w("s03", "each"); DRINK3 = w("s03", "drink"); NAME3 = w("s03", "name")
NOW4 = w("s04", "now"); MOST4 = w("s04", "most"); WEEK4 = w("s04", "week"); CROWN4 = w("s04", "crown")
TOP5 = w("s05", "top"); FREE5 = w("s05", "free"); LIB5 = w("s05", "library")
SEAT6 = w("s06", "seat"); SO7 = w("s07", "so"); YOURS7 = w("s07", "yours")
C = lambda lid: round(B[lid][0] - 0.12, 3)

TR = json.load(open(os.path.join(HERE, "tracks.json")))["frames"]
FOV = json.load(open(os.path.join(HERE, "tracks_fov.json")))   # per-frame vertical fov (deg) from capture_bar.cjs pose()
import math
def focal(n): return 960 / math.tan(math.radians(FOV[n]) / 2)   # px per metre at 1 m

# ---- anchored overlays: (id, anchor, t0, t1, world size in metres → px scale ref, offset px at scale 1)
# each = a .an wrapper set per frame to the anchor's screen point; scale = world_size * focal / dist / ref_px
ANCH = [
  # id,  anchor,  t0,            t1,               metres, ref px, dx, dy
  ("c1",  "c1",    MARLOW3 - 0.12, NAME3 + 0.20,     None, 1, 0, -10),
  ("c2",  "c2",    EACH3 - 0.12,   NAME3 + 0.24,     None, 1, 0, -175),
  ("drk", "drink", NOW4 + 0.55,    C("s05") + 0.35, 0.24, 400, 0, 0),
  ("crw", "crown", MOST4 - 0.05,   C("s05") + 0.35, 0.42, 600, 0, 0),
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
HOOK = [("Every person in this bar", ""), ("got here with", ""), ("one comment.", "hot")]

# ---- kinetic caption rail (13 kinetic-type §6): verbatim, on the word stamps, read-ahead at 38 %, current word amber;
# hidden where display type shows the line (s01 hook panel, s07 question).
CAP_Y, CAP_MAX = 1300, 24
RAIL_HIDE = {"s01", "s07"}
HOT = {"s02": "love", "s03": "marlow", "s04": "crown", "s05": "library", "s06": "empty"}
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
            if re.search(r"[,.:?!]$", wd["w"]) : phrases.append(cur); cur = []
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
.glass{background:rgba(16,11,9,.84);-webkit-backdrop-filter:blur(22px) saturate(1.25);backdrop-filter:blur(22px) saturate(1.25);
  box-shadow:0 24px 60px rgba(0,0,0,.38),inset 0 1px 0 rgba(255,255,255,.10);border-radius:34px}
.hook{position:absolute;left:96px;right:96px;top:250px;padding:40px 50px 46px;z-index:6}
.hook .r{display:block;font:300 70px/1.08 PJS,sans-serif;letter-spacing:-2px;color:#FFF4E4}
.hook .r.hot{font-weight:600;color:#FFB65C;font-size:112px;letter-spacing:-3px;margin-top:6px}
.order{position:absolute;padding:30px 42px 34px;border-radius:30px;white-space:nowrap;font:500 50px/1.1 PJS,sans-serif;color:#FFF4E4;letter-spacing:-.5px}
.weekw{position:absolute;left:0;right:0;top:260px;display:flex;justify-content:center}
.week{white-space:nowrap;padding:26px 40px;border-radius:999px;font:600 50px/1 Inter,sans-serif;color:#FFF4E4}
.week b{color:#FFB65C;font-weight:600}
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
.bubble:after{content:"";position:absolute;left:96px;bottom:-26px;border:14px solid transparent;border-top:16px solid rgba(16,11,9,.84)}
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
      "c1": '<div class="order glass">peach, carrot</div>',
      "c2": '<div class="order glass">apple, tequila, cinnamon</div>',
      "drk": obj("drink", 400),
      "crw": '<div class="obj" style="width:600px"><img src="assets/crown.png"></div>',
    }
    parts = ['<video id="plate" class="clip" src="assets/bar.mp4" data-start="0" data-duration="%s" muted playsinline></video>' % END, '<div id="vig"></div>']
    for i, a, t0, t1, *_ in ANCH:
        z = 5
        parts.append(f'<div class="lay" id="{i}" style="z-index:{z}"><div class="an">{inner[i]}</div></div>')
    parts.append('<div class="lay" id="hook" style="visibility:visible;z-index:6"><div class="hook glass">' + "".join(f'<span class="r {c}">{t}</span>' for t, c in HOOK) + '</div></div>')
    parts.append('<div class="lay" id="week" style="z-index:6"><div class="weekw"><div class="week glass">Week ends in <b>5 days</b></div></div></div>')
    parts.append('<div class="lay" id="prize" style="z-index:6"><div class="card glass" style="top:300px"><div class="k">top of the month</div><div class="nm" style="font-size:84px">1 year free</div><div class="sub" style="font-size:46px">Elixiary Mixologist, our top subscription. Their drink joins our library.</div></div></div>')
    parts.append('<div class="lay" id="ask" style="z-index:6"><div class="ask glass"><span class="r">What\'s in</span><span class="r hot">yours?</span></div></div>')
    parts.append('<div class="lay" id="cta" style="z-index:6"><div class="cta glass">COMMENT YOUR INGREDIENTS <span class="ar">↓</span></div></div>')
    parts.append('<div id="grain"></div>')
    if debug: parts.append('<div class="dbg" id="dbg1"></div><div class="dbg" id="dbg2" style="background:#f0f"></div>')
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb glass">' + "".join(f'<span class="cw{" hot" if x["hot"] else ""}">{x["w"]}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    dbg = {}
    if debug:
        for nm, a in (("dbg1", "c1"), ("dbg2", "drink")):
            dbg[nm] = [[max(0, round(int(n) / FPS - 0.002, 5)), round(p[a][0], 2), round(p[a][1], 2)] for n, p in sorted(TR.items(), key=lambda kv: int(kv[0])) if p and int(n) < int(END * FPS)]
    W = dict(COMM1=COMM1, ONE1=ONE1, BART2=BART2, MARLOW3=MARLOW3, EACH3=EACH3, DRINK3=DRINK3, NAME3=NAME3, NOW4=NOW4, MOST4=MOST4,
             WEEK4=WEEK4, CROWN4=CROWN4, TOP5=TOP5, FREE5=FREE5, LIB5=LIB5, SEAT6=SEAT6, SO7=SO7, YOURS7=YOURS7,
             C2=C("s02"), C4=C("s04"), C5=C("s05"), C6=C("s06"), C7=C("s07"), LOGO=LOGO_T, END=END)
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
gsap.set('.an .obj', {xPercent: -50, yPercent: -96.2}); gsap.set('.an .order', {xPercent: -50, yPercent: -100});
// s01 hook: on screen and readable at frame 0; "one comment." swells on its stamp; exits into the glide
const hr = document.querySelectorAll('#hook .r');
tl.fromTo('#hook .hook', {y: 26}, {y: 0, duration: 1.2, ease: 'power2.out', immediateRender: false}, 0);
tl.fromTo(hr[2], {scale: 0.92, transformOrigin: '0%% 80%%'}, {scale: 1, duration: 0.5, ease: EO, immediateRender: false}, W.ONE1 - 0.04);
tl.to('#hook .hook', {y: -60, scale: 0.94, autoAlpha: 0, filter: 'blur(10px)', duration: 0.34, ease: EIN}, W.C2 - 0.05);
show(lay('hook'), 0, W.C2 + 0.32);
const ANCH_T = %s;
// s03 order cards stand up on the counter, on "Marlow" and "each" (ingredients only); swept away as the camera cranes left
[['c1', W.MARLOW3], ['c2', W.EACH3]].forEach(([id, t], i) => { show(lay(id), ANCH_T[id][0], ANCH_T[id][1]); const o = inn(id);
  tl.fromTo(o, {y: 70, scale: 0.9, autoAlpha: 0}, {y: 0, scale: 1, autoAlpha: 1, duration: 0.5, ease: EO, immediateRender: false}, t - 0.12);
  tl.to(o, {y: -12, duration: 0.8, ease: 'sine.inOut', yoyo: true, repeat: 1}, t + 0.5);
  tl.to(o, {y: -80, autoAlpha: 0, duration: 0.26, ease: EIN}, ANCH_T[id][1] - 0.28); });
// s04 the drink lands on the regulars' table (drop, squash, contact shadow), the crown drops above it, the week tag
show(lay('drk'), ANCH_T.drk[0], ANCH_T.drk[1]);
tl.fromTo(inn('drk'), {y: -420, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.32, ease: 'power3.in', immediateRender: false}, ANCH_T.drk[0]);
tl.to(inn('drk'), {scaleY: 0.94, scaleX: 1.04, duration: 0.06}, ANCH_T.drk[0] + 0.32);
tl.to(inn('drk'), {scaleY: 1, scaleX: 1, duration: 0.3, ease: 'back.out(2)'}, ANCH_T.drk[0] + 0.38);
tl.fromTo(inn('drk').querySelector('.cs'), {scale: 0.3, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: EO, immediateRender: false}, ANCH_T.drk[0] + 0.2);
tl.to(inn('drk'), {autoAlpha: 0, scale: 0.7, duration: 0.3, ease: EIN}, ANCH_T.drk[1] - 0.32);
show(lay('crw'), ANCH_T.crw[0], ANCH_T.crw[1]);
tl.fromTo(inn('crw'), {y: -600, rotation: -12, autoAlpha: 0}, {y: 0, rotation: 0, autoAlpha: 1, duration: 0.5, ease: 'power3.out', immediateRender: false}, W.MOST4 - 0.05);
tl.to(inn('crw'), {scale: 1.08, duration: 0.12, ease: 'power2.out'}, W.CROWN4 - 0.04);
tl.to(inn('crw'), {scale: 1, duration: 0.4, ease: 'back.out(2.4)'}, W.CROWN4 + 0.08);
tl.to(inn('crw'), {rotation: -3, duration: 0.8, ease: 'sine.inOut', yoyo: true, repeat: 1}, W.MOST4 + 0.6);
tl.to(inn('crw'), {y: -200, scale: 0.5, autoAlpha: 0, duration: 0.32, ease: EIN}, ANCH_T.crw[1] - 0.34);
show(lay('week'), W.WEEK4 - 0.30, W.C5 + 0.2);
tl.fromTo('#week .week', {y: -40, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.45, ease: EO, immediateRender: false}, W.WEEK4 - 0.30);
tl.to('#week .week', {y: -60, autoAlpha: 0, duration: 0.26, ease: EIN}, W.C5 - 0.08);
// s05 prize card over the pull back
const pc = $('#prize .card');
show(lay('prize'), W.TOP5 - 0.15, W.C6 + 0.05);
tl.fromTo(pc, {y: 90, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.5, ease: EO, immediateRender: false}, W.TOP5 - 0.15);
tl.fromTo('#prize .nm', {scale: 0.94, transformOrigin: '0%% 60%%'}, {scale: 1, duration: 0.6, ease: EO, immediateRender: false}, W.FREE5 - 0.1);
tl.to(pc, {y: -30, duration: 1.6, ease: 'sine.inOut'}, W.LIB5 - 1.2);
tl.to(pc, {y: -220, autoAlpha: 0, duration: 0.3, ease: EIN}, W.C6 - 0.25);
// s07 the ask on Marlow's face; the CTA holds to the end (no logo card: the sonic logo closes it)
show(lay('ask'), W.SO7 - 0.06, END + 1);
const ar = document.querySelectorAll('#ask .r');
tl.fromTo('#ask .ask', {y: 60, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.5, ease: EO, immediateRender: false}, W.SO7 - 0.06);
tl.fromTo(ar[1], {scale: 0.9}, {scale: 1, duration: 0.5, ease: EO, immediateRender: false}, W.YOURS7 - 0.04);
show(lay('cta'), W.SO7 - 0.06, END + 1);
tl.fromTo('#cta .cta', {y: 40, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.45, ease: EO, immediateRender: false}, W.SO7 - 0.06);
tl.to('#cta .ar', {y: 10, duration: 0.45, ease: 'sine.inOut', yoyo: true, repeat: 3}, W.SO7 + 0.5);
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
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>045 the bar day 1</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{END}">
{chr(10).join(parts)}
{caps}
</div>
<script>document.fonts.ready.then(() => {{ {js} }});</script>
</body></html>"""

HOLD = int(os.environ.get("BAR_HOLD", 690))   # 2026-11-24 capture: Marlow faces camera f680-692, turns away from f694 -> hold f690 under the sonic logo (check per capture)
def plate():
    assert SCR and os.path.isdir(SCR), 'set BAR_FRAMES to the capture folder'   # blend the 180° shutter sub-frames into one frame each, encode all-intra
    import numpy as np
    from PIL import Image
    tmp = os.path.join(SCR, "..", "blend"); os.makedirs(tmp, exist_ok=True)
    n_end = int(round(END * FPS))
    for n in range(n_end):
        subs = sorted(glob.glob(os.path.join(SCR, f"f{min(n, HOLD):05d}_*.png")))
        assert subs, f"missing captured frame {n}"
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
    for f in ("drink", "crown"): shutil.copy(os.path.join(HERE, "img/el", f + ".png"), a)
    shutil.copy(os.path.join(HERE, "clips/bar.mp4"), a)
    page = html(debug); open(os.path.join(comp, "index.html"), "w").write(page)
    missing = sorted({m for m in re.findall(r'src="assets/([^"]+)"', page) if not os.path.exists(os.path.join(a, m))})
    if missing: sys.exit("missing assets: " + ", ".join(missing))

# ---- sound (unchanged chain; hits moved onto the new picture events)
SFX = [
  (0.0, f"{FK}/elx-bar-cheer.wav", -26),                                   # frame 0: the room
  (0.02, f"{FK}/elx-glass-clink.wav", -16),                                # hook transient
  (MARLOW3 - 0.14, f"{FK}/elx-paper-tap.wav", -16),                        # order card 1
  (EACH3 - 0.14, f"{FK}/elx-paper-slap.wav", -18),                         # order card 2
  (NOW4 + 0.85, f"{FK}/elx-bottle-set.wav", -14),                          # the drink lands on the table
  (WEEK4 - 0.30, f"{FK}/elx-register.wav", -18),                           # week tag
  (CROWN4 - 0.04, f"{FK}/elx-pub-bell.wav", -12),                          # the crown
  (TOP5 - 0.15, f"{FK}/elx-page-flip.wav", -14),                           # prize card
  (LIB5 - 0.02, f"{FK}/elx-cork-pop-confetti.wav", -10),                   # PEAK: joins our library
  (SEAT6 - 0.10, f"{FK}/elx-light-switch.wav", -14),                       # the seat light
  (SO7 + 0.02, f"{FK}/elx-ice-clink.wav", -16),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -4),
]
M0 = round(B["s01"][1] + 0.1, 3)
MF = round(19.04 - (LIB5 - M0), 3)
MUSIC = [(M0, C("s03"), -18), (C("s03"), C("s04"), -15), (C("s04"), C("s05"), -14), (C("s05"), LIB5, -12), (LIB5, C("s06"), -7), (C("s06"), C("s07"), -13), (C("s07"), LOGO_T, -10)]
XF = 0.08

def cues():
    VOGAIN = {"s06": 2.0, "s07": 2.0}   # s06 strongest read: the loudest 3 s lands at 65-90 % (AU4)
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
    POST = {"logo-a-clink.wav": -4, "elx-page-flip.wav": -27, "elx-bottle-set.wav": -25, "elx-cork-pop-confetti.wav": -14}   # final balance (AU4: peak off the prize card, onto the library hit)
    for c in cj:
        k = os.path.basename(c["file"])
        if k in POST: c["vol"] = POST[k]
    json.dump(cj, open(os.path.join(out, "cues.json"), "w"), indent=1)
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0"])
    cap(os.path.join(out, "final.mp4"))
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
