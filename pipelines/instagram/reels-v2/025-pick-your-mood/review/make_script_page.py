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
HOOKS = [("H7", "recommended", "Never drink Negroni at <b>noon</b>.", "NO NEGRONI<br>BEFORE SUNSET",
          "“Noon” at 1.26 s · ends 1.49 s", "An order, not a pairing. Negroni is word 3, and it's the fastest of the three. The reel pays it off: noon is Spritz, evening is Negroni."),
         ("H8", "", "Negroni at noon is a <b>crime</b>.", "NO NEGRONI<br>BEFORE SUNSET",
          "“Crime” at 1.15 s · ends 1.43 s", "The drink is word 1, and “crime” is the biggest word. A bit jokier."),
         ("H6", "", "Never drink Negroni before <b>sunset</b>.", "THE NEGRONI<br>HOUR",
          "“Sunset” at 1.49 s · ends 1.99 s", "Same order with a softer word, right on the 2.0 s line.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
MOODS = [("1", "Sunny afternoon", "Spritz", "mostly bubbles, over ice", "#E9A23B"),
         ("2", "Slow evening", "Negroni", "bitter enough to sip slowly", "#B5482F"),
         ("3", "Big night out", "Espresso Martini", "a shot of espresso", "#3B3550"),
         ("4", "Good news at midnight", "French 75", "Champagne, and named after a cannon", "#7A8B3E"),
         ("5", "Rainy night in", "Hot Toddy", "whisky and honey in hot water", "#5E6E86")]
moods = "".join(f"<div class='mood' style='--c:{c}'><span class='n'>{n}</span><p class='mt'>{m}</p><p class='dk'>{d}</p><p class='m'>{w}</p></div>" for n, m, d, w, c in MOODS)
page = f"""<title>Pick Your Mood Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F3EBDD;--panel:#FBF6EC;--fg:#2A211B;--muted:#6E5F52;--accent:#B5482F;--olive:#6F7F36;--ochre:#C98A2B;--line:#E2D6C3;--plate:#EFE3CF;--shadow:0 2px 0 #D9CBB4}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1D1915;--panel:#26211C;--fg:#F1E8DA;--muted:#B3A391;--accent:#E07656;--olive:#A9BA6A;--ochre:#E2AC55;--line:#3A322A;--plate:#312A23;--shadow:0 2px 0 #14110E;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1D1915;--panel:#26211C;--fg:#F1E8DA;--muted:#B3A391;--accent:#E07656;--olive:#A9BA6A;--ochre:#E2AC55;--line:#3A322A;--plate:#312A23;--shadow:0 2px 0 #14110E;color-scheme:dark}}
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
.plate{{background:var(--plate);box-shadow:var(--shadow);border-radius:4px;padding:16px 12px;text-align:center;font:800 20px/1.15 Archivo,system-ui,sans-serif;letter-spacing:.03em;transform:rotate(-1deg)}}
.spoken{{font:700 17px/1.4 Archivo,system-ui,sans-serif}}
.moods{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}}
.mood{{position:relative;border-radius:4px;background:var(--plate);box-shadow:var(--shadow);padding:14px 14px 14px 18px;display:grid;gap:4px;border-left:6px solid var(--c)}}
.mood .n{{position:absolute;top:10px;right:12px;font:800 22px Archivo,sans-serif;color:var(--muted);opacity:.5}}
.mt{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);font-weight:600}}.dk{{font:800 19px/1.2 Archivo,sans-serif}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:900px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px;display:grid;gap:8px}}
.flag{{border-left:4px solid var(--ochre);padding-left:12px;list-style:none;margin-left:-18px}}
.ask li{{list-style:none;margin-left:-18px;border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">025 · new format: F05 “Pick one” · the first app reel · Pick your mood No. 1 · voice af_heart (approved on 005) · 34.8 s · 0 credits</p>
<h1>Never drink Negroni <span>at noon.</span></h1>
<p class="m">v3: the hook is redone after your note that the last one was too subtle. You asked for this reel next. It's a new format, so this page covers the script, the hook and the beat sheet. The look comes on the next page, with a style frame and frame 0, before anything is animated.</p></header>
<section class="card"><h2>The five picks</h2><div class="moods">{moods}</div>
<p class="m">The moods are occasions, never “bad day, have a drink”. Each one gets one reason in the glass, and then the app takes over: “Mood not on the list? Tell Elixiary, and it makes your drink.”</p></section>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read with hook H7 (34.8 s)</p>{audio("draft")}
<p class="m">Voice only, no music or effects yet. Please check by ear how she says “Spritz”, “Campari” and “Elixiary”. The transcriber heard “Elixiary” as “elixir-y”.</p></section>
<section class="card"><h2>The hook: an order, overstated, done by 1.5 s</h2><div class="vs">{hooks}</div>
<p class="m">Frame 0: a paper shadow box at noon, with the paper sun high and a Negroni on the sill. On “noon”, a big red paper X slaps across the glass. First sound: ice into the Negroni, then the paper slap. The “unless” half of your example moved to line 2, “Every drink has its hour, so pick your mood, and I'll tell you why.” As one sentence the hook took 3.3 s.</p></section>
<section class="card"><h2>Lines</h2><p class="m">Bold = the stressed word. Every drink, bottle and ingredient appears as a paper cut-out with its name on a paper tab at the moment it's said.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the big night out (music lifts, shaker rattle). Peak 2 is the cannon: a toy paper field gun fires confetti, with a cork pop. Each box has its own real sound (fizz, a stir, rain, a kettle) instead of the same “ting” five times.</p>{table(B, "Arc:", drop=("Speed", "Pitch", "Gap before"))}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Look (next step): cut-paper diorama.</b> It scores 57/65. Five lit paper shadow boxes, one per mood, with warm side light and real paper shadows. It's the first time we'd use this look. Neon at night scored 41 because it can't do a sunny afternoon.</li>
<li class="flag"><b>An independent review changed the script.</b> v1 failed at 7.0/10: it read like five ingredient lists, and “and why” was only paid once. Now each drink gets one reason. v2 passed at 8.7. Your hook note is now a standing rule: orders or verdicts on a named drink, never pairings. It also caught that “fresh” espresso wasn't in the source, so that word is gone.</li>
<li class="flag"><b>The ending shows the real site.</b> A paper phone frame holds the actual elixiary.com mood box, captured at phone width, with a new mood typing in (“first snow, friends over”). Nothing is pressed, and nobody needs to sign in.</li>
<li class="flag"><b>The queue runs out after 3 Nov</b> on the new daily schedule. This reel could take 4 Nov if it's approved in time.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul>
<li><b>Hook:</b> H7 (recommended), H8 or H6?</li><li><b>Approve the script and beat sheet?</b></li>
<li><b>Look:</b> go ahead with the cut-paper style frame and frame 0?</li>
<li><b>Old Buffer skit drafts</b> (13:00 daily through 16 Dec): keep or clear? (still open)</li></ul>
<p class="m">Cost: 0 credits (no clips; images free in the web UI). Sources: IBA official recipes (Spritz, Negroni, Espresso Martini, French 75), Difford's Guide (Hot Toddy; French 75 history), Harry MacElhone's ABC of Mixing Cocktails via Wikipedia and Difford's.</p></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
