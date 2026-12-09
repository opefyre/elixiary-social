#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 051 moscow-mule-mug (Neon at night; engine from 035) in HyperFrames.
Bar plate (from 035) + crates, pour and photo plates (img/pl, free web Seedream); neon-lit cut-outs (img/el, cutout.swift). In code (type is allowed):
Plus Jakarta Sans neon words that flicker on, neon-tube tags, the large caption rail at y 1250. Engine and timeline INLINE.
Audio: ElevenLabs Daniel (vo/el/take1, cut per line) + music t1 + rain bed + bar foley → out/cues.json → audio_balance --fix → mix.py (music ride, AU7) → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"negroni": {"agroni", "groni"}, "campari": {"kampari", "compari"}, "whiskey": {"whisky"}, "whisky": {"whiskey"}, "spritz": {"spritzer"}, "toddy": {"totti", "toddie"}, "elixiary": {"elixiry", "elixir"}, "mosca": {"moscow", "mosker", "mosco"}, "they're": {"their", "there", "theyre"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper spells some names differently between runs
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LAST = "s08"
LOGO_T = round(B[LAST][1] + 0.12, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.1, 2)
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
BASE = 1225                                      # feet on the bar counter (bar.png, from 035)
C2, C3, C4, C5, C6, C7, C8 = (C(f"s0{i}") for i in range(2, 9))
MULE = w("s01", "mule"); COPPER1 = w("s01", "copper")
TRICK = w("s02", "trick"); Y1941 = w("s02", "1941")
VODKA3 = w("s03", "vodka"); SELL3 = w("s03", "sell"); SMIRN = w("s03", "smirnoff")
BAR4 = w("s04", "bar"); SELL4 = w("s04", "sell"); GINGER4 = w("s04", "ginger")
MIXED = w("s05", "mixed"); LIME5 = w("s05", "lime"); COPPER5 = w("s05", "copper")
PHOTO6 = w("s06", "photographed"); BART = w("s06", "bartenders"); MUG6 = w("s06", "mug"); BOTTLE6 = w("s06", "bottle")
SHOWED = w("s07", "showed"); NEXT = w("s07", "next")
VODKA8 = w("s08", "vodka"); LIME8 = w("s08", "lime"); GINGER8 = w("s08", "ginger"); ICE8 = w("s08", "ice"); COPPER8 = w("s08", "copper")
def hd(lid, rows, t0, t1, x=90, y=230, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "pop"}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
NS = {"noshadow": True}
VOD = {"imgcss": "filter:saturate(.12) brightness(1.15) contrast(1.05)"}

LAYERS = [
  {"id": "p1", "kind": "plate", "src": P + "bar.png", "t0": 0, "t1": C3, "in": "none", "dy": -90, "zoom": 1.06},
  # s01 hook: the copper mug glowing on the dark bar; WHY COPPER?
  ob("m1", "mug", 0, C2, 540, 640, by=BASE, **{"in": "settle", **NS}),
  hd("h1", [("MOSCOW MULE:", "", 72, 0), ("WHY COPPER?", "hot", 104, 0)], 0, C2, y=240),
  cam("cam1", 0, C2, ["p1", "m1"], [(0.05, 1.3, 1.12, 540, 980), (COPPER1 - 0.1, 0.6, 1.26, 540, 1000)]),
  # s02: the mug slides aside; 1941 strikes on; SALES TRICK
  ob("m2", "mug", C2, C3, 760, 420, by=BASE, **{"in": "roll", **NS}),
  tg("t2a", "SALES TRICK", TRICK - 0.04, C3, 380, 560, "hot", 84, -3),
  tg("t2b", "1941", Y1941 - 0.04, C3, 380, 760, "", 150, 2),
  cam("cam2", C2, C3, ["p1", "m2"], [(C2 + 0.1, 0.8, 1.12, 700, 1000), (TRICK - 0.1, 0.4, 1.4, 760, 1050), (Y1941 - 0.1, 0.4, 1.0, 540, 960)]),
  # s03: dusty crates of vodka nobody wants
  {"id": "p3", "kind": "plate", "src": P + "crates_vodka.png", "t0": C3, "t1": C4, "in": "whip"},
  ob("v3", "vodka", C3 + 0.3, C4, 540, 300, by=1500, **{"in": "drop", **NS, **VOD}),
  tg("t3a", "VODKA", VODKA3 - 0.04, C4, 540, 530, "", 66, -2),
  tg("t3b", "SMIRNOFF", SMIRN - 0.04, C4, 540, 650, "", 72, 1.5),
  tg("t3c", "UNSOLD", SELL3 - 0.04, C4, 540, 390, "hot", 96, -6),
  cam("cam3", C3, C4, ["p3", "v3"], [(C3 + 0.35, 2.4, 1.12, 540, 1100)]),
  # s04: dusty crates of ginger beer nobody wants
  {"id": "p4", "kind": "plate", "src": P + "crates_ginger.png", "t0": C4, "t1": C5, "in": "whip"},
  ob("g4", "gingerbeer", C4 + 0.3, C5, 540, 320, by=1500, **{"in": "drop", **NS}),
  tg("t4a", "BAR OWNER", BAR4 - 0.04, C5, 540, 520, "", 66, 2),
  tg("t4b", "GINGER BEER", GINGER4 - 0.04, C5, 540, 640, "", 72, -1.5),
  tg("t4c", "UNSOLD", SELL4 - 0.04, C5, 540, 390, "hot", 96, 6),
  cam("cam4", C4, C5, ["p4", "g4"], [(C4 + 0.35, 2.2, 1.12, 540, 1100)]),
  # s05: the two meet: vodka + ginger beer + lime → the copper mug (peak 1)
  {"id": "p5", "kind": "plate", "src": P + "bar.png", "t0": C5, "t1": MIXED - 0.08, "in": "none", "dy": -90, "zoom": 1.06},
  ob("v5", "vodka", C5, MIXED - 0.08, 300, 250, by=BASE, **{"in": "roll", **NS, **VOD}),
  ob("g5", "gingerbeer", C5 + 0.1, MIXED - 0.08, 780, 280, by=BASE, **{"in": "swing", **NS}),
  {"id": "p5b", "kind": "plate", "src": P + "pour.png", "t0": MIXED - 0.08, "t1": COPPER5 - 0.12, "in": "none"},
  tg("t5a", "VODKA + GINGER BEER", MIXED - 0.04, COPPER5 - 0.12, 540, 300, "", 62, -1.5),
  ob("l5", "lime", LIME5 - 0.06, COPPER5 - 0.12, 820, 300, cy=560, **{"in": "slap", **NS}),
  tg("t5b", "+ LIME", LIME5 - 0.04, COPPER5 - 0.12, 560, 420, "hot", 76, 2),
  {"id": "p5c", "kind": "plate", "src": P + "bar.png", "t0": COPPER5 - 0.12, "t1": C6, "in": "none", "dy": -90, "zoom": 1.06},
  ob("m5", "mug", COPPER5 - 0.12, C6, 540, 560, by=BASE, **{"in": "drop", **NS}),
  tg("t5c", "IN A COPPER MUG", COPPER5 - 0.04, C6, 540, 330, "hot", 80, -1),
  cam("cam5", C5, C6, ["p5", "v5", "g5", "p5b", "p5c", "m5"], [(C5 + 0.1, 0.5, 1.08, 540, 980), (MIXED, 0.9, 1.2, 540, 1000), (COPPER5 - 0.1, 0.05, 1.0, 540, 960), (COPPER5, 0.5, 1.12, 540, 1050)]),
  # s06: the camera flashes; the instant photo of a bartender with the mug and the bottle (peak 2)
  {"id": "p6", "kind": "plate", "src": P + "bar.png", "t0": C6, "t1": BART - 0.05, "in": "none", "dy": -90, "zoom": 1.06},
  ob("c6", "camera", C6, BART - 0.05, 540, 640, by=BASE, **{"in": "rise", **NS}),
  tg("t6a", "PHOTOGRAPHED", PHOTO6 - 0.04, BART - 0.05, 540, 330, "", 76, -1.5),
  {"id": "f6", "kind": "flash", "t0": PHOTO6 + 0.12, "t1": PHOTO6 + 0.6},
  {"id": "p6b", "kind": "plate", "src": P + "photo.png", "t0": BART - 0.05, "t1": C7, "in": "whip"},
  {"id": "f6b", "kind": "flash", "t0": BART - 0.05, "t1": BART + 0.45},
  tg("t6b", "BARTENDER", BART - 0.04, C7, 300, 300, "", 62, -3),
  tg("t6c", "+ MUG", MUG6 - 0.04, C7, 640, 300, "hot", 66, 2),
  tg("t6d", "+ BOTTLE", BOTTLE6 - 0.04, C7, 540, 420, "", 66, -1),
  cam("cam6", C6, C7, ["p6", "c6", "p6b"], [(C6 + 0.1, 0.9, 1.1, 540, 900), (BART, 2.0, 1.16, 540, 1000)]),
  # s07: the photo goes down on the next bar's counter: THE MUG WAS THE AD
  {"id": "p7", "kind": "plate", "src": P + "bar.png", "t0": C7, "t1": C8, "in": "none", "dy": -90, "zoom": 1.06},
  ob("ph7", "print", C7, C8, 540, 640, cy=1000, **{"in": "swing", **NS, "rot": -3}),
  tg("t7a", "THE NEXT BAR", NEXT - 0.04, C8, 540, 300, "", 72, 1.5),
  tg("t7b", "THE MUG WAS THE AD", NEXT + 0.35, C8, 540, 1400, "hot", 70, -1.5),
  cam("cam7", C7, C8, ["p7", "ph7"], [(C7 + 0.2, 1.6, 1.1, 540, 1000)]),
  # s08: the recipe; the finished mug; logo
  {"id": "p8", "kind": "plate", "src": P + "bar.png", "t0": C8, "t1": END, "in": "none", "dy": -90, "zoom": 1.06},
  ob("m8", "mug", C8, END, 540, 560, by=BASE, **{"in": "settle", **NS}),
  tg("t8a", "45 ML VODKA", VODKA8 - 0.04, END, 300, 300, "", 58, -2),
  tg("t8b", "LIME", LIME8 - 0.04, END, 780, 300, "", 58, 2),
  tg("t8c", "GINGER BEER", GINGER8 - 0.04, END, 330, 420, "", 58, 1.5),
  tg("t8d", "OVER ICE", ICE8 - 0.04, END, 770, 420, "hot", 58, -2),
  cam("cam8", C8, END, ["p8", "m8"], [(C8 + 0.1, 0.5, 1.08, 540, 1000), (VODKA8 - 0.1, 0.5, 1.25, 540, 1100), (GINGER8 - 0.1, 0.5, 1.05, 540, 960), (ICE8 - 0.1, 0.5, 1.3, 540, 1100), (COPPER8 - 0.1, 0.6, 1.08, 540, 1000)]),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": COPPER8 - 0.05, "t1": END, "cx": 540, "cy": 640, "wd": 150}
]

SFX = [
  (0.0, f"{FK}/elx-ice-clink.wav", -14),                               # hook transient: ice in the mug
  (C2 + 0.05, f"{FK}/plate-down.wav", -24),
  (Y1941 - 0.02, f"{FK}/elx-light-switch.wav", -18),                   # the 1941 neon strikes
  (C3 + 0.3, f"{FK}/elx-bottle-set.wav", -16), (SELL3 - 0.02, f"{FK}/elx-rubber-stamp.wav", -19),
  (C4 + 0.3, f"{FK}/elx-bottle-set.wav", -16), (SELL4 - 0.02, f"{FK}/elx-rubber-stamp.wav", -19),
  (MIXED - 0.1, f"{FK}/elx-pour-splash.wav", -19),                     # accent (peak 1): the pour
  (MIXED + 0.3, f"{FK}/elx-soda-fizz.wav", -26),
  (COPPER5 - 0.12, f"{FK}/elx-ice-drop-glass.wav", -16),
  (PHOTO6 + 0.1, f"{FK}/elx-camera-shutter.wav", -18),                 # accent: the flash
  (BART - 0.06, f"{FK}/elx-flash.wav", -20),
  (C7 + 0.05, f"{FK}/elx-paper-slap.wav", -14),
  (NEXT - 0.06, f"{FK}/elx-glass-clink.wav", -8),                      # HERO: the photo lands on the next bar
  (C8 + 0.05, f"{FK}/elx-ice-clink.wav", -20),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -7),
  (0.0, f"{FK}/elx-rain-window.wav", -40),                              # texture: rain outside the bar
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(32.89 - (NEXT - M0), 3)              # t1's strongest hit lands on "next bar"
MUSIC = [(M0, C3, -20), (C3, C5, -16),                                  # ENTERS → LIFT (the two unsold stories)
         (C5, C6, -19),                                                 # the mix
         (C6, B["s06"][1] + 0.05, -17),                                 # the camera
         (B["s06"][1] + 0.05, C7 + 0.25, -28),                          # dip before the reveal (music keeps playing)
         (C7 + 0.25, C8, -10),                                          # FULL swell: the photos at the next bar (reveal)
         (C8, LOGO_T, -15)]                                             # recipe, hard out on the logo
XF = 0.08
MUSIC_TRIM = 0.0

# ---- kinetic captions: paper-tab rail. Verbatim script text on the word stamps; phrase chunks (≤ 22 chars) as rows of small
# cream paper tabs; the phrase shows faded to read ahead, each word lands on its onset, the stressed word is a red tab.
# Hidden where display type shows the same words (13 §6).
CAP_Y, CAP_MAX = 1250, 20
RAIL_HIDE = set()   # the hook head shows only part of the question, so the rail runs from the first word
def stress_words():
    out = {}
    for row in open(os.path.join(HERE, "script.md")).read().splitlines():
        m = re.match(r"\| (s\d\d\w?) \| (.+?) \|", row)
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
    heads = [(l["t0"], l["t1"], set(re.findall(r"[a-z0-9'-]+", " ".join(r[0] for r in l["rows"]).lower()))) for l in LAYERS if l["kind"] == "head"] + [(l["t0"], l["t1"], set(re.findall(r"[a-z0-9'-]+", l["text"].lower()))) for l in LAYERS if l["kind"] == "tab"]
    STOP = {"a", "the", "an", "and", "is", "in", "your", "that", "shot", "called", "with", "but", "they're"}
    def shown(c):   # hidden when every content word is on screen in display type (13 §6)
        ws = {re.sub(r"[^a-z0-9'-]", "", x["w"].lower()) for x in c["words"]} - STOP
        on = set().union(*[hw for h0, h1, hw in heads if h0 < c["words"][-1]["e"] and h1 > c["t0"]])   # every display word on screen meanwhile
        return bool(ws) and ws <= on   # an all-stopword chunk is never "shown"
    out = [c for c in out if not shown(c)]
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        ids = [l["id"] for l in TL["lines"]]; k = ids.index(c["lid"])
        nxl = C(ids[k + 1]) if k + 1 < len(ids) else UNTIL   # never past the next spoken line's cut (even when its captions are hidden)
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, B[LAST][1] + 0.3, nxl), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

