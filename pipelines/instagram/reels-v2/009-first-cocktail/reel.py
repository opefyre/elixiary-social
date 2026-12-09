#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 009 first-cocktail (Botanical engraving look; engine from 002–006)
in HyperFrames. Ground: a blank aged-paper plate. Objects: engraved + watercolour cut-outs (free web-UI sheets → cutout.swift)
placed by centre and width, with `ink` / drop / slide entrances and moves. Documents in code (type is allowed): the 1806
newspaper column with the real definition, the order slip written on by a pen reveal, the red OLD FASHIONED stamp. Labels on
leader lines. Captions: a paper-strip rail (IM Fell italic) on the narrator's word stamps. Engine and timeline INLINE.
Audio: bm_lewis + music t1 + foley → out/cues.json → audio_balance --fix → mix.py → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower().replace("whisky", "whiskey") == word]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

PAPER, INK, SEPIA, RED = "#EFE6D0", "#2A2420", "#7C6A55", "#9E1F1A"
LOGO_T = round(B["s08"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)       # each beat's cut lands just before its first word
REVEAL = w("s07", "old")                        # "Old Fashioned" in the reveal: the stamp lands here
GLASS = "img/el/glass.png"
GX, GY, GW, GH = (90, 570), (790, 1140), 420, 330   # 2x2 specimen grid: column x, row y, plate size
SLOT = [(GX[i % 2] + GW / 2, GY[i // 2] + 145) for i in range(4)]   # object centre inside each plate
FK3 = [(w("s03", n) - 0.05, 1.07 if i % 2 == 0 else 1.0, "50% 56%") for i, n in enumerate(["spirits", "sugar", "water", "bitters"])]   # grid push-ins shared by the plates and their objects

LAYERS = [
  # ground: the blank paper plate under everything until the closing plate
  {"id": "bg", "kind": "plate", "src": "img/raw/paper.png", "t0": 0, "t1": C("s08"), "s0": 1.0, "s1": 1.06, "origin": "50% 50%", "noiris": True},
  # s01 hook: the Old Fashioned lands at scale; OLD FASHIONED / THE OLDEST COCKTAIL / on earth reads on frame 0
  {"id": "g1", "kind": "obj", "src": GLASS, "t0": 0, "t1": C("s03"), "cx": 540, "cy": 1120, "wd": 800, "in": "settle",
   "moves": [(C("s02"), 0.45, {"y": 20, "scale": 0.74})],
   "kicks": [(w("s01", "oldest") - 0.05, 1.1, "50% 33%"), (C("s02") - 0.05, 1.0, "50% 33%"), (w("s02", "ingredients") - 0.05, 1.08, "50% 75%"), (w("s02", "name") - 0.05, 1.33, "50% 75%"), (w("s02", "made") - 0.05, 1.0, "50% 75%")]},
  {"id": "h1", "kind": "head", "t0": 0, "t1": C("s02"), "y": 226, "size": 106, "html": "<span class='ln a'>OLD FASHIONED</span><span class='ln md'>THE OLDEST COCKTAIL</span><span class='ln sm'>on earth</span>"},
  # s02 four ingredients, and the name is the clue
  {"id": "h2", "kind": "head", "t0": w("s02", "four"), "t1": C("s03"), "y": 250, "size": 104, "html": "<span class='ln'><span class='a'>4</span> INGREDIENTS</span>"},
  {"id": "h2b", "kind": "head", "t0": w("s02", "name"), "t1": C("s03"), "y": 400, "size": 96, "under": w("s02", "name") + 0.25, "html": "<span class='ln a u'>OLD FASHIONED<i class='ux'></i></span>"},
  # s03 the 1806 newspaper; each ingredient inks into its numbered plate on its word
  {"id": "nw", "kind": "news", "t0": C("s03"), "t1": C("s04"), "date": w("s03", "1806"),
   "kicks": [(w("s03", "all") - 0.05, 1.06, "50% 15%"), (w("s03", "1806") - 0.05, 1.12, "50% 15%"), (w("s03", "spirits") - 0.12, 1.0, "50% 22%")],
   "hot": [w("s03", "spirits"), w("s03", "sugar"), w("s03", "water"), w("s03", "bitters")]},
  {"id": "h3", "kind": "head", "t0": w("s03", "1806") - 0.04, "t1": w("s03", "spirits") - 0.15, "y": 860, "size": 300, "html": "<span class='ln a'>1806</span>"},
  {"id": "fr", "kind": "frames", "t0": C("s03") + 0.25, "t1": C("s04"), "gap": 0.08, "flash": w("s03", "four"), "kicks": FK3},
  {"id": "i1", "kind": "obj", "src": "img/el/spirits.png", "t0": w("s03", "spirits"), "t1": C("s04"), "cx": SLOT[0][0], "cy": SLOT[0][1], "wd": 300, "hmax": 225, "in": "ink", "kicks": FK3},
  {"id": "i2", "kind": "obj", "src": "img/el/sugar.png", "t0": w("s03", "sugar"), "t1": C("s04"), "cx": SLOT[1][0], "cy": SLOT[1][1], "wd": 330, "hmax": 225, "in": "ink", "kicks": FK3, "dark": True},
  {"id": "i3", "kind": "obj", "src": "img/el/water.png", "t0": w("s03", "water"), "t1": C("s04"), "cx": SLOT[2][0], "cy": SLOT[2][1], "wd": 300, "hmax": 225, "in": "ink", "kicks": FK3},
  {"id": "i4", "kind": "obj", "src": "img/el/bitters.png", "t0": w("s03", "bitters"), "t1": C("s04"), "cx": SLOT[3][0], "cy": SLOT[3][1], "wd": 300, "hmax": 225, "in": "ink", "kicks": FK3},
  # s04 made with whiskey → a whiskey cocktail (WHISKEY set on the bottle's blank label)
  {"id": "b4", "kind": "obj", "src": "img/el/spirits.png", "t0": C("s04"), "t1": C("s05"), "cx": 310, "cy": 1060, "wd": 400, "hmax": 820, "in": "slideL",
   "tag": {"text": "WHISKEY", "x": 0.395, "y": 0.653, "size": 50, "rot": -90}, "kicks": [(w("s04", "whiskey") - 0.05, 1.15, "30% 58%")]},
  {"id": "g4", "kind": "obj", "src": GLASS, "t0": C("s04"), "t1": C("s05"), "cx": 760, "cy": 1180, "wd": 440, "in": "slideR", "kicks": [(w("s04", "cocktail") - 0.05, 1.2, "70% 62%")]},
  {"id": "h4", "kind": "head", "t0": w("s04", "called"), "t1": C("s05"), "y": 250, "size": 104, "html": "<span class='ln'>WHISKEY</span><span class='ln a'>COCKTAIL</span>", "stagger": 0.25},
  # s05 BUT (peak 1): hard cut on "but" to the stemmed glass + FANCIER; orange liqueur and absinthe crowd in on their words
  {"id": "dk", "kind": "ground", "t0": C("s05"), "t1": C("s06") + 0.25},
  {"id": "f5", "kind": "obj", "src": "img/el/fancy.png", "t0": C("s05"), "t1": C("s06") + 0.6, "cx": 540, "cy": 1070, "wd": 500, "hmax": 780, "in": "cut",
   "moves": [(C("s06") + 0.05, 0.5, {"x": 900, "rotation": 8})], "kicks": [(w("s05", "started") - 0.05, 1.36, "50% 75%"), (w("s05", "fancier") - 0.05, 1.0, "50% 55%"), (w("s05", "orange") - 0.05, 1.25, "50% 60%"), (w("s05", "absinthe") - 0.05, 1.0, "50% 60%")]},
  {"id": "h5", "kind": "head", "t0": C("s05"), "t1": C("s06"), "y": 250, "size": 140, "light": True, "html": "<span class='ln a'>FANCIER</span>"},
  {"id": "o5", "kind": "obj", "src": "img/el/orange.png", "t0": w("s05", "orange"), "t1": C("s06") + 0.6, "moves": [(C("s06") + 0.05, 0.5, {"x": -900})], "cx": 205, "cy": 880, "wd": 330, "hmax": 540, "in": "slideL", "kicks": [(w("s05", "liqueur") - 0.05, 1.15, "20% 45%")]},
  {"id": "a5", "kind": "obj", "src": "img/el/absinthe.png", "t0": w("s05", "absinthe"), "t1": C("s06") + 0.6, "moves": [(C("s06") + 0.05, 0.5, {"x": 900})], "cx": 815, "cy": 840, "wd": 250, "hmax": 660, "in": "slideR"},
  {"id": "l5a", "kind": "label", "t0": w("s05", "orange") + 0.3, "t1": C("s06"), "text": "Orange liqueur", "x": 60, "y": 1240, "line": [215, 1240, 215, 1150], "light": True},
  {"id": "l5b", "kind": "label", "t0": w("s05", "absinthe") + 0.3, "t1": C("s06"), "text": "Absinthe", "x": 665, "y": 1240, "line": [815, 1240, 815, 1180], "light": True},
  # s06 THEREFORE: the plain one slides back — THE PLAIN ONE, then THE OLD WAY
  {"id": "g6", "kind": "obj", "src": GLASS, "t0": C("s06") + 0.25, "t1": C("s06b"), "cx": 540, "cy": 1100, "wd": 660, "in": "slideL",
   "moves": [(w("s06", "plain") - 0.05, 0.35, {"scale": 1.16}), (w("s06", "old") - 0.05, 0.35, {"scale": 0.95, "y": 60})]},
  {"id": "h6a", "kind": "head", "t0": w("s06", "plain"), "t1": w("s06", "old") - 0.05, "y": 260, "size": 120, "html": "<span class='ln'>THE <span class='a'>PLAIN</span> ONE</span>"},
  {"id": "h6", "kind": "head", "t0": w("s06", "old"), "t1": C("s06b"), "y": 260, "size": 120, "html": "<span class='ln'>THE <span class='a'>OLD</span> WAY</span>"},
  # s06b the order slip, written by a pen; s07 struck through, the slip drops away, the glass returns big, OLD FASHIONED stamped (peak 2)
  {"id": "g7", "kind": "obj", "src": GLASS, "t0": C("s06b"), "t1": C("s08"), "cx": 540, "cy": 600, "wd": 470, "in": "cut",
   "moves": [(w("s06b", "whiskey") - 0.05, 0.3, {"scale": 1.18}), (REVEAL - 0.08, 0.38, {"y": 480, "scale": 1.58})], "kicks": [(w("s06b", "old") - 0.1, 1.06, "50% 40%"), (w("s06b", "whiskey") - 0.05, 1.12, "50% 40%"), (REVEAL - 0.45, 1.0, "50% 40%")]},
  {"id": "sl", "kind": "slip", "t0": C("s06b"), "t1": C("s08"), "write": [w("s06b", "old"), w("s06b", "whiskey"), w("s06b", "cocktail", end=True)], "strike": REVEAL - 0.4, "drop": REVEAL - 0.08,
   "kicks": [(w("s06b", "old") - 0.1, 1.06, "50% 40%"), (w("s06b", "whiskey") - 0.05, 1.12, "50% 40%"), (REVEAL - 0.45, 1.0, "50% 40%")]},
  {"id": "st", "kind": "stamp", "t0": REVEAL - 0.16, "t1": C("s08"), "stamp": REVEAL},
  # s08 button: the finished drink (hard cut); the title says what the voice says
  {"id": "p8", "kind": "plate", "src": "img/raw/finish.png", "t0": C("s08"), "t1": END, "s0": 1.12, "s1": 1.16, "origin": "50% 20%", "noiris": True, "kicks": [(w("s08", "friend") - 0.05, 1.08, "50% 40%")]},
  {"id": "h8", "kind": "head", "t0": C("s08") + 0.05, "t1": END, "y": 240, "size": 96, "html": "<span class='ln'>SEND THIS</span><span class='ln'>TO A FRIEND</span><span class='ln a'>WHO ORDERS ONE</span>", "stagger": w("s08", "who") - C("s08") - 0.05},
  {"id": "g9", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T + 0.16, "t1": END, "cx": 540, "cy": 680, "wd": 130},
]
NEWS_WORDS = "cock tail then is a stimulating liquor composed of spirits of any kind sugar water and bitters the balance and columbian repository hudson may 13 1806"
SLIP_WORDS = "old-fashioned old fashioned whiskey cocktail"

SFX = [  # (t, file, dB) — library foley + two ElevenLabs effects (stamp, pen); ≤ 2 uses per file (AU5)
  (0.03, f"{FK}/elx-ice-drop-glass.wav", -12),                      # hook: the glass lands, the cube knocks
  (C("s03") + 0.02, f"{FK}/note-slap.wav", -16),                    # the newspaper slaps down (transition)
  (w("s04", "whiskey") - 0.05, f"{FK}/elx-bottle-set.wav", -17),    # accent: the bottle
  (w("s05", "absinthe") - 0.05, f"{FK}/elx-bottle-set.wav", -15),   # accent: the absinthe bottle (peak 1)
  (C("s06") + 0.25, f"{FK}/elx-glass-clink.wav", -19),              # the plain glass slides back
  (w("s06b", "old") - 0.05, f"{FK}/elx-pen-scratch.wav", -21),      # texture: the pen writes the order
  (REVEAL - 0.50, f"{FK}/elx-rubber-stamp.wav", -6),                # HERO: the stamp (the thud sits 0.5 s into the file)
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -10),  # sonic logo
]
M0 = round(B["s01"][1] + 0.12, 3)                 # music enters after the hook words
MF = round(32.89 - (REVEAL - M0), 3)              # t1's strongest hit (32.89 s) lands on "Old Fashioned"
MUSIC = [  # ENTERS → BED (the paper) → LIFT (fancier, peak 1) → THIN (the old way, anticipation) → FULL on the stamp → BED → HARD OUT
  (M0, C("s03"), -18), (C("s03"), C("s05"), -15), (C("s05"), C("s06"), -11), (C("s06"), REVEAL - 0.06, -23),
  (REVEAL - 0.06, C("s08"), -8), (C("s08"), B["s08"][1] + 0.05, -14)]
XF = 0.08

# ---- kinetic captions: paper-strip rail. Verbatim script text on the word stamps; phrase chunks (≤ 24 chars, one line) on a
# cream strip; the phrase shows faded to read ahead, each word lands on its onset, the active word turns red, the line's
# stressed word stays red. Hidden where display type shows the same words (13 §6).
CAP_Y, CAP_MAX = 1500, 24
RAIL_HIDE = {"s01"}
def stress_words():
    out = {}
    for row in open(os.path.join(HERE, "script.md")).read().splitlines():
        m = re.match(r"\| (s\d\d\w?) \| [^|]+ \| (.+?) \|", row)
        if m and "*" in m.group(2): out[m.group(1)] = re.sub(r"[^\w']", "", re.findall(r"\*+([^*]+)\*+", m.group(2))[0]).lower()
    return out
def captions():
    lines = json.load(open(os.path.join(HERE, "vo/lines.json"))); hot = stress_words(); chunks = []
    norm = lambda t: re.sub(r"[^\w']", "", t).lower()
    for ln in lines:
        lid = ln["id"]; s, e = B[lid]
        stamps = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05]
        toks = re.findall(r"[\w'-]+[^\w\s'-]*", ln["text"])
        while len(stamps) > len(toks):
            k = next((i for i in range(len(stamps)) if i >= len(toks) or norm(stamps[i]["w"]) != norm(toks[i])), len(stamps) - 1)
            if k + 1 < len(stamps): stamps[k + 1] = dict(stamps[k + 1], s=stamps[k]["s"])
            del stamps[k]
        while len(stamps) < len(toks):
            k = next((i for i in range(len(toks)) if i >= len(stamps) or norm(stamps[i]["w"]) != norm(toks[i])), len(stamps))
            t0 = stamps[k - 1]["e"] if k > 0 else s; t1 = stamps[k]["s"] if k < len(stamps) else e
            stamps.insert(k, {"w": toks[k], "s": round(t0, 3), "e": round(max(t1, t0 + 0.12), 3)})
        words = [{"w": t, "s": x["s"], "e": x["e"], "hot": norm(t) == hot.get(lid)} for t, x in zip(toks, stamps)]
        phrases, cur = [], []
        for wd in words:
            cur.append(wd)
            if re.search(r"[,.:?!]$", wd["w"]): phrases.append(cur); cur = []
        if cur: phrases.append(cur)
        def bal(ph):
            if len(" ".join(x["w"] for x in ph)) <= CAP_MAX or len(ph) < 2: return [ph]
            k = min(range(1, len(ph)), key=lambda i: max(len(" ".join(x["w"] for x in ph[:i])), len(" ".join(x["w"] for x in ph[i:]))))
            return bal(ph[:k]) + bal(ph[k:])
        for ph in [q for p in phrases for q in bal(p)]:
            if lid not in RAIL_HIDE: chunks.append((lid, ph))
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(ws[0]["s"] - 0.06, 3), "words": ws} for i, (lid, ws) in enumerate(chunks)]
    heads = [(l["t0"], l["t1"], set(re.findall(r"[a-z0-9'-]+", re.sub(r"<[^>]+>", " ", l["html"]).lower()))) for l in LAYERS if l["kind"] == "head"]
    heads += [(l["t0"], l["t1"], set(NEWS_WORDS.split())) for l in LAYERS if l["kind"] == "news"]
    heads += [(l["t0"], l["t1"], set(SLIP_WORDS.split())) for l in LAYERS if l["kind"] == "slip"]
    STOP = {"a", "the"}
    def shown(c):   # hidden when every content word is on screen in display type (13 §6)
        ws = {re.sub(r"[^a-z0-9'-]", "", x["w"].lower()) for x in c["words"]} - STOP
        return any(h0 < c["words"][-1]["e"] and h1 > c["t0"] and ws <= hw for h0, h1, hw in heads)
    out = [c for c in out if not shown(c)]
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T + 0.14), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:Fell;src:url(assets/IMFellEnglish-Regular.woff2) format('woff2');font-display:block}
@font-face{font-family:Fell;font-style:italic;src:url(assets/IMFellEnglish-Italic.woff2) format('woff2');font-display:block}
@font-face{font-family:Play;src:url(assets/PlayfairDisplay-800.woff2) format('woff2');font-weight:800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#EFE6D0}
.lay{position:absolute;inset:0;visibility:hidden}.lay.top{z-index:5}.lay.obj{z-index:3}
.ow{position:absolute}.ob{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 14px 18px rgba(42,36,32,.22))}.ob.dk{filter:drop-shadow(0 6px 6px rgba(42,36,32,.6)) drop-shadow(0 0 1px rgba(42,36,32,.8))}
.tag{position:absolute;font:800 50px/1 Play,serif;color:#2A2420;white-space:nowrap;letter-spacing:3px}
.h{position:absolute;left:60px;width:960px;text-align:center;font:800 120px/1.0 Play,serif;color:#2A2420;letter-spacing:1px}
.h.lt{color:#F1E8D6}.h.lt .a{color:#E8695F}.gr{position:absolute;inset:0;background:radial-gradient(110% 80% at 50% 50%,#3a312a 0%,#211b17 100%)}
.h .ln{display:block;white-space:nowrap}.h .a{color:#9E1F1A}.h .md{font-size:.68em;margin-top:8px;letter-spacing:0}.h .u{position:relative;display:inline-block}.h .ux{position:absolute;left:0;right:0;bottom:-10px;height:9px;background:#9E1F1A;border-radius:5px;transform:scaleX(0);transform-origin:0 50%}.h .sm{font:italic 400 .62em/1.15 Fell,serif;color:#7C6A55;letter-spacing:0;margin-top:6px}
.lbl{position:absolute;font:italic 400 64px/1 Fell,serif;color:#2A2420;white-space:nowrap;background:rgba(239,230,208,.85);padding:6px 14px 10px}
.lbl .ul{position:absolute;left:12px;right:12px;bottom:2px;height:6px;background:#9E1F1A;transform:scaleX(0);transform-origin:0 50%;border-radius:3px}
svg.ln{position:absolute;inset:0}
.frm{position:absolute;width:420px;height:330px;border:3px solid #2A2420;outline:1px solid #7C6A55;outline-offset:-12px;background:rgba(124,106,85,.13)}
.frm b{position:absolute;left:22px;top:18px;font:800 54px/1 Play,serif;color:#9E1F1A}
.frm i{position:absolute;left:0;right:0;bottom:22px;text-align:center;font:italic 400 50px/1 Fell,serif;color:#2A2420;opacity:0}
.news{position:absolute;left:80px;top:226px;width:920px;padding:26px 44px 32px;background:#F4ECD8;box-shadow:0 18px 34px rgba(42,36,32,.28);color:#2A2420;transform:rotate(-1.2deg)}
.news .mh{font:400 50px/1.05 Fell,serif;text-align:center;letter-spacing:1px}.news .mh2{font:400 31px/1.2 Fell,serif;text-align:center;letter-spacing:3px;margin-top:4px}
.news .rl{height:0;border-top:3px double #2A2420;margin:16px 0 14px}.news .dt{display:flex;justify-content:space-between;align-items:baseline;font:italic 400 32px/1 Fell,serif}
.news .dt b{font:800 64px/1 Play,serif;color:#9E1F1A;font-style:normal;display:inline-block;transform-origin:100% 70%}
.news .q{font:400 45px/1.3 Fell,serif;text-align:justify;margin-top:6px}.news .q .k{transition:none;padding:0 4px}
.slip{position:absolute;left:130px;top:900px;width:820px;height:420px;background:#F7F0DE;box-shadow:0 20px 34px rgba(42,36,32,.3);transform:rotate(1.5deg)}
.slip .hd{position:absolute;left:40px;top:28px;right:40px;font:400 30px/1 Fell,serif;letter-spacing:6px;color:#7C6A55;border-bottom:2px solid #7C6A55;padding-bottom:12px}
.slip .wr{position:absolute;left:44px;top:110px;font:italic 400 74px/1.3 Fell,serif;color:#2A2420}.slip .w1,.slip .w2{display:inline-block;clip-path:inset(0 100% 0 0)}
.slip .wr .of{position:relative}.slip .wr .of:after{content:"";position:absolute;left:0;right:0;bottom:6px;height:6px;background:#9E1F1A;border-radius:3px}
.slip .wc{position:relative}.slip .st{position:absolute;left:-2%;right:-2%;top:56%;height:7px;background:#9E1F1A;transform:scaleX(0);transform-origin:0 50%;border-radius:3px}
.stp{position:absolute;left:85px;top:260px;width:910px;text-align:center;white-space:nowrap;font:800 100px/1 Play,serif;color:#9E1F1A;border:12px solid #9E1F1A;padding:26px 10px 20px;transform:rotate(-5deg);opacity:0;letter-spacing:2px;box-shadow:inset 0 0 0 4px rgba(239,230,208,.5)}
.spt{position:absolute;border-radius:50%;background:#9E1F1A;opacity:0}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 16px;padding:10px 30px 16px;background:#F6EEDB;box-shadow:0 8px 18px rgba(42,36,32,.28);transform:rotate(-1deg)}
.cap .cw{font:italic 400 74px/1.1 Fell,serif;color:#2A2420;opacity:0;display:inline-block;white-space:nowrap}
.cap .cw.hot{color:#9E1F1A}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 62%,rgba(60,40,20,.22));pointer-events:none;z-index:7}
#grain{position:absolute;inset:-50%;opacity:.06;mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none;z-index:7}"""

def obj_box(l):
    W, H = size(l["src"]); wd = l["wd"]; ht = wd * H / W
    if l.get("hmax") and ht > l["hmax"]: ht = l["hmax"]; wd = ht * W / H
    return l["cx"] - wd / 2, l["cy"] - ht / 2, wd, ht

def html():
    parts = []
    for l in LAYERS:
        if l["t0"] >= UNTIL: continue
        k = l["kind"]
        if k == "plate":
            parts.append(f'<div class="lay" id="{l["id"]}"><div class="kk" style="position:absolute;inset:0"><div class="mv" style="position:absolute;inset:0;transform-origin:{l.get("origin","50% 50%")}"><img src="assets/{os.path.basename(l["src"])}" style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></div></div></div>')
        elif k == "obj":
            x, y, wd, ht = obj_box(l)
            t = l.get("tag"); tag = f'<div class="tag" style="left:{t["x"] * 100:.1f}%;top:{t["y"] * 100:.1f}%;font-size:{t["size"]}px;transform:translate(-50%,-50%) rotate({t["rot"]}deg)">{t["text"]}</div>' if t else ""
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px;transform-origin:50% 90%"><img class="ob{" dk" if l.get("dark") else ""}" src="assets/{os.path.basename(l["src"])}">{tag}</div></div></div>')
        elif k == "head":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="h{" lt" if l.get("light") else ""}" style="top:{l["y"]}px;font-size:{l["size"]}px">{l["html"]}</div></div>')
        elif k == "ground":
            parts.append(f'<div class="lay" id="{l["id"]}" style="z-index:1"><div class="gr"></div></div>')
        elif k == "label":
            a, b, c, d = l["line"]
            parts.append(f'<div class="lay top" id="{l["id"]}"><svg class="ln" viewBox="0 0 1080 1920"><line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{PAPER if l.get("light") else INK}" stroke-width="3" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/><circle cx="{c}" cy="{d}" r="9" fill="{RED}" stroke="{PAPER}" stroke-width="3"/></svg><div class="lbl" style="left:{l["x"]}px;top:{l["y"]}px">{l["text"]}{"<span class=ul></span>" if l.get("under") else ""}</div></div>')
        elif k == "frames":
            fs = "".join(f'<div class="frm" style="left:{GX[i % 2]}px;top:{GY[i // 2]}px"><b>{i + 1}</b><i>{n}</i></div>' for i, n in enumerate(["Spirits", "Sugar", "Water", "Bitters"]))
            parts.append(f'<div class="lay" id="{l["id"]}" style="z-index:2">{fs}</div>')
        elif k == "news":
            q = "&ldquo;Cock tail, then, is a stimulating liquor, composed of <span class=k>spirits</span> of any kind, <span class=k>sugar</span>, <span class=k>water</span>, and <span class=k>bitters</span>.&rdquo;"
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="news"><div class="mh">THE BALANCE,</div><div class="mh2">AND COLUMBIAN REPOSITORY</div><div class="rl"></div>'
                         f'<div class="dt"><span>Hudson, New York · May 13</span><b>1806</b></div><div class="rl"></div><div class="q">{q}</div></div></div>')
        elif k == "slip":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="slip"><div class="hd">BAR ORDER</div><div class="wr"><span class="w1"><span class="of">Old-fashioned</span></span><br><span class="w2"><span class="wc">whiskey cocktail<i class="st"></i></span></span></div></div></div>')
        elif k == "stamp":
            import random; random.seed(9)
            dots = "".join(f'<i class="spt" style="left:{random.choice([random.randint(40, 200), random.randint(860, 1030)])}px;top:{random.randint(220, 520)}px;width:{(d := random.randint(8, 26))}px;height:{d}px"></i>' for _ in range(9))
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="stp">OLD FASHIONED</div>{dots}</div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "s0", "s1", "stagger", "gap", "in", "moves", "noiris", "hot", "write", "strike", "stamp", "under", "kicks", "date", "drop", "flash")} for l in LAYERS if l["t0"] < UNTIL])
    js = """
const tl = gsap.timeline({paused: true}); const CFG = %s; const END = %s; const CAPS = %s;
for (const l of CFG) {
  const el = document.getElementById(l.id); const t1 = Math.min(l.t1, END);
  tl.set(el, {visibility: 'visible'}, l.t0); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1);
  if (l.kind === 'plate') {
    const mv = el.querySelector('.mv');
    tl.fromTo(mv, {scale: l.s0}, {scale: l.s1, duration: t1 - l.t0, ease: 'sine.inOut', immediateRender: false}, l.t0);
    if (l.t0 > 0 && !l.noiris) tl.fromTo(el.querySelector('.kk'), {opacity: 0, filter: 'blur(8px)'}, {opacity: 1, filter: 'blur(0px)', duration: 0.42, ease: 'power2.out', immediateRender: false}, l.t0);
  }
  if (l.kind === 'obj') {
    const im = el.querySelector('.ow'), mo = el.querySelector('.mo');
    if (l.in === 'settle') tl.fromTo(im, {scale: 1.08, y: -40}, {scale: 1, y: 0, duration: 0.45, ease: 'back.out(1.6)', immediateRender: false}, l.t0);
    if (l.in === 'ink') tl.fromTo(im, {opacity: 0, filter: 'blur(8px) drop-shadow(0 14px 18px rgba(42,36,32,.22))', scale: 0.9}, {opacity: 1, filter: 'blur(0px) drop-shadow(0 14px 18px rgba(42,36,32,.22))', scale: 1, duration: 0.42, ease: 'power2.out', immediateRender: false}, l.t0);
    if (l.in === 'drop') tl.fromTo(im, {y: -700, rotation: -4}, {y: 0, rotation: 0, duration: 0.42, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'slideL') tl.fromTo(im, {x: -900}, {x: 0, duration: 0.4, ease: 'power3.out', immediateRender: false}, l.t0);
    if (l.in === 'slideR') tl.fromTo(im, {x: 900}, {x: 0, duration: 0.4, ease: 'power3.out', immediateRender: false}, l.t0);
    if (l.in !== 'settle') tl.fromTo(mo, {scale: 1}, {scale: 1.04, duration: Math.max(0.5, t1 - l.t0), ease: 'sine.inOut', immediateRender: false}, l.t0);
    (l.moves || []).forEach(([t, d, p]) => { if (t < t1) tl.to(im, Object.assign({duration: d, ease: 'power2.inOut'}, p), t); });
    (l.kicks || []).forEach(([t, sc, o]) => tl.to(el, {scale: sc, transformOrigin: o, duration: 0.4, ease: 'power2.inOut'}, t));
  }
  if (l.kind === 'head') {
    const ls = el.querySelectorAll('.ln');
    if (l.t0 === 0) ls.forEach(x => tl.fromTo(x, {scale: 1.05}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0));   // the hook reads on frame 0
    else ls.forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0); tl.fromTo(x, {opacity: 0, filter: 'blur(8px)', y: 14}, {opacity: 1, filter: 'blur(0px)', y: 0, duration: 0.42, ease: 'power2.out', immediateRender: false}, l.t0 + i * (l.stagger || 0)); });   // ink
    const ux = el.querySelector('.ux'); if (ux) tl.fromTo(ux, {scaleX: 0}, {scaleX: 1, duration: 0.4, ease: 'power2.out', immediateRender: false}, l.under);
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.14}, t1 - 0.14);
  }
  if (l.kind === 'label') {
    tl.fromTo(el.querySelector('.lbl'), {opacity: 0, filter: 'blur(6px)'}, {opacity: 1, filter: 'blur(0px)', duration: 0.32, ease: 'power2.out', immediateRender: false}, l.t0);
    tl.fromTo(el.querySelector('line'), {attr: {'stroke-dashoffset': 1}}, {attr: {'stroke-dashoffset': 0}, duration: 0.3, ease: 'power2.out', immediateRender: false}, l.t0 + 0.08);
    tl.fromTo(el.querySelector('circle'), {scale: 0, transformOrigin: '50%% 50%%'}, {scale: 1, duration: 0.2, ease: 'back.out(3)', immediateRender: false}, l.t0 + 0.32);
    const u = el.querySelector('.ul'); if (u) tl.fromTo(u, {scaleX: 0}, {scaleX: 1, duration: 0.35, ease: 'power2.out', immediateRender: false}, l.t0 + 0.3);
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.16}, t1 - 0.16);
  }
  if (l.kind === 'frames' || l.kind === 'plate') (l.kicks || []).forEach(([t, sc, o]) => tl.to(el, {scale: sc, transformOrigin: o, duration: 0.3, ease: 'power2.inOut'}, t));
  if (l.kind === 'frames' && l.flash) el.querySelectorAll('.frm').forEach((f, i) => { tl.to(f, {backgroundColor: 'rgba(158,31,26,0.42)', duration: 0.12}, l.flash - 0.04 + i * 0.05); tl.to(f, {backgroundColor: 'rgba(124,106,85,0.13)', duration: 0.35}, l.flash + 0.55 + i * 0.05); });
  if (l.kind === 'frames') el.querySelectorAll('.frm').forEach((f, i) => {
    tl.fromTo(f, {opacity: 0, scale: 0.85}, {opacity: 1, scale: 1, duration: 0.3, ease: 'back.out(2)', immediateRender: false}, l.t0 + i * l.gap);
  });
  if (l.kind === 'news') {
    const n = el.querySelector('.news');
    tl.fromTo(n, {y: -260, rotation: -5, opacity: 0}, {y: 0, rotation: -1.2, opacity: 1, duration: 0.34, ease: 'back.out(1.6)', immediateRender: false}, l.t0);
    el.querySelectorAll('.k').forEach((k, i) => { tl.fromTo(k, {color: '#2A2420', backgroundColor: 'rgba(158,31,26,0)'}, {color: '#F7F0DE', backgroundColor: 'rgba(158,31,26,1)', duration: 0.16, immediateRender: false}, l.hot[i] - 0.03); });
    (l.kicks || []).forEach(([t, sc, o]) => tl.to(el, {scale: sc, transformOrigin: o, duration: 0.32, ease: 'power2.inOut'}, t));
    if (l.date) tl.fromTo(el.querySelector('.dt b'), {scale: 1}, {scale: 1, keyframes: [{scale: 1.9, duration: 0.18, ease: 'power2.out'}, {scale: 1.35, duration: 0.5, ease: 'power2.inOut'}], immediateRender: false}, l.date - 0.04);
    const fr = document.querySelectorAll('#fr .frm i');
    fr.forEach((x, i) => tl.fromTo(x, {opacity: 0}, {opacity: 1, duration: 0.25, immediateRender: false}, l.hot[i] + 0.1));
  }
  if (l.kind === 'slip') {
    const s = el.querySelector('.slip'), wr = el.querySelector('.wr'), st = el.querySelector('.st');
    tl.fromTo(s, {y: 500, rotation: 6}, {y: 0, rotation: 1.5, duration: 0.4, ease: 'power3.out', immediateRender: false}, l.t0);
    (l.kicks || []).forEach(([t, sc, o]) => tl.to(el, {scale: sc, transformOrigin: o, duration: 0.4, ease: 'power2.inOut'}, t));
    tl.fromTo(el.querySelector('.w1'), {clipPath: 'inset(0 100%% 0 0)'}, {clipPath: 'inset(0 0%% 0 0)', duration: l.write[1] - l.write[0], ease: 'none', immediateRender: false}, l.write[0]);
    tl.fromTo(el.querySelector('.w2'), {clipPath: 'inset(0 100%% 0 0)'}, {clipPath: 'inset(0 0%% 0 0)', duration: l.write[2] - l.write[1], ease: 'none', immediateRender: false}, l.write[1]);
    tl.fromTo(st, {scaleX: 0}, {scaleX: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, l.strike);
    tl.to(s, {y: 1100, rotation: 8, duration: 0.4, ease: 'power3.in'}, l.drop);
  }
  if (l.kind === 'stamp') {   // the slam: 1.8x → 1x in 0.14 s, a two-frame shake, red ink spatter
    const sp = el.querySelector('.stp');
    tl.fromTo(sp, {scale: 1.8, opacity: 0, rotation: -11}, {scale: 1, opacity: 1, rotation: -5, duration: 0.14, ease: 'power4.in', immediateRender: false}, l.stamp - 0.14);
    tl.fromTo(sp, {x: 0}, {x: 0, keyframes: [{x: -10, y: 6, duration: 0.033}, {x: 8, y: -4, duration: 0.033}, {x: 0, y: 0, duration: 0.05}], immediateRender: false}, l.stamp);
    el.querySelectorAll('.spt').forEach((d, i) => tl.fromTo(d, {opacity: 0, scale: 0}, {opacity: 0.85, scale: 1, duration: 0.08, ease: 'power2.out', immediateRender: false}, l.stamp + 0.01 * i));
  }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // paper-strip rail: strip drops in, phrase faded, words land on their stamps, active word red
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {y: -24, opacity: 0}, {y: 0, opacity: 1, duration: 0.14, ease: 'back.out(2)', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => {
    const x = ws[i];
    if (w.s - 0.04 > c.t0) tl.fromTo(x, {opacity: 0}, {opacity: 0.35, duration: 0.1, immediateRender: false}, c.t0);
    tl.fromTo(x, {opacity: 0.35, y: -8}, {opacity: 1, y: 0, duration: 0.14, ease: 'power3.out', immediateRender: false}, Math.max(c.t0, w.s - 0.04));
    if (!w.hot) { tl.fromTo(x, {color: '#9E1F1A'}, {color: '#9E1F1A', duration: 0.05, immediateRender: false}, w.s); tl.to(x, {color: '#2A2420', duration: 0.08}, Math.max(w.s + 0.15, w.e)); }
  });
  if (c.t1 < END) tl.to(rb, {opacity: 0, duration: 0.06}, c.t1 - 0.06);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>009 first cocktail</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{UNTIL}">
{chr(10).join(parts)}
<div id="vig"></div><div id="grain"></div>
{chr(10).join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{" hot" if x["hot"] else ""}">{x["w"]}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)}
</div>
<script>{js}</script>
</body></html>"""

def build():
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
    for f in ("IMFellEnglish-Regular.woff2", "IMFellEnglish-Italic.woff2", "PlayfairDisplay-800.woff2"): shutil.copy(os.path.join(SH, "fonts", f), a)
    for l in LAYERS:
        if "src" in l and l["t0"] < UNTIL and os.path.exists(os.path.join(HERE, l["src"])): shutil.copy(os.path.join(HERE, l["src"]), a)
    open(os.path.join(comp, "index.html"), "w").write(html())

def cues():
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": 0, "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t1-explainer-warm.mp3")
    for i, (a0, a1, v) in enumerate(MUSIC):
        if a0 >= UNTIL: continue
        first, last = i == 0, i == len(MUSIC) - 1 or MUSIC[i + 1][0] >= UNTIL
        s0 = a0 if first else a0 - XF / 2; s1 = min(a1, UNTIL) if last else a1 + XF / 2
        c.append({"file": mf, "t": round(s0, 3), "from": round(MF + s0 - M0, 3), "dur": round(s1 - s0, 3), "vol": v,
                  "fade_in": 0.05 if first else XF, "fade_out": 0.04 if last else XF, "bus": "music"})
    c += [{"file": f, "t": round(t, 3), "vol": v, "bus": "sfx"} for t, f, v in SFX if t < UNTIL]
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True); json.dump(c, open(os.path.join(out, "cues.json"), "w"), indent=1); return out

def run(cmd, **k):
    print("$", " ".join(cmd[:6]), flush=True); r = subprocess.run(cmd, **k); r.check_returncode(); return r

if __name__ == "__main__":
    build()
    if "--snap" in sys.argv:
        run(["npx", "-y", "hyperframes@0.8.106", "snapshot", "comp", "--at", sys.argv[sys.argv.index("--snap") + 1], "-o", "snaps"], cwd=HERE); sys.exit()
    out = cues()
    if "--no-render" in sys.argv: sys.exit()
    if os.path.exists(os.path.join(out, "final.mp4")): os.remove(os.path.join(out, "final.mp4"))   # a failed render never passes stale gates
    run(["npx", "-y", "hyperframes@0.8.106", "render", "comp", "-f", "30", "-q", "delivery", "--workers", "3", "-o", os.path.join(out, "video.mp4")], cwd=HERE)
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", HERE, "--duration", str(UNTIL), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.move(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE])
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
