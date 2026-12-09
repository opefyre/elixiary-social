#!/usr/bin/env python3
"""Builds review/delivery.html: owner delivery approval for 025 (the finished reel, gates, review history, publish kit, slot)."""
import base64, html, os
D = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(D)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
rd = lambda p: html.escape(open(os.path.join(EP, p)).read().strip())
page = f"""<title>Dark Rum Delivery</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F4E9D8;--panel:#FBF4EA;--fg:#1a120c;--muted:#6B5644;--accent:#A8441F;--olive:#6F7F36;--ochre:#C98A2B;--line:#E2D6C3;--shadow:0 2px 0 #D9CBB4;--code:#F1E6D3}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1D1915;--panel:#26211C;--fg:#F1E8DA;--muted:#B3A391;--accent:#E07656;--olive:#A9BA6A;--ochre:#E2AC55;--line:#3A322A;--shadow:0 2px 0 #14110E;--code:#2E2822;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1D1915;--panel:#26211C;--fg:#F1E8DA;--muted:#B3A391;--accent:#E07656;--olive:#A9BA6A;--ochre:#E2AC55;--line:#3A322A;--shadow:0 2px 0 #14110E;--code:#2E2822;color-scheme:dark}}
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
<header style="display:grid;gap:6px"><p class="ey">011 · Bar truths No. 1 · claymation · new voice (bf_isabella) · 26.9 s · 0 credits</p>
<h1>Dark rum is a <span>made-up category.</span></h1>
<p class="m">The finished reel, with your hook H5, the new voice and the approved script.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" poster="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" src="data:video/mp4;base64,{b64(os.path.join(D, 'final-720.mp4'))}"></video>
<div style="display:grid;gap:10px"><h2>The run of the reel</h2><ol>
<li><b>Hook:</b> a dark clay rum bottle on a miniature bar, and the tag NO LEGAL DEFINITION.</li>
<li><b>The law:</b> a blank law book and three identical bottles (clear, gold, dark), all tagged RUM ✓. COLOUR? NOT IN THE LAW, then “So what makes a rum dark?”</li>
<li><b>The belief:</b> the tags 1 YEAR? · 3 YEARS? · 8 YEARS? under DARKER = OLDER?</li>
<li><b>Peak 1:</b> the cap comes off the clear bottle, caramel pours into the neck, and the same bottle turns amber-brown from the bottom up. Then “In the US, the label doesn't have to say”.</li>
<li><b>Peak 2, the reveal:</b> YOUNG on the dark bottle, and a stamp slams 3 YEARS OLD onto the clear one under COLOUR ≠ AGE.</li>
<li><b>Do this:</b> a magnifier over the label reading AGED 3 YEARS, with IGNORE THE COLOUR. CHECK THE AGE.</li>
<li><b>Button:</b> the dark bottle alone with its tag, the same as frame 0, then the logo and the sonic clink.</li></ol></div></section>
<section class="card"><h2>Quality checks</h2><div class="g">
<div><b>PASS</b> · format, length, no dark frames</div><div><b>PASS</b> · loudness −14.1 LUFS, true peak −1.8 dBTP</div>
<div><b>PASS</b> · sound arc: a dip before the reveal, the loudest moment at the reveal</div><div><b>PASS</b> · the reveal line is voiced lower than the rest</div>
<div><b>PASS</b> · the picture changes at least every 2.75 s (41 % of the reel is changing)</div><div><b>PASS</b> · transcript matches the script (100 %)</div>
<div><b>8.6 / 10 PASS</b> · independent finished-reel review</div></div>
<p class="m">The independent review needed three rounds: 7.8, then 8.3, then 8.6. The first version dripped the caramel onto a capped bottle and then swapped in a different bottle, the stamp floated, the magnifier missed the age, and the ending double-exposed. All of that is fixed. The first claymation images also came with clay people, including a bartender who looked like a famous existing character, so I regenerated them with no figures.</p></section>
<section class="card"><h2>Publish kit</h2><div class="kit"><div style="display:grid;gap:10px">
<p class='m'><b>Caption</b></p><pre>{rd('delivery/caption.txt')}</pre>
<p class='m'><b>First comment (sources; pin it in the app)</b></p><pre>{rd('delivery/pinned-comment.txt')}</pre></div>
<div style="display:grid;gap:8px"><p class='m'><b>Cover</b> (1.55 s: the red X)</p><img src="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" alt="Cover: a paper Negroni with a red paper X under NO NEGRONI BEFORE SUNSET"></div></div>
<p class="m">Alt text and the experiment card are in delivery/. The hashtag sizes aren't checked in the app yet.</p></section>
<section class="card"><h2>Things you should know</h2><ul>
<li><b>Fixed: “In the US” at 0:12.</b> The S was missing. My pause trim had cut the soft “s” sound, not silence. It now uses the untrimmed take, and the transcript matches the script word for word.</li>
<li><b>Small things still open</b> (the reviewer's nice-to-haves): the caramel dispenser's body runs off the top edge, and the dark bottle is solid black clay rather than glass.</li>
<li><b>Slot:</b> the queue runs to Wed 4 Nov, so this would go out <b>Thu 5 Nov at 19:00 Lisbon</b>.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve the delivery?</b></li><li><b>Queue it for Thu 5 Nov 19:00?</b> (reply “post / yes”)</li></ul></section>
</div>"""
open(os.path.join(D, "delivery.html"), "w").write(page); print(len(page))
