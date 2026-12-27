#!/usr/bin/env python3
"""A05 bar-texts-3: Texts from your bar No. 3, the Scotch and the amaretto (app reels experiment, format 5). Risograph zine, Kokoro bm_george,
free images. Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]   (engine: ../app-engine/engine.py)"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1).replace(".f{display:none}", "")
CSS = CSS.replace("url(BricolageGrotesque.woff2)", "url(assets/BricolageGrotesque.woff2)").replace("url(Inter-latin.woff2)", "url(assets/Inter-latin.woff2)")
CSS += ".bgp{position:absolute;inset:0;background:var(--paper)} .w{visibility:hidden} .grain{inset:-80px!important} .two{left:106px!important}"
GAPS = {"s02": 0.55, "s02b": 0.2, "s03": 0.55, "s04": 0.55, "s05": 0.5, "s06": 0.6}


def card(T, lid, cls, top, rot, text, ids, t0, z, off="var(--teal)", kick=None):
    """a text from the bar: the words appear on the voice's own stamps across the spoken lines ids[0]..ids[-1]"""
    s, e = T.B[ids[0]][0], T.B[ids[-1]][1]
    stamps = [x["s"] for x in T.tl["words"] if s - 0.3 <= x["s"] < e + 0.05]; words = text.split()
    assert len(stamps) == len(words), (lid, len(stamps), len(words))
    txt = " ".join(f'<span class="w w{i}">{w}</span>' for i, w in enumerate(words))
    return dict(id=lid, t0=t0, inn="rise", o=(510, top + 170), kicks=[kick] if kick else [], show=[(round(t - 0.03, 3), f".w{i}") for i, t in enumerate(stamps)],
                html=f'<div class="msg {cls}" style="top:{top}px;transform:rotate({rot}deg)"><div class="off" style="border-color:{off}"></div><div class="from">YOUR BAR</div><div class="txt">{txt}</div></div>', z=z)


def photo(lid, t0, img, left, top, width, rot, z):
    return dict(id=lid, t0=t0, inn="drop", idle=6, o=(left + width / 2, top + width * 0.75),
                html=f'<div style="position:absolute;left:{left}px;top:{top}px;width:{width}px;border:10px solid #F4EFE6;box-shadow:0 12px 24px rgba(0,0,0,.25);transform:rotate({rot}deg)"><img src="../img/scr/{img}" style="display:block;width:100%"></div>', z=z)


