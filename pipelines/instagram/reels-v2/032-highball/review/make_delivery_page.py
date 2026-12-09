#!/usr/bin/env python3
"""Builds review/delivery.html: owner delivery approval for 032 (the finished reel, gates, review history, publish kit, slot)."""
import base64, html, os
D = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(D)
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
rd = lambda p: html.escape(open(os.path.join(EP, p)).read().strip())
page = f"""<title>Gin Tonic Delivery</title>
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
<header style="display:grid;gap:6px"><p class="ey">032 · Basics No. 4 (ratio) · Kokoro af_heart · Flat-vector · 23.0 s · 17 paid images</p>
<h1>Most Gin &amp; Tonics are <span>poured wrong.</span></h1>
<p class="m">The finished reel with the approved hook (H6) and v2 script. Images are paid MCP Seedream 4.5 stills (17 credits: 13 + 2 + 2 across two independent reviews); IDs are in credits.md.</p></header>
<section class="card vid"><video controls playsinline preload="metadata" poster="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" src="data:video/mp4;base64,{b64(os.path.join(D, 'final-720.mp4'))}"></video>
<div style="display:grid;gap:10px"><h2>The run of the reel</h2><ol>
<li><b>0–1.7 s hook:</b> frame 0 shows the error: a visible tall gin layer under a thin tonic band, red GIN bracket from frame 0; MOST G&amp;Ts ARE / POURED WRONG.</li>
<li><b>s02 the ratio:</b> the G&amp;T; 1 GIN shows with "The right pour", then 2–3 TONIC on the spoken "two or three"; "1 : 2–3".</li>
<li><b>s03 why (peak 1):</b> TOO STRONG lands with its glass, WATERY arrives with its glass; the right glass eases into the middle with "1 : 2–3 ✓", "1 : 2–3 ✓".</li>
<li><b>s04 ice:</b> a clear tall glass packed to the rim with ice; GLASS FULL OF ICE, COLD.</li>
<li><b>s05 the pour (peak 2):</b> the whole gin bottle pours a blue stream and a gin layer settles at the bottom; from ~15 s tonic runs down the inside wall and the level rises smoothly with bright rising bubbles; GIN FIRST, TONIC, SLOWLY.</li>
<li><b>s06 button:</b> lime lands on the rim, the 1 : 2–3 bracket returns, then its own end card: the logo at 560 px, centred, fading in right after the last word with the sonic logo.</li></ol></div></section>
<section class="card"><h2>Quality checks</h2><div class="g">
<div><b>PASS</b> · format, length 23.0 s, no dark frames</div><div><b>PASS</b> · loudness −14 LUFS, true peak −1.6 dBTP</div>
<div><b>PASS</b> · narration on top (AU7): music ≥ 12.8 dB under, p95 18.4</div><div><b>PASS</b> · sound arc + voice (AU1–AU6, VA1–VA5)</div>
<div><b>PASS</b> · picture changes (P1)</div><div><b>PASS</b> · transcript matches the script (WER 1.4 %)</div></div></section>
<section class="card"><h2>Publish kit</h2><div class="kit"><div style="display:grid;gap:10px">
<p class='m'><b>Caption</b></p><pre>{rd('delivery/caption.txt')}</pre>
<p class='m'><b>First comment (sources; pin it in the app)</b></p><pre>{rd('delivery/pinned-comment.txt')}</pre></div>
<div style="display:grid;gap:8px"><p class='m'><b>Cover</b> (1.0 s: the hook)</p><img src="data:image/jpeg;base64,{b64(os.path.join(D, 'cover-sm.jpg'))}" alt="Cover frame of the reel"></div></div></section>
<section class="card"><h2>Things you should know</h2><ul><li><b>Not queued or published.</b> It posts as a Trial Reel with the performance switch on once you say so.</li><li><b>Nobody has listened yet:</b> please play it with sound.</li><li><b>Known weak spots:</b> pour streams below the bottle's own stream and the bubbles are code motion on the real glass. Rebuilt after two independent reviews (7.6, 8.0): all 18 fixes applied.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve the delivery?</b></li><li><b>Queue it?</b> (reply “post / yes”)</li></ul></section>
</div>"""
open(os.path.join(D, "delivery.html"), "w").write(page); print(len(page))
