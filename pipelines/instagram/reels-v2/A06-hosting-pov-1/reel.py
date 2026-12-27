#!/usr/bin/env python3
"""A06 Hosting POV No. 1: Whiskey Sours for 8, generated hands-only clips (owner 2026-12-27: "Generate the clips instead", test one reel)."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "app-engine"))
import engine

here = os.path.dirname(os.path.abspath(__file__))
css = open(os.path.join(here, "frames/frame.html")).read().split("<style>")[1].split("</style>")[0]
gaps = {"s02": 0.5, "s03": 0.45, "s04": 0.45, "s05": 0.5, "s06": 0.6}
if "--vo" in sys.argv or not os.path.exists(os.path.join(here, "vo/timeline.json")):
    engine.place_vo(here, gaps); sys.argv = [a for a in sys.argv if a != "--vo"]
T = engine.Timing(json.load(open(os.path.join(here, "vo/timeline.json"))))
END = T.tl["duration"]

# background edit: (clip, clip start s, reel t0, reel t1); a segment longer than the clip time left is slowed to fit
cut = [T.s("s02") - 0.15, T.s("s03") - 0.15, T.s("s04") - 0.15, T.s("s05") - 0.15, T.w("s05", "over")]
segs = [("c5", 0.0, 0.0, cut[0]), ("c1", 0.0, cut[0], cut[1]), ("c2", 0.3, cut[1], cut[2]),
        ("c3", 0.0, cut[2], cut[3]), ("c4", 0.0, cut[3], cut[4]), ("c5", 2.4, cut[4], END)]
bg = os.path.join(here, "img/clips/bg.mp4")
inputs, fl = [], []
for i, (c, cs, a, b) in enumerate(segs):
    d = b - a; avail = 5.2 - cs; k = max(1.0, d / avail)   # slow-down factor
    inputs += ["-ss", f"{cs}", "-t", f"{min(avail, d / k) + 0.05}", "-i", os.path.join(here, f"img/clips/{c}.mp4")]
    fl.append(f"[{i}:v]setpts={k:.4f}*(PTS-STARTPTS),fps=30,scale=1080:1920,trim=duration={d:.3f},setpts=PTS-STARTPTS[v{i}]")
fl.append("".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[out]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fl), "-map", "[out]", "-an", "-c:v", "libx264",
                "-crf", "16", "-pix_fmt", "yuv420p", "-g", "15", bg], check=True)


def layers(T):
    f = T.s("s06") - 0.25
    return [
        dict(id="bg", t0=0, html=f'<video id="bgv" class="clip bg" src="../img/clips/bg.mp4" muted playsinline data-start="0" data-duration="{END}"></video><div class="shade"></div>', z=0),
        dict(id="hk1", t0=0, t1=T.s("s02") - 0.1, inn="pop", o=(540, 400),
             html='<div class="h" style="top:270px;font-size:104px">Hosting<br><span style="color:var(--amber)">8 people.</span></div>', z=5),
        dict(id="hk2", t0=T.w("s01", "i"), t1=T.s("s02") - 0.1, inn="rise", o=(540, 640),
             html='<div class="h" style="top:540px;font-size:60px;font-weight:700">I batched the Whiskey Sours this morning.</div>', z=5),
        dict(id="t2", t0=T.s("s02"), t1=T.s("s03") - 0.1, inn="slide-l", html='<div class="tag" style="left:100px;top:270px">The night before</div>', z=5),
        dict(id="t3", t0=T.s("s03"), t1=T.s("s04") - 0.1, inn="slide-l", html='<div class="tag" style="left:100px;top:270px">That morning · 5 lemons</div>', z=5),
        dict(id="t3b", t0=T.w("s03", "225|two"), t1=T.s("s04") - 0.1, inn="stamp", o=(300, 420),
             html='<div class="h" style="top:350px;font-size:120px">≈225 ml</div>', z=5),
        dict(id="t4", t0=T.s("s04"), t1=T.s("s05") - 0.1, inn="slide-l", html='<div class="tag" style="left:100px;top:270px">Two bottles · into the fridge</div>', z=5),
        dict(id="card", t0=T.w("s04", "bottles"), t1=T.s("s05") - 0.1, inn="rise", o=(540, 700),
             html='<div class="card" style="left:150px;top:370px;width:780px"><img src="../img/scr/batch_card.png"></div>', z=6),
        dict(id="t5", t0=T.s("s05"), t1=f, inn="slide-l", html='<div class="tag" style="left:100px;top:270px">When guests arrive</div>', z=5),
        dict(id="t5b", t0=T.w("s05", "99|ninetynine|ninety"), t1=f, inn="stamp", o=(300, 420),
             html='<div class="h" style="top:350px;font-size:110px">99 ml · 5 s</div>', z=5),
        dict(id="end", t0=f, inn="pop", html='<div class="end"></div>'
             '<div class="card" style="left:150px;top:560px;width:780px"><img src="../img/scr/batch_card.png"></div>'
             '<div class="h" style="top:300px;font-size:84px">Elixiary planned it.<br><span style="color:var(--amber)">I just shook.</span></div>', z=8),
        dict(id="logo", t0=f + 0.1, inn="pop", o=(540, 1340), html='<img src="../img/el/logo.png" style="position:absolute;left:440px;top:1230px;width:200px">', z=9),
    ]


def sfx(T):
    FX = engine.FX
    return [(T.s("s02") - 0.1, "elx-kettle-pour-mug.wav", -20), (T.w("s04", "bottles"), "elx-pour-splash.wav", -22),
            (T.w("s05", "shake") - 0.05, "elx-shaker-rattle-short.wav", -18), (T.w("s05", "ice"), "elx-ice-drop-glass.wav", -20),
            (T.e("s06") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]


engine.run(dict(here=here, title="A06 Hosting POV 1", css=css, gaps=gaps, layers=layers, sfx=sfx,
                music=("t1-explainer-warm.mp3", -8, 6.0),
                caps=dict(y=1300, bg="rgba(20,17,15,.82)", ink="#FFF6E8", font="600 50px/1.18 I,sans-serif", radius="22px", hide={"s01", "s06"})))
