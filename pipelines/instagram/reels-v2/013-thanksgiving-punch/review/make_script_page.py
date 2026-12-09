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
HOOKS = [("H8", "recommended", "Rum punch for fifteen is four <b>numbers</b>.", "RUM PUNCH FOR 15<br>1 · 2 · 3 · 4",
          "“Fifteen” at 0.9 s · last word ends 2.0 s (sound 2.1 s)", "The drink, the crowd size and a promise. The four numbers arrive 0.4 s later. Like 014, it is 0.1 s over the 2 s mark; Emma can't say it faster without speeding up."),
         ("H9", "", "Rum punch for fifteen takes one <b>rhyme</b>.", "RUM PUNCH FOR 15<br>ONE RHYME",
          "Ends 2.2 s", "The reviewer's pick, but it runs over 2 s at Emma's speed."),
         ("Q1", "", "Rum punch for fifteen? Four <b>numbers</b>.", "RUM PUNCH FOR 15?<br>1 · 2 · 3 · 4",
          "Ends 2.2 s", "The short-question form you approved on 014. The pause at the question mark costs 0.2 s."),
         ("H5", "", "Never make rum punch without this <b>rhyme</b>.", "NEVER MAKE RUM PUNCH<br>WITHOUT THIS RHYME",
          "“Never” at 0.0 s · ends 2.1 s", "An order, but “this rhyme” hides what it is.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio('hq1' if k == 'Q1' else k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Thanksgiving Punch Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F6EEE2;--panel:#FCF7EF;--fg:#2A1C12;--muted:#6E5A47;--accent:#B5462A;--amber:#C9871F;--olive:#5E7A36;--line:#E8DAC6;--plate:#E9D6B8;--shadow:0 2px 0 #DCC9AE;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1E1813;--panel:#28201A;--fg:#F3E9DC;--muted:#B9A792;--accent:#E8775A;--amber:#E7AE52;--olive:#A6C27A;--line:#3B3027;--plate:#3A2E24;--shadow:0 2px 0 #120E0B;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1E1813;--panel:#28201A;--fg:#F3E9DC;--muted:#B9A792;--accent:#E8775A;--amber:#E7AE52;--olive:#A6C27A;--line:#3B3027;--plate:#3A2E24;--shadow:0 2px 0 #120E0B;color-scheme:dark}}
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
.plate{{background:var(--plate);box-shadow:4px 6px 0 rgba(60,35,15,.25);border-radius:3px;padding:16px 12px;text-align:center;font:800 20px/1.2 Archivo,system-ui,sans-serif;letter-spacing:.03em;transform:rotate(-1deg)}}
.spoken{{font:700 17px/1.4 Archivo,system-ui,sans-serif}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:900px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px;display:grid;gap:8px}}
.flag{{border-left:4px solid var(--amber);padding-left:12px;list-style:none;margin-left:-18px}}
.ask li{{list-style:none;margin-left:-18px;border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">013 · Seasonal party math (posts 12–19 Nov) · Emma · Cut-paper diorama · ~25 s · goal: sends</p>
<h1>Rum punch for fifteen <span>is four numbers.</span></h1>
<p class="m">Row 013, the Thanksgiving punch for 15. The angle is the Barbados punch rhyme, “one of sour, two of sweet, three of strong, four of weak”. Make each part a cup and you get ten cups, nearly two drinks each for fifteen guests.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read: Emma, 24.7 s</p>{audio("draft")}</section>
<section class="card"><h2>The hook: the drink, the crowd, a number</h2><div class="vs">{hooks}</div>
<p class="m">Frame 0: a cut-paper punch bowl on a Thanksgiving table, with RUM PUNCH FOR 15 and four paper tabs 1 · 2 · 3 · 4. Each tab flips to its word as Emma reads the rhyme.</p></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the cup stamps (“make each one a cup”). Peak 2 is the bowl filling as 10 CUPS → 15 GUESTS lands.</p>{table(B, "Music t2 (recipes). Voice Emma.")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>Two independent reviews changed the script.</b> v1 scored 7.3 and v2 8.3; the last fixes were timing (a shorter final line, a faster reveal line), projected at about 8.8. v1 Its hook leaned on an undefined “this rhyme”, it listed the ingredients twice, and it switched from water to cold tea. v2 turns the fourth line into a shopping list: about eight limes, two cups of sugar syrup, one bottle of rum.</li>
<li class="flag"><b>Not claimed:</b> when or where the rhyme was first printed. Sources disagree (an 1878 magazine and a 1908 newspaper, with different wording), so the reel only says it's the Barbados rhyme.</li>
<li class="flag"><b>The math:</b> 10 US cups is about 2.4 L, or about 26 servings of 90 ml (Difford's serving size), so about 1.75 each for 15. That's why it says “nearly two”. Three cups of rum is about 710 ml, so “one bottle” is shown on screen as ≈.</li>
<li class="flag"><b>Caption only (no disclaimers in the video):</b> sugar syrup is 1:1 sugar and water; cold tea can replace the water; keep it cold and serve it in small cups.</li>
<li class="flag"><b>Sources (all opened):</b> Wikipedia “Punch (drink)” (the Bajan national rhyme); Difford's Guide on punch (the proportions, a block of ice not cubes, Wondrich); kitchen yield, about 8 limes per cup.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H8 (recommended), Q1, H9 or H5?</li><li><b>Approve the script and the beat sheet?</b> (approved voice and look)</li>
<li><b>Clip:</b> the plan allows one Kling clip (about 7.5 credits; 52.5 left of the 150 test budget) for the pour over the ice block at the reveal. Yes or no?</li></ul></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
