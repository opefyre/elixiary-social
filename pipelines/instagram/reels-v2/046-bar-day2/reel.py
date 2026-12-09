#!/usr/bin/env python3
"""reel.py [--plate] [--snap t1,t2] [--no-render] [--debug]: build 046 The Bar, Day 2 in HyperFrames (adapted from 045).

PICTURE = one continuous REAL 3D camera move through the live WebGL bar (elixiary.com/the-bar), captured read-only by
capture_bar.cjs (virtual clock, head-tracked follow on Marlow for s01-s04 and the tail, keyed spline between, 180-degree
shutter sub-frames). Overlays ride world anchors re-projected by tracks.cjs (tracks.json, sub-pixel); the order cards stand
v2 (owner 2026-11-24: "try another style ... people passing into the elements"): NOTHING is placed in the room any more;
orders arrive as Instagram-style comment bubbles on a screen layer (a live feed), the count, crown and CTA are screen badges.
  --plate  blend the captured sub-frames (BAR_FRAMES dir) into clips/bar.mp4 (all-intra) first.

Beat sheet (script.md v1, approved 2026-11-24):
| s01 | Marlow at the counter (follow)            | hook glass panel; comment 1 "peach, carrot" pops into the feed |
| s02 | close on Marlow                           | caption rail                                                  |
| s03 | truck right along the counter             | comment 2 "vodka, beer, Jägermeister" pushes the feed up      |
| s04 | truck back left                           | comment 3 "apple, tequila, cinnamon, salt"; oldest slides out |
| s05 | pull back + rise over the seated crowd    | "14 REGULARS" (live count, re-read on build day)              |
| s06 | crane onto the regulars' table            | screen badge: crown + "Week ends Sunday"                      |
| s07 | CUT at 17.20 s to the room side, head-tracked push onto Marlow | "So go on. Try to surprise him." + comment-box CTA; sonic logo |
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
LOGO_DB = float(os.environ.get("BAR_LOGO_DB", -14))   # 045 shipped -4 dB and failed A1/A3 on the logo alone
LOGO_T = round(B[LAST][1] + 0.6, 3)
END = round(B[LAST][1] + 0.6 + 0.85, 2)   # 046: cut on the logo ring-out (the quieter logo decays under -45 dB by +0.75 s; S5); the capture ran to +1.15
UNTIL = END
def wi(lid, i, end=False):   # i-th word stamp of a line (robust to spelling: Jägermeister)
    s0, e0 = B[lid]; ws = [x for x in TL["words"] if s0 - 0.25 <= x["s"] < e0 + 0.05]; return ws[i]["e" if end else "s"]
PEACH1 = w("s01", "peach"); MARLOW2 = w("s02", "marlow"); NO2 = w("s02", "no")
VODKA3 = w("s03", "vodka"); JAG3 = wi("s03", 5); APPLE4 = w("s04", "apple"); SALT4 = w("s04", "salt")
EVERY5 = w("s05", "every"); SEAT5 = w("s05", "seat"); SUN6 = w("s06", "sunday"); MOST6 = w("s06", "most"); CROWN6 = w("s06", "crown")
SO7 = w("s07", "so"); TRY7 = w("s07", "try"); SURP7 = w("s07", "surprise")
REGULARS = int(os.environ.get("BAR_REGULARS", 14))   # live count on elixiary.com/the-bar, re-read 2026-11-24: "14 regulars"
C = lambda lid: round(B[lid][0] - 0.12, 3)

TR = json.load(open(os.path.join(HERE, "tracks.json")))["frames"]
FOV = json.load(open(os.path.join(HERE, "tracks_fov.json")))   # per-frame vertical fov (deg) from capture_bar.cjs pose()
import math
def focal(n): return 960 / math.tan(math.radians(FOV[n]) / 2)   # px per metre at 1 m

# ---- anchored overlays: (id, anchor, t0, t1, world size in metres → px scale ref, offset px at scale 1)
# each = a .an wrapper set per frame to the anchor's screen point; scale = world_size * focal / dist / ref_px
ANCH = []   # v2: no in-world overlays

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
HOOK = [("Someone ordered", ""), ("peach and carrot.", "hot")]

# ---- kinetic caption rail (13 kinetic-type §6): verbatim, on the word stamps, read-ahead at 38 %, current word amber;
# hidden where display type shows the line (s01 hook panel, s07 question).
CAP_Y, CAP_MAX = 1300, 24
RAIL_HIDE = {"s01", "s07"}
CAPY = {"s03": 240, "s04": 240}   # the order cards stand on the counter in the lower frame: the rail rides on top for those lines
HOT = {"s02": "no", "s03": "jägermeister", "s04": "salt", "s05": "seat", "s06": "crown"}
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
.hook .r.hot{font-weight:600;color:#FFB65C;font-size:80px;letter-spacing:-2px;margin-top:8px}
.order{position:absolute;padding:26px 40px 30px;border-radius:30px;white-space:nowrap;font:500 50px/1.12 PJS,sans-serif;color:#FFF4E4;letter-spacing:-.5px;text-align:center}
.order .k{display:block;font:500 26px/1 Inter,sans-serif;letter-spacing:6px;color:rgba(255,244,228,.78);text-transform:uppercase;margin-bottom:12px}
.ocs{position:absolute;left:8%;right:8%;bottom:-16px;height:30px;border-radius:50%;background:radial-gradient(closest-side,rgba(20,8,2,.55),rgba(20,8,2,0));z-index:-1}
.weekw{position:absolute;left:0;right:0;top:260px;display:flex;justify-content:center}
.week{white-space:nowrap;padding:26px 40px;border-radius:999px;font:600 50px/1 Inter,sans-serif;color:#FFF4E4}
.week b{color:#FFB65C;font-weight:600}
.regw{position:absolute;left:0;right:0;top:270px;display:flex;justify-content:center}
.reg{white-space:nowrap;padding:30px 52px;border-radius:999px;font:600 64px/1 Inter,sans-serif;letter-spacing:3px;color:#FFF4E4}
.reg b{color:#FFB65C;font-weight:700;letter-spacing:0;margin-right:8px}
.ask{position:absolute;left:96px;right:96px;top:250px;padding:40px 50px 46px;z-index:6;text-align:center}
.ask .r{display:block;font:300 84px/1.04 PJS,sans-serif;letter-spacing:-2px;color:#FFF4E4}
.ask .r.hot{font-weight:600;color:#FFB65C;font-size:100px;margin-top:6px}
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
.feed{position:absolute;left:90px;width:850px;top:0;height:0}
.cm{position:absolute;left:0;bottom:0;display:flex;align-items:center;gap:26px;padding:24px 40px 26px 24px;border-radius:40px;max-width:850px}
.cm .av,.box .av{width:92px;height:92px;border-radius:50%;flex:none;background:#3A2E28;display:flex;align-items:flex-end;justify-content:center;overflow:hidden}
.cm .av svg,.box .av svg{width:74%;height:74%}
.cm .lb{display:block;font:500 28px/1.1 Inter,sans-serif;letter-spacing:1px;color:#E8D9C6}
.cm .tx{display:block;font:500 50px/1.12 PJS,sans-serif;letter-spacing:-.5px;color:#FFF4E4;margin-top:6px;white-space:nowrap}
.badge{position:absolute;left:50%;top:250px;display:flex;align-items:center;gap:22px;padding:18px 44px 18px 26px;border-radius:999px;white-space:nowrap;transform:translateX(-50%)}
.badge img{height:118px;display:block}
.badge span{font:600 52px/1 Inter,sans-serif;color:#FFF4E4}.badge b{color:#FFB65C;font-weight:600}
.box{position:absolute;left:90px;width:790px;top:1330px;display:flex;align-items:center;gap:24px;padding:20px 30px 20px 20px;border-radius:999px}
.box .ph{flex:1;font:600 35px/1 Inter,sans-serif;letter-spacing:.5px;color:#FFF4E4;white-space:nowrap}
.box .po{font:600 35px/1 Inter,sans-serif;color:#FFB65C}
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
    parts = ['<video id="plate" class="clip" src="assets/bar.mp4" data-start="0" data-duration="%s" muted playsinline></video>' % END, '<div id="vig"></div>']
    SIL = '<svg viewBox="0 0 24 24"><circle cx="12" cy="8.6" r="4.4" fill="#9C8A7C"/><path d="M3 24c0-5.2 4-8.6 9-8.6s9 3.4 9 8.6z" fill="#9C8A7C"/></svg>'
    cm = lambda i, body: f'<div class="cm glass" id="cm{i}"><div class="av">{SIL}</div><div><span class="lb">new comment</span><span class="tx">{body}</span></div></div>'
    parts.append('<div class="lay" id="feedl" style="z-index:6"><div class="feed" style="top:1450px">' + cm(1, "peach, carrot") + cm(2, "vodka, beer, Jägermeister") + cm(3, "apple, tequila, cinnamon, salt") + '</div></div>')
    parts.append('<div class="lay" id="hook" style="visibility:visible;z-index:6"><div class="hook glass">' + "".join(f'<span class="r {c}">{t}</span>' for t, c in HOOK) + '</div></div>')
    parts.append('<div class="lay" id="week" style="z-index:6"><div class="badge glass"><img src="assets/crown.png"><span>Week ends <b>Sunday</b></span></div></div>')
    parts.append(f'<div class="lay" id="reg" style="z-index:6"><div class="regw"><div class="reg glass"><b id="regn">{REGULARS}</b>REGULARS</div></div></div>')
    parts.append('<div class="lay" id="ask" style="z-index:6"><div class="ask glass"><span class="r">So go on.</span><span class="r">Try to</span><span class="r hot">surprise him.</span></div></div>')
    parts.append(f'<div class="lay" id="cta" style="z-index:6"><div class="box glass"><div class="av">{SIL}</div><span class="ph">COMMENT YOUR INGREDIENTS</span><span class="po">Post</span></div></div>')
    parts.append('<div id="grain"></div>')
    if debug: parts.append('<div class="dbg" id="dbg1"></div><div class="dbg" id="dbg2" style="background:#f0f"></div>')
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAPY.get(c["lid"], CAP_Y)}px"><div class="rb glass">' + "".join(f'<span class="cw{" hot" if x["hot"] else ""}">{x["w"]}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    dbg = {}
    if debug:
        for nm, a in (("dbg1", "marlow"), ("dbg2", "table")):
            dbg[nm] = [[max(0, round(int(n) / FPS - 0.002, 5)), round(p[a][0], 2), round(p[a][1], 2)] for n, p in sorted(TR.items(), key=lambda kv: int(kv[0])) if p and int(n) < int(END * FPS)]
    W = dict(PEACH1=PEACH1, MARLOW2=MARLOW2, NO2=NO2, VODKA3=VODKA3, JAG3=JAG3, APPLE4=APPLE4, SALT4=SALT4, EVERY5=EVERY5, SEAT5=SEAT5,
             SUN6=SUN6, MOST6=MOST6, CROWN6=CROWN6, SO7=SO7, TRY7=TRY7, SURP7=SURP7,
             C2=C("s02"), C3=C("s03"), C4=C("s04"), C5=C("s05"), C6=C("s06"), C7=C("s07"), LOGO=LOGO_T, END=END)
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
// s01 hook: on screen and readable at frame 0; "peach and carrot." swells on its stamp; exits into the close-up
const hr = document.querySelectorAll('#hook .r');
tl.fromTo('#hook .hook', {y: 26}, {y: 0, duration: 1.2, ease: 'power2.out', immediateRender: false}, 0);
tl.fromTo(hr[1], {scale: 0.92, transformOrigin: '0%% 80%%'}, {scale: 1, duration: 0.5, ease: EO, immediateRender: false}, W.PEACH1 - 0.04);
tl.to('#hook .hook', {y: -60, scale: 0.94, autoAlpha: 0, filter: 'blur(10px)', duration: 0.34, ease: EIN}, W.C2 - 0.05);
show(lay('hook'), 0, W.C2 + 0.32);
const ANCH_T = %s;
// comment feed (screen layer, bottom-left, inside the safe zone): each order pops in at the bottom, the older ones slide up;
// only the two newest stay; hidden for the s02 close-up (Marlow's face fills the lower frame) and gone before the pull back
const cms = [1, 2, 3].map(i => document.getElementById('cm' + i)), GAP = 20, hgt = el => el.getBoundingClientRect().height;
const pop = (el, t) => { tl.fromTo(el, {y: 40, scale: 0.92, autoAlpha: 0, transformOrigin: '0%% 100%%'}, {y: 0, scale: 1, autoAlpha: 1, duration: 0.42, ease: 'back.out(1.6)', immediateRender: false}, t); };
gsap.set(cms, {autoAlpha: 0});
show(lay('feedl'), W.PEACH1 - 0.2, W.C5 + 0.1);
pop(cms[0], W.PEACH1 - 0.14);
tl.to(cms[0], {y: 60, autoAlpha: 0, duration: 0.28, ease: EIN}, W.C2 - 0.02);                       // out for the close-up
tl.to(cms[0], {y: 0, autoAlpha: 1, duration: 0.3, ease: EO}, W.C3 - 0.05);                          // back with the feed
tl.to(cms[0], {y: () => -(hgt(cms[1]) + GAP), duration: 0.42, ease: EO}, W.VODKA3 - 0.14);
pop(cms[1], W.VODKA3 - 0.14);
tl.to(cms[0], {y: () => -(hgt(cms[1]) + hgt(cms[2]) + 2 * GAP) - 60, autoAlpha: 0, duration: 0.42, ease: EO}, W.APPLE4 - 0.14);
tl.to(cms[1], {y: () => -(hgt(cms[2]) + GAP), duration: 0.42, ease: EO}, W.APPLE4 - 0.14);
pop(cms[2], W.APPLE4 - 0.14);
tl.to(cms.slice(1), {y: '+=80', autoAlpha: 0, duration: 0.3, ease: EIN, stagger: 0.05}, W.C5 - 0.2);
// s05 the room: the live regulars count
show(lay('reg'), W.EVERY5 - 0.15, W.C6 + 0.05);
tl.fromTo('#reg .reg', {y: -40, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.45, ease: EO, immediateRender: false}, W.EVERY5 - 0.15);
const rn = {v: 0}; tl.fromTo(rn, {v: 0}, {v: %d, duration: 1.0, ease: 'power2.out', immediateRender: false, onUpdate: () => { document.getElementById('regn').textContent = Math.round(rn.v); }}, W.EVERY5 - 0.05);
tl.fromTo('#reg .reg b', {scale: 0.85, display: 'inline-block'}, {scale: 1, duration: 0.5, ease: EO, immediateRender: false}, W.EVERY5 + 0.9);
tl.to('#reg .reg', {y: -60, autoAlpha: 0, duration: 0.26, ease: EIN}, W.C6 - 0.2);
// s06 the crown badge (screen layer): drops in on "Sunday", the crown pops on "crown"
show(lay('week'), W.SUN6 - 0.20, W.SO7 - 0.08);
tl.fromTo('#week .badge', {y: -40, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.45, ease: EO, immediateRender: false}, W.SUN6 - 0.20);
tl.fromTo('#week .badge img', {rotation: -14, y: -30}, {rotation: 0, y: 0, duration: 0.5, ease: 'back.out(2)', immediateRender: false}, W.SUN6 - 0.1);
tl.to('#week .badge img', {scale: 1.18, duration: 0.12, ease: 'power2.out'}, W.CROWN6 - 0.04);
tl.to('#week .badge img', {scale: 1, duration: 0.4, ease: 'back.out(2.4)'}, W.CROWN6 + 0.08);
tl.to('#week .badge', {y: -60, autoAlpha: 0, duration: 0.24, ease: EIN}, W.SO7 - 0.34);
// s07 the ask on Marlow's face; the CTA holds to the end (no logo card: the sonic logo closes it)
show(lay('ask'), W.SO7 - 0.06, END + 1);
const ar = document.querySelectorAll('#ask .r');
tl.fromTo('#ask .ask', {y: 60, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.5, ease: EO, immediateRender: false}, W.SO7 - 0.06);
gsap.set([ar[1], ar[2]], {autoAlpha: 0});   // spoken later: hidden until their words
tl.fromTo([ar[1], ar[2]], {autoAlpha: 0, y: 20}, {autoAlpha: 1, y: 0, duration: 0.4, ease: EO, immediateRender: false}, W.TRY7 - 0.08);
tl.fromTo(ar[2], {scale: 0.9, transformOrigin: '50%% 70%%'}, {scale: 1, duration: 0.5, ease: EO, immediateRender: false}, W.SURP7 - 0.04);
show(lay('cta'), W.SO7 - 0.06, END + 1);
tl.fromTo('#cta .box', {y: 40, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.45, ease: EO, immediateRender: false}, W.SO7 - 0.06);
tl.fromTo('#cta .po', {opacity: 0.5}, {opacity: 1, duration: 0.3, ease: 'power1.out', immediateRender: false}, W.SURP7);
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
// caption rail: phrase at 38 %%, each word to full ink on its stamp, the current word amber, line accent word stays amber
for (const c of CAPS) { const el = document.getElementById(c.id), ws = el.querySelectorAll('.cw'), rb = el.querySelector('.rb');
  show(el, c.t0, c.t1);
  tl.fromTo(rb, {y: 10}, {y: 0, duration: 0.18, ease: EO, immediateRender: false}, c.t0);   // the panel is fully there from its first frame
  c.words.forEach((w, i) => { const x = ws[i], t = Math.max(c.t0, w.s - 0.05);
    tl.to(x, {opacity: 1, color: '#FFB65C', duration: 0.08, ease: 'power2.out'}, t);
    if (!w.hot) tl.to(x, {color: '#FFF4E4', duration: 0.2, ease: 'power1.out'}, Math.max(t + 0.1, w.e)); }); }
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (json.dumps(W), json.dumps(A), json.dumps(CAPS), json.dumps(dbg), json.dumps({}), REGULARS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>046 the bar day 2</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{END}">
{chr(10).join(parts)}
{caps}
</div>
<script>document.fonts.ready.then(() => {{ {js} }});</script>
</body></html>"""

