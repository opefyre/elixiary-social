#!/usr/bin/env python3
"""reel.py [--phone] [--plate] [--snap t1,t2] [--no-render]: build 047 The Bar, Day 3 in HyperFrames (adapted from 046).

Goal (owner): viewers understand The Bar is a VIRTUAL bar on the website that they can be in.
PICTURE = (a) the REAL phone page loading (capture_phone.cjs: elixiary.com/the-bar at 390 px) shown in a screen-layer device frame, and (b) one REAL 3D camera move through the live
WebGL bar (capture_bar.cjs, read-only, clearance logged every frame), with two cuts. The phone's screen is a hole in a dark
screen layer: the plate is always full frame underneath, so "opening" the phone is the hole growing to the frame edge.
NOTHING is placed in the room; every text, badge and bubble is a screen-layer glass panel (no borders).
  --phone  build clips/phone_load.mp4 from PHONE_FRAMES (capture_phone.cjs output)
  --plate  blend BAR_FRAMES sub-frames into clips/bar.mp4

| s01 | phone: the page loads ("Opening the bar"), the screen opens to full frame, push over the room | hook panel + URL pill |
| s02 | high glide over the seated crowd                                                     | caption rail          |
| s03 | glide continues                                                                     | comment bubble "pomegranate, cinnamon, gin" |
| s04 | push to one seated regular with a drink (~3 m)                                      | badge "Your drink · Your seat" |
| s05 | rise over the room, land on the regulars' seats | comment box: "mango, chilli, tequila" typed, Post |
| s06 | the regulars' table                                                                 | crown badge "Week ends Sunday" |
| s07 | CUT: the empty chair, lit · CUT on "What's": Marlow facing camera                   | ask panel; "Add a comment…" CTA box; sonic logo |
Audio: Kokoro af_heart + music t3 + bar foley -> cues -> audio_balance --fix -> mix.py (ride, AU7)."""
import json, os, re, shutil, subprocess, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
FONTS = os.path.join(HERE, "..", "001-negroni", "samples", "shared", "fonts")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
SCR = os.environ.get("BAR_FRAMES", ""); PHF = os.environ.get("PHONE_FRAMES", "")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
FPS = 30
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() == word]
    return ws[n - 1]["e" if end else "s"]
LAST = "s07"
LOGO_DB = float(os.environ.get("BAR_LOGO_DB", -14))
LOGO_T = round(B[LAST][1] + 0.6, 3)
END = round(B[LAST][1] + 0.6 + 0.85, 2)
UNTIL = END
C = lambda lid: round(B[lid][0] - 0.12, 3)
NET1 = w("s01", "internet"); REAL2 = w("s02", "real"); COMM3 = w("s03", "comment"); DRINK4 = w("s04", "drink"); SEAT4 = w("s04", "seat")
COMM5 = w("s05", "comment"); AND5 = w("s05", "and"); SEAT5 = w("s05", "seat"); HERE5 = w("s05", "here")
SUN6 = w("s06", "sunday"); CROWN6 = w("s06", "crown"); YOUR7 = w("s07", "your"); WHATS7 = w("s07", "what's"); YOURS7 = w("s07", "yours")
cap = json.load(open(os.path.join(HERE, "camera_cuts.json")))   # CUT1/CUT2 from capture_bar.cjs (node -e: CUT, CUT2) (CUT1 / CUT2 frame times)
CUT1, CUT2 = cap["cut1"], cap["cut2"]

# phone geometry (screen rect in the 1080x1920 frame; the page is 390x844 CSS px, so the screen keeps 390:844)
P1 = dict(x=260, y=470, w=560, h=1212, r=64, b=18)      # s01: the phone, centred
FULL = dict(x=0, y=0, w=1080, h=1920, r=0, b=0)

