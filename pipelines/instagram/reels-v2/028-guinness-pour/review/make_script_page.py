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
HOOKS = [("H1", "recommended", "Why does a Guinness take <b>two minutes</b> to pour?", "WHY 2 MINUTES<br>FOR A GUINNESS?", "Ends 2.06 s · score 84", "Your draft. It promises exactly what the reel delivers: why the wait. It runs 0.06 s over 2.0 s (014 was 2.1 s). The text carries it from frame 0."),
         ("H3", "", "Never <b>rush</b> a pint of Guinness.", "NEVER RUSH<br>A GUINNESS", "Ends 1.56 s · score 83", "The fastest strong order. The reel explains why you can't rush it."),
         ("H2", "", "A Guinness takes <b>two minutes</b> to pour.", "A GUINNESS<br>= 2 MINUTES", "Ends 1.69 s · score 80", "A flat statement of the fact. The question is implied, not asked.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Guinness Pour Script</title>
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
<header style="display:grid;gap:6px"><p class="ey">028 · Bar rituals No. 2 · bm_lewis · Editorial collage · 23.5 s · 11 image credits planned</p>
<h1>Why does a Guinness take <span>two minutes</span> to pour?</h1>
<p class="m">A "why" explainer, the same shape as 014 (three beans). Guinness pours with mostly nitrogen, so its bubbles are tiny and rise slowly. The pint surges first, so it's filled three-quarters at an angle and left to settle. Then it's filled to the brim for the creamy head. It ends on the brand's own number, 119.5 seconds, which answers the hook.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read: bm_lewis, 23.5 s of speech</p>{audio("draft")}</section>
<section class="card"><h2>The hook: three of six (all six are in script.md)</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Editorial collage (scored 62 of 65)</h2><p class="m">A stout is black and cream, so the look's black-and-white halftone shows the surge and the head at full contrast. Red paper scraps carry the numbers: 2:00, ¾, 45° and 119.5 s. None of the last six reels used this look. It was last used on 015. The plan is 11 Seedream stills at 1 credit each, so 11 credits in all, with no clips. No glass or tap carries a logo or a harp.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the turn (“small bubbles rise slowly… surges like a storm”). Peak 2 is the payoff (“a creamy head in 119.5 seconds”). The music swells only in the gap before the last line.</p>{table(B, "Mix: the music ride (narration on top; swells only in gaps).", drop=("Speed", "Pitch", "Gap before", "Learns"))}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Sources (all opened):</b> Guinness's official Draught page (45°, three-quarters, let the surge settle, top up, creamy head); a Guinness brewery ambassador on KQED/NPR (about 75 % nitrogen, 25 % CO₂, tiny bubbles); Kegworks and Alcohol Professor (119.5 s); and a University of Limerick study (small, slow bubbles and the cascade).</li>
<li class="flag"><b>119.5 seconds is Guinness's own number.</b> Two outlets report it, but they differ on whether it ends at the top-up or after it. Both come to about two minutes. The caption will say it's the brand's figure.</li>
<li class="flag"><b>Not claimed:</b> that a rushed pint tastes different (VinePair disputes it), the 1959 history, and the can widget.</li>
<li class="flag"><b>Hook timing:</b> H1 ends at 2.06 s, just over the 2.0 s line. H3 (1.56 s) and H2 (1.69 s) both fit inside it.</li>
<li class="flag"><b>Ear check:</b> “three-quarters” and “one hundred nineteen and a half” sound clean. I changed “wait” to “pause” because the transcriber heard “weight”.</li>
<li class="flag"><b>Logos:</b> generated taps and glasses often grow logos. Every prompt bans them, and I check each still before using it.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H1, your draft, is the one I recommend. H3 and H2 are the alternatives.</li>
<li><b>Script, look and voice:</b> the script above, in Editorial collage, voiced by bm_lewis.</li>
<li><b>Next, once you approve:</b> 11 paid Seedream images, about 11 credits.</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_ref_")) or "<p class='m'>No reference frames yet. They come after you approve the images.</p>"
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
