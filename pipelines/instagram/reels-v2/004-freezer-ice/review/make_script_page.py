#!/usr/bin/env python3
"""Builds review/script.html (owner checkpoint: script + beat sheet + full voice-C read) from script.md and storyboard.md."""
import base64, html, os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(D, "script.md")).read(); B = open(os.path.join(D, "storyboard.md")).read()
CSS = open(os.path.join(D, "history", "review-script-v2.html")).read().split("<style>")[1].split("</style>")[0]
def inline(t):
    t = html.escape(t); t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t); return re.sub(r"\*(.+?)\*", r"<b>\1</b>", t)
def table(md, after, drop=()):
    ls = md.split(after, 1)[1].splitlines(); rows = []
    for l in ls:
        if l.startswith("|"): rows.append([c.strip() for c in l.strip().strip("|").split("|")])
        elif rows: break
    head, body = rows[0], [r for r in rows[2:]]
    keep = [i for i, h in enumerate(head) if h not in drop]
    h = "".join(f"<th>{inline(head[i])}</th>" for i in keep)
    b = "".join("<tr>" + "".join(f"<td>{inline(r[i]) if i < len(r) else ''}</td>" for i in keep) + "</tr>" for r in body)
    return f"<div class='tw'><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>"
para = " ".join(S.split("## Read as one paragraph", 1)[1].strip().split("\n\n")[0].split())
audio = base64.b64encode(open(os.path.join(D, "vo", "master-preview.m4a"), "rb").read()).decode()
page = f"""<title>Freezer Ice Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;800&family=Inter:wght@400;500;600&display=swap">
<style>{CSS}
.fix{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}}.fix div{{border:1px solid var(--line);border-radius:10px;padding:12px 14px;display:grid;gap:4px}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">004 · script v3.2 · voice C (Lewis + emotion) · 30.6 s · script + beat sheet</p><h1>A picnic cooler makes clear ice.</h1></header>
<section class="card"><h2>The script, as one paragraph</h2><p class="para">{inline(para)}</p>
<p class="m">Hear it read in voice C, timed on the real clock (no music yet):</p><audio controls preload="metadata" src="data:audio/mp4;base64,{audio}"></audio></section>
<section class="card"><h2>What changed after your note</h2>
<div class="fix">
<div><span class="k">Hook</span><p>v2 stated the obvious ("Your ice is cloudy. Bar ice isn't.") and promised nothing. v3 opens on the result and a surprising tool: a clear block lifted out of a picnic cooler. The question is <i>how can a cooler do that?</i> The stressed word lands at 0.8 s and the hook ends at 1.8 s.</p></div>
<div><span class="k">Story line</span><p>One cause→effect chain: why ice goes cloudy (the freezer freezes it from every side, so the air is trapped in the middle) → <i>but</i> a cooler in the same freezer freezes it from the top only → <i>this time</i> the air goes to the bottom → cut that off.</p></div>
<div><span class="k">Sentences</span><p>v2 had 5 sentences under 6 words. v3.2 has 7 full sentences of 6–19 words (about 13 on average) and no fragments. The checker now fails a script with more than 2 short sentences, two in a row, or any over 22 words.</p></div>
<div><span class="k">Checked by an independent reviewer</span><p>v3 failed at 6/10: the "put it in your freezer" step was missing and two sentences were too long. v3.1 passed at 8/10 once one fix was made: "Its walls" pointed at the freezer, so it now says "the cooler's". I also took both recommended fixes, "small" cooler and "cloudy part". The waste check found 0 problems.</p></div>
</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold = the stressed word. "Show" = every word a non-native viewer might not know is pictured and labelled as it's spoken.</p>{table(S, "## Lines", drop=("t (s) est.",))}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Times are measured on the voice C narration.</p>{table(B, "# 004 freezer-ice: master beat sheet")}
<p class="m">Peaks: the hook (0–2 s), the turn ("But", 10.8 s) and the reveal ("This time", 21.4 s), with the music swelling into the reveal. No app line in the voice: the ask goes in the caption. That is this reel's experiment, along with the male voice and the flat-vector look. 0 clip credits: every image is free.</p></section>
<section class="card"><h2>Other hooks considered</h2>{table(S, "## Hooks (04")}</section>
<section class="card"><h2>Your decision</h2><ul><li><b>Approve the script and beat sheet?</b> If you approve, I'll build the reel and the next page you see is the finished video.</li><li>Or tell me which line or hook to change.</li></ul></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
