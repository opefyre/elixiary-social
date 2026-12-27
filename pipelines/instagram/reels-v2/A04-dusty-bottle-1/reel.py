#!/usr/bin/env python3
"""A04 dusty-bottle-1: Dusty bottle rescue No. 1, Blue Curaçao (app reels experiment, format 4). Isometric diorama,
Kokoro bm_lewis, free images. Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1).replace(".f{display:none}", "")
CSS = CSS.replace("url(PlusJakartaSans-latin.woff2)", "url(assets/PlusJakartaSans-latin.woff2)").replace("url(Inter-latin.woff2)", "url(assets/Inter-latin.woff2)")
CSS += ".bg{position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 40%,#F4F7F8 0%,var(--sky) 60%,#D9E2E6 100%)}"
GAPS = {"s02": 0.35, "s02b": 0.25, "s03": 0.6, "s04": 0.3, "s05": 0.5, "s05b": 0.25, "s05c": 0.2, "s06": 0.5, "s07": 0.6}
BAR_CAM = [(0.0, 3.0, 1.03, 540, 1000)]


def chips(T):   # each ingredient read big while its row lights up in the card (C4)
    ws = [T.w("s05b", k) for k in ("45|fortyfive", "40|forty", "30|thirty", "90|ninety", "seven|75")] + [T.w("s05c", "blend")]
    txt = ["45 ml white rum", "40 ml Blue Curaçao", "30 ml cream of coconut", "90 ml pineapple juice", "7.5 ml fresh lime"]
    return [dict(id=f"ch{i}", t0=ws[i] - 0.06, t1=ws[i + 1] - 0.08, inn="pop", o=(400, 1050),
                 html=f'<div class="tag" style="left:100px;top:1010px;font-size:58px;padding:18px 34px;{"background:var(--blue);color:#fff" if i == 1 else "background:var(--amber)"}">{t}</div>', z=14)
            for i, t in enumerate(txt)]


def layers(T):
    b = T.s("s02") - 0.06; g = T.s("s02b") - 0.08; c = T.s("s03") - 0.1; d = T.s("s05") - 0.1; e = T.s("s06") - 0.1; f = T.s("s07") - 0.1
    return [
        dict(id="bg", t0=0, html='<div class="bg"></div>', z=0),
        dict(id="h0", t0=0, t1=b, inn="pop", o=(400, 500), kicks=[T.w("s01", "lagoon")], html='<div class="h" style="top:264px;font-size:96px">You bought<br><span style="color:var(--blue)">Blue Curaçao</span><br>for one<br>Blue Lagoon.</div>', z=5),
        dict(id="bar", t0=0, idle=6, kicks=[T.w("s02", "thirty|30", 1), T.w("s02", "thirty|30", 2), T.w("s02", "a|120")], cam=BAR_CAM + [(b, 0.6, 0.75, 540, 650), (T.s("s02b"), 1.4, 0.55, 540, 760)], o=(540, 1100), html='<img class="el" src="../img/el/bar.png" style="left:200px;top:740px;width:680px">', z=3),
        dict(id="lead", t0=T.w("s01", "curacao") - 0.04, t1=b, inn="pop", o=(600, 800), html='<svg><path d="M412 975 L412 800 L520 800" stroke="#1F2A30" stroke-width="4" fill="none"/><circle cx="412" cy="975" r="10" fill="#1F2A30"/></svg><div class="tag" style="left:520px;top:770px">still almost full</div>', z=6),
        dict(id="h1", t0=b, t1=g, inn="slide-l", o=(300, 300), html='<div class="h" style="top:264px;font-size:84px">One <span style="color:var(--blue)">Blue Lagoon</span></div>', z=5),
        dict(id="c1", t1=g, t0=T.w("s02", "thirty|30", 1) - 0.04, inn="pop", o=(240, 420), html='<div class="tag" style="left:100px;top:390px;font-size:44px">30 ml vodka</div>', z=6),
        dict(id="c2", t1=g, t0=T.w("s02", "thirty|30", 2) - 0.04, inn="pop", o=(300, 510), html='<div class="tag" style="left:100px;top:490px;font-size:44px;background:var(--blue);color:#fff">30 ml Blue Curaçao</div>', z=6),
        dict(id="c3", t1=g, t0=T.w("s02", "a|120") - 0.04, inn="pop", o=(260, 600), html='<div class="tag" style="left:100px;top:590px;font-size:44px">120 ml lemonade</div>', z=6),
        # s02b: to the back of the shelf
        dict(id="h2", t0=g, inn="slide-l", o=(300, 340), html='<div class="h" style="top:264px;font-size:84px">Then it went to the<br>back of the shelf.</div>', z=5),
        dict(id="dust", t0=T.w("s02b", "shelf") - 0.04, inn="pop", o=(780, 520), html='<div class="tag" style="left:620px;top:480px;background:#D9E2E6">untouched</div>', z=6),
        # s03-s04: 24 recipes
        dict(id="bg2", t0=c, inn="wipe-u", html='<div class="bg"></div>', z=8),
        dict(id="h3", t0=c + 0.05, inn="slide-l", o=(300, 340), kicks=[T.w("s03", "twenty|24")], html='<div class="h" style="top:264px;font-size:104px">But <span style="color:var(--blue)">24 recipes</span><br>use it.</div>', z=9),
        dict(id="srch", t0=T.w("s03", "recipes") - 0.04, inn="pop", o=(540, 540), html='<div class="card" style="left:100px;top:500px;width:880px;border-radius:22px"><img src="../img/scr/search_24.png"></div>', z=9),
        dict(id="grid", t0=T.s("s04") - 0.1, inn="rise", o=(540, 800), html='<div class="card" style="left:100px;top:640px;width:880px"><img src="../img/scr/blue_grid.png"></div>'
             + "".join(f'<div class="ring g{i}" style="position:absolute;left:{108 + x}px;top:644px;width:216px;height:326px;border:7px solid var(--blue);border-radius:20px;visibility:hidden"></div>' for i, x in enumerate((-4, 443, 667))),
             show=[(T.w("s04", "lady") - 0.04, ".g0"), (T.w("s04", "monday") - 0.04, ".g1"), (T.w("s04", "danish") - 0.04, ".g2")], z=9),
        # s05: our pick
        dict(id="bg3", t0=d, inn="wipe-u", html='<div class="bg"></div>', z=12),
        dict(id="pick", t0=d + 0.05, inn="pop", o=(380, 300), kicks=[T.w("s05", "hawaiian")], html='<div class="tag" style="left:100px;top:262px;font-size:48px;background:var(--amber)">Our pick: Blue Hawaiian</div>', z=13),
        dict(id="haw", t0=T.w("s05", "blue") - 0.06, inn="drop", idle=8, o=(810, 620), kicks=[T.w("s05c", "blend")], cam=[(T.w("s05b", "seven|75"), 1.6, 1.08, 810, 620)],
             html='<img class="el" src="../img/el/hawaiian.png" style="left:600px;top:380px;width:420px">', z=13),
        dict(id="rows", t0=T.s("s05b") - 0.1, inn="rise", o=(368, 700), html='<div class="card" style="left:100px;top:420px;width:536px;height:550px;background:#0b1120"></div>' + '<div class="r r0" style="position:absolute;left:108px;top:428px;width:520px;height:99px;background:url(../img/scr/bh_rows.png) 0 -0px/520px auto;visibility:hidden"></div><div class="r r1" style="position:absolute;left:108px;top:527px;width:520px;height:109px;background:url(../img/scr/bh_rows.png) 0 -99px/520px auto;visibility:hidden"></div><div class="r r2" style="position:absolute;left:108px;top:636px;width:520px;height:111px;background:url(../img/scr/bh_rows.png) 0 -208px/520px auto;visibility:hidden"></div><div class="r r3" style="position:absolute;left:108px;top:747px;width:520px;height:105px;background:url(../img/scr/bh_rows.png) 0 -319px/520px auto;visibility:hidden"></div><div class="r r4" style="position:absolute;left:108px;top:852px;width:520px;height:110px;background:url(../img/scr/bh_rows.png) 0 -424px/520px auto;visibility:hidden"></div>'
             + '<div class="ring cr" style="position:absolute;left:104px;top:523px;width:528px;height:113px;border:6px solid var(--blue);border-radius:16px;visibility:hidden"></div>',
             show=[(T.w("s05b", "45|fortyfive") - 0.06, ".r0"), (T.w("s05b", "40|forty") - 0.06, ".r1"), (T.w("s05b", "30|thirty") - 0.06, ".r2"), (T.w("s05b", "90|ninety") - 0.06, ".r3"), (T.w("s05b", "seven|75") - 0.06, ".r4"), (T.w("s05b", "curacao") - 0.04, ".cr")], z=13),
    ] + chips(T) + [
        dict(id="blend", t0=T.w("s05c", "blend") - 0.04, inn="pop", o=(540, 1040), html='<div class="tag" style="left:100px;top:1010px;font-size:44px">Blend with crushed ice</div>', z=13),
        # s06: the question
        dict(id="bg4", t0=e, inn="wipe-u", html='<div class="bg"></div>', z=16),
        dict(id="q", t0=e + 0.05, inn="slide-l", o=(300, 400), kicks=[T.w("s06", "years")], html='<div class="h" style="top:264px;font-size:110px">Which bottle<br>have you had<br><span style="color:var(--blue)">for years?</span></div>', z=17),
        dict(id="bar2", t0=e + 0.15, inn="rise", idle=6, o=(540, 1000), html='<img class="el" src="../img/el/bar.png" style="left:280px;top:660px;width:520px">', z=17),
        # s07: end card
        dict(id="bg5", t0=f, inn="wipe-u", html='<div class="bg"></div>', z=18),
        dict(id="logo", t0=f + 0.08, inn="pop", o=(230, 400), html='<img src="../img/el/logo.png" style="position:absolute;left:100px;top:270px;width:240px">', z=19),
        dict(id="endt", t0=T.w("s07", "shows") - 0.04, inn="slide-l", o=(400, 680), html='<div class="h" style="top:580px;font-size:96px">Shows what your<br>bottles can<br><span style="color:var(--blue)">already make.</span></div>', z=19),
        dict(id="bar3", t0=T.w("s07", "bottles") - 0.04, inn="rise", idle=6, o=(780, 1300), html='<img class="el" src="../img/el/bar.png" style="left:600px;top:1020px;width:380px">', z=19),
        dict(id="url", t0=T.e("s07") + 0.05, inn="pop", o=(300, 1000), html='<div class="tag" style="left:100px;top:960px;font-size:44px">elixiary.com</div>', z=19),
    ]


def sfx(T):
    b = T.s("s02") - 0.06
    return [(0.02, "elx-glass-clink.wav", -13), (T.w("s01", "curacao") - 0.04, "elx-paper-tap.wav", -15),
            (b, "elx-page-flip.wav", -15), (T.w("s02", "thirty|30", 1) - 0.04, "elx-ice-clink.wav", -15),
            (T.w("s02", "thirty|30", 2) - 0.04, "elx-ice-clink.wav", -16), (T.w("s02", "a|120") - 0.04, "elx-pour-splash.wav", -17),
            (T.s("s02b") - 0.08, "elx-page-flip.wav", -16), (T.w("s02b", "shelf") - 0.04, "elx-bottle-set.wav", -17),
            (T.s("s03") - 0.1, "elx-page-flip.wav", -15), (T.w("s03", "twenty|24") - 0.04, "elx-paper-slap.wav", -15),
            (T.s("s04") - 0.1, "elx-paper-tap.wav", -16), (T.w("s04", "lady") - 0.04, "elx-glass-clink.wav", -18),
            (T.w("s04", "monday") - 0.04, "elx-glass-clink.wav", -18), (T.w("s04", "danish") - 0.04, "elx-glass-clink.wav", -18),
            (T.s("s05") - 0.1, "elx-page-flip.wav", -15), (T.w("s05", "blue") - 0.06, "elx-ice-drop-glass.wav", -16),
            (T.w("s05b", "45|fortyfive") - 0.06, "elx-paper-tap.wav", -18), (T.w("s05b", "40|forty") - 0.06, "elx-paper-tap.wav", -18),
            (T.w("s05b", "30|thirty") - 0.06, "elx-paper-tap.wav", -18), (T.w("s05b", "90|ninety") - 0.06, "elx-paper-tap.wav", -18),
            (T.w("s05b", "seven|75") - 0.06, "elx-paper-tap.wav", -18), (T.w("s05c", "blend") - 0.04, "elx-ice-scatter.wav", -17),
            (T.s("s06") - 0.1, "elx-page-flip.wav", -15), (T.s("s07") - 0.1, "elx-page-flip.wav", -16),
            (T.e("s07") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]


engine.run(dict(here=HERE, title="A04 dusty bottle 1", css=CSS, gaps=GAPS, until=None, under=22, layers=layers, sfx=sfx,
                music=("t1-explainer-warm.mp3", -8, 6.0),
                caps=dict(y=1290, bg="#FFFFFF", ink="#1F2A30", font="600 52px/1.18 I,sans-serif", radius="22px", hide={"s01", "s02b", "s03", "s05", "s05b", "s05c", "s06", "s07"}, spell={"Thirty millilitres": "30~ml", "thirty of": "30 of", "a hundred and twenty": "120"})))
