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
HOOKS = [("H1", "recommended", "One <b>rule</b> picks every cocktail's glass.", "ESPRESSO MARTINI · NEGRONI · SPRITZ<br>WHICH GLASS?", "Ends 1.98 s · stress 0.25 s · score 86", "Promises exactly what the reel delivers: the rule, then four glasses. The drinks are named on frame 0."),
 ("H6", "", "<b>Ice</b> decides every cocktail's glass.", "ESPRESSO MARTINI · NEGRONI · SPRITZ<br>WHICH GLASS?", "Ends 1.92 s · score 84", "The rule's key word comes first. It gives away a bit of the answer."),
 ("H2", "", "Martini, Negroni, Spritz: one <b>rule</b>.", "ONE RULE<br>FOR EVERY GLASS", "Ends 2.11 s · score 81", "Names three drinks out loud, which fits your name-the-drink rule. It runs 0.11 s over 2.0 s.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Glassware Script</title>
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
<header style="display:grid;gap:6px"><p class="ey">036 · Basics No. 3 · bm_lewis (approved voice) · Flat-vector explainer (approved look) · 25.7 s · 0 credits spent, 10 planned · AWAITING YOUR OK</p>
<h1>One <span>rule</span> picks every cocktail's glass</h1>
<p class="m">A plain Basics explainer with no story. It asks one question: is there ice in the glass? An Espresso Martini has none, so it gets a stem and your hand can't warm it. A Negroni sits on ice in a short rocks glass. A Gin and Tonic adds a fizzy mixer, so it goes tall in a highball. An Aperol Spritz is wine on ice, so it gets a big wine glass. It ends on the rule: check the ice first.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Read: bm_lewis, 25.7 s (speech ends 24.3 s)</p>{audio("draft")}</section>
<section class="card"><h2>Pick a hook</h2><p class="m">Seven hooks were written, voiced and timed. These are the top three. The full table is below.</p><div class="vs">{hooks}</div>{table(S, "## Hooks")}</section>
<section class="card"><h2>The look: Flat-vector explainer (scored 60 of 65)</h2><p class="m">The reference frames below come from 017, in the same look. The whole lesson is four glass shapes, and flat shapes on navy make each outline unmistakable. The drink colours read true. To look different from 017 (the glass quiz on cream cards), this reel uses a navy ground with an orange rule bar. Riso and Papercraft scored lower: two inks can't show four drink colours, and folded card can't show clear glass or bubbles. The assets are 10 paid Seedream stills at 1 credit each, with no clips.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the turn (“But a Negroni sits on ice”). Peak 2 is the payoff (“a big wine glass”). The music swells only in the gap after the reveal.</p>{table(B, "Mix: the music ride (narration on top; swells only in gaps).", drop=("Speed", "Pitch", "Gap before", "Learns"))}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>The hook doesn't say a drink name out loud.</b> The reel covers four glasses, so the hook promises the rule. The four drinks are named on screen at frame 0. If you want a drink spoken, H2 names three, but it runs 2.11 s.</li>
<li class="flag"><b>Sources (all opened):</b> IBA specs for the Espresso Martini, Negroni and Spritz, America's Test Kitchen, The Takeout 2024 and Punch 2026. The point that a narrow highball keeps the bubbles longer has only one source, so the voice doesn't say it.</li>
<li class="flag"><b>“Aperol”</b> is heard as “apparel” by the transcriber. This is the same issue as 026, which you approved, and it uses the same phoneme markup.</li>
<li class="flag"><b>The ending was rewritten to stay true.</b> The draft line “No ice gets a stem; ice never does” was wrong, because the Spritz wine glass has a stem and holds ice.</li>
<li class="flag"><b>Cut for length:</b> the Margarita and the Nick &amp; Nora glass, to stay at 4 drinks and about 25 s.</li>
<li class="flag"><b>The hand on the stem</b> (1 credit) may come out badly. If it does, the STEM label carries the beat.</li></ul></section>
<section class="card ask"><h2>Your call</h2><ul><li>Pick a hook (H1 is recommended), and approve the script, the bm_lewis voice and the Flat-vector look. After that, the next step is the 10 paid images (10 credits).</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_ref_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
