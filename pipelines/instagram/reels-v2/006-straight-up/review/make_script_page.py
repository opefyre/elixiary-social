#!/usr/bin/env python3
"""Builds review/script.html (owner checkpoint: text-only script + hook pick + beat sheet) from script.md and storyboard.md."""
import html, os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(D, "script.md")).read(); B = open(os.path.join(D, "storyboard.md")).read()
N = open(os.path.join(D, "review", "notes.html")).read() if os.path.exists(os.path.join(D, "review", "notes.html")) else ""
CSS = open(os.path.join(D, "history", "style-source.html")).read().split("<style>")[1].split("</style>")[0]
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
para = " ".join(S.split("## Read as one paragraph", 1)[1].strip().split("\n\n")[0].split("\n", 0)[0].split())
para = re.sub(r"^\(the cards in order\)\s*", "", para)
page = f"""<title>Straight Up Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;800&family=Inter:wght@400;500;600&display=swap">
<style>{CSS}
.fix{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}}.fix div{{border:1px solid var(--line);border-radius:10px;padding:12px 14px;display:grid;gap:4px}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
.card9{{display:grid;place-items:center;aspect-ratio:9/16;max-width:220px;border-radius:12px;background:#3f7a4b;color:#fff8ec;font:800 22px/1.15 'Plus Jakarta Sans',sans-serif;text-align:center;padding:16px}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">006 · experiment program · Order like a pro No. 1 · NO narration (text + music + foley) · ~32 s · papercraft</p><h1>Same order, two different drinks.</h1></header>
<section class="card"><h2>The cards, read in order</h2><p class="para">{inline(para)}</p>
<p class="m">There's no voice: these words appear on screen as folded paper cards, paced at about 2.5 words a second for non-native readers. Real sounds (glasses, pour, stir, ice) and the t3 music carry the rhythm. It is built to work muted.</p></section>
{N}
<section class="card"><h2>Pick the hook (both built from the hook library)</h2><div class="vs">
<div class='v'><h3>A (recommended)</h3><div class="card9">SAME ORDER,<br>TWO DIFFERENT DRINKS.</div><p class='m'>Frame 0: one paper order ticket reading WHISKY, STRAIGHT UP, with two different glasses landing either side of it: a room-temperature tumbler and a frosty stemmed glass. The topic and the puzzle read in one glance, muted. Built from formula H10 / template 19 ("Same bottles, two different drinks") and Socialmon #4 (the result on screen first).</p></div>
<div class='v'><h3>B (runner-up)</h3><div class="card9">NEVER ORDER WHISKY<br>"STRAIGHT UP".</div><p class='m'>Frame 0: a paper bartender's hand freezes over two glasses. A stronger command, but "never" overstates it (some bars read it right). Built from formula H23 (a specific correction) and Socialmon #27 ("stop doing this").</p></div>
</div><p class="m">The plan's original hook, "you've been ordering it wrong", is on our banned list (a generic correction that names nothing), so it isn't offered.</p></section>
<section class="card"><h2>Cards (the script)</h2><p class="m">Bold = the word shown in the accent colour. Every term is pictured as its card appears.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2>{table(B, "~32 s.\n")}</section>
<section class="card"><h2>Your decisions</h2><ul><li><b>Hook A or B?</b> (A recommended)</li><li><b>Approve the cards and beat sheet?</b></li></ul><p class="m">Cost: 0 credits (no clips; free images; any missing foley from ElevenLabs).</p></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
