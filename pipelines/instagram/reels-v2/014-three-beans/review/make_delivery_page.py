#!/usr/bin/env python3
"""Builds review/delivery.html: owner delivery approval for 014 (the finished reel, gates, review history, publish kit, slot)."""
import base64, html, os
D = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(D)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
rd = lambda p: html.escape(open(os.path.join(EP, p)).read().strip())
page = f"""<title>Three Beans Delivery</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F3EEF2;--panel:#FCF9FB;--fg:#1A1420;--muted:#62566B;--accent:#D4263A;--olive:#2F7D6A;--ochre:#B8740F;--line:#E3D8E1;--shadow:0 2px 0 #DCCFD8;--code:#F1E9EF}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#16121B;--panel:#201A27;--fg:#F4ECF0;--muted:#B2A4B9;--accent:#FF5266;--olive:#6FD3B6;--ochre:#FFB547;--line:#342A3D;--shadow:0 2px 0 #0B080E;--code:#2A2232;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#16121B;--panel:#201A27;--fg:#F4ECF0;--muted:#B2A4B9;--accent:#FF5266;--olive:#6FD3B6;--ochre:#FFB547;--line:#342A3D;--shadow:0 2px 0 #0B080E;--code:#2A2232;color-scheme:dark}}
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
<header style="display:grid;gap:6px"><p class="ey">014 · Bar rituals No. 1 · NEW look: Neon at night · NEW voice: Kokoro bm_george · 20.8 s · 0 credits</p>
<h1>Why three beans <span>on an Espresso Martini?</span></h1>
<p class="m">The finished reel, with your question hook and the bm_george voice. Every image is free (Seedream in the web UI, Unlimited), and no clips were used.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" poster="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" src="data:video/mp4;base64,{b64(os.path.join(D, 'final-720.mp4'))}"></video>
<div style="display:grid;gap:10px"><h2>The run of the reel</h2><ol>
<li><b>Hook (0–2 s):</b> a neon-lit Espresso Martini on a dark Florence bar, with the question buzzing on: WHY 3 BEANS? ON AN ESPRESSO MARTINI.</li>
<li><b>Proof:</b> the camera punches in on the beans on “official”, with the tag OFFICIAL RECIPE: 3 BEANS. On “Italians” a sambuca shot with three beans drops onto the bar: ITALY: SAMBUCA, 3 BEANS.</li>
<li><b>Peak 1:</b> the shot fills the frame under CON LA MOSCA, and a neon housefly buzzes in and lands on the rim: = WITH THE FLY.</li>
<li><b>The turn:</b> a short dip in the music, then a close-up of the Martini's foam: IN YOUR ESPRESSO MARTINI → 3 BEANS = 3 WISHES.</li>
<li><b>Peak 2:</b> each bean glows on its word, HEALTH, WEALTH, HAPPINESS, as the music swells to full.</li>
<li><b>Button:</b> the Martini again, with its beans lit: 3 BEANS, ONE WISH EACH. Then the logo and the clink.</li></ol></div></section>
<section class="card"><h2>Quality checks</h2><div class="g">
<div><b>PASS</b> · format, length, no dark frames</div><div><b>PASS</b> · loudness −13.8 LUFS, true peak −2.0 dBTP</div>
<div><b>PASS</b> · sound arc: a dip before the turn (the music keeps playing), the loudest moment on “happiness”</div><div><b>PASS</b> · the turn is voiced lower than the rest</div>
<div><b>PASS</b> · the picture changes at least every 2.5 s (37 % of the reel is changing)</div><div><b>PASS</b> · transcript matches the script (98 %)</div>
<div><b>8.6 / 10 PASS</b> · independent finished-reel review</div><div><b>Exception</b> · the hook ends at 2.1 s (7 words): your question hook, read as fast as it can go before “Why” starts to sound like “Buy”</div></div>
<p class="m">The independent review took four rounds: 7.4, 8.0, 8.2, then 8.6. What changed along the way:</p>
<ul>
<li>The first fly came out as a bee, and the second still had stripes. The third is a proper housefly, and it lands on the glass.</li>
<li>A red neon heartbeat sign was off-topic. It's now a neon coffee bean, placed clear of all the text.</li>
<li>The glow on the beans looked like drawn circles at first. It's now soft light, and the beans keep their texture.</li>
<li>Peak 1 was too quiet next to the voice, and the closing line was briefly louder than the reveal. Both are fixed.</li>
<li>One phrase had no caption. That's fixed.</li></ul></section>
<section class="card"><h2>Publish kit</h2><div class="kit"><div style="display:grid;gap:10px">
<p class='m'><b>Caption</b></p><pre>{rd('delivery/caption.txt')}</pre>
<p class='m'><b>First comment (sources; pin it in the app)</b></p><pre>{rd('delivery/pinned-comment.txt')}</pre></div>
<div style="display:grid;gap:8px"><p class='m'><b>Cover</b> (1.0 s: the hook frame)</p><img src="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" alt="Cover: a neon-lit Espresso Martini under WHY 3 BEANS? ON AN ESPRESSO MARTINI"></div></div>
<p class="m">The alt text and the experiment card are in delivery/.</p></section>
<section class="card"><h2>Things you should know</h2><ul>
<li><b>Please listen to “mosca”.</b> I set the voice to say it the Italian way, “MOSS-kah”, but the speech-to-text check still writes “Moscow”. If it sounds like the city to you, I'll change it.</li>
<li><b>One wording change from the script you approved:</b> the line now says “they are wishes” instead of “they're wishes”. Under the music, “they're wishes” was heard as “their wish is”.</li>
<li><b>Small things still open:</b> two captions cross the glassware for about a second each, with a dark backing so they stay readable. The neon sign is cut off at the right edge during the camera pushes.</li>
<li><b>Slot:</b> the queue runs to Fri 6 Nov, so this would go out <b>Sat 7 Nov at 19:00 Lisbon</b>.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve the delivery?</b></li><li><b>Queue it for Sat 7 Nov 19:00?</b> (reply “post / yes”)</li></ul></section>
</div>"""
open(os.path.join(D, "delivery.html"), "w").write(page); print(len(page))
