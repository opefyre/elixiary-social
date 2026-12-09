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
HOOKS = [("H1", "recommended", "<b>Stop</b> following Whiskey Sour recipes.", "STOP<br>RECIPES", "Ends 1.82 s · score 88", "An order on a named drink (like 015 “Stop storing vermouth…”). Line 2 pays it: “You only need three numbers.” Built for saves."),
         ("H2", "", "Every Whiskey Sour is <b>two, one, one</b>.", "2 · 1 · 1", "Ends 1.99 s · score 84", "The number as the hook; just under 2 s, but it gives the answer away."),
         ("H4", "", "Why is a Whiskey Sour <b>two, one, one</b>?", "WHY 2 · 1 · 1?", "Ends 1.82 s · score 81", "The short “why” question form you approved for 014; the “why” (balance) is answered only loosely."),
         ("H6", "", "You never need a <b>Margarita</b> recipe.", "NO RECIPE<br>NEEDED", "Ends 1.87 s · score 80", "Viewer-centred; the script would then lead with the Margarita."),
         ("H3", "", "<b>Never</b> pour a Whiskey Sour by eye.", "NEVER<br>BY EYE", "Ends 1.67 s · score 76", "Strong order, but the payoff is “use a ratio”, not “measure”.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Sour Ratio Script</title>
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
<header style="display:grid;gap:6px"><p class="ey">021 · Bar math No. 1 (new series) · Emma (approved) · Papercraft models (approved option, first use) · ~24 s · 0 credits</p>
<h1>Stop following <span>Whiskey Sour recipes.</span></h1>
<p class="m">A general drinks reel built to be saved. Every sour is the same three numbers, two parts spirit, one sweet, one sour. Swap the parts and the Whiskey Sour becomes a Margarita or a Daiquiri. If it's too sweet, drop the syrup to three quarters.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read: Emma (bf_emma), 24.2 s</p>{audio("draft")}</section>
<section class="card"><h2>The hook: names the drink, under 2 s</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Papercraft models (scored 59/65)</h2><p class="m">Frames from 006 for reference. Folded-card objects on a green cutting mat. The numbers 2 · 1 · 1 are card tents that stay on screen while the bottles flip like cards: whiskey, syrup and lemon become tequila, triple sec and lime, then rum, sugar and lime. Once you approve, I'll make 14 props for free in the web UI. No clips.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the swap (“But swap the parts…”). Peak 2 is the ¾ tweak. The music swells only in the gap before the last line.</p>{table(B, "Mix: the music ride (narration on top; swells only in gaps).")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Sources (all opened):</b> Mental Floss, Tasting Table, Food Republic, The Takeout and Brit + Co all give 2:1:1 (spirit : sweet : sour) with the Whiskey Sour, Margarita and Daiquiri. The ¾ syrup fix is from Mental Floss. Brit + Co backs adjusting to taste but doesn't give ¾.</li>
<li class="flag"><b>“Every sour” exaggerates on purpose</b> (your hook rule). Many bars pour ¾ : ¾. The caption can say so.</li>
<li class="flag"><b>Overlap with 022:</b> 022 is a Daiquiri build. Here the Daiquiri gets one line as proof.</li>
<li class="flag"><b>Kokoro reads “too sweet” cleanly</b>, but a transcriber heard “two sweet”. The caption rail shows the right words.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H1 (recommended), H2, H4, H6 or H3?</li>
<li><b>Approve the script, the beat sheet and the papercraft look?</b> 0 credits planned.</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
