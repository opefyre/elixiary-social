#!/usr/bin/env python3
"""Builds review/script.html (owner checkpoint: script + hook pick + beat sheet, with the voiced hooks and a draft read)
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
HOOKS = [("G1", "your line · in the draft", "The Old Fashioned was the very first cocktail in <b>history</b>.", "THE FIRST COCKTAIL<br>IN HISTORY",
          "Name at 0.1 s · stress 3.07 s · ends 3.49 s", "Your model, word for word. The biggest claim, and the longest: “The Old Fashioned” alone takes about a second in this voice."),
         ("G2", "", "The Old Fashioned was the very first <b>cocktail</b>.", "THE FIRST COCKTAIL<br>IN HISTORY",
          "Stress 1.89 s · ends 2.81 s", "The same line without “in history”: 0.7 s faster, same punch."),
         ("G3", "", "The Old Fashioned is the oldest cocktail on <b>earth</b>.", "THE OLDEST COCKTAIL<br>ON EARTH",
          "“Oldest” at 1.49 s · ends 2.87 s", "The superlative lands earliest."),
         ("K1", "", "The Old Fashioned was the first <b>cocktail</b>.", "THE FIRST COCKTAIL<br>IN HISTORY",
          "Stress 1.55 s · ends 2.36 s", "The fastest version that keeps the name.")]
hooks = "".join(f"""<div class='v{" rec" if tag == "recommended" else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>First Cocktail Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=Playfair+Display:wght@700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F3ECDC;--panel:#FBF6EA;--fg:#2A2420;--muted:#6E5F4E;--accent:#9E1F1A;--line:#E0D3BA;--plate:#EFE6D0}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1B1714;--panel:#241F1A;--fg:#F1E8D6;--muted:#B5A68F;--accent:#E0584F;--line:#3A3129;--plate:#2E2720;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1B1714;--panel:#241F1A;--fg:#F1E8D6;--muted:#B5A68F;--accent:#E0584F;--line:#3A3129;--plate:#2E2720;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:italic 400 clamp(30px,5.5vw,48px)/1.1 'IM Fell English',Georgia,serif;text-wrap:balance}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:22px;display:grid;gap:12px;min-width:0}}
h2{{margin:0;font:800 21px/1.2 'Playfair Display',Georgia,serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.para{{font:italic 21px/1.6 'IM Fell English',Georgia,serif;max-width:65ch}}
.vs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}}
.v{{display:grid;gap:8px;border:1px solid var(--line);border-radius:10px;padding:14px;align-content:start;min-width:0}}
.v.rec{{border:2px solid var(--accent)}}audio{{width:100%}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
.plate{{background:var(--plate);border:1px solid var(--line);border-radius:8px;padding:18px 12px;text-align:center;font:800 19px/1.2 'Playfair Display',Georgia,serif;letter-spacing:.02em}}
.plate small{{font:italic 400 15px 'IM Fell English',Georgia,serif;color:var(--accent)}}
.spoken{{font:italic 18px/1.4 'IM Fell English',Georgia,serif}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:860px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px}}li{{margin:3px 0}}
.fix{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}}.fix div{{border:1px solid var(--line);border-radius:10px;padding:12px 14px;display:grid;gap:4px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">009 · experiment program · Elixiary Origins No. 1 · narrated (British male, the 004 voice) · ~37 s · Botanical engraving · 0 credits</p>
<h1>The Old Fashioned was the very first cocktail in history.</h1>
<p class="m">007 was skipped as you asked. 008 (bourbon vs scotch) only runs if 002 performs well, and 002 isn't posted yet, so this is 009.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class="m">The one point: the Old Fashioned is the first cocktail ever defined, and its name means “made the old way”. The hook makes the claim; the line after it opens the question the reveal answers: why is it called “Old Fashioned”?</p>
<p class='k'>Draft read with your hook line (the 004 voice, 37.0 s)</p>{audio("draft")}
<p class="m">This is only a timing and story check: no music, effects or final voice polish yet.</p></section>
<section class="card"><h2>The hook: the drink's name first, the biggest claim (new rule, now in the instructions)</h2><div class="vs">{hooks}</div>
<p class="m">Frame 0 for all of them: the engraved Old Fashioned lands at full size on an 1806-style newspaper page, with the text on screen from 0.0 s. Timing: with the name spoken first, none ends by 2.0 s in this voice (the fastest is 2.36 s). The name is never cut; the on-screen text carries the hook when the sound is off. Caption nuance: 1806 is the first <i>definition</i>; the word was in print from 1798.</p></section>
<section class="card"><h2>What the independent review changed</h2><div class="fix">
<div><p class="k">v1 · 8/10</p><p class="m">“A name that tells you how old it is” was false: the name says how it's made. “In 1806…” opened with a date. “Old-fashioned” is an idiom non-native viewers may miss, so the line now explains it: “asked for it the old way”. “Still the 1806 recipe” overstated the source. The hook was 0.25 s late, so hook F replaced it.</p></div>
<div><p class="k">v2 · 8.5/10</p><p class="m">The reveal repeated the hook, so it's now just “That's how the Old Fashioned got its name.” The frame-0 date now reads “defined 1806”, and the button was trimmed to 3 s.</p></div>
<div><p class="k">v4 · your hook rule</p><p class="m">All earlier hooks were rejected; the new rule is in the hook instructions and in memory. The hook is your line. The reveal now stamps OLD FASHIONED on the order slip, because the name is no longer hidden. The turn (“But bartenders…”) is at 48%; the reveal is at 83%.</p></div></div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold = the stressed word. Every word a viewer may not know (bitters, liqueur, absinthe) is shown as a labelled engraving at the moment it's said.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Look: antique copperplate engravings with watercolour on aged paper. Each ingredient is a labelled specimen plate, and the labels are set in code, never generated. Music: t1. Biggest moment: OLD FASHIONED stamped in red on the order slip.</p>{table(B, "37.0 s.\n", drop=("Speed", "Pitch", "Gap before"))}</section>
<section class="card"><h2>Your decisions</h2><ul><li><b>Hook:</b> keep your line (G1), or a faster cut (G2 / G3 / K1)?</li><li><b>Approve the script and beat sheet?</b></li></ul>
<p class="m">Cost: 0 credits (no clips; images free in the web UI; any missing effects from ElevenLabs). Facts and sources: claims C1–C6 (Difford's Guide, word histories quoting the 1806 paper, Wikipedia citing the 1880 Chicago Tribune and Wondrich).</p></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
