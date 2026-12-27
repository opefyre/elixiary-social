#!/usr/bin/env python3
"""A05 bar-texts-1: Texts from your bar No. 1 (app reels experiment, format 5). Risograph zine, Kokoro bf_emma, free images.
Build: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]   (engine: ../app-engine/engine.py)"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "app-engine"))
import engine

CSS = re.search(r"<style>(.*?)</style>", open(os.path.join(HERE, "frames/frame.html")).read(), re.S).group(1).replace(".f{display:none}", "")
CSS = CSS.replace("url(BricolageGrotesque.woff2)", "url(assets/BricolageGrotesque.woff2)").replace("url(Inter-latin.woff2)", "url(assets/Inter-latin.woff2)")
CSS += ".bgp{position:absolute;inset:0;background:var(--paper)} .w{visibility:hidden} .grain{inset:-80px!important} .two{left:106px!important}"
GAPS = {"s02": 0.55, "s02b": 0.2, "s02c": 0.2, "s03": 0.55, "s03b": 0.2, "s04": 0.55, "s04b": 0.2, "s05": 0.45, "s06": 0.6}
M1 = "Your vermouth has been open since August. It's wine. Fridge."


def card(T, lid, cls, top, rot, text, ids, t0, z, off="var(--teal)", kick=None):
    """a text from the bar: the words appear on the voice's own stamps across the spoken lines ids[0]..ids[-1]"""
    s, e = T.B[ids[0]][0], T.B[ids[-1]][1]
    stamps = [x["s"] for x in T.tl["words"] if s - 0.3 <= x["s"] < e + 0.05]; words = text.split()
    assert len(stamps) == len(words), (lid, len(stamps), len(words))
    txt = " ".join(f'<span class="w w{i}">{w}</span>' for i, w in enumerate(words))
    return dict(id=lid, t0=t0, inn="rise", o=(510, top + 170), kicks=[kick] if kick else [], show=[(round(t - 0.03, 3), f".w{i}") for i, t in enumerate(stamps)],
                html=f'<div class="msg {cls}" style="top:{top}px;transform:rotate({rot}deg)"><div class="off" style="border-color:{off}"></div><div class="from">YOUR BAR</div><div class="txt">{txt}</div></div>', z=z)


