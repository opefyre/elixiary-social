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
HOOKS = [("H1", "recommended", "Scotch can't exist without <b>bourbon</b>.", "SCOTCH CAN'T EXIST<br>WITHOUT BOURBON",
          "Ends 1.78 s", "Both drinks named, an exaggerated verdict; “nine in ten” pays it straight away."),
         ("H2", "", "Scotch lives in bourbon's old <b>barrels</b>.", "SCOTCH LIVES IN<br>BOURBON'S OLD BARRELS",
          "Ends 1.97 s", "Literally true, but less punchy."),
         ("H3", "", "Most Scotch ages in bourbon's old <b>barrels</b>.", "MOST SCOTCH AGES IN<br>BOURBON'S OLD BARRELS",
          "Ends 2.09 s", "The most precise, and just over 2 s."),
         ("H4", "", "Never tell a Scotch fan this about <b>bourbon</b>.", "NEVER TELL A SCOTCH FAN<br>THIS ABOUT BOURBON",
          "Ends 2.14 s", "An order, but “this” hides the fact.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Bourbon Scotch Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F6E3DA;--panel:#FCF1EB;--fg:#3A2620;--muted:#7A5E54;--accent:#B5562F;--amber:#C98A2B;--olive:#4F7A5A;--line:#EBCFC2;--plate:#F2C9B8;--shadow:0 3px 0 #E7C2B2;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1E1614;--panel:#281D1A;--fg:#F5E6DF;--muted:#C4A99E;--accent:#F08A5D;--amber:#E7B25E;--olive:#93C9A0;--line:#3D2D28;--plate:#4A3029;--shadow:0 3px 0 #120D0B;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1E1614;--panel:#281D1A;--fg:#F5E6DF;--muted:#C4A99E;--accent:#F08A5D;--amber:#E7B25E;--olive:#93C9A0;--line:#3D2D28;--plate:#4A3029;--shadow:0 3px 0 #120D0B;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,46px)/1.08 Fredoka,system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:6px;padding:22px;display:grid;gap:12px;min-width:0}}
h2{{margin:0;font:800 21px/1.2 Fredoka,system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.para{{font:500 19px/1.65 Fredoka,system-ui,sans-serif;max-width:64ch}}
.vs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}}
.v{{display:grid;gap:8px;border:1px solid var(--line);border-radius:6px;padding:14px;align-content:start;min-width:0}}
.v.rec{{border:2px solid var(--accent)}}audio{{width:100%}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
.plate{{background:var(--plate);box-shadow:3px 5px 0 rgba(20,15,10,.25);border-radius:18px;padding:16px 12px;text-align:center;font:800 19px/1.2 Fredoka,system-ui,sans-serif;letter-spacing:.03em;transform:none}}
.spoken{{font:700 17px/1.4 Fredoka,system-ui,sans-serif}}
.frames{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}.frames img{{width:100%;max-width:100%;border-radius:4px;border:1px solid var(--line)}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:900px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px;display:grid;gap:8px}}
.flag{{border-left:4px solid var(--amber);padding-left:12px;list-style:none;margin-left:-18px}}
.ask li{{list-style:none;margin-left:-18px;border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">008 · What's the difference? No. 2 · Emma (series voice) · Soft 3D clay (series look) · ~25 s · 0 credits so far</p>
<h1>Scotch can't exist <span>without bourbon.</span></h1>
<p class="m">A general drinks topic with no app line, aimed at views and sends. The one difference most people don't know is the barrel. By US law, bourbon must age in brand-new charred oak, so each barrel is used once, and about nine in ten Scotch barrels once held bourbon.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read: Emma (bf_emma, series voice), 24.8 s</p>{audio("draft")}</section>
<section class="card"><h2>The hook: both drinks and a verdict, under 2 s</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Soft 3D clay (series look, as gin vs vodka)</h2><p class="m">Frame 0 is the Scotch bottle climbing out of a bourbon barrel. After it come the first free props on the empty clay set: the brand-new charred barrel, the ship taking barrels to Scotland, and the glass. The single barrel (for the 9-in-10 row) and the bottle are still generating.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the turn (“But Scotch has no new-barrel rule…”), with a held gap and a wood thunk. The music builds to full on “seventy percent”, and the reel ends on the glass beside the bourbon barrel and the logo.</p>{table(B, "Optional Kling clip on frame 0 (owner's call).")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>An independent script review changed it (6.5 → 8.0 → fixes, projected 8.7).</b> v1 wasn't really a “difference” episode and had no turn. v2.1 states the difference outright (“no new-barrel rule”), drops “happily”, “can” and “And”, and ends on “your Scotch”.</li>
<li class="flag"><b>Sources:</b> US bourbon rule, new charred oak containers (27 CFR 5.143); UK Scotch Whisky Regulations 2009 (oak casks, at least 3 years, no new-cask rule); about 90% of Scotch casks are ex-bourbon (SMWS, Gavin D Smith 2024; Whisky Advocate 2019); the cask gives “up to 70%” of the flavour (industry estimate, so we say “up to”).</li>
<li class="flag"><b>The hook is a deliberate exaggeration.</b> Scotch could use other casks, but the line is paid at once by the real 9-in-10 figure.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H1 (recommended), H2, H3 or H4?</li>
<li><b>Approve the script and the beat sheet?</b> Voice and look are the approved series ones.</li>
<li><b>Optional Kling clip (7.5 credits, 45 left):</b> frame 0 moving, with the bottle wriggling out of the barrel. Without it, frame 0 uses a slow push-in and a lid bounce (0 credits).</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
