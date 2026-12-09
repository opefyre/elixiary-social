#!/usr/bin/env python3
"""Builds review/script.html (owner checkpoint: script + beat sheet + voice samples + clip) from script.md and storyboard.md."""
import base64, html, os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(D, "script.md")).read(); B = open(os.path.join(D, "storyboard.md")).read()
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
para = " ".join(S.split("## Read as one paragraph", 1)[1].strip().split("\n\n")[0].split())
au = lambda k: base64.b64encode(open(os.path.join(D, "vo", "samples", f"sample-{k}.m4a"), "rb").read()).decode()
V = [("A", "American female: Heart, with per-line emotion (the experiment plan's pick)."),
     ("B", "American female: Bella, with per-line emotion (a slightly warmer, slower voice)."),
     ("C", "American female: Heart, plain read (no emotion presets), for comparison.")]
hk = lambda k: base64.b64encode(open(os.path.join(D, "vo", "hooktest", f"{k}.m4a"), "rb").read()).decode()
voices = "".join(f"<div class='v'><h3>Option {k}</h3><p class='m'>{d}</p><audio controls preload='metadata' src='data:audio/mp4;base64,{au(k)}'></audio></div>" for k, d in V)
page = f"""<title>Dolly Martini Script</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;800&family=Inter:wght@400;500;600&display=swap">
<style>{CSS}
.fix{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}}.fix div{{border:1px solid var(--line);border-radius:10px;padding:12px 14px;display:grid;gap:4px}}
.k{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}}
</style>
<div class="wrap">
<header style="display:grid;gap:6px"><p class="ey">005 · v3 · new hook · voice A and the clip approved</p><h1>Vodka, tea and pickle juice.</h1></header>
<section class="card"><h2>The script, as one paragraph</h2><p class="para">{inline(para)}</p>
<p class="m">The one point: Dolly Parton's martini is a dirty martini with two swaps (tea for the vermouth, pickled-vegetable brine for the olive brine), and here's how to make it.</p></section>
<section class="card"><h2>Pick the hook (rebuilt from the hook libraries)</h2><p class="m">Your note: Dolly Parton isn't the hook, the drink is. Both options lead with what anyone can see and want to understand. Both are measured in voice A and land before 2.0 s. Dolly moves to line 2 as context ("country singer Dolly Parton's…").</p><div class="vs">
<div class='v'><h3>B (recommended)</h3><p><b>"Vodka, tea and pickle juice."</b></p><p class='m'>Ends at 1.65 s. On screen: THAT'S A DIRTY MARTINI. Frame 0: three pours landing in one rocks glass of ice (vodka, amber tea, cloudy brine from a jar of pickled vegetables). Built from formula H22/H2 ("[n], [n], [n]. That's a [drink]") and Socialmon #4 (the result on screen before the voice) and #16 (guess what this is). Line 2: "That's a dirty martini, from country singer Dolly Parton's cookbook." The independent reviewer prefers B too: "A" opens with "This", which only works with the picture.</p><audio controls preload='metadata' src='data:audio/mp4;base64,{hk("hB")}'></audio></div>
<div class='v'><h3>A (runner-up)</h3><p><b>"This martini has tea and pickles."</b></p><p class='m'>Ends at 1.86 s. On screen: TEA + PICKLES? Frame 0: tea poured over ice, a pickled carrot and an olive on the pick. Built from formula H3 (the surprising ingredient) and Socialmon #6 (a pattern break in frame one). Line 2: "It's country singer Dolly Parton's take on a dirty martini, which is…"</p><audio controls preload='metadata' src='data:audio/mp4;base64,{hk("hA")}'></audio></div>
</div><p class="m">Also tried and timed: "Dirty martini fans, swap the vermouth for tea." (2.60 s, too long, and it gives the swap away) and "This martini has no vermouth. It has tea." (2.46 s, too long).</p></section>
<section class="card"><h2>How it was made (every step of the skill)</h2>
<div class="fix">
<div><span class="k">Idea</span><p>Proven topic. @drinkdeepershow's "Dolly Parton's Dirt Road Martini" ran 41× their median on Instagram (8K followers) and 11× on TikTok. Google autocomplete offers "dolly parton martini", "…dirt road martini", "…favorite martini" and "…signature martini". Score 82/100. Same topic as theirs; our own format and script.</p></div>
<div><span class="k">Facts</span><p>The recipe is from Good Lookin' Cookin', the 2024 cookbook she wrote with her sister: equal parts vodka and unsweetened tea plus a little giardiniera brine. It's confirmed by Chowhound, Tasting Table and Food Republic; the dirty-martini spec is from Difford's Guide. Not used: "her favourite drink" (no direct quote found).</p></div>
<div><span class="k">Format</span><p>An explainer, not a celebrity story. It shows a dirty martini's three parts, Dolly's two swaps, how it tastes, and how to make it. The goal is sends (you name the friend). It starts a series, Famous drinks No. 1.</p></div>
<div><span class="k">Real person</span><p>Dolly Parton is named but never pictured: no photo, drawing or look-alike, no quotes, and nothing suggests she endorses Elixiary. The cookbook on screen is a generic book, not the real cover.</p></div>
<div><span class="k">Checked</span><p>The waste check found 0 problems: 9 full sentences, no fragments, none over 22 words. The independent reviewer failed v1 at 7/10 (the hook landed late, the first Dolly fact came at 11.6 s, "edge" and "tangier" were too hard, and the glass was wrong). v2 passed at 8/10. The new opening is reviewed again (below).</p></div>
<div><span class="k">Voice fix</span><p>The samples revealed that American voices were being read with British pronunciation, and the voice tool is fixed. Every hook option was voiced in A and timed with word timestamps before going on this page.</p></div>
</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold = the stressed word. "Show" = every word a non-native viewer might not know is pictured and labelled as it's spoken.</p>{table(S, "## Lines", drop=("t (s) est.",))}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Times are estimates; they are re-set from the real narration.</p>{table(B, "~42 s.\n")}</section>
<section class="card"><h2>Other hooks considered</h2>{table(S, "## Hooks (04")}</section>
<section class="card"><h2>Your decisions</h2><ul><li><b>Hook B or A?</b> (B recommended)</li><li><b>Approve the script and beat sheet</b> with that hook?</li></ul><p class="m">Already approved: voice A (Heart, with per-line emotion) and the frame-0 clip (7.5 credits). With hook B, the clip shows the three pours instead of the tea alone, at the same cost.</p></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
