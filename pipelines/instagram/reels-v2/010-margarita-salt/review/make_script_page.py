#!/usr/bin/env python3
"""Builds review/script.html (owner checkpoint: script + hook pick + beat sheet + the new narrator's sample)
from script.md, storyboard.md and review/audio/*.m4a."""
import base64, html, os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(D, "script.md")).read(); B = open(os.path.join(D, "storyboard.md")).read()
FIX = open(os.path.join(D, "review", "fixes.html")).read() if os.path.exists(os.path.join(D, "review", "fixes.html")) else ""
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
HOOKS = [("H2", "recommended", "Margarita salt tricks your <b>tongue</b>.", "MARGARITA SALT<br><small>tricks your tongue</small>",
          "“Tongue” at 1.36 s · ends 1.66 s", "The fastest, and the gap is “how?”. The answer happens “right on your tongue” in the middle of the reel."),
         ("H1", "the biggest claim", "Margarita salt is the most important <b>ingredient</b>.", "MARGARITA SALT<br><small>the most important ingredient</small>",
          "Stress 2.26 s · ends 2.72 s", "Your superlative shape. 0.7 s too slow in this voice; the text carries it at 0.0 s."),
         ("H5", "", "Margarita salt switches off <b>bitterness</b>.", "MARGARITA SALT<br><small>switches off bitterness</small>",
          "Stress 1.58 s · ends 1.94 s", "In time, but it gives the answer away in the first second."),
         ("H4", "", "Margarita salt isn't there to make it <b>salty</b>.", "MARGARITA SALT<br><small>isn't for saltiness</small>",
          "Stress 2.02 s · ends 2.38 s", "The clearest contradiction; slower."),
         ("H3", "", "Your margarita is more bitter without <b>salt</b>.", "YOUR MARGARITA<br><small>more bitter without salt</small>",
          "Stress 1.90 s · ends 2.40 s", "True and direct; “your” softens the punch.")]
hooks = "".join(f"""<div class='v{" rec" if tag == "recommended" else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Margarita Salt Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#E8EEF0;--panel:#F7FAFB;--fg:#1F2A30;--muted:#5A6A72;--accent:#2F7A57;--amber:#B9851A;--line:#D3DEE2;--plate:#EEF3F1}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#141B1F;--panel:#1C252A;--fg:#E8EEF0;--muted:#9AAAB2;--accent:#5FC08F;--amber:#F5C451;--line:#2C383E;--plate:#22302C;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#141B1F;--panel:#1C252A;--fg:#E8EEF0;--muted:#9AAAB2;--accent:#5FC08F;--amber:#F5C451;--line:#2C383E;--plate:#22302C;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,44px)/1.1 'Plus Jakarta Sans',system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:22px;display:grid;gap:12px;min-width:0}}
h2{{margin:0;font:800 20px/1.2 'Plus Jakarta Sans',system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.para{{font:500 20px/1.6 'Plus Jakarta Sans',system-ui,sans-serif;max-width:62ch}}
.vs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}}
.v{{display:grid;gap:8px;border:1px solid var(--line);border-radius:12px;padding:14px;align-content:start;min-width:0}}
.v.rec{{border:2px solid var(--accent)}}audio{{width:100%}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
.plate{{background:var(--plate);border-radius:10px;padding:16px 12px;text-align:center;font:800 19px/1.2 'Plus Jakarta Sans',system-ui,sans-serif;letter-spacing:.02em}}
.plate small{{display:inline-block;margin-top:6px;font:600 12px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;background:var(--panel);border-radius:20px;padding:4px 10px;color:var(--fg)}}
.spoken{{font:600 17px/1.4 'Plus Jakarta Sans',system-ui,sans-serif}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:900px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px}}li{{margin:4px 0}}
.flag{{border-left:4px solid var(--amber);padding-left:12px}}
.fix{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}}.fix div{{border:1px solid var(--line);border-radius:10px;padding:12px 14px;display:grid;gap:4px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">010 · experiment program · Science of Taste No. 1 · narrated by a NEW voice (American female, af_bella) · ~23 s · Isometric diorama · 0 credits</p>
<h1>Margarita salt <span>tricks your tongue.</span></h1>
<p class="m">009 is logged as approved and ready to post. This is the next row of the plan: a short science answer to a question people search for.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class="m">The one point: the salt turns down the bitter taste on your tongue, so the rest of the margarita tastes better, and a pinch of salt in the shaker does the same job without the rim. The viewer carries one question from the hook: how does salt trick your tongue?</p>
<p class='k'>Draft read with hook H2: also your sample of the new voice (22.6 s)</p>{audio("draft")}
<p class="m">This is a timing, story and voice check only: no music or effects yet. The voice is new (Kokoro af_bella with the approved emotion presets), so please judge it by ear, including how it says “margarita” and “liqueur”.</p></section>
<section class="card"><h2>The hook: the drink's name first, then the claim</h2><div class="vs">{hooks}</div>
<p class="m">Frame 0 for all: an isometric margarita lands on its floating tile, salt crystals bouncing off the rim, with the text on screen from 0.0 s. Two hooks finish inside 2.0 s (H2, H5).</p></section>
{FIX}
<section class="card"><h2>Lines</h2><p class="m">Bold = the stressed word. Every word a viewer may not know (orange liqueur, salt rim, shaker) appears as a labelled prop at the moment it's said.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Look: isometric miniature dioramas on floating tiles, with labels set in code and never generated. Music: t2. The biggest moment is the pinch of salt landing in the shaker, with the grains ringing on steel and the lid snapping shut.</p>{table(B, "22.6 s.\n", drop=("Speed", "Pitch", "Gap before"))}</section>
<section class="card"><h2>Two things you should know</h2><ul>
<li class="flag"><b>Weaker evidence than usual.</b> People search this question a lot (8 phrasings on Google), but I couldn't find a reel on this exact topic that broke out. The closest, a 74K account, got about its usual numbers. The idea scores 62/100, below the 70 build line, so it runs as one of the plan's experiment slots.</li>
<li class="flag"><b>Fact check changed the script.</b> “Salt makes it sweeter” is disputed: a 2010 study found table salt dulls sweetness too. So the script only claims what is solid, that salt turns bitterness down, so the sweet and sour stand out more.</li>
<li class="flag"><b>Balance rule.</b> The last five reels (003–006, 009) had no app-native format, because 007 was skipped. I suggest the next reel after this one be a “Pick one” reel (5 drinks mapped to moods, with the app line), which needs no sign-in.</li></ul></section>
<section class="card"><h2>Your decisions</h2><ul><li><b>Hook:</b> H2 (recommended), or another one?</li><li><b>Voice:</b> keep the new American female voice for this reel?</li><li><b>Approve the script and beat sheet?</b></li><li><b>Next reel:</b> OK to put a “Pick one” app reel next?</li></ul>
<p class="m">Cost: 0 credits (no clips; images free in the web UI; any missing effects from ElevenLabs). Sources: Breslin &amp; Beauchamp (Nature 1997), Keast, Breslin &amp; Beauchamp (CHIMIA 2001), Gary Beauchamp in SevenFifty Daily (2019), Green et al. (2010), Difford's Guide, PUNCH.</p></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
