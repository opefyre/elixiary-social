#!/usr/bin/env python3
"""A02 night-kits-1: Themed night kits No. 1, Aperitivo night for six (app reels experiment, format 2). Editorial collage,
Kokoro bf_isabella, free images. Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1).replace(".f{display:none}", "")
GAPS = {"s01b": 0.2, "s02": 0.4, "s03": 0.45, "s04": 0.45, "s04b": 0.2, "s04c": 0.25, "s05": 0.45, "s05b": 0.2, "s06": 0.45, "s06b": 0.3, "s07": 0.6, "s07b": 0.25}
CAM = [(0.0, 7.0, 1.04, 540, 900)]


def layers(T):
    pl, two = T.w("s01b", "plan|planned"), T.s("s02") - 0.06
    sp, ng = T.w("s02", "spritz"), T.w("s02", "negroni")
    c, d, e, f, g = (T.s(x) - 0.1 for x in ("s03", "s04", "s05", "s06", "s07"))
    return [
        dict(id="pl", t0=0, html='<div class="pl"></div>', cam=CAM, z=0),
        dict(id="a1", t0=0, t1=two, inn="pop", o=(400, 380), html='<div class="scrap ink" style="left:110px;top:300px;font-size:150px;transform:rotate(-2deg)">APERITIVO</div><div class="tape" style="left:150px;top:282px;transform:rotate(-8deg)"></div>', z=5),
        dict(id="a2", t0=0, t1=two, inn="pop", o=(470, 570), html='<div class="scrap ink" style="left:270px;top:490px;font-size:150px;transform:rotate(1.5deg)">NIGHT</div>', z=5),
        dict(id="a3", t0=0, t1=two, inn="pop", o=(720, 720), kicks=[T.w("s01", "six|6")], html='<div class="scrap red" style="left:560px;top:670px;font-size:84px;transform:rotate(-3deg)">FOR SIX</div>', z=6),
        dict(id="toast", t0=0, t1=two, idle=10, cam=CAM, kicks=[pl], o=(540, 1200), html='<img class="el" src="../img/el/toast.png" style="left:150px;top:820px;width:780px;transform:rotate(2deg)">', z=3),
        dict(id="plan", t0=pl - 0.04, t1=two, inn="stamp", o=(330, 880), html='<div class="scrap cream" style="left:130px;top:830px;font-size:70px;transform:rotate(-5deg)">the whole plan</div>', z=7),
        dict(id="d2", t0=two, inn="slide-l", o=(400, 340), html='<div class="scrap red" style="left:112px;top:275px;font-size:120px;transform:rotate(-2deg)">2 DRINKS</div><div class="tape" style="left:140px;top:258px;transform:rotate(-7deg)"></div>', z=6),
        dict(id="sp", t0=two + 0.25, inn="drop", idle=8, cam=CAM, kicks=[sp], o=(300, 1100), html='<img class="el" src="../img/el/spritz.png" style="left:80px;top:560px;width:470px;transform:rotate(-4deg)">', z=3),
        dict(id="spl", t0=sp + 0.1, inn="stamp", o=(300, 1180), html='<div class="scrap ink" style="left:130px;top:1150px;font-size:66px;transform:rotate(-3deg)">APEROL SPRITZ</div>', z=6),
        dict(id="ng", t0=two + 0.5, inn="drop", idle=8, cam=CAM, kicks=[ng], o=(760, 1150), html='<img class="el" src="../img/el/negroni.png" style="left:545px;top:700px;width:440px;transform:rotate(4deg)">', z=3),
        dict(id="ngl", t0=ng + 0.1, inn="stamp", o=(760, 1180), html='<div class="scrap ink" style="left:610px;top:1150px;font-size:66px;transform:rotate(2deg)">NEGRONI</div>', z=6),
        # s03: the Spritz
        dict(id="p3", t0=c, inn="slide-r", html='<div class="pl"></div>', z=8),
        dict(id="spt", t0=c + 0.08, inn="stamp", o=(330, 330), html='<div class="scrap red" style="left:112px;top:275px;font-size:120px;transform:rotate(-2deg)">SPRITZ</div><div class="tape" style="left:150px;top:258px;transform:rotate(-7deg)"></div>', z=9),
        dict(id="sp3", t0=c + 0.15, inn="rise", idle=8, o=(330, 1000), html='<img class="el" src="../img/el/spritz.png" style="left:60px;top:560px;width:480px;transform:rotate(-3deg)">', z=9),
        dict(id="s60", t0=T.w("s03", "60ml|60|sixty") - 0.04, inn="stamp", o=(760, 520), html='<div class="scrap ink" style="left:520px;top:470px;font-size:72px;transform:rotate(2deg)">60 ML APEROL</div>', z=10),
        dict(id="sic", t0=T.w("s03", "ice") - 0.04, inn="slide-r", o=(760, 650), html='<div class="scrap cream" style="left:600px;top:610px;font-size:64px;transform:rotate(-2deg)">over ice</div>', z=10),
        dict(id="s90", t0=T.w("s03", "90|ninety") - 0.04, inn="stamp", o=(760, 790), html='<div class="scrap red" style="left:480px;top:740px;font-size:52px;transform:rotate(1.5deg)">+ 90 PROSECCO</div>', z=10),
        dict(id="scard", t0=T.w("s03", "90|ninety") + 0.4, inn="rise", o=(780, 1150), html='<div class="card" style="left:500px;top:930px;width:460px;transform:rotate(2deg)"><div style="width:440px;height:116px;background:url(../img/scr/batch_cards.png) 0 0/897px auto"></div><div style="width:440px;height:101px;background:url(../img/scr/batch_cards.png) 0 -159px/897px auto"></div></div><div class="tape" style="left:740px;top:912px;transform:rotate(4deg)"></div>', z=10),
        # s04: batch the Negroni (the approved style frame)
        dict(id="p4", t0=d, inn="slide-l", html='<div class="pl"></div>', z=12),
        dict(id="thn", t0=d + 0.08, inn="slide-l", o=(340, 490), html='<div class="scrap cream" style="left:140px;top:430px;font-size:62px;transform:rotate(-3deg)">the Negroni</div>', z=13),
        dict(id="bat", t0=T.w("s04", "batchit|batch") - 0.04, inn="stamp", o=(430, 350), html='<div class="scrap red" style="left:110px;top:270px;font-size:120px;font-family:R,sans-serif;transform:rotate(-1.5deg)">BATCH IT</div>', z=14),
        dict(id="ng4", t0=d + 0.2, inn="drop", idle=8, o=(270, 780), html='<img class="el" src="../img/el/negroni.png" style="left:70px;top:560px;width:390px;transform:rotate(-3deg)">', z=13),
        dict(id="gin", t0=T.w("s04b", "gin") - 0.04, inn="slide-r", o=(670, 545), html='<div class="scrap ink" style="left:610px;top:510px;font-size:70px;transform:rotate(1deg)">GIN 180</div>', z=14),
        dict(id="cam", t0=T.w("s04b", "campari") - 0.04, inn="slide-r", o=(710, 645), html='<div class="scrap ink" style="left:590px;top:610px;font-size:70px;transform:rotate(-1deg)">CAMPARI 180</div>', z=14),
        dict(id="ver", t0=T.w("s04b", "vermouth") - 0.04, inn="slide-r", o=(720, 745), html='<div class="scrap ink" style="left:545px;top:710px;font-size:70px;transform:rotate(1deg)">VERMOUTH 180</div>', z=14),
        dict(id="wat", t0=T.w("s04b", "80|eighty") - 0.04, inn="stamp", o=(770, 850), html='<div class="scrap red" style="left:545px;top:815px;font-size:64px;transform:rotate(-2deg)">+ 80 WATER</div>', z=14),
        dict(id="frz", t0=T.w("s04c", "into") - 0.04, inn="stamp", o=(720, 960), kicks=[T.w("s04c", "freezer")], html='<div class="scrap cream" style="left:470px;top:905px;font-size:64px;transform:rotate(1.5deg)">into the freezer</div>', z=14),
        dict(id="ncard", t0=T.w("s04b", "180|oneeighty") - 0.04, inn="rise", o=(450, 1240), html='<div class="card" style="left:200px;top:1050px;width:500px;transform:rotate(-1.5deg)"><img src="../img/scr/negroni_card.png"></div><div class="tape" style="left:400px;top:1030px;transform:rotate(-3deg)"></div>', z=13),
        # s05: to buy
        dict(id="p5", t0=e, inn="slide-r", html='<div class="pl"></div>', z=16),
        dict(id="tb", t0=e + 0.08, inn="stamp", o=(300, 330), html='<div class="scrap red" style="left:112px;top:275px;font-size:110px;transform:rotate(-2deg)">TO BUY</div><div class="tape" style="left:150px;top:258px;transform:rotate(-7deg)"></div>', z=17),
        dict(id="tbc", t0=T.w("s05", "bottle") - 0.04, inn="rise", o=(540, 560), html='<div class="card" style="left:110px;top:440px;width:860px;transform:rotate(1deg)"><img src="../img/scr/to_buy.png"></div>', z=17),
        dict(id="pro", t0=T.w("s05b", "540ml|540") - 0.04, inn="slide-l", o=(400, 840), html='<div class="scrap ink" style="left:110px;top:790px;font-size:66px;transform:rotate(-1.5deg)">540 ML PROSECCO, COLD</div>', z=17),
        dict(id="icec", t0=T.w("s05b", "two") - 0.04, inn="rise", o=(540, 1020), html='<div class="card" style="left:110px;top:950px;width:860px;transform:rotate(-1deg)"><img src="../img/scr/ice_card.png"></div>', z=17),
        dict(id="ice", t0=T.w("s05b", "kilos") - 0.04, inn="stamp", o=(300, 1180), html='<div class="scrap red" style="left:130px;top:1130px;font-size:72px;transform:rotate(2deg)">2.5 KG ICE</div>', z=18),
        dict(id="sp5", t0=T.w("s05b", "540ml|540") - 0.04, inn="rise", idle=8, o=(820, 1350), html='<img class="el" src="../img/el/spritz.png" style="left:690px;top:1120px;width:300px;transform:rotate(5deg)">', z=17),
        # s06: pour
        dict(id="p6", t0=f, inn="slide-l", html='<div class="pl"></div>', z=20),
        dict(id="wga", t0=T.w("s06", "guests") - 0.04, inn="slide-l", o=(380, 330), html='<div class="scrap cream" style="left:120px;top:280px;font-size:72px;transform:rotate(-2deg)">when guests arrive</div>', z=21),
        dict(id="ng6", t0=f + 0.15, inn="rise", idle=10, o=(560, 1000), html='<img class="el" src="../img/el/negroni.png" style="left:290px;top:640px;width:520px;transform:rotate(3deg)">', z=21),
        dict(id="p103", t0=T.w("s06", "103ml|103") - 0.04, inn="stamp", o=(420, 480), html='<div class="scrap red" style="left:120px;top:420px;font-size:110px;transform:rotate(1.5deg)">POUR 103 ML</div>', z=22),
        dict(id="oi6", t0=T.w("s06", "ice") - 0.04, inn="slide-r", o=(800, 620), html='<div class="scrap ink" style="left:660px;top:580px;font-size:70px;transform:rotate(-2deg)">OVER ICE</div>', z=22),
        dict(id="done", t0=T.w("s06b", "done") - 0.04, inn="stamp", o=(330, 1330), html='<div class="scrap red" style="left:150px;top:1250px;font-size:120px;transform:rotate(-6deg)">DONE.</div>', z=23),
        # s07: end card
        dict(id="p7", t0=g, inn="slide-r", html='<div class="pl"></div>', z=24),
        dict(id="logo", t0=g + 0.08, inn="pop", o=(230, 400), html='<img src="../img/el/logo.png" style="position:absolute;left:110px;top:270px;width:240px">', z=25),
        dict(id="plan7", t0=T.w("s07", "plans") - 0.04, inn="stamp", o=(420, 650), html='<div class="scrap ink" style="left:110px;top:590px;font-size:110px;transform:rotate(-2deg)">PLANS THE NIGHT.</div>', z=25),
        dict(id="host", t0=T.w("s07b", "host") - 0.3, inn="stamp", o=(330, 820), html='<div class="scrap red" style="left:150px;top:770px;font-size:96px;transform:rotate(2deg)">YOU HOST.</div>', z=25),
        dict(id="url", t0=T.e("s07b") + 0.05, inn="slide-l", o=(300, 960), html='<div class="scrap cream" style="left:130px;top:920px;font-size:56px;transform:rotate(-1deg)">elixiary.com</div>', z=25),
        dict(id="toast7", t0=T.w("s07", "plans"), inn="rise", idle=8, o=(700, 1400), html='<img class="el" src="../img/el/toast.png" style="left:420px;top:1080px;width:560px;transform:rotate(3deg)">', z=25),
    ]


def sfx(T):
    return [(0.02, "elx-paper-slap.wav", -12), (T.w("s01b", "plan|planned") - 0.04, "elx-rubber-stamp.wav", -14),
            (T.s("s02") - 0.06, "elx-paper-unfold.wav", -14), (T.w("s02", "spritz") - 0.04, "elx-glass-clink.wav", -14),
            (T.w("s02", "negroni") - 0.04, "elx-ice-clink.wav", -14),
            (T.s("s03") - 0.1, "elx-paper-unfold.wav", -15), (T.w("s03", "60ml|60|sixty") - 0.04, "elx-paper-slap.wav", -16), (T.w("s03", "90|ninety") - 0.04, "elx-soda-fizz.wav", -18),
            (T.s("s04") - 0.1, "elx-paper-unfold.wav", -15), (T.w("s04", "batchit|batch") - 0.04, "elx-rubber-stamp.wav", -15), (T.w("s04b", "80|eighty") - 0.04, "elx-paper-slap.wav", -16),
            (T.w("s04c", "into") - 0.04, "elx-fridge.wav", -18), (T.s("s05") - 0.1, "elx-paper-unfold.wav", -15), (T.w("s05", "bottle") - 0.04, "elx-paper-tap.wav", -16),
            (T.w("s05b", "kilos") - 0.04, "elx-ice-scatter.wav", -17), (T.s("s06") - 0.1, "elx-paper-unfold.wav", -15), (T.w("s06", "103ml|103") - 0.04, "elx-pour-splash.wav", -17),
            (T.w("s06b", "done") - 0.04, "elx-rubber-stamp.wav", -14), (T.s("s07") - 0.1, "elx-paper-unfold.wav", -16),
            (T.e("s07b") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]


engine.run(dict(here=HERE, title="A02 night kits 1", css=CSS, gaps=GAPS, until=None, under=20, tp=-2.6, layers=layers, sfx=sfx,
                music=("t2-recipes-soft.mp3", -8),
                caps=dict(y=1272, bg="#151313", ink="#EFE6D6", font="400 58px/1.15 A,sans-serif", radius="4px", hide={"s01", "s01b", "s02", "s03", "s04", "s04b", "s04c", "s05", "s05b", "s06", "s06b", "s07", "s07b"})))
