#!/usr/bin/env python3
"""033: builds review/script.html (owner checkpoint for a NEW format: script + hook pick + beat sheet + look direction)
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
HOOKS = [("H3", "recommended", "<b>Never</b> cut your Old Fashioned syrup in half.", "NEVER ✕ ½", "Ends 1.90 s · score 86", "Names the drink with a bold order; lines 4–6 pay it off exactly. A new shape for the series."),
         ("H1", "", "Simple or <b>rich</b> syrup in an Old Fashioned?", "SIMPLE<br>OR RICH?", "Ends 1.88 s · score 82", "The matrix draft. Names the exact choice, but no never/every word, and the drink comes at word 6."),
         ("H2", "", "<b>Stop</b> eyeballing your Old Fashioned syrup.", "STOP<br>EYEBALLING", "Ends 1.78 s · score 80", "Fastest, but the third 'Stop … your X' hook in this series in two weeks."),
         ("H6", "", "Your Old Fashioned syrup changes the <b>pour</b>.", "SYRUP<br>CHANGES THE POUR", "Ends 1.93 s · score 72", "True and on topic, but the stress lands late and the claim is small."),
         ("H4", "", "Old Fashioned rich syrup isn't <b>twice as sweet</b>.", "NOT 2×<br>SWEETER", "Ends 2.30 s · score 70", "Best surprise, but over 2.0 s."),
         ("H5", "", "One Old Fashioned, two syrups, two <b>pours</b>.", "2 SYRUPS<br>2 POURS", "Ends 2.20 s · score 66", "Over 2.0 s, and a list with no claim.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Old Fashioned Syrup Script</title>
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
<header style="display:grid;gap:6px"><p class="ey">033 · Bar math No. 4 · Kokoro af_heart (approved) · Papercraft models (series look) · 23.2 s · 10 paid images on approval</p>
<h1>Never cut your Old Fashioned syrup <span>in half.</span></h1>
<p class="m">Round 2 ratio reel, modelled on 021, 031 and 039. Rich syrup (2:1) is not twice as sweet as simple (1:1), so a quarter ounce of simple equals one teaspoon of rich, not half. The build finishes at 77 %, the finished drink at 94 %.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read: Heart (af_heart), 23.2 s</p>{audio("draft")}</section>
<section class="card"><h2>The hook: names the drink, under 2 s</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Papercraft models (scored 57/65)</h2><p class="m">Same world as 021, 031 and 039. Card tents 1 : 1 and 2 : 1 over sugar-cube stacks, then ¼ OZ beside 1 TSP. Ten paid Seedream images (1 credit each) once you approve, clean rims, no text in any image. No clips. Reference frames from 021.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the turn (“But rich isn't twice as sweet…”). Peak 2 is the two syrup amounts side by side. The music swells only in the gap before the last line.</p>{table(B, "Mix: the music ride (narration on top; swells only in gaps).")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Syrup amounts vary by source.</b> ¼ oz simple (Malts.com) and 1 tsp rich (Death &amp; Co via Tasting Table) match Difford's conversion table (1 barspoon rich = ¼ oz simple). But Difford's own Old Fashioned uses 12.5 ml rich with 60 ml bourbon, which is sweeter. The reel claims the equivalence, not “the official amount”.</li>
<li class="flag"><b>“1.35 times sweeter” comes from one publisher (Difford's).</b> The script never says the number, only “isn't twice as sweet”.</li>
<li class="flag"><b>IBA uses a sugar cube</b> (45 ml whiskey, few dashes bitters and water, muddled). The reel uses syrup because that is the topic. The caption can mention the cube.</li>
<li class="flag"><b>Second Old Fashioned reel in a week</b> (029 bitters posts 23 Nov). Bitters are said once as an amount, never explained. No history (009).</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H3 (recommended), H1, H2 or H6?</li>
<li><b>Approve the script, the beat sheet, the papercraft look and af_heart?</b> 10 credits for paid images, not spent yet.</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, '..', '021-sour-ratio', 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "..", "021-sour-ratio", "review"))) if f.startswith("frame_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
