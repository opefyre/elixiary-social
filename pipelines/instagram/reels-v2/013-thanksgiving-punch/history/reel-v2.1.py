#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render]: build 013 thanksgiving-punch (Cut-paper diorama; engine from 012) in
HyperFrames. A cut-paper Thanksgiving table (img/pl, free web UI); cut-paper props (bowl, limes, syrup, rum, jug, measuring
cup) as free cut-outs (img/el); one approved Kling clip of the pour over the ice block (clips/). In code (type is allowed): Archivo
800 cream paper tabs with real shadow, the caption rail. Engine and timeline INLINE.
Audio: Emma (Kokoro bf_emma) + music t2 + paper/bar foley → out/cues.json → audio_balance --fix → mix.py → gates."""
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
ALIAS = {"campari": {"kampari", "compari"}, "whiskey": {"whisky"}, "whisky": {"whiskey"}, "spritz": {"spritzer"}, "toddy": {"totti", "toddie"}, "elixiary": {"elixiry", "elixir"}, "barbados": {"barbadas"}}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper spells some names differently between runs
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LOGO_T = round(B["s07"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + LOGO_AUDIBLE + 0.25, 2)   # the CTA (in on "cubes") holds ~2.8 s
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
COUNTER = 1380                                   # front edge of the paper table top in table.png (1080×1920) — tuned on snapshots
SOUR, SWEET, STRONG, WEAK = w("s02", "sour"), w("s02", "sweet"), w("s02", "strong"), w("s02", "weak")
CUP = w("s04", "cup"); STAMPS = [w("s04", "size"), w("s04", "fifteen"), w("s04", "each"), w("s04", "cup")]; LIMES = w("s05", "limes"); SYR = w("s05", "sugar"); BOT = w("s05", "bottle"); TEN = w("s06", "ten")
def hd(lid, rows, t0, t1, x=90, y=240, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "pop"}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0): return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": x, "y": y, "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
XS = [200, 410, 625, 820]                        # four ingredient columns
ING = [("limes", 270), ("syrup", 170), ("rum", 180), ("jug", 220)]
TABY = 560                                       # the 1·2·3·4 tab row

LAYERS = [
  {"id": "p1", "kind": "plate", "src": P + "table.png", "t0": 0, "t1": C("s06"), "in": "none", "dy": -180},   # table raised: captions sit on its front edge
  # s01 hook: the punch bowl on the Thanksgiving table; the order on paper tabs
  ob("bw", "bowl", 0, w("s03", "lime") - 0.1, 540, 620, by=COUNTER, **{"in": "settle", "out": "drop"}),   # stays through "In Barbados"
  *[tg(f"n{i}", str(i + 1), 0, t - 0.04, XS[i], TABY + (i % 2) * 110, "", 72, (-1) ** i * 3) for i, t in enumerate((SOUR, SWEET, STRONG, WEAK))],   # frame 0: four blank number tabs (the method, still hidden)
  hd("h1", [("NEVER MAKE RUM PUNCH", "", 64, -1.5), ("UNLESS YOU USE THIS METHOD", "hot", 50, 1)], 0, C("s02")),
  cam("cam1", 0, C("s02"), ["p1", "bw"], [(0.3, 2.2, 1.08, 540, 1100)]),
  # s02 the method: four tabs flip up, one per phrase
  *[tg(f"r{i}", t, tt - 0.04, C("s04"), XS[i], TABY + (i % 2) * 110, "hot" if i == 2 else "", 48, (-1) ** i * 3) for i, (t, tt) in enumerate([("1 SOUR", SOUR), ("2 SWEET", SWEET), ("3 STRONG", STRONG), ("4 WEAK", WEAK)])],
  hd("h2", [("THE METHOD", "hot", 84, -1.5)], C("s02"), C("s03")),
  cam("cam2", C("s02"), C("s03"), ["p1", "bw"], [(t - 0.05, 0.2, 1.0 + 0.05 * (i + 1), 540, 1150) for i, t in enumerate((SOUR, SWEET, STRONG, WEAK))] + [(B["s02"][1] + 0.05, 0.3, 1.0, 540, 960)]),   # a step closer on each part
  # s03 decode: the four ingredients slide in under their tabs; BARBADOS
  *[ob(f"i{i}", n, w("s03", k) - 0.1 if k else C("s03"), C("s05"), XS[i], wd, by=COUNTER, **{"in": "drop"}) for i, ((n, wd), k) in enumerate(zip(ING, ["lime", "sugar", "rum", "water"]))],
  cam("cam3", C("s03"), C("s04"), ["p1"] + [f"i{i}" for i in range(4)], [(w("s03", k) - 0.06, 0.35, 1.28, XS[i], COUNTER - 120) for i, k in enumerate(["lime", "sugar", "rum", "water"])] + [(B["s03"][1] + 0.05, 0.4, 1.0, 540, 960)]),   # the camera visits each ingredient as it is named
  tg("t3", "BARBADOS", w("s03", "barbados") - 0.04, C("s04"), 540, 410, "", 60, -2),
  # s04 BUT: any size → a CUP each (peak 1: the stamps)
  ob("mc", "cup", STAMPS[0] - 0.12, LIMES - 0.15, 540, 270, by=COUNTER + 70, **{"in": "slap"}),   # seated on the table, in front
  *[tg(f"c{i}", f"{i + 1} CUP" + ("S" if i else ""), STAMPS[i] - 0.03, LIMES - 0.15, XS[i], 800, "hot", 44, (-1) ** i * 2) for i in range(4)],   # one stamp per part
  tg("t4a", "15 GUESTS", w("s04", "fifteen") - 0.04, LIMES - 0.15, 540, 300, "hot", 64, -2),
  tg("t4", "1 CUP = 240 ML", w("s04", "each") - 0.04, LIMES - 0.15, 540, 430, "", 48, 1),
  cam("cam4", C("s04"), C("s05"), ["p1"] + [f"i{i}" for i in range(4)], [(w("s04", "size") - 0.1, 0.5, 1.1, 540, 1150), (w("s04", "fifteen") - 0.08, 0.3, 1.2, 540, COUNTER - 100), (CUP - 0.05, 0.12, 1.0, 540, 960), (CUP + 0.1, 0.4, 1.0, 540, 960)]),
  # s05 THEREFORE: the shopping list — limes, syrup, ONE BOTTLE
  ob("l5", "limes", LIMES - 0.15, C("s06"), 300, 380, by=COUNTER, **{"in": "cut"}),
  tg("t5a", "≈ 8 LIMES", LIMES - 0.04, C("s06"), 270, 860, "hot", 58, -3),
  ob("s5", "syrup", SYR - 0.15, C("s06"), 560, 220, by=COUNTER, **{"in": "drop"}),
  tg("t5b", "2 CUPS", SYR + 0.1, C("s06"), 560, 1000, "", 50, 2),
  ob("b5", "rum", BOT - 0.2, C("s06"), 800, 230, by=COUNTER, **{"in": "drop"}),
  tg("t5c", "3 CUPS ≈ 1 BOTTLE", BOT - 0.02, C("s06"), 700, 650, "hot", 44, -2),
  hd("h5", [("SHOPPING LIST", "", 72, -1.5)], LIMES - 0.15, C("s06")),
  cam("cam5", C("s05"), C("s06"), ["p1", "l5", "s5", "b5"], [(LIMES - 0.1, 0.35, 1.22, 280, COUNTER - 150), (SYR - 0.1, 0.35, 1.18, 560, COUNTER - 200), (BOT - 0.1, 0.35, 1.18, 820, COUNTER - 250), (B["s05"][1], 0.3, 1.0, 540, 960)]),   # the list, item by item
  # s06 reveal + s07 button: the Kling pour over the ice block (full frame)
  {"id": "k1", "kind": "clip", "src": "clips/pour.mp4", "t0": C("s06"), "t1": END, "rate": 1.0},
  cam("cam6", C("s06"), END, ["k1"], [(TEN - 0.06, 0.16, 1.14, 540, 1350), (w("s06", "nearly") - 0.1, 0.9, 1.04, 540, 1200),   # beats on the slow pour
       (w("s07", "block") - 0.08, 0.18, 1.22, 560, 1250), (w("s07", "cubes") - 0.05, 0.5, 1.08, 600, 1100), (w("s07", "down") + 0.1, 0.9, 1.0, 540, 960)]),
  hd("h6", [("10 CUPS", "hot", 120, -1.5)], TEN - 0.05, w("s07", "block") - 0.04),
  tg("t6", "≈ 2 DRINKS EACH FOR 15", w("s06", "nearly") - 0.04, w("s07", "block") - 0.04, 470, 450, "", 54, 1),   # the second fact lands on "nearly"
  tg("t7a", "1 BIG BLOCK ✓", w("s07", "block") - 0.04, w("s07", "cubes") + 0.9, 330, 860, "hot", 54, -3),
  tg("t7b", "CUBES ✕", w("s07", "cubes") - 0.04, w("s07", "cubes") + 0.9, 760, 860, "", 54, 3),
  hd("h7", [("SEND THIS TO", "", 60, -1.5), ("WHOEVER IS HOSTING", "hot", 60, 1)], w("s07", "cubes") + 0.85, END, y=240),   # the CTA replaces the block/cubes tabs and holds ~2.3 s alone
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": LOGO_T, "t1": END, "cx": 540, "cy": 1300, "wd": 150}   # pops with its clink, after the captions
]

SFX = [
  (0.04, f"{FK}/elx-paper-slap.wav", -14),                                # hook: the bowl lands
  *[(t - 0.04, f"{FK}/elx-page-flip.wav" if i % 2 else f"{FK}/elx-paper-tap.wav", -18) for i, t in enumerate((SOUR, SWEET, STRONG, WEAK))],
  (w("s03", "lime") - 0.1, f"{FK}/elx-paper-unfold.wav", -22),
  (STAMPS[0] - 0.04, f"{FK}/elx-rubber-stamp.wav", -10), (STAMPS[1] - 0.04, f"{FK}/cup-drop.wav", -12),
  (STAMPS[2] - 0.04, f"{FK}/elx-cup-saucer.wav", -12), (B["s04"][1] + 0.02, f"{FK}/elx-rubber-stamp.wav", -2), (B["s04"][1] + 0.0, f"{FK}/elx-paper-avalanche.wav", -6),   # accent (peak 1): the big stamp lands in the gap after "cup." (A2 keeps effects 6 LU under the voice while it speaks)
  (LIMES - 0.08, f"{FK}/elx-lime-avalanche.wav", -19),
  (BOT - 0.05, f"{FK}/elx-bottle-set.wav", -14),
  (TEN - 0.1, f"{FK}/elx-pour-splash.wav", -6),                           # HERO (peak 2): the pour over the block
  (w("s06", "nearly") - 0.05, f"{FK}/elx-paper-slap.wav", -16),
  (w("s07", "block") - 0.05, f"{FK}/elx-ice-block-knock.wav", -12),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -10),
]
M0 = round(B["s01"][1] + 0.12, 3)
MF = round(20.61 - (TEN - M0), 3)                # t2's strong hit (20.61 s) lands on "ten"
MUSIC = [(M0, C("s03"), -18), (C("s03"), C("s04"), -17), (C("s04"), STAMPS[0] - 0.22, -17), (STAMPS[0] - 0.22, STAMPS[0] - 0.02, -23),   # a breath before the stamps
         (STAMPS[0] - 0.02, B["s04"][1] - 0.15, -16), (B["s04"][1] - 0.15, B["s04"][1] - 0.01, -24), (B["s04"][1] - 0.01, B["s04"][1] + 0.35, -4), (B["s04"][1] + 0.35, C("s06"), -17),   # duck → LIFT on the big stamp (peak 1)
         (C("s06"), TEN - 0.06, -25), (TEN - 0.06, C("s07") + 0.4, -5), (C("s07") + 0.4, B["s07"][1] + 0.05, -15)]
XF = 0.08

# ---- kinetic captions: paper-tab rail. Verbatim script text on the word stamps; phrase chunks (≤ 22 chars) as rows of small
# cream paper tabs; the phrase shows faded to read ahead, each word lands on its onset, the stressed word is a red tab.
# Hidden where display type shows the same words (13 §6).
CAP_Y, CAP_MAX = 1400, 22
RAIL_HIDE = {"s01", "s02"}   # the hook and the method show on tabs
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
.lay{position:absolute;inset:0;visibility:hidden}.clip{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}.lay.top{z-index:5}.lay.obj{z-index:3}.lay.pl{z-index:1}
.pw{position:absolute;inset:0;overflow:hidden}.pb{position:absolute;left:0;width:1080px;height:1920px}
.pf{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:blur(30px) brightness(.9);transform:scale(1.2)}
.ow{position:absolute}.sh{position:absolute;left:12%;right:-8%;bottom:-2.5%;height:7%;background:radial-gradient(ellipse at 55% 50%,rgba(43,25,12,.42),rgba(43,25,12,0) 70%)}.ob{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(3px 4px 2px rgba(43,25,12,.45)) drop-shadow(16px 24px 22px rgba(43,25,12,.30))}
.tb{display:inline-block;font:800 46px/1 Archivo,sans-serif;letter-spacing:-.01em;color:#2A1C12;background:#F6EBD9;padding:12px 24px 14px;border-radius:3px;white-space:nowrap;
 box-shadow:0 5px 0 rgba(26,18,12,.35),0 14px 22px rgba(26,18,12,.35)}
.tb.hot{background:#B5462A;color:#F6EBD9}
.hd{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:10px;perspective:900px}
.hd .tb{padding:10px 30px 18px;letter-spacing:-.03em;transform-origin:50% 0}
.tg{position:absolute;transform:translate(-50%,-50%)}
.ml{position:absolute;display:flex;flex-direction:column;perspective:900px}
.ml .rw{display:flex;align-items:center;gap:16px;transform-origin:0 0}
.ml .nm{display:inline-flex;align-items:center;justify-content:center;width:84px;height:84px;font:800 52px/1 Archivo,sans-serif;background:#B8322A;color:#F5ECDD;border-radius:3px;box-shadow:8px 14px 18px rgba(30,15,5,.38)}
.ml .tb{font-size:56px}
.scr{position:absolute;overflow:hidden;border-radius:26px;background:#fff}.scr img{position:absolute;left:0;top:0;width:100%;opacity:0}
.logo{position:absolute}.lbl{position:absolute;display:flex;align-items:center;justify-content:center;text-align:center;font:800 46px/1.0 Archivo,sans-serif;color:#7a2a12;transform:rotate(-1deg)}
.cap{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}
.cap .rb{display:flex;flex-wrap:nowrap;gap:0 10px}
.cap .cw{font-size:58px;opacity:0}
#grain{position:absolute;inset:-50%;opacity:.08;mix-blend-mode:overlay;background:url(assets/grain.png);pointer-events:none;z-index:7}
#vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 58%,rgba(43,25,12,.28));pointer-events:none;z-index:4}"""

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
        if k == "clip":
            t1 = min(l["t1"], UNTIL)
            parts.append(f'<video id="{l["id"]}" class="clip" src="assets/{os.path.basename(l["src"])}" data-start="{l["t0"]:.3f}" data-duration="{t1 - l["t0"]:.3f}" muted playsinline></video>'); continue
        if k == "plate":
            src = f'assets/{os.path.basename(l["src"])}'
            parts.append(f'<div class="lay pl" id="{l["id"]}"><div class="pw"><img class="pf" src="{src}"><img class="pb" src="{src}" style="top:{l.get("dy", 0)}px"></div></div>')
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
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px"></div>')
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids")} for l in LAYERS if l["t0"] < UNTIL])
    nframes = len([f for f in os.listdir(os.path.join(HERE, "img/app")) if f.startswith("hero_")]) if os.path.isdir(os.path.join(HERE, "img/app")) else 0
    js = """
const tl = gsap.timeline({paused: true}); const CFG = %s; const END = %s; const CAPS = %s; const NF = %s;
for (const l of CFG) {
  if (l.kind === 'clip') continue;   // the engine plays <video class="clip"> by data-start/duration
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
    if (l.t0 === 0) ls.forEach(x => tl.fromTo(x, {scale: 1.06}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0));   // the hook reads on frame 0
    else ls.forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0); tl.fromTo(x, {opacity: 0, rotationX: -85}, {opacity: 1, rotationX: 0, duration: 0.34, ease: 'back.out(1.8)', immediateRender: false}, l.t0 + i * (l.stagger || 0)); });   // tab flips up
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'tab') {
    tl.fromTo(el.querySelector('.tb'), {opacity: 0, scale: 0.5}, {opacity: 1, scale: 1, duration: 0.26, ease: 'back.out(2.4)', immediateRender: false}, l.t0);
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'list') {
    el.querySelectorAll('.rw').forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0);
      tl.fromTo(x, {opacity: 0, rotationX: -85}, {opacity: 1, rotationX: 0, duration: 0.3, ease: 'back.out(1.8)', immediateRender: false}, l.t0 + i * l.stagger); });
  }
  if (l.kind === 'cam') { const els = l.ids.map(i => document.getElementById(i)).filter(Boolean);   // zoom s about (px, py): scale from the centre + the matching shift
    l.moves.forEach(([t, d, s, px, py]) => tl.to(els, {scale: s, x: (1 - s) * (px - 540), y: (1 - s) * (py - 960), transformOrigin: '50%% 50%%', duration: d, ease: 'power2.inOut'}, t)); }
  if (l.kind === 'label') tl.fromTo(el.firstElementChild, {opacity: 0, scale: 1.3}, {opacity: 1, scale: 1, duration: 0.25, ease: 'back.out(2)', immediateRender: false}, l.t0);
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
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>013 thanksgiving punch</title>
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
    VOGAIN = {}
    c = [{"file": os.path.join(HERE, x["file"]), "t": x["t"], "vol": VOGAIN.get(x["id"], 0), "bus": "vo"} for x in TL["lines"] if x["t"] < UNTIL]
    mf = os.path.join(IG, "music/t2-recipes-soft.mp3")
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
