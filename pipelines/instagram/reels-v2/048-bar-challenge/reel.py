#!/usr/bin/env python3
"""reel.py [--plate] [--snap t1,t2] [--no-render]: build 048 The Bar, "Say less" (dialogue story) in HyperFrames (adapted from 047).

PICTURE = REAL camera shots through the live WebGL bar (capture_bar.cjs: 14 shots with cuts, read-only, clearance logged per
frame). The live scene's own loop is the story: a guest walks up to the counter, Marlow walks over, holds still, works a
jigger/shaker and pours. Nothing is placed in the room; every word is a screen-layer glass panel (no borders):
  speech bubbles (speaker label + words lit on the voice stamps), placed near the speaker's tracked head (tracks from capture),
  two recipe cards (exact values from the live recipe pages, read 2026-11-25), the phone screen (the plate shrinks into a
  device frame = 047's hole trick in reverse), the crown badge, the comment box CTA.
  --plate  blend the captured sub-frames (BAR_FRAMES dir) into clips/bar.mp4 (all-intra) first.
Audio: Kokoro (af_bella, am_puck, bm_george) + music t3 + bar foley -> cues -> audio_balance --fix -> mix.py (ride, AU7)."""
import json, os, re, shutil, subprocess, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
FONTS = os.path.join(HERE, "..", "001-negroni", "samples", "shared", "fonts")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
SCR = os.environ.get("BAR_FRAMES", "")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
LINES = json.load(open(os.path.join(HERE, "vo/lines.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
FPS = 30
LOGO_DB = float(os.environ.get("BAR_LOGO_DB", -13))
LOGO_T = round(B["m07"][1] + 0.45, 3)
END = TL["duration"]
def stamps(lid):   # the script's words of a line on whisper's stamps (by index when whisper heard the same count, else spread by time)
    text = next(l["text"] for l in LINES if l["id"] == lid); toks = [t for t in re.findall(r"[\w'-]+", text)]
    ws = [x for x in TL["words"] if x.get("line") == lid]
    if len(ws) == len(toks): return [(t, q["s"], q["e"]) for t, q in zip(toks, ws)]
    s0, s1 = B[lid]; d = (s1 - s0) / len(toks); return [(t, round(s0 + i * d, 3), round(s0 + (i + 1) * d, 3)) for i, t in enumerate(toks)]
def w(lid, word, n=1):
    ws = [x for x in stamps(lid) if x[0].lower() == word]
    return ws[n - 1][1]
CROWN = w("m05", "crown"); SUN = w("m05", "sunday"); COMM7 = w("m07", "comment")
PH0, PH1 = 16.75, 20.85     # phone beat: the plate shrinks into a phone screen (m04), opens again at the crown cut
TRK = {}
for f in glob.glob(os.path.join(HERE, "tracks*.json")): TRK.update({int(k): v for k, v in json.load(open(f)).items()})

# ---- speech bubbles: one per line, placed by the speaker's tracked head (median over the line), else a default slot
SPK = {"c01": "c1", "c02": "c1", "c03": "c2"}
LABEL = {"c1": "Customer", "c2": "Customer", "m": "Marlow"}
def place(lid):
    who = SPK.get(lid, "m"); s, e = B[lid]; pts = []
    for n in range(int(s * FPS), int(e * FPS)):
        t = TRK.get(n, {}).get(who)
        if t and t[2] and 60 < t[0] < 1020 and 120 < t[1] < 1700: pts.append(t)
    if lid == "m07": return who, 540, 930, "fixed"   # v2 fix: under his face in the close-up, over the counter in the room shot
    if lid in ("m03", "m04", "m05") or len(pts) < 5:   # wide shots / phone / crown: Marlow speaks over the room, bubble at the top
        return who, 540, 300, "top"
    pts.sort(key=lambda p: p[0]); x = pts[len(pts) // 2][0]; pts.sort(key=lambda p: p[1]); y = pts[len(pts) // 2][1]
    return who, x, y, "head"
def bubbles():
    out = []
    for l in LINES:
        lid = l["id"]; st = stamps(lid)
        toks = [t for t in re.findall(r"\S+", l["text"].replace("...", "…")) if re.search(r"\w", t)]
        if lid == "m01" and not toks[0].startswith("…"): toks[0] = "…" + toks[0]   # script text "…Say less." (the ellipsis is not voiced)
        assert len(toks) == len(st), (lid, toks, st)
        ws = [{"s": q[1], "e": q[2]} for q in st]
        who, x, y, mode = place(lid)
        out.append({"id": "b_" + lid, "lid": lid, "who": who, "label": LABEL[who], "x": x, "y": y, "mode": mode,
                    "t0": round(B[lid][0] - 0.12, 3), "t1": round(B[lid][1] + 0.45, 3),
                    "words": [{"w": t, "s": q["s"], "e": q["e"]} for t, q in zip(toks, ws)]})
    for i, b in enumerate(out[:-1]): b["t1"] = round(min(b["t1"], out[i + 1]["t0"] - 0.02), 3)
    for b in out:   # v2: a speech block never sits under a recipe card
        for c in CARDS:
            if b["t0"] < c["t0"] < b["t1"]: b["t1"] = c["t0"]
    out[0]["t0"] = 0.0
    out[-1]["t1"] = round(LOGO_T - 0.05, 3)   # v2: the closing logo takes the frame
    return out

CARDS = [   # exact values from the live recipe pages (elixiary.com/the-bar, read 2026-11-25); titled by the order, no handles
  {"id": "card1", "t0": 4.3, "t1": 7.45, "order": "vodka, beer, Jägermeister", "glass": "Highball",
   "rows": [("25 ml", "vodka"), ("20 ml", "Jägermeister"), ("15 ml", "fresh lemon juice"), ("10 ml", "simple syrup"), ("100 ml", "lager, to top")]},
  {"id": "card2", "t0": 11.55, "t1": 13.35, "order": "peach, carrot", "glass": "Coupe",
   "rows": [("45 ml", "gin"), ("25 ml", "peach purée"), ("25 ml", "fresh-pressed carrot juice"), ("20 ml", "fresh lemon juice"), ("15 ml", "simple syrup")]},
]
BUB = bubbles()

# ---- v2 look (owner 2026-11-25: "change the whole style"): flat Elixiary brand colour blocks + kinetic type. No glass, no blur,
# no dimmed-until-spoken rail, no PJS/Inter. Palette from the brand (credits.md): logo green #0F392A (elixiary_logo.png),
# gold #F5BB47 and amber #E08906 (elixiary.com --accent-warm), navy #0B111E (elixiary.com --background), off-white #FAFAFA.
# Type: Anton (display, uppercase) + Bricolage Grotesque (labels, card rows). Motion: words SLAM in on their stamp (step, no fade),
# blocks wipe in with clip-path and leave with a hard swipe; hard offset shadows (no blur).
GREEN, GOLD, AMBER, NAVY, WHITE = "#0F392A", "#F5BB47", "#E08906", "#0B111E", "#FAFAFA"
CSS = """@font-face{font-family:Anton;src:url(assets/Anton.woff2) format('woff2');font-display:block}
@font-face{font-family:Brico;src:url(assets/BricolageGrotesque.woff2) format('woff2');font-weight:200 800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0B111E}
#plate{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
#hole{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;z-index:2}
#hole video{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;transform-origin:0 0}
.lay{position:absolute;inset:0;visibility:hidden;pointer-events:none;z-index:6}
.sp{position:absolute;max-width:860px;visibility:hidden;z-index:7}
.sp .tag{display:inline-block;font:800 34px/1 Brico,sans-serif;letter-spacing:1px;text-transform:uppercase;padding:14px 22px 12px;transform:rotate(-3deg) translateY(14px);position:relative;z-index:2}
.sp.c .tag{background:#F5BB47;color:#0B111E}.sp.m .tag{background:#0F392A;color:#FAFAFA}
.sp .blk{padding:22px 30px 24px;box-shadow:10px 10px 0 #0B111E}
.sp.c .blk{background:#FAFAFA}.sp.m .blk{background:#0F392A}
.sp .tx{display:flex;flex-wrap:wrap;gap:6px 16px}
.sp .cw{font:400 66px/1.1 Anton,sans-serif;text-transform:uppercase;letter-spacing:.5px;visibility:hidden;display:inline-block}
.sp.c .cw{color:#0B111E}.sp.m .cw{color:#FAFAFA}.sp .cw.k{color:#0F392A;text-decoration:underline 6px #F5BB47;text-underline-offset:6px}.sp.m .cw.k{color:#F5BB47}
.card{position:absolute;left:100px;right:100px;top:520px;background:#0F392A;box-shadow:14px 14px 0 #F5BB47;transform:rotate(-2deg)}
.card .hd{background:#F5BB47;padding:18px 34px 16px;display:flex;justify-content:space-between;align-items:baseline}
.card .hd b{font:400 64px/1 Anton,sans-serif;color:#0B111E;text-transform:uppercase}
.card .hd i{font:800 30px/1 Brico,sans-serif;font-style:normal;color:#0B111E;text-transform:uppercase;letter-spacing:1px}
.card .o{display:block;font:700 38px/1.1 Brico,sans-serif;color:#F5BB47;padding:22px 34px 6px;text-transform:uppercase;letter-spacing:.5px}
.card .rws{padding:4px 34px 30px}
.card .rw{display:flex;gap:22px;align-items:baseline;padding:8px 0;border-top:3px solid rgba(250,250,250,.14)}
.card .q{width:200px;flex:none;font:400 58px/1 Anton,sans-serif;color:#F5BB47}
.card .n{font:600 42px/1.1 Brico,sans-serif;color:#FAFAFA}
.url{position:absolute;left:0;right:0;margin:auto;width:fit-content;top:1405px;white-space:nowrap;padding:16px 30px;background:#F5BB47;
  font:400 56px/1 Anton,sans-serif;color:#0B111E;box-shadow:8px 8px 0 #0B111E;transform:rotate(-2deg)}
.stamp{position:absolute;left:0;right:0;margin:auto;width:fit-content;top:1150px;display:flex;align-items:center;gap:18px;background:#F5BB47;padding:16px 34px 16px 20px;box-shadow:10px 10px 0 #0F392A;transform:rotate(3deg)}
.stamp img{height:104px;display:block}.stamp span{font:400 64px/1 Anton,sans-serif;color:#0B111E;text-transform:uppercase}
.cta{position:absolute;left:90px;width:820px;top:1335px}
.cta .bar{background:#0F392A;padding:24px 34px;display:flex;align-items:center;justify-content:space-between;box-shadow:12px 12px 0 #F5BB47}
.cta .bar b{font:400 76px/1 Anton,sans-serif;color:#FAFAFA;text-transform:uppercase}
.cta .bar span{font:400 64px/1 Anton,sans-serif}
.logo{position:absolute;left:0;right:0;margin:auto;top:560px;width:560px;height:560px;z-index:9;visibility:hidden}
.logo img{width:100%;height:100%;display:block}
#endc{position:absolute;inset:0;background:#0F392A;z-index:5;visibility:hidden}
#flash{position:absolute;inset:0;background:#F5BB47;z-index:5;opacity:0;pointer-events:none}
#grain{position:absolute;inset:-50%;opacity:.05;mix-blend-mode:overlay;pointer-events:none;z-index:8;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' seed='7'/></filter><rect width='240' height='240' filter='url(%23n)'/></svg>")}"""
KEYW = {"c01": {"vodka,", "beer…", "jägermeister?"}, "c03": {"peach.", "carrot."}, "m01": {"less."}, "m02": {"less."}, "m03": {"comment"},
        "m04": {"name,", "seat"}, "m05": {"crown."}, "m06": {"having?"}, "m07": {"recipe", "name,"}}
PH = dict(x=286, y=290, w=508, h=1100)   # phone screen rect (390:844 like 047's phone)

def html():
    parts = ['<div id="hole"><video id="plate" class="clip" src="assets/bar.mp4" data-start="0" data-duration="%s" muted playsinline></video></div>' % END, '<div id="flash"></div>']
    for c in CARDS:
        rows = "".join(f'<div class="rw"><span class="q">{q}</span><span class="n">{n}</span></div>' for q, n in c["rows"])
        parts.append(f'<div class="lay" id="{c["id"]}"><div class="card"><div class="hd"><b>{c["glass"]}</b><i>recipe</i></div><span class="o">{c["order"]}</span><div class="rws">{rows}</div></div></div>')
    parts.append('<div class="lay" id="urll"><div class="url">ELIXIARY.COM/THE-BAR</div></div>')
    parts.append('<div class="lay" id="crown"><div class="stamp"><img src="assets/crown.png"><span>Sunday’s crown</span></div></div>')
    parts.append('<div class="lay" id="cta"><div class="cta"><div class="bar"><b>Comment yours</b><span>👇</span></div></div></div>')
    parts.append('<div id="endc"></div><div class="logo" id="logo"><img src="assets/logo.png"></div>')
    for b in BUB:
        style = "left:0;right:0;margin:0 auto;width:fit-content;top:250px" if b["mode"] == "top" else (f"left:0;right:0;margin:0 auto;width:fit-content;top:{b['y']}px" if b["mode"] == "fixed" else "left:0;top:0")
        name = {"c1": "Customer", "c2": "Customer", "m": "Marlow"}[b["who"]]
        parts.append(f'<div class="sp {"m" if b["who"] == "m" else "c"}" id="{b["id"]}" style="{style}"><span class="tag">{name}</span><div class="blk"><div class="tx">' +
                     "".join(f'<span class="cw{" k" if x["w"].lower() in KEYW.get(b["lid"], ()) else ""}">{x["w"]}</span>' for x in b["words"]) + '</div></div></div>')
    parts.append('<div id="grain"></div>')
    W = dict(PH0=PH0, PH1=PH1, CROWN=CROWN, SUN=SUN, COMM7=COMM7, END=END, LOGO=LOGO_T)
    js = """
const tl = gsap.timeline({paused: true});
const W = %s, BUB = %s, CARDS = %s, PH = %s, END = W.END;
const show = (el, t0, t1) => { tl.set(el, {visibility: 'visible'}, Math.max(0, t0)); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1); };
// speech: brand-colour name tag + flat block; the block wipes open left->right, each word SLAMS in on its stamp (no pre-shown text)
for (const b of BUB) { const el = document.getElementById(b.id), ws = el.querySelectorAll('.cw'), blk = el.querySelector('.blk'), tag = el.querySelector('.tag');
  if (b.mode === 'head') { const r = el.getBoundingClientRect(), wd = r.width, ht = r.height;
    let x = Math.min(940 - wd, Math.max(90, b.x - wd / 2)), y = b.y - ht - 40; if (y < 240) y = Math.min(1480 - ht, b.y + 330);
    y = Math.max(240, Math.min(1480 - ht, y)); gsap.set(el, {left: x, top: y}); }
  show(el, b.t0, b.t1);
  tl.fromTo(tag, {y: -40, rotation: -12}, {y: 0, rotation: -3, duration: 0.22, ease: 'back.out(3)', immediateRender: false}, b.t0);
  tl.fromTo(blk, {clipPath: 'inset(0 100%% 0 0)'}, {clipPath: 'inset(0 0%% 0 0)', duration: 0.2, ease: 'power4.out', immediateRender: false}, b.t0 + 0.03);
  b.words.forEach((w, i) => { const x = ws[i], t = Math.max(b.t0 + 0.08, w.s - 0.04);
    tl.set(x, {visibility: 'visible'}, t);
    tl.fromTo(x, {y: 22, scale: 1.12}, {y: 0, scale: 1, duration: 0.14, ease: 'expo.out', immediateRender: false}, t); });
  if (b.t1 < END) tl.to(el, {clipPath: 'inset(0 0 0 100%%)', duration: 0.14, ease: 'power3.in'}, b.t1 - 0.14); }
// recipe cards: slam down from above with a tilt, header first, rows wipe in one by one, card swipes out left
for (const c of CARDS) { const el = document.getElementById(c.id), card = el.querySelector('.card'), rows = el.querySelectorAll('.rw');
  show(el, c.t0, c.t1);
  tl.fromTo(card, {y: -900, rotation: -9}, {y: 0, rotation: -2, duration: 0.32, ease: 'back.out(1.4)', immediateRender: false}, c.t0);
  tl.set('#flash', {opacity: 0.35}, c.t0 + 0.3); tl.to('#flash', {opacity: 0, duration: 0.18}, c.t0 + 0.31);
  const step = Math.min(0.5, (c.t1 - c.t0 - 0.7) / rows.length);
  rows.forEach((r, i) => tl.fromTo(r, {clipPath: 'inset(0 100%% 0 0)', x: -30}, {clipPath: 'inset(0 0%% 0 0)', x: 0, duration: 0.18, ease: 'power4.out', immediateRender: false}, c.t0 + 0.3 + i * step));
  tl.to(card, {clipPath: 'inset(0 0 0 100%%)', duration: 0.18, ease: 'power3.in'}, c.t1 - 0.18); }
// phone beat: the plate shrinks into a phone (green body, gold address slab)
const s = PH.h / 1920;
tl.to('#hole', {left: PH.x, top: PH.y, width: PH.w, height: PH.h, borderRadius: 56, boxShadow: '0 0 0 22px #0F392A, 18px 18px 0 22px #F5BB47', duration: 0.8, ease: 'power4.inOut'}, W.PH0);
tl.to('#hole video', {scale: s, x: -(1080 * s - PH.w) / 2, duration: 0.8, ease: 'power4.inOut'}, W.PH0);
tl.set('#hole', {left: 0, top: 0, width: 1080, height: 1920, borderRadius: 0, boxShadow: 'none'}, W.PH1);
tl.set('#hole video', {scale: 1, x: 0}, W.PH1);
tl.set('#flash', {opacity: 0.5}, W.PH1); tl.to('#flash', {opacity: 0, duration: 0.2}, W.PH1 + 0.02);
show(document.getElementById('urll'), W.PH0 + 0.5, W.PH1);
tl.fromTo('#urll .url', {scale: 1.35, rotation: -8}, {scale: 1, rotation: -2, duration: 0.25, ease: 'back.out(2)', immediateRender: false}, W.PH0 + 0.5);
// crown: a stamp (scale 2.4 -> 1, rotation 18 -> 3)
show(document.getElementById('crown'), W.SUN - 0.1, W.CROWN + 0.85);
tl.fromTo('#crown .stamp', {scale: 1.6, rotation: 14, autoAlpha: 0}, {scale: 1, rotation: 3, autoAlpha: 1, duration: 0.2, ease: 'power4.in', immediateRender: false}, W.SUN - 0.1);
tl.to('#crown .stamp', {scale: 1.07, duration: 0.08}, W.CROWN - 0.04); tl.to('#crown .stamp', {scale: 1, duration: 0.3, ease: 'back.out(3)'}, W.CROWN + 0.05);
// CTA slab
show(document.getElementById('cta'), W.COMM7 - 0.1, END + 1);
tl.fromTo('#cta .bar', {clipPath: 'inset(0 100%% 0 0)', y: 30}, {clipPath: 'inset(0 0%% 0 0)', y: 0, duration: 0.24, ease: 'power4.out', immediateRender: false}, W.COMM7 - 0.1);
tl.fromTo('#cta .bar span', {y: -20}, {y: 14, duration: 0.3, ease: 'sine.inOut', repeat: 7, yoyo: true, immediateRender: false}, W.COMM7 + 0.3);
// closing logo on the sonic logo: a flat brand-green end slate wipes over the frame (logo clear of Marlow), CTA stays on top
show(document.getElementById('endc'), W.LOGO - 0.05, END + 1);
tl.set('#cta .bar', {background: '#0B111E'}, W.LOGO - 0.05);   // the CTA bar turns navy on the green slate
tl.fromTo('#endc', {clipPath: 'inset(100%% 0 0 0)'}, {clipPath: 'inset(0%% 0 0 0)', duration: 0.25, ease: 'power4.out', immediateRender: false}, W.LOGO - 0.05);
show(document.getElementById('logo'), W.LOGO, END + 1);
tl.fromTo('#logo', {scale: 0.2, rotation: -40}, {scale: 1, rotation: 0, duration: 0.35, ease: 'back.out(2)', immediateRender: false}, W.LOGO);
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (json.dumps(W), json.dumps(BUB, ensure_ascii=False), json.dumps(CARDS, ensure_ascii=False), json.dumps(PH))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>048 say less v2</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{END}">
{chr(10).join(parts)}
</div>
<script>document.fonts.ready.then(() => {{ {js} }});</script>
</body></html>"""

def plate():
    assert SCR and os.path.isdir(SCR), 'set BAR_FRAMES to the capture folder'
    import numpy as np
    from PIL import Image
    tmp = os.path.join(SCR, "..", "blend"); os.makedirs(tmp, exist_ok=True)
    for n in range(int(round(END * FPS))):
        subs = sorted(glob.glob(os.path.join(SCR, f"f{n:05d}_*.png"))); assert subs, f"missing captured frame {n}"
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
    for f in ("Anton.woff2", "BricolageGrotesque.woff2"): shutil.copy(os.path.join(FONTS, f), a)
    shutil.copy(os.path.join(HERE, "../../../../elixiary_logo.png"), os.path.join(a, "logo.png"))
    shutil.copy(os.path.join(HERE, "img/el/crown.png"), a); shutil.copy(os.path.join(HERE, "clips/bar.mp4"), a)
    page = html(); open(os.path.join(comp, "index.html"), "w").write(page)

SFX = [
  (0.00, f"{FK}/elx-pub-chatter.wav", -30),            # room bed under the first scene
  (2.90, f"{FK}/record-silence.wav", -15),             # "freeze"
  (4.32, f"{FK}/elx-pour-splash.wav", -18),            # vodka, Jäger
  (5.05, f"{FK}/elx-ice-drop-glass.wav", -18),
  (5.70, f"{FK}/elx-bar-spoon-stir.wav", -20),
  (6.45, f"{FK}/elx-soda-fizz.wav", -18),              # lager on top
  (7.25, f"{FK}/elx-bottle-set.wav", -20),             # glass set down
  (8.50, f"{FK}/elx-sip.wav", -20),                    # sip (after "okay, that's good")
  (9.00, f"{FK}/elx-snap.wav", -22),                   # next customer
  (11.58, f"{FK}/elx-shaker-rattle.wav", -19),         # shake
  (12.50, f"{FK}/elx-pour-splash.wav", -19),           # into the coupe
  (13.40, f"{FK}/elx-bar-cheer.wav", -32),             # the whole bar
  (B["m04"][0] + 0.05, f"{FK}/elx-swirl.wav", -22),   # into the phone (after the designed breath before m04)
  (CROWN - 0.04, f"{FK}/elx-pub-bell.wav", -9),       # PEAK: the crown
  (23.75, f"{FK}/elx-rim-wipe-short.wav", -20),        # Marlow, glass in hand
  (COMM7 + 0.2, f"{FK}/phone-typing.wav", -26),        # comment box
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), LOGO_DB),
]
M0 = 0.0; MF = 4.0
MUSIC = [(0.0, 2.85, -17), (2.85, 4.25, -40), (4.25, 7.45, -14), (7.45, 11.5, -19), (11.5, 13.35, -14), (13.35, B["m03"][1] - 0.02, -17), (B["m03"][1] - 0.02, B["m04"][0] - 0.02, -45), (B["m04"][0] - 0.02, PH1, -17),   # designed breath before the reveal m04 (AU3 dip)
         (PH1, CROWN - 0.3, -14), (CROWN - 0.3, B["m06"][0] - 0.05, -6), (B["m06"][0] - 0.05, END, -16)]   # the crown is the loudest moment (AU4)
XF = 0.08
def cues():
    VOGAIN = {"m03": -2.5, "m04": -4.0, "m05": 2.0, "m06": 5.0, "m07": 4.0}   # the crown and the ask carry the loudest 3 s (AU4: 65-90 % of the runtime)
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": VOGAIN.get(x["id"], 0), "bus": "vo"} for x in TL["lines"]]
    mf = os.path.join(IG, "music/t3-generator-upbeat.mp3")
    for i, (a0, a1, v) in enumerate(MUSIC):
        first, last = i == 0, i == len(MUSIC) - 1
        s0 = a0 if first else a0 - XF / 2; s1 = a1 if last else a1 + XF / 2
        c.append({"file": mf, "t": round(s0, 3), "from": round(MF + s0 - M0, 3), "dur": round(s1 - s0, 3), "vol": v,
                  "fade_in": 0.05 if first else XF, "fade_out": 0.3 if last else XF, "bus": "music"})
    c += [{"file": f, "t": round(t, 3), "vol": v, "bus": "sfx"} for t, f, v in SFX if t < END]
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True); json.dump(c, open(os.path.join(out, "cues.json"), "w"), indent=1); return out

def capv(f):
    t = f + ".cap.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", f, "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "16", "-maxrate", "20M", "-bufsize", "40M",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-c:a", "copy", "-movflags", "+faststart", t])
    os.replace(t, f)

def run(cmd, **k):
    print("$", " ".join(cmd[:6]), flush=True); r = subprocess.run(cmd, **k); r.check_returncode(); return r

if __name__ == "__main__":
    if "--plate" in sys.argv: plate()
    build()
    if "--snap" in sys.argv:
        run(["npx", "-y", "hyperframes@0.8.106", "snapshot", "comp", "--at", sys.argv[sys.argv.index("--snap") + 1], "-o", "snaps"], cwd=HERE); sys.exit()
    out = cues()
    if "--no-render" in sys.argv: sys.exit()
    if os.path.exists(os.path.join(out, "final.mp4")): os.remove(os.path.join(out, "final.mp4"))
    run(["npx", "-y", "hyperframes@0.8.106", "render", "comp", "-f", "30", "-q", "delivery", "--workers", "3", "-o", os.path.join(out, "video.mp4")], cwd=HERE)
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", HERE, "--duration", str(END), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.move(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0"])
    capv(os.path.join(out, "final.mp4"))
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(END), "--breaths", str(round(B["m03"][1], 2))])
