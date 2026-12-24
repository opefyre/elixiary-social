#!/usr/bin/env python3
"""reel.py [--until S] [--snap t1,t2] [--no-render] [--remix]: build 263-wrong-ingredient-41 (quiz; cutpaper look).
Engine: 074's quiz engine (round 4 = the hard one, number five unanswered). Audio: Barnaby Finch (Kokoro, local, free) + music + bar foley, mix.py, gates."""
LOOKS = {'eng': {'font_file': 'PlayfairDisplay-800.woff2', 'font_w': '800', 'tab_font': '800 50px/1 F,serif', 'ink': '#2A2420', 'tab_bg': '#F6EEDB', 'radius': '2px', 'tab_extra': 'border:2px solid #7C6A55;box-shadow:0 10px 18px rgba(42,36,32,.25)', 'hot_bg': '#9E1F1A', 'hot_ink': '#F6EEDB', 'red_bg': '#2A2420', 'red_ink': '#F6EEDB', 'ok_line': '#9E1F1A', 'ring': '#9E1F1A', 'ring_font': '800 150px/1 F,serif', 'cap_font': '800 60px/1.15 F,serif', 'cap_hot': '#9E1F1A', 'bg': '#EFE6D0', 'wash': 'radial-gradient(90% 60% at 50% 55%,rgba(255,250,235,.10) 0%,rgba(90,70,45,.16) 100%)', 'obj_filter': 'drop-shadow(0 14px 12px rgba(60,45,30,.3))', 'grain': '.06', 'vig': 'radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(60,45,30,.3))', 'warm': '#FFE8C0', 'dark': '#2A2420', 'plate_filter': 'none', 'tint_op': '.5', 'cw': 0.62, 'spot': '#C9A46A'}, 'neon': {'font_file': 'PlusJakartaSans-latin.woff2', 'font_w': '200 800', 'tab_font': '700 50px/1 F,sans-serif', 'ink': '#FFF3EE', 'tab_bg': 'rgba(22,18,27,.78)', 'radius': '14px', 'tab_extra': 'border:3px solid #FF3B7A;box-shadow:0 0 18px rgba(255,59,122,.7),inset 0 0 14px rgba(255,59,122,.45);text-shadow:0 0 10px rgba(255,90,140,.9)', 'hot_bg': 'rgba(22,18,27,.78)', 'hot_ink': '#FFB547', 'red_bg': '#FF3B3B', 'red_ink': '#FFF3EE', 'ok_line': '#FFB547', 'ring': '#FFB547', 'ring_font': '700 150px/1 F,sans-serif', 'cap_font': '700 60px/1.15 F,sans-serif', 'cap_hot': '#FFB547', 'bg': '#16121B', 'wash': 'radial-gradient(90% 60% at 50% 55%,rgba(255,90,140,.06) 0%,rgba(10,6,14,.25) 100%)', 'obj_filter': 'drop-shadow(0 0 22px rgba(255,120,160,.35))', 'grain': '.03', 'vig': 'radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(5,3,8,.4))', 'warm': '#FF3B7A', 'dark': '#050308', 'plate_filter': 'none', 'tint_op': '.5', 'cw': 0.62, 'spot': '#FF3B7A'}, 'flat': {'font_file': 'PlusJakartaSans-latin.woff2', 'font_w': '200 800', 'tab_font': '800 50px/1 F,sans-serif', 'ink': '#1E273A', 'tab_bg': '#FBF1E3', 'radius': '10px', 'tab_extra': 'box-shadow:0 8px 0 rgba(30,39,58,.9)', 'hot_bg': '#F79A3E', 'hot_ink': '#1E273A', 'red_bg': '#D7372B', 'red_ink': '#FBF1E3', 'ok_line': '#F79A3E', 'ring': '#F79A3E', 'ring_font': '800 150px/1 F,sans-serif', 'cap_font': '800 60px/1.15 F,sans-serif', 'cap_hot': '#D7372B', 'bg': '#FBF1E3', 'wash': 'radial-gradient(90% 60% at 50% 55%,rgba(255,255,255,.06) 0%,rgba(30,39,58,.10) 100%)', 'obj_filter': 'drop-shadow(0 16px 0 rgba(30,39,58,.18))', 'grain': '.05', 'vig': 'radial-gradient(120% 90% at 50% 45%,transparent 65%,rgba(30,39,58,.2))', 'warm': '#FFE2B8', 'dark': '#1E273A', 'plate_filter': 'none', 'tint_op': '.5', 'cw': 0.6, 'spot': '#F79A3E'}, 'paper': {'font_file': 'BricolageGrotesque.woff2', 'font_w': '200 800', 'tab_font': '800 46px/1 F,sans-serif', 'ink': '#2a211c', 'tab_bg': 'linear-gradient(180deg,#fff7ec,#efe0c6)', 'radius': '4px', 'tab_extra': 'box-shadow:0 2px 0 #d6c3a1,0 12px 20px rgba(30,16,8,.4);font-stretch:85%', 'hot_bg': 'linear-gradient(180deg,#f7d36b,#e8b93f)', 'hot_ink': '#2a211c', 'red_bg': 'linear-gradient(180deg,#f06a4f,#d9503a)', 'red_ink': '#fff7ec', 'ok_line': '#e8b93f', 'ring': '#e8b93f', 'ring_font': '800 150px/1 F,sans-serif', 'cap_font': '800 64px/1.15 F,sans-serif', 'cap_hot': '#d9503a', 'bg': '#5a3a2a', 'wash': 'radial-gradient(90% 60% at 50% 55%,rgba(255,240,220,.10) 0%,rgba(40,20,10,.45) 100%)', 'obj_filter': 'drop-shadow(0 22px 18px rgba(30,16,8,.5))', 'grain': '.05', 'vig': 'radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(30,14,6,.35))', 'warm': '#FFD9A8', 'dark': '#1F120A', 'plate_filter': 'contrast(2.0) saturate(.7) brightness(.85)', 'tint_op': '.7', 'cw': 0.62, 'tint': '#C8743A', 'spot': '#E8B93F'}, 'cutpaper': {'font_file': 'Archivo.woff2', 'font_w': '100 900', 'tab_font': '800 48px/1 F,sans-serif', 'ink': '#6B1E1A', 'tab_bg': '#F4E9D8', 'radius': '3px', 'tab_extra': 'box-shadow:0 3px 0 #d8c7a8,0 14px 18px rgba(60,30,20,.35)', 'hot_bg': '#B23A2A', 'hot_ink': '#F4E9D8', 'red_bg': '#6B7A3A', 'red_ink': '#F4E9D8', 'ok_line': '#C77A3A', 'ring': '#C77A3A', 'ring_font': '800 150px/1 F,sans-serif', 'cap_font': '800 60px/1.15 F,sans-serif', 'cap_hot': '#B23A2A', 'bg': '#E9DCC3', 'wash': 'radial-gradient(90% 60% at 50% 55%,rgba(255,245,225,.08) 0%,rgba(90,50,30,.18) 100%)', 'obj_filter': 'drop-shadow(0 16px 12px rgba(60,30,20,.35))', 'grain': '.05', 'vig': 'radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(60,30,20,.3))', 'warm': '#FFD9A8', 'dark': '#3a2418', 'plate_filter': 'none', 'tint_op': '.5', 'cw': 0.6, 'spot': '#C77A3A'}}

