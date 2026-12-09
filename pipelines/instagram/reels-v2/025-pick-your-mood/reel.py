#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 025 pick-your-mood (Cut-paper diorama look; engine from 010) in
HyperFrames. Every beat is a generated paper shadow box (img/pl, free web UI) with free cut-out drinks and props (img/el)
dropped onto its sill, shelf or table. In code (type is allowed): Archivo 800 paper-tab heads, label tabs, the mood list,
the paper-tab caption rail, the real elixiary.com capture (img/app) inside a paper phone. Engine and timeline INLINE.
Audio: af_heart + music t3 + foley → out/cues.json → audio_balance --fix → mix.py → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"campari": {"kampari", "compari"}, "whiskey": {"whisky"}, "whisky": {"whiskey"}, "spritz": {"spritzer"}, "toddy": {"totti", "toddie"}, "elixiary": {"elixiry", "elixir"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper spells some names differently between runs
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

INK, CREAM, HOT = "#2B211C", "#F5ECDD", "#B8322A"
LOGO_T = round(B["s08"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)       # each beat's cut lands just before its first word
LEDGE = 1385                                     # s06: top of the paper ledge in front of the midnight town
NOON = w("s01", "noon"); CANNON = w("s06b", "cannon"); NAMED = w("s06b", "named")
E, P = "img/el/", "img/pl/"
GL = [150, 345, 540, 735, 930]                   # s02: the five covered glasses on the shelf (x centres)
MOODS = ["Sunny afternoon", "Slow evening", "Big night out", "Good news", "Rainy night in"]
HOLD = C("s03")                                  # the 0.8 s pick hold ends on the cut to box 1

def hd(lid, rows, t0, t1, x=90, y=240, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)

LAYERS = [
  # s01 hook: noon box, the Negroni drops onto the sill; NO NEGRONI / BEFORE SUNSET on frame 0; the red X slaps on "noon"
  {"id": "p1", "kind": "plate", "src": P + "noon.png", "t0": 0, "t1": C("s02"), "in": "none", "kicks": [(NOON - 0.04, 1.03, "50% 55%")]},
  {"id": "n1", "kind": "obj", "src": E + "negroni.png", "t0": 0, "t1": C("s02"), "cx": 550, "by": 1273, "wd": 500, "in": "settle"},
  {"id": "x1", "kind": "obj", "src": E + "x.png", "t0": NOON - 0.04, "t1": C("s02"), "cx": 550, "cy": 925, "wd": 670, "rot": -4, "in": "slap"},
  hd("h1", [("NO NEGRONI", "", 92, -1.5), ("BEFORE SUNSET", "hot", 80, 1)], 0, C("s02")),
  # s02 the pick: a shelf of five covered glasses, the five moods stacked as numbered paper tabs; 0.8 s hold
  {"id": "p2", "kind": "plate", "src": P + "pick.png", "t0": C("s02"), "t1": HOLD, "in": "slide"},
  *[{"id": f"c{i}", "kind": "obj", "src": E + "covered.png", "t0": C("s02") + 0.1 + 0.08 * i, "t1": HOLD, "cx": x, "by": 1236, "wd": 200, "in": "drop",
     "kicks": [(w("s02", "why") - 0.3 + 0.17 * i, 1.18, "50% 100%"), (w("s02", "why") + 0.55 + 0.12 * i, 1.12, "50% 100%")]} for i, x in enumerate(GL)],   # roulette: each glass bounces in turn through the pick hold
  *[{"id": f"cn{i}", "kind": "tab", "t0": C("s02") + 0.3 + 0.08 * i, "t1": HOLD, "text": str(i + 1), "x": x, "y": 1262, "size": 44, "cls": "hot", "rot": (-1) ** i * 2} for i, x in enumerate(GL)],
  {"id": "ml", "kind": "list", "t0": w("s02", "pick") - 0.05, "t1": HOLD, "x": 110, "y": 300, "gap": 112, "items": MOODS, "stagger": 0.1},
  # s03 box 1: sunny terrace; the Spritz drops on the cafe table; BUBBLES / ICE on their words
  {"id": "p3", "kind": "plate", "src": P + "terrace.png", "t0": HOLD, "t1": C("s04"), "in": "slide", "dy": -220},
  {"id": "sp", "kind": "obj", "src": E + "spritz.png", "t0": HOLD + 0.08, "t1": C("s04"), "cx": 470, "by": 1450, "wd": 440, "in": "drop",
   "kicks": [(w("s03", "spritz") - 0.05, 1.06, "50% 80%")]},
  hd("h3", [("SUNNY AFTERNOON", "", 84, -1.5), ("= SPRITZ", "hot", 96, 1)], HOLD + 0.05, C("s04"), stagger=w("s03", "spritz") - HOLD - 0.1),
  {"id": "cam3", "kind": "cam", "t0": HOLD, "t1": C("s04"), "ids": ["p3", "sp"],   # P1: push onto the Spritz as it is named
   "moves": [(w("s03", "spritz") - 0.1, 0.7, 1.15, 470, 1000)]},
  {"id": "t3a", "kind": "tab", "t0": w("s03", "bubbles") - 0.04, "t1": C("s04"), "text": "MOSTLY BUBBLES", "x": 745, "y": 770, "rot": 2},
  {"id": "t3b", "kind": "tab", "t0": w("s03", "ice") - 0.04, "t1": C("s04"), "text": "ICE", "x": 300, "y": 720, "rot": -2},
  # s04 box 2: dusk room; the Negroni lands on the side table; gin, vermouth, Campari bottles pop on their words; BITTER
  {"id": "p4", "kind": "plate", "src": P + "dusk.png", "t0": C("s04"), "t1": C("s05"), "in": "slide"},
  {"id": "n4", "kind": "obj", "src": E + "negroni.png", "t0": C("s04") + 0.08, "t1": C("s05"), "cx": 740, "by": 1222, "wd": 360, "in": "drop"},
  # camera on the dusk box (P1: a meaningful change every ≤ 3 s): push onto the bottles as they are named, then glide to the Negroni on "bitter"
  {"id": "cam4", "kind": "cam", "t0": C("s04"), "t1": C("s05"), "ids": ["p4", "n4", "b40", "b41", "b42", "t40", "t41", "t42", "t4b"],
   "moves": [(w("s04", "gin") - 0.15, 0.55, 1.24, 330, 1050), (w("s04", "bitter") - 0.15, 0.6, 1.2, 600, 1000)]},
  *[{"id": f"b4{i}", "kind": "obj", "src": E + f"{b}.png", "t0": w("s04", wd) - 0.04, "t1": C("s05"), "cx": x, "by": 1212, "wd": 120, "hmax": 330, "in": "pop"}
    for i, (b, wd, x) in enumerate([("gin", "gin", 225), ("vermouth", "vermouth", 355), ("bitter", "campari", 485)])],
  *[{"id": f"t4{i}", "kind": "tab", "t0": w("s04", wd) - 0.02, "t1": C("s05"), "text": t, "x": x, "y": y, "size": 38, "rot": r}
    for i, (t, wd, x, y, r) in enumerate([("GIN", "gin", 225, 820, -2), ("VERMOUTH", "vermouth", 355, 760, 1.5), ("CAMPARI", "campari", 485, 820, -1.5)])],
  hd("h4", [("SLOW EVENING", "", 84, -1.5), ("= NEGRONI", "hot", 96, 1)], C("s04") + 0.05, C("s05"), stagger=w("s04", "negroni") - C("s04") - 0.1),
  {"id": "t4b", "kind": "tab", "t0": w("s04", "bitter") - 0.04, "t1": C("s05"), "text": "BITTER = SLOW", "x": 650, "y": 650, "cls": "hot", "rot": 2},
  # s05 box 3 (peak 1): city at night; the Espresso Martini lands big on the bar; VODKA + ESPRESSO
  {"id": "p5", "kind": "plate", "src": P + "city.png", "t0": C("s05"), "t1": C("s06"), "in": "whip", "kicks": [(w("s05", "night") - 0.05, 1.05, "50% 60%")]},
  {"id": "em", "kind": "obj", "src": E + "espm.png", "t0": C("s05") + 0.06, "t1": C("s06"), "cx": 500, "by": 1350, "wd": 440, "in": "drop",
   "kicks": [(w("s05", "martini") - 0.05, 1.1, "50% 80%"), (w("s05", "espresso", 2) - 0.05, 1.0, "50% 80%")]},
  {"id": "vk", "kind": "obj", "src": E + "vodka.png", "t0": w("s05", "vodka") - 0.04, "t1": C("s06"), "cx": 170, "by": 1312, "wd": 130, "hmax": 360, "in": "pop"},
  {"id": "cu", "kind": "obj", "src": E + "cup.png", "t0": w("s05", "espresso", 2) - 0.04, "t1": C("s06"), "cx": 830, "by": 1312, "wd": 180, "hmax": 160, "in": "pop"},
  {"id": "t5a", "kind": "tab", "t0": w("s05", "vodka") - 0.02, "t1": C("s06"), "text": "VODKA", "x": 170, "y": 880, "rot": -2},
  {"id": "t5b", "kind": "tab", "t0": w("s05", "espresso", 2) - 0.02, "t1": C("s06"), "text": "ESPRESSO", "x": 820, "y": 1080, "cls": "hot", "rot": 2},
  hd("h5", [("BIG NIGHT OUT", "", 84, -1.5), ("= ESPRESSO MARTINI", "hot", 72, 1)], C("s05") + 0.05, C("s06"), stagger=w("s05", "espresso") - C("s05") - 0.1),
  # s06 box 4 (peak 2): midnight; the French 75 rises; CHAMPAGNE + GIN; on "named" the toy cannon rolls in, on "cannon" it fires
  {"id": "p6", "kind": "plate", "src": P + "midnight.png", "t0": C("s06"), "t1": C("s07"), "in": "slide", "kicks": [(CANNON - 0.04, 1.04, "40% 60%")]},
  {"id": "lj", "kind": "obj", "src": E + "ledge.png", "t0": C("s06"), "t1": C("s07"), "cx": 540, "cy": LEDGE + 333, "wd": 1900, "in": "cut"},   # reaches the frame bottom: no town peeking under it
  {"id": "gn", "kind": "obj", "src": E + "gun.png", "t0": NAMED - 0.05, "t1": C("s07"), "cx": 560, "by": LEDGE + 88, "wd": 460, "in": "roll", "recoil": CANNON - 0.02, "noshadow": True},   # the trail sits lower than the wheels: wheel bottoms on the ledge   # (before the flute in the DOM: it rolls in BEHIND the flute's foot)
  {"id": "f6", "kind": "obj", "src": E + "f75.png", "t0": C("s06") + 0.06, "t1": C("s07"), "cx": 215, "by": LEDGE + 12, "wd": 240, "in": "rise"},
  {"id": "ch", "kind": "obj", "src": E + "champagne.png", "t0": w("s06", "champagne") - 0.04, "t1": NAMED, "cx": 700, "by": LEDGE + 12, "wd": 170, "hmax": 520, "in": "pop", "out": "drop"},
  {"id": "g6", "kind": "obj", "src": E + "gin.png", "t0": w("s06", "gin") - 0.04, "t1": NAMED, "cx": 860, "by": LEDGE + 12, "wd": 130, "hmax": 400, "in": "pop", "out": "drop"},
  {"id": "t6a", "kind": "tab", "t0": w("s06", "champagne") - 0.02, "t1": NAMED, "text": "CHAMPAGNE", "x": 690, "y": 800, "rot": -2},
  {"id": "t6b", "kind": "tab", "t0": w("s06", "gin") - 0.02, "t1": NAMED, "text": "GIN", "x": 860, "y": 900, "rot": 2},
  {"id": "cam6", "kind": "cam", "t0": C("s06"), "t1": C("s07"), "ids": ["p6", "lj", "f6", "ch", "g6", "t6a", "t6b"],   # P1: push onto the bottles, back to wide for the cannon
   "moves": [(w("s06", "champagne") - 0.15, 0.5, 1.2, 780, 1150), (NAMED - 0.35, 0.35, 1.0, 540, 960)]},
  {"id": "cf", "kind": "obj", "src": E + "confetti.png", "t0": CANNON - 0.02, "t1": C("s07"), "cx": 860, "cy": 880, "wd": 400, "rot": -12, "in": "burst"},
  hd("h6", [("GOOD NEWS", "", 84, -1.5), ("AT MIDNIGHT", "", 84, 1), ("= FRENCH 75", "hot", 92, -1)], C("s06") + 0.05, NAMED - 0.04, stagger=0.25),
  hd("h6b", [("NAMED AFTER A", "", 84, -1.5), ("WWI CANNON", "hot", 96, 1)], NAMED - 0.02, C("s07"), stagger=0.15),   # both rows up from "named": the reveal holds ≥ 1.5 s
  # s07 box 5: rainy night in; the Toddy on the sill; WHISKY + HONEY; a paper kettle pours on "hot water"
  {"id": "p7", "kind": "plate", "src": P + "rainy.png", "t0": C("s07"), "t1": C("s08"), "in": "slide"},
  {"id": "td", "kind": "obj", "src": E + "toddy.png", "t0": C("s07") + 0.06, "t1": C("s08"), "cx": 640, "by": 1290, "wd": 430, "in": "drop"},
  {"id": "cam7", "kind": "cam", "t0": C("s07"), "t1": C("s08"), "ids": ["p7", "td", "wk", "hn", "t7a", "t7b"],   # P1: Toddy → whisky + honey → back for the kettle
   "moves": [(w("s07", "toddy") - 0.1, 0.5, 1.15, 640, 1100), (w("s07", "whiskey") - 0.15, 0.5, 1.2, 300, 1150), (w("s07", "hot", 2) - 0.2, 0.4, 1.05, 620, 1000)]},
  {"id": "wk", "kind": "obj", "src": E + "whisky.png", "t0": w("s07", "whiskey") - 0.04, "t1": C("s08"), "cx": 200, "by": 1282, "wd": 140, "hmax": 380, "in": "pop"},
  {"id": "hn", "kind": "obj", "src": E + "honey.png", "t0": w("s07", "honey") - 0.04, "t1": C("s08"), "cx": 350, "by": 1282, "wd": 140, "hmax": 170, "in": "pop"},
  {"id": "kt", "kind": "obj", "src": E + "kettle.png", "t0": w("s07", "hot", 2) - 0.12, "t1": C("s08"), "cx": 790, "cy": 720, "wd": 300, "rot": -14, "in": "swing"},
  {"id": "t7a", "kind": "tab", "t0": w("s07", "whiskey") - 0.02, "t1": C("s08"), "text": "WHISKY", "x": 200, "y": 820, "rot": -2},
  {"id": "t7b", "kind": "tab", "t0": w("s07", "honey") - 0.02, "t1": C("s08"), "text": "HONEY", "x": 360, "y": 960, "rot": 2},
  {"id": "t7c", "kind": "tab", "t0": w("s07", "hot", 2) - 0.02, "t1": C("s08"), "text": "HOT WATER", "x": 520, "y": 620, "cls": "hot", "rot": -2},
  hd("h7", [("RAINY NIGHT IN", "", 84, -1.5), ("= HOT TODDY", "hot", 96, 1)], C("s07") + 0.05, C("s08"), stagger=w("s07", "hot") - C("s07") - 0.1),
  # s08 button: a paper phone holding the REAL elixiary.com hero; a new mood types into the box; the logo lands
  {"id": "p8", "kind": "plate", "src": P + "pick.png", "t0": C("s08"), "t1": END, "in": "slide"},
  {"id": "ph", "kind": "phone", "src": E + "phone.png", "t0": C("s08"), "t1": END, "cx": 540, "cy": 1070, "wd": 640, "type0": w("s08", "tell") - 0.1, "type1": w("s08", "drink"),
   "moves": [(w("s08", "tell") - 0.15, 0.6, {"scale": 1.32, "transformOrigin": "50% 62%"})]},   # push into the real mood box and hold while the mood types in
  hd("h8", [("MOOD NOT", "", 84, -1.5), ("ON THE LIST?", "hot", 84, 1)], C("s08") + 0.05, w("s08", "tell") - 0.08, stagger=0.25),
  hd("h8b", [("TELL ELIXIARY,", "", 80, -1.5), ("IT MAKES YOUR DRINK", "hot", 68, 1)], w("s08", "tell") - 0.06, LOGO_T + 0.1, stagger=w("s08", "makes") - w("s08", "tell")),   # display type = the spoken words → the rail hides (no captions over the site)
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T + 0.1, "t1": END, "cx": 540, "cy": 330, "wd": 210},
]

SFX = [  # (t, file, dB) — library foley + ElevenLabs effects (cork pop, kettle, paper slap, paper tap); ≤ 2 uses per file (AU5)
  (0.03, f"{FK}/elx-ice-drop-glass.wav", -14),                          # hook: ice into the Negroni as it lands
  (NOON - 0.03, f"{FK}/elx-paper-slap.wav", -11),                         # accent: the red X slaps on "noon"
  (C("s02") + 0.12, f"{FK}/elx-paper-tap.wav", -18),                     # the covered glasses land
  (w("s02", "pick") - 0.04, f"{FK}/elx-paper-tap.wav", -16),             # the mood tabs flip up
  (HOLD + 0.1, f"{FK}/elx-soda-fizz.wav", -18),                          # the Spritz lands: fizz
  (w("s03", "ice") - 0.03, f"{FK}/elx-ice-clink.wav", -18),              # ice
  (C("s04") + 0.1, f"{FK}/elx-bottle-set.wav", -20),                      # the Negroni set down
  (w("s04", "slowly") - 0.1, f"{FK}/elx-bar-spoon-stir.wav", -20),       # a slow stir
  (w("s05", "martini") - 0.04, f"{FK}/elx-shaker-rattle-short.wav", -15), # accent (peak 1): the shaker
  (w("s05", "espresso", 2) - 0.05, f"{FK}/elx-espresso-steam.wav", -20), # espresso
  (CANNON - 0.03, f"{FK}/elx-cork-pop-confetti.wav", -2),                 # HERO: the cannon fires a cork pop and confetti
  (C("s07"), f"{FK}/elx-rain-window.wav", -24),                           # texture: rain on the window
  (w("s07", "hot", 2) - 0.1, f"{FK}/elx-kettle-pour-mug.wav", -15),       # the kettle pours
  (w("s08", "tell") - 0.08, f"{FK}/phone-typing.wav", -22),               # the mood types in
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -10),       # sonic logo
]
M0 = round(B["s01"][1] + 0.12, 3)                 # music enters after the hook words
MF = round(34.26 - (CANNON - M0), 3)              # t3's hit (34.26 s) lands on "cannon"
MUSIC = [  # ENTERS/SPARSE → BED → THIN (slow evening) → LIFT (peak 1) → THIN (anticipation) → FULL on "cannon" → BED → FULL → HARD OUT
  (M0, HOLD, -19), (HOLD, C("s04"), -15), (C("s04"), C("s05"), -19), (C("s05"), C("s06"), -17),
  (C("s06"), CANNON - 0.06, -24), (CANNON - 0.06, C("s07") + 0.9, -6), (C("s07") + 0.9, C("s08"), -16), (C("s08"), B["s08"][1] + 0.05, -13)]
