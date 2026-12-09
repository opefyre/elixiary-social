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
HOOKS = [("H7", "recommended", "Espresso Martini, always <b>three</b> beans.", "ESPRESSO MARTINI<br>THE 3-BEAN RULE",
          "“Three” at 1.38 s · ends 1.96 s", "The drink comes first, then an order. Read at 1.32× to land under 2 s, so please judge the speed by ear."),
         ("H4", "", "Espresso Martini beans are a <b>wish</b>.", "ESPRESSO MARTINI<br>BEANS ARE A WISH",
          "“Wish” at 1.75 s · ends 2.05 s", "It describes rather than orders, and the stressed word comes last."),
         ("H6", "", "<b>Never</b> put two beans on an Espresso Martini.", "NEVER<br>TWO BEANS",
          "“Never” at 0.0 s · ends 2.51 s", "The boldest order, but too long. One source also says two beans mean “luck and love”.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Three Beans Script</title>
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
<header style="display:grid;gap:6px"><p class="ey">014 · NEW series: Bar rituals No. 1 · NEW look: Neon at night · NEW voice: Kokoro bm_george · 19.5 s · 0 credits</p>
<h1>Espresso Martini, <span>always three beans.</span></h1>
<p class="m">This is a short “why do bartenders do that?” explainer, and the goal is saves. 012 is queued for Fri 6 Nov, so this reel would go in one of the open slots on 7–11 Nov. 013 (Thanksgiving punch) comes next.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read in the new voice, Kokoro bm_george (British male, free), 19.5 s</p>{audio("draft")}
<p class="m">ElevenLabs is out of quota, so this is the free Kokoro voice you picked. It's a new narrator for the program, so please judge the voice itself, as well as the 1.32× hook against the slower lines after it.</p></section>
<section class="card"><h2>The hook: the drink first, then an order</h2><div class="vs">{hooks}</div>
<p class="m">Frame 0: a neon-lit Espresso Martini on a dark brick bar, three beans glowing on the foam, the text buzzing on like a neon tube.</p></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the neon fly (“with the fly”). Peak 2 is the three beans lighting up one by one as health, wealth and happiness, with the music swelling into it.</p>{table(B, "Assets", ()) if False else table(B, "Music t1. Voice bm_george (new).")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Two independent reviews changed the script (6.5, then 8.0, then fixes applied).</b> v1 gave the Espresso Martini the sambuca meaning without a source, and said “never float two”, which one source contradicts: it says two beans mean “luck and love”. v2 sources the meaning for the Espresso Martini itself.</li>
<li class="flag"><b>“Con la mosca” has no number on purpose.</b> Wikipedia ties the name to one bean and The Takeout ties it to three, so the line only says the shot is called that.</li>
<li class="flag"><b>Not claimed:</b> that the drink's creator borrowed the garnish from sambuca. Accounts disagree on when the beans were added.</li>
<li class="flag"><b>Sources (all opened):</b> the IBA Espresso Martini (3 coffee beans); Wikipedia “Sambuca”; The Takeout (Erica Martinez, 3 Apr 2025); the Grey Goose FAQ; VinePair (2025).</li>
<li class="flag"><b>Length:</b> 19.5 s, shorter than usual. It's one connected thought, so I haven't padded it.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H7 (recommended), H4 or H6?</li><li><b>Voice:</b> keep bm_george for this reel?</li>
<li><b>Approve the script, the beat sheet and the Neon at night look?</b> This reel needs no clips (0 credits).</li></ul></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
