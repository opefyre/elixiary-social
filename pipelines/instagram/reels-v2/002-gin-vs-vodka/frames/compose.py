#!/usr/bin/env python3
"""compose.py: still frames for owner review — a generated plate + code-set type (Fredoka), label pills and leader lines,
in the Soft 3D clay recipe (look.md). Usage: python3 frames/compose.py frames/spec.json  → frames/<id>.png (1080×1920)."""
import json, os, subprocess, sys, html
D = os.path.dirname(os.path.abspath(__file__))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CSS = """@font-face{font-family:Fredoka;src:url(assets/Fredoka-600.woff2) format('woff2');font-weight:600}
*{margin:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#F2C9B8}
.plate{position:absolute;inset:0;background-size:cover;background-repeat:no-repeat}
.grain{position:absolute;inset:0;opacity:.035;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2'/></filter><rect width='200' height='200' filter='url(%23n)'/></svg>")}
.vig{position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 60%,rgba(58,42,38,.18))}
.h{position:absolute;font:600 120px/1.0 Fredoka,sans-serif;color:#3A2A26;letter-spacing:-1px;text-align:center}
.h .a{color:#3E5C8A}
.h.card{background:#FFF4EA;border-radius:36px;padding:28px 20px 22px;box-shadow:0 8px 0 rgba(58,42,38,.16),0 20px 40px rgba(58,42,38,.2)}
.pill{position:absolute;font:600 42px/1 Fredoka,sans-serif;color:#3A2A26;background:#FFF4EA;padding:16px 26px 14px;border-radius:40px;
 box-shadow:0 6px 0 rgba(58,42,38,.18),0 14px 30px rgba(58,42,38,.18);white-space:nowrap}
.pill.a{background:#3E5C8A;color:#FFF4EA}
svg.l{position:absolute;inset:0}"""
def frame(f):
    s = f.get("scale", 1.0); dx, dy = f.get("offset", [0, 0])
    w, h = 1080 * s, 1920 * s; x = (1080 - w) / 2 + dx
    fill = f'<div class="plate" style="background-image:url(\'{f["plate"]}\');background-size:cover;filter:blur(40px);transform:scale(1.15)"></div>'
    feather = "mask-image:linear-gradient(to bottom,transparent 0,#000 140px);" if dy > 0 else ""
    img = f'<img src="{f["plate"]}" style="position:absolute;left:{x}px;top:{dy}px;width:{w}px;height:{h}px;{feather}">'
    parts = [fill, img, '<div class="vig"></div><div class="grain"></div>']
    lines = "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#3A2A26" stroke-width="4" stroke-linecap="round"/><circle cx="{c}" cy="{d}" r="9" fill="#FFF4EA" stroke="#3A2A26" stroke-width="4"/>'
                    for a, b, c, d in [l["line"] for l in f.get("labels", []) if "line" in l])
    parts.append(f'<svg class="l" viewBox="0 0 1080 1920">{lines}</svg>')
    for h in f.get("heads", []):
        parts.append(f'<div class="h {h.get("cls","")}" style="top:{h["y"]}px;left:{h.get("x",90)}px;width:{h.get("w",850)}px;text-align:{h.get("align","center")};font-size:{h.get("size",120)}px">{h["html"]}</div>')
    for l in f.get("labels", []):
        parts.append(f'<div class="pill {l.get("cls","")}" style="left:{l["x"]}px;top:{l["y"]}px">{html.escape(l["text"])}</div>')
    return f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>' + "".join(parts)
spec = json.load(open(sys.argv[1]))
for f in spec:
    p = os.path.join(D, f["id"] + ".html"); open(p, "w").write(frame(f))
    out = os.path.join(D, f["id"] + ".png")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1080,1920", "--virtual-time-budget=3000", f"--screenshot={out}", "file://" + p],
                   capture_output=True)
    print(f["id"], os.path.exists(out))
