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
HOOKS = [("H1", "recommended", "Your <b>Gin &amp; Tonic</b> has too much gin.", "TOO MUCH<br>GIN", "Ends 1.88 s · score 88", "Your ratio premise as a verdict. The next line gives the amount, then why, then how to build it."),
 ("H2", "", "A <b>Gin &amp; Tonic</b> is mostly tonic.", "MOSTLY<br>TONIC", "Ends 1.92 s · score 85", "A flat fact, true at 1:2 to 1:3. Calmer than H1."),
 ("H6", "", "Most <b>Gin &amp; Tonics</b> are poured wrong.", "POURED<br>WRONG", "Ends 1.70 s · score 80", "The fastest, but “wrong” is vaguer than “too much gin”."),
 ("H3", "", "Never pour a <b>Gin &amp; Tonic</b> half and half.", "NOT 50 / 50", "Ends 2.06 s · score 78", "A strong order, 0.06 s over the limit. Wikipedia lists 1:1 as the strong end of the range."),
 ("H4", "", "Stop pouring your <b>Gin &amp; Tonic</b> so strong.", "TOO STRONG", "Ends 2.07 s · score 74", "Over 2.0 s, and the stressed word comes late."),
 ("H5", "", "A <b>Gin &amp; Tonic</b> is one part gin, three parts tonic.", "1 : 3", "Ends 3.19 s · score 66", "Closest to your brief, and 1:3 is sourced, but it runs 3.19 s. Better as on-screen text.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Gin Tonic Script</title>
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
<header style="display:grid;gap:6px"><p class="ey">032 v2 · Basics No. 4 · af_heart · Flat-vector explainer (approved look) · 23 s · 0 credits spent, 10 planned</p>
<h1>Your <span>Gin &amp; Tonic</span> has too much gin.</h1>
<p class="m">Rewritten from scratch after your rejection. The reel is only about the Gin &amp; Tonic ratio: one part gin to two or three parts tonic, why (too little tonic and the gin takes over, too much and it tastes watered down), and how to build it (a glass full of ice, gin first, tonic in gently, lime). No highball lesson and no other drinks.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Read: af_heart, 23.03 s (speech ends 21.63 s)</p>{audio("draft")}</section>
<section class="card"><h2>Hooks (all voiced and timed; H1 recommended)</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Flat-vector explainer (scored 55 of 65)</h2><p class="m">Ratios, fill levels, ice and bubbles read instantly as flat shapes, and a how-to rule is the look's native job. Papercraft (43) cannot show liquid or bubbles, and Riso (46) prints gin and tonic in the same two inks. The last six looks are avoided. Assets: 10 paid Seedream stills at 1 credit each, no clips. The full prompts are in storyboard.md.</p></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the turn (“too little tonic… too much”). Peak 2 is the slow tonic pour. The music swells only in the gap before the last line.</p>{table(B, "Mix: the music ride (narration on top; swells only in gaps).", drop=("Speed", "Pitch", "Gap before", "Learns"))}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>The ratio is a range.</b> Hains &amp; Co. and Cocktail Society say 1:3. The Mixer and Stylist say 1:2, and Wikipedia gives 1:1 to 1:3. So the script says “two or three parts”, and a hook that promises exactly 1:3 (H5) is not recommended.</li>
<li class="flag"><b>Sources (all opened):</b> Wikipedia (Gin and tonic), The Mixer, Stylist, Food Republic 2024, Australian Bartender (Hains &amp; Co.) and Cocktail Society. Every claim has two sources.</li>
<li class="flag"><b>Not used:</b> pouring tonic down a bar spoon (the sources disagree), balloon glasses, brands, and any other drink.</li>
<li class="flag"><b>The audio</b> is also sent as separate MP3 files, because the players on this page may not work in the preview.</li></ul></section>
<section class="card ask"><h2>Your decision</h2><ul><li>Pick a hook (H1 recommended). Approve the script, the Flat-vector look and the af_heart voice. Approve 10 paid images (10 credits).</li></ul></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
