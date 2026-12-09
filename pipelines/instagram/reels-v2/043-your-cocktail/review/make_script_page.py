#!/usr/bin/env python3
"""Builds review/script.html (owner checkpoint: script + hook pick + beat sheet + look direction)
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
HOOKS = [("H0", "your hook · chosen", "Do you want a unique cocktail with your <b>name</b> on it?", "A COCKTAIL<br>WITH YOUR NAME?", "Ends 2.11 s · 2.0 s limit waived", "Your line (2026-11-20)."),
 ("H1", "", "We'll name a cocktail after <b>you</b>.", "WE'LL NAME A<br>COCKTAIL AFTER YOU", "Ends 1.42 s · score 89", "The exact offer in six words. 'After you' is the personal reward."),
 ("H6", "", "Get a cocktail named after <b>you</b>.", "WE'LL NAME A<br>COCKTAIL AFTER YOU", "Ends 1.61 s · score 85", "Same promise. 'Get' sounds more like a giveaway."),
 ("H3", "", "Want a cocktail with your <b>name</b>?", "WE'LL NAME A<br>COCKTAIL AFTER YOU", "Ends 1.25 s · score 83", "Fastest. A yes/no question may pull 'yes' comments instead of ingredients."),
 ("H5", "", "This cocktail could have your <b>name</b>.", "WE'LL NAME A<br>COCKTAIL AFTER YOU", "Ends 1.44 s · score 80", "'This' needs the picture to make sense.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Your Cocktail</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=IM+Fell+English:ital@1&family=Inter:wght@400;500;600&display=swap">
<style>
:root{{--bg:#F3EEE6;--panel:#FBF8F3;--fg:#24303A;--muted:#5F6A72;--accent:#C2572B;--amber:#C9962E;--olive:#4C7A5E;--line:#E2D9CC;--plate:#FBF8F3;--shadow:0 2px 0 #DCD2C3;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#161B20;--panel:#1E252B;--fg:#ECE6DC;--muted:#A9B2B9;--accent:#EB8259;--amber:#E5B85B;--olive:#8FC4A2;--line:#2F383F;--plate:#252D34;--shadow:0 2px 0 #0D1013;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#161B20;--panel:#1E252B;--fg:#ECE6DC;--muted:#A9B2B9;--accent:#EB8259;--amber:#E5B85B;--olive:#8FC4A2;--line:#2F383F;--plate:#252D34;--shadow:0 2px 0 #0D1013;color-scheme:dark}}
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
<header style="display:grid;gap:6px"><p class="ey">043 · Offer reel · goal: comments · Kokoro af_bella · Aperitivo poster · 14.9 s · v2 with your answers · built (9 credits)</p>
<h1>Do you want a unique cocktail <span>with your name on it?</span></h1>
<p class="m">Your idea as a reel. The hook makes the offer. Then the reel says exactly what to type, shows an example comment ("gin + vermouth") turning into a named card ("@YOURNAME'S VELVET HOUR"), shows the recipe page and the link, and ends by asking again. "@yourname" is a placeholder, not a real account.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Read: af_bella, 15.6 s (speech ends 13.6 s)</p>{audio("draft")}</section>
<section class="card"><h2>Pick a hook</h2><p class="m">Your hook is chosen. Below it are the earlier options, all voiced and timed. The full table is below.</p><div class="vs">{hooks}</div>{table(S, "## Hooks")}</section>
<section class="card"><h2>Why this should get comments</h2><ul>
<li><b>The reward comes first, and it's personal.</b> Names on Coke bottles lifted US sales by more than 2% after about ten years of decline (Share a Coke, secondary sources). We have never offered a reward. Asking alone got us 1–13 comments a reel, and "tag a friend" got 0 on 21 reels.</li>
<li><b>We ask for real input, not a code word.</b> Instagram said in June 2024 that asking for "a specific word, number, or emoji" can limit reach, but that earnest engagement and comment-to-DM tools are fine (Social Media Today). Ingredients are real input to a real service. The pinned comment shows three different examples, so people write their own instead of copying one string.</li>
<li><b>The ask is on screen the whole time and spoken twice</b> (line 2 and the last line). I found no measured study on when to place a comment ask in short video, so this covers both early and end.</li>
<li><b>Replies matter.</b> Buffer found Instagram posts with replies to comments got 21% more engagement (700k+ posts, correlation). Instagram's creator FAQ says replying in the first 7 days can bring more reach. There are three reply templates ready.</li>
<li><b>Comment-to-DM tools correlate with 40–150% more comments</b> (HypeAuditor with ManyChat, vendor-reported). That's an option for the link step later.</li></ul>
<p class="m">Full sources: pipelines/instagram/research/comment-cta-research.md</p></section>
<section class="card"><h2>The look: Aperitivo poster (scored 61 of 65)</h2><p class="m">This look is approved (034) and is not one of the last three. A black ground with vivid colour makes the named card the hero. Flat-vector scored 54 but was used by 032, 037 and 042. There are 9 paid Seedream stills (9 credits) and no clips. The card, comment, page and link are type drawn in code on blank plates.</p></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">The peak is the name stamp on the card. The music swells only in the gaps.</p>{table(B, "Mix: the music ride (narration on top ≥ 15 LU; swells only in gaps).", drop=("Gap before",))}</section>
<section class="card"><h2>Caption, pinned comment, replies</h2><p class="m"><b>CTA on screen:</b> COMMENT YOUR INGREDIENTS</p><p class="m"><b>Pinned:</b> How it works 👇 Comment the ingredients you love, as many as you like. Examples: gin + vermouth · rum + pineapple + lime · tequila + grapefruit. We make the cocktail, name it after you, publish it and send you the link.</p><p class="m">The caption and three reply templates are in delivery/.</p></section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>The reel promises a page and a link.</b> The recipe pages and the new category have to be live before this posts.</li>
<li class="flag"><b>How the link gets sent isn't decided</b> (comment reply or DM). I haven't checked whether links in comment replies are clickable.</li>
<li class="flag"><b>Capacity:</b> each comment needs a recipe written. The reel doesn't say "first 50" or give a deadline.</li>
<li class="flag"><b>strategy.md says not to build reels for comments yet.</b> Your idea overrides that, and this reel is the test.</li></ul></section>
<section class="card ask"><h2>Your call</h2><ul><li>Applied: your hook, any number of ingredients, "name it after you", publish + link. The built reel is on the delivery page.</li></ul></section>
</div>
"""
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
