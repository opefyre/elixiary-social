#!/usr/bin/env python3
"""A01 party-math-2: Party math No. 2, 12 Margaritas (app reels experiment, format 1). Soft 3D clay, Kokoro bm_george, free images.
Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]   (engine: ../app-engine/engine.py)"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1)
CSS = CSS.replace(".f{display:none}", "").replace("url(Fredoka-600.woff2)", "url(assets/Fredoka-600.woff2)")
GAPS = {"s02": 0.35, "s02b": 0.2, "s03": 0.45, "s03b": 0.2, "s04": 2.3, "s04b": 0.2, "s05": 0.5, "s05b": 0.2, "s06": 2.3, "s07": 0.5, "s07b": 0.2,
        "s08": 2.3, "s08b": 0.2, "s09": 0.5, "s09b": 0.2, "s10": 2.3, "s10b": 0.2, "s11": 0.5, "s11b": 0.2, "s11c": 0.35, "s12": 0.6}
CAM = [(0.0, 6.0, 1.05, 540, 1000)]   # one slow push on the whole kitchen
IDS = {r["id"] for r in json.load(open(os.path.join(HERE, "vo/lines.json")))}


def layers(T):
    g2, s2 = T.w("s02", "twelve|12"), T.w("s02b", "twelve|12")
    q = T.s("s03") - 0.08
    R = {2: T.s("s05") - 0.08, 3: T.s("s07") - 0.08, 4: T.s("s09") - 0.08, 5: T.s("s11") - 0.08, 6: T.s("s12") - 0.1}
    return [
        dict(id="pl", t0=0, html='<div class="pl"></div>', cam=CAM + [(T.w("s08b", "shaking") - 0.1, 0.55, 1.1, 540, 1252), (T.s("s09") - 0.1, 0.5, 1.05, 540, 1000)], z=0),
        dict(id="h1", t0=0, t1=g2 - 0.06, inn="pop", o=(540, 340), html='<div class="h" style="top:270px;font-size:132px">ONLY HOSTS</div>', z=5),
        dict(id="h2", t0=0, t1=g2 - 0.06, inn="pop", o=(540, 470), html='<div class="h" style="top:420px;font-size:104px">CAN ANSWER</div>', z=5),
        dict(id="h3", t0=0, t1=g2 - 0.06, inn="pop", o=(540, 640), kicks=[T.w("s01", "five")], html='<div class="h" style="top:560px"><span class="pill red" style="font-size:118px">ALL FIVE</span></div>', z=5),
        dict(id="lim", t0=0, t1=T.w("s04", "six|6") - 0.04, idle=6, cam=CAM, kicks=[T.w("s03b", "limes")], o=(242, 1150), html='<img class="el" src="../img/el/limes6.png" style="left:80px;bottom:668px;width:330px">', z=3),
        dict(id="mg", t0=0, t1=q, idle=8, cam=CAM, kicks=[T.w("s02b", "margaritas")], o=(540, 1250), html='<img class="el" src="../img/el/margarita.png" style="left:355px;bottom:660px;width:370px">', z=3),
        dict(id="bot", t0=0, t1=q, idle=5, cam=CAM, html='<img class="el" src="../img/el/tequila.png" style="left:735px;bottom:668px;width:215px">', z=3),
        dict(id="g12", t0=g2 - 0.04, t1=q, inn="stamp", o=(540, 340), html='<div class="h" style="top:280px;font-size:150px">12 GUESTS</div>', z=5),
        dict(id="m12", t0=s2 - 0.04, t1=q, inn="stamp", o=(540, 520), html='<div class="h" style="top:450px"><span class="pill red" style="font-size:104px">12 MARGARITAS</span></div>', z=5),
        dict(id="ph", t0=T.w("s02b", "margaritas") + 0.1, t1=q, inn="rise", o=(540, 1300), html='<div class="card" style="left:115px;top:1200px;width:850px;transform:rotate(-1.5deg)"><img src="../img/scr/party_head_left.png"></div>', z=6),
        dict(id="r1", t0=q, t1=R[2], inn="pop", o=(540, 345), html='<div class="ring" style="left:465px;top:270px">1</div>', z=5),
        dict(id="q1", t0=T.w("s03b", "how") - 0.04, t1=R[2], inn="flip", o=(540, 500), html='<div class="h" style="top:455px;font-size:82px">HOW MANY LIMES?</div>', z=5),
    ] + rounds(T, R)


def ring(n, t0, t1): return dict(id=f"r{n}", t0=t0, t1=t1, inn="pop", o=(540, 345), html=f'<div class="ring" style="left:465px;top:270px">{n}</div>', z=5)
def pill(i, t0, t1, top, txt, size=120, red=True, inn="stamp"):
    return dict(id=i, t0=t0, t1=t1, inn=inn, o=(540, top + 80), html=f'<div class="h" style="top:{top}px"><span class="pill{" red" if red else ""}" style="font-size:{size}px">{txt}</span></div>', z=6)
def tag(i, t0, t1, left, top, txt, rot=-2):
    return dict(id=i, t0=t0, t1=t1, inn="pop", o=(left + 150, top + 40), html=f'<div class="pill tag" style="left:{left}px;top:{top}px;font-size:44px;letter-spacing:1px;padding:12px 30px 16px;transform:rotate({rot}deg)">{txt}</div>', z=7)
def el(i, t0, t1, src, left, width, inn="rise", kicks=(), cam=()):
    return dict(id=i, t0=t0, t1=t1, inn=inn, idle=6, kicks=list(kicks), cam=list(cam), o=(left + width / 2, 1100), html=f'<img class="el" src="../img/el/{src}" style="left:{left}px;bottom:668px;width:{width}px">', z=4)
def card(i, t0, t1, src, top=1275, width=850, left=None, rot=-1):
    left = (1080 - width) // 2 if left is None else left
    return dict(id=i, t0=t0, t1=t1, inn="rise", o=(left + width / 2, top + 60), html=f'<div class="card" style="left:{left}px;top:{top}px;width:{width}px;transform:rotate({rot}deg)"><img src="../img/scr/{src}"></div>', z=6)
def countdown(n, t0):   # the 3-2-1 guessing pause (quiz grammar): one number every 0.65 s over the counter
    return [dict(id=f"cd{n}{k}", t0=t0 + i * 0.65, t1=t0 + i * 0.65 + 0.6, inn="pop", o=(540, 860),
                 html=f'<div class="ring" style="left:370px;top:690px;width:340px;height:340px;font-size:230px;background:var(--cream);color:var(--red)">{k}</div>', z=8)
            for i, k in enumerate((3, 2, 1))]


def rounds(T, R):
    w = T.w; out = []
    # 1: limes
    out += countdown(1, T.e("s03b") + 0.15)
    a = w("s04", "six|6") - 0.04
    out += [pill("a1", a, R[2], 590, "6 LIMES"), el("l6", a, R[2], "limes6.png", 150, 780, kicks=[w("s04b", "hundred|180")]),
            tag("t1", w("s04b", "hundred|180") - 0.04, R[2], 330, 800, "≈ 180 ml juice", 2), card("c1", w("s04b", "about") - 0.06, R[2], "limes_row.png")]
    # 2: tequila
    out += [ring(2, R[2], R[3]), dict(id="q2", t0=w("s05b", "how") - 0.04, t1=R[3], inn="flip", o=(540, 500), html='<div class="h" style="top:460px;font-size:78px">HOW MUCH TEQUILA?</div>', z=5)]
    out += countdown(2, T.e("s05b") + 0.15)
    a = w("s06", "six|600") - 0.04
    out += [pill("a2", a, R[3], 590, "600 ml"), el("bot2", a, R[3], "tequila.png", 170, 280),
            card("bc", a + 0.35, R[3], "batch_head_tequila.png", top=860, width=440, left=530, rot=2)]
    # 3: ice
    out += [ring(3, R[3], R[4]), dict(id="q3", t0=w("s07b", "how") - 0.04, t1=R[4], inn="flip", o=(540, 500), html='<div class="h" style="top:455px;font-size:82px">HOW MUCH ICE?</div>', z=5)]
    out += countdown(3, T.e("s07b") + 0.15)
    a = T.s("s08") - 0.04
    out += [pill("a3", a, R[4], 590, "2.5 kg"), el("ice", a, R[4], "ice.png", 350, 380, cam=[(w("s08b", "shaking") - 0.1, 0.55, 1.1, 540, 1252)]),
            tag("t3a", w("s08b", "glass") - 0.04, R[4], 110, 800, "none in the glass", -3), tag("t3b", w("s08b", "shaking") - 0.04, R[4], 640, 860, "all for shaking", 2),
            card("c3", w("s08b", "glass") - 0.1, R[4], "ice_card.png", 1262)]
    # 4: water, the hard one
    out += [ring(4, R[4], R[5]), pill("hard", w("s09", "hard") - 0.04, R[5], 440, "THE HARD ONE", 56),
            dict(id="q4", t0=w("s09b", "how") - 0.04, t1=R[5], inn="flip", o=(540, 600), html='<div class="h" style="top:560px;font-size:72px;line-height:1.05">HOW MUCH WATER<br>GOES IN THE BATCH?</div>', z=5)]
    out += countdown(4, T.e("s09b") + 0.15)
    a = w("s10", "hundred|100") - 0.04
    out += [pill("a4", a, R[5], 730, "100 ml", 110), el("mg4", a, R[5], "margarita.png", 120, 340),
            card("c4", w("s10b", "each") - 0.1, R[5], "batch_card.png", top=900, width=420, left=560, rot=2),
            tag("t4", w("s10b", "five|5") - 0.04, R[5], 330, 1290, "5 sec shake", -2)]
    # 5: triple sec, no answer
    out += [ring(5, R[5], R[6]), dict(id="q5", t0=w("s11b", "how") - 0.04, t1=R[6], inn="flip", o=(540, 540), html='<div class="h" style="top:455px;font-size:82px;line-height:1.05">HOW MUCH<br>TRIPLE SEC?</div>', z=5),
            el("mg5", R[5] + 0.2, R[6], "margarita.png", 390, 300), pill("qm", w("s11b", "sec") - 0.04, R[6], 690, "?", 130),
            pill("cya", w("s11c", "comment") - 0.04, R[6], 1270, "COMMENT YOUR ANSWER", 60, red=False, inn="rise")]
    # end card: the kitchen again, the three props back on the counter
    e = R[6]
    out += [dict(id="logo", t0=e + 0.05, inn="pop", o=(540, 350), html='<img src="../img/el/logo.png" style="position:absolute;left:420px;top:230px;width:240px">', z=6),
            dict(id="wo", t0=w("s12", "works") - 0.04, inn="flip", o=(540, 580), html='<div class="h" style="top:520px;font-size:92px;line-height:1.05">WORKS OUT<br>THE DRINKS</div>', z=6),
            pill("fyp", w("s12", "party") - 0.4, None, 715, "FOR YOUR PARTY.", 80), pill("url", T.e("s12") + 0.05, None, 1300, "elixiary.com", 52, red=False, inn="rise"),
            el("limE", e + 0.1, None, "limes6.png", 80, 330), el("mgE", e + 0.2, None, "margarita.png", 380, 320), el("botE", e + 0.3, None, "tequila.png", 735, 215)]
    return out


def sfx(T):
    w = T.w
    out = [(0.02, "elx-glass-clink.wav", -12), (w("s02", "twelve|12") - 0.04, "elx-paper-tap.wav", -12),
           (w("s02b", "twelve|12") - 0.04, "elx-rubber-stamp.wav", -13), (w("s02b", "margaritas") + 0.1, "elx-paper-slap.wav", -15),
           (T.s("s03") - 0.08, "elx-pub-bell.wav", -16)]
    for q, ans in (("s03b", w("s04", "six|6")), ("s05b", w("s06", "six|600")), ("s07b", T.s("s08")), ("s09b", w("s10", "hundred|100"))):
        out += [(T.e(q) + 0.15, "elx-countdown-ticktock-a.wav", -17), (ans - 0.04, "elx-rubber-stamp.wav", -14)]
    for n in ("s05", "s07", "s09", "s11"): out.append((T.s(n) - 0.08, "elx-pub-bell.wav", -17))
    out += [(w("s04b", "about") - 0.06, "elx-paper-slap.wav", -17), (w("s06", "six|600") + 0.05, "elx-bottle-set.wav", -18),
            (T.s("s08") + 0.05, "elx-ice-scatter.wav", -18), (w("s08b", "glass") - 0.04, "elx-paper-tap.wav", -18), (w("s08b", "shaking") - 0.04, "elx-paper-tap.wav", -18),
            (w("s10b", "five|5") - 0.02, "elx-shaker-rattle-short.wav", -17),
            (w("s11c", "comment") - 0.04, "elx-paper-slap.wav", -16), (T.s("s12") - 0.1, "elx-pub-bell.wav", -18),
            (T.e("s12") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]
    return out


engine.run(dict(here=HERE, title="A01 party math 2", css=CSS, gaps=GAPS, until=None, under=21.5, layers=layers, sfx=sfx,
                music=("t3-generator-upbeat.mp3", -8),
                caps=dict(y=1265, bg="#FFF4EA", ink="#3A2A26", font="600 56px/1.15 F,sans-serif", radius="999px", hide=IDS)))
