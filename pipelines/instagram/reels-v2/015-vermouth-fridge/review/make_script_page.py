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
HOOKS = [("H1", "recommended", "Never keep <b>vermouth</b> on the shelf.", "NEVER KEEP VERMOUTH<br>ON THE SHELF",
          "“Vermouth” at 0.7 s · ends 1.6 s", "The drink, an order, and the exact mistake people make."),
         ("H6", "", "Your vermouth is <b>dying</b> on the shelf.", "YOUR VERMOUTH IS<br>DYING ON THE SHELF",
          "Ends 1.7 s", "A personal, exaggerated verdict (the reviewer's option)."),
         ("H3", "", "Never drink month-old <b>vermouth</b>.", "NEVER DRINK<br>MONTH-OLD VERMOUTH",
          "Ends 1.65 s", "Sharper, but “month-old” needs explaining."),
         ("H5", "", "Stop storing vermouth like <b>whiskey</b>.", "STOP STORING VERMOUTH<br>LIKE WHISKEY",
          "Ends 1.7 s", "A contrast with the spirits on the same shelf.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Vermouth Fridge Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#EFE6D6;--panel:#F8F2E8;--fg:#151313;--muted:#5E554B;--accent:#C9281F;--amber:#B07A1C;--olive:#3F6B4A;--line:#DED2BF;--plate:#F6EBD9;--shadow:0 2px 0 #D5C7B2;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#191614;--panel:#221E1B;--fg:#F1EAE0;--muted:#B5AA9C;--accent:#EE5A4F;--amber:#E2AE55;--olive:#8FC39B;--line:#38312B;--plate:#2E2823;--shadow:0 2px 0 #0F0D0B;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#191614;--panel:#221E1B;--fg:#F1EAE0;--muted:#B5AA9C;--accent:#EE5A4F;--amber:#E2AE55;--olive:#8FC39B;--line:#38312B;--plate:#2E2823;--shadow:0 2px 0 #0F0D0B;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,46px)/1.08 Archivo,system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:6px;padding:22px;display:grid;gap:12px;min-width:0}}
h2{{margin:0;font:800 21px/1.2 Archivo,system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.para{{font:500 19px/1.65 Archivo,system-ui,sans-serif;max-width:64ch}}
.vs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}}
.v{{display:grid;gap:8px;border:1px solid var(--line);border-radius:6px;padding:14px;align-content:start;min-width:0}}
.v.rec{{border:2px solid var(--accent)}}audio{{width:100%}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
.plate{{background:var(--plate);box-shadow:3px 5px 0 rgba(20,15,10,.25);border-radius:2px;padding:16px 12px;text-align:center;font:800 19px/1.2 Archivo,system-ui,sans-serif;letter-spacing:.03em;transform:rotate(-1.5deg)}}
.spoken{{font:700 17px/1.4 Archivo,system-ui,sans-serif}}
.frames{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}.frames img{{width:100%;max-width:100%;border-radius:4px;border:1px solid var(--line)}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:900px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px;display:grid;gap:8px}}
.flag{{border-left:4px solid var(--amber);padding-left:12px;list-style:none;margin-left:-18px}}
.ask li{{list-style:none;margin-left:-18px;border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">015 · Myth / tip · NEW voice: Kokoro am_michael · NEW look: Editorial collage · ~25 s · 0 credits</p>
<h1>Never keep vermouth <span>on the shelf.</span></h1>
<p class="m">A general drinks topic with no app line, aimed at views and saves. Most home bars keep an open vermouth on the shelf for months. It's wine, so it goes stale. A test kitchen found shelf bottles tasted flat after a month, while fridge bottles stayed good for two.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read in the NEW voice: Kokoro am_michael (American male, free), 25.5 s</p>{audio("draft")}
<p class="m">This is a new narrator for the program, so please judge the voice itself as well as the script.</p></section>
<section class="card"><h2>The hook: the drink and an order, under 2 s</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Editorial collage (first use)</h2><p class="m">Black-and-white halftone photo cut-outs with torn white edges and tape on torn cream paper, with the words as crooked red and cream paper scraps. These are the first free props, cut out for the reel.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the fridge swinging open (“But in the fridge…”). The music builds to full on “lives in the fridge”, and the reel ends on the Martini.</p>{table(B, "Voice: NEW Kokoro am_michael.")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>An independent script review changed it (7.0 → 8.3 → fixes, projected 8.8).</b> v1 ended on “That flat Negroni was never your fault”, but the test used dry vermouth and a Negroni uses sweet, so the ending now names the Martini, which does use dry. v1 also said “two months” twice.</li>
<li class="flag"><b>Sources (all opened):</b> EU Regulation 251/2014 via Camper English, Alcademics 2020 (vermouth is an aromatised wine with alcohol added); VinePair, Adam Teeter 2021 (“it spoils like wine”, refrigerate after opening); America's Test Kitchen (open bottles: flat after a month on the shelf, good for two months in the fridge).</li>
<li class="flag"><b>Caption only:</b> the nuance that the test was dry vermouth, opened, at room temperature.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H1 (recommended), H6, H3 or H5?</li><li><b>Voice:</b> keep am_michael for this reel?</li>
<li><b>Approve the script, the beat sheet and the Editorial collage look?</b> 0 clips, 0 credits.</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
