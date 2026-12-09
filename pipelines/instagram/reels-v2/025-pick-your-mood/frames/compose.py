#!/usr/bin/env python3
"""compose.py: still frames for owner review in the Cut-paper diorama recipe (look.md): a generated 9:16 plate, cut-out
elements with real paper shadows (contact + cast, upper-left light), Archivo 800 paper tabs and headline tabs set in code.
Usage: python3 frames/compose.py frames/spec.json → frames/<id>.png (1080×1920)."""
import json, os, subprocess, sys, html
D = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CSS = """@font-face{font-family:Archivo;src:url(assets/Archivo.woff2) format('woff2');font-weight:100 900}
*{margin:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#2B211C}
.plate{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.el{position:absolute;filter:drop-shadow(3px 4px 2px rgba(43,25,12,.45)) drop-shadow(16px 24px 22px rgba(43,25,12,.30))}
.grain{position:absolute;inset:0;opacity:.08;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence baseFrequency='.85' numOctaves='2'/></filter><rect width='220' height='220' filter='url(%23n)'/></svg>")}
.vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 58%,rgba(43,25,12,.28))}
.tab{position:absolute;font:800 46px/1 Archivo,sans-serif;letter-spacing:-.01em;color:#2B211C;background:#F5ECDD;padding:12px 22px 14px;
 border-radius:3px;white-space:nowrap;box-shadow:0 2px 0 rgba(0,0,0,.10),8px 14px 18px rgba(30,15,5,.38)}
.tab.hot{background:#B8322A;color:#F5ECDD}
.head{position:absolute;display:flex;flex-direction:column;align-items:center;gap:10px;left:0;right:0}
.rail{position:absolute;left:90px;right:90px;display:flex;flex-wrap:wrap;justify-content:center;gap:10px 8px}
.head .tab{position:relative;font-size:104px;padding:10px 30px 18px;letter-spacing:-.03em}"""
def frame(f):
    p = [f'<img class="plate" src="{f["plate"]}">']
    for e in f.get("els", []):
        p.append(f'<img class="el" src="{e["src"]}" style="left:{e["x"]}px;top:{e["y"]}px;width:{e["w"]}px;transform:rotate({e.get("rot",0)}deg);{e.get("css","")}">')
    p.append('<div class="vig"></div><div class="grain"></div>')
    for h in f.get("heads", []):
        rows = "".join(f'<span class="tab {r.get("cls","")}" style="transform:rotate({r.get("rot",0)}deg);font-size:{r.get("size",104)}px">{html.escape(r["t"])}</span>' for r in h["rows"])
        al = "align-items:flex-start;left:%dpx" % h["x"] if "x" in h else ""
        p.append(f'<div class="head" style="top:{h["y"]}px;{al}">{rows}</div>')
    for r in f.get("rails", []):
        ws = "".join(f'<span class="tab {w.get("cls","")}" style="position:relative;font-size:{r.get("size",56)}px;transform:rotate({w.get("rot",0)}deg)">{html.escape(w["t"])}</span>' for w in r["words"])
        p.append(f'<div class="rail" style="top:{r["y"]}px">{ws}</div>')
    for t in f.get("tabs", []):
        p.append(f'<div class="tab {t.get("cls","")}" style="left:{t["x"]}px;top:{t["y"]}px;font-size:{t.get("size",46)}px;transform:rotate({t.get("rot",0)}deg)">{html.escape(t["t"])}</div>')
    return f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>' + "".join(p)
for f in json.load(open(sys.argv[1])):
    hp = os.path.join(D, f["id"] + ".html"); open(hp, "w").write(frame(f)); out = os.path.join(D, f["id"] + ".png")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1920", "--virtual-time-budget=3000", f"--screenshot={out}", "file://" + hp], capture_output=True)
    print(f["id"], os.path.exists(out))
