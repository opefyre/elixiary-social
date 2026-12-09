#!/usr/bin/env python3
"""Builds review/script.html (owner checkpoint: script + hook pick + beat sheet + look direction)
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
HOOKS = [("H1", "recommended", "Only bartenders name all <b>four</b> cocktails.", "NAME ALL 4<br>COCKTAILS", "Ends 1.94 s · stress 1.26 s · score 88", "017's winning dare, and it says 'cocktails' out loud, so the hook names the quiz honestly."),
 ("H6", "", "Only bartenders get all <b>four</b> of these.", "NAME ALL 4<br>COCKTAILS", "Ends 1.89 s · score 84", "017's exact hook, for series identity. 'These' only works with the picture."),
 ("H2", "", "Name these four cocktails by the <b>glass</b>.", "NAME ALL 4<br>COCKTAILS", "Ends 1.84 s · score 83", "Says the rule of the game. Less of a dare."),
 ("H3", "", "Bartenders get all four. Can <b>you</b>?", "NAME ALL 4<br>COCKTAILS", "Ends 1.75 s · score 80", "Two short beats. 'Four' of what needs the picture.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Name Cocktails 2</title>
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
<header style="display:grid;gap:6px"><p class="ey">042 · Name the cocktail No. 2 (sequel to 017) · Kokoro am_adam · Flat-vector · 34.3 s · 0 credits spent, 11 planned · AWAITING YOUR OK</p>
<h1>Only bartenders name all <span>four</span> cocktails</h1>
<p class="m">The 017 quiz again with four new famous drinks, easy to hard. Each one gets a clue, a 3-2-1 guessing pause, then the answer. Aperol Spritz, Espresso Martini, Piña Colada, then the trap: rum, lime, crushed ice and mint looks like a Mojito, but the pineapple spear gives away a Mai Tai, and the real Mai Tai has no pineapple juice.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Read: am_adam, 34.3 s (speech ends 32.9 s)</p>{audio("draft")}</section>
<section class="card"><h2>Pick a hook</h2><p class="m">Six hooks were written, voiced and timed. Here are the top four. The full table is below.</p><div class="vs">{hooks}</div>{table(S, "## Hooks")}</section>
<section class="card"><h2>The look: Flat-vector explainer (scored 60 of 65)</h2><p class="m">The series keeps 017's look. The frames below are from 017. 032 (G&T) also used Flat-vector recently. If you want variety over series identity, Riso scored 53. The images are 11 paid Seedream stills at 1 credit each, with no clips.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the hard one (number four). Peak 2 is the Mai Tai reveal. The music swells only in the gaps.</p>{table(B, "Mix: the music ride (narration on top ≥ 15 LU; swells only in gaps).", drop=("Gap before",))}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Length is 34.3 s.</b> That's a little longer than 017 (31.6 s) and the 25–32 s target. Most of the time is the four guessing pauses. Cutting each pause from 1.1 s to 0.8 s would save about 1 s.</li>
<li class="flag"><b>Sources (all opened):</b> the IBA specs for all four drinks, and Wikipedia for each one. "No pineapple juice in the real Mai Tai" has two sources: the IBA spec, and Wikipedia's note that the juice was added in Hawaii after 1953.</li>
<li class="flag"><b>"Aperol"</b> uses 026's phoneme fix. The transcriber still hears "apparel", the same as in 026, which you approved.</li>
<li class="flag"><b>The hook doesn't name one drink.</b> The reel covers four drinks, so the hook names the quiz ("four cocktails"), and all four glasses are on screen at frame 0.</li></ul></section>
<section class="card ask"><h2>Your call</h2><ul><li>Pick a hook (H1 is recommended). Then approve the script, the am_adam voice and the Flat-vector look. The next step after that is the 11 paid images (11 credits).</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_ref_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