CSS = """@font-face{font-family:PJS;src:url(assets/PlusJakartaSans-latin.woff2) format('woff2');font-weight:200 800;font-display:block}
*{margin:0;box-sizing:border-box}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#16121B}
.lay{position:absolute;inset:0;visibility:hidden}.lay.top{z-index:5}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.pf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(30px) brightness(.9);transform:scale(1.2)}
.ow{position:absolute}.sh{position:absolute;left:14%;right:-6%;bottom:-2%;height:6%;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,.55),rgba(0,0,0,0) 70%)}.ob{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 0 28px rgba(255,59,59,.18))}
.tb{display:inline-block;font:300 46px/1.02 PJS,sans-serif;letter-spacing:.01em;color:#FFF3EE;white-space:nowrap;padding:4px 10px;
 text-shadow:0 0 4px #fff,0 0 14px #FF3B3B,0 0 34px #FF3B3B,0 0 70px rgba(255,59,59,.55)}
.tb.hot{font-weight:400;text-shadow:0 0 4px #fff,0 0 14px #FFB547,0 0 34px #FFB547,0 0 70px rgba(255,181,71,.55)}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:4px}
.tg{position:absolute;transform:translate(-50%,-50%)}
.tg .tb{padding:6px 26px 10px;border:3px solid #FF5A5A;border-radius:40px;background:rgba(14,11,18,.88);box-shadow:0 0 18px #FF3B3B,inset 0 0 12px rgba(255,59,59,.5)}
.tg .tb.hot{border-color:#FFB547;box-shadow:0 0 18px #FFB547,inset 0 0 12px rgba(255,181,71,.5)}
.logo{position:absolute}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 14px;padding:8px 22px;border-radius:18px;background:rgba(14,11,18,.62)}
.cap .cw{font-size:74px;opacity:0;padding:0;text-shadow:0 0 3px #fff,0 0 12px rgba(255,59,59,.8)}
.cap .cw.hot{text-shadow:0 0 3px #fff,0 0 12px rgba(255,181,71,.9)}
#grain{position:absolute;inset:-50%;opacity:.08;mix-blend-mode:overlay;background:url(assets/grain.png);pointer-events:none;z-index:7}
#p3 .pb{filter:hue-rotate(-14deg) saturate(1.55) brightness(.82) contrast(1.08)}
#p3 .pw::after,#p5 .pw::after,#p5b .pw::after{content:"";position:absolute;inset:0;background:linear-gradient(rgba(14,11,18,.82),rgba(14,11,18,.45) 22%,rgba(14,11,18,0) 38%)}
.lay.gl{z-index:4;mix-blend-mode:screen}.glo{position:absolute;border-radius:50%;}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 55%,rgba(8,6,10,.5));pointer-events:none;z-index:4}"""

