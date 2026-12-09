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
HOOKS = [("H1", "recommended", "Why is a Negroni stirred, not <b>shaken</b>?", "NEGRONI<br>STIRRED, NOT SHAKEN?", "“Shaken” at 1.44 s · ends 1.98 s", "Your exact question. Stirred against shaken in one breath, and the drink is named in the first four words."),
         ("H3", "", "Why is a Negroni <b>never</b> shaken?", "NEGRONI<br>NEVER SHAKEN?", "“Never” at 1.00 s · ends 1.78 s", "Shorter and bolder, but the word “stirred” is only on screen."),
         ("H4", "", "Why stir a Negroni, not <b>shake</b> it?", "WHY STIR<br>A NEGRONI?", "“Shake” at 1.23 s · ends 1.80 s", "The same promise as H1, a little clipped."),
         ("H2", "", "Why do bartenders <b>stir</b> a Negroni?", "WHY BARTENDERS<br>STIR NEGRONIS", "“Stir” at 1.02 s · ends 1.89 s", "Adds who does it, but loses the shaken contrast."),
         ("H5", "", "<b>Never</b> shake a Negroni.", "NEVER SHAKE<br>A NEGRONI", "Ends 1.42 s", "The fastest and boldest, but it isn't a question, so it breaks the round-2 brief. A fallback only."),
         ("H6", "", "<b>Shaking</b> ruins a Negroni.", "SHAKING<br>RUINS IT", "Ends 1.44 s", "Overclaims: in Punch's 2019 test, tasters couldn't tell stirred from lightly shaken. I'd drop it.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Negroni Stirred Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F3EEF2;--panel:#FCF9FB;--fg:#1A1420;--muted:#62566B;--accent:#D4263A;--amber:#B8740F;--olive:#2F7D6A;--line:#E3D8E1;--plate:#1A1420;--plfg:#FFF3EE;--glow:0 0 0 transparent;--shadow:0 2px 0 #DCCFD8;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#16121B;--panel:#201A27;--fg:#F4ECF0;--muted:#B2A4B9;--accent:#FF5266;--amber:#FFB547;--olive:#6FD3B6;--line:#342A3D;--plate:#0E0B12;--plfg:#FFF3EE;--glow:0 0 18px #FF3B3B55;--shadow:0 2px 0 #0B080E;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#16121B;--panel:#201A27;--fg:#F4ECF0;--muted:#B2A4B9;--accent:#FF5266;--amber:#FFB547;--olive:#6FD3B6;--line:#342A3D;--plate:#0E0B12;--plfg:#FFF3EE;--glow:0 0 18px #FF3B3B55;--shadow:0 2px 0 #0B080E;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,46px)/1.08 Archivo,system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:6px;padding:22px;display:grid;gap:12px;min-width:0}}
h2{{margin:0;font:800 21px/1.2 Archivo,system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.para{{font:500 19px/1.65 Archivo,system-ui,sans-serif;max-width:64ch}}
.vs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}}
.v{{display:grid;gap:8px;border:1px solid var(--line);border-radius:6px;padding:14px;align-content:start;min-width:0}}
.v.rec{{border:2px solid var(--accent)}}audio{{width:100%}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
.plate{{background:var(--plate);color:var(--plfg);border-radius:4px;padding:18px 12px;text-align:center;font:800 20px/1.15 Archivo,system-ui,sans-serif;letter-spacing:.04em;text-shadow:0 0 6px #FF3B3B,0 0 16px #FF3B3B88;box-shadow:var(--glow)}}
.spoken{{font:700 17px/1.4 Archivo,system-ui,sans-serif}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:900px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px;display:grid;gap:8px}}
.flag{{border-left:4px solid var(--amber);padding-left:12px;list-style:none;margin-left:-18px}}
.ask li{{list-style:none;margin-left:-18px;border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">035 · Round 2 · Bar rituals No. 2 · Neon at night · Kokoro bf_isabella · 25.0 s · 0 credits so far</p>
<h1>Why is a Negroni <span>stirred, not shaken?</span></h1>
<p class="m">A “why” question on a famous drink, built like 014 (three beans, 76,464 views). The answer is held back until 68–86 % of the reel to keep people watching.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read, Kokoro bf_isabella, 25.0 s (speech ends 23.6 s)</p>{audio("draft")}
<p class="m">The audio may not play in every viewer, so the same takes are also sent as MP3 files.</p></section>
<section class="card"><h2>The hook: six takes, all timed</h2><div class="vs">{hooks}</div>
<p class="m">Frame 0: a neon-lit Negroni on a dark bar with a bar spoon already turning in it, ice clicking, and the question buzzing on like a neon tube.</p></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2>{table(B, "Times from the draft read (vo/timeline.json).")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Every claim has two opened sources:</b> IBA, Tasting Table (2022, 2024), VinePair (2020), Mental Floss (2014) and Punch (2019).</li>
<li class="flag"><b>What is not claimed:</b> that shaking changes the taste. Punch's tasters couldn't tell stirred from lightly shaken, and the bubbles faded fast, so the script talks about bubbles, cloudiness, water and texture only.</li>
<li class="flag"><b>Pronunciation:</b> the transcriber hears “a Negroni” as “an agroni”, but by ear it reads as “a Negroni”. Please listen to H1.</li>
<li class="flag"><b>Images:</b> 10 paid Seedream stills (about 10 credits). Nothing has been generated yet.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H1 (recommended), H3 or H4?</li><li><b>Voice:</b> bf_isabella?</li>
<li><b>Approve the script, the beat sheet, Neon at night, and about 10 credits for images?</b></li></ul></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
