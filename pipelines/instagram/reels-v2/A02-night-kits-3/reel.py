#!/usr/bin/env python3
"""A02 night-kits-3: Themed night kits No. 3, Date night for two (app reels experiment, format 2). Editorial collage,
Kokoro bf_emma, free images. Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1).replace(".f{display:none}", "")
GAPS = {"s01b": 0.2, "s02": 0.4, "s03": 0.45, "s04": 0.45, "s04b": 0.2, "s05": 0.45, "s05b": 0.2, "s06": 0.3, "s07": 0.6, "s07b": 0.25}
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
    pages = sorted((l["t0"], l["z"]) for l in L if l["id"] in ("p3", "p4", "p5", "p7"))
    for l in L:
        if l["id"] in ("pl", "p3", "p4", "p5", "p7"): continue
        zs = [z for t, z in pages if t <= l["t0"] + 1e-6]
        if zs: l["z"] = zs[-1] + (1 if 'class="el"' in l["html"] else 2)
    return L


def _layers(T):
    w = T.w
    pl, two = w("s01b", "plan|planned"), T.s("s02") - 0.06
    em, f75 = w("s02", "espresso"), w("s02", "french")
    c, d, e, g = (T.s(x) - 0.1 for x in ("s03", "s04", "s05", "s07"))
    return [
        dict(id="pl", t0=0, html='<div class="pl"></div>', cam=CAM, z=0),
        S("a1", 0, 110, 300, "DATE", 170, rot=-2, t1=two, z=5), dict(id="tp1", t0=0, t1=two, html='<div class="tape" style="left:150px;top:282px;transform:rotate(-8deg)"></div>', z=6),
        S("a2", 0, 330, 500, "NIGHT", 150, rot=1.5, t1=two, z=5),
        S("a3", 0, 560, 690, "FOR TWO", 84, "red", -3, t1=two, z=6, kicks=[w("s01", "two|2")]),
        dict(id="toast", t0=0, t1=two, idle=10, cam=CAM, kicks=[pl], o=(540, 1200), html='<img class="el" src="../img/el/toast.png" style="left:170px;top:860px;width:740px;transform:rotate(2deg)">', z=3),
        S("plan", pl - 0.04, 130, 850, "the whole plan", 70, "cream", -5, t1=two, z=7),
        S("d2", two, 112, 275, "2 DRINKS", 120, "red", -2, inn="slide-l", z=6), dict(id="tp2", t0=two, html='<div class="tape" style="left:140px;top:258px;transform:rotate(-7deg)"></div>', z=7),
        E("em", two + 0.25, "espresso_martini.png", 90, 560, 420, -4, z=3, inn="drop", kicks=[em], cam=CAM),
        S("eml", em + 0.1, 100, 1200, "ESPRESSO MARTINI", 54, rot=-3, z=6),
        S("then", w("s02", "then") - 0.04, 470, 470, "then", 60, "cream", 4, z=6),
        E("f75", two + 0.5, "french75.png", 600, 520, 330, 4, z=3, inn="drop", kicks=[f75], cam=CAM),
        S("f7l", f75 + 0.1, 640, 1260, "FRENCH 75", 60, rot=2, z=6),
        P("p3", c, "slide-r"),
        S("et", c + 0.08, 112, 275, "ESPRESSO MARTINI", 76, "red", -2),
        E("em3", c + 0.15, "espresso_martini.png", 60, 470, 420, -3),
        S("vo", w("s03", "vodka") - 0.04, 540, 470, "VODKA", 66, rot=1, inn="slide-r"),
        S("cl", w("s03", "coffee") - 0.04, 540, 570, "COFFEE LIQUEUR", 56, rot=-1, inn="slide-r"),
        S("sy", w("s03", "syrup") - 0.04, 540, 670, "SYRUP", 66, rot=1, inn="slide-r"),
        S("es", w("s03", "espresso", 1) - 0.04, 540, 770, "ESPRESSO", 66, rot=-1, inn="slide-r"),
        S("db", w("s03", "batched") - 0.04, 500, 880, "BATCHED THE DAY BEFORE", 44, "red", 2),
        C("emc", w("s03", "day") + 0.2, "em_card.png", 480, 1000, 470, 2),
        P("p4", d, z=12),
        S("ft", d + 0.08, 112, 275, "FRENCH 75", 110, "red", -1.5),
        E("f4", d + 0.2, "french75.png", 80, 480, 340, -3),
        S("gi", w("s04", "gin") - 0.04, 560, 480, "GIN", 66, rot=1, inn="slide-r"),
        S("le", w("s04", "lemon") - 0.04, 560, 580, "LEMON", 66, rot=-1, inn="slide-r"),
        S("sy4", w("s04", "syrup") - 0.04, 560, 680, "SYRUP", 66, rot=1, inn="slide-r"),
        S("s65", w("s04b", "sixty|65") - 0.04, 500, 800, "SHAKE 65 ML", 70, rot=-1.5),
        S("t60", w("s04b", "champagne") - 0.04, 470, 910, "+ 60 CHAMPAGNE", 56, "red", 1.5),
        C("f7c", w("s04b", "champagne") + 0.3, "f75_card.png", 470, 1030, 480, -1.5),
        P("p5", e, "slide-r", 16),
        S("tb", e + 0.08, 112, 275, "TO BUY", 110, "red", -2),
        C("tbc", w("s05", "bottle") - 0.04, "to_buy.png", 110, 440, 860, 1),
        S("u120", w("s05b", "hundred|120") - 0.04, 120, 760, "THE PLAN USES 120 ML", 60, rot=-1.5, inn="slide-l"),
        E("f5", e + 0.2, "french75.png", 380, 900, 320, 3),
        S("later", w("s06", "later") - 0.04, 140, 1250, "THE REST IS FOR LATER.", 64, "red", -3),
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
            (T.s("s02") - 0.06, "elx-paper-unfold.wav", -14), (w("s02", "espresso") - 0.04, "elx-glass-clink.wav", -14), (w("s02", "french") - 0.04, "elx-glass-clink.wav", -15),
            (T.s("s03") - 0.1, "elx-paper-unfold.wav", -15), (w("s03", "batched") - 0.04, "elx-rubber-stamp.wav", -15),
            (T.s("s04") - 0.1, "elx-paper-unfold.wav", -15), (w("s04b", "sixty|65") - 0.04, "elx-shaker-rattle-short.wav", -17), (w("s04b", "champagne") - 0.04, "elx-soda-fizz.wav", -18),
            (T.s("s05") - 0.1, "elx-paper-unfold.wav", -15), (w("s05", "bottle") - 0.04, "elx-paper-tap.wav", -16),
            (w("s06", "later") - 0.04, "elx-rubber-stamp.wav", -15), (T.s("s07") - 0.1, "elx-paper-unfold.wav", -16),
            (T.e("s07b") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]


engine.run(dict(here=HERE, title="A02 night kits 3", css=CSS, gaps=GAPS, until=None, under=20, tp=-2.6, layers=layers, sfx=sfx,
                music=("t2-recipes-soft.mp3", -8),
                caps=dict(y=1272, bg="#151313", ink="#EFE6D6", font="400 58px/1.15 A,sans-serif", radius="4px", hide=IDS)))
