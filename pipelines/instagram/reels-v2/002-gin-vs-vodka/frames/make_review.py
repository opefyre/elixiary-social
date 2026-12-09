#!/usr/bin/env python3
"""make_review.py: the owner's frame board (style frame + frame 0 + supporting plates), one large frame per view with a
motion note. Images embedded as JPEG data URIs. Output: frames/review.html (publish as an Artifact)."""
import base64, json, os, subprocess, html
D = os.path.dirname(os.path.abspath(__file__))
items = json.load(open(os.path.join(D, "review.json")))
def uri(p):
    out = "/tmp/_rv.jpg"; subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(D, p), "-vf", "scale=1080:-1", "-q:v", "4", out])
    return "data:image/jpeg;base64," + base64.b64encode(open(out, "rb").read()).decode()
cards = "".join(f'''<section class="card"><div class="meta"><p class="k">{html.escape(i["kicker"])}</p><h2>{html.escape(i["title"])}</h2>
<p class="line">“{html.escape(i["line"])}”</p><p class="note"><b>Motion:</b> {html.escape(i["motion"])}</p>{('<p class="note"><b>Note:</b> '+html.escape(i["note"])+'</p>') if i.get("note") else ''}</div>
<figure><img src="{uri(i["img"])}" alt="{html.escape(i["title"])}"></figure></section>''' for i in items)
tpl = open(os.path.join(D, "review.tpl.html")).read()
open(os.path.join(D, "review.html"), "w").write(tpl.replace("{{CARDS}}", cards))
print("review.html", os.path.getsize(os.path.join(D, "review.html")) // 1024, "KB")