TITLE = "263 wrong ingredient 41"; SFX_CUT = 6; HOOK_PULSE = 1.7; HOOK_COL = "dark"; CTA_SZ = 52
LOOK = dict(LOOKS["cutpaper"]); MUSIC_FILE = "t1-explainer-warm.mp3"; PLATE_CROP = None; BAR = 1364; CAPY = 1365; MID_FROM = 0.02
ALIAS = {"piña": {"pina"}, "prosecco": {"persecco"}, "whiskey": {"whisky"}, "cachaca": {"kachasa"}, "cachaça": {"kachasa"}, "espresso": {"expresso"}, "cachaça": {"kshasa", "cachaca", "kocasa", "kachasa", "cachasa"}, "negroni": {"nagroni"}, "coupe": {"coop", "coup"}, "curaçao": {"curacao", "curasao"}, "liqueur": {"liquor", "liquer"}, "campari": {"kampari"}, "calvados": {"calvadose"}, "kashasa": {"cashasa"}, "pisco": {"pesco"}, "orgeat": {"orzhat", "orgiat", "orgiote"}, "caipirinha": {"kaipirinha", "caipirina"}, "grasshopper": {"grass"}, "menthe": {"mint", "mente", "month"}, "cacao": {"cocoa", "kakao"}, "tai": {"thai", "tie"}, "violette": {"violet"}}
ALIAS["campari"] = ALIAS.get("campari", set()) | {"campary"}; ALIAS["negroni"] = ALIAS.get("negroni", set()) | {"negroni's", "negronis"}; ALIAS["aperol"] = ALIAS.get("aperol", set()) | {"perol", "arperol", "april"}
HOOK = [('ONLY BARTENDERS', '', 56, -1), ('SPOT THE WRONG', 'hot', 80, 1), ('INGREDIENT', '', 76, -1)]
ROW = [(150, 'bloody', 170), (345, 'spritz', 170), (540, 'wsour', 170), (735, 'colada', 170), (930, 'mule', 170)]
FIVE = dict(src="mule", wd=440, hits=[("VODKA", ("vodka",), 0), ("GINGER BEER", ("ginger",), 1), ("CHOCOLATE?", ("chocolate",), 2)])
ROUNDS = [
  dict(src="bloody", wd=440, name="CHOCOLATE", hits=[("VODKA", ("vodka",)), ("TOMATO", ("tomato",)), ("CHOCOLATE?", ("chocolate",))]),
  dict(src="spritz", wd=440, name="COFFEE", hits=[("APEROL", ("aperol",)), ("PROSECCO", ("prosecco",)), ("COFFEE?", ("coffee",))]),
  dict(src="wsour", wd=440, name="KETCHUP", hits=[("WHISKEY", ("whiskey",)), ("LEMON", ("lemon",)), ("KETCHUP?", ("ketchup",))]),
  dict(src="colada", wd=440, name="MILK", hits=[("RUM", ("rum",)), ("COCONUT", ("coconut",)), ("MILK?", ("milk",))], after=("COCONUT CREAM", ("coconut",))),
]
SFXK = {"open": "elx-paper-slap.wav", "enter": "elx-glass-clink.wav"}

