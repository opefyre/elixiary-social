#!/usr/bin/env python3
"""Builds review/delivery.html (owner checkpoint: the finished reel + publish kit, prep only) from delivery/ and qa/."""
import base64, html, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = lambda p: open(os.path.join(D, p)).read()
b64 = lambda p: base64.b64encode(open(os.path.join(D, p), "rb").read()).decode()
kit = lambda k, title, f: f'<section class="card"><div class="row"><h2>{title}</h2><button class="cp" data-t="{k}">Copy</button></div><pre id="{k}">{html.escape(R(f).strip())}</pre></section>'
page = f"""<title>Margarita Salt Reel</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&family=Inter:wght@400;500;600&family=IBM+Plex+Mono&display=swap">
<style>
:root{{--bg:#E8EEF0;--panel:#F7FAFB;--fg:#1F2A30;--muted:#5A6A72;--accent:#2F7A57;--line:#D3DEE2;--code:#EEF3F1}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#141B1F;--panel:#1C252A;--fg:#E8EEF0;--muted:#9AAAB2;--accent:#5FC08F;--line:#2C383E;--code:#22302C;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#141B1F;--panel:#1C252A;--fg:#E8EEF0;--muted:#9AAAB2;--accent:#5FC08F;--line:#2C383E;--code:#22302C;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.55 Inter,system-ui,sans-serif}}
.wrap{{max-width:1080px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,44px)/1.1 'Plus Jakarta Sans',system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.grid{{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:22px;align-items:start}}.col{{display:grid;gap:18px;min-width:0}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:20px;display:grid;gap:10px;min-width:0}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:10px}}
h2{{margin:0;font:800 19px/1.2 'Plus Jakarta Sans',system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
video{{width:100%;aspect-ratio:9/16;background:#000;border-radius:10px}}img{{width:100%;border-radius:10px;display:block}}
pre{{margin:0;white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.55 'IBM Plex Mono',monospace;background:var(--code);border-radius:8px;padding:12px}}
button.cp{{font:600 13px Inter,sans-serif;border:1px solid var(--line);background:var(--bg);color:var(--fg);border-radius:20px;padding:6px 14px;cursor:pointer}}
ul{{margin:0;padding-left:18px}}li{{margin:3px 0}}
@media (max-width:760px){{.grid{{grid-template-columns:1fr}}}}
</style>
<div class="wrap">
<header style="display:grid;gap:8px"><p class="ey">010 · Science of Taste No. 1 · American female voice (new) · Isometric diorama · 23.5 s · for delivery approval + publish kit (prep only)</p><h1>Margarita salt <span>isn't there to make it salty.</span></h1></header>
<div class="grid">
<div class="col"><section class="card"><video controls playsinline preload="metadata" src="data:video/mp4;base64,{b64('review/final-720.mp4')}"></video><p class="m">Sound on. 720p review copy; delivery file: delivery/final.mp4 (1080×1920).</p></section>
<section class="card"><h2>Cover</h2><img src="data:image/jpeg;base64,{b64('delivery/cover.jpg')}" alt="Cover: a salted margarita under MARGARITA SALT, ISN'T FOR SALTINESS"><p class="m">Frame 0: the drink's name and the claim read muted.</p></section></div>
<div class="col">
<section class="card"><h2>What happens, beat by beat</h2><ul>
<li><b>0–2.5 s</b>, the hook: MARGARITA SALT / ISN'T FOR SALTINESS on screen from frame 0; the salted margarita lands and crystals bounce off the rim.</li>
<li><b>2.5–5.5 s</b>: the glass shrinks; tequila, lime and orange liqueur pop up round it, labelled. IT CHANGES EVERY TASTE.</li>
<li><b>5.5–8 s</b>: a toy tongue on a floating tile; the lime and the liqueur drop on; the ground turns plum and a taste meter fills BITTER.</li>
<li><b>8–11.5 s</b>, the turn: “But salt…” a cellar pours a stream of salt onto the tongue, the plum clears and the BITTER bar drops.</li>
<li><b>11.5–14 s</b>: on gold, SWEET and SOUR rise.</li>
<li><b>14–15.5 s</b>: back to the margarita; a SALT RIM label, then the salt wipes off. NO RIM NEEDED.</li>
<li><b>15.5–19.3 s</b>, the reveal: on green, a toy hand drops a small pinch of salt into a shaker tin (you hear the grains hit the steel); the tin shakes; A PINCH IN THE SHAKER = A SALT RIM.</li>
<li><b>19.3–23.5 s</b>: the salted margarita returns and its rim wipes clean on “skip the rim”; logo and the sonic logo.</li></ul></section>
<section class="card"><h2>Review and gates</h2><p>The independent reviewer failed the first build at 7.0/10. Both peaks were weak (no salt falling, nothing going into the shaker), the reveal line flashed past, the hand and shaker looked cheap, the tongue tile looked like a beach, and some elements were outside the safe area. I regenerated five assets for free and rebuilt those beats. A second pass caught a bug that showed broken-image icons where the salt crystals should be; that is fixed and the build now checks for it. Final re-review: <b>8.6/10, pass</b>.</p>
<p>Computed gates all pass: delivery (−14.0 LUFS, −1.9 dBTP), sound arc (quiet moment before the reveal, the reveal is the loudest part), picture changing at least every 2.5 s, word-for-word transcript. One gate fails by your choice: hook H4 ends at 2.5 s (over the 2.0 s target).</p></section>
<section class="card"><h2>Worth knowing</h2><ul><li>The voice is the new American female narrator (af_bella). Please listen for “margarita” and “liqueur”.</li><li>The weakest asset is the shaker tin (a little soft). The reviewer passed it, but it's the one I'd upgrade if you want more polish.</li><li>Idea score was 62 (an experiment slot): lots of people search this, but I found no proven reel on it.</li></ul></section>
{kit('cap','Caption','delivery/caption.txt')}
{kit('pin','Pinned comment (sources and nuance)','delivery/pinned-comment.txt')}
{kit('alt','Alt text','delivery/alt-text.txt')}
<section class="card"><h2>Slot and costs</h2><p>Posting is yours, with your new tool; nothing is scheduled. Suggested: two days after the previous reel, at 19:00 Lisbon, so the reels' numbers don't mix.</p><p class="m">Costs: 0 credits (13 free web-UI images, 3 short ElevenLabs effects, local voice).</p></section>
<section class="card"><h2>Your call</h2><ul><li><b>Approve the delivery?</b></li><li><b>Next reel:</b> I suggest a “Pick one” reel (five drinks matched to moods, with the Elixiary line), because no reel in the last six has been about the app. OK, or the next matrix row (011, “Dark rum has no legal definition”)?</li></ul></section>
</div></div></div>
<script>document.querySelectorAll('button.cp').forEach(b=>b.addEventListener('click',()=>{{const el=document.getElementById(b.dataset.t),t=el.textContent;const done=()=>{{b.textContent='Copied';setTimeout(()=>b.textContent='Copy',1400)}};const sel=()=>{{const r=document.createRange();r.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected';setTimeout(()=>b.textContent='Copy',1400)}};try{{navigator.clipboard.writeText(t).then(done,sel)}}catch(e){{sel()}}}}))</script>
"""
open(os.path.join(D, "review", "delivery.html"), "w").write(page); print(len(page))
