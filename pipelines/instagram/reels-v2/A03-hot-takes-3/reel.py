#!/usr/bin/env python3
"""A03 hot-takes-3: Host hot takes No. 3, your party runs out of ice (app reels experiment, format 3). Swiss
typographic, Kokoro bf_isabella, free images. Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1).replace(".f{display:none}", "")
CSS = CSS.replace("url(Archivo.woff2)", "url(assets/Archivo.woff2)").replace(".t{position:absolute;left:100px;right:100px;", ".t{position:absolute;left:106px;right:100px;") + ".grain{inset:-80px!important}"
GAPS = {"s02": 0.4, "s03": 0.45, "s04": 0.45, "s05": 0.55, "s05b": 0.25, "s06": 0.6}
ICE = '<img class="el" src="../img/el/ice.png" style="left:90px;top:1010px;width:900px;filter:grayscale(1) contrast(1.15) ">'


def layers(T):
    w = T.w
    b = T.s("s02") - 0.06; c = T.s("s03") - 0.08; d = T.s("s05") - 0.08; f = T.s("s06") - 0.1
    return [
        dict(id="paper", t0=0, html='<div class="blk" style="inset:0;background:var(--paper)"></div>', z=0),
        dict(id="red0", t0=0, inn="pop", o=(540, 1500), html='<div class="blk" style="left:0;right:0;top:1060px;bottom:0;background:var(--red)"></div>', z=1),
        dict(id="ro", t0=0, t1=b + 0.35, inn="pop", o=(300, 330), html='<div class="t" style="top:268px;font-size:96px">YOUR PARTY<br>RUNS OUT</div>', z=5),
        dict(id="oi", t0=0, t1=b + 0.35, inn="stamp", o=(400, 560), kicks=[w("s01", "ice")], html='<div class="t" style="top:470px;font-size:190px;color:var(--red)">OF ICE</div>', z=5),
        dict(id="bd", t0=w("s01", "before") - 0.04, t1=b + 0.35, inn="slide-l", o=(400, 740), kicks=[w("s01", "drinks")], html='<div class="t" style="top:700px;font-size:50px;font-weight:700;letter-spacing:0">BEFORE IT RUNS OUT OF DRINKS.</div>', z=5),
        dict(id="ice", t0=0, idle=6, cam=[(b, 2.6, 1.1, 540, 1400)], o=(540, 1400), html=ICE, z=7),
        dict(id="redf", t0=b, t1=c + 0.4, inn="wipe-u", html='<div class="blk" style="left:0;right:0;top:0;height:1060px;background:var(--red)"></div>', z=6),
        dict(id="eg", t0=w("s02", "eight|8") - 0.04, inn="slide-l", o=(300, 300), html='<div class="chip" style="left:100px;top:268px;font-size:56px">8 GUESTS · 2 DRINKS</div>', z=8),
        dict(id="ph", t0=w("s02", "guests") + 0.1, inn="rise", o=(540, 440), html='<div class="card" style="left:100px;top:380px;width:880px"><img src="../img/scr/party_head.png"></div>', z=8),
        dict(id="kg", t0=w("s02", "kilos") - 0.3, inn="stamp", o=(420, 700), html='<div class="t" style="top:560px;font-size:260px;color:var(--paper)">3.5 KG</div>', z=8),
        dict(id="pap2", t0=c, inn="wipe-u", html='<div class="blk" style="left:0;right:0;top:0;height:1060px;background:var(--paper)"></div>', z=10),
        dict(id="ig", t0=w("s03", "glasses") - 0.04, inn="slide-l", o=(300, 300), html='<div class="chip" style="left:100px;top:270px;font-size:58px">IN THE GLASSES</div>', z=11),
        dict(id="fs", t0=w("s03", "shaking") - 0.04, inn="slide-l", o=(300, 400), html='<div class="chip" style="left:100px;top:370px;font-size:58px">FOR SHAKING</div>', z=11),
        dict(id="qm", t0=w("s03", "quarter") - 0.04, inn="stamp", o=(330, 500), kicks=[w("s03", "melt")], html='<div class="chip red" style="left:100px;top:470px;font-size:58px">+ A QUARTER FOR MELT</div>', z=11),
        dict(id="ic", t0=w("s03", "melt") + 0.1, inn="rise", o=(540, 660), html='<div class="card" style="left:100px;top:600px;width:880px"><img src="../img/scr/ice_card.png"></div>', z=11),
        dict(id="gb", t0=w("s04", "bags") - 0.04, inn="stamp", o=(330, 860), html='<div class="t" style="top:800px;font-size:96px">GET THE BAGS</div>', z=12),
        dict(id="db", t0=w("s04", "day") - 0.04, inn="slide-r", o=(330, 950), html='<div class="t" style="top:905px;font-size:70px;color:var(--red)">THE DAY BEFORE.</div>', z=12),
        dict(id="row", t0=w("s04", "bags") + 0.15, inn="rise", o=(540, 1110), html='<div class="card" style="left:100px;top:1000px;width:880px"><img src="../img/scr/get_ice_row.png"></div>', z=13),
        dict(id="red2", t0=d, inn="wipe-u", html='<div class="blk" style="inset:0;background:var(--red)"></div>', z=14),
        dict(id="ice2", t0=d + 0.1, inn="rise", idle=8, o=(540, 1450), html=ICE, z=15),
        dict(id="qh", t0=w("s05", "how") - 0.04, inn="stamp", o=(330, 380), html='<div class="t" style="top:274px;font-size:150px;color:var(--paper);line-height:.95">HOW MUCH<br>ICE?</div>', z=16),
        dict(id="qp", t0=w("s05", "party") - 0.04, inn="slide-l", o=(330, 620), html='<div class="t" style="top:580px;font-size:72px;font-weight:700;letter-spacing:0">FOR A PARTY?</div>', z=16),
        dict(id="cy", t0=w("s05b", "comment") - 0.04, inn="slide-l", o=(300, 760), kicks=[w("s05b", "yours")], html='<div class="chip" style="left:100px;top:720px;font-size:60px">COMMENT YOURS.</div>', z=16),
        dict(id="pap3", t0=f, inn="wipe-u", html='<div class="blk" style="inset:0;background:var(--paper)"></div>', z=17),
        dict(id="logo", t0=f + 0.08, inn="pop", o=(230, 410), html='<img src="../img/el/logo.png" style="position:absolute;left:100px;top:280px;width:260px">', z=18),
        dict(id="endt", t0=w("s06", "works") - 0.04, inn="slide-l", o=(400, 700), html='<div class="t" style="top:610px;font-size:118px;line-height:.95">WORKS OUT<br>THE ICE</div>', z=18),
        dict(id="endg", t0=w("s06", "party") - 0.3, inn="pop", o=(400, 900), html='<div class="t" style="top:860px;font-size:84px;color:var(--red)">FOR YOUR PARTY.</div>', z=18),
        dict(id="url", t0=T.e("s06") + 0.05, inn="rise", o=(300, 1040), html='<div class="chip" style="left:100px;top:1010px;font-size:48px">ELIXIARY.COM</div>', z=18),
        dict(id="gr", t0=0, html='<div class="grain" id="grain"></div>', z=19),
    ]


def sfx(T):
    w = T.w; b = T.s("s02") - 0.06
    return [(0.02, "elx-ice-scatter.wav", -13), (w("s01", "ice") - 0.04, "elx-rubber-stamp.wav", -15),
            (b, "elx-page-flip.wav", -15), (w("s02", "eight|8") - 0.04, "elx-paper-slap.wav", -16), (w("s02", "kilos") - 0.3, "elx-rubber-stamp.wav", -14),
            (T.s("s03") - 0.08, "elx-page-flip.wav", -15), (w("s03", "glasses") - 0.04, "elx-ice-clink.wav", -16), (w("s03", "shaking") - 0.04, "elx-shaker-rattle-short.wav", -17),
            (w("s03", "quarter") - 0.04, "elx-rubber-stamp.wav", -15), (w("s04", "bags") - 0.04, "elx-ice-scatter.wav", -17),
            (T.s("s05") - 0.08, "elx-page-flip.wav", -15), (w("s05", "how") - 0.04, "elx-rubber-stamp.wav", -15), (w("s05b", "comment") - 0.04, "elx-paper-tap.wav", -16),
            (T.s("s06") - 0.1, "elx-page-flip.wav", -16), (T.e("s06") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]


engine.run(dict(here=HERE, title="A03 hot takes 3", css=CSS, gaps=GAPS, until=None, under=21.5, layers=layers, sfx=sfx,
                music=("t3-generator-upbeat.mp3", -8),
                caps=dict(y=1305, bg="#121212", ink="#F2EFE8", font="700 54px/1.15 R,sans-serif", radius="0px", hide={"s01", "s02", "s04", "s05", "s05b", "s06"})))
