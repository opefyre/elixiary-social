#!/usr/bin/env python3
"""A02 night-kits-2: Themed night kits No. 2, Taco night for eight (app reels experiment, format 2). Editorial collage,
Kokoro af_heart, free images. Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1).replace(".f{display:none}", "")
GAPS = {"s01b": 0.2, "s02": 0.4, "s03": 0.45, "s03b": 0.2, "s04": 0.45, "s04b": 0.2, "s05": 0.45, "s05b": 0.2, "s06": 0.45, "s06b": 0.3, "s07": 0.6, "s07b": 0.25}
CAM = [(0.0, 7.0, 1.04, 540, 900)]
IDS = {r["id"] for r in json.load(open(os.path.join(HERE, "vo/lines.json")))}


def S(i, t0, left, top, txt, size=70, cls="ink", rot=-2, inn="stamp", t1=None, z=10, kicks=()):
    return dict(id=i, t0=t0, t1=t1, inn=inn, o=(left + 200, top + 40), kicks=list(kicks), html=f'<div class="scrap {cls}" style="left:{left}px;top:{top}px;font-size:{size}px;transform:rotate({rot}deg)">{txt}</div>', z=z)
def E(i, t0, src, left, top, width, rot=0, t1=None, z=9, inn="rise", kicks=(), cam=()):
    return dict(id=i, t0=t0, t1=t1, inn=inn, idle=8, kicks=list(kicks), cam=list(cam), o=(left + width / 2, top + 300), html=f'<img class="el" src="../img/el/{src}" style="left:{left}px;top:{top}px;width:{width}px;transform:rotate({rot}deg)">', z=z)
def C(i, t0, src, left, top, width, rot=1, z=10, tape=True):
    t = f'<div class="tape" style="left:{left + width // 2 - 60}px;top:{top - 18}px;transform:rotate({-rot * 3}deg)"></div>' if tape else ""
    return dict(id=i, t0=t0, inn="rise", o=(left + width / 2, top + 100), html=f'<div class="card" style="left:{left}px;top:{top}px;width:{width}px;transform:rotate({rot}deg)"><img src="../img/scr/{src}"></div>{t}', z=z)
def P(i, t0, inn="slide-l", z=8): return dict(id=i, t0=t0, inn=inn, html='<div class="pl"></div>', z=z)


def layers(T):
    return stack(_layers(T))


def stack(L):
    """each new paper page (p3..p7) covers everything before it: its pieces sit just above it"""
    pages = sorted((l["t0"], l["z"]) for l in L if l["id"] in ("p3", "p4", "p5", "p6", "p7"))
    for l in L:
        if l["id"] in ("pl", "p3", "p4", "p5", "p6", "p7"): continue
        zs = [z for t, z in pages if t <= l["t0"] + 1e-6]
        if zs: l["z"] = zs[-1] + (1 if 'class="el"' in l["html"] else 2)
    return L


def _layers(T):
    w = T.w
    pl, two = w("s01b", "plan|planned"), T.s("s02") - 0.06
    pa, mg = w("s02", "paloma"), w("s02", "margarita")
    c, d, e, f, g = (T.s(x) - 0.1 for x in ("s03", "s04", "s05", "s06", "s07"))
    return [
        dict(id="pl", t0=0, html='<div class="pl"></div>', cam=CAM, z=0),
        S("a1", 0, 110, 300, "TACO", 170, rot=-2, t1=two, z=5), dict(id="tp1", t0=0, t1=two, html='<div class="tape" style="left:150px;top:282px;transform:rotate(-8deg)"></div>', z=6),
        S("a2", 0, 330, 500, "NIGHT", 150, rot=1.5, t1=two, z=5),
        S("a3", 0, 520, 690, "FOR EIGHT", 84, "red", -3, t1=two, z=6, kicks=[w("s01", "eight|8")]),
        dict(id="toast", t0=0, t1=two, idle=10, cam=CAM, kicks=[pl], o=(540, 1200), html='<img class="el" src="../img/el/toast.png" style="left:170px;top:860px;width:740px;transform:rotate(2deg)">', z=3),
        S("plan", pl - 0.04, 130, 850, "the whole plan", 70, "cream", -5, t1=two, z=7),
        # s02: two drinks
        S("d2", two, 112, 275, "2 DRINKS", 120, "red", -2, inn="slide-l", z=6), dict(id="tp2", t0=two, html='<div class="tape" style="left:140px;top:258px;transform:rotate(-7deg)"></div>', z=7),
        E("pa", two + 0.25, "paloma.png", 120, 520, 300, -4, z=3, inn="drop", kicks=[pa], cam=CAM),
        S("pal", pa + 0.1, 120, 1260, "PALOMA", 66, rot=-3, z=6),
        E("mg", two + 0.5, "margarita.png", 520, 640, 440, 4, z=3, inn="drop", kicks=[mg], cam=CAM),
        S("mgl", mg + 0.1, 590, 1260, "MARGARITA", 66, rot=2, z=6),
        # s03: the Paloma
        P("p3", c, "slide-r"),
        S("pt", c + 0.08, 112, 275, "PALOMA", 120, "red", -2, z=9), dict(id="tp3", t0=c + 0.08, html='<div class="tape" style="left:150px;top:258px;transform:rotate(-7deg)"></div>', z=10),
        E("pa3", c + 0.15, "paloma.png", 90, 480, 320, -3),
        S("bt", w("s03", "batch") - 0.04, 500, 480, "BATCH", 80, "red", 2),
        S("tl", w("s03", "tequila") - 0.04, 520, 590, "TEQUILA + LIME", 60, rot=-1, inn="slide-r"),
        S("p55", w("s03b", "fifty|55") - 0.04, 500, 720, "POUR 55 ML", 70, rot=1.5),
        S("oi", w("s03b", "ice") - 0.04, 600, 830, "over ice", 60, "cream", -2, inn="slide-r"),
        S("s100", w("s03b", "hundred|100") - 0.04, 470, 940, "+ 100 GRAPEFRUIT SODA", 46, "red", 1.5),
        C("pc", w("s03b", "pink") + 0.3, "paloma_card.png", 520, 1060, 440, 2),
        # s04: the Margarita, batched
        P("p4", d, z=12),
        S("mt", d + 0.08, 112, 275, "MARGARITA", 110, "red", -1.5, z=9),
        E("mg4", d + 0.2, "margarita.png", 60, 520, 430, -3),
        S("tq", w("s04", "tequila") - 0.04, 560, 500, "TEQUILA", 66, rot=1, inn="slide-r"),
        S("ts", w("s04", "triple") - 0.04, 560, 600, "TRIPLE SEC", 66, rot=-1, inn="slide-r"),
        S("li", w("s04", "lime") - 0.04, 560, 700, "LIME", 66, rot=1, inn="slide-r"),
        S("w70", w("s04", "seventy|70") - 0.04, 540, 800, "+ 70 WATER", 64, "red", -2),
        S("frg", w("s04b", "fridge") - 0.3, 480, 910, "into the fridge", 54, "cream", 1.5, kicks=[w("s04b", "fridge")]),
        C("mc", w("s04", "seventy|70") + 0.3, "margarita_card.png", 180, 1080, 440, -1.5),
        # s05: to buy
        P("p5", e, "slide-r", 16),
        S("tb", e + 0.08, 112, 275, "TO BUY", 110, "red", -2, z=9),
        C("tbc", w("s05", "pink") - 0.04, "to_buy.png", 110, 440, 860, 1),
        S("sq", w("s05b", "squeeze") - 0.04, 110, 760, "SQUEEZE 6 LIMES", 66, rot=-1.5, inn="slide-l"),
        C("icec", w("s05b", "three|3.5") - 0.04, "ice_card.png", 110, 920, 860, -1),
        S("ice", w("s05b", "kilos") - 0.04, 130, 1110, "3.5 KG ICE", 72, "red", 2),
        E("pa5", w("s05b", "squeeze") - 0.04, "paloma.png", 760, 1050, 190, 5, z=10),
        # s06: guests arrive
        P("p6", f, z=20),
        S("wga", w("s06", "guests") - 0.04, 120, 280, "when guests arrive", 72, "cream", -2, inn="slide-l"),
        E("mg6", f + 0.15, "margarita.png", 260, 620, 560, 3),
        S("s94", w("s06", "ninety|94") - 0.04, 120, 420, "SHAKE 94 ML", 110, "red", 1.5),
        S("s5s", w("s06", "five|5") - 0.04, 640, 580, "5 SECONDS", 66, rot=-2, inn="slide-r"),
        S("done", T.s("s06b") - 0.04, 150, 1250, "DONE.", 120, "red", -6),
        # s07: end card
        P("p7", g, "slide-r", 24),
        dict(id="logo", t0=g + 0.08, inn="pop", o=(230, 400), html='<img src="../img/el/logo.png" style="position:absolute;left:110px;top:270px;width:240px">', z=25),
        S("plan7", w("s07", "plans") - 0.04, 110, 590, "PLANS THE NIGHT.", 110, rot=-2, z=25),
        S("host", w("s07b", "host") - 0.3, 150, 770, "YOU HOST.", 96, "red", 2, z=25),
        S("url", T.e("s07b") + 0.05, 130, 920, "elixiary.com", 56, "cream", -1, inn="slide-l", z=25),
        E("toast7", w("s07", "plans"), "toast.png", 420, 1080, 560, 3, z=25),
    ]


def sfx(T):
    w = T.w
    return [(0.02, "elx-paper-slap.wav", -12), (w("s01b", "plan|planned") - 0.04, "elx-rubber-stamp.wav", -14),
            (T.s("s02") - 0.06, "elx-paper-unfold.wav", -14), (w("s02", "paloma") - 0.04, "elx-ice-clink.wav", -14), (w("s02", "margarita") - 0.04, "elx-glass-clink.wav", -14),
            (T.s("s03") - 0.1, "elx-paper-unfold.wav", -15), (w("s03", "batch") - 0.04, "elx-rubber-stamp.wav", -15), (w("s03b", "hundred|100") - 0.04, "elx-soda-fizz.wav", -18),
            (T.s("s04") - 0.1, "elx-paper-unfold.wav", -15), (w("s04", "seventy|70") - 0.04, "elx-paper-slap.wav", -16), (w("s04b", "fridge") - 0.3, "elx-fridge.wav", -18),
            (T.s("s05") - 0.1, "elx-paper-unfold.wav", -15), (w("s05", "pink") - 0.04, "elx-paper-tap.wav", -16), (w("s05b", "kilos") - 0.04, "elx-ice-scatter.wav", -17),
            (T.s("s06") - 0.1, "elx-paper-unfold.wav", -15), (w("s06", "ninety|94") - 0.04, "elx-shaker-rattle-short.wav", -17),
            (T.s("s06b") - 0.04, "elx-rubber-stamp.wav", -14), (T.s("s07") - 0.1, "elx-paper-unfold.wav", -16),
            (T.e("s07b") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]


engine.run(dict(here=HERE, title="A02 night kits 2", css=CSS, gaps=GAPS, until=None, under=20, tp=-2.6, layers=layers, sfx=sfx,
                music=("t2-recipes-soft.mp3", -8),
                caps=dict(y=1272, bg="#151313", ink="#EFE6D6", font="400 58px/1.15 A,sans-serif", radius="4px", hide=IDS)))
