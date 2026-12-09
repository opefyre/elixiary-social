#!/usr/bin/env python3
"""Builds review/script.html (owner checkpoint for a NEW format: script + hook pick + beat sheet + look direction)
from script.md, storyboard.md and review/audio/*.m4a."""
import base64, html, os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(D, "script.md")).read(); B = open(os.path.join(D, "storyboard.md")).read()
def audio(name):
    b = base64.b64encode(open(os.path.join(D, "review", "audio", name + ".m4a"), "rb").read()).decode()
    return f"<audio controls preload='metadata' src='data:audio/mp4;base64,{b}'></audio>"
def inline(t):
    t = html.escape(t); t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t); return re.sub(r"\*(.+?)\*", r"<b>\1</b>", t)
def table(md, after, drop=()):
    ls = md.split(after, 1)[1].splitlines(); rows = []
    for l in ls:
        if l.startswith("|"): rows.append([c.strip() for c in l.strip().strip("|").split("|")])
        elif rows: break
    head, body = rows[0], rows[2:]; keep = [i for i, h in enumerate(head) if h not in drop]
    h = "".join(f"<th>{inline(head[i])}</th>" for i in keep)
    b = "".join("<tr>" + "".join(f"<td>{inline(r[i]) if i < len(r) else ''}</td>" for i in keep) + "</tr>" for r in body)
    return f"<div class='tw'><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>"
para = " ".join(S.split("## Read as one paragraph", 1)[1].strip().split("\n\n")[0].split())
HOOKS = [("H2", "owner-chosen", "Every Margarita hides a <b>mezcal</b>.", "MARGARITA<br>HIDES A MEZCAL", "Ends 1.92 s", "Your pick. Line 2 reveals what's hidden: “Its tequila is one: mezcal means any agave spirit.” The last line repeats it as the payoff."),
         ("H3", "", "Margarita tequila is a <b>mezcal</b>.", "MARGARITA TEQUILA<br>= MEZCAL", "Ends 1.98 s · score 86", "The earlier recommendation."),
         ("H5", "", "Every tequila is a <b>mezcal</b>.", "EVERY TEQUILA<br>IS MEZCAL", "Ends 1.62 s · score 84", "The fastest. It doesn't name the Margarita.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Tequila Mezcal Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=IM+Fell+English:ital@1&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F3EEE6;--panel:#FBF8F3;--fg:#24303A;--muted:#5F6A72;--accent:#C2572B;--amber:#C9962E;--olive:#4C7A5E;--line:#E2D9CC;--plate:#FBF8F3;--shadow:0 2px 0 #DCD2C3;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#161B20;--panel:#1E252B;--fg:#ECE6DC;--muted:#A9B2B9;--accent:#EB8259;--amber:#E5B85B;--olive:#8FC4A2;--line:#2F383F;--plate:#252D34;--shadow:0 2px 0 #0D1013;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#161B20;--panel:#1E252B;--fg:#ECE6DC;--muted:#A9B2B9;--accent:#EB8259;--amber:#E5B85B;--olive:#8FC4A2;--line:#2F383F;--plate:#252D34;--shadow:0 2px 0 #0D1013;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,46px)/1.08 'Playfair Display',system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:6px;padding:22px;display:grid;gap:12px;min-width:0}}
h2{{margin:0;font:800 21px/1.2 'Playfair Display',system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.para{{font:500 19px/1.65 'Playfair Display',system-ui,sans-serif;max-width:64ch}}
.vs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}}
.v{{display:grid;gap:8px;border:1px solid var(--line);border-radius:6px;padding:14px;align-content:start;min-width:0}}
.v.rec{{border:2px solid var(--accent)}}audio{{width:100%}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
.plate{{color:var(--fg);background:var(--plate);border:1px solid var(--line);box-shadow:3px 5px 0 rgba(20,15,10,.25);border-radius:18px;padding:16px 12px;text-align:center;font:800 19px/1.2 'Playfair Display',system-ui,sans-serif;letter-spacing:.03em;transform:none}}
.spoken{{font:700 17px/1.4 'Playfair Display',system-ui,sans-serif}}
.frames{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}.frames img{{width:100%;max-width:100%;border-radius:4px;border:1px solid var(--line)}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:900px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px;display:grid;gap:8px}}
.flag{{border-left:4px solid var(--amber);padding-left:12px;list-style:none;margin-left:-18px}}
.ask li{{list-style:none;margin-left:-18px;border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">027 · What's the difference? No. 4 · am_michael (approved) · Soft 3D clay (series look) · 24.3 s · 11 image credits planned</p>
<h1>Every Margarita hides a <span>mezcal.</span></h1>
<p class="m">A difference explainer built on the Margarita. The tequila in it is a mezcal, because mezcal means any agave spirit: over thirty kinds of agave, mostly from Oaxaca, roasted in pits, so it tastes smoky. Tequila uses only blue agave, mostly from Jalisco, and is usually steamed, so it has no smoke. It ends by paying off the hook: every Margarita hides a mezcal, but not every mezcal is tequila.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read: am_michael, 24.3 s of speech</p>{audio("draft")}</section>
<section class="card"><h2>The hook: your pick, H2</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Soft 3D clay (scored 62 of 65)</h2><p class="m">This is the series look from 002 and 008, so No. 4 reads as part of the series. Clay makes one blue agave next to a row of many agaves easy to read, and the pit next to the steam oven too. I left out Botanical engraving because 020 and 029 just used it. The plan is 11 Seedream stills at about 1 credit each, so 11 credits in all. No clips. The reference frames below are from 008, in the same look.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the turn (“But tequila uses only one”). Peak 2 is the reason (“steamed… no smoke”). The music swells only in the gap before the last line.</p>{table(B, "Mix: the music ride (narration on top; swells only in gaps).", drop=("Speed", "Pitch", "Gap before", "Learns"))}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Sources (all opened):</b> Wikipedia (Mezcal, Tequila), Tasting Table, Chowhound and Food Republic. Each claim has two or more sources. The hook claim has three.</li>
<li class="flag"><b>“Tequila is a mezcal” uses the broad meaning of the word.</b> Under Mexican law, tequila and mezcal each have their own protected name. The caption carries that detail. The video says nothing about it.</li>
<li class="flag"><b>“Pit-roasted”:</b> the transcriber hears it as “pitch roasted”. Please check by ear.</li>
<li class="flag"><b>“Usually steamed”:</b> tequila is cooked in brick ovens or steam autoclaves. “Usually” keeps the line true.</li>
<li class="flag"><b>Pronunciation:</b> the transcriber hears “mezcal” as “mess goal” on some takes. Please check by ear. Captions come from the script.</li>
<li class="flag"><b>No repeat of 020:</b> no cactus, no seven years, no 90 kg heart.</li>
<li class="flag"><b>The map:</b> generated geography may not read as Mexico. If it doesn't, I'll drop the map and show the place names as tags.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H2, chosen by you. The script is updated to follow it and approved on 2026-11-09.</li>
<li><b>Next:</b> 11 Seedream images (about 11 credits) in Soft 3D clay, with am_michael as the voice.</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_ref_")) or "<p class='m'>No reference frames yet. They come after you approve the images.</p>"
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