# ---------------- quiz engine (056 name-cocktails-3, generalised for 059-063; 064-068: round 4 is simply the hard one, no trap, no decoy, owner 2026-12-14) ----------------
import json, os, re, shutil, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); IG = os.path.abspath(os.path.join(HERE, "..", ".."))
SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
SH = os.path.join(HERE, "..", "001-negroni", "samples", "shared")
FK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/pipelines/instagram/skits/assets/sfx")
TL = json.load(open(os.path.join(HERE, "vo/timeline.json")))
B = {c["id"]: c["speech"] for c in TL["lines"]}
def w(lid, word, n=1, end=False):
    s, e = B[lid]
    alts = {word} | ALIAS.get(word, set())   # whisper spells some names differently between runs
    ws = [x for x in TL["words"] if s - 0.25 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    if len(ws) < n:   # whisper sometimes stamps a line's first word a little before the cut point
        ws = [x for x in TL["words"] if s - 0.6 <= x["s"] < e + 0.05 and re.sub(r"[^\w']", "", x["w"]).lower() in alts]
    if len(ws) < n: sys.exit(f"word not found: {lid} {word} in {[x['w'] for x in TL['words'] if s - 0.25 <= x['s'] < e + 0.05]}")
    return ws[n - 1]["e" if end else "s"]
def size(p):   # PNG width, height from the IHDR chunk
    with open(os.path.join(HERE, p), "rb") as f: f.read(16); return struct.unpack(">II", f.read(8))

LOGO_T = round(B["s11"][1] + 0.25, 3); LOGO_AUDIBLE = 0.79
END = round(LOGO_T + 1.75, 2)   # review: the end card holds >= 1 s
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else END
C = lambda lid: round(B[lid][0] - 0.12, 3)
E, P = "img/el/", "img/pl/"
SAFE = (125, 955, 265, 1435)   # owner 2026-12-07: every text block inside x 100-980, y 250-1450 (Instagram clips the edges); 10 px spare
def hd(lid, rows, t0, t1, x=100, y=240, stagger=0.12, **k):
    return dict({"id": lid, "kind": "head", "t0": t0, "t1": t1, "x": x, "y": y, "rows": rows, "stagger": stagger}, **k)
def ob(i, src, t0, t1, cx, wd, by=None, cy=None, **k):
    d = {"id": i, "kind": "obj", "src": E + src + ".png", "t0": t0, "t1": t1, "cx": cx, "wd": wd, "in": "pop", "noshadow": True}
    d.update({"by": by} if by is not None else {"cy": cy}); d.update(k); return d
def tg(i, text, t0, t1, x, y, cls="", size=56, rot=0):
    wd = len(text) * LOOK["cw"] * size * 1.06 + 64; ht = size * 1.15 + 40   # the tab's box, with room for its tilt and pop
    if wd > SAFE[1] - SAFE[0]: size = round(size * (SAFE[1] - SAFE[0]) / wd); wd = SAFE[1] - SAFE[0]
    x = min(max(x, SAFE[0] + wd / 2), SAFE[1] - wd / 2); y = min(max(y, SAFE[2] + ht / 2), SAFE[3] - ht / 2)
    return {"id": i, "kind": "tab", "t0": t0, "t1": t1, "text": text, "x": round(x), "y": round(y), "cls": cls, "size": size, "rot": rot}
def cam(i, t0, t1, ids, moves): return {"id": i, "kind": "cam", "t0": t0, "t1": t1, "ids": ids, "moves": [(t0, 0.05, 1.0, 540, 960)] + moves}
RING_X, RING_Y = globals().get("RING", (235, 650))   # left of the serve: never over the glass
PILLS = [(250, 470, -3), (820, 470, 3), (800, 570, -2), (800, 668, 2)]   # above the glass, never on it
def rnd(n, r):
    """one round: the serve (or the garnish) rises with its number, clue pills land on their words, a 3-2-1 in the pause, the name stamps on."""
    clue, ans = f"s{2 * n:02d}", f"s{2 * n + 1:02d}"; big = n == 4
    t0, t1 = C(clue), C(f"s{2 * n + 2:02d}")
    at = w(ans, *r["at"]) if r.get("at") else B[ans][0]
    gap0, gap1 = round(B[clue][1] + 0.02, 3), round(B[ans][0] - 0.04, 3)
    cx = r.get("cx", 540); hits = [(txt, w(clue, *ref)) for txt, ref in r["hits"]] or [(None, round(B[clue][0] + 0.3, 3))]   # no clue words (065): the picture is the clue
    if r["hits"] and not r.get("float"): sw, sh = size(E + r["src"] + ".png"); r["wd"] = min(r["wd"], round(530 * sw / sh))   # the clue pills stay clear above the glass
    swap = r.get("swap")   # 060: the garnish alone is the clue; the drink rises in its place on the answer
    first = ob(f"r{n}", r["src"], t0, (round(at - 0.02, 3) if swap else t1), cx, r["wd"], **({"cy": r.get("cy", 900)} if r.get("float") else {"by": BAR}), **{"in": "rise", "kicks": [] if swap else [(B[ans][0] + 0.02, 1.06, "50% 100%")]})
    L = [first, tg(f"n{n}", f"#{n}", t0 + 0.05, at + 0.02 if n < 4 else round(w(clue, "hard") - 0.02, 3), 540, 250, "hot" if n < 4 else "red", 96, -3)]
    if swap: L.append(ob(f"s{n}", swap[0], round(at - 0.04, 3), t1, cx, swap[1], by=BAR, **{"in": "pop", "kicks": [(at + 0.02, 1.06, "50% 100%")]}))
    L += [tg(f"c{n}{k}", txt, t - 0.04, round(at - 0.02, 3), *PILLS[r.get("slots", range(9))[k]][:2], "", 50, PILLS[r.get("slots", range(9))[k]][2]) for k, (txt, t) in enumerate(hits) if txt]
    L += [{"id": f"k{n}", "kind": "ring", "t0": round(gap0 + 0.08, 3), "t1": round(gap1, 3)}]
    L += [dict(tg(f"a{n}", r["name"] + " ✓", at + 0.02, round(t1 - (0.35 if n == 4 else 0), 3), 540, 370 if big else 335, "hot" if big else "ok", r.get("sz", 120) if big else 76, -2), punch=big)]
    if big:   # the hard one: a slightly darker room until the first clue lands
        L += [tg("hd4", "THE HARD ONE", w(clue, "hard") - 0.04, at + 0.02, 540, 365, "red", 62, 2),
              {"id": "dm4", "kind": "dim", "t0": C(clue), "t1": round(hits[0][1] - 0.04, 3), "color": LOOK["dark"], "op": globals().get("DIM4", 0.35), "fi": 0.4, "fo": 0.05}]
        if r.get("after"): L.append(tg("gfs", r["after"][0], round(w(ans, *r["after"][1]) - 0.04, 3), C("s10"), 540, 520, "", 62, 2))
        if r.get("after"): L.append({"id": "wm5", "kind": "dim", "t0": round(w(ans, *r["after"][1]) - 0.04, 3), "t1": round(C("s10") - 0.05, 3), "color": LOOK.get("spot", LOOK["warm"]), "op": 0.55, "fi": 0.12, "fo": 0.12})   # the second fact gets its own wall colour
    wm1 = round(hits[1][1] - 0.04, 3) if len(hits) > 1 else gap0   # the wall takes the look's spot colour on the first clue and drops it on the second (a full-frame change per clue)
    L += [{"id": f"wm{n}", "kind": "dim", "t0": round(hits[0][1] - 0.04, 3), "t1": wm1, "color": LOOK.get("spot", LOOK["warm"]), "op": 0.55, "fi": 0.12, "fo": 0.12},
          {"id": f"dk{n}", "kind": "dim", "t0": gap0, "t1": round(B[ans][0] + 0.02, 3), "color": LOOK["dark"], "op": 0.5, "fi": 0.1, "fo": 0.05},
          *[{"id": f"tk{n}{k}", "kind": "dim", "t0": round(gap0 + k * (gap1 - gap0) / 3, 3), "t1": round(gap0 + k * (gap1 - gap0) / 3 + 0.3, 3), "color": LOOK["warm"], "op": 0.3, "fi": 0.03, "fo": 0.2} for k in range(3)]]   # the wall pulses on each clock tick
    ids = ["p1", f"r{n}", f"s{n}"]   # the camera moves the whole set (plate + serve), so each push is a real full-frame move (change-rate gate)
    mids = [(t - 0.06, 0.35, z, cx + dx, BAR) for (txt, t), (z, dx) in zip(hits[1:], globals().get("SWING", ((1.1, 110), (1.0, -110), (1.1, 60))))]   # each clue swings the set toward it (change-rate gate)
    if len(hits) < 3: mids.append((round((hits[-1][1] + gap0) / 2, 3), 0.3, 1.18, cx - 120, BAR))
    L += [cam(f"cm{n}", t0, t1, ids, [(t0 + 0.4, 0.6, 1.08, cx, BAR)] + mids + [(at - 0.04, 0.25, 1.12, cx, BAR), (B[ans][1] + 0.1, 0.3, 1.04, cx, BAR)])]
    return L

def rnd5():
    r = FIVE; t0 = C("s10"); ask = B["s11"][0]; g0, g1 = round(B["s10"][1] + 0.02, 3), round(B["s11"][0] - 0.04, 3); hits = [(h[0], w("s10", *h[1]), PILLS[h[2] if len(h) > 2 else k]) for k, h in enumerate(r["hits"])]
    if not r.get("float"): sw, sh = size(E + r["src"] + ".png"); r["wd"] = min(r["wd"], round(530 * sw / sh))
    L = [ob("r5", r["src"], t0, END, 540, r["wd"], **({"cy": r.get("cy", 900)} if r.get("float") else {"by": BAR}), **{"in": "rise", "kicks": [(ask + 0.02, 1.06, "50% 100%")]}),
         tg("n5", "#5", t0 + 0.05, round(ask - 0.04, 3), 540, 250, "hot", 96, -3),
         dict(tg("cta", "COMMENT YOUR ANSWER", round(ask - 0.04, 3), END, 540, 355, "hot", globals().get("CTA_SZ", 58), -2), punch=True)]
    L += [tg(f"c5{k}", txt, round(t - 0.04, 3), END, *pl[:2], "", 50, pl[2]) for k, (txt, t, pl) in enumerate(hits)]
    L += [{"id": "k5", "kind": "ring", "t0": round(g0 + 0.08, 3), "t1": g1},
          {"id": "dk5", "kind": "dim", "t0": g0, "t1": round(ask + 0.02, 3), "color": LOOK["dark"], "op": 0.5, "fi": 0.1, "fo": 0.05},
          *[{"id": f"tk5{k}", "kind": "dim", "t0": round(g0 + k * (g1 - g0) / 3, 3), "t1": round(g0 + k * (g1 - g0) / 3 + 0.3, 3), "color": LOOK["warm"], "op": 0.3, "fi": 0.03, "fo": 0.2} for k in range(3)],
          {"id": "wa5", "kind": "dim", "t0": round(ask - 0.04, 3), "t1": END, "color": LOOK.get("spot", LOOK["warm"]), "op": 0.55, "fi": 0.12, "fo": 0.12}]
    h0 = hits[0][1] if hits else B["s10"][0] + 0.3; h1 = hits[1][1] - 0.04 if len(hits) > 1 else g0
    L.append({"id": "wb5", "kind": "dim", "t0": round(h0 - 0.04, 3), "t1": round(h1, 3), "color": LOOK.get("spot", LOOK["warm"]), "op": 0.55, "fi": 0.12, "fo": 0.12})
    sw5 = globals().get("SWING", ((1.1, 110), (1.0, -110), (1.1, 60)))
    L.append(cam("cm5", t0, END, ["p1", "r5"], [(t0 + 0.4, 0.6, 1.08, 540, BAR)] + [(t - 0.06, 0.35, z, 540 + dx, BAR) for (_, t, _p), (z, dx) in zip(hits[1:], sw5)] + [(ask - 0.04, 0.25, 1.14, 540, BAR), (B["s11"][1] + 0.3, 0.8, 1.04, 540, BAR)]))
    return L

LAYERS = [
  {"id": "p1", "kind": "plate", "src": "img/raw/plate.png", "crop": PLATE_CROP or (0, 0, size("img/raw/plate.png")[0]), "tint": LOOK.get("tint"), "t0": 0, "t1": END, "in": "none"},
  *[ob(f"w{i}", s, 0, C("s02"), x, wd, by=globals().get("ROW_BY", BAR), **{"in": "none"}) for i, (x, s, wd) in enumerate(ROW)],
  *[tg(f"q{i}", "?", 0, C("s02"), x, 760, "hot", 80, (-1) ** i * 4) for i, (x, s, wd) in enumerate(ROW)],
  hd("h1", HOOK, 0, C("s02"), x=120, y=305),
  *([{"id": "hp", "kind": "dim", "t0": HOOK_PULSE, "t1": round(HOOK_PULSE + 0.9, 3), "color": LOOK[globals().get("HOOK_COL", "spot")] if globals().get("HOOK_COL", "spot") in LOOK else LOOK["warm"], "op": 0.5, "fi": 0.12, "fo": 0.25}] if globals().get("HOOK_PULSE") else []),
  cam("cam1", 0, C("s02"), [f"w{i}" for i in range(len(ROW))], [(0.1, 3.6, 1.07, 540, BAR)]),
  *[x for n, r in enumerate(ROUNDS, 1) for x in rnd(n, r)],
  *rnd5(),
  {"id": "lg", "kind": "logo", "src": "../../../../elixiary_logo.png", "t0": round(B["s11"][1] - 0.03, 3), "t1": END, "cx": globals().get("LOGO_AT", (215, 690))[0], "cy": globals().get("LOGO_AT", (215, 690))[1], "wd": 150}
]
LAYERS[0]["kicks"] = [(C(f"s{k:02d}") + 0.02, 1.05, "50% 70%") for k in (2, 4, 6, 8, 10, 11)] + [(B[f"s{k:02d}"][0] + 0.02, 1.04, "50% 70%") for k in (3, 5, 7)]   # the set jolts on each round and answer (change-rate gate)

A4 = w("s09", *ROUNDS[3]["at"]) if ROUNDS[3].get("at") else B["s09"][0]
HARD_END = w("s08", "one", end=True)
_MID = 16 if A4 > B["s09"][0] + globals().get("MID_FROM", 0.3) else 0
SFX = [   # repo library only (skits/assets/sfx); each accent at most twice (AU5)
  (0.04, f"{FK}/{SFXK['open']}", -16),
  (0.3, f"{FK}/elx-glass-clink.wav", -22),
  (C("s02") + 0.05, f"{FK}/{SFXK['enter']}", -18),
  (round(B["s02"][1] + 0.02, 3), f"{FK}/elx-countdown-ticktock-a.wav", -12),
  (B["s03"][0], f"{FK}/elx-rubber-stamp.wav", -10),
  (C("s04") + 0.05, f"{FK}/elx-ice-clink.wav", -16),
  (round(B["s04"][1] + 0.02, 3), f"{FK}/elx-countdown-ticktock-b.wav", -12),
  (B["s05"][0], f"{FK}/elx-rubber-stamp.wav", -10),
  (C("s06") + 0.05, f"{FK}/elx-ice-drop-glass.wav", -20),
  (round(B["s06"][1] + 0.02, 3), f"{FK}/elx-countdown-ticktock-a.wav", -12),
  (B["s07"][0], f"{FK}/{SFXK['open']}", -14),
  (round(B["s07"][1] + 0.03, 3), f"{FK}/elx-bar-spoon-stir.wav", -14, round(B["s08"][0] - B["s07"][1] - 0.05, 3)),
  (round(HARD_END + 0.02, 3), f"{FK}/elx-ice-block-knock.wav", globals().get("KNOCK", -7), 0.42),
  (round(B["s08"][1] + 0.08, 3), f"{FK}/elx-countdown-ticktock-b.wav", -16),
  (A4, f"{FK}/plate-down.wav", -4 - _MID), (A4 + 0.01, f"{FK}/elx-bottle-set.wav", -6 - _MID),   # quieter when the stamp lands mid-sentence (gate A2)
  (C("s10") + 0.05, f"{FK}/elx-bar-spoon-stir.wav", -20, 0.7),
  (round(B["s10"][1] + 0.02, 3), f"{FK}/elx-countdown-ticktock-a.wav", -12),
  (B["s11"][0], f"{FK}/elx-pub-bell.wav", globals().get("BELL", -18)),
  (LOGO_T, os.path.join(IG, "brand-sound/logo-a-clink.wav"), globals().get("LOGO_VOL", -6)),
]
SFX = [(t, f, v - (0 if 'logo' in f else globals().get('SFX_CUT', 4)), *r) for (t, f, v, *r) in SFX]   # accents 4 dB down: gate A2 margin
M0 = round(B["s01"][1] + 0.12, 3)
def _mf():   # the strongest music hit that can land on the last answer with the bed still covering the whole reel
    bm = json.load(open(os.path.join(IG, "music", MUSIC_FILE + ".beatmap.json")))
    ok = [h for h in bm["hits"] if h["t"] - (A4 - M0) - M0 >= 0 and h["t"] - A4 + END <= bm["duration"] - 4.0]   # the tracks fade out in their last seconds
    return round(max(ok, key=lambda h: h["strength"])["t"] - (A4 - M0), 3) if ok else round(M0, 3)
MF = _mf()
MUSIC = [(0.0, END, -8)]   # owner 2026-12-07: one steady bed from the first frame (the mixer sets the level; no per-line states)
XF = 0.08

CAP_Y, CAP_MAX = globals().get("CAPY", 1335), 20
RAIL_HIDE = set()   # review: every spoken line is captioned   # the dare is on the headline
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
        stamps = [dict(x) for x in stamps]; n_ = len(stamps)   # whisper sometimes stamps words early, late or out of order: keep them inside the line and in order
        for i_, x in enumerate(stamps): x["s"] = round(min(max(x["s"], s, stamps[i_ - 1]["s"] + 0.1 if i_ else s), e - 0.1 * (n_ - i_)), 3)
        for i_ in range(n_ - 2, -1, -1): stamps[i_]["s"] = round(min(stamps[i_]["s"], stamps[i_ + 1]["s"] - 0.08), 3)
        for i_, x in enumerate(stamps): x["e"] = round(max(x["s"] + 0.08, min(x["e"], stamps[i_ + 1]["s"] if i_ + 1 < n_ else e)), 3)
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
    NUM = {"#1": "number one", "#2": "number two", "#3": "number three", "#4": "number four", "#5": "number five", "5": "five"}
    def dwords(t): return set(re.findall(r"[\w'-]+", " ".join(NUM.get(x, x) for x in t.lower().split())))
    heads = [(l["t0"], l["t1"], dwords(" ".join(r[0] for r in l["rows"]))) for l in LAYERS if l["kind"] == "head"]
    heads += [(l["t0"], l["t1"], dwords(l["text"])) for l in LAYERS if l["kind"] == "tab"]
    STOP = {"a", "the", "an", "and", "is", "of", "to", "so", "it's", "that's", "has", "in", "with", "comes"}   # "up in Scotland." stays: a tag of one word must not swallow the end of a phrase
    def shown(c):   # hidden when every content word is on screen in display type (13 §6)
        ws = {re.sub(r"[^\w'-]", "", x["w"].lower()) for x in c["words"]} - STOP
        on = set().union(*[hw for h0, h1, hw in heads if h0 < c["words"][-1]["e"] and h1 > c["t0"]])   # all display type on screen with the chunk
        return ws <= on
    out = [c for c in out if not shown(c)] if False else out   # review: never hide a line
    for i, c in enumerate(out):
        nxt = out[i + 1]["t0"] if i + 1 < len(out) else UNTIL
        ids = [l["id"] for l in TL["lines"]]; k = ids.index(c["lid"])
        nxl = C(ids[k + 1]) if k + 1 < len(ids) else UNTIL   # never past the next spoken line's cut (even when its captions are hidden)
        c["t1"] = round(min(nxt - 0.02, c["words"][-1]["e"] + 0.6, LOGO_T + 0.14, nxl), 3)
    return [c for c in out if c["t0"] < UNTIL]
CAPS = captions()

# kinetic captions: the house caption rail (056) recoloured per look. Verbatim script text on the narrator's word stamps; phrase chunks
# <= 20 chars on one ribbon; each word rises on its onset, the stressed word takes the hot colour.
L_ = LOOK
CSS = f"""@font-face{{font-family:F;src:url(assets/{L_['font_file']}) format('woff2');font-weight:{L_['font_w']};font-display:block}}
*{{margin:0;box-sizing:border-box}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{L_['bg']}}}
.lay{{position:absolute;inset:0;visibility:hidden}}.clip{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;z-index:2}}.lay.top{{z-index:5}}.lay.dm{{z-index:2}}.lay.obj{{z-index:3}}.lay.pl{{z-index:1}}
.pw{{position:absolute;inset:0;overflow:hidden}}.pb{{position:absolute}}
.wash{{position:absolute;inset:0;background:{L_['wash']}}}
.ow{{position:absolute}}.sh{{position:absolute}}.ob{{position:absolute;inset:0;width:100%;height:100%;filter:{L_['obj_filter']}}}
.tb{{display:inline-block;font:{L_['tab_font']};letter-spacing:1px;color:{L_['ink']};background:{L_['tab_bg']};padding:16px 26px 13px;border-radius:{L_['radius']};white-space:nowrap;text-align:center;{L_['tab_extra']}}}
.tb.hot{{background:{L_['hot_bg']};color:{L_['hot_ink']}}}.tb.red{{background:{L_['red_bg']};color:{L_['red_ink']}}}.tb.ok{{outline:6px solid {L_['ok_line']}}}
.tb.x{{text-decoration:line-through;text-decoration-color:#d9503a;text-decoration-thickness:6px}}
.hd{{position:absolute;display:flex;flex-direction:column;align-items:flex-start;gap:16px;perspective:900px}}
.hd .tb{{padding:16px 32px 13px;transform-origin:50% 0}}
.tg{{position:absolute;transform:translate(-50%,-50%)}}
.logo{{position:absolute}}
.rg{{position:absolute;width:230px;height:230px;transform:translate(-50%,-50%);border-radius:50%;background:{L_['tab_bg']};{L_['tab_extra']}}}
.rg svg{{position:absolute;inset:0;transform:rotate(-90deg)}}.rg .d{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:{L_['ring_font']};color:{L_['ink']};opacity:0}}
.cap{{position:absolute;left:0;right:0;z-index:6;display:flex;justify-content:center;visibility:hidden;pointer-events:none}}
.cap .rb{{display:flex;flex-wrap:nowrap;gap:0 22px;padding:14px 32px 16px;border-radius:{L_['radius']};background:{L_['tab_bg']};{L_['tab_extra']};transform-origin:50% 60%}}
.cap .cw{{font:{L_['cap_font']};color:{L_['ink']};opacity:0;display:none;transform-origin:50% 80%;white-space:nowrap}}
.cap .cw.hot{{color:{L_['cap_hot']}}}
#grain{{position:absolute;inset:-50%;opacity:{L_['grain']};mix-blend-mode:multiply;background:url(assets/grain.png);pointer-events:none;z-index:7}}
#vig{{position:absolute;inset:0;background:{L_['vig']};pointer-events:none;z-index:4}}"""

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
    return f'<div style="position:absolute;inset:0;background:{l["tint"]};mix-blend-mode:multiply;opacity:.85;-webkit-mask-image:{u};mask-image:{u};-webkit-mask-size:100% 100%;mask-size:100% 100%;{l.get("imgcss", "")}"></div>'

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
            x0, y0, cw = l["crop"]; W, H = size(l["src"]); k = 1080 / cw
            st = f"left:{-x0 * k:.0f}px;top:{-y0 * k:.0f}px;width:{W * k:.0f}px;height:{H * k:.0f}px;filter:{LOOK['plate_filter']}"
            tw = f'<div style="position:absolute;inset:0;background:{l["tint"]};mix-blend-mode:multiply;opacity:{LOOK["tint_op"]}"></div>' if l.get("tint") else ""
            parts.append(f'<div class="lay pl" id="{l["id"]}"><div class="pw"><img class="pb" src="{src}" style="{st}">{tw}<div class="wash"></div></div></div>')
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
        elif k == "ring":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div class="rg" style="left:{RING_X}px;top:{RING_Y}px"><svg viewBox="0 0 230 230"><circle cx="115" cy="115" r="100" fill="none" stroke="{LOOK['ring']}" stroke-width="20" stroke-dasharray="628.3" stroke-linecap="round"/></svg>' + "".join(f'<span class="d">{d}</span>' for d in "321") + '</div></div>')
        elif k == "dim":
            parts.append(f'<div class="lay dm" id="{l["id"]}"><div style="position:absolute;left:0;right:0;top:0;height:{BAR - 140}px;background:{l["color"]};opacity:0;-webkit-mask-image:linear-gradient(#000 80%,transparent);mask-image:linear-gradient(#000 80%,transparent)"></div></div>')
        elif k == "logo":
            parts.append(f'<div class="lay top" id="{l["id"]}"><div><img class="logo" src="assets/{os.path.basename(l["src"])}" style="left:{l["cx"] - l["wd"] / 2}px;top:{l["cy"] - l["wd"] / 2}px;width:{l["wd"]}px">''</div></div>')   # logo only (house style)
        if l["t0"] == 0 and len(parts) > n0: parts[-1] = parts[-1].replace(f'id="{l["id"]}"', f'id="{l["id"]}" style="visibility:visible"', 1)   # frame 0 must never be blank
    cfg = json.dumps([{k: v for k, v in l.items() if k in ("id", "kind", "t0", "t1", "stagger", "in", "out", "moves", "kicks", "recoil", "type0", "type1", "ids", "op", "fi", "fo", "punch")} for l in LAYERS if l["t0"] < UNTIL])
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
    if (l.in === 'pop') { tl.fromTo(im, {scale: 1.12, y: 20}, {scale: 1, y: 0, duration: 0.22, ease: 'expo.out', immediateRender: false}, l.t0); }
    if (l.in === 'drop') tl.fromTo(im, {y: -1000}, {y: 0, duration: 0.42, ease: 'back.out(1.5)', immediateRender: false}, l.t0);
    if (l.in === 'rise') tl.fromTo(im, {y: 900}, {y: 0, duration: 0.45, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'slap') { tl.fromTo(im, {scale: 1.45}, {scale: 1, duration: 0.14, ease: 'power4.in', immediateRender: false}, l.t0); tl.fromTo(im, {opacity: 0}, {opacity: 1, duration: 0.05, immediateRender: false}, l.t0); }
    if (l.in === 'roll') tl.fromTo(im, {x: -320, rotation: -4}, {x: 0, rotation: 0, duration: 0.45, ease: 'power2.out', immediateRender: false}, l.t0);
    if (l.in === 'swing') tl.fromTo(im, {x: 500, y: -300, rotation: 20}, {x: 0, y: 0, rotation: 0, duration: 0.4, ease: 'back.out(1.4)', immediateRender: false}, l.t0);
    if (l.in === 'burst') { tl.fromTo(im, {scale: 0.12, opacity: 0, transformOrigin: '0%% 100%%'}, {scale: 1, opacity: 1, duration: 0.42, ease: 'expo.out', immediateRender: false}, l.t0);
      tl.to(im, {y: 60, duration: Math.max(0.5, t1 - l.t0 - 0.42), ease: 'sine.in'}, l.t0 + 0.42); }
    if (l.recoil) { tl.to(im, {x: -40, rotation: -3, duration: 0.07, ease: 'power3.out'}, l.recoil); tl.to(im, {x: 0, rotation: 0, duration: 0.4, ease: 'back.out(2)'}, l.recoil + 0.07); }
    if (l.out === 'drop' && t1 < END) tl.to(im, {y: 900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.out === 'lift' && t1 < END) tl.to(im, {y: -900, duration: 0.25, ease: 'power2.in'}, t1 - 0.25);
    if (l.in === 'fill') tl.fromTo(im, {clipPath: 'inset(100%% 0 0 0)'}, {clipPath: 'inset(0%% 0 0 0)', duration: 0.9, ease: 'power1.inOut', immediateRender: false}, l.t0);   // the dark rum rises from the bottom
    if (!['burst', 'slap', 'fill'].includes(l.in)) tl.fromTo(mo, {y: 0}, {y: -8, duration: Math.max(0.5, t1 - l.t0), ease: 'sine.inOut', immediateRender: false}, l.t0);   // gentle clay idle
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
    if (l.t0 === 0) tl.fromTo(el.querySelector('.tb'), {scale: 1.12}, {scale: 1, duration: 0.3, ease: 'back.out(2.4)', immediateRender: false}, 0);   // frame 0 is never blank: visible at once, a pulse only
    else if (l.punch) { const tb = el.querySelector('.tb');   // the hero stamp: slams in from 2.6x, overshoots, holds
      tl.fromTo(tb, {scale: 1.15}, {scale: 1, duration: 0.12, ease: 'power3.in', immediateRender: false}, l.t0);
      tl.to(tb, {scale: 1.08, duration: 0.07, ease: 'power2.out'}, l.t0 + 0.12); tl.to(tb, {scale: 1, duration: 0.3, ease: 'back.out(3)'}, l.t0 + 0.19); }
    else { const tb = el.querySelector('.tb'); tl.fromTo(tb, {scaleX: 0.5, scaleY: 0.7}, {scaleX: 1, scaleY: 1, duration: 0.26, ease: 'back.out(2.4)', immediateRender: false}, l.t0); }
    if (t1 < END) tl.set(el, {opacity: 0}, t1 - 0.01);
  }
  if (l.kind === 'list') {
    el.querySelectorAll('.rw').forEach((x, i) => { tl.set(x, {opacity: 0}, l.t0);
      tl.fromTo(x, {opacity: 0, rotationX: -85}, {opacity: 1, rotationX: 0, duration: 0.3, ease: 'back.out(1.8)', immediateRender: false}, l.t0 + i * l.stagger); });
  }
  if (l.kind === 'cam') { const els = l.ids.map(i => document.getElementById(i)).filter(Boolean);   // zoom s about (px, py): scale from the centre + the matching shift
    l.moves.forEach(([t, d, s, px, py]) => tl.to(els, {scale: s, x: (1 - s) * (px - 540), y: (1 - s) * (py - 960), transformOrigin: '50%% 50%%', duration: d, ease: 'power2.inOut'}, t)); }
  if (l.kind === 'label') tl.fromTo(el.firstElementChild, {opacity: 0, scale: 1.3}, {opacity: 1, scale: 1, duration: 0.25, ease: 'back.out(2)', immediateRender: false}, l.t0);
  if (l.kind === 'dim') { const d = el.firstElementChild; tl.fromTo(d, {opacity: 0}, {opacity: l.op, duration: l.fi, immediateRender: false}, l.t0); if (t1 < END) tl.to(d, {opacity: 0, duration: l.fo}, t1 - l.fo); }
  if (l.kind === 'ring') { const rg = el.querySelector('.rg'), ds = el.querySelectorAll('.d'), d = (t1 - l.t0) / 3;
    tl.fromTo(rg, {scale: 0.5}, {scale: 1, duration: 0.18, ease: 'back.out(2.4)', immediateRender: false}, l.t0);
    tl.fromTo(el.querySelector('circle'), {strokeDashoffset: 0}, {strokeDashoffset: 628.3, duration: t1 - l.t0, ease: 'none', immediateRender: false}, l.t0);
    ds.forEach((x, i) => { tl.set(x, {opacity: 1}, l.t0 + i * d); tl.fromTo(x, {scale: 1.4}, {scale: 1, duration: 0.14, ease: 'back.out(3)', immediateRender: false}, l.t0 + i * d); if (i < 2) tl.set(x, {opacity: 0}, l.t0 + (i + 1) * d); }); }
  if (l.kind === 'logo') tl.fromTo(el.firstElementChild, {scale: 0.85}, {scale: 1, duration: 0.25, ease: 'back.out(2.2)', immediateRender: false}, l.t0);
}
tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
for (const c of CAPS) {   // the clay ribbon: squash in, words rise on their stamps, active word blue, squash out
  const el = document.getElementById(c.id), rb = el.querySelector('.rb'), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(rb, {scaleX: 0.85, scaleY: 0.85}, {scaleX: 1, scaleY: 1, duration: 0.14, ease: 'back.out(2.2)', immediateRender: false}, c.t0);   // review: no opacity ramps anywhere in the rail
  c.words.forEach((w, i) => { const x = ws[i];
    const on = i === 0 ? c.t0 : Math.max(c.t0, w.s - 0.04);
    tl.set(x, {display: 'inline-block', opacity: 1}, on); tl.fromTo(x, {y: 8}, {y: 0, duration: 0.12, ease: 'power3.out', immediateRender: false}, on);
    if (w.hot) tl.fromTo(x, {scale: 1.25}, {scale: 1.08, duration: 0.22, ease: 'back.out(2.6)', immediateRender: false}, w.s); });

}
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (cfg, UNTIL, json.dumps(CAPS), nframes)
    caps = "\n".join(f'<div class="cap" id="{c["id"]}" style="top:{CAP_Y}px"><div class="rb">' + "".join(f'<span class="cw{' hot' if x['hot'] else ''}">{x['w']}</span>' for x in c["words"]) + '</div></div>' for c in CAPS)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>{TITLE}</title>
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
    shutil.copy(os.path.join(SH, "fonts", LOOK["font_file"]), a)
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
    mf = os.path.join(IG, "music", MUSIC_FILE)
    for i, (a0, a1, v) in enumerate(MUSIC):
        if a0 >= UNTIL: continue
        first, last = i == 0, i == len(MUSIC) - 1 or MUSIC[i + 1][0] >= UNTIL
        s0 = a0 if first else a0 - XF / 2; s1 = min(a1, UNTIL) if last else a1 + XF / 2
        c.append({"file": mf, "t": round(s0, 3), "from": round(MF + s0 - M0, 3), "dur": round(s1 - s0, 3), "vol": v,
                  "fade_in": 0.6 if first else XF, "fade_out": 0.35 if last else XF, "bus": "music"})
    c += [dict({"file": x[1], "t": round(x[0], 3), "vol": x[2], "bus": "sfx"}, **({"dur": x[3], "fade_out": 0.08} if len(x) > 3 else {})) for x in SFX if x[0] < UNTIL]   # a 4th field trims a long effect to its gap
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
    if "--remix" not in sys.argv: run(["npx", "-y", "hyperframes@0.8.106", "render", "comp", "-f", "30", "-q", "delivery", "--workers", "3", "-o", os.path.join(out, "video.mp4")], cwd=HERE)
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", HERE, "--duration", str(UNTIL), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.move(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    cj = json.load(open(os.path.join(out, "cues.json")))   # the sonic logo is a designed hard end: exempt from the balancer's trims
    for c in cj:
        if c["file"].endswith("logo-a-clink.wav"): c["vol"] = globals().get("LOGO_VOL", -6)
    json.dump(cj, open(os.path.join(out, "cues.json"), "w"), indent=1)
    run(["python3", os.environ.get("ELX_MIX", os.path.join(SK, "mix.py")), out, "--root", HERE, "--tp", "-2.0", "--under", "16.5", "--lift", "1.5"])   # AAC adds ~0.6 dB over the limiter (S2)
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(UNTIL)])
