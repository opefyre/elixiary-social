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
HOOKS = [("H1", "recommended", "Dark rum doesn't legally <b>exist</b>.", "DARK RUM:<br>NO LEGAL DEFINITION",
          "“Exist” at 1.24 s · ends 1.71 s", "The biggest true claim: no rum law defines “dark”. The drink is the first two words, and it's a flat verdict."),
         ("H5", "", "Dark rum is a made-up <b>category</b>.", "DARK RUM:<br>NO LEGAL DEFINITION",
          "“Category” at 1.41 s · ends 1.87 s", "Same claim, slightly softer and slower."),
         ("H3", "", "Never judge a rum by its <b>colour</b>.", "NEVER JUDGE RUM<br>BY ITS COLOUR",
          "“Colour” at 1.51 s · ends 1.79 s", "A bold order, and it pays off at the end. “Rum” is only word 4.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Dark Rum Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F4E9D8;--panel:#FBF4EA;--fg:#1a120c;--muted:#6B5644;--accent:#A8441F;--olive:#6F7F36;--ochre:#C98A2B;--line:#E5D4BD;--plate:#F0DFC4;--shadow:0 2px 0 #DCC6A6}}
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
<header style="display:grid;gap:6px"><p class="ey">011 · experiment program · Bar truths No. 1 · NEW voice (British female 2, bf_isabella) · ~27 s · Claymation set · 0 credits</p>
<h1>Dark rum doesn't <span>legally exist.</span></h1>
<p class="m">025 is queued for Wed 4 Nov. This is the next row of the plan: a myth-bust on what “dark” on a rum bottle means, which is nothing, legally.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read with hook H1, which is also your sample of the NEW voice (26.9 s)</p>{audio("draft")}
<p class="m">The one point: rum colour isn't age, so check the label for an age. Voice only, no music yet. The voice is new (British female 2, Kokoro bf_isabella, from the plan's row 011), so please judge it by ear, including “caramel” and “US”.</p></section>
<section class="card"><h2>The hook: the drink first, a flat verdict</h2><div class="vs">{hooks}</div>
<p class="m">Frame 0: a dark clay rum bottle slides onto a clay bar shelf. On “exist”, a red clay tag reading NO LEGAL DEFINITION swings onto its neck. The text DARK RUM: NO LEGAL DEFINITION is on screen from the first frame.</p></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Each claim ID points to its source in claims.md.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the caramel drip turning the clear rum dark. Peak 2 is the reveal: the clear bottle is the 3-year-old one, with a wooden stamp. The end echoes frame 0.</p>{table(B, "Arc:")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>The look changed from the plan.</b> The plan said Risograph, but its two inks (pink and teal) can't show clear, gold and dark rum, and the colour is the whole point. Claymation scores 54/65 to Riso's 48: clay bottles in true colours on a warm miniature bar.</li>
<li class="flag"><b>The fact check changed the script.</b> v1 failed the independent review at 7.5. “The label doesn't have to say so” is only US law, so it now says “In the US…”. A line that repeated the hook became the question “So what makes a rum dark?”. v2 passes at 8.6.</li>
<li class="flag"><b>Sources:</b> EU spirit-drink rules (Regulation 2019/787), which allow caramel only to adjust colour and define no colour grades; US rules (27 CFR 5.147 and 5.72); VinePair (2021); WSET (2026).</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H1 (recommended), H5 or H3?</li><li><b>Voice:</b> keep the new British female voice?</li><li><b>Approve the script and beat sheet?</b></li></ul>
<p class="m">Cost: 0 credits (free images in the web UI).</p></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
