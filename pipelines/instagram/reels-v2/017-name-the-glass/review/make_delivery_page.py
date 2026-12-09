#!/usr/bin/env python3
"""Builds review/delivery.html: owner delivery approval for 017 (the finished reel, gates, review history, publish kit, slot)."""
import base64, html, os, sys
D = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(D)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
REVIEW = sys.argv[1]   # the review history, e.g. "7.6 → 8.8 / 10 PASS"
rd = lambda p: html.escape(open(os.path.join(EP, p)).read().strip())
page = f"""<title>Name The Glass Delivery</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#FBF1E3;--panel:#FFF8EE;--fg:#1E273A;--muted:#5A6275;--accent:#D7372B;--olive:#2F7A5F;--ochre:#F79A3E;--line:#EADCC6;--shadow:0 3px 0 #E2D2B8;--code:#F4E8D6}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#141A28;--panel:#1C2436;--fg:#F4EADB;--muted:#A9B1C4;--accent:#FF6B5C;--olive:#7CC7A6;--ochre:#F7A955;--line:#2C3650;--shadow:0 3px 0 #0A0E18;--code:#232C42;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#141A28;--panel:#1C2436;--fg:#F4EADB;--muted:#A9B1C4;--accent:#FF6B5C;--olive:#7CC7A6;--ochre:#F7A955;--line:#2C3650;--shadow:0 3px 0 #0A0E18;--code:#232C42;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,44px)/1.1 'Plus Jakarta Sans',system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
h2{{margin:0;font:800 21px/1.2 'Plus Jakarta Sans',system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:6px;padding:22px;display:grid;gap:12px;min-width:0}}
.vid{{display:grid;grid-template-columns:minmax(0,360px) minmax(0,1fr);gap:24px;align-items:start}}
video{{width:100%;max-width:360px;aspect-ratio:9/16;border-radius:6px;background:#000}}
@media (max-width:720px){{.vid{{grid-template-columns:1fr}}video{{margin:0 auto}}}}
ul,ol{{margin:0;padding-left:20px;display:grid;gap:6px}}
pre{{margin:0;white-space:pre-wrap;background:var(--code);border-radius:4px;padding:14px;font:14px/1.55 Inter,sans-serif}}
.kit{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,220px);gap:18px;align-items:start}}.kit img{{width:100%;max-width:220px;border-radius:4px}}
@media (max-width:720px){{.kit{{grid-template-columns:1fr}}}}
.g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px}}.g div{{background:var(--code);border-radius:4px;padding:10px 12px;font-size:14px}}.g b{{color:var(--olive)}}
.ask ul{{list-style:none;padding-left:0}}.ask li{{border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">017 · NEW format: quiz · Name the cocktail No. 1 · am_adam · Flat-vector · 31.6 s · 0 credits</p>
<h1>Only bartenders get <span>all four of these.</span></h1>
<p class="m">The finished reel with your hook H3, the am_adam voice and the approved script v2, in the flat-vector look. Every image is a free web-UI generation, and every download ID is in credits.md. No clips.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" poster="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" src="data:video/mp4;base64,{b64(os.path.join(D, 'final-720.mp4'))}"></video>
<div style="display:grid;gap:10px"><h2>The run of the reel</h2><ol>
<li><b>Hook:</b> four drinks in a row on a navy bar, a "?" pops over each, under ONLY BARTENDERS / GET ALL 4.</li>
<li><b>Rounds 1–3:</b> each serve fills the frame with its number and clue pills. A 3-2-1 countdown runs in the guessing pause, then the name stamps on with a hit: MARGARITA ✓, MOSCOW MULE ✓, OLD FASHIONED ✓.</li>
<li><b>Peak 1:</b> #4 HARD, a frosted silver julep cup of crushed ice and mint. The music dips, and a heartbeat plays under the longest pause.</li>
<li><b>Reveal (the biggest moment):</b> MOJITO? is struck out, then MINT JULEP ✓ lands on the music's hit, then BOURBON ✓ / RUM ✕.</li>
<li><b>Button:</b> all four return in a row with their names: 4/4 ? · WORK BEHIND A BAR, then the logo and the clink.</li></ol></div></section>
<section class="card"><h2>Quality checks</h2><div class="g">
<div><b>PASS</b> · format, length, no dark frames</div><div><b>PASS</b> · loudness −14 LUFS, true peak −2 dBTP</div>
<div><b>PASS</b> · the hook lands at 1.95 s</div><div><b>PASS</b> · sound arc: dips in each guess, the loudest moment on the Julep</div>
<div><b>PASS</b> · the picture changes at least every 2.75 s</div><div><b>PASS</b> · transcript matches the script (100 %)</div>
<div><b>{REVIEW}</b> · independent finished-reel review</div></div></section>
<section class="card"><h2>Publish kit</h2><div class="kit"><div style="display:grid;gap:10px">
<p class='m'><b>Caption</b></p><pre>{rd('delivery/caption.txt')}</pre>
<p class='m'><b>First comment (sources; pin it in the app)</b></p><pre>{rd('delivery/pinned-comment.txt')}</pre></div>
<div style="display:grid;gap:8px"><p class='m'><b>Cover</b> (the four serves with “?”)</p><img src="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" alt="Cover: four cocktails on a bar with question marks under ONLY BARTENDERS GET ALL 4"></div></div></section>
<section class="card"><h2>Things you should know</h2><ul>
<li><b>The hook speed:</b> H3 is 7 words, so the line runs a little faster (1.15×) to land by 1.95 s. The guessing pauses keep the pace calm.</li>
<li><b>The comment ask is in the caption only</b> (“How many did you get? Comment your score”). Replies reach real people, so I only send them with your OK.</li>
<li><b>Slot:</b> the queue is full to Mon 9 Nov, so this would go out <b>Tue 10 Nov at 19:00 Lisbon</b>.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve the delivery?</b></li><li><b>Queue it for Tue 10 Nov 19:00?</b> (reply “post / yes”)</li></ul></section>
</div>"""
open(os.path.join(D, "delivery.html"), "w").write(page); print(len(page))