def layers(T):
    b = T.s("s02") - 0.12; c = T.s("s04") - 0.12; f = T.s("s06") - 0.1
    s, e = T.B["s02"][0], T.B["s02c"][1]   # the card types the three spoken pieces: s02, s02b, s02c
    stamps = [x["s"] for x in T.tl["words"] if s - 0.3 <= x["s"] < e + 0.05]
    words = M1.split()
    assert len(stamps) == len(words), (len(stamps), len(words))
    txt = " ".join(f'<span class="w w{i}">{w}</span>' for i, w in enumerate(words))
    return [
        dict(id="bgp", t0=0, html='<div class="bgp"></div>', z=0),
        dict(id="tag0", t0=0, t1=b, html='<div class="tag" style="left:104px;top:250px">A TEXT FROM YOUR BAR</div>', z=5),
        dict(id="fri", t0=0, t1=b, inn="pop", o=(400, 470), kicks=[T.w("s01", "6pm|6|six")], html='<div class="two" style="top:310px;height:330px;font-size:190px"><span class="a">FRIDAY,<br>6 PM.</span><span class="b">FRIDAY,<br>6 PM.</span></div>', z=5),
        dict(id="gin", t0=T.w("s01", "gin") - 0.04, t1=b, inn="slide-l", o=(500, 720), html='<div class="two" style="top:690px;height:80px;font-size:54px;font-stretch:85%;white-space:nowrap"><span class="a" style="color:var(--ink)">GIN. A LIME. GUESTS AT EIGHT.</span></div>', z=5),
        dict(id="shelf", t0=0, idle=8, cam=[(0.0, 3.4, 1.05, 540, 1150), (b, 0.5, 0.8, 540, 1700)], o=(540, 1170), html='<img class="el" src="../img/el/shelf.png" style="left:190px;top:820px;width:700px">', z=3),
        dict(id="tag1", t0=b, inn="slide-l", o=(300, 265), html='<div class="tag" style="left:104px;top:250px">YOUR BAR · 6:02 PM</div>', z=5),
        dict(id="m1", t0=b, inn="rise", o=(510, 480), kicks=[T.w("s02c", "fridge")],
             show=[(round(t - 0.03, 3), f".w{i}") for i, t in enumerate(stamps)],
             html=f'<div class="msg m1" style="top:310px;transform:rotate(-1.5deg)"><div class="off"></div><div class="from">YOUR BAR</div><div class="txt">{txt}</div></div>', z=6),
        card(T, "m2", "m2", 690, 1, "That Blue Curaçao has been here two years. 24 recipes use it.", ["s03", "s03b"], T.s("s03") - 0.1, 6, off="var(--pink)", kick=T.w("s03b", "24|twenty")),
        dict(id="cur", t0=T.w("s03", "curacao") - 0.04, inn="drop", idle=6, o=(840, 1250), html='<img class="el" src="../img/el/curacao.png" style="left:760px;top:1010px;width:190px;transform:rotate(7deg)">', z=5),
        # s04-s05: an hour later, a new thread
        dict(id="bg2", t0=c, inn="wipe-u", html='<div class="bgp"></div>', z=10),
        dict(id="shelf2", t0=c + 0.1, inn="rise", idle=8, cam=[(c + 0.1, 4.5, 1.06, 540, 1500)], o=(540, 1500), html='<img class="el" src="../img/el/shelf.png" style="left:240px;top:1010px;width:600px">', z=11),
        dict(id="tag2", t0=c + 0.05, inn="slide-l", o=(300, 265), html='<div class="tag" style="left:104px;top:250px">YOUR BAR · 6:05 PM</div>', z=12),
        card(T, "m3", "m2", 310, 1.2, "Guests in two hours. Nothing is batched.", ["s04", "s04b"], c + 0.1, 12, off="var(--pink)", kick=T.w("s04b", "batched")),
        card(T, "m4", "m1", 650, -1.5, "Also, you're out of ice.", ["s05"], T.s("s05") - 0.12, 12, kick=T.w("s05", "ice")),
        # s06: end card
        dict(id="bg3", t0=f, inn="wipe-u", html='<div class="bgp"></div>', z=14),
        dict(id="logo", t0=f + 0.08, inn="pop", o=(230, 400), html='<img src="../img/el/logo.png" style="position:absolute;left:100px;top:270px;width:240px">', z=15),
        dict(id="endt", t0=T.w("s06", "keeps") - 0.04, inn="slide-l", o=(400, 700), html='<div class="two" style="top:590px;height:360px;font-size:118px"><span class="a">KEEPS TRACK<br>OF YOUR BAR<br>FOR YOU.</span><span class="b">KEEPS TRACK<br>OF YOUR BAR<br>FOR YOU.</span></div>', z=15),
        dict(id="url", t0=T.e("s06") + 0.05, inn="rise", o=(300, 1030), html='<div class="tag" style="left:104px;top:1010px;font-size:40px;color:var(--ink)">ELIXIARY.COM</div>', z=15),
        dict(id="shelf3", t0=T.w("s06", "bar") - 0.04, inn="rise", idle=6, o=(780, 1400), html='<img class="el" src="../img/el/shelf.png" style="left:560px;top:1080px;width:380px">', z=15),
        dict(id="gr", t0=0, html='<div class="grain" id="grain"></div>', z=19),
    ]


def sfx(T):
    b = T.s("s02") - 0.12
    return [(0.02, "elx-phone-buzz.wav", -14), (T.w("s01", "gin") - 0.04, "elx-paper-tap.wav", -16),
            (b, "elx-msg-pop.wav", -13), (T.w("s02c", "fridge") - 0.04, "elx-fridge.wav", -18),
            (T.s("s03") - 0.1, "elx-msg-pop.wav", -14), (T.w("s03", "curacao") - 0.04, "elx-bottle-set.wav", -16),
            (T.s("s04") - 0.12, "elx-page-flip.wav", -16), (T.s("s04") - 0.02, "elx-msg-pop.wav", -14),
            (T.s("s05") - 0.12, "elx-msg-pop.wav", -14), (T.w("s05", "ice") - 0.02, "elx-ice-clink.wav", -17),
            (T.s("s06") - 0.1, "elx-page-flip.wav", -16), (T.e("s06") + 0.08, os.path.join(engine.IG, "brand-sound/logo-a-clink.wav"), -8)]


engine.run(dict(here=HERE, title="A05 bar texts 1", css=CSS, gaps=GAPS, until=None, under=19, layers=layers, sfx=sfx,
                music=("t2-recipes-soft.mp3", -8),
                caps=dict(y=1290, bg="#2B1B3D", ink="#F4EFE6", font="700 52px/1.18 I,sans-serif", radius="30px", hide={"s01", "s02", "s02b", "s02c", "s03", "s03b", "s04", "s04b", "s05", "s06"})))
