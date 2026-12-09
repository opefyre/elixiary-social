#!/usr/bin/env python3
"""Builds review/delivery.html: owner delivery approval for 025 (the finished reel, gates, review history, publish kit, slot)."""
import base64, html, os
D = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(D)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
rd = lambda p: html.escape(open(os.path.join(EP, p)).read().strip())
page = f"""<title>Pick Your Mood Delivery</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F3EBDD;--panel:#FBF6EC;--fg:#2A211B;--muted:#6E5F52;--accent:#B5482F;--olive:#6F7F36;--ochre:#C98A2B;--line:#E2D6C3;--shadow:0 2px 0 #D9CBB4;--code:#F1E6D3}}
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
<header style="display:grid;gap:6px"><p class="ey">025 · Pick your mood No. 1 · first app reel · cut-paper diorama · 34.9 s · 0 credits</p>
<h1>Never drink Negroni <span>at noon.</span></h1>
<p class="m">The finished reel. It uses the hook, script, look and opening you approved, and everything after the opening is built the same way.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" poster="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" src="data:video/mp4;base64,{b64(os.path.join(D, 'final-720.mp4'))}"></video>
<div style="display:grid;gap:10px"><h2>The run of the reel</h2><ol>
<li><b>Hook:</b> the noon box, the Negroni and the red X on “noon”.</li>
<li><b>The pick:</b> five covered glasses with five moods, and a roulette bounce.</li>
<li><b>Sunny afternoon:</b> a Spritz on the terrace (MOSTLY BUBBLES, ICE).</li>
<li><b>Slow evening:</b> the camera finds the gin, vermouth and Campari bottles, then the Negroni (BITTER = SLOW).</li>
<li><b>Big night out:</b> the city at night, the Espresso Martini, vodka and espresso. The music lifts here.</li>
<li><b>Good news at midnight:</b> the French 75, Champagne and gin on a paper ledge. After a short pause, “named after a cannon”: a toy paper cannon fires confetti with a cork pop, the biggest sound in the reel. NAMED AFTER A WWI CANNON stays up for about 1.7 s.</li>
<li><b>Rainy night in:</b> the Hot Toddy, whisky and honey, and a paper kettle pours.</li>
<li><b>App:</b> a paper phone with the real elixiary.com page. “first snow, friends over” types into the mood box, then TELL ELIXIARY, IT MAKES YOUR DRINK and the logo with the sonic clink.</li></ol></div></section>
<section class="card"><h2>Quality checks</h2><div class="g">
<div><b>PASS</b> · format, length, no dark frames</div><div><b>PASS</b> · loudness −14.1 LUFS, true peak −1.8 dBTP</div>
<div><b>PASS</b> · sound arc: a dip before the reveal, the loudest moment at 70 % (the cannon)</div><div><b>PASS</b> · the reveal line is voiced lower than the rest</div>
<div><b>PASS</b> · the picture changes at least every 2.75 s (41 % of the reel is changing)</div><div><b>PASS</b> · transcript matches the script (99 %)</div>
<div><b>8.7 / 10 PASS</b> · independent finished-reel review</div></div>
<p class="m">The independent review needed three rounds: 7.3, then 8.2, then 8.7. In the first version the cannon reveal flashed by in under half a second, the midnight drinks floated over the roofs, the whisky label was broken and the captions sat over the website. All of that is fixed. Separately, I fixed a timing bug in the build engine (the picture ran 0.18 s behind the voice), and none of the queued reels had it.</p></section>
<section class="card"><h2>Publish kit</h2><div class="kit"><div style="display:grid;gap:10px">
<p class='m'><b>Caption</b></p><pre>{rd('delivery/caption.txt')}</pre>
<p class='m'><b>First comment (sources; pin it in the app)</b></p><pre>{rd('delivery/pinned-comment.txt')}</pre></div>
<div style="display:grid;gap:8px"><p class='m'><b>Cover</b> (1.55 s: the red X)</p><img src="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" alt="Cover: a paper Negroni with a red paper X under NO NEGRONI BEFORE SUNSET"></div></div>
<p class="m">Alt text and the experiment card are in delivery/. The hashtag sizes aren't checked in the app yet.</p></section>
<section class="card"><h2>Things you should know</h2><ul>
<li><b>Voice:</b> please judge “Spritz”, “Campari” and “Elixiary” by ear. The reveal line is voiced lower and slower on purpose.</li>
<li><b>What I didn't change:</b> the hook text NO NEGRONI BEFORE SUNSET, as you approved it on frame 0. The ending lands on the real app and the logo, not back on the opening frame.</li>
<li><b>Slot:</b> the daily queue ends on Tue 3 Nov, so this would go out <b>Wed 4 Nov at 19:00 Lisbon</b>, queued through your social-publisher.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve the delivery?</b></li><li><b>Queue it for Wed 4 Nov 19:00?</b> (reply “post / yes”)</li><li><b>Old Buffer skit drafts:</b> keep or clear? (still open)</li><li><b>Content Factory test:</b> run one after this, or skip?</li></ul></section>
</div>"""
open(os.path.join(D, "delivery.html"), "w").write(page); print(len(page))
