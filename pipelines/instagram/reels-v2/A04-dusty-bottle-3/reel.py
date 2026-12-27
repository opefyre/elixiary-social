#!/usr/bin/env python3
"""A04 dusty-bottle-3: Dusty bottle rescue No. 3, coffee liqueur (app reels experiment, format 4). Isometric diorama,
Kokoro af_bella, free images. Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1).replace(".f{display:none}", "")
CSS = CSS.replace("url(PlusJakartaSans-latin.woff2)", "url(assets/PlusJakartaSans-latin.woff2)").replace("url(Inter-latin.woff2)", "url(assets/Inter-latin.woff2)")
CSS += ".bg{position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 40%,#F4F7F8 0%,var(--sky) 60%,#D9E2E6 100%)}"
GAPS = {'s02': 0.35, 's02b': 0.25, 's03': 0.6, 's04': 0.3, 's05': 0.5, 's05b': 0.25, 's06': 0.5, 's07': 0.6}
BAR_CAM = [(0.0, 3.0, 1.03, 540, 1000)]
SHELF = '<img class="el" src="../img/el/shelf.png" style="left:{}px;top:{}px;width:{}px">'


def chips(T):   # each ingredient read big while it is spoken
    keys = [('60|sixty', 1), ('30|thirty', 1), ('30|thirty', 2), ('ice', 1)]
    ws = [T.w("s05b", k, i) for k, i in keys] + [T.e("s05b") + 0.3]
    txt = ["60 ml vodka", "30 ml coffee liqueur", "30 ml heavy cream", "Over ice"]
    return [dict(id=f"ch{i}", t0=ws[i] - 0.06, t1=ws[i + 1] - 0.08, inn="pop", o=(400, 1430),
                 html=f'<div class="tag" style="left:100px;top:1385px;font-size:50px;padding:16px 30px;{"background:var(--blue);color:#fff" if i == 1 else "background:var(--amber)"}">{t}</div>', z=14)
            for i, t in enumerate(txt)]


def layers(T):
    b = T.s("s02") - 0.06; g = T.s("s02b") - 0.08; c = T.s("s03") - 0.1; d = T.s("s05") - 0.1; e = T.s("s06") - 0.1; f = T.s("s07") - 0.1
    return [
        dict(id="bg", t0=0, html='<div class="bg"></div>', z=0),
        dict(id="h0", t0=0, t1=b, inn="pop", o=(400, 500), kicks=[T.w("s01", "martini")], html='<div class="h" style="top:264px;font-size:92px">You bought<br><span style="color:var(--blue)">coffee liqueur</span><br>for one<br>Espresso Martini.</div>', z=5),
        dict(id="bar", t0=0, idle=6, cam=BAR_CAM + [(g, 1.4, 1.25, 640, 1000)], o=(540, 1150), html=SHELF.format(240, 760, 640), z=3),
        dict(id="h1", t0=b, t1=g, inn="slide-l", o=(300, 300), html='<div class="h" style="top:264px;font-size:84px">One <span style="color:var(--blue)">Espresso Martini</span></div>', z=5),
        dict(id="c1", t0=T.w("s02", "30|thirty") - 0.04, t1=g, inn="pop", o=(260, 420), html='<div class="tag" style="left:100px;top:400px;font-size:52px;background:var(--amber)">30 ml a drink</div>', z=6),
        dict(id="h2", t0=g, inn="slide-l", o=(300, 340), html='<div class="h" style="top:264px;font-size:84px">The rest went to the<br>back of the shelf.</div>', z=5),
        dict(id="dust", t0=T.w("s02b", "shelf") - 0.04, inn="pop", o=(780, 520), html='<div class="tag" style="left:620px;top:500px;background:#D9E2E6">untouched</div>', z=6),
        dict(id="bg2", t0=c, inn="wipe-u", html='<div class="bg"></div>', z=8),
        dict(id="h3", t0=c + 0.05, inn="slide-l", o=(300, 340), kicks=[T.w("s03", "51|fiftyone|fifty")], html='<div class="h" style="top:264px;font-size:104px">But <span style="color:var(--blue)">51 recipes</span><br>use it.</div>', z=9),
        dict(id="srch", t0=T.w("s03", "recipes") - 0.04, inn="pop", o=(540, 540), html='<div class="card" style="left:100px;top:500px;width:800px;border-radius:14px"><img src="../img/scr/count_51.png"></div>', z=9),
        dict(id="p0", t0=T.w("s04", "black") - 0.06, inn="rise", o=(230, 860), html='<div class="card" style="left:100px;top:640px;width:260px;border-radius:18px"><img src="../img/scr/black_russian.png"></div><div class="tag" style="left:100px;top:1060px;font-size:27px;padding:10px 14px">Black Russian</div>', z=9),
        dict(id="p1", t0=T.w("s04", "mudslide") - 0.06, inn="rise", o=(510, 860), html='<div class="card" style="left:380px;top:640px;width:260px;border-radius:18px"><img src="../img/scr/mudslide.png"></div><div class="tag" style="left:380px;top:1060px;font-size:27px;padding:10px 14px">Mudslide</div>', z=9),
        dict(id="p2", t0=T.w("s04", "dirty") - 0.06, inn="rise", o=(790, 860), html='<div class="card" style="left:660px;top:640px;width:260px;border-radius:18px"><img src="../img/scr/dirty_nipple.png"></div><div class="tag" style="left:660px;top:1060px;font-size:27px;padding:10px 14px">Dirty Nipple</div>', z=9),
        dict(id="bg3", t0=d, inn="wipe-u", html='<div class="bg"></div>', z=12),
        dict(id="pick", t0=d + 0.05, inn="pop", o=(380, 300), kicks=[T.w("s05", "russian")], html='<div class="tag" style="left:100px;top:262px;font-size:48px;background:var(--amber)">Our pick: White Russian</div>', z=13),
        dict(id="ph", t0=T.w("s05", "russian") - 0.1, inn="drop", idle=8, o=(540, 660), cam=[(T.s("s05b"), 1.6, 1.04, 540, 660)], html='<div class="card" style="left:340px;top:360px;width:400px;border-radius:22px"><img src="../img/scr/white_russian.png"></div>', z=13),
        dict(id="ing", t0=T.s("s05b") - 0.1, inn="rise", o=(540, 1100), html='<div class="card" style="left:100px;top:990px;width:880px;border-radius:18px"><img src="../img/scr/wr_ing.png"></div>', z=13),
        
    ] + chips(T) + [
        dict(id="bg4", t0=e, inn="wipe-u", html='<div class="bg"></div>', z=16),
        dict(id="q", t0=e + 0.05, inn="slide-l", o=(300, 400), kicks=[T.w("s06", "years")], html='<div class="h" style="top:264px;font-size:110px">Which bottle<br>have you had<br><span style="color:var(--blue)">for years?</span></div>', z=17),
        dict(id="bar2", t0=e + 0.15, inn="rise", idle=6, o=(540, 1000), html=SHELF.format(300, 680, 480), z=17),
        dict(id="bg5", t0=f, inn="wipe-u", html='<div class="bg"></div>', z=18),
        dict(id="logo", t0=f + 0.08, inn="pop", o=(230, 400), html='<img src="../img/el/logo.png" style="position:absolute;left:100px;top:270px;width:240px">', z=19),
        dict(id="endt", t0=T.w("s07", "shows") - 0.04, inn="slide-l", o=(400, 680), html='<div class="h" style="top:580px;font-size:96px">Shows what your<br>bottles can<br><span style="color:var(--blue)">already make.</span></div>', z=19),
        dict(id="bar3", t0=T.w("s07", "bottles") - 0.04, inn="rise", idle=6, o=(780, 1300), html=SHELF.format(620, 1000, 340), z=19),
        dict(id="url", t0=T.e("s07") + 0.05, inn="pop", o=(300, 1000), html='<div class="tag" style="left:100px;top:960px;font-size:44px">elixiary.com</div>', z=19),
    ]


def sfx(T):
    b = T.s("s02") - 0.06
    return [(0.02, "elx-glass-clink.wav", -13), (b, "elx-page-flip.wav", -15),
            (T.w("s02b", "shelf") - 0.04, "elx-bottle-set.wav", -17),
            (T.s("s03") - 0.1, "elx-page-flip.wav", -15), (T.w("s03", "51|fiftyone|fifty") - 0.04, "elx-paper-slap.wav", -15),
            (T.w("s04", "black") - 0.04, "elx-glass-clink.wav", -18), (T.w("s04", "mudslide") - 0.04, "elx-glass-clink.wav", -18), (T.w("s04", "dirty") - 0.04, "elx-glass-clink.wav", -18),
            (T.s("s05") - 0.1, "elx-page-flip.wav", -15), (T.w("s05", "russian") - 0.06, "elx-ice-drop-glass.wav", -16)] + \
           [(T.w("s05b", k, i) - 0.06, "elx-paper-tap.wav", -18) for k, i in [('60|sixty', 1), ('30|thirty', 1), ('30|thirty', 2), ('ice', 1)]] + \
           [(T.s("s06") - 0.1, "elx-page-flip.wav", -15), (T.s("s07") - 0.1, "elx-page-flip.wav", -16),
            (T.e("s07") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]


engine.run(dict(here=HERE, title="A04 dusty bottle 3", css=CSS, gaps=GAPS, until=None, under=22, layers=layers, sfx=sfx,
                music=("t1-explainer-warm.mp3", -8, 6.0),
                caps=dict(y=1290, bg="#FFFFFF", ink="#1F2A30", font="600 52px/1.18 I,sans-serif", radius="22px", hide={'s05b', 's02b', 's06', 's03', 's02', 's07', 's01', 's04', 's05'})))
