#!/usr/bin/env python3
"""018: builds review/script.html (owner checkpoint for a NEW format: script + hook pick + beat sheet + look direction)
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
HOOKS = [("H4", "OWNER-CHOSEN", "Why is Johnnie Walker the <b>biggest</b> Scotch?", "WHY No. 1?", "Ends 2.08 s (0.08 s over: VA1 exception, as 014)", "Your pick. The script answers with sourced numbers: how much bigger, not an invented cause. This is the s01 take in the draft above.", "h4"),
         ("H1", "", "<b>Eight</b> Johnnie Walkers sell every second.", "8 / SECOND", "Ends 1.90 s", "The earlier recommendation. Its number is now line 2.", "h1"),
         ("H2", "", "Johnnie Walker beats the next three <b>combined</b>.", "THE NEXT 3<br>COMBINED", "Ends 2.15 s", "For reference.", "h2")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(a)}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why, a in HOOKS)
page = f"""<title>Scotch Ranking Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,800&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F3EEE6;--panel:#FBF8F3;--fg:#24303A;--muted:#5F6A72;--accent:#D6246E;--amber:#C9962E;--olive:#00838A;--line:#E2D9CC;--plate:#FBF8F3;--shadow:0 2px 0 #DCD2C3;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#161B20;--panel:#1E252B;--fg:#ECE6DC;--muted:#A9B2B9;--accent:#FF6FA8;--amber:#E5B85B;--olive:#4FD1D9;--line:#2F383F;--plate:#252D34;--shadow:0 2px 0 #0D1013;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#161B20;--panel:#1E252B;--fg:#ECE6DC;--muted:#A9B2B9;--accent:#FF6FA8;--amber:#E5B85B;--olive:#4FD1D9;--line:#2F383F;--plate:#252D34;--shadow:0 2px 0 #0D1013;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,sans-serif}}
.wrap{{max-width:1100px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 64px;display:grid;gap:22px}}
h1{{margin:0;font:800 clamp(28px,5vw,46px)/1.08 'Bricolage Grotesque',system-ui,sans-serif;text-wrap:balance}}h1 span{{color:var(--accent)}}
.ey{{margin:0;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}}
.card{{background:var(--panel);border:1px solid var(--line);box-shadow:var(--shadow);border-radius:6px;padding:22px;display:grid;gap:12px;min-width:0}}
h2{{margin:0;font:800 21px/1.2 'Bricolage Grotesque',system-ui,sans-serif}}p{{margin:0}}.m{{color:var(--muted);font-size:14px}}
.para{{font:500 19px/1.65 'Bricolage Grotesque',system-ui,sans-serif;max-width:64ch}}
.vs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}}
.v{{display:grid;gap:8px;border:1px solid var(--line);border-radius:6px;padding:14px;align-content:start;min-width:0}}
.v.rec{{border:2px solid var(--accent)}}audio{{width:100%}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
.plate{{color:var(--fg);background:var(--plate);border:1px solid var(--line);box-shadow:3px 5px 0 rgba(20,15,10,.25);border-radius:18px;padding:16px 12px;text-align:center;font:800 19px/1.2 'Bricolage Grotesque',system-ui,sans-serif;letter-spacing:.03em;transform:none}}
.spoken{{font:700 17px/1.4 'Bricolage Grotesque',system-ui,sans-serif}}
.frames{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}}.frames img{{width:100%;max-width:100%;border-radius:4px;border:1px solid var(--line)}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;font-size:13.5px;min-width:900px;width:100%}}
th,td{{border-bottom:1px solid var(--line);padding:7px 9px;text-align:left;vertical-align:top}}th{{color:var(--muted);font-weight:600;font-size:12.5px}}td b{{color:var(--accent)}}
ul{{margin:0;padding-left:18px;display:grid;gap:8px}}
.flag{{border-left:4px solid var(--amber);padding-left:12px;list-style:none;margin-left:-18px}}
.ask li{{list-style:none;margin-left:-18px;border-left:4px solid var(--olive);padding-left:12px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">018 · Ranked No. 1 (new series) · George (bm_george, approved) · Risograph zine (first use) · ~24.7 s · 0 credits · v2 (your hook)</p>
<h1>Why is Johnnie Walker <span>the biggest Scotch?</span></h1>
<p class="m">A general drinks ranking with no app line, aimed at comments. It uses 2025 sales from The Spirits Business (June 2026): Johnnie Walker sold 20.3 million cases, and it takes the next four Scotches together to pass it. The last line asks viewers to defend their bottle.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read with your hook: George (bm_george), 24.7 s</p>{audio("draft")}</section>
<section class="card"><h2>The hook: your pick (H4), re-voiced and timed</h2><div class="vs">{hooks}</div><p class="m">What changed for your hook: line 2 now opens with the eight-a-second number, the old hook, as the first answer. I cut “the best-selling Scotch on earth” because the hook already says “biggest”. Lines 3 to 6 are unchanged. They answer “biggest” by how much, since no source gives a reason, so the reel doesn't invent one.</p></section>
<section class="card"><h2>The look: Risograph zine (first use in the program)</h2><p class="m">These reference frames are from the Negroni look test. The ranking becomes two towers of riso bottle cut-outs: Johnnie Walker in teal, its rivals in pink. Bottles drop one by one until the pink tower passes, and where the inks overlap they print purple. Brand names and numbers are typed in code, never generated, and no real labels or logos are shown. All images are free web-UI cut-outs.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is “less than half”. Peak 2 is “pass it”, where the tower edges past with the hero clunk. The music swells only in the gap before it, and the reel ends on the logo.</p>{table(B, "Mix: the music ride (narration always on top; swells only in gaps).")}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>The data is 2025 sales</b>, from The Spirits Business Brand Champions report (11 Jun 2026). VinePair (15 Jun 2026) prints the same table. Both pages were opened, but they are one data set. I found no independent second data set for 2025.</li>
<li class="flag"><b>“The next four pass it” depends on rounding.</b> The rounded figures give 9.1 + 4.7 + 3.4 + 3.2 = 20.4 against 20.3, a margin of 0.1 million cases. The unrounded figures could tie. The caption will give the numbers.</li>
<li class="flag"><b>“Eight a second” is arithmetic:</b> 20.3 million nine-litre cases × 12 bottles ÷ seconds in a year = 7.7 bottle-equivalents a second.</li>
<li class="flag"><b>Grant's and Glenfiddich aren't in the report</b> because their owner doesn't report to it. Expect “where's Grant's?” comments, which suits the comment goal. The pinned comment can explain.</li>
<li class="flag"><b>The “why” is answered by scale, not cause.</b> The report gives sales, not reasons, so a cause (marketing, history) would be unsourced.</li><li class="flag"><b>Length:</b> 24.7 s against the matrix guess of 35 s. The story needs six lines, and padding it would add waste.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H4 is set (your choice).</li>
<li><b>Approve the v2 script (line 2 changed), the beat sheet and the Risograph look?</b> George is approved and no clips are planned (0 credits).</li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
