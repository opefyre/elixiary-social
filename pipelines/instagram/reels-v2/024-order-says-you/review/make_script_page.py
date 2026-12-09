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
HOOKS = [("H1", "recommended", "Your cocktail order says <b>who</b> you are.", "YOUR ORDER<br>= WHO YOU ARE", "Ends 1.59 s · score 88", "It states the whole premise in 7 plain words, and every line after it pays it off. Frame 0 shows all five drinks as neon signs, so a muted viewer sees the drinks at 0.0 s."),
         ("H4", "", "Your drink order is <b>exposing</b> you.", "YOUR ORDER<br>EXPOSES YOU", "Ends 1.78 s · score 84", "Punchier, but a little vaguer. The on-screen text answers “exposing what?”."),
         ("H2", "", "Your go-to cocktail is a personality <b>test</b>.", "PERSONALITY<br>TEST", "Ends 2.24 s · score 78", "Your suggestion and the clearest premise, but 0.24 s over. “Your cocktail is a personality test.” would fit."),
         ("H6", "", "Spritz or Negroni? It says who you <b>are</b>.", "SPRITZ OR<br>NEGRONI?", "Ends 2.22 s · score 76", "Names two drinks, but runs over 2.0 s with a pause after “Negroni”."),
         ("H5", "", "Five cocktails, five kinds of <b>people</b>.", "5 COCKTAILS<br>5 KINDS OF PEOPLE", "Ends 2.06 s · score 74", "A list promise with less “you” pull. 0.06 s over."),
         ("H3", "", "Spritz, Negroni or Margarita? It's your personality.", "SPRITZ · NEGRONI<br>· MARGARITA?", "Ends 2.90 s · score 60", "Too long. Dropped.")]
hooks = "".join(f"""<div class='v{" rec" if tag else ""}'><p class='k'>Hook {k}{" · " + tag if tag else ""}</p>
<div class='plate'>{txt}</div><p class='spoken'>“{line}”</p>{audio(k.lower())}<p class='m'><b>{t}</b></p><p class='m'>{why}</p></div>"""
                for k, tag, line, txt, t, why in HOOKS)
page = f"""<title>Order Says You</title>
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
<header style="display:grid;gap:6px"><p class="ey">024 · Your order No. 1 (new identity format) · bf_isabella (approved, one voice) · Neon at night (approved look) · 21.4 s · 10 paid images</p>
<h1>Your cocktail order says <span>who you are.</span></h1>
<p class="m">An identity reel built for sends. Five popular drinks get one playful line each, tied to something true about the drink. The hook states the premise, then each drink gets one line, ending with “Send this to the friend you thought of.” It differs from 025: no moods and no advice. The drink describes the drinker.</p></header>
<section class="card"><h2>The script, read as one paragraph</h2><p class="para">{inline(para)}</p>
<p class='k'>Draft read v2: bf_isabella, 21.4 s with the logo tail</p>{audio("draft")}</section>
<section class="card"><h2>New hooks (v2): each one states the whole premise in about 2 s</h2><p class='m'>You were right: the v1 hook (“Espresso Martini people never sleep.”) promised a reel about one drink. Every hook below now promises what the reel delivers, five orders and what each says about you. The old line 2 (“Tell me your order…”) is gone because it repeated the hook. The Espresso Martini line is now just the last of the five.</p><div class="vs">{hooks}</div></section>
<section class="card"><h2>The look: Neon at night (scored 60 of 65)</h2><p class="m">Each drink becomes its own neon sign on a wet brick wall, in its own colour: coffee, orange, red, lime and amber. A new colour every 2 to 3.5 seconds keeps the picture moving. The matrix said Aperitivo poster, but 034 uses it today, so the poster is the fallback (57 of 65). The reference frame below is 014's cover, in the same look. Once you approve, I'll make 10 Seedream images (10 credits). No clips.</p>
<div class="frames">FRAMES</div></section>
<section class="card"><h2>Lines</h2><p class="m">Bold is the stressed word. Every line has a claim id.</p>{table(S, "## Lines")}</section>
<section class="card"><h2>Beat sheet</h2><p class="m">Peak 1 is the turn to the viewer (“…and so are you”). Peak 2 is the last drink (“vodka and coffee, and you never go home”). The music swells only in the gap before it.</p>{table(B, "Mix: the music ride (narration on top; swells only in gaps).", drop=("Speed", "Pitch", "Gap before", "Learns"))}</section>
<section class="card"><h2>Things you should know</h2><ul>
<li class="flag"><b>The facts are light.</b> Each joke rests on what the drink is (IBA specs): vodka and coffee, an orange spritz, bitter and strong, a salt rim, the same recipe for decades. The jokes are opinion, not claims.</li>
<li class="flag"><b>H1’s spoken line names no drink.</b> The premise is “your order”, so frame 0 and the on-screen text show the five drinks from 0.0 s, and the voice names the first drink at 1.9 s. H6 names drinks out loud but runs over 2.0 s.</li>
<li class="flag"><b>“Aperol”:</b> the phoneme fix from 026 is applied, but speech-to-text still hears “apparel”. Please listen to the draft at about 5 s.</li>
<li class="flag"><b>Five drink names</b> go past the 3-proper-noun rule. They are the topic, as in 025.</li>
<li class="flag"><b>No brands on screen.</b> We show a plain orange spritz in a glass, never an Aperol bottle.</li></ul></section>
<section class="card ask"><h2>Your decisions</h2><ul><li><b>Hook:</b> H1 (recommended), H4, or a shortened H2?</li>
<li><b>Do you approve the script, bf_isabella, Neon at night and 10 paid images (10 credits)?</b></li></ul></section>
</div>
"""
fr = "".join(f"<img src='data:image/jpeg;base64,{base64.b64encode(open(os.path.join(D, 'review', f), 'rb').read()).decode()}' alt='{f}'>" for f in sorted(os.listdir(os.path.join(D, "review"))) if f.startswith("frame_ref_"))
page = page.replace("FRAMES", fr)
open(os.path.join(D, "review", "script.html"), "w").write(page); print(len(page))
