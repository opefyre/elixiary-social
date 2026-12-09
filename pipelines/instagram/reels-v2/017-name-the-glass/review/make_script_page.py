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
HOOKS = [("H1", "recommended", "Can you name these four <b>cocktails</b>?", "NAME ALL 4?", "Ends 1.39 s", "A plain short question; four glasses on screen are the challenge. The script reviewer's pick."),
         ("H2", "", "Name these four cocktails by the <b>glass</b>.", "NAME THEM<br>BY THE GLASS", "Ends 1.91 s", "An order that states the rule of the game; slower."),
         ("H3", "", "Only bartenders get all <b>four</b> of these.", "ONLY BARTENDERS<br>GET ALL 4", "Ends 1.98 s", "A dare, but an exaggerated status claim."),
         ("H4", "", "Most people miss number <b>four</b>.", "MOST PEOPLE<br>MISS NO. 4", "Ends 1.51 s", "A curiosity gap; “most people” isn't sourced."),
         ("H5", "", "Four glasses. Name every <b>cocktail</b>.", "4 GLASSES.<br>NAME EVERY COCKTAIL", "Ends 1.95 s", "Two beats; the voice misreads “Four” as “For”.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Name The Glass Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#FBF1E3;--panel:#FFF8EE;--fg:#1E273A;--muted:#5A6275;--accent:#D7372B;--amber:#F79A3E;--olive:#2F7A5F;--line:#EADCC6;--plate:#1E273A;--shadow:0 3px 0 #E2D2B8;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#141A28;--panel:#1C2436;--fg:#F4EADB;--muted:#A9B1C4;--accent:#FF6B5C;--amber:#F7A955;--olive:#7CC7A6;--line:#2C3650;--plate:#0E1320;--shadow:0 3px 0 #0A0E18;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#141A28;--panel:#1C2436;--fg:#F4EADB;--muted:#A9B1C4;--accent:#FF6B5C;--amber:#F7A955;--olive:#7CC7A6;--line:#2C3650;--plate:#0E1320;--shadow:0 3px 0 #0A0E18;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,46px)/1.08 'Plus Jakarta Sans',system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:6px;padding:22px;display:grid;gap:12px;min-width:0}}
h2{{margin:0;font:800 21px/1.2 'Plus Jakarta Sans',system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.para{{font:500 19px/1.65 'Plus Jakarta Sans',system-ui,sans-serif;max-width:64ch}}
.vs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}}
.v{{display:grid;gap:8px;border:1px solid var(--line);border-radius:6px;padding:14px;align-content:start;min-width:0}}
.v.rec{{border:2px solid var(--accent)}}audio{{width:100%}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
.plate{{color:#FBF1E3;text-shadow:3px 3px 0 #0B1020;background:var(--plate);box-shadow:3px 5px 0 rgba(20,15,10,.25);border-radius:18px;padding:16px 12px;text-align:center;font:800 19px/1.2 'Plus Jakarta Sans',system-ui,sans-serif;letter-spacing:.03em;transform:none}}
.spoken{{font:700 17px/1.4 'Plus Jakarta Sans',system-ui,sans-serif}}
.frames{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}.frames img{{width:100%;max-width:100%;border-radius:4px;border:1px solid var(--line)}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:900px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px;display:grid;gap:8px}}
.flag{{border-left:4px solid var(--amber);padding-left:12px;list-style:none;margin-left:-18px}}
.ask li{{list-style:none;margin-left:-18px;border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">017 · NEW format: quiz · Name the cocktail No. 1 · NEW voice: Kokoro am_adam · Flat-vector (approved) · ~31 s · 0 credits</p>
<h1>Can you name these <span>four cocktails?</span></h1>
<p class="m">A general drinks quiz with no app line, aimed at comments and views. Four classic serves from easy to hard. Each clue is followed by a short guessing pause, then the answer. The last one is the trap: it looks like a Mojito, but it's a Mint Julep.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read in the NEW voice: Kokoro am_adam (American male, free), 31.4 s, with the guessing pauses</p>{audio("draft")}
<p class="m">This is a new narrator for the program, so please judge the voice itself as well as the script.</p></section>
<section class="card"><h2>The hook: a short question, under 2 s</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Flat-vector explainer (approved, as 004 freezer ice)</h2><p class="m">Below are frames from 004 for reference: navy, cream, orange and red, with bold cream type. The four serves (a salt-rimmed Margarita, a copper mug, an Old Fashioned with one big cube, a frosted silver julep cup) will be free flat-vector cut-outs. I'll generate them after you approve, because the shared Higgsfield account is busy with another project right now.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Each round runs clue → guess → answer. During the guess pause a ring timer ticks around the number and the music thins, then the answer stamps in with a bright hit. Peak 1 is "number four is hard" (the light dims). Peak 2, the biggest moment, is the reveal: MOJITO? is struck out, then MINT JULEP ✓.</p>{table(B, "Four rounds, the last one darker and longer.")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>An independent script review changed it (7.8 → 8.6 PASS).</b> v1's clues were fragments, and “ice cold” was filler. The Julep was called hard without a reason. Now its answer names the trap: “made with bourbon, not rum.”</li>
<li class="flag"><b>Sources (all opened):</b> the IBA official specs for the Margarita (salt rim), Moscow Mule (mule cup, lime), Old Fashioned (orange zest), Mint Julep (stainless julep cup, frosted, bourbon) and Mojito (white rum); Wikipedia's Moscow mule page (served in a copper mug); Wikipedia's Mint julep page (silver or pewter cup, crushed ice).</li>
<li class="flag"><b>The comment ask is in the caption only</b> (“How many did you get? Comment your score”), not in the voice.</li>
<li class="flag"><b>New format, so the next step after this</b> is the first 5 seconds animated for your OK, then the full build.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H1 (recommended), H2, H3, H4 or H5?</li><li><b>Voice:</b> keep am_adam for this reel?</li>
<li><b>Approve the script and the beat sheet?</b> 0 clips, 0 credits.</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
