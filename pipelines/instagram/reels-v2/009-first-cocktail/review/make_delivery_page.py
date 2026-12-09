#!/usr/bin/env python3
"""Builds review/delivery.html (owner checkpoint: the finished reel + publish kit, prep only) from delivery/ and qa/."""
import base64, html, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = lambda p: open(os.path.join(D, p)).read()
b64 = lambda p: base64.b64encode(open(os.path.join(D, p), "rb").read()).decode()
kit = lambda k, title, f: f'<section class="card"><div class="row"><h2>{title}</h2><button class="cp" data-t="{k}">Copy</button></div><pre id="{k}">{html.escape(R(f).strip())}</pre></section>'
page = f"""<title>First Cocktail Reel</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600&family=IBM+Plex+Mono&display=swap">
<style>
:root{{--bg:#F3ECDC;--panel:#FBF6EA;--fg:#2A2420;--muted:#6E5F4E;--accent:#9E1F1A;--line:#E0D3BA;--code:#EFE6D0}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1B1714;--panel:#241F1A;--fg:#F1E8D6;--muted:#B5A68F;--accent:#E0584F;--line:#3A3129;--code:#2E2720;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1B1714;--panel:#241F1A;--fg:#F1E8D6;--muted:#B5A68F;--accent:#E0584F;--line:#3A3129;--code:#2E2720;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.55 Inter,system-ui,sans-serif}}
.wrap{{max-width:1080px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:italic 400 clamp(30px,5.5vw,48px)/1.08 'IM Fell English',Georgia,serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.grid{{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:22px;align-items:start}}.col{{display:grid;gap:18px;min-width:0}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:20px;display:grid;gap:10px;min-width:0}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:10px}}
h2{{margin:0;font:800 19px/1.2 'Playfair Display',Georgia,serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
video{{width:100%;aspect-ratio:9/16;background:#000;border-radius:10px}}img{{width:100%;border-radius:10px;display:block}}
pre{{margin:0;white-space:pre-wrap;overflow-wrap:anywhere;font:14px/1.55 'IBM Plex Mono',monospace;background:var(--code);border-radius:8px;padding:12px}}
button.cp{{font:600 13px Inter,sans-serif;border:1px solid var(--line);background:var(--bg);color:var(--fg);border-radius:20px;padding:6px 14px;cursor:pointer}}
ul{{margin:0;padding-left:18px}}li{{margin:3px 0}}
@media (max-width:760px){{.grid{{grid-template-columns:1fr}}}}
</style>
<div class="wrap">
<header style="display:grid;gap:8px"><p class="ey">009 · Elixiary Origins No. 1 · British male voice · Botanical engraving · 36 s · for delivery approval + publish kit (prep only)</p><h1>The Old Fashioned is the <span>oldest cocktail</span> on earth.</h1></header>
<div class="grid">
<div class="col"><section class="card"><video controls playsinline preload="metadata" src="data:video/mp4;base64,{b64('review/final-720.mp4')}"></video><p class="m">Sound on. 720p review copy; delivery file: delivery/final.mp4 (1080×1920).</p></section>
<section class="card"><h2>Cover</h2><img src="data:image/jpeg;base64,{b64('delivery/cover.jpg')}" alt="Cover: an engraved Old Fashioned under OLD FASHIONED, THE OLDEST COCKTAIL on earth"><p class="m">Frame 0: the drink's name and the claim are readable muted.</p></section></div>
<div class="col">
<section class="card"><h2>What happens, beat by beat</h2><ul>
<li><b>0–3 s</b>, the hook: OLD FASHIONED / THE OLDEST COCKTAIL on screen from frame 0, the glass lands with an ice clink.</li>
<li><b>3–7 s</b>: 4 INGREDIENTS, then OLD FASHIONED underlined on “its name”.</li>
<li><b>7–14 s</b>: the 1806 newspaper with the real definition. The four plates flash red on “all four”, a big 1806, then spirits, sugar, water and bitters ink in on their words.</li>
<li><b>14–17 s</b>: the bottle labelled WHISKEY, and WHISKEY COCKTAIL.</li>
<li><b>17–22 s</b>, the turn: a hard cut to a dark ground on “But”, FANCIER, then orange liqueur and absinthe.</li>
<li><b>22–27 s</b>: back to paper, THE PLAIN ONE, then THE OLD WAY.</li>
<li><b>27–33 s</b>, the reveal: the order slip is written, “whiskey cocktail” is struck through, the glass returns and a big red OLD FASHIONED stamp slams down. This is the loudest moment.</li>
<li><b>33–36 s</b>: SEND THIS TO A FRIEND WHO ORDERS ONE, then the logo and the sonic logo.</li></ul></section>
<section class="card"><h2>Review and gates</h2><p>Independent review of the finished reel: the first cut scored 7/10 and failed on 13 items, all fixed. The re-review passed at <b>8.7/10</b>, and its six notes were applied.</p>
<p>Computed gates all pass: delivery (−13.9 LUFS, −1.4 dBTP), sound arc (the stamp is the loudest 3 s window, at 84%), picture changing at least every 3.0 s, and a word-for-word transcript. One gate fails by design: the hook ends at 2.87 s, because it says the drink's name first, as you approved for G3.</p></section>
<section class="card"><h2>Your call</h2><p>One choice is open. The end card is the painted Old Fashioned on a bar, in the same watercolour family. The reviewer suggested optionally moving it onto plain aged paper. I kept it because it's the most appetising frame. Tell me if you want it on paper instead.</p></section>
{kit('cap','Caption','delivery/caption.txt')}
{kit('pin','Pinned comment (sources and nuance)','delivery/pinned-comment.txt')}
{kit('alt','Alt text','delivery/alt-text.txt')}
<section class="card"><h2>Slot and costs</h2><p>Posting is yours, with your new tool; nothing is scheduled. Suggested: two days after the previous reel, at 19:00 Lisbon, so the reels' numbers don't mix.</p><p class="m">Costs: 0 credits (5 free images in the web UI, 2 short ElevenLabs effects: a stamp and a pen).</p></section>
</div></div></div>
<script>document.querySelectorAll('button.cp').forEach(b=>b.addEventListener('click',()=>{{const el=document.getElementById(b.dataset.t),t=el.textContent;const done=()=>{{b.textContent='Copied';setTimeout(()=>b.textContent='Copy',1400)}};const sel=()=>{{const r=document.createRange();r.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected';setTimeout(()=>b.textContent='Copy',1400)}};try{{navigator.clipboard.writeText(t).then(done,sel)}}catch(e){{sel()}}}}))</script>
"""
open(os.path.join(D, "review", "delivery.html"), "w").write(page); print(len(page))
