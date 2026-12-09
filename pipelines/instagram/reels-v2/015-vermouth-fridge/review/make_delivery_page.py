#!/usr/bin/env python3
"""Builds review/delivery.html: owner delivery approval for 015 (the finished reel, gates, review history, publish kit, slot)."""
import base64, html, os
D = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(D)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
rd = lambda p: html.escape(open(os.path.join(EP, p)).read().strip())
page = f"""<title>Vermouth Fridge Delivery</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#EFE6D6;--panel:#F8F2E8;--fg:#151313;--muted:#5E554B;--accent:#C9281F;--olive:#3F6B4A;--ochre:#B07A1C;--line:#DED2BF;--shadow:0 2px 0 #D5C7B2;--code:#F1E8DA}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1E1813;--panel:#28201A;--fg:#F3E9DC;--muted:#B9A792;--accent:#E8775A;--olive:#A6C27A;--ochre:#E7AE52;--line:#3B3027;--shadow:0 2px 0 #120E0B;--code:#30261E;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1E1813;--panel:#28201A;--fg:#F3E9DC;--muted:#B9A792;--accent:#E8775A;--olive:#A6C27A;--ochre:#E7AE52;--line:#3B3027;--shadow:0 2px 0 #120E0B;--code:#30261E;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,44px)/1.1 Archivo,system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
h2{{margin:0;font:800 21px/1.2 Archivo,system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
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
<header style="display:grid;gap:6px"><p class="ey">015 · Myth / tip · am_michael · Editorial collage · 25.6 s · 0 credits</p>
<h1>Stop storing vermouth <span>like whiskey.</span></h1>
<p class="m">The finished reel with your hook H5, the am_michael voice and the collage look. Every image is a free web-UI generation, and every download ID is in credits.md.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" poster="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" src="data:video/mp4;base64,{b64(os.path.join(D, 'final-720.mp4'))}"></video>
<div style="display:grid;gap:10px"><h2>The run of the reel</h2><ol>
<li><b>Hook:</b> a torn photo of a whiskey shelf with the vermouth in the gap. STOP STORING VERMOUTH LIKE WHISKEY, and a red ✕ lands on it on “whiskey”.</li>
<li><b>Why:</b> the vermouth next to a white-wine glass: WINE · + HERBS · + A LITTLE ALCOHOL.</li>
<li><b>So:</b> an opened wine bottle with its cork out: STALE.</li>
<li><b>Proof:</b> TEST KITCHEN. The shelf comes back, FLAT lands, then 1 MONTH.</li>
<li><b>Peak 1:</b> a vintage fridge swings open: 2 MONTHS.</li>
<li><b>The rule (the biggest moment):</b> the vermouth drops inside the fridge: OPEN → FRIDGE.</li>
<li><b>Button:</b> a Martini with the vermouth beside it: BLAME THE VERMOUTH ✓, NOT THE GIN, then the logo and the clink.</li></ol></div></section>
<section class="card"><h2>Quality checks</h2><div class="g">
<div><b>PASS</b> · format, length, no dark frames</div><div><b>PASS</b> · loudness −14 LUFS, true peak −2 dBTP</div>
<div><b>PASS</b> · the hook lands at 1.82 s</div><div><b>PASS</b> · sound arc: a dip before the rule, the loudest moment on the rule</div>
<div><b>PASS</b> · the picture changes at least every 2.5 s</div><div><b>PASS</b> · transcript matches the script (100 %)</div>
<div><b>8.7 / 10 PASS</b> · independent finished-reel review: 7.4 → 8.1 → 8.7 PASS</div></div></section>
<section class="card"><h2>Publish kit</h2><div class="kit"><div style="display:grid;gap:10px">
<p class='m'><b>Caption</b></p><pre>{rd('delivery/caption.txt')}</pre>
<p class='m'><b>First comment (sources; pin it in the app)</b></p><pre>{rd('delivery/pinned-comment.txt')}</pre></div>
<div style="display:grid;gap:8px"><p class='m'><b>Cover</b> (1.7 s: the ✕ on the vermouth)</p><img src="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" alt="Cover: a torn photo of a whiskey shelf with the vermouth crossed out under STOP STORING VERMOUTH LIKE WHISKEY"></div></div></section>
<section class="card"><h2>Things you should know</h2><ul>
<li><b>The test used dry vermouth.</b> That's why the button names the Martini, and the caption says so.</li>
<li><b>Slot:</b> the queue is full to Sat 7 Nov, so this would go out <b>Sun 8 Nov at 19:00 Lisbon</b>.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve the delivery?</b></li><li><b>Queue it for Sun 8 Nov 19:00?</b> (reply “post / yes”)</li></ul></section>
</div>"""
open(os.path.join(D, "delivery.html"), "w").write(page); print(len(page))
