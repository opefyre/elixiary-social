#!/usr/bin/env python3
"""A03 hot-takes-2: Host hot takes No. 2, never more than two cocktails (app reels experiment, format 3). Swiss
typographic, Kokoro bm_lewis, free images. Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1).replace(".f{display:none}", "")
CSS = CSS.replace("url(Archivo.woff2)", "url(assets/Archivo.woff2)").replace(".t{position:absolute;left:100px;right:100px;", ".t{position:absolute;left:106px;right:100px;") + ".grain{inset:-80px!important}"
GAPS = {"s02": 0.35, "s03": 0.5, "s03b": 0.2, "s04": 0.5, "s04b": 0.25, "s05": 0.6}
SHAKE = '<img class="el" src="../img/el/shake.png" style="left:40px;top:1000px;width:1000px;filter:grayscale(1) contrast(1.15)">'


def layers(T):
    w = T.w
    b = T.s("s02") - 0.06; c = T.s("s03") - 0.08; d = T.s("s04") - 0.08; f = T.s("s05") - 0.1
    return [
        dict(id="paper", t0=0, html='<div class="blk" style="inset:0;background:var(--paper)"></div>', z=0),
        dict(id="red0", t0=0, t1=b + 0.35, inn="pop", o=(540, 1500), html='<div class="blk" style="left:0;right:0;top:1060px;bottom:0;background:var(--red)"></div>', z=1),
        dict(id="nev", t0=0, t1=b + 0.35, inn="pop", o=(300, 320), kicks=[w("s01", "never")], html='<div class="t" style="top:268px;font-size:112px">NEVER OFFER</div>', z=5),
        dict(id="m2", t0=0, t1=b + 0.35, inn="pop", o=(400, 450), kicks=[w("s01", "two|2")], html='<div class="t" style="top:395px;font-size:112px;color:var(--red)">MORE THAN 2</div>', z=5),
        dict(id="cyp", t0=w("s01", "cocktails") - 0.04, t1=b + 0.35, inn="slide-l", o=(400, 700), html='<div class="t" style="top:530px;font-size:56px;font-weight:700;letter-spacing:0">COCKTAILS AT YOUR PARTY.</div>', z=5),
        dict(id="sp0", t0=0.3, t1=b + 0.35, inn="rise", idle=6, o=(380, 1300), html='<img class="el" src="../img/el/spritz.png" style="left:230px;top:760px;width:330px;filter:grayscale(1) contrast(1.15) drop-shadow(14px 18px 0 rgba(18,18,18,.18))">', z=4),
        dict(id="ng0", t0=0.45, t1=b + 0.35, inn="rise", idle=6, o=(720, 1300), html='<img class="el" src="../img/el/negroni.png" style="left:580px;top:900px;width:300px;filter:grayscale(1) contrast(1.15) drop-shadow(14px 18px 0 rgba(18,18,18,.18))">', z=4),
        dict(id="redf", t0=b, inn="wipe-u", html='<div class="blk" style="inset:0;background:var(--red)"></div>', z=6),
        dict(id="shake", t0=b, inn="rise", idle=0, cam=[(b, 2.6, 1.12, 540, 1400)], o=(540, 1450), html=SHAKE, z=7),
        dict(id="fb", t0=w("s02", "full") - 0.04, inn="slide-l", o=(300, 300), html='<div class="t" style="top:268px;font-size:84px;color:var(--paper)">A FULL BAR</div>', z=8),
        dict(id="dd", t0=w("s02", "different") - 0.04, inn="stamp", o=(420, 500), html='<div class="t" style="top:380px;font-size:132px;color:var(--paper)">A DIFFERENT<br>DRINK</div>', z=8),
        dict(id="eg", t0=w("s02", "every") - 0.04, inn="slide-r", o=(500, 850), kicks=[w("s02", "night")], html='<div class="chip" style="left:100px;top:700px;font-size:56px">FOR EVERY GUEST, ALL NIGHT.</div>', z=8),
        dict(id="pap2", t0=c, inn="wipe-u", html='<div class="blk" style="inset:0;background:var(--paper)"></div>', z=10),
        dict(id="tip", t0=c + 0.08, inn="stamp", o=(330, 400), html='<div class="t" style="top:272px;font-size:150px;line-height:.92">TWO IS<br>PLENTY.</div>', z=11),
        dict(id="ph", t0=T.s("s03b") - 0.06, inn="rise", o=(540, 660), html='<div class="card" style="left:100px;top:600px;width:880px"><img src="../img/scr/party_head.png"></div>', z=11),
        dict(id="dr", t0=w("s03b", "spritz") - 0.06, inn="rise", o=(360, 880), html='<div class="card" style="left:100px;top:760px;width:520px"><img src="../img/scr/drinks.png"></div>', z=11),
        dict(id="sp", t0=w("s03b", "spritz") - 0.04, inn="rise", idle=6, o=(740, 900), html='<img class="el" src="../img/el/spritz.png" style="left:650px;top:730px;width:200px;filter:grayscale(1) contrast(1.15) drop-shadow(14px 18px 0 rgba(18,18,18,.18))">', z=12),
        dict(id="ng", t0=w("s03b", "negroni") - 0.04, inn="rise", idle=6, o=(890, 950), html='<img class="el" src="../img/el/negroni.png" style="left:810px;top:840px;width:170px;filter:grayscale(1) contrast(1.15) drop-shadow(14px 18px 0 rgba(18,18,18,.18))">', z=12),
        dict(id="buy", t0=w("s03b", "buy") - 0.04, inn="stamp", o=(330, 1070), html='<div class="chip red" style="left:100px;top:1040px;font-size:56px">+ 1 THING TO BUY</div>', z=12),
        dict(id="red2", t0=d, inn="wipe-u", html='<div class="blk" style="inset:0;background:var(--red)"></div>', z=13),
        dict(id="shake2", t0=d + 0.1, inn="rise", idle=8, o=(540, 1450), html=SHAKE, z=14),
        dict(id="q2", t0=w("s04", "two|2") - 0.04, inn="stamp", o=(330, 380), html='<div class="t" style="top:274px;font-size:180px;color:var(--paper)">2 DRINKS</div>', z=15),
        dict(id="qor", t0=w("s04", "or") - 0.04, inn="pop", o=(160, 500), html='<div class="t" style="top:470px;font-size:60px;font-weight:700;letter-spacing:0">OR</div>', z=15),
        dict(id="qf", t0=w("s04", "full") - 0.04, inn="stamp", o=(360, 620), html='<div class="t" style="top:550px;font-size:130px;color:var(--paper)">A FULL BAR?</div>', z=15),
        dict(id="cy", t0=w("s04b", "comment") - 0.04, inn="slide-l", o=(300, 860), kicks=[w("s04b", "yours")], html='<div class="chip" style="left:100px;top:760px;font-size:60px">COMMENT YOURS.</div>', z=15),
        dict(id="pap3", t0=f, inn="wipe-u", html='<div class="blk" style="inset:0;background:var(--paper)"></div>', z=16),
        dict(id="logo", t0=f + 0.08, inn="pop", o=(230, 410), html='<img src="../img/el/logo.png" style="position:absolute;left:100px;top:280px;width:260px">', z=17),
        dict(id="endt", t0=w("s05", "plans") - 0.04, inn="slide-l", o=(400, 700), html='<div class="t" style="top:610px;font-size:118px;line-height:.95">PLANS<br>THE DRINKS</div>', z=17),
        dict(id="endg", t0=w("s05", "party") - 0.3, inn="pop", o=(400, 900), html='<div class="t" style="top:860px;font-size:84px;color:var(--red)">FOR YOUR PARTY.</div>', z=17),
        dict(id="url", t0=T.e("s05") + 0.05, inn="rise", o=(300, 1040), html='<div class="chip" style="left:100px;top:1010px;font-size:48px">ELIXIARY.COM</div>', z=17),
        dict(id="sp3", t0=w("s05", "drinks") - 0.04, inn="rise", idle=6, o=(840, 1400), html='<img class="el" src="../img/el/spritz.png" style="left:700px;top:1040px;width:250px;filter:grayscale(1) contrast(1.15) drop-shadow(14px 18px 0 rgba(18,18,18,.18))">', z=17),
        dict(id="gr", t0=0, html='<div class="grain" id="grain"></div>', z=19),
    ]


def sfx(T):
    w = T.w; b = T.s("s02") - 0.06
    return [(0.02, "elx-glass-clink.wav", -12), (w("s01", "two|2") - 0.04, "elx-rubber-stamp.wav", -15),
            (b, "elx-page-flip.wav", -15), (w("s02", "different") - 0.04, "elx-rubber-stamp.wav", -14), (w("s02", "every") - 0.04, "elx-paper-slap.wav", -16),
            (T.s("s03") - 0.08, "elx-page-flip.wav", -15), (T.s("s03"), "elx-rubber-stamp.wav", -15),
            (w("s03b", "spritz") - 0.04, "elx-ice-clink.wav", -16), (w("s03b", "negroni") - 0.04, "elx-glass-clink.wav", -16), (w("s03b", "buy") - 0.04, "elx-paper-slap.wav", -16),
            (T.s("s04") - 0.08, "elx-page-flip.wav", -15), (w("s04", "two|2") - 0.04, "elx-rubber-stamp.wav", -15), (w("s04", "full") - 0.04, "elx-rubber-stamp.wav", -15),
            (w("s04b", "comment") - 0.04, "elx-paper-tap.wav", -16),
            (T.s("s05") - 0.1, "elx-page-flip.wav", -16), (T.e("s05") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]


engine.run(dict(here=HERE, title="A03 hot takes 2", css=CSS, gaps=GAPS, until=None, under=21.5, layers=layers, sfx=sfx,
                music=("t3-generator-upbeat.mp3", -8),
                caps=dict(y=1305, bg="#121212", ink="#F2EFE8", font="700 54px/1.15 R,sans-serif", radius="0px", hide={"s01", "s02", "s03", "s04", "s04b", "s05"})))
