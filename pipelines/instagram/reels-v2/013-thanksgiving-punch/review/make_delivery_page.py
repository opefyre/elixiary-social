#!/usr/bin/env python3
"""Builds review/delivery.html: owner delivery approval for 013 (the finished reel, gates, review history, publish kit, slot)."""
import base64, html, os
D = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(D)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
rd = lambda p: html.escape(open(os.path.join(EP, p)).read().strip())
page = f"""<title>Thanksgiving Punch Delivery</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F6EEE2;--panel:#FCF7EF;--fg:#2A1C12;--muted:#6E5A47;--accent:#B5462A;--olive:#5E7A36;--ochre:#C9871F;--line:#E8DAC6;--shadow:0 2px 0 #DCC9AE;--code:#F3E8D8}}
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
<header style="display:grid;gap:6px"><p class="ey">013 · Seasonal party math · Emma · Cut-paper diorama · 22.9 s · script v4 · 1 Kling clip (7.5 credits)</p>
<h1>Never make rum punch for a crowd <span>unless you use this method.</span></h1>
<p class="m">Rebuilt on your approved v4: one plan, rum punch for a crowd. The method comes in cups straight after the hook, then what to buy, then the ice rule, and it ends on “nearly two drinks each for fifteen guests”.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" poster="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" src="data:video/mp4;base64,{b64(os.path.join(D, 'final-720.mp4'))}"></video>
<div style="display:grid;gap:10px"><h2>The run of the reel</h2><ol>
<li><b>Hook:</b> a paper punch bowl on a Thanksgiving table, with NEVER MAKE RUM PUNCH / FOR A CROWD / UNLESS YOU USE THIS METHOD and four tabs 1 · 2 · 3 · 4.</li>
<li><b>The method:</b> MEASURE IN CUPS. Lime, sugar syrup, rum and water land one by one, each with its cup tab, plus 1 CUP = 240 ML.</li>
<li><b>Shopping list:</b> ≈ 8 LIMES, and 3 CUPS ≈ 1 BOTTLE on the rum.</li>
<li><b>Peak 1 (the turn):</b> melting ice cubes fill the table and a big red ✕ stamps on them: ICE CUBES, MELT FAST → WATERY.</li>
<li><b>The fix:</b> the Kling pour over one big ice block, 1 BIG BLOCK ✓.</li>
<li><b>Peak 2:</b> a punch-in on the stream hitting the block as 10 CUPS lands, then ≈ 2 DRINKS EACH FOR 15.</li>
<li><b>Button:</b> SEND THIS TO WHOEVER IS HOSTING, the logo and the clink.</li></ol></div></section>
<section class="card"><h2>Quality checks</h2><div class="g">
<div><b>PASS</b> · format, length, no dark frames</div><div><b>PASS</b> · loudness −14 LUFS, true peak about −2 dBTP</div>
<div><b>PASS</b> · sound arc: a duck and swell on the ✕, the loudest moment on the pour</div><div><b>PASS</b> · line-to-line voice contrast; the reveal is voiced lower</div>
<div><b>PASS</b> · the picture changes at least every 1.25 s</div><div><b>PASS</b> · transcript matches the script (100 %)</div>
<div><b>8.6 / 10 PASS</b> · independent finished-reel review of v4 (7.9 → 8.6, then cleanups)</div><div><b>Exception</b> · the hook runs 3.2 s, your approved wording</div></div></section>
<section class="card"><h2>Publish kit</h2><div class="kit"><div style="display:grid;gap:10px">
<p class='m'><b>Caption</b></p><pre>{rd('delivery/caption.txt')}</pre>
<p class='m'><b>First comment (sources; pin it in the app)</b></p><pre>{rd('delivery/pinned-comment.txt')}</pre></div>
<div style="display:grid;gap:8px"><p class='m'><b>Cover</b> (1.0 s: the hook frame)</p><img src="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" alt="Cover: a cut-paper punch bowl under NEVER MAKE RUM PUNCH FOR A CROWD UNLESS YOU USE THIS METHOD"></div></div>
<p class="m">The alt text, the experiment card and the QA record are in delivery/ and qa/.</p></section>
<section class="card"><h2>Things you should know</h2><ul>
<li><b>Please listen to the ✕ at about 12.3 s.</b> Your balance rule keeps the stamp itself well under Emma, so the hit comes from a music duck and swell in the pause after “cubes.”. It measures level with her voice, not above it, so your ear decides.</li>
<li><b>The clip's bowl is cut glass, not paper.</b> Kling rendered it that way, and the pour reads clearly.</li>
<li><b>Season:</b> US Thanksgiving is Thu 26 Nov. The plan's window is 12–19 Nov.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve the delivery?</b></li><li><b>Which day?</b> Thu 12 Nov 19:00 Lisbon is the first open slot in the window. Reply “post / yes for …”.</li></ul></section>
</div>"""
open(os.path.join(D, "delivery.html"), "w").write(page); print(len(page))