HOLD = int(os.environ.get("BAR_HOLD", 9999))   # set per capture: the last frame Marlow faces camera (held under the sonic logo)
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
    for f in ("crown",): shutil.copy(os.path.join(HERE, "img/el", f + ".png"), a)
    shutil.copy(os.path.join(HERE, "clips/bar.mp4"), a)
    page = html(debug); open(os.path.join(comp, "index.html"), "w").write(page)
    missing = sorted({m for m in re.findall(r'src="assets/([^"]+)"', page) if not os.path.exists(os.path.join(a, m))})
    if missing: sys.exit("missing assets: " + ", ".join(missing))

# ---- sound (unchanged chain; hits moved onto the new picture events)
SFX = [
  (0.0, f"{FK}/elx-bar-cheer.wav", -26),                                   # frame 0: the room
  (0.02, f"{FK}/elx-glass-clink.wav", -16),                                # hook transient
  (PEACH1 - 0.14, f"{FK}/elx-msg-pop.wav", -18),                           # comment 1 pops in
  (MARLOW2 - 0.05, f"{FK}/elx-shaker-rattle-short.wav", -20),              # Marlow didn't say no: bar work under the close-up
  (VODKA3 - 0.14, f"{FK}/elx-msg-pop.wav", -18),                           # comment 2
  (APPLE4 - 0.14, f"{FK}/elx-phone-buzz.wav", -22),                        # comment 3
  (SALT4 - 0.02, f"{FK}/elx-salt-shaker-snap.wav", -16),                   # ... and salt
  (EVERY5 - 0.15, f"{FK}/elx-register.wav", -18),                          # 14 REGULARS
  (SUN6 - 0.20, f"{FK}/elx-page-flip.wav", -20),                           # crown badge
  (CROWN6 - 0.04, f"{FK}/elx-pub-bell.wav", -12),                          # PEAK: the crown
  (SO7 + 0.02, f"{FK}/elx-ice-clink.wav", -16),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), LOGO_DB),
]
M0 = round(B["s01"][1] + 0.1, 3)
MF = round(19.04 - (CROWN6 - M0), 3)
MUSIC = [(M0, C("s03"), -18), (C("s03"), C("s04"), -15), (C("s04"), C("s05"), -14), (C("s05"), C("s06"), -13), (C("s06"), CROWN6, -12), (CROWN6, C("s07"), -6), (C("s07"), LOGO_T, -11)]
XF = 0.08

def cues():
    VOGAIN = {"s01": -1.0, "s02": -0.5, "s06": 3.0, "s07": 3.0}   # the crown + ask carry the loudest 3 s (AU4: 65-90 %)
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
    POST = {}   # 046: no manual overrides after audio_balance --fix (045 forced the logo back to -4 dB and failed A1/A3)
    for c in cj:
        k = os.path.basename(c["file"])
        if k in POST: c["vol"] = POST[k]
    json.dump(cj, open(os.path.join(out, "cues.json"), "w"), indent=1)
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0"])
    cap(os.path.join(out, "final.mp4"))
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
