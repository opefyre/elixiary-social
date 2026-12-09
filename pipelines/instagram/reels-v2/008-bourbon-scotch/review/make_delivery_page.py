#!/usr/bin/env python3
"""Builds review/delivery.html: owner delivery approval for 008 (the finished reel, gates, review history, publish kit, slot)."""
import base64, html, os, sys
D = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(D)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
REVIEW = sys.argv[1]   # the review history, e.g. "7.6 → 8.8 / 10 PASS"
rd = lambda p: html.escape(open(os.path.join(EP, p)).read().strip())
page = f"""<title>Bourbon Scotch Delivery</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F6E3DA;--panel:#FCF1EB;--fg:#3A2620;--muted:#7A5E54;--accent:#3E5C8A;--olive:#4F7A5A;--ochre:#C98A2B;--line:#EBCFC2;--shadow:0 3px 0 #E7C2B2;--code:#F6E5DC}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1E1614;--panel:#281D1A;--fg:#F5E6DF;--muted:#C4A99E;--accent:#8FB0E3;--olive:#93C9A0;--ochre:#E7B25E;--line:#3D2D28;--shadow:0 3px 0 #120D0B;--code:#33241F;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1E1614;--panel:#281D1A;--fg:#F5E6DF;--muted:#C4A99E;--accent:#8FB0E3;--olive:#93C9A0;--ochre:#E7B25E;--line:#3D2D28;--shadow:0 3px 0 #120D0B;--code:#33241F;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,44px)/1.1 Fredoka,system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
h2{{margin:0;font:800 21px/1.2 Fredoka,system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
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
<header style="display:grid;gap:6px"><p class="ey">008 · What's the difference? No. 2 · Emma · Soft 3D clay · 24.7 s · 0 credits</p>
<h1>Scotch can't exist <span>without bourbon.</span></h1>
<p class="m">The finished reel with your hook H1 and the approved script v2.1, in the series voice and look. Every image is a free web-UI generation, and every download ID is in credits.md. No clips.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" poster="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" src="data:video/mp4;base64,{b64(os.path.join(D, 'final-720.mp4'))}"></video>
<div style="display:grid;gap:10px"><h2>The run of the reel</h2><ol>
<li><b>Hook:</b> a clay Scotch bottle climbing out of an open bourbon barrel, under SCOTCH CAN'T EXIST WITHOUT BOURBON.</li>
<li><b>Proof:</b> ten little barrels pop in and nine turn amber: 9 IN 10 · HELD BOURBON.</li>
<li><b>Why:</b> a brand-new barrel, charred black inside: BY LAW · BRAND-NEW · CHARRED.</li>
<li><b>So:</b> USED ONCE, then a clay ship carries barrels → SCOTLAND.</li>
<li><b>Peak 1 (the turn):</b> a used barrel lands in the held gap. On “ages” it opens with the Scotch bottle inside: SCOTCH · NO NEW-BARREL RULE.</li>
<li><b>Why it matters:</b> a glass of Scotch: UP TO 70% · OF THE TASTE.</li>
<li><b>Reveal (the biggest moment):</b> the frame-0 barrel and the glass side by side: YOUR SCOTCH = BOURBON'S BARREL. The music swells, then the logo and the clink.</li></ol></div></section>
<section class="card"><h2>Quality checks</h2><div class="g">
<div><b>PASS</b> · format, length, no dark frames</div><div><b>PASS</b> · loudness −14 LUFS, true peak −2 dBTP</div>
<div><b>PASS</b> · the hook lands at 1.94 s</div><div><b>PASS</b> · sound arc: a dip before the reveal, the loudest moment on the reveal</div>
<div><b>PASS</b> · the picture changes at least every 2.5 s</div><div><b>PASS</b> · transcript matches the script (100 %)</div>
<div><b>{REVIEW}</b> · independent finished-reel review</div></div></section>
<section class="card"><h2>Publish kit</h2><div class="kit"><div style="display:grid;gap:10px">
<p class='m'><b>Caption</b></p><pre>{rd('delivery/caption.txt')}</pre>
<p class='m'><b>First comment (sources; pin it in the app)</b></p><pre>{rd('delivery/pinned-comment.txt')}</pre></div>
<div style="display:grid;gap:8px"><p class='m'><b>Cover</b> (the hook frame)</p><img src="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" alt="Cover: a clay Scotch bottle climbing out of a bourbon barrel under SCOTCH CAN'T EXIST WITHOUT BOURBON"></div></div></section>
<section class="card"><h2>Things you should know</h2><ul>
<li><b>No Kling clip.</b> You didn't mention it, so the hook uses a slow push and a kick on “bourbon” (0 credits).</li>
<li><b>The hook is a deliberate exaggeration.</b> Line 2 pays it straight away with the real figure, nine in ten. The caption keeps the “some say” on the 70%.</li>
<li><b>Slot:</b> the queue is full to Sun 8 Nov, so this would go out <b>Mon 9 Nov at 19:00 Lisbon</b>.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve the delivery?</b></li><li><b>Queue it for Mon 9 Nov 19:00?</b> (reply “post / yes”)</li></ul></section>
</div>"""
open(os.path.join(D, "delivery.html"), "w").write(page); print(len(page))
