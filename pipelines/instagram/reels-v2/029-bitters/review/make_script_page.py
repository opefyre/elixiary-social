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
HOOKS = [("H1", "", "Why does an Old Fashioned need <b>bitters</b>?", "OLD FASHIONED<br>WHY BITTERS?", "Ends 1.72 s · score 88", "The first draft, in the short “why” question form that made 014 our outlier. Line 2 pays it at once: “Take them out, and you're drinking sweet whiskey.”"),
         ("H3", "owner-chosen", "<b>Never</b> skip the bitters in an Old Fashioned.", "NEVER SKIP<br>THE BITTERS", "Ends 1.95 s · score 85", "Your pick. The strongest order. Line 2 gives the reason: “Take them out, and you're drinking sweet whiskey.”"),
         ("H5", "", "<b>Two</b> dashes make an Old Fashioned.", "2 DASHES", "Ends 1.64 s · score 80", "Crisp number hook. The official spec says “a few dashes”, so “two” is the 1895 recipe."),
         ("H6", "", "What are <b>bitters</b> in an Old Fashioned?", "WHAT ARE<br>BITTERS?", "Ends 1.46 s · score 78", "The fastest, but a softer question than “why does it need them”."),
         ("H4", "", "Old Fashioned bitters are cocktail <b>salt</b>.", "COCKTAIL<br>SALT", "Ends 2.01 s · score 70", "Needs a second read and runs just over 2 s.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Bitters Script</title>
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
<header style="display:grid;gap:6px"><p class="ey">029 · Basics No. 1 (new series) · Emma (approved) · Botanical engraving (approved look) · 22.9 s · 0 credits</p>
<h1>Never skip the bitters in an <span>Old Fashioned.</span></h1>
<p class="m">A plain Basics explainer, no story. Bitters are herbs and spices soaked in strong alcohol. You add a few dashes, the way you salt food, and that bitterness cuts the sugar. It ends on the full Old Fashioned: whiskey, sugar, water, ice and a few dashes.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read: Emma (bf_emma), 22.9 s</p>{audio("draft")}</section>
<section class="card"><h2>The hook names the drink and lands under 2 s</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Botanical engraving (scored 60 of 65)</h2><p class="m">The reference frames below come from 020, in the same look. Bitters are a botanical tincture, so engraved specimen plates with labelled leader lines show the herbs, the root and the peel naturally. Once you approve, I'll make 12 plates and cut-outs for free in the web UI. No clips.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the dose turn (“But you only add a few dashes…”). Peak 2 is the mechanism (“cuts the sugar”). The music swells only in the gap before the last line.</p>{table(B, "Mix: the music ride (narration on top; swells only in gaps).", drop=("Speed", "Pitch", "Gap before", "Learns"))}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Sources (all opened):</b> Tasting Table, Wikipedia and Mental Floss for what bitters are. Punch for “the salt and pepper of cocktails”. Tasting Table and Mental Floss for cutting sweetness. The IBA official spec and Wikipedia for the Old Fashioned.</li>
<li class="flag"><b>“Sweet whiskey” has one source</b> (Tasting Table: “sugar whiskey”). It also follows from the spec.</li>
<li class="flag"><b>The salt comparison has one source</b> (Punch). The script uses it as a comparison, not as a fact.</li>
<li class="flag"><b>No brand on screen.</b> We show a plain dasher bottle, not Angostura. The 1806 definition of a cocktail (spirits, sugar, water, bitters) is left for the caption.</li>
<li class="flag"><b>Look repeat:</b> 009 was also an Old Fashioned in this look, but about history. Do you want a different look as the Basics series signature?</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H3 chosen. It is now line 1 and re-voiced.</li>
<li><b>Do you approve the script, the beat sheet and the Botanical engraving look?</b> 0 credits planned.</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_ref_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
