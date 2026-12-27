#!/usr/bin/env python3
"""A01 party-math-1: Party math No. 1 (app reels experiment, format 1). Soft 3D clay, Kokoro am_michael, free images.
Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]   (engine: ../app-engine/engine.py)"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1)
CSS = CSS.replace(".f{display:none}", "").replace("url(Fredoka-600.woff2)", "url(assets/Fredoka-600.woff2)")
GAPS = {"s02": 0.35, "s02b": 0.2, "s03": 0.45, "s03b": 0.2, "s04": 2.3, "s04b": 0.2, "s05": 0.5, "s05b": 0.2, "s06": 2.3, "s06b": 0.2, "s07": 0.5, "s07b": 0.2, "s08": 2.3, "s08b": 0.2, "s09": 0.5, "s09b": 0.2, "s10": 2.3, "s10b": 0.2, "s11": 0.5, "s11b": 0.2, "s11c": 0.35, "s12": 0.6}
CAM = [(0.0, 6.0, 1.05, 540, 1000)]   # one slow push on the whole kitchen


def layers(T):
    g2, s2 = T.w("s02", "eight|8"), T.w("s02b", "eight|8")
    q = T.s("s03") - 0.08
    R = {2: T.s("s05") - 0.08, 3: T.s("s07") - 0.08, 4: T.s("s09") - 0.08, 5: T.s("s11") - 0.08, 6: T.s("s12") - 0.1}
    return [
        dict(id="pl", t0=0, html='<div class="pl"></div>', cam=CAM + [(T.w("s06b", "quarter") - 0.1, 0.55, 1.1, 540, 1252), (T.s("s07") - 0.1, 0.5, 1.05, 540, 1000)], z=0),
        dict(id="h1", t0=0, t1=g2 - 0.06, inn="pop", o=(540, 340), html='<div class="h" style="top:270px;font-size:132px">ONLY HOSTS</div>', z=5),
        dict(id="h2", t0=0, t1=g2 - 0.06, inn="pop", o=(540, 470), html='<div class="h" style="top:420px;font-size:104px">CAN ANSWER</div>', z=5),
        dict(id="h3", t0=0, t1=g2 - 0.06, inn="pop", o=(540, 640), kicks=[T.w("s01", "five")], html='<div class="h" style="top:560px"><span class="pill red" style="font-size:118px">ALL FIVE</span></div>', z=5),
        dict(id="lem", t0=0, t1=T.w("s04", "five|5") - 0.04, idle=6, cam=CAM, kicks=[T.w("s03b", "lemons")], o=(242, 1150), html='<img class="el" src="../img/el/lemons6.png" style="left:92px;bottom:668px;width:300px">', z=3),
        dict(id="sour", t0=0, t1=q, idle=8, cam=CAM, kicks=[T.w("s02b", "sours")], o=(540, 1250), html='<img class="el" src="../img/el/sour.png" style="left:330px;bottom:660px;width:420px">', z=3),
        dict(id="bot", t0=0, t1=q, idle=5, cam=CAM, html='<img class="el" src="../img/el/bottle.png" style="left:722px;bottom:668px;width:225px">', z=3),
        dict(id="g8", t0=g2 - 0.04, t1=q, inn="stamp", o=(540, 340), html='<div class="h" style="top:280px;font-size:150px">8 GUESTS</div>', z=5),
        dict(id="s8", t0=s2 - 0.04, t1=q, inn="stamp", o=(540, 520), html='<div class="h" style="top:450px"><span class="pill red" style="font-size:96px">8 WHISKEY SOURS</span></div>', z=5),
        dict(id="ph", t0=T.w("s02b", "whiskey") + 0.1, t1=q, inn="rise", o=(540, 1300), html='<div class="card" style="left:115px;top:1190px;width:850px;transform:rotate(-1.5deg)"><img src="../img/scr/party_head_left.png"></div>', z=6),
        dict(id="r1", t0=q, t1=R[2], inn="pop", o=(540, 345), html='<div class="ring" style="left:465px;top:270px">1</div>', z=5),
        dict(id="q1", t0=T.w("s03b", "how") - 0.04, t1=R[2], inn="flip", o=(540, 500), html='<div class="h" style="top:455px;font-size:82px">HOW MANY LEMONS?</div>', z=5),
    ] + rounds(T, R)


def ring(n, t0, t1): return dict(id=f"r{n}", t0=t0, t1=t1, inn="pop", o=(540, 345), html=f'<div class="ring" style="left:465px;top:270px">{n}</div>', z=5)
def pill(i, t0, t1, top, txt, size=120, red=True, inn="stamp"):
    return dict(id=i, t0=t0, t1=t1, inn=inn, o=(540, top + 80), html=f'<div class="h" style="top:{top}px"><span class="pill{" red" if red else ""}" style="font-size:{size}px">{txt}</span></div>', z=6)
def tag(i, t0, t1, left, top, txt, rot=-2):
    return dict(id=i, t0=t0, t1=t1, inn="pop", o=(left + 150, top + 40), html=f'<div class="pill tag" style="left:{left}px;top:{top}px;font-size:44px;letter-spacing:1px;padding:12px 30px 16px;transform:rotate({rot}deg)">{txt}</div>', z=7)
def el(i, t0, t1, src, left, width, inn="rise", kicks=(), cam=()):
    return dict(id=i, t0=t0, t1=t1, inn=inn, idle=6, kicks=list(kicks), cam=list(cam), o=(left + width / 2, 1100), html=f'<img class="el" src="../img/el/{src}" style="left:{left}px;bottom:668px;width:{width}px">', z=4)
def card(i, t0, t1, src, top=1275):
    return dict(id=i, t0=t0, t1=t1, inn="rise", o=(540, top + 60), html=f'<div class="card" style="left:115px;top:{top}px;width:850px;transform:rotate(-1deg)"><img src="../img/scr/{src}"></div>', z=6)
def countdown(n, t0):   # the 3-2-1 guessing pause (quiz grammar): one number every 0.65 s over the counter
    return [dict(id=f"cd{n}{k}", t0=t0 + i * 0.65, t1=t0 + i * 0.65 + 0.6, inn="pop", o=(540, 860),
                 html=f'<div class="ring" style="left:370px;top:690px;width:340px;height:340px;font-size:230px;background:var(--cream);color:var(--red)">{k}</div>', z=8)
            for i, k in enumerate((3, 2, 1))]


def rounds(T, R):
    w = T.w; out = []
    # 1: lemons
    out += countdown(1, T.e("s03b") + 0.15)
    a = w("s04", "five|5") - 0.04
    out += [pill("a1", a, R[2], 590, "5 LEMONS"), el("l5", a, R[2], "lemons5.png", 190, 700, kicks=[w("s04b", "225")]),
            tag("t1", w("s04b", "225") - 0.04, R[2], 330, 800, "≈ 225 ml juice", 2), card("c1", w("s04b", "about") - 0.06, R[2], "lemons_row.png")]
    # 2: ice (the approved style frame)
    out += [ring(2, R[2], R[3]), dict(id="q2", t0=w("s05b", "how") - 0.04, t1=R[3], inn="flip", o=(540, 500), html='<div class="h" style="top:455px;font-size:82px">HOW MUCH ICE?</div>', z=5)]
    out += countdown(2, T.e("s05b") + 0.15)
    a = w("s06", "three|3") - 0.04
    out += [pill("a2", a, R[3], 590, "3 kg"), el("ice", a, R[3], "ice.png", 350, 380, cam=[(w("s06b", "quarter") - 0.1, 0.55, 1.1, 540, 1252)]),
            tag("t2a", w("s06b", "half") - 0.04, R[3], 110, 800, "1.2 kg glasses", -3), tag("t2b", w("s06b", "half", 2) - 0.04, R[3], 620, 760, "1.2 kg shaking", 2),
            tag("t2c", w("s06b", "quarter") - 0.04, R[3], 650, 880, "+ ¼ for melt", -1), card("c2", w("s06b", "half") - 0.1, R[3], "ice_card.png", 1262)]
    # 3: bourbon
    out += [ring(3, R[3], R[4]), dict(id="q3", t0=w("s07b", "how") - 0.04, t1=R[4], inn="flip", o=(540, 500), html='<div class="h" style="top:460px;font-size:74px">HOW MUCH BOURBON?</div>', z=5)]
    out += countdown(3, T.e("s07b") + 0.15)
    a = w("s08", "360") - 0.04
    out += [pill("a3", a, R[4], 590, "360 ml"), el("bot3", a, R[4], "bottle.png", 190, 290),
            dict(id="bc", t0=a + 0.35, t1=R[4], inn="rise", o=(780, 920), html='<div class="card" style="left:590px;top:860px;width:380px;transform:rotate(2deg)"><div style="width:360px;height:96px;background:url(../img/scr/batch_card.png) 0 0/360px auto"></div></div>', z=6),
            tag("t3", w("s08b", "less") - 0.04, R[4], 230, 1275, "less than half a bottle", -1)]
    # 4: water, the hard one
    out += [ring(4, R[4], R[5]), pill("hard", w("s09", "hard") - 0.04, R[5], 440, "THE HARD ONE", 56),
            dict(id="q4", t0=w("s09b", "how") - 0.04, t1=R[5], inn="flip", o=(540, 600), html='<div class="h" style="top:560px;font-size:72px;line-height:1.05">HOW MUCH WATER<br>GOES IN THE BATCH?</div>', z=5)]
    out += countdown(4, T.e("s09b") + 0.15)
    a = w("s10", "70|seventy") - 0.04
    out += [pill("a4", a, R[5], 730, "70 ml", 110), el("sr4", a, R[5], "sour.png", 340, 400),
            tag("t4a", w("s10b", "diluted") - 0.04, R[5], 90, 960, "already diluted", -3), tag("t4b", w("s10b", "shake") - 0.04, R[5], 680, 1010, "5 sec shake", 2),
            card("c4", w("s10b", "diluted") - 0.1, R[5], "batch_row.png")]
    # 5: syrup, no answer
    out += [ring(5, R[5], R[6]), dict(id="q5", t0=w("s11b", "how") - 0.04, t1=R[6], inn="flip", o=(540, 540), html='<div class="h" style="top:455px;font-size:82px;line-height:1.05">HOW MUCH<br>SUGAR SYRUP?</div>', z=5),
            el("sr5", R[5] + 0.2, R[6], "sour.png", 340, 400), pill("qm", w("s11b", "syrup") - 0.04, R[6], 690, "?", 130),
            pill("cya", w("s11c", "comment") - 0.04, R[6], 1270, "COMMENT YOUR ANSWER", 60, red=False, inn="rise")]
    # end card: the kitchen again, the three props back on the counter
    e = R[6]
    out += [dict(id="logo", t0=e + 0.05, inn="pop", o=(540, 350), html='<img src="../img/el/logo.png" style="position:absolute;left:420px;top:230px;width:240px">', z=6),
            dict(id="wo", t0=w("s12", "works") - 0.04, inn="flip", o=(540, 580), html='<div class="h" style="top:520px;font-size:92px;line-height:1.05">WORKS OUT<br>THE DRINKS</div>', z=6),
            pill("fyp", w("s12", "party") - 0.4, None, 715, "FOR YOUR PARTY.", 80), pill("url", T.e("s12") + 0.05, None, 1300, "elixiary.com", 52, red=False, inn="rise"),
            el("lemE", e + 0.1, None, "lemons6.png", 92, 300), el("srE", e + 0.2, None, "sour.png", 370, 340), el("botE", e + 0.3, None, "bottle.png", 722, 225)]
    return out


def sfx(T):
    return [(0.02, "elx-glass-clink.wav", -12), (T.w("s02", "eight|8") - 0.04, "elx-paper-tap.wav", -12),
            (T.w("s02b", "eight|8") - 0.04, "elx-rubber-stamp.wav", -13), (T.w("s02b", "whiskey") + 0.1, "elx-paper-slap.wav", -15),
            (T.s("s03") - 0.08, "elx-pub-bell.wav", -16)] + round_sfx(T)


def round_sfx(T):
    w = T.w; out = []
    for q, ans in (("s03b", w("s04", "five|5")), ("s05b", w("s06", "three|3")), ("s07b", w("s08", "360")), ("s09b", w("s10", "70|seventy"))):
        out += [(T.e(q) + 0.15, "elx-countdown-ticktock-a.wav", -17), (ans - 0.04, "elx-rubber-stamp.wav", -14)]
    for n in ("s05", "s07", "s09", "s11"): out.append((T.s(n) - 0.08, "elx-pub-bell.wav", -17))
    out += [(w("s04b", "about") - 0.06, "elx-paper-slap.wav", -17), (w("s06", "three|3") + 0.05, "elx-ice-scatter.wav", -18),
            (w("s06b", "half") - 0.04, "elx-paper-tap.wav", -18), (w("s06b", "half", 2) - 0.04, "elx-paper-tap.wav", -18), (w("s06b", "quarter") - 0.04, "elx-paper-tap.wav", -18),
            (w("s08", "360") + 0.05, "elx-bottle-set.wav", -18), (w("s10b", "shake") - 0.02, "elx-shaker-rattle-short.wav", -17),
            (w("s11c", "comment") - 0.04, "elx-paper-slap.wav", -16), (T.s("s12") - 0.1, "elx-pub-bell.wav", -18),
            (T.e("s12") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]
    return out


engine.run(dict(here=HERE, title="A01 party math 1", css=CSS, gaps=GAPS, until=None, under=21.5, layers=layers, sfx=sfx,
                music=("t3-generator-upbeat.mp3", -8),
                caps=dict(y=1265, bg="#FFF4EA", ink="#3A2A26", font="600 56px/1.15 F,sans-serif", radius="999px", hide={'s03', 's09b', 's10', 's11c', 's07', 's11b', 's08b', 's07b', 's05', 's01', 's11', 's06b', 's09', 's04', 's06', 's04b', 's02', 's12', 's05b', 's02b', 's03b', 's10b', 's08'})))
