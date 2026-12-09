#!/usr/bin/env python3
"""Builds styles/gallery.html: one large card per look, images embedded (JPEG data URIs)."""
import base64, json, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
meta = json.load(open(os.path.join(D, "meta.json")))
cards = []
for i, m in enumerate(meta, 1):
    src = os.path.join(D, m["k"] + ".png")
    if not os.path.exists(src):
        continue
    jpg = os.path.join(D, m["k"] + ".jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "scale=720:-2", "-q:v", "4", jpg], check=True)
    b64 = base64.b64encode(open(jpg, "rb").read()).decode()
    cards.append(f'''<article class="card" id="{m['k']}">
  <figure><img src="data:image/jpeg;base64,{b64}" alt="{m['name']}: Negroni hook frame" loading="lazy"></figure>
  <div class="info">
    <p class="fam">{m['fam']}</p>
    <h2><span class="n">{i:02d}</span> {m['name']}</h2>
    <p class="desc">{m['desc']}</p>
    <dl>
      <dt>How it would move</dt><dd>{m['motion']}</dd>
      <dt>Built with</dt><dd>{m['tools']}</dd>
      <dt>Reference</dt><dd>{m['ref']}</dd>
    </dl>
  </div>
</article>''')
html = open(os.path.join(D, "gallery_template.html")).read().replace("<!--CARDS-->", "\n".join(cards))
open(os.path.join(D, "gallery.html"), "w").write(html)
print(len(cards), "cards")
