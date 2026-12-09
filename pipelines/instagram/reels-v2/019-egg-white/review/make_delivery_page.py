#!/usr/bin/env python3
"""Builds review/delivery.html: owner delivery approval for 019 (the finished reel, gates, review history, publish kit, slot)."""
import base64, html, os
D = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(D)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
rd = lambda p: html.escape(open(os.path.join(EP, p)).read().strip())
page = f"""<title>Egg White Delivery</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#E8EEF0;--panel:#F7FAFB;--fg:#1F2A30;--muted:#55636B;--accent:#2F7A57;--amber:#B9861C;--line:#D3DDE1;--shadow:0 2px 0 #CBD6DA;--code:#EEF3F5}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#151C20;--panel:#1D262B;--fg:#E8EEF0;--muted:#9FB0B8;--accent:#6FC79A;--amber:#E7B954;--line:#2C383E;--shadow:0 2px 0 #0D1215;--code:#243035;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#151C20;--panel:#1D262B;--fg:#E8EEF0;--muted:#9FB0B8;--accent:#6FC79A;--amber:#E7B954;--line:#2C383E;--shadow:0 2px 0 #0D1215;--code:#243035;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,44px)/1.1 'Plus Jakarta Sans',system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
h2{{margin:0;font:800 21px/1.2 'Plus Jakarta Sans',system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:14px;padding:22px;display:grid;gap:12px;min-width:0}}
.vid{{display:grid;grid-template-columns:minmax(0,360px) minmax(0,1fr);gap:24px;align-items:start}}
video{{width:100%;max-width:360px;aspect-ratio:9/16;border-radius:12px;background:#000}}
@media (max-width:720px){{.vid{{grid-template-columns:1fr}}video{{margin:0 auto}}}}
ul,ol{{margin:0;padding-left:20px;display:grid;gap:6px}}
pre{{margin:0;white-space:pre-wrap;background:var(--code);border-radius:8px;padding:14px;font:14px/1.55 Inter,sans-serif}}
.kit{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,220px);gap:18px;align-items:start}}.kit img{{width:100%;max-width:220px;border-radius:8px}}
@media (max-width:720px){{.kit{{grid-template-columns:1fr}}}}
.g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px}}.g div{{background:var(--code);border-radius:8px;padding:10px 12px;font-size:14px}}.g b{{color:var(--accent)}}.g i{{color:var(--amber);font-style:normal;font-weight:600}}
.ask ul{{list-style:none;padding-left:0}}.ask li{{border-left:4px solid var(--accent);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">019 · Science of Taste No. 2 · Emma · Isometric diorama · 22.0 s · 12.5 credits (1 MiniMax clip)</p>
<h1>Why do bartenders crack <span>eggs into cocktails?</span></h1>
<p class="m">The finished reel with your hook H5 and the approved script. Every image is a free web-UI generation; download IDs are in credits.md.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" poster="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" src="data:video/mp4;base64,{b64(os.path.join(D, 'final-720.mp4'))}"></video>
<div style="display:grid;gap:10px"><h2>The run of the reel</h2><ol>
<li><b>Hook:</b> an isometric diorama: a cracked egg drips its white into a coupe. WHY EGGS IN COCKTAILS? reads on frame 0.</li>
<li><b>Twist:</b> the camera dives to the white falling into the glass, yolk held back: ONLY THE WHITE, then TASTE ≈ 0.</li>
<li><b>BUT (peak 1):</b> a shaker drops on the bar and shakes hard; cut to a magnifier: PROTEINS UNWIND + TINY AIR BUBBLES.</li>
<li><b>So:</b> the shaker pours the sour, the foam cap rises: SILKY FOAM; cut to the finished sour: SOFTER LEMON BITE.</li>
<li><b>How-to (save):</b> two tins: 1 · NO ICE, then 2 · ICE.</li>
<li><b>Button (the biggest moment):</b> the foamy Whiskey Sour drops on the bar: You never taste the egg. YOU FEEL IT. Logo and clink.</li></ol></div></section>
<section class="card"><h2>Quality checks</h2><div class="g">
<div><b>PASS</b> · format, length, no dark frames</div><div><b>PASS</b> · loudness −14 LUFS, true peak −1.9 dBTP</div>
<div><b>PASS</b> · narration always on top: music ~17 dB under the voice, no pumping (AU7)</div><div><b>PASS</b> · sound arc: a dip before the button, the loudest moment on it</div>
<div><b>PASS</b> · the picture changes every ≤ 1.75 s</div><div><b>PASS</b> · transcript matches the script (100 %)</div>
<div><b>PASS</b> · voice contrast (pitch contour widened, same voice)</div><div><i>WAIVED</i> · hook ends 2.38 s (your H5)</div>
<div><b>8.5 / 10 PASS</b> · independent finished-reel review: 7.9 → 8.5 + polish</div></div></section>
<section class="card"><h2>Publish kit</h2><div class="kit"><div style="display:grid;gap:10px">
<p class='m'><b>Caption</b></p><pre>{rd('delivery/caption.txt')}</pre>
<p class='m'><b>First comment (sources; pin it in the app)</b></p><pre>{rd('delivery/pinned-comment.txt')}</pre></div>
<div style="display:grid;gap:8px"><p class='m'><b>Cover</b> (1.2 s: the hook on the egg)</p><img src="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" alt="Cover: an isometric egg dripping its white into a coupe under WHY EGGS IN COCKTAILS?"></div></div></section>
<section class="card"><h2>Things you should know</h2><ul>
<li><b>The pour is now a real clip.</b> Kling failed 5 times today (all refunded), so on your call it was made with MiniMax H3 Max (12.5 credits): the shaker pours and the foam cap rises, then the cut to the finished sour on "softens".</li>
<li><b>Raw egg:</b> one line in the caption only (fresh or carton egg white); nothing in the video.</li>
<li><b>Slot:</b> the queue is full to Thu 12 Nov, so this would go out <b>Fri 13 Nov at 19:00 Lisbon</b>.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve the delivery?</b></li><li><b>Queue it for Fri 13 Nov 19:00?</b> (reply “post / yes”)</li></ul></section>
</div>"""
open(os.path.join(D, "delivery.html"), "w").write(page); print(len(page))
