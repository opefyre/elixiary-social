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
HOOKS = [("H1", "recommended", "Only bartenders can name these <b>four</b> spirits.", "NAME THE SPIRIT<br>FROM ITS PLANT", "Ends 1.92 s · stress 1.32 s · score 86", "The series dare in the owner's 'Only bartenders can' form. It says 'spirits' over four plants: that gap is the game."),
 ("H3", "", "Name the spirit from its <b>plant</b>.", "NAME THE SPIRIT<br>FROM ITS PLANT", "Ends 1.27 s · score 84", "Fastest, and states the rule exactly. It has no dare."),
 ("H4", "", "Only bartenders can match these <b>plants</b>.", "NAME THE SPIRIT<br>FROM ITS PLANT", "Ends 1.84 s · score 80", "A dare, but 'match' to what? It needs the on-screen text."),
 ("H6", "", "Name the spirit each <b>plant</b> becomes.", "NAME THE SPIRIT<br>FROM ITS PLANT", "Ends 1.44 s · score 79", "Clear, with a softer verb.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Name The Spirit</title>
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
<header style="display:grid;gap:6px"><p class="ey">023 · "Name the…" quiz No. 4 · Kokoro am_adam · Botanical engraving · 41.9 s · 0 credits spent, 12 planned · AWAITING YOUR OK</p>
<h1>Only bartenders can name these <span>four</span> spirits</h1>
<p class="m">Four plants. Viewers name the spirit each one becomes during a 2.5 s ticking 3-2-1 pause. Blue agave is tequila, sugarcane is rum, white grapes are brandy. Then the trap: juniper. Everyone says gin, but gin isn't made from juniper. It's a plain spirit flavoured with the berries.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Read: am_adam, 41.9 s (speech ends 40.5 s)</p>{audio("draft")}</section>
<section class="card"><h2>Pick a hook</h2><p class="m">Six hooks were written, voiced and timed, and all land within 2.0 s. Here are the top four. The full table is below.</p><div class="vs">{hooks}</div>{table(S, "## Hooks")}</section>
<section class="card"><h2>The look: Botanical engraving (scored 59 of 65; Flat-vector scored 58)</h2><p class="m">This breaks the series rule on purpose. 042 and 037 are both Flat-vector quizzes back to back, and engraved specimen plates are the look 07 names for botanicals and juniper. The quiz parts carry the series: the big number, the ticking ring, the stamps, am_adam and the caption rail. If you want series identity instead, switch to Flat-vector. The images are 12 paid Seedream stills at 1 credit each, with no clips.</p></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the trap (number four). Peak 2 is the juniper reveal. The music swells only in the gaps.</p>{table(B, "Mix: the music ride (narration on top ≥ 15 LU; swells only in gaps).", drop=("Gap before",))}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Length is 41.9 s.</b> That's in line with 042 (40.1 s) and 037 (~41 s). Ten of those seconds are the four 2.5 s countdowns.</li>
<li class="flag"><b>Every fact has two sources.</b> Rum: Wikipedia "Rum" and "Sugarcane". Brandy and Cognac: Wikipedia "Brandy" and "Cognac". The gin trap: Wikipedia "Gin" and "Juniper berry". Tequila reuses 020's sources. The script never says what gin's base is made from, because "usually grain" had only one source.</li>
<li class="flag"><b>Agave appears in one round only</b>, so it doesn't repeat 020. Agave also makes mezcal, so the answer says "only blue agave can make it" (tequila).</li>
<li class="flag"><b>The look breaks the series rule.</b> See the look section above.</li></ul></section>
<section class="card ask"><h2>Your call</h2><ul><li>Pick a hook (H1 is recommended). Then approve the script and the am_adam voice, and choose the look: Botanical or Flat-vector. The next step after that is the 12 paid images (12 credits).</li></ul></section>
</div>
"""
fr = ""; _ = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_ref_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