HOOK = [("This bar lives", ""), ("on the internet.", "hot")]
CAP_Y, CAP_MAX = 1300, 24
RAIL_HIDE = {"s01", "s07"}   # s01: hook panel shows the line; s07: the ask panel shows it
CAPY = {"s03": 240, "s05": 240}   # the comment bubble (s03) and the comment box (s05) sit low: the rail rides on top
HOT = {"s02": "real", "s03": "comment", "s04": "seat", "s05": "here", "s06": "crown"}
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
            if re.search(r"[,.:?!]$", wd["w"]): phrases.append(cur); cur = []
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
.glass{background:rgba(16,11,9,.84);-webkit-backdrop-filter:blur(22px) saturate(1.25);backdrop-filter:blur(22px) saturate(1.25);
  box-shadow:0 24px 60px rgba(0,0,0,.38),inset 0 1px 0 rgba(255,255,255,.10);border-radius:34px}
#hole{position:absolute;overflow:hidden;z-index:4}
#hole .scr{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
#hole .isl{position:absolute;left:50%;top:2.1%;width:27%;height:2.5%;transform:translateX(-50%);border-radius:999px;background:#050405}
.hook{position:absolute;left:96px;right:96px;top:236px;padding:30px 46px 34px;z-index:6}
.hook .r{display:block;font:300 66px/1.08 PJS,sans-serif;letter-spacing:-2px;color:#FFF4E4}
.hook .r.hot{font-weight:600;color:#FFB65C;font-size:76px;margin-top:4px}
.url{position:absolute;left:0;right:0;margin:auto;width:fit-content;top:1376px;white-space:nowrap;padding:20px 38px;border-radius:999px;
  font:600 44px/1 Inter,sans-serif;color:#FFF4E4;display:flex;align-items:center;gap:16px;z-index:6}
.url svg{width:34px;height:34px}
.badge{position:absolute;left:0;right:0;margin:auto;width:fit-content;top:250px;display:flex;align-items:center;gap:22px;padding:26px 48px;border-radius:999px;white-space:nowrap}
.badge img{height:118px;display:block}.badge.cr{padding:18px 44px 18px 26px}
.badge span{font:600 54px/1 Inter,sans-serif;color:#FFF4E4}.badge b{color:#FFB65C;font-weight:600}.badge i{font-style:normal;color:#E8D9C6;margin:0 6px}
.ask{position:absolute;left:96px;right:96px;top:250px;padding:34px 46px 38px;z-index:6;text-align:center}
.ask .r{display:block;font:300 76px/1.06 PJS,sans-serif;letter-spacing:-2px;color:#FFF4E4}
.ask .r.hot{font-weight:600;color:#FFB65C;font-size:92px}
.feed{position:absolute;left:90px;width:850px;top:0;height:0}
.cm{position:absolute;left:0;bottom:0;display:flex;align-items:center;gap:26px;padding:24px 40px 26px 24px;border-radius:40px;max-width:850px}
.cm .av,.box .av{width:92px;height:92px;border-radius:50%;flex:none;background:#3A2E28;display:flex;align-items:flex-end;justify-content:center;overflow:hidden}
.cm .av svg,.box .av svg{width:74%;height:74%}
.cm .lb{display:block;font:500 30px/1.1 Inter,sans-serif;letter-spacing:1px;color:#E8D9C6}
.cm .tx{display:block;font:500 50px/1.12 PJS,sans-serif;letter-spacing:-.5px;color:#FFF4E4;margin-top:6px;white-space:nowrap}
.box{position:absolute;left:90px;width:850px;top:1286px;padding:22px 34px 24px 22px;border-radius:44px}
.box .rw{display:flex;align-items:center;gap:24px}
.box .ph{flex:1;font:400 40px/1 Inter,sans-serif;color:#E8D9C6;white-space:nowrap}
.box .po{font:600 40px/1 Inter,sans-serif;color:#FFB65C;display:inline-block}
#ctx{color:#FFF4E4;font-weight:500}#ccar{color:#FFB65C;font-weight:300;margin-left:2px}
.box .ci{display:block;font:600 44px/1 Inter,sans-serif;letter-spacing:1px;color:#FFF4E4;margin:20px 0 4px;text-align:center;white-space:nowrap}
.cap{position:absolute;left:0;right:0;z-index:7;display:flex;justify-content:center;visibility:hidden}
.cap .rb{display:flex;gap:0 16px;padding:22px 36px 24px;border-radius:26px;background:rgba(16,11,9,.86)}
.cap .cw{font:600 58px/1.1 Inter,sans-serif;letter-spacing:-.3px;color:#FFF4E4;opacity:.38;display:inline-block;white-space:nowrap}
#grain{position:absolute;inset:-50%;opacity:.05;mix-blend-mode:overlay;pointer-events:none;z-index:8;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' seed='7'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>")}
#vig{position:absolute;inset:0;z-index:1;background:radial-gradient(120% 85% at 50% 46%,transparent 58%,rgba(0,0,0,.42))}"""

SIL = '<svg viewBox="0 0 24 24"><circle cx="12" cy="8.6" r="4.4" fill="#9C8A7C"/><path d="M3 24c0-5.2 4-8.6 9-8.6s9 3.4 9 8.6z" fill="#9C8A7C"/></svg>'
LOCK = '<svg viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2.4" fill="#E8D9C6"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5" fill="none" stroke="#E8D9C6" stroke-width="2.2"/></svg>'
TYPED = "mango, chilli, tequila"

def html():
    shadow = lambda g: f"0 0 0 {g['b']}px #2B2624, 0 0 0 3000px #120D0B"
    parts = ['<video id="plate" class="clip" src="assets/bar.mp4" data-start="0" data-duration="%s" muted playsinline></video>' % END, '<div id="vig"></div>']
    parts.append(f'<div id="hole" style="left:{P1["x"]}px;top:{P1["y"]}px;width:{P1["w"]}px;height:{P1["h"]}px;border-radius:{P1["r"]}px;box-shadow:{shadow(P1)}">'
                 f'<div id="ldw" class="scr"><video id="ld" class="clip scr" src="assets/phone_load.mp4" data-start="0" data-duration="1.4" muted playsinline></video></div><div class="isl"></div></div>')
    parts.append(f'<div class="lay" id="urll" style="visibility:visible;z-index:6"><div class="url glass">{LOCK}elixiary.com/the-bar</div></div>')
    parts.append('<div class="lay" id="hook" style="visibility:visible;z-index:6"><div class="hook glass">' + "".join(f'<span class="r {c}">{t}</span>' for t, c in HOOK) + '</div></div>')
    parts.append(f'<div class="lay" id="feedl" style="z-index:6"><div class="feed" style="top:1450px"><div class="cm glass" id="cm1"><div class="av">{SIL}</div><div><span class="lb">new comment</span><span class="tx">pomegranate, cinnamon, gin</span></div></div></div></div>')
    parts.append('<div class="lay" id="yours" style="z-index:6"><div class="badge glass"><span>Your <b>drink</b><i>·</i>Your <b>seat</b></span></div></div>')
    parts.append(f'<div class="lay" id="cbl" style="z-index:6"><div class="box glass" id="cbox"><div class="rw"><div class="av">{SIL}</div><span class="ph"><span id="cph">Add a comment…</span><span id="ctx"></span><span id="ccar">|</span></span><span class="po">Post</span></div></div></div>')
    parts.append('<div class="lay" id="week" style="z-index:6"><div class="badge cr glass"><img src="assets/crown.png"><span>Week ends <b>Sunday</b></span></div></div>')
    parts.append('<div class="lay" id="ask1" style="z-index:6"><div class="ask glass"><span class="r">Your seat\'s</span><span class="r hot">still empty.</span></div></div>')
    parts.append('<div class="lay" id="ask2" style="z-index:6"><div class="ask glass"><span class="r hot">What\'s in yours?</span></div></div>')
    parts.append(f'<div class="lay" id="cta" style="z-index:6"><div class="box glass"><div class="rw"><div class="av">{SIL}</div><span class="ph">Add a comment…</span><span class="po">Post</span></div><span class="ci">COMMENT YOUR INGREDIENTS</span></div></div>')
    parts.append('<div id="grain"></div>')
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAPY.get(c["lid"], CAP_Y)}px"><div class="rb glass">' + "".join(f'<span class="cw{" hot" if x["hot"] else ""}">{x["w"]}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    W = dict(NET1=NET1, REAL2=REAL2, COMM3=COMM3, DRINK4=DRINK4, SEAT4=SEAT4, COMM5=COMM5, AND5=AND5, SEAT5=SEAT5, HERE5=HERE5,
             SUN6=SUN6, CROWN6=CROWN6, YOUR7=YOUR7, WHATS7=WHATS7, YOURS7=YOURS7, CUT1=CUT1, CUT2=CUT2,
             C2=C("s02"), C3=C("s03"), C4=C("s04"), C5=C("s05"), C6=C("s06"), C7=C("s07"), LOGO=LOGO_T, END=END)
    G = lambda g: dict(left=g["x"], top=g["y"], width=g["w"], height=g["h"], borderRadius=g["r"], boxShadow=shadow(g))
    js = """
const tl = gsap.timeline({paused: true});
const W = %s, CAPS = %s, P1 = %s, FULL = %s, END = W.END;
const EO = 'expo.out', EIN = 'power3.in';
const $ = s => document.querySelector(s), lay = id => document.getElementById(id);
const show = (el, t0, t1) => { tl.set(el, {visibility: 'visible'}, Math.max(0, t0)); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1); };
gsap.set('#ldw', {autoAlpha: 1});
// s01: the real page loads in the phone (frame 0 moving: the site's spinner), the bar appears, the screen shows the live plate,
// then the screen opens to full frame (the plate is the same camera underneath: no seam)
tl.to('#ldw', {autoAlpha: 0, duration: 0.3, ease: 'power1.inOut'}, 1.0);
tl.to('#hole', {...FULL, duration: 0.8, ease: 'power3.inOut'}, 1.22);
tl.to('#hole .isl', {autoAlpha: 0, duration: 0.25}, 1.22);   // the island goes with the phone
tl.to('#urll .url', {y: 40, autoAlpha: 0, duration: 0.3, ease: EIN}, 1.2);
show(lay('urll'), 0, 1.55);
tl.fromTo('#hook .hook', {y: 22}, {y: 0, duration: 1.0, ease: 'power2.out', immediateRender: false}, 0);
tl.fromTo('#hook .r.hot', {scale: 0.92, transformOrigin: '0%% 80%%'}, {scale: 1, duration: 0.5, ease: EO, immediateRender: false}, W.NET1 - 0.04);
tl.to('#hook .hook', {y: -60, scale: 0.94, autoAlpha: 0, filter: 'blur(10px)', duration: 0.34, ease: EIN}, W.C2 - 0.05);
show(lay('hook'), 0, W.C2 + 0.32);
// s03: one comment pops in (no handle)
show(lay('feedl'), W.COMM3 - 0.3, W.C4 + 0.35);
tl.fromTo('#cm1', {y: 40, scale: 0.92, autoAlpha: 0, transformOrigin: '0%% 100%%'}, {y: 0, scale: 1, autoAlpha: 1, duration: 0.42, ease: 'back.out(1.6)', immediateRender: false}, W.COMM3 - 0.3);
tl.to('#cm1', {y: 60, autoAlpha: 0, duration: 0.3, ease: EIN}, W.C4);
// s04: Your drink · Your seat
show(lay('yours'), W.DRINK4 - 0.15, W.C5 + 0.05);
tl.fromTo('#yours .badge', {y: -40, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.45, ease: EO, immediateRender: false}, W.DRINK4 - 0.15);
tl.fromTo('#yours .badge b', {display: 'inline-block', scale: 0.85}, {scale: 1, duration: 0.45, ease: 'back.out(2)', immediateRender: false, stagger: W.SEAT4 - W.DRINK4}, W.DRINK4 - 0.05);
tl.to('#yours .badge', {y: -60, autoAlpha: 0, duration: 0.26, ease: EIN}, W.C5 - 0.25);
// s05 (owner v3): commenting on the reel. An Instagram-style comment box (same glass as the s07 CTA): the placeholder gives way
// to "mango, chilli, tequila" typed letter by letter, Post is tapped, the box lifts away and the camera lands on the regulars' seats
const TYPED = "mango, chilli, tequila", ctx = $('#ctx'), car = $('#ccar');
show(lay('cbl'), W.C5 - 0.1, W.SEAT5 + 0.35);
gsap.set(car, {autoAlpha: 0});
tl.fromTo('#cbox', {y: 50, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.42, ease: EO, immediateRender: false}, W.C5 - 0.1);
tl.set('#cph', {display: 'none'}, W.COMM5 + 0.25); tl.set(car, {autoAlpha: 1}, W.COMM5 + 0.25);
const tstep = (W.AND5 - 0.3 - (W.COMM5 + 0.3)) / TYPED.length;
for (let k = 1; k <= TYPED.length; k++) tl.set(ctx, {textContent: TYPED.slice(0, k)}, W.COMM5 + 0.3 + (k - 1) * tstep);
tl.set(car, {autoAlpha: 0}, W.AND5 - 0.12);
tl.to('#cbox .po', {scale: 0.82, duration: 0.08, ease: 'power2.out'}, W.AND5 - 0.12);              // Post tap
tl.to('#cbox .po', {scale: 1.12, duration: 0.18, ease: 'back.out(3)'}, W.AND5 - 0.04);
tl.to('#cbox', {scale: 0.97, duration: 0.08, ease: 'power2.out', transformOrigin: '50%% 50%%'}, W.AND5 - 0.12);
tl.to('#cbox', {scale: 1, duration: 0.2, ease: EO}, W.AND5 - 0.04);
tl.to('#cbox', {y: -80, autoAlpha: 0, duration: 0.35, ease: EIN}, W.SEAT5 - 0.05);
// s06: the crown badge
show(lay('week'), W.SUN6 - 0.20, W.CUT1);
tl.fromTo('#week .badge', {y: -40, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.45, ease: EO, immediateRender: false}, W.SUN6 - 0.20);
tl.fromTo('#week .badge img', {rotation: -14, y: -30}, {rotation: 0, y: 0, duration: 0.5, ease: 'back.out(2)', immediateRender: false}, W.SUN6 - 0.1);
tl.to('#week .badge img', {scale: 1.18, duration: 0.12, ease: 'power2.out'}, W.CROWN6 - 0.04);
tl.to('#week .badge img', {scale: 1, duration: 0.4, ease: 'back.out(2.4)'}, W.CROWN6 + 0.08);
// s07: the empty chair (cut), then Marlow (cut on "What's"); the CTA box holds to the end
show(lay('ask1'), W.CUT1, W.CUT2);
tl.fromTo('#ask1 .ask', {y: 50, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.45, ease: EO, immediateRender: false}, W.CUT1);
tl.fromTo('#ask1 .r.hot', {autoAlpha: 0, y: 16}, {autoAlpha: 1, y: 0, duration: 0.35, ease: EO, immediateRender: false}, W.YOUR7 + 0.5);
show(lay('ask2'), W.CUT2, END + 1);
tl.fromTo('#ask2 .r', {scale: 0.9, transformOrigin: '50%% 70%%'}, {scale: 1, duration: 0.5, ease: EO, immediateRender: false}, W.CUT2);
show(lay('cta'), W.CUT2, END + 1);
tl.fromTo('#cta .box', {y: 40, autoAlpha: 0}, {y: 0, autoAlpha: 1, duration: 0.45, ease: EO, immediateRender: false}, W.CUT2);
tl.fromTo('#cta .po', {opacity: 0.5}, {opacity: 1, duration: 0.3, ease: 'power1.out', immediateRender: false}, W.YOURS7);
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) { const el = document.getElementById(c.id), ws = el.querySelectorAll('.cw'), rb = el.querySelector('.rb');
  show(el, c.t0, c.t1);
  tl.fromTo(rb, {y: 10}, {y: 0, duration: 0.18, ease: EO, immediateRender: false}, c.t0);
  c.words.forEach((w, i) => { const x = ws[i], t = Math.max(c.t0, w.s - 0.05);
    tl.to(x, {opacity: 1, color: '#FFB65C', duration: 0.08, ease: 'power2.out'}, t);
    if (!w.hot) tl.to(x, {color: '#FFF4E4', duration: 0.2, ease: 'power1.out'}, Math.max(t + 0.1, w.e)); }); }
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (json.dumps(W), json.dumps(CAPS), json.dumps(G(P1)), json.dumps(G(FULL)))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>047 the bar day 3</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{END}">
{chr(10).join(parts)}
{caps}
</div>
<script>document.fonts.ready.then(() => {{ {js} }});</script>
</body></html>"""

def phone():   # the real page loading (CDP screencast: spinner -> bar)
    assert PHF and os.path.isdir(PHF), "set PHONE_FRAMES to the capture_phone.cjs folder"
    from PIL import Image
    tms = json.load(open(os.path.join(PHF, "load/times.json"))); t0 = tms[0][1]; tmp = os.path.join(PHF, "seq"); os.makedirs(tmp, exist_ok=True)
    LOAD0 = float(os.environ.get("PHONE_LOAD0", 0.85))   # take 2026-11-24 17:5x: the bar appears 1.40-1.65 s after navigation
    for n in range(int(1.4 * FPS)):
        k = min(tms, key=lambda q: abs(q[1] - t0 - (LOAD0 + n / FPS)))[0]
        Image.open(os.path.join(PHF, f"load/l{k:04d}.jpg")).convert("RGB").resize((780, 1688)).save(os.path.join(tmp, f"p{n:04d}.png"))
    run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i", os.path.join(tmp, "p%04d.png"), "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-crf", "14", "-g", "1", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", os.path.join(HERE, "clips/phone_load.mp4")])
    shutil.rmtree(tmp)

HOLD = int(os.environ.get("BAR_HOLD", 9999))
def plate():
    assert SCR and os.path.isdir(SCR), 'set BAR_FRAMES to the capture folder'
    import numpy as np
    from PIL import Image
    tmp = os.path.join(SCR, "..", "blend"); os.makedirs(tmp, exist_ok=True)
    for n in range(int(round(END * FPS))):
        subs = sorted(glob.glob(os.path.join(SCR, f"f{min(n, HOLD):05d}_*.png"))); assert subs, f"missing captured frame {n}"
        acc = None
        for s in subs:
            a = np.asarray(Image.open(s).convert("RGB"), dtype=np.float32); acc = a if acc is None else acc + a
        Image.fromarray(np.clip(acc / len(subs) + 0.5, 0, 255).astype(np.uint8)).save(os.path.join(tmp, f"b{n:05d}.png"))
    os.makedirs(os.path.join(HERE, "clips"), exist_ok=True)
    run(["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i", os.path.join(tmp, "b%05d.png"), "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-crf", "15", "-g", "1", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", os.path.join(HERE, "clips/bar.mp4")])
    shutil.rmtree(tmp)

def build():
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(sorted(glob.glob(os.path.expanduser("~/.npm/_npx/*/node_modules/hyperframes/dist/vendor/npm/gsap@*/dist/gsap.min.js")))[0], a)
    for f in ("PlusJakartaSans-latin.woff2", "Inter-latin.woff2"): shutil.copy(os.path.join(FONTS, f), a)
    shutil.copy(os.path.join(HERE, "img/el/crown.png"), a)
    for f in ("bar.mp4", "phone_load.mp4"): shutil.copy(os.path.join(HERE, "clips", f), a)
    page = html(); open(os.path.join(comp, "index.html"), "w").write(page)
    missing = sorted({m for m in re.findall(r'src="assets/([^"]+)"', page) if not os.path.exists(os.path.join(a, m))})
    if missing: sys.exit("missing assets: " + ", ".join(missing))

SFX = [
  (0.02, f"{FK}/elx-glass-clink.wav", -16),                       # hook transient
  (1.22, f"{FK}/elx-bar-cheer.wav", -24),                         # the screen opens: into the room
  (COMM3 - 0.3, f"{FK}/elx-msg-pop.wav", -18),                    # the comment pops in
  (DRINK4 - 0.15, f"{FK}/elx-ice-clink.wav", -18),                # Your drink · Your seat
  (COMM5 + 0.3, f"{FK}/phone-typing.wav", -24),                  # "mango, chilli, tequila" typed
  (AND5 - 0.12, f"{FK}/elx-msg-pop.wav", -20),                   # Post
  (SUN6 - 0.20, f"{FK}/elx-page-flip.wav", -20),                  # crown badge
  (CROWN6 - 0.04, f"{FK}/elx-pub-bell.wav", -12),                 # PEAK: the crown
  (CUT1, f"{FK}/elx-light-switch.wav", -22),                      # the empty seat lit
  (CUT2, f"{FK}/elx-bottle-set.wav", -20),                        # Marlow
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), LOGO_DB),
]
M0 = round(B["s01"][1] + 0.1, 3)
MF = round(19.04 - (CROWN6 - M0), 3)
MUSIC = [(M0, C("s03"), -18), (C("s03"), C("s04") - 0.62, -15), (C("s04") - 0.62, C("s04") + 0.1, -40), (C("s04") + 0.1, C("s05"), -14),   # designed dip before the payoff (AU3)
         (C("s05"), C("s06"), -13), (C("s06"), CROWN6, -12), (CROWN6, C("s07"), -6), (C("s07"), LOGO_T, -11)]
XF = 0.08
def cues():
    VOGAIN = {"s01": -1.0, "s05": -2.0, "s06": 3.0, "s07": 3.0}   # s05 -2: keeps the loudest 3 s on the crown (AU4)
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": VOGAIN.get(x["id"], 0), "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t3-generator-upbeat.mp3")
    for i, (a0, a1, v) in enumerate(MUSIC):
        first, last = i == 0, i == len(MUSIC) - 1
        s0 = a0 if first else a0 - XF / 2; s1 = min(a1, UNTIL) if last else a1 + XF / 2
        c.append({"file": mf, "t": round(s0, 3), "from": round(MF + s0 - M0, 3), "dur": round(s1 - s0, 3), "vol": v,
                  "fade_in": 0.05 if first else XF, "fade_out": 0.04 if last else XF, "bus": "music"})
    c += [{"file": f, "t": round(t, 3), "vol": v, "bus": "sfx"} for t, f, v in SFX if t < UNTIL]
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True); json.dump(c, open(os.path.join(out, "cues.json"), "w"), indent=1); return out

def capv(f):
    t = f + ".cap.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", f, "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "16", "-maxrate", "20M", "-bufsize", "40M",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-c:a", "copy", "-movflags", "+faststart", t])
    os.replace(t, f)

def run(cmd, **k):
    print("$", " ".join(cmd[:6]), flush=True); r = subprocess.run(cmd, **k); r.check_returncode(); return r

if __name__ == "__main__":
    if "--phone" in sys.argv: phone()
    if "--plate" in sys.argv: plate()
    build()
    if "--snap" in sys.argv:
        run(["npx", "-y", "hyperframes@0.8.106", "snapshot", "comp", "--at", sys.argv[sys.argv.index("--snap") + 1], "-o", "snaps"], cwd=HERE); sys.exit()
    out = cues()
    if "--no-render" in sys.argv: sys.exit()
    if os.path.exists(os.path.join(out, "final.mp4")): os.remove(os.path.join(out, "final.mp4"))
    run(["npx", "-y", "hyperframes@0.8.106", "render", "comp", "-f", "30", "-q", "delivery", "--workers", "3", "-o", os.path.join(out, "video.mp4")], cwd=HERE)
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", HERE, "--duration", str(UNTIL), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.move(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0"])
    capv(os.path.join(out, "final.mp4"))
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
