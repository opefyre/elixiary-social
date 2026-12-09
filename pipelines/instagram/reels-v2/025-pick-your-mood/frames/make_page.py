#!/usr/bin/env python3
"""Builds frames/index.html: owner checkpoint for the new look (style frame + frame 0, large, one per view, motion notes)."""
import base64, os
D = os.path.dirname(os.path.abspath(__file__))
def img(n): return "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(D, n), "rb").read()).decode()
F = [("frame0.jpg", "Frame 0 · 0.0 s", "The noon box. The paper sun sits high, and the Negroni drops onto the sill with a small overshoot, ice clinking at 0.05 s. The headline is on screen from the first frame. The camera pushes in slowly."),
     ("frame0-x.jpg", "End of the hook · 1.3 s", "On “noon”, a red paper X slaps across the glass with a paper-slap sound and a 3° jolt of the box. The caption rail shows each word on a paper tab as she says it."),
     ("style.jpg", "Style frame · s06, “named after a cannon” · 25.3 s", "The midnight box. A toy paper field gun rolls in from the left, recoils and fires paper confetti behind the French 75 (cork pop + confetti burst, the reel's biggest sound). The tab NAMED AFTER A WWI CANNON stays up for 2 s.")]
cards = "".join(f"<figure class='f'><img src='{img(n)}' alt='{t}'><figcaption><b>{t}</b><span>{d}</span></figcaption></figure>" for n, t, d in F)
page = f"""<title>Pick Your Mood Look</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F3EBDD;--panel:#FBF6EC;--fg:#2A211B;--muted:#6E5F52;--accent:#B5482F;--olive:#6F7F36;--ochre:#C98A2B;--line:#E2D6C3;--shadow:0 2px 0 #D9CBB4}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1D1915;--panel:#26211C;--fg:#F1E8DA;--muted:#B3A391;--accent:#E07656;--olive:#A9BA6A;--ochre:#E2AC55;--line:#3A322A;--shadow:0 2px 0 #14110E;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1D1915;--panel:#26211C;--fg:#F1E8DA;--muted:#B3A391;--accent:#E07656;--olive:#A9BA6A;--ochre:#E2AC55;--line:#3A322A;--shadow:0 2px 0 #14110E;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:24px}}
h1{{margin:0;font:800 clamp(28px,5vw,44px)/1.1 Archivo,system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
h2{{margin:0;font:800 21px/1.2 Archivo,system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:6px;padding:22px;display:grid;gap:12px;min-width:0}}
.f{{margin:0;display:grid;grid-template-columns:minmax(0,420px) minmax(0,1fr);gap:24px;align-items:center;background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:6px;padding:18px}}
.f img{{width:100%;max-width:420px;aspect-ratio:9/16;border-radius:4px;display:block}}
figcaption{{display:grid;gap:8px}}figcaption b{{font:800 20px/1.25 Archivo,sans-serif}}figcaption span{{color:var(--muted)}}
@media (max-width:720px){{.f{{grid-template-columns:1fr}}.f img{{margin:0 auto}}}}
.strip{{width:100%;border-radius:4px;display:block}}
ul{{margin:0;padding-left:0;display:grid;gap:8px;list-style:none}}li{{border-left:4px solid var(--ochre);padding-left:12px}}
.ask li{{border-left-color:var(--olive)}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">025 · Pick your mood No. 1 · new look: cut-paper diorama · 0 credits</p>
<h1>The look: <span>paper shadow boxes</span>, one per mood.</h1>
<p class="m">You approved the hook (“Never drink Negroni at noon.”), the script and the beat sheet. Before I make the other four boxes, these are the opening frame and the hardest beat in the new look. All type and tabs are set in code. Every object is a free generated paper cut-out.</p></header>
{cards}
<section class="card"><h2>The cut-outs so far</h2><img class="strip" src="{img('elements.jpg')}" alt="Paper Negroni, red X, French 75, toy field gun and confetti cut-outs">
<p class="m">Negroni, red X, French 75, toy field gun, confetti. Each one is cut out on its own so it can move: drop in, slap on, roll in, burst.</p></section>
<section class="card"><h2>Things you should know</h2><ul>
<li><b>Look recipe locked</b> (look.md): cream, terracotta, deep red, olive and ochre paper, with night-blue only for the evening boxes. Archivo 800 on paper tabs. Paper moves in small stepped jumps for a handmade feel.</li>
<li><b>The cannon is a toy.</b> Paper, confetti instead of a shell, no realism. It's there for the fact that the drink is named after one.</li>
<li><b>A lesson for later assets:</b> isolated objects came out inside a paper frame (3 of 5). I keyed those out, and future prompts drop the “shadow box” phrase.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul>
<li><b>Approve the look</b> (frame 0 and the style frame)? If yes, I make the other boxes (sunny terrace, dusk window, city night, rainy window, the five-mood pick) and animate the first 5 seconds for you to check.</li>
<li><b>Old Buffer skit drafts</b> (13:00 daily through 16 Dec): keep or clear? (still open)</li></ul></section>
</div>"""
open(os.path.join(D, "index.html"), "w").write(page); print(len(page))
