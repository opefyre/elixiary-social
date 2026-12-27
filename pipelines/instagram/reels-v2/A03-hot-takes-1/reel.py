#!/usr/bin/env python3
"""A03 hot-takes-1: Host hot takes No. 1, stop shaking Whiskey Sours one by one (app reels experiment, format 3). Swiss
typographic, Kokoro af_bella, free images. Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1).replace(".f{display:none}", "")
CSS = CSS.replace("url(Archivo.woff2)", "url(assets/Archivo.woff2)").replace(".t{position:absolute;left:100px;right:100px;", ".t{position:absolute;left:106px;right:100px;") + ".grain{inset:-80px!important}"
GAPS = {"s02": 0.35, "s03": 0.5, "s03b": 0.2, "s04": 0.45, "s05": 0.5, "s05b": 0.25, "s06": 0.6}
SHAKE = '<img class="el" src="../img/el/shake.png" style="left:40px;top:1000px;width:1000px;filter:grayscale(1) contrast(1.15)">'


def layers(T):
    b = T.s("s02") - 0.06; c = T.s("s03") - 0.08; d = T.s("s05") - 0.08; f = T.s("s06") - 0.1
    return [
        dict(id="paper", t0=0, html='<div class="blk" style="inset:0;background:var(--paper)"></div>', z=0),
        dict(id="red0", t0=0, t1=b + 0.35, inn="pop", o=(540, 1500), html='<div class="blk" style="left:0;right:0;top:1060px;bottom:0;background:var(--red)"></div>', z=1),
        dict(id="stop", t0=0, t1=b + 0.35, inn="pop", o=(300, 360), kicks=[T.w("s01", "shaking")], html='<div class="t" style="top:268px;font-size:176px">STOP<br>SHAKING</div>', z=5),
        dict(id="ws", t0=0, t1=b + 0.35, inn="pop", o=(400, 650), kicks=[T.w("s01", "whiskey")], html='<div class="t" style="top:600px;font-size:112px;color:var(--red)">WHISKEY SOURS</div>', z=5),
        dict(id="obo", t0=T.w("s01", "one") - 0.04, t1=b + 0.35, inn="slide-l", o=(400, 760), html='<div class="t" style="top:730px;font-size:48px;font-weight:700;letter-spacing:0">ONE BY ONE, AT YOUR OWN PARTY.</div>', z=5),
        dict(id="redf", t0=b, inn="wipe-u", html='<div class="blk" style="inset:0;background:var(--red)"></div>', z=6),
        dict(id="shake", t0=0, idle=0, cam=[(b, 2.6, 1.12, 540, 1400)], o=(540, 1450), html=SHAKE, z=7),
        dict(id="yeu", t0=b + 0.1, inn="slide-l", o=(300, 290), html='<div class="t" style="top:268px;font-size:60px;font-weight:700;letter-spacing:0;color:var(--paper)">YOU END UP</div>', z=8),
        dict(id="stuck", t0=T.w("s02", "stuck") - 0.04, inn="stamp", o=(420, 500), html='<div class="t" style="top:350px;font-size:150px;color:var(--paper)">STUCK BEHIND<br>THE BAR</div>', z=8),
        dict(id="nwg", t0=T.w("s02", "not") - 0.04, inn="slide-r", o=(500, 850), kicks=[T.w("s02", "guests")], html='<div class="chip" style="left:100px;top:810px;font-size:64px">NOT WITH YOUR GUESTS.</div>', z=8),
        # s03-s04: batch it (the approved style frame, laid out above the caption rail)
        dict(id="pap2", t0=c, inn="wipe-u", html='<div class="blk" style="inset:0;background:var(--paper)"></div>', z=10),
        dict(id="batch", t0=c + 0.08, inn="stamp", o=(330, 420), html='<div class="t" style="top:272px;font-size:170px;line-height:.92">BATCH<br>IT.</div>', z=11),
        dict(id="btl", t0=c + 0.2, inn="rise", idle=6, o=(870, 600), html='<img class="el" src="../img/el/bottle.png" style="left:780px;top:250px;width:190px;filter:grayscale(1) contrast(1.15) drop-shadow(14px 18px 0 rgba(18,18,18,.18))">', z=11),
        dict(id="morn", t0=T.w("s03", "morning") - 0.04, inn="slide-l", o=(300, 620), html='<div class="chip" style="left:100px;top:590px">THAT MORNING</div>', z=11),
        dict(id="card", t0=T.w("s03b", "bourbon") - 0.06, inn="rise", o=(360, 1090),
             html='<div class="card" style="left:100px;top:870px;width:520px"><img src="../img/scr/batch_card.png"></div><div class="hl" style="position:absolute;left:112px;top:1080px;width:500px;height:52px;border:6px solid var(--red);visibility:hidden"></div><div class="hl2" style="position:absolute;left:112px;top:1186px;width:500px;height:76px;border:6px solid var(--red);visibility:hidden"></div>', show=[(T.w("s03b", "seventy|70") - 0.04, ".hl"), (T.w("s04", "five|5") - 0.04, ".hl2")], z=11),
        dict(id="water", t0=T.w("s03b", "seventy|70") - 0.04, inn="stamp", o=(330, 720), html='<div class="chip red" style="left:100px;top:685px;font-size:66px">+ 70 ML WATER</div>', z=12),
        dict(id="fridge", t0=T.w("s03b", "fridge") - 0.04, inn="slide-l", o=(300, 820), html='<div class="chip" style="left:100px;top:785px;font-size:44px">INTO THE FRIDGE</div>', z=12),
        dict(id="arr", t0=T.w("s04", "guests") - 0.04, inn="slide-r", o=(780, 1020), html='<div class="chip" style="left:650px;top:975px;font-size:36px">WHEN GUESTS<br>ARRIVE</div>', z=12),
        dict(id="sec", t0=T.w("s04", "five|5") - 0.04, inn="stamp", o=(780, 1145), kicks=[T.w("s04", "shake")], html='<div class="t" style="top:1085px;left:650px;right:auto;white-space:nowrap;font-size:120px;color:var(--red)">5 SEC</div>', z=12),
        dict(id="spd", t0=T.w("s04", "shake") - 0.04, inn="slide-r", o=(780, 1260), html='<div class="t" style="top:1215px;left:654px;right:auto;white-space:nowrap;font-size:44px;font-weight:700;letter-spacing:0">SHAKE<br>PER DRINK</div>', z=12),
        # s05: the question
        dict(id="red2", t0=d, inn="wipe-u", html='<div class="blk" style="inset:0;background:var(--red)"></div>', z=13),
        dict(id="shake2", t0=d + 0.1, inn="rise", idle=8, o=(540, 1450), html=SHAKE, z=14),
        dict(id="qb", t0=T.w("s05", "batch") - 0.04, inn="stamp", o=(330, 380), html='<div class="t" style="top:274px;font-size:210px;color:var(--paper)">BATCH</div>', z=15),
        dict(id="qor", t0=T.w("s05", "or") - 0.04, inn="pop", o=(160, 520), html='<div class="t" style="top:480px;font-size:60px;font-weight:700;letter-spacing:0">OR</div>', z=15),
        dict(id="qs", t0=T.w("s05", "shake") - 0.04, inn="stamp", o=(360, 640), html='<div class="t" style="top:560px;font-size:118px;color:var(--paper);line-height:.95">SHAKE TO<br>ORDER?</div>', z=15),
        dict(id="cy", t0=T.w("s05b", "comment") - 0.04, inn="slide-l", o=(300, 860), kicks=[T.w("s05b", "yours")], html='<div class="chip" style="left:100px;top:820px;font-size:60px">COMMENT YOURS.</div>', z=15),
        # s06: end card
        dict(id="pap3", t0=f, inn="wipe-u", html='<div class="blk" style="inset:0;background:var(--paper)"></div>', z=16),
        dict(id="logo", t0=f + 0.08, inn="pop", o=(230, 410), html='<img src="../img/el/logo.png" style="position:absolute;left:100px;top:280px;width:260px">', z=17),
        dict(id="endt", t0=T.w("s06", "batches") - 0.04, inn="slide-l", o=(400, 700), html='<div class="t" style="top:610px;font-size:118px;line-height:.95">BATCHES<br>ANY DRINK</div>', z=17),
        dict(id="endg", t0=T.w("s06", "guests") - 0.3, inn="pop", o=(400, 900), html='<div class="t" style="top:860px;font-size:84px;color:var(--red)">FOR YOUR GUESTS.</div>', z=17),
        dict(id="url", t0=T.e("s06") + 0.05, inn="rise", o=(300, 1040), html='<div class="chip" style="left:100px;top:1010px;font-size:48px">ELIXIARY.COM</div>', z=17),
        dict(id="btl2", t0=T.w("s06", "drink") - 0.04, inn="rise", idle=6, o=(840, 1400), html='<img class="el" src="../img/el/bottle.png" style="left:720px;top:1060px;width:230px;filter:grayscale(1) contrast(1.15) drop-shadow(14px 18px 0 rgba(18,18,18,.18))">', z=17),
        dict(id="gr", t0=0, html='<div class="grain" id="grain"></div>', z=19),
    ]


def sfx(T):
    b = T.s("s02") - 0.06
    return [(0.02, "elx-shaker-rattle-short.wav", -12), (T.w("s01", "one") - 0.04, "elx-paper-tap.wav", -15),
            (b, "elx-page-flip.wav", -15), (T.w("s02", "stuck") - 0.04, "elx-rubber-stamp.wav", -14),
            (T.w("s02", "not") - 0.04, "elx-paper-slap.wav", -16),
            (T.s("s03") - 0.08, "elx-page-flip.wav", -15), (T.s("s03") + 0.0, "elx-rubber-stamp.wav", -15),
            (T.w("s03b", "bourbon") - 0.06, "elx-bottle-set.wav", -16), (T.w("s03b", "seventy|70") - 0.04, "elx-paper-slap.wav", -16),
            (T.w("s03b", "fridge") - 0.04, "elx-fridge.wav", -18), (T.w("s04", "guests") - 0.04, "elx-paper-tap.wav", -16), (T.w("s04", "five|5") - 0.04, "elx-rubber-stamp.wav", -15),
            (T.w("s04", "shake") - 0.02, "elx-shaker-rattle-short.wav", -15),
            (T.s("s05") - 0.08, "elx-page-flip.wav", -15), (T.w("s05", "batch") - 0.04, "elx-rubber-stamp.wav", -15),
            (T.w("s05", "shake") - 0.04, "elx-rubber-stamp.wav", -15), (T.w("s05b", "comment") - 0.04, "elx-paper-tap.wav", -16),
            (T.s("s06") - 0.1, "elx-page-flip.wav", -16), (T.e("s06") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]


engine.run(dict(here=HERE, title="A03 hot takes 1", css=CSS, gaps=GAPS, until=None, under=21.5, layers=layers, sfx=sfx,
                music=("t3-generator-upbeat.mp3", -8),
                caps=dict(y=1305, bg="#121212", ink="#F2EFE8", font="700 54px/1.15 R,sans-serif", radius="0px", hide={"s01", "s02", "s05", "s05b", "s06"}, spell={"seventy millilitres": "70~ml", "five-second": "5-second"})))
