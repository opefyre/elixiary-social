#!/usr/bin/env python3
"""make_review.py: review copies (720x1280, ~2.2 Mbps, small enough for the artifact) + poster frames for every finished look,
and index.html listing them in gallery order. Full-quality finals stay in full/<look>/out/final.mp4."""
import json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(HERE)
ORDER = [("swiss", "Graphic design", "Swiss typographic"), ("botanical", "Illustration", "Botanical engraving"), ("iso", "Dimensional", "Isometric diorama"),
         ("claymation", "Stop-motion", "Claymation set"), ("clay3d", "3D", "Soft 3D clay"), ("collage", "Graphic design", "Editorial collage"),
         ("flat", "Motion graphics", "Flat-vector explainer"), ("cutpaper", "Craft", "Cut-paper diorama"), ("poster", "Illustration", "Aperitivo poster"),
         ("riso", "Print", "Risograph zine"), ("neon", "Photographic", "Neon at night"), ("papercraft", "Craft", "Papercraft models")]
NOTES = json.load(open(os.path.join(HERE, "notes.json"))) if os.path.exists(os.path.join(HERE, "notes.json")) else {}
done = []
for w, fam, name in ORDER:
    src = os.path.join(FULL, w, "out", "final.mp4")
    if not os.path.exists(src): continue
    mp4, jpg = os.path.join(HERE, f"{w}.mp4"), os.path.join(HERE, f"{w}.jpg")
    if not os.path.exists(mp4) or os.path.getmtime(mp4) < os.path.getmtime(src):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "scale=720:1280", "-c:v", "libx264", "-preset", "slow", "-b:v", "2000k", "-maxrate", "2600k", "-bufsize", "4000k",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", mp4], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "7.2", "-i", src, "-frames:v", "1", "-vf", "scale=540:960", "-q:v", "4", jpg], check=True)
    done.append((w, fam, name))
print("ready:", [d[0] for d in done], "MB:", round(sum(os.path.getsize(os.path.join(HERE, d[0] + ".mp4")) for d in done) / 1e6, 1))
json.dump([d[0] for d in done], open(os.path.join(HERE, "done.json"), "w"))

# ---------- the page ----------
CL = {}
for line in open(os.path.join(FULL, "credits.md")):
    if line.startswith("| ") and "kling" in line:
        c = line.split("|"); CL.setdefault(c[2].split(":")[0].split()[0].strip(), []).append(c[2].split(":", 1)[1].strip())
cards = []
for i, (w, fam, name) in enumerate(done, 1):
    n = NOTES.get(w, {}); clips = CL.get(w, [])
    cost = f'<dd class="cost">{7.5 * len(clips):g} credits ({len(clips)} clip{"s" if len(clips) > 1 else ""}: {"; ".join(clips)})</dd>' if clips else '<dd class="cost free">0 credits</dd>'
    issue = f'<dt>Known issue</dt><dd>{n["issue"]}</dd>' if n.get("issue") else ""
    cards.append(f'''  <article class="card"><video src="{w}.mp4" poster="{w}.jpg" controls playsinline preload="none"></video>
    <div class="info"><p class="fam">{fam}</p><h2><span class="n">{i:02d}</span>{name}</h2>
    <dl><dt>What you see</dt><dd>{n.get("see", "")}</dd>
    <dt>Made with</dt><dd>{n.get("made", "")}</dd>
    <dt>Cost</dt>{cost}{issue}</dl></div></article>''')
spent = 7.5 * sum(len(v) for v in CL.values())
html = open(os.path.join(HERE, "page.tpl.html")).read().replace("{{CARDS}}", "\n".join(cards)).replace("{{N}}", str(len(done))).replace("{{SPENT}}", f"{spent:g}")
open(os.path.join(HERE, "index.html"), "w").write(html)
print("index.html with", len(done), "reels; clips credits", spent)