XF = 0.08

# ---- kinetic captions: paper-tab rail. Verbatim script text on the word stamps; phrase chunks (≤ 22 chars) as rows of small
# cream paper tabs; the phrase shows faded to read ahead, each word lands on its onset, the stressed word is a red tab.
# Hidden where display type shows the same words (13 §6).
CAP_Y, CAP_MAX = 1400, 22
RAIL_HIDE = set()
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
    out = [{"id": f"cap{i}", "lid": lid, "t0": round(max(0.0, ws[0]["s"] - 0.06), 3), "words": ws} for i, (lid, ws) in enumerate(chunks)]   # never < 0: GSAP shifts the whole timeline to fit a negative child
    heads = [(l["t0"], l["t1"], set(re.findall(r"[a-z0-9'-]+", " ".join(r[0] for r in l["rows"]).lower()))) for l in LAYERS if l["kind"] == "head"]
    STOP = {"a", "the", "an", "and", "is"}
    def shown(c):   # hidden when every content word is on screen in display type (13 §6)
        ws = {re.sub(r"[^a-z0-9'-]", "", x["w"].lower()) for x in c["words"]} - STOP
        return any(h0 < c["words"][-1]["e"] and h1 > c["t0"] and ws <= hw for h0, h1, hw in heads)
    out = [c for c in out if not shown(c)]
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        ids = [l["id"] for l in TL["lines"]]; k = ids.index(c["lid"])
        nxl = C(ids[k + 1]) if k + 1 < len(ids) else UNTIL   # never past the next spoken line's cut (even when its captions are hidden)
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T + 0.14, nxl), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:Archivo;src:url(assets/Archivo.woff2) format('woff2');font-weight:100 900;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#2B211C}
.lay{position:absolute;inset:0;visibility:hidden}.lay.top{z-index:5}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.pf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(30px) brightness(.9);transform:scale(1.2)}
.ow{position:absolute}.sh{position:absolute;left:12%;right:-8%;bottom:-2.5%;height:7%;background:radial-gradient(ellipse at 55% 50%,rgba(43,25,12,.42),rgba(43,25,12,0) 70%)}.ob{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(3px 4px 2px rgba(43,25,12,.45)) drop-shadow(16px 24px 22px rgba(43,25,12,.30))}
.tb{display:inline-block;font:800 46px/1 Archivo,sans-serif;letter-spacing:-.01em;color:#2B211C;background:#F5ECDD;padding:12px 22px 14px;border-radius:3px;white-space:nowrap;
 box-shadow:0 2px 0 rgba(0,0,0,.10),8px 14px 18px rgba(30,15,5,.38)}