SLIDE = 0.0   # one continuous set: no outgoing-box overlap (it double-exposed the beats)
CUTS = {C(k) for k in B}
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
    if l.get("ht"): ht = l["ht"]
    cy = l["by"] - ht / 2 if "by" in l else l["cy"]
    return l["cx"] - wd / 2, cy - ht / 2, wd, ht

def tint(l):   # a colour multiplied over the cut-out, masked to its own shape (caramel dye keeps the clay texture)
    if not l.get("tint"): return ""
    u = f'url(assets/{os.path.basename(l["src"])})'
    return f'<div style="position:absolute;inset:0;background:{l["tint"]};mix-blend-mode:multiply;opacity:.85;-webkit-mask-image:{u};mask-image:{u};-webkit-mask-size:100% 100%;mask-size:100% 100%"></div>'

def tab(text, cls="", size=46, rot=0, extra=""):
    return f'<span class="tb {cls}" style="font-size:{size}px;transform:rotate({rot}deg);{extra}">{text}</span>'

def html():
    parts = []
    for l in LAYERS:
        if l["t0"] >= UNTIL: continue
        k = l["kind"]; n0 = len(parts)
        if k == "plate":
            src = f'assets/{os.path.basename(l["src"])}'
            parts.append(f'<div class="lay pl" id="{l["id"]}"><div class="pw"><img class="pf" src="{src}"><img class="pb" src="{src}" style="top:{l.get("dy", 0)}px;width:{1080 * l.get("zoom", 1):.0f}px;height:{1920 * l.get("zoom", 1):.0f}px"></div></div>')
        elif k == "obj":
            x, y, wd, ht = obj_box(l)
            parts.append(f'<div class="lay obj" id="{l["id"]}"><div class="mo" style="position:absolute;inset:0"><div class="ow" style="left:{x:.0f}px;top:{y:.0f}px;width:{wd:.0f}px;height:{ht:.0f}px;transform-origin:50% 90%;rotate:{l.get("rot", 0)}deg">{'<div class="sh"></div>' if "by" in l and l["src"] != E + "ledge.png" and not l.get("noshadow") else ""}<img class="ob" src="assets/{os.path.basename(l["src"])}" style="{l.get('imgcss', '')}">{tint(l)}</div></div></div>')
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
        elif k == "label":
            b = next(x for x in LAYERS if x["id"] == l["bottle"]); x, y, wd, ht = obj_box(b); fx, fy, fw, fh = LABEL
            parts.append(f'<div class="lay obj" id="{l["id"]}" style="z-index:4"><div class="lbl" style="left:{x + fx * wd:.0f}px;top:{y + fy * ht:.0f}px;width:{fw * wd:.0f}px;height:{fh * ht:.0f}px">{l["text"]}</div></div>')
        elif k == "glow":
            parts.append(f'<div class="lay gl" id="{l["id"]}"><div class="glo" style="left:{l["x"] - l["r"]}px;top:{l["y"] - l["r"]}px;width:{2 * l["r"]}px;height:{2 * l["r"]}px;opacity:{l.get('soft', 1)};background:radial-gradient(circle,rgba(255,170,80,0) 0%,rgba(255,170,80,.2) {l['hole'] * 50:.0f}%,rgba(255,170,80,.58) {l['hole'] * 100:.0f}%,rgba(255,110,50,.16) {l['hole'] * 100 + 22:.0f}%,rgba(255,59,59,0) 95%)"></div></div>')   # a warm halo AROUND the bean: its own pixels stay untouched
        elif k == "flash":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,#fff 0%,#FFF3EE 35%,rgba(255,181,71,.6) 75%)"></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids")} for l in LAYERS if l["t0"] < UNTIL])
    nframes = len([f for f in os.listdir(os.path.join(HERE, "img/app")) if f.startswith("hero_")]) if os.path.isdir(os.path.join(HERE, "img/app")) else 0
    js = """
const tl = gsap.timeline({paused: true});
const flick = (x, t) => [[0, 0], [0.001, .9], [0.04, .15], [0.08, 1], [0.11, .4], [0.15, 1]].forEach(([d, o]) => tl.set(x, {opacity: o}, Math.max(0, t + d)));   // a neon tube striking
 const CFG = %s; const END = %s; const CAPS = %s; const NF = %s;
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
    if (l.out === 'lift' && t1 < END) tl.to(im, {y: -900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.in === 'fill') tl.fromTo(im, {clipPath: 'inset(100%% 0 0 0)'}, {clipPath: 'inset(0%% 0 0 0)', duration: 0.9, ease: 'power1.inOut', immediateRender: false}, l.t0);   // the dark rum rises from the bottom
    if (!['burst', 'slap', 'fill'].includes(l.in)) tl.fromTo(mo, {y: 0}, {y: -8, duration: Math.max(0.5, t1 - l.t0), ease: 'steps(' + Math.max(2, Math.round((t1 - l.t0) * 6)) + ')', immediateRender: false}, l.t0);   // paper idle on twos
    (l.moves || []).forEach(([t, d, p]) => { if (t < t1) tl.to(im, Object.assign({duration: d, ease: 'power2.inOut'}, p), t); });
    (l.kicks || []).forEach(([t, sc, o]) => { tl.to(el, {scale: sc, transformOrigin: o, duration: 0.12, ease: 'power2.out'}, t); tl.to(el, {scale: 1, duration: 0.4, ease: 'power2.inOut'}, t + 0.12); });
    if (l.kind === 'phone' && NF) { const ims = el.querySelectorAll('.scr img');
      tl.fromTo(im, {y: 420, rotation: 4}, {y: 0, rotation: 0, duration: 0.24, ease: 'back.out(1.4)', immediateRender: false}, l.t0);   // rises fast: the box is never empty
      tl.set(ims[0], {opacity: 1}, l.t0); const dt = (l.type1 - l.type0) / Math.max(1, ims.length - 1);
      ims.forEach((x, i) => { if (i) { tl.set(x, {opacity: 1}, l.type0 + i * dt); tl.set(ims[i - 1], {opacity: 0}, l.type0 + i * dt); } }); }
  }
  if (l.kind === 'head') {
    const ls = el.querySelectorAll('.tb');
    if (l.t0 === 0) ls.forEach(x => tl.fromTo(x, {scale: 1.04}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0));   // the hook reads on frame 0 (lit from the first frame)
    else ls.forEach((x, i) => flick(x, l.t0 + i * (l.stagger || 0)));   // each tube flickers on
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'tab') {
    flick(el.querySelector('.tb'), l.t0);
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'list') {
    el.querySelectorAll('.rw').forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0);
      tl.fromTo(x, {opacity: 0, rotationX: -85}, {opacity: 1, rotationX: 0, duration: 0.3, ease: 'back.out(1.8)', immediateRender: false}, l.t0 + i * l.stagger); });
  }
  if (l.kind === 'cam') { const els = l.ids.map(i => document.getElementById(i)).filter(Boolean);   // zoom s about (px, py): scale from the centre + the matching shift
    l.moves.forEach(([t, d, s, px, py]) => tl.to(els, {scale: s, x: (1 - s) * (px - 540), y: (1 - s) * (py - 960), transformOrigin: '50%% 50%%', duration: d, ease: 'power2.inOut'}, t)); }
  if (l.kind === 'glow') { const g = el.firstElementChild; flick(g, l.t0); tl.fromTo(g, {scale: 0.85}, {scale: 1.08, duration: 0.6, ease: 'sine.inOut', yoyo: true, repeat: Math.max(1, Math.floor((t1 - l.t0) / 0.6) - 1), immediateRender: false}, l.t0 + 0.15); }
  if (l.kind === 'label') tl.fromTo(el.firstElementChild, {opacity: 0, scale: 1.3}, {opacity: 1, scale: 1, duration: 0.25, ease: 'back.out(2)', immediateRender: false}, l.t0);
  if (l.kind === 'flash') tl.fromTo(el.firstElementChild, {opacity: 0.92}, {opacity: 0, duration: Math.max(0.2, t1 - l.t0), ease: 'power2.out', immediateRender: false}, l.t0);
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
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(tab(x["w"], "hot cw" if x["hot"] else "cw", 74, (-1) ** i * 1.2) for i, x in enumerate(c["words"])) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>051 moscow mule mug</title>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{UNTIL}">
{chr(10).join(parts)}
<div id="vig"></div><div id="grain"></div>
{caps}
</div>
<script>{js}</script>
</body></html>"""