def layers(T):
    b = T.s("s02") - 0.12; c = T.s("s04") - 0.12; f = T.s("s06") - 0.1
    return [
        dict(id="bgp", t0=0, html='<div class="bgp"></div>', z=0),
        dict(id="tag0", t0=0, t1=b, html='<div class="tag" style="left:104px;top:250px">A TEXT FROM YOUR BAR</div>', z=5),
        dict(id="day", t0=0, t1=b, inn="pop", o=(400, 470), html='<div class="two" style="top:310px;height:330px;font-size:150px"><span class="a">THURSDAY,<br>10 PM.</span><span class="b">THURSDAY,<br>10 PM.</span></div>', z=5),
        dict(id="ln", t0=T.w("s01", "staring") - 0.04, t1=b, inn="slide-l", o=(500, 720), html='<div class="two" style="top:690px;height:80px;font-size:54px;font-stretch:85%;white-space:nowrap"><span class="a" style="color:var(--ink)">STARING AT THE SHELF.</span></div>', z=5),
        dict(id="shelf", t0=0, idle=8, cam=[(0.0, 3.4, 1.05, 540, 1150), (b, 0.5, 0.8, 540, 1700)], o=(540, 1170), html='<img class="el" src="../img/el/shelf.png" style="left:190px;top:820px;width:700px">', z=3),
        # (no prop)  dict(id="cmp", t0=T.w("s01", "campari") - 0.04, t1=b, inn="drop", idle=6, o=(830, 1200), html='<img class="el" src="../img/el/campari.png" style="left:770px;top:930px;width:130px;transform:rotate(6deg)">', z=5),
        dict(id="tag1", t0=b, inn="slide-l", o=(300, 265), html='<div class="tag" style="left:104px;top:250px">YOUR BAR · 10:02 PM</div>', z=5),
        card(T, "m1", "m1", 310, -1.5, "You have Scotch and amaretto. That's a Godfather.", ["s02", "s02b"], b, 6),
        photo("ph1", T.w("s02b", "godfather") - 0.1, "godfather.png", 740, 1010, 230, 5, 7),
        card(T, "m2", "m2", 700, 1, "Two ingredients. Stir, pour over ice.", ["s03"], T.s("s03") - 0.1, 8, off="var(--pink)"),
        dict(id="ice", t0=T.w("s03", "ice") - 0.04, inn="stamp", o=(300, 1110), html='<div class="tag" style="left:110px;top:1080px;font-size:48px;color:var(--ink)">2 INGREDIENTS · OVER ICE</div>', z=9),
        dict(id="bg2", t0=c, inn="wipe-u", html='<div class="bgp"></div>', z=10),
        dict(id="shelf2", t0=c + 0.1, inn="rise", idle=8, cam=[(c + 0.1, 4.5, 1.06, 540, 1500)], o=(540, 1500), html='<img class="el" src="../img/el/shelf.png" style="left:240px;top:1010px;width:600px">', z=11),
        dict(id="tag2", t0=c + 0.05, inn="slide-l", o=(300, 265), html='<div class="tag" style="left:104px;top:250px">YOUR BAR · 10:04 PM</div>', z=12),
        dict(id="en", t0=T.w("s04", "10|ten") - 0.06, inn="rise", o=(540, 690), html='<div style="position:absolute;left:100px;top:660px;width:880px;border-radius:18px;overflow:hidden;box-shadow:0 12px 24px rgba(0,0,0,.25)"><img src="../img/scr/enough_10.png" style="display:block;width:100%"></div>', z=13),
        card(T, "m3", "m2", 310, 1.2, "You can make 10 more before the Scotch runs out.", ["s04"], c + 0.1, 12, off="var(--pink)"),
        
        card(T, "m4", "m1", 820, -1.5, "Also, it's a school night.", ["s05"], T.s("s05") - 0.12, 13),
        dict(id="bg3", t0=f, inn="wipe-u", html='<div class="bgp"></div>', z=14),
        dict(id="logo", t0=f + 0.08, inn="pop", o=(230, 400), html='<img src="../img/el/logo.png" style="position:absolute;left:100px;top:270px;width:240px">', z=15),
        dict(id="endt", t0=T.w("s06", "keeps") - 0.04, inn="slide-l", o=(400, 700), html='<div class="two" style="top:590px;height:360px;font-size:118px"><span class="a">KEEPS TRACK<br>OF YOUR BAR<br>FOR YOU.</span><span class="b">KEEPS TRACK<br>OF YOUR BAR<br>FOR YOU.</span></div>', z=15),
        dict(id="url", t0=T.e("s06") + 0.05, inn="rise", o=(300, 1030), html='<div class="tag" style="left:104px;top:1010px;font-size:40px;color:var(--ink)">ELIXIARY.COM</div>', z=15),
        dict(id="shelf3", t0=T.w("s06", "bar") - 0.04, inn="rise", idle=6, o=(780, 1400), html='<img class="el" src="../img/el/shelf.png" style="left:560px;top:1080px;width:380px">', z=15),
        dict(id="gr", t0=0, html='<div class="grain" id="grain"></div>', z=19),
    ]


def sfx(T):
    b = T.s("s02") - 0.12
    return [(0.02, "elx-phone-buzz.wav", -14), (b, "elx-msg-pop.wav", -13), (T.w("s02b", "godfather") - 0.08, "elx-glass-clink.wav", -17),
            (T.s("s03") - 0.1, "elx-msg-pop.wav", -14), (T.w("s03", "ice") - 0.06, "elx-ice-clink.wav", -17),
            (T.s("s04") - 0.12, "elx-page-flip.wav", -16), (T.s("s04") - 0.02, "elx-msg-pop.wav", -14),
            (T.s("s05") - 0.12, "elx-msg-pop.wav", -14),
            (T.s("s06") - 0.1, "elx-page-flip.wav", -16), (T.e("s06") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]


engine.run(dict(here=HERE, title="A05 bar texts 3", css=CSS, gaps=GAPS, until=None, under=19, layers=layers, sfx=sfx,
                music=("t2-recipes-soft.mp3", -8),
                caps=dict(y=1290, bg="#2B1B3D", ink="#F4EFE6", font="700 52px/1.18 I,sans-serif", radius="30px", hide={"s01", "s02", "s02b", "s03", "s04", "s05", "s06"})))