.tb.hot{background:#B8322A;color:#F5ECDD}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:10px;perspective:900px}
.hd .tb{padding:10px 30px 18px;letter-spacing:-.03em;transform-origin:50% 0}
.tg{position:absolute;transform:translate(-50%,-50%)}
.ml{position:absolute;display:flex;flex-direction:column;perspective:900px}
.ml .rw{display:flex;align-items:center;gap:16px;transform-origin:0 0}
.ml .nm{display:inline-flex;align-items:center;justify-content:center;width:84px;height:84px;font:800 52px/1 Archivo,sans-serif;background:#B8322A;color:#F5ECDD;border-radius:3px;box-shadow:8px 14px 18px rgba(30,15,5,.38)}
.ml .tb{font-size:56px}
.scr{position:absolute;overflow:hidden;border-radius:26px;background:#fff}.scr img{position:absolute;left:0;top:0;width:100%;opacity:0}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 10px}
.cap .cw{font-size:58px;opacity:0}
#grain{position:absolute;inset:-50%;opacity:.08;mix-blend-mode:overlay;background:url(assets/grain.png);pointer-events:none;z-index:7}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 58%,rgba(43,25,12,.28));pointer-events:none;z-index:4}"""

SLIDE = 0.34
CUTS = {C(k) for k in B} | {HOLD}
SLIDES = [l["t0"] for l in LAYERS if l["kind"] == "plate" and l.get("in") in ("slide", "whip")]
for l in LAYERS:
    if l["kind"] in ("obj", "phone"):
        for c0 in SLIDES:
            if c0 <= l["t0"] < c0 + 0.3: l["t0"] = round(c0 + 0.3, 3)
for l in LAYERS:   # the outgoing box (plate + its objects) stays up under the incoming plate until that one has slid in on top
    if l["kind"] in ("plate", "obj", "cam") and l["t1"] < END and l["t1"] in CUTS and not l.get("out"): l["t1"] = round(l["t1"] + SLIDE, 3)

def obj_box(l):
    W, H = size(l["src"]); wd = l["wd"]; ht = wd * H / W
    if l.get("hmax") and ht > l["hmax"]: ht = l["hmax"]; wd = ht * W / H
    cy = l["by"] - ht / 2 if "by" in l else l["cy"]
    return l["cx"] - wd / 2, cy - ht / 2, wd, ht

def tab(text, cls="", size=46, rot=0, extra=""):
    return f'<span class="tb {cls}" style="font-size:{size}px;transform:rotate({rot}deg);{extra}">{text}</span>'

def html():
    parts = []
    for l in LAYERS:
        if l["t0"] >= UNTIL: continue
        k = l["kind"]; n0 = len(parts)
        if k == "plate":
            src = f'assets/{os.path.basename(l["src"])}'
            parts.append(f'<div class="lay pl" id="{l["id"]}"><div class="pw"><img class="pf" src="{src}"><img class="pb" src="{src}" style="top:{l.get("dy", 0)}px"></div></div>')
        elif k == "obj":
            x, y, wd, ht = obj_box(l)
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px;transform-origin:50% 90%;rotate:{l.get("rot", 0)}deg">{'<div class="sh"></div>' if "by" in l and l["src"] != E + "ledge.png" and not l.get("noshadow") else ""}<img class="ob" src="assets/{os.path.basename(l["src"])}"></div></div></div>')
        elif k == "head":
            rows = "".join(tab(t, c, s, r) for t, c, s, r in l["rows"])
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="hd" style="left:{l["x"]}px;top:{l["y"]}px">{rows}</div></div>')
        elif k == "tab":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="tg" style="left:{l["x"]}px;top:{l["y"]}px">{tab(l["text"], l.get("cls", ""), l.get("size", 46), l.get("rot", 0))}</div></div>')
        elif k == "list":
            rows = "".join(f'<div class="rw" style="margin-bottom:{l["gap"] - 84}px"><span class="nm">{i + 1}</span>{tab(m.upper(), "", 56, (-1) ** i * 1.2)}</div>' for i, m in enumerate(l["items"]))
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="ml" style="left:{l["x"]}px;top:{l["y"]}px">{rows}</div></div>')
        elif k == "phone":
            x, y, wd, ht = obj_box(l); sx, sy, sw, sh = SCREEN
            frames = sorted(f for f in os.listdir(os.path.join(HERE, "img/app")) if f.startswith("hero_"))
            imgs = "".join(f'<img src="assets/{f}">' for f in frames)
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px">'
                         f'<img class="ob" src="assets/{os.path.basename(l["src"])}"><div class="scr" style="left:{sx * wd:.0f}px;top:{sy * ht:.0f}px;width:{sw * wd:.0f}px;height:{sh * ht:.0f}px">{imgs}</div></div></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids")} for l in LAYERS if l["t0"] < UNTIL])
    nframes = len([f for f in os.listdir(os.path.join(HERE, "img/app")) if f.startswith("hero_")]) if os.path.isdir(os.path.join(HERE, "img/app")) else 0
    js = """
const tl = gsap.timeline({paused: true}); const CFG = %s; const END = %s; const CAPS = %s; const NF = %s;
for (const l of CFG) {
  const el = document.getElementById(l.id); const t1 = Math.min(l.t1, END);
  tl.set(el, {visibility: 'visible'}, l.t0); if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1);
  if (l.kind === 'plate') {
    const pw = el.querySelector('.pw');
    if (l.in === 'slide' || l.in === 'whip') { tl.set(el, {zIndex: 4}, l.t0); tl.set(el, {zIndex: 1}, l.t0 + 0.33); }   // slides in OVER the outgoing box, then drops behind its own objects
    if (l.in === 'slide') tl.fromTo(pw, {xPercent: 100, rotation: 2}, {xPercent: 0, rotation: 0, duration: 0.32, ease: 'power3.out', immediateRender: false}, l.t0);   // the next paper box slides in
    if (l.in === 'whip') tl.fromTo(pw, {xPercent: 100, scale: 1.15}, {xPercent: 0, scale: 1, duration: 0.24, ease: 'expo.out', immediateRender: false}, l.t0);
    tl.fromTo(el.querySelector('.pb'), {scale: 1}, {scale: 1.045, duration: Math.max(0.5, t1 - l.t0), ease: 'none', immediateRender: false}, l.t0);   // slow push
    (l.kicks || []).forEach(([t, sc, o]) => { tl.to(pw, {scale: sc, rotation: 1.2, transformOrigin: o, duration: 0.08, ease: 'power2.out'}, t); tl.to(pw, {scale: 1, rotation: 0, duration: 0.35, ease: 'back.out(2)'}, t + 0.08); });
  }
  if (l.kind === 'obj' || l.kind === 'phone') {
    const im = el.querySelector('.ow'), mo = el.querySelector('.mo');
    if (l.in === 'settle') tl.fromTo(im, {scale: 1.1, y: -60}, {scale: 1, y: 0, duration: 0.45, ease: 'back.out(1.6)', immediateRender: false}, l.t0);
    if (l.in === 'pop') tl.fromTo(im, {scale: 1.3, y: 34, opacity: 0}, {scale: 1, y: 0, opacity: 1, duration: 0.3, ease: 'expo.out', immediateRender: false}, l.t0);
    if (l.in === 'drop') tl.fromTo(im, {y: -1000}, {y: 0, duration: 0.42, ease: 'back.out(1.5)', immediateRender: false}, l.t0);
    if (l.in === 'rise') tl.fromTo(im, {y: 900}, {y: 0, duration: 0.45, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'slap') tl.fromTo(im, {scale: 1.45, opacity: 0}, {scale: 1, opacity: 1, duration: 0.14, ease: 'power4.in', immediateRender: false}, l.t0);
    if (l.in === 'roll') tl.fromTo(im, {x: -320, rotation: -4}, {x: 0, rotation: 0, duration: 0.45, ease: 'power2.out', immediateRender: false}, l.t0);
    if (l.in === 'swing') tl.fromTo(im, {x: 500, y: -300, rotation: 20}, {x: 0, y: 0, rotation: 0, duration: 0.4, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'burst') { tl.fromTo(im, {scale: 0.12, opacity: 0, transformOrigin: '0%% 100%%'}, {scale: 1, opacity: 1, duration: 0.42, ease: 'expo.out', immediateRender: false}, l.t0);
      tl.to(im, {y: 60, duration: Math.max(0.5, t1 - l.t0 - 0.42), ease: 'sine.in'}, l.t0 + 0.42); }
    if (l.recoil) { tl.to(im, {x: -40, rotation: -3, duration: 0.07, ease: 'power3.out'}, l.recoil); tl.to(im, {x: 0, rotation: 0, duration: 0.4, ease: 'back.out(2)'}, l.recoil + 0.07); }
    if (l.out === 'drop' && t1 < END) tl.to(im, {y: 900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (!['burst', 'slap'].includes(l.in)) tl.fromTo(mo, {y: 0}, {y: -8, duration: Math.max(0.5, t1 - l.t0), ease: 'steps(' + Math.max(2, Math.round((t1 - l.t0) * 6)) + ')', immediateRender: false}, l.t0);   // paper idle on twos
    (l.moves || []).forEach(([t, d, p]) => { if (t < t1) tl.to(im, Object.assign({duration: d, ease: 'power2.inOut'}, p), t); });
    (l.kicks || []).forEach(([t, sc, o]) => { tl.to(el, {scale: sc, transformOrigin: o, duration: 0.12, ease: 'power2.out'}, t); tl.to(el, {scale: 1, duration: 0.4, ease: 'power2.inOut'}, t + 0.12); });
    if (l.kind === 'phone' && NF) { const ims = el.querySelectorAll('.scr img');
      tl.fromTo(im, {y: 420, rotation: 4}, {y: 0, rotation: 0, duration: 0.24, ease: 'back.out(1.4)', immediateRender: false}, l.t0);   // rises fast: the box is never empty
      tl.set(ims[0], {opacity: 1}, l.t0); const dt = (l.type1 - l.type0) / Math.max(1, ims.length - 1);
      ims.forEach((x, i) => { if (i) { tl.set(x, {opacity: 1}, l.type0 + i * dt); tl.set(ims[i - 1], {opacity: 0}, l.type0 + i * dt); } }); }
  }
  if (l.kind === 'head') {
    const ls = el.querySelectorAll('.tb');
    if (l.t0 === 0) ls.forEach(x => tl.fromTo(x, {scale: 1.06}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0));   // the hook reads on frame 0
    else ls.forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0); tl.fromTo(x, {opacity: 0, rotationX: -85}, {opacity: 1, rotationX: 0, duration: 0.34, ease: 'back.out(1.8)', immediateRender: false}, l.t0 + i * (l.stagger || 0)); });   // tab flips up
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.12}, t1 - 0.12);
  }
  if (l.kind === 'tab') {
    tl.fromTo(el.querySelector('.tb'), {opacity: 0, scale: 0.5}, {opacity: 1, scale: 1, duration: 0.26, ease: 'back.out(2.4)', immediateRender: false}, l.t0);
    if (t1 < END) tl.to(el, {opacity: 0, duration: 0.12}, t1 - 0.12);
  }
  if (l.kind === 'list') {
    el.querySelectorAll('.rw').forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0);
      tl.fromTo(x, {opacity: 0, rotationX: -85}, {opacity: 1, rotationX: 0, duration: 0.3, ease: 'back.out(1.8)', immediateRender: false}, l.t0 + i * l.stagger); });
  }
  if (l.kind === 'cam') { const els = l.ids.map(i => document.getElementById(i)).filter(Boolean);   // zoom s about (px, py): scale from the centre + the matching shift
    l.moves.forEach(([t, d, s, px, py]) => tl.to(els, {scale: s, x: (1 - s) * (px - 540), y: (1 - s) * (py - 960), transformOrigin: '50%% 50%%', duration: d, ease: 'power2.inOut'}, t)); }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.6, opacity: 0}, {scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // paper-tab rail: words land on their stamps, faded ahead, the stressed word is a red tab
  const el = document.getElementById(c.id), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  c.words.forEach((w, i) => { const x = ws[i];
    if (w.s - 0.04 > c.t0) tl.set(x, {opacity: 0.7}, c.t0);
    tl.fromTo(x, {opacity: 0.7, y: 10}, {opacity: 1, y: 0, duration: 0.14, ease: 'power3.out', immediateRender: false}, Math.max(0, c.t0, w.s - 0.04)); });
  if (c.t1 < END) tl.to(el, {opacity: 0, duration: 0.06}, c.t1 - 0.06);
}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(tab(x["w"], "hot cw" if x["hot"] else "cw", 58, (-1) ** i * 1.2) for i, x in enumerate(c["words"])) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>025 pick your mood</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{UNTIL}">
{chr(10).join(parts)}
<div id="vig"></div><div id="grain"></div>
{caps}
</div>
<script>{js}</script>
</body></html>"""

SCREEN = (0.156, 0.155, 0.704, 0.685)   # the phone's white glass inside phone.png (left, top, width, height as fractions) — measured on the cut-out

def build():
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
    shutil.copy(os.path.join(HERE, "frames/assets/Archivo.woff2"), a)
    srcs = [l["src"] for l in LAYERS if "src" in l and l["t0"] < UNTIL]
    for s in srcs:
        if os.path.exists(os.path.join(HERE, s)): shutil.copy(os.path.join(HERE, s), a)
    if any(l["kind"] == "phone" and l["t0"] < UNTIL for l in LAYERS):
        for f in os.listdir(os.path.join(HERE, "img/app")):
            if f.startswith("hero_"): shutil.copy(os.path.join(HERE, "img/app", f), a)
    page = html(); open(os.path.join(comp, "index.html"), "w").write(page)
    missing = sorted({m for m in re.findall(r'src="assets/([^"]+)"', page) if not os.path.exists(os.path.join(a, m))})
    if missing: sys.exit("missing assets: " + ", ".join(missing))

def cues():
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": 0, "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t3-generator-upbeat.mp3")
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
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", HERE, "--tp", "-2.0"])   # AAC adds ~0.6 dB over the limiter (S2)
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