LABEL = (0.08, 0.48, 0.76, 0.32)   # the blank clay label inside clear.png (left, top, width, height) — measured on the cut-out
SCREEN = (0.156, 0.155, 0.704, 0.685)   # the phone's white glass inside phone.png (left, top, width, height as fractions) — measured on the cut-out

def build():
    comp = os.path.join(HERE, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
    shutil.copy(os.path.join(HERE, "..", "014-three-beans", "frames/assets/PlusJakartaSans-latin.woff2"), a)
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
    VOGAIN = {"s07": 3.5, "s06": -1.0, "s05": -1.0, "s04": -0.5}   # the reveal is the narrator's strongest line (AU3/AU4)   # the reveal is the narrator's strongest line (AU4)
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": VOGAIN.get(x["id"], 0), "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t1-explainer-warm.mp3")
    for i, (a0, a1, v) in enumerate(MUSIC):
        if a0 >= UNTIL: continue
        first, last = i == 0, i == len(MUSIC) - 1 or MUSIC[i + 1][0] >= UNTIL
        s0 = a0 if first else a0 - XF / 2; s1 = min(a1, UNTIL) if last else a1 + XF / 2
        c.append({"file": mf, "t": round(s0, 3), "from": round(MF + s0 - M0, 3), "dur": round(s1 - s0, 3), "vol": v + MUSIC_TRIM,
                  "fade_in": 0.05 if first else XF, "fade_out": 0.04 if last else XF, "bus": "music"})
    c += [{"file": f, "t": round(t, 3), "vol": v, "bus": "sfx"} for t, f, v in SFX if t < UNTIL]
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True); json.dump(c, open(os.path.join(out, "cues.json"), "w"), indent=1); return out

