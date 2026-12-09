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
HOOKS = [("H4", "recommended", "Why is Margarita salt on <b>half</b> the rim?", "HALF THE RIM?<br>MARGARITA", "“Half” at 1.40 s · ends 1.94 s", "Your question, one word lighter, and under 2 seconds."),
         ("H1", "your exact line", "Why is a Margarita salted on <b>half</b> the rim?", "HALF THE RIM?<br>MARGARITA", "“Half” at 1.63 s · ends 2.17 s", "Over the 2-second limit (2.06 s even sped up). Usable with the same waiver as 014."),
         ("H2", "", "Why does a Margarita get <b>half</b> a salt rim?", "HALF A<br>SALT RIM?", "“Half” at 1.15 s · ends 1.95 s", "Fine, but “get” is soft."),
         ("H3", "", "Why only <b>half</b> a salt rim on a Margarita?", "ONLY HALF<br>SALTED?", "“Half” at 0.34 s · ends 1.88 s", "Fastest stress, but the drink comes last."),
         ("H5", "", "Why salt just <b>half</b> a Margarita rim?", "SALT JUST<br>HALF?", "“Half” at 0.80 s · ends 1.88 s", "Sounds like an instruction."),
         ("H6", "", "<b>Never</b> salt the whole Margarita rim.", "NEVER SALT<br>THE WHOLE RIM", "Ends 1.82 s", "Not a question. Fallback only.")]
hooks = "".join(f"""<div class='v{" rec" if tag == "recommended" else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Margarita Half Rim Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F3EEF2;--panel:#FCF9FB;--fg:#1A1420;--muted:#62566B;--accent:#9E1F1A;--amber:#B8740F;--olive:#2F7D6A;--line:#E3D8E1;--plate:#EFE6D0;--plfg:#2A2420;--glow:0 0 0 transparent;--shadow:0 2px 0 #DCCFD8;color-scheme:light}}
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
.plate{{background:var(--plate);color:var(--plfg);border-radius:4px;padding:18px 12px;text-align:center;font:800 20px/1.15 Archivo,system-ui,sans-serif;letter-spacing:.04em;box-shadow:var(--glow)}}
.spoken{{font:700 17px/1.4 Archivo,system-ui,sans-serif}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:900px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px;display:grid;gap:8px}}
.flag{{border-left:4px solid var(--amber);padding-left:12px;list-style:none;margin-left:-18px}}
.ask li{{list-style:none;margin-left:-18px;border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">041 · Round 2 · Bar rituals No. 4 · Soft 3D clay · Kokoro af_heart · 21.5 s · 0 credits so far</p>
<h1>Why is Margarita salt on <span>half the rim?</span></h1>
<p class="m">A “why” question on a famous drink, built like 014 (three beans, 76k views). The answer starts at 56 % and the how-to fills 76–94 %.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read, Kokoro af_heart, 21.5 s (speech ends 20.1 s)</p>{audio("draft")}
<p class="m">The same takes are also sent as MP3 files.</p></section>
<section class="card"><h2>The hook: six takes, all timed</h2><div class="vs">{hooks}</div>
<p class="m">Frame 0: a clay Margarita turning slowly so the salted half comes into view, with the question on screen.</p></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2>{table(B, "Times from the draft read (vo/timeline.json).")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Not a repeat of 010:</b> 010 was what salt does to taste. This one is where the salt goes and how to do it. No taste-science line at all.</li>
<li class="flag"><b>Sources:</b> VinePair (2018), Feast + West (2024), PUNCH, Mashed (2020), each opened. Every line has two sources.</li>
<li class="flag"><b>The answer comes a little early</b> (56–75 %) because the reel is short; the how-to holds the end.</li>
<li class="flag"><b>Clean half rim:</b> image models like to salt the whole rim or the inside. Every prompt says exactly where, and I'll reject any image that gets it wrong.</li>
<li class="flag"><b>Images:</b> 10 paid Seedream stills (about 10 credits). Nothing generated yet.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H4 (recommended), or H1 (your exact line, 2.17 s)?</li><li><b>Voice:</b> af_heart?</li>
<li><b>Approve the script, the beat sheet, Soft 3D clay, and about 10 credits for images?</b></li></ul></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
