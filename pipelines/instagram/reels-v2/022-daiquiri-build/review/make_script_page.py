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
HOOKS = [("H6", "OWNER-CHOSEN", "Never put <b>ice</b> in a Daiquiri glass.", "NO ICE", "Ends 1.90 s (voiced 2.01 s: VA1 exception by owner hook)", "Your hook. The script is rewritten to pay it off: the cold comes from the shaker, then strain into a chilled glass, and the ice stays in the tin."),
         ("H1", "", "Never make a Daiquiri in a <b>blender</b>.", "NEVER BLEND IT", "Ends 1.69 s · 88", "The v1 recommendation (replaced)."),
         ("H3", "", "Stop <b>freezing</b> your Daiquiri.", "NOT A SLUSHIE", "Ends 1.39 s · 84", "Not used.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Daiquiri Build Script</title>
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
<header style="display:grid;gap:6px"><p class="ey">022 · ASMR build with narration · Emma (approved) · Photoreal bar macro (new variant) · 24 s · 2 clips = 15 credits (asking)</p>
<h1>Never put ice <span>in a Daiquiri glass.</span></h1>
<p class="m">The matrix planned a silent build; after 006 (“we need narration”) Emma narrates in seven short lines, and the bar sounds — pour, ice, shake, strain — play in the gaps. A general recipe, no app line, aimed at saves.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read v2: Emma (bf_emma, approved), 24.75 s (no foley yet)</p>{audio("draft")}</section>
<section class="card"><h2>The hook: your pick (H6), re-voiced in the script</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: photoreal bar macro (a new variant, needs your OK)</h2><p class="m">Real-looking close-ups on a dark walnut bar with one warm light: frost, ice and liquid have to look real or the bar sounds don't land. It's the Swiss look's photo-plus-big-type idea in colour. Free stills: the blender (frame 0), the three ingredients, each pour, the ice, the finished glass. Two Kling clips for the moments that must move: the shake (K1) and the strain into the coupe (K2).</p></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the shake (the hero sound, a steady ice rattle). Peak 2 is the strain into the chilled glass. Music stays whisper-thin under the voice; the bar sounds fill the gaps.</p>{table(B, "AU7); foley ≥ 6 LU under the voice under words, up to voice level in the gaps.")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Narration added against the matrix</b> (row 022 said no voice). Your 006 rule wins; the sound design keeps the build feel.</li>
<li class="flag"><b>Length 24.75 s</b>, a bit over the 15–22 s target. The amounts are the reason to save it, so I kept them.</li>
<li class="flag"><b>Sources (all opened):</b> IBA official Daiquiri (60 ml white rum, 20 ml lime, 2 bar spoons sugar; shake, strain into a chilled glass), Punch (2 oz rum, ¾ oz lime, ¾ oz simple syrup, chilled coupe), Wikipedia (served straight up). Frozen versions get a mention in the caption only.</li>
<li class="flag"><b>What changed for your hook:</b> line 2 is now “The cold comes from the shaker, not the glass.”, line 6 no longer repeats the hook, and the last line calls back to it (“The ice stays in the tin, never in the glass.”). The build steps are unchanged.</li>
<li class="flag"><b>Clips:</b> 2 × Kling 5 s (shake, strain) = 15 credits. Nothing has been generated. Without them I'd animate stills, which would weaken the ASMR idea.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Approve script v2</b> (rewritten for your hook) and the beat sheet?</li><li><b>The look:</b> OK to use the photoreal bar macro variant?</li><li><b>Clips:</b> approve 15 credits for the shake and strain clips?</li></ul></section>
</div>
"""
fr = ""; _ = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