def cap(f):   # 14 §5 step 5: grain overshoots IG's 25 Mbps → x264 CRF 16, maxrate 20M, BT.709, audio copied
    t = f + ".cap.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", f, "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "16", "-maxrate", "20M", "-bufsize", "40M",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-c:a", "copy", "-movflags", "+faststart", t])
    os.replace(t, f)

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
    subprocess.run([sys.executable, os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", HERE, "--duration", str(UNTIL), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.move(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    cj = json.load(open(os.path.join(out, "cues.json")))   # the sonic logo is a designed hard end: exempt from the balancer's trims
    for c in cj:
        if c["file"].endswith("logo-a-clink.wav"): c["vol"] = -7   # -4 put the SFX bus 8 LU under the voice (A1 needs 10)
    json.dump(cj, open(os.path.join(out, "cues.json"), "w"), indent=1)
    run([sys.executable, os.environ.get("ELX_MIX", os.path.join(SK, "mix.py")), out, "--root", HERE, "--tp", "-2.0", "--under", "11"])   # owner 2026-11-29: music ~12.5-13 dB under the voice (ride caps vs the quiet 25th pct, so 11 lands ~13 at p95), louder in gaps   # AAC adds ~0.6 dB over the limiter (S2)
    cap(os.path.join(out, "final.mp4"))
    subprocess.run([sys.executable, os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
