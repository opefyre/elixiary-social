#!/usr/bin/env python3
"""Builds review/delivery.html: owner delivery approval for 020 (the finished reel, gates, review history, publish kit, slot)."""
import base64, html, os, sys
D = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(D)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
REVIEW = sys.argv[1]   # the review history, e.g. "7.6 → 8.8 / 10 PASS"
rd = lambda p: html.escape(open(os.path.join(EP, p)).read().strip())
page = f"""<title>Tequila Cactus Delivery</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#EFE6D0;--panel:#F7F0E1;--fg:#2A2420;--muted:#6E6052;--accent:#9E1F1A;--olive:#4E6B3A;--ochre:#B07A1C;--line:#DCCFB4;--shadow:0 2px 0 #D8CAB0;--code:#F2E9D6}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1B1714;--panel:#24201B;--fg:#EFE6D6;--muted:#B8A994;--accent:#E0675D;--olive:#9DBF86;--ochre:#E2B05E;--line:#3A332B;--shadow:0 2px 0 #100D0B;--code:#2C2620;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1B1714;--panel:#24201B;--fg:#EFE6D6;--muted:#B8A994;--accent:#E0675D;--olive:#9DBF86;--ochre:#E2B05E;--line:#3A332B;--shadow:0 2px 0 #100D0B;--code:#2C2620;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,44px)/1.1 'Playfair Display',system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
h2{{margin:0;font:800 21px/1.2 'Playfair Display',system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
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
<header style="display:grid;gap:6px"><p class="ey">020 · Bar truths No. 2 (myth-bust) · af_heart · Botanical engraving · 22.2 s · 0 credits</p>
<h1>Stop calling tequila <span>cactus juice.</span></h1>
<p class="m">The finished reel with your hook H2 and the approved script v2.1. Every image is a free web-UI generation (the paper is reused from 009), and every download ID is in credits.md. No clips.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" poster="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" src="data:video/mp4;base64,{b64(os.path.join(D, 'final-720.mp4'))}"></video>
<div style="display:grid;gap:10px"><h2>The run of the reel</h2><ol>
<li><b>Hook:</b> an engraved saguaro under STOP CALLING IT CACTUS JUICE. A red ✕ is inked over it on “cactus”.</li>
<li><b>The truth and the twist (peak 1):</b> the blue agave inks in beside it. On “different” a red ≠ stamps between them: NOT THE SAME FAMILY.</li>
<li><b>Seven years:</b> the agave alone with ~7 YEARS. On “cut” it is lifted away, and the heart drops in: “The heart”.</li>
<li><b>90 kg:</b> the heart lifts and lands with a heavy thud: UP TO 90 KG. Then it shrinks into the oven, the first of four steps.</li>
<li><b>How it becomes tequila:</b> four small engravings ink in one per word (oven, stone wheel, vat, copper still), and the camera moves to each.</li>
<li><b>Button (the biggest moment):</b> the crossed-out cactus beside a shot of tequila. “Cactus juice?” is struck through, ~7 YEARS / OF AGAVE lands in the biggest type of the reel, and the agave slides in beside the glass. Then the logo and the clink.</li></ol></div></section>
<section class="card"><h2>Quality checks</h2><div class="g">
<div><b>PASS</b> · format, length, no dark frames</div><div><b>PASS</b> · loudness −14 LUFS, true peak −2.5 dBTP</div>
<div><b>PASS</b> · the hook lands at 1.95 s</div><div><b>PASS</b> · sound arc: a lift into the twist, a dip before the button, the loudest moment on the button</div>
<div><b>PASS</b> · the picture changes at least every 2.0 s</div><div><b>PASS</b> · transcript matches the script (100 %)</div>
<div><b>{REVIEW}</b> · independent finished-reel review</div></div></section>
<section class="card"><h2>Publish kit</h2><div class="kit"><div style="display:grid;gap:10px">
<p class='m'><b>Caption</b></p><pre>{rd('delivery/caption.txt')}</pre>
<p class='m'><b>First comment (sources; pin it in the app)</b></p><pre>{rd('delivery/pinned-comment.txt')}</pre></div>
<div style="display:grid;gap:8px"><p class='m'><b>Cover</b> (the crossed-out cactus)</p><img src="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" alt="Cover: an engraved cactus with a red ✕ under STOP CALLING IT CACTUS JUICE"></div></div></section>
<section class="card"><h2>Things you should know</h2><ul>
<li><b>One line changed after your approval:</b> with H2 the next line originally read “it looks like <i>one</i>”, which no longer pointed at a cactus. It now says “it looks like a cactus, but it's a different family”. The facts are the same.</li>
<li><b>The caption carries the send:</b> “Send this to the friend who still calls it cactus juice.” Sources go in the first comment.</li>
<li><b>The agave heart looks a bit like an artichoke</b> in the engraving style, so it's labelled “The heart” on screen.</li>
<li><b>Slot:</b> Wed 11 Nov at 19:00 Lisbon, the one open day in the queue.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve the delivery?</b></li><li><b>Queue it for Wed 11 Nov 19:00?</b> (reply “post / yes”)</li></ul></section>
</div>"""
open(os.path.join(D, "delivery.html"), "w").write(page); print(len(page))
