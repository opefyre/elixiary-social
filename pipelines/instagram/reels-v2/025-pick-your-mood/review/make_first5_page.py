#!/usr/bin/env python3
"""Builds review/first5.html: owner checkpoint for a new format (the first seconds animated) + all the boxes."""
import base64, os
D = os.path.dirname(os.path.abspath(__file__))
b64 = lambda n: base64.b64encode(open(os.path.join(D, n), "rb").read()).decode()
page = f"""<title>Pick Your Mood Opening</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F3EBDD;--panel:#FBF6EC;--fg:#2A211B;--muted:#6E5F52;--accent:#B5482F;--olive:#6F7F36;--ochre:#C98A2B;--line:#E2D6C3;--shadow:0 2px 0 #D9CBB4}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1D1915;--panel:#26211C;--fg:#F1E8DA;--muted:#B3A391;--accent:#E07656;--olive:#A9BA6A;--ochre:#E2AC55;--line:#3A322A;--shadow:0 2px 0 #14110E;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1D1915;--panel:#26211C;--fg:#F1E8DA;--muted:#B3A391;--accent:#E07656;--olive:#A9BA6A;--ochre:#E2AC55;--line:#3A322A;--shadow:0 2px 0 #14110E;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,44px)/1.1 Archivo,system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
h2{{margin:0;font:800 21px/1.2 Archivo,system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:6px;padding:22px;display:grid;gap:12px;min-width:0}}
.vid{{display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);gap:24px;align-items:start}}
video{{width:100%;max-width:340px;aspect-ratio:9/16;border-radius:6px;background:#000}}
@media (max-width:720px){{.vid{{grid-template-columns:1fr}}video{{margin:0 auto}}}}
.strip{{overflow-x:auto}}.strip img{{height:360px;max-width:none;border-radius:4px;display:block}}
ol,ul{{margin:0;padding-left:20px;display:grid;gap:6px}}
.ask ul{{list-style:none;padding-left:0}}.ask li{{border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">025 · Pick your mood No. 1 · cut-paper diorama · new format check · 0 credits</p>
<h1>The opening, <span>animated with sound.</span></h1>
<p class="m">This is the first 6.6 seconds: the hook, the pick and the first box landing. It has the voice, music, effects and paper-tab captions. All the boxes are made, and I'm building the rest now.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" src="data:video/mp4;base64,{b64('first5-720.mp4')}"></video>
<div style="display:grid;gap:10px"><h2>What happens</h2><ol>
<li><b>0.0 s:</b> the noon box. The Negroni drops onto the sill with an ice clink, and NO NEGRONI / BEFORE SUNSET is on screen from frame 0.</li>
<li><b>1.2 s:</b> on “noon”, the red paper X slaps across the glass with a paper slap.</li>
<li><b>1.9 s:</b> the shelf box slides in, and five covered glasses drop onto the shelf, numbered 1–5.</li>
<li><b>3.4 s:</b> on “pick your mood”, the five moods flip up as paper tabs.</li>
<li><b>4.9–5.9 s:</b> during the pick hold, the glasses bounce one by one like a roulette.</li>
<li><b>5.9 s:</b> box 1, the sunny terrace, slides in, and the Spritz drops onto the café table with a fizz.</li></ol>
<p class="m">Gates: format, length, no dark frames, loudness −14 LUFS and true peak −1.3 dBTP all pass. Each word is captioned on a paper tab as she says it, and the stressed word is red.</p></div></section>
<section class="card"><h2>All seven boxes</h2><div class="strip"><img src="data:image/jpeg;base64,{b64('boxes.jpg')}" alt="Seven cut-paper shadow boxes: noon window, mood shelf, sunny terrace, dusk room, city night, midnight, rainy window"></div>
<p class="m">Noon (hook) · the mood shelf · sunny terrace · dusk room · city night · midnight · rainy night in.</p></section>
<section class="card"><h2>Cut-outs</h2><div class="strip"><img src="data:image/jpeg;base64,{b64('cutouts.jpg')}" alt="Paper cut-outs of the five drinks, a covered glass, three bottles and a toy cannon"></div>
<p class="m">Negroni, Spritz, Espresso Martini, French 75, Hot Toddy, the covered pick glass, gin, vermouth and Campari bottles, and the toy cannon. Vodka, espresso cup, Champagne, whisky, honey, kettle and the paper phone are generating now.</p></section>
<section class="card ask"><h2>Your decision</h2><ul><li><b>Does the opening work?</b> If yes, I'll finish the full reel the same way and send the delivery page.</li></ul></section>
</div>"""
open(os.path.join(D, "first5.html"), "w").write(page); print(len(page))
