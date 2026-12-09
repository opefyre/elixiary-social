#!/usr/bin/env python3
"""Builds review/delivery.html (owner checkpoint: the finished reel + publish kit, prep only) from delivery/ and qa/."""
import base64, html, json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = lambda p: open(os.path.join(D, p)).read()
b64 = lambda p: base64.b64encode(open(os.path.join(D, p), "rb").read()).decode()
arc = json.load(open(os.path.join(D, "qa/arc.json"))); cr = json.load(open(os.path.join(D, "qa/change-rate.json")))
tr = json.load(open(os.path.join(D, "qa/transcript.json")))
kit = lambda k, title, f: f'<section class="card"><div class="row"><h2>{title}</h2><button class="cp" data-t="{k}">Copy</button></div><pre id="{k}">{html.escape(R(f).strip())}</pre></section>'
NOTES = R("qa/page-notes.html")
page = f"""<title>Dolly Martini Reel</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;800&family=Inter:wght@400;500;600&family=IBM+Plex+Mono&display=swap">
<style>
:root{{--bg:#FBF1E3;--panel:#FFFAF2;--fg:#1E273A;--muted:#5d6577;--accent:#D9772A;--line:#ecdcc6;--code:#f5e9d6}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#151b28;--panel:#1c2433;--fg:#f3ece1;--muted:#a8afbd;--accent:#F79A3E;--line:#2c3547;--code:#232c3d;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#151b28;--panel:#1c2433;--fg:#f3ece1;--muted:#a8afbd;--accent:#F79A3E;--line:#2c3547;--code:#232c3d;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.55 Inter,system-ui,sans-serif}}
.wrap{{max-width:1080px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(30px,6vw,50px)/1.02 'Plus Jakarta Sans',sans-serif;letter-spacing:-.02em;text-wrap:balance}}h1 span{{color:var(--accent)}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.grid{{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:22px;align-items:start}}.col{{display:grid;gap:18px;min-width:0}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px;display:grid;gap:10px;min-width:0}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:10px}}
h2{{margin:0;font:800 19px/1.15 'Plus Jakarta Sans',sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
video{{width:100%;aspect-ratio:9/16;background:#000;border-radius:10px}}img{{width:100%;border-radius:10px;display:block}}
pre{{margin:0;white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.55 'IBM Plex Mono',monospace;background:var(--code);border-radius:8px;padding:12px}}
button.cp{{font:600 13px Inter,sans-serif;border:1px solid var(--line);background:var(--bg);color:var(--fg);border-radius:20px;padding:6px 14px;cursor:pointer}}
ul{{margin:0;padding-left:18px}}li{{margin:3px 0}}
@media (max-width:760px){{.grid{{grid-template-columns:1fr}}}}
</style>
<div class="wrap">
<header style="display:grid;gap:8px"><p class="ey">005 · v3: "tea" at 0:14 = your take G · experiment program · Famous drinks No. 1 · Aperitivo poster · voice A (Heart) · 48 s · for delivery approval + publish kit (prep only)</p><h1>Vodka, tea and <span>pickle juice</span></h1></header>
<div class="grid">
<div class="col"><section class="card"><video controls playsinline preload="metadata" src="data:video/mp4;base64,{b64('review/final-720.mp4')}"></video><p class="m">Sound on. 720p review copy; delivery file: delivery/final.mp4 (1080×1920).</p></section>
<section class="card"><h2>Cover</h2><img src="data:image/jpeg;base64,{b64('delivery/cover.jpg')}" alt="Cover: tea poured over ice beside vodka and a jar of pickled vegetables, THAT'S A DIRTY MARTINI."><p class="m">Frame 0 (0.6 s, the Kling pour). Safe in the 3:4 grid and 4:5 feed crops.</p></section></div>
<div class="col">
{NOTES}
<section class="card"><h2>Gates</h2><p>All pass: delivery (47.8 s, −13.7 LUFS, −1.4 dBTP) · sound arc 11/11 (a swell into "fresh ice" with the track's strongest hit landing on it, no music stop) · voice: hook lands at 1.79 s, reveal lower and slower, 0 voice-check failures, every line inside the pace band · picture changing {round(cr['changing_share']*100)} % of the time, longest hold {cr['longest_no_change_s']} s · transcript {round(tr['wer']*100,1)} % · zero waste (checker + independent reviewer).</p></section>
{kit('cap','Caption','delivery/caption.txt')}
{kit('pin','Pinned comment','delivery/pinned-comment.txt')}
{kit('alt','Alt text','delivery/alt-text.txt')}
<section class="card"><h2>Slot and costs</h2><p>Suggested: two days after 004, at 13:00 Lisbon (the other test time), so the reels' numbers don't mix. Posting is yours, with your new tool; nothing is scheduled.</p><p class="m">Costs: 1 Kling clip, 7.5 credits (program cap 150, 135 left), 2 new ElevenLabs sound effects, 15 free images (Unlimited).</p></section>
</div></div></div>
<script>document.querySelectorAll('button.cp').forEach(b=>b.addEventListener('click',()=>{{const el=document.getElementById(b.dataset.t),t=el.textContent;const done=()=>{{b.textContent='Copied';setTimeout(()=>b.textContent='Copy',1400)}};const sel=()=>{{const r=document.createRange();r.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected';setTimeout(()=>b.textContent='Copy',1400)}};try{{navigator.clipboard.writeText(t).then(done,sel)}}catch(e){{sel()}}}}))</script>
"""
open(os.path.join(D, "review", "delivery.html"), "w").write(page); print(len(page))
