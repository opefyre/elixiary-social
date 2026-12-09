#!/usr/bin/env python3
"""Builds review/script.html (owner checkpoint: script + hook pick + beat sheet + look direction)
from script.md, storyboard.md and review/audio/*.m4a."""
import base64, html, os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(D, "..", "042-name-cocktails-2", "review")   # reuse the series reference frames, no copies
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
HOOKS = [("H1", "recommended", "Only bartenders sort these <b>four</b> cocktails.", "NAME THE<br>FAMILY", "Ends 1.90 s · stress 1.22 s · score 83", "The 017/042 dare. 'Sort' is the family game; the four drink names are on screen at frame 0."),
 ("H2", "", "Name the <b>family</b> of these four cocktails.", "NAME THE<br>FAMILY", "Ends 1.60 s · score 81", "Fastest, and says the rule exactly. Less of a dare."),
 ("H3", "", "Is a Manhattan a <b>sour</b>? Name the family.", "NAME THE<br>FAMILY", "Ends 1.82 s · score 79", "Names a drink, but it promises one drink (the trap) on a four-drink reel."),
 ("H5", "", "Margarita or Manhattan: which is a <b>sour</b>?", "NAME THE<br>FAMILY", "Ends 1.89 s · score 70", "A pairing, which you rejected before (27 Oct). Listed for comparison only."),
 ("H6", "", "Sour, highball or spirit-forward? <b>Guess</b>.", "NAME THE<br>FAMILY", "Ends 1.95 s · score 66", "Starts with jargon and names no drink. Drop.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Name The Family</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600&display=swap">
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
<header style="display:grid;gap:6px"><p class="ey">037 · "Name the…" quiz No. 3 · Kokoro am_adam · Flat-vector · 40.4 s · 0 credits spent, 11 planned · AWAITING YOUR OK</p>
<h1>Only bartenders sort these <span>four</span> cocktails</h1>
<p class="m">Four famous drinks are named on screen. For each one the viewer guesses the family (sour, highball or spirit-forward) during a 2.5 s ticking 3-2-1, then the family stamp appears with one plain reason. Gin and Tonic, Old Fashioned, Margarita, then the trap: a Manhattan in the same glass as the Margarita, so it looks like a sour, but it is spirit-forward because it has no juice.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read: am_adam, 40.4 s with the four 2.5 s pauses as silence (speech ends 39.0 s)</p>{audio("draft")}</section>
<section class="card"><h2>Pick a hook</h2><p class="m">Six hooks were voiced and timed. One ran past 2.0 s and was dropped. All five below land by 2.0 s.</p><div class="vs">{hooks}</div>{table(S, "## Hooks")}</section>
<section class="card"><h2>The look: Flat-vector explainer (scored 60 of 65)</h2><p class="m">This is the quiz series look (017, 042). The frames below are from 017. If you want variety, the runner-up is Soft 3D clay at 52. The images are 11 paid Seedream stills at 1 credit each, with no clips.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the trap (number four). Peak 2 is the Manhattan reveal. The music swells only in the gaps.</p>{table(B, "Mix: the music ride (narration on top ≥ 15 LU; swells only in gaps).", drop=("Gap before",))}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Families depend on the source.</b> Sour, highball and spirit-forward come from a WSET course study guide (four families) and The Daily Meal. Difford's Guide lists 36 families and calls the Margarita a "Daisy". The script never says "every cocktail".</li>
<li class="flag"><b>A family lesson, not a drink lesson.</b> 032 was rejected for drifting into a category lecture. Here each answer is only the family plus one reason of six words or fewer.</li>
<li class="flag"><b>Length is 40.4 s,</b> the same as 042. That is over the 20 to 25 s strategy rule, because the four pauses alone take 10 s.</li>
<li class="flag"><b>Is the trap fair?</b> The three options are spoken in line 2 and stay on screen. The Manhattan's tell is that it has no juice. The Margarita and Manhattan stills must use the same glass shape.</li>
<li class="flag"><b>Two Flat-vector quizzes in a row</b> (042, then 037). Leave space between them when you schedule.</li></ul></section>
<section class="card ask"><h2>Your call</h2><ul><li>Pick a hook (H1 is recommended). Then approve the script, the am_adam voice and the Flat-vector look. The next step is the 11 paid images (11 credits).</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(REF, f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(REF)) if f.startswith("frame_ref_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
