#!/usr/bin/env python3
"""Builds review/delivery.html: owner delivery approval for 025 (the finished reel, gates, review history, publish kit, slot)."""
import base64, html, os
D = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(D)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
rd = lambda p: html.escape(open(os.path.join(EP, p)).read().strip())
page = f"""<title>Mojito Mistakes Delivery</title>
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
<header style="display:grid;gap:6px"><p class="ey">012 · Why your drink hates you No. 1 · two voices (Emma + Sal) · 3D-cartoon bar · ~34 s · 0 credits</p>
<h1>Never smash the mint <span>in a Mojito.</span></h1>
<p class="m">The finished reel, with your hook H4 and both voices. The Kling clip wasn't needed: Sal's muddling pose with the camera shake and flying mint already sells it.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" poster="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" src="data:video/mp4;base64,{b64(os.path.join(D, 'final-720.mp4'))}"></video>
<div style="display:grid;gap:10px"><h2>The run of the reel</h2><ol>
<li><b>Hook:</b> a Mojito on the bar, a muddler smashes in and torn mint bursts out, with the tag BITTER.</li>
<li><b>The setup:</b> 3 MISTAKES, IN ORDER, with tags 1 MINT · 2 LIME · 3 SUGAR.</li>
<li><b>Sal</b> pounds mint, wild-eyed: “Smash that mint hard…”. Then a WRONG stamp, torn leaves tagged BITTER + GRASSY, and whole leaves under a gentle muddler: BRUISE, DON'T SHRED.</li>
<li><b>Lime:</b> fresh lime and a squeezer next to a dusty bottle with a red ✕. Sal, sheepish, holds the dusty bottle: SINCE SUMMER.</li>
<li><b>Sugar (peak 2):</b> sugar streams from the spoon onto the lime, then the ice comes in on “ice”: SUGAR → LIME → ICE.</li>
<li><b>Payoff:</b> Sal next to a Mojito with gritty sugar at the bottom, UNDISSOLVED. “So that's the crunchy bit at the bottom.”</li>
<li><b>Button:</b> the Mojito again, SEND THIS TO THE FRIEND WHOSE MOJITOS TASTE LIKE A LAWN, then the logo.</li></ol></div></section>
<section class="card"><h2>Quality checks</h2><div class="g">
<div><b>PASS</b> · format, length, no dark frames</div><div><b>PASS</b> · loudness −14.1 LUFS, true peak −1.8 dBTP</div>
<div><b>PASS</b> · sound arc: a dip before the reveal, the loudest moment at the reveal</div><div><b>PASS</b> · the reveal line is voiced lower than the rest</div>
<div><b>PASS</b> · the picture changes at least every 2.75 s (41 % of the reel is changing)</div><div><b>PASS</b> · transcript matches the script (100 %)</div>
<div><b>8.8 / 10 PASS</b> · independent finished-reel review</div></div>
<p class="m">The independent review needed three rounds: 7.4, then 8.4, then 8.8. The first version showed pictures that didn't match the words: no gentle press, a prop that looked like a baby bottle, no sugar going onto the lime, and floating ice. Five new free props fixed that. Sal's ElevenLabs voice also ran louder than Emma's, so his lines are brought down to match.</p></section>
<section class="card"><h2>Publish kit</h2><div class="kit"><div style="display:grid;gap:10px">
<p class='m'><b>Caption</b></p><pre>{rd('delivery/caption.txt')}</pre>
<p class='m'><b>First comment (sources; pin it in the app)</b></p><pre>{rd('delivery/pinned-comment.txt')}</pre></div>
<div style="display:grid;gap:8px"><p class='m'><b>Cover</b> (1.55 s: the red X)</p><img src="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" alt="Cover: a paper Negroni with a red paper X under NO NEGRONI BEFORE SUNSET"></div></div>
<p class="m">Alt text and the experiment card are in delivery/. The hashtag sizes aren't checked in the app yet.</p></section>
<section class="card"><h2>Things you should know</h2><ul>
<li><b>First two-voice reel:</b> it tests the plan's idea that a dialogue holds viewers better than narration alone. The experiment card compares watch time with the earlier reels.</li>
<li><b>Small things still open:</b> the dusty bottle partly sits behind the caption chips for about a second, and the torn-mint pile looks like whole leaves.</li>
<li><b>Slot:</b> the queue runs to Thu 5 Nov, so this would go out <b>Fri 6 Nov at 19:00 Lisbon</b>.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve the delivery?</b></li><li><b>Queue it for Fri 6 Nov 19:00?</b> (reply “post / yes”)</li></ul></section>
</div>"""
open(os.path.join(D, "delivery.html"), "w").write(page); print(len(page))
