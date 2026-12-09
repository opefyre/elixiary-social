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
HOOKS = [("H1", "recommended", "Tequila isn't made from <b>cactus</b>.", "TEQUILA ISN'T<br>MADE FROM CACTUS", "Ends 1.70 s", "The myth itself, flatly denied, with the drink as the first word. The script reviewer's pick."),
         ("H2", "", "Stop calling tequila cactus <b>juice</b>.", "STOP CALLING IT<br>CACTUS JUICE", "Ends 1.82 s", "An order aimed at “that friend”; the runner-up."),
         ("H3", "", "Your tequila never touched a <b>cactus</b>.", "YOUR TEQUILA NEVER<br>TOUCHED A CACTUS", "Ends 1.92 s", "Personal (“your”), slightly wordplay."),
         ("H4", "", "Never call tequila cactus <b>juice</b>.", "NEVER CALL IT<br>CACTUS JUICE", "Ends 1.73 s", "The house “Never…” order form."),
         ("H5", "", "Tequila comes from a ninety-kilo <b>heart</b>.", "TEQUILA COMES FROM<br>A 90 KG HEART", "Ends 1.93 s", "The surprising number first, but it hides the myth.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Tequila Cactus Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=IM+Fell+English:ital@1&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#EFE6D0;--panel:#F7F0E1;--fg:#2A2420;--muted:#6E6052;--accent:#9E1F1A;--amber:#B07A1C;--olive:#4E6B3A;--line:#DCCFB4;--plate:#F7F0E1;--shadow:0 2px 0 #D8CAB0;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#1B1714;--panel:#24201B;--fg:#EFE6D6;--muted:#B8A994;--accent:#E0675D;--amber:#E2B05E;--olive:#9DBF86;--line:#3A332B;--plate:#2C2620;--shadow:0 2px 0 #100D0B;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#1B1714;--panel:#24201B;--fg:#EFE6D6;--muted:#B8A994;--accent:#E0675D;--amber:#E2B05E;--olive:#9DBF86;--line:#3A332B;--plate:#2C2620;--shadow:0 2px 0 #100D0B;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,46px)/1.08 'Playfair Display',system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:6px;padding:22px;display:grid;gap:12px;min-width:0}}
h2{{margin:0;font:800 21px/1.2 'Playfair Display',system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.para{{font:500 19px/1.65 'Playfair Display',system-ui,sans-serif;max-width:64ch}}
.vs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}}
.v{{display:grid;gap:8px;border:1px solid var(--line);border-radius:6px;padding:14px;align-content:start;min-width:0}}
.v.rec{{border:2px solid var(--accent)}}audio{{width:100%}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
.plate{{color:var(--fg);background:var(--plate);border:1px solid var(--line);box-shadow:3px 5px 0 rgba(20,15,10,.25);border-radius:18px;padding:16px 12px;text-align:center;font:800 19px/1.2 'Playfair Display',system-ui,sans-serif;letter-spacing:.03em;transform:none}}
.spoken{{font:700 17px/1.4 'Playfair Display',system-ui,sans-serif}}
.frames{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}.frames img{{width:100%;max-width:100%;border-radius:4px;border:1px solid var(--line)}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:900px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px;display:grid;gap:8px}}
.flag{{border-left:4px solid var(--amber);padding-left:12px;list-style:none;margin-left:-18px}}
.ask li{{list-style:none;margin-left:-18px;border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">020 · Bar truths No. 2 (myth-bust) · af_heart (approved) · Botanical engraving (approved) · ~23 s · 0 credits</p>
<h1>Tequila isn't made <span>from cactus.</span></h1>
<p class="m">A general drinks myth with no app line, aimed at sends. Tequila is blue agave, which looks like a cactus but isn't one. The heart grows for about seven years and can weigh up to 90 kg. The last line hands viewers something to say to the friend who calls it "cactus juice".</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read: Kokoro af_heart (approved, as 005 and 025), 22.6 s</p>{audio("draft")}</section>
<section class="card"><h2>The hook: the drink named, with a verdict, under 2 s</h2><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Botanical engraving (approved, as 009)</h2><p class="m">These are frames from 009 for reference: copperplate line work with watercolour on aged paper, with italic serif captions. The paper ground is reused from 009. After you approve, I'll make the specimen plates for free: a saguaro cactus, the blue agave, the heart on a brass scale, four process vignettes, and a tequila shot glass. The look notes say to avoid this look for fast myth-busts, but this myth is about a plant, which is exactly what specimen plates are for.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the twist: a red ≠ stamps between the cactus and the agave on “family”. The music builds to full on the last line, where the crossed-out cactus returns next to a shot of tequila: CACTUS JUICE? ✕ → 7 YEARS OF AGAVE.</p>{table(B, "Voice af_heart. Music t3.")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>An independent script review changed it (7.2 → 8.4 → final fixes).</b> v1 said “not a cactus” three times and ended by repeating itself. v2 merges the truth and the twist, and ends on a line you can say to the “cactus juice” friend. The final pass made “Each one” refer clearly to the heart and changed “about” to “roughly”, so it can’t be misheard.</li>
<li class="flag"><b>Sources (all opened):</b> Wikipedia's Agave tequilana page (a succulent in the asparagus family; heart harvested in the 7th–14th year; 40–90 kg), Wikipedia's Agave page (often confused with cacti, but a different family), and Wikipedia's Tequila page (made from blue agave; cooked, fermented, distilled). I don't say “related to asparagus”, because the family has been reclassified more than once.</li>
<li class="flag"><b>The caption carries the send:</b> “Send this to the friend who calls it cactus juice.”</li>
<li class="flag"><b>Slot:</b> Wed 11 Nov 19:00 Lisbon (the queue has 4–10 and 12 Nov filled).</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H1 (recommended), H2, H3, H4 or H5?</li>
<li><b>Approve the script and the beat sheet?</b> The voice and look are approved; 0 clips, 0 credits.</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
