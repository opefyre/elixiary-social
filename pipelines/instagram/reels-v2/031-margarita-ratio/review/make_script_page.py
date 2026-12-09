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
HOOKS = [("H3", "recommended", "<b>Stop</b> free-pouring your Margarita.", "STOP<br>FREE-POURING", "Ends 1.67 s · score 88", "An order on a named drink, the 021 winner's shape. The jigger pour at the end pays it exactly."),
         ("H2", "", "Every Margarita is <b>two, one, one</b>.", "2 · 1 · 1", "Ends 2.00 s · score 83", "The number as the hook; on the 2.0 s limit; gives the ratio away early."),
         ("H1", "", "<b>Never</b> pour a Margarita by eye.", "NEVER<br>BY EYE", "Ends 1.62 s · score 82", "Strong order; “by eye” is a little less everyday than “free-pour”."),
         ("H4", "", "Why is a Margarita <b>two, one, one</b>?", "WHY 2 · 1 · 1?", "Ends 1.88 s · score 78", "Short “why” question; the reel answers how, not why."),
         ("H5", "", "A great Margarita takes one <b>jigger</b>.", "ONE<br>JIGGER", "Ends 1.92 s · score 72", "On premise but too mild (no never / stop / every).")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Margarita Ratio Script</title>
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
<header style="display:grid;gap:6px"><p class="ey">031 · Bar math No. 2 · Kokoro bf_isabella (approved) · Papercraft models (series look) · 25.0 s · ~10 paid images on approval</p>
<h1>Stop free-pouring <span>your Margarita.</span></h1>
<p class="m">Round 2 ratio reel, modelled on 021. A Margarita is two, one, one, and a 1 oz / 2 oz jigger already holds those numbers. The full pour lands at 64–81 % to hold watch time.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read: Isabella (bf_isabella), 25.0 s</p>{audio("draft")}</section>
<section class="card"><h2>The hook: names the drink, under 2 s</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Papercraft models (scored 58/65)</h2><p class="m">Same world as 021, the round-1 winner. Card tents 2 · 1 · 1 stay on the mat while a folded-card jigger pours. Ten paid Seedream images (1 credit each) once you approve, clean rims and an even half salt rim, no text in any image. No clips. Reference frames from 021.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the turn (“But skip the recipe card…”). Peak 2 is the jigger pour. The music swells only in the gap before the last line.</p>{table(B, "Mix: the music ride (narration on top; swells only in gaps).")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>The official IBA Margarita is not 2:1:1.</b> It's 50 ml tequila, 20 ml triple sec, 15 ml lime. The 2:1:1 pour comes from The Takeout, Brit + Co and Mental Floss. The script never says “official”; the caption can mention the IBA pour.</li>
<li class="flag"><b>Not every jigger is 1 oz / 2 oz.</b> Many are 1.5 / 0.75 or 1 / 1.5 oz. The script describes the jigger on screen. The 1 oz / 2 oz size is backed by retailer listings (Winco J-5, Choice, American Metalcraft J205).</li>
<li class="flag"><b>Repeats 021's Margarita.</b> 021 showed a Margarita on 2:1:1 as one of three drinks. This reel adds the jigger as the new idea.</li>
<li class="flag"><b>s06 names the same three ingredients as s03.</b> That's on purpose: s06 puts them on the jigger, and that's the payoff.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H3 (recommended), H2, H1, H4 or H5?</li>
<li><b>Approve the script, the beat sheet, the papercraft look and bf_isabella?</b> About 10 credits for paid images, not spent yet.</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, '..', '021-sour-ratio', 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "..", "021-sour-ratio", "review"))) if f.startswith("frame_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
