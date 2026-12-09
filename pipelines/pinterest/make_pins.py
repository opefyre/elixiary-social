#!/usr/bin/env python3
"""Make 1000x1500 Pinterest recipe pins from the Elixiary recipe database.

    python3 pipelines/pinterest/make_pins.py negroni margarita
    python3 pipelines/pinterest/make_pins.py --mocktails 5
    python3 pipelines/pinterest/make_pins.py --cocktails 5

Reads curated_recipes (read-only), renders each pin with headless Chrome and
writes out/<slug>.png plus out/<slug>.json (title, description, link, board).
"""
import argparse, html, json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "instagram"))
import pg  # noqa: E402

OUT = os.path.join(HERE, "out")
LOGO = os.path.abspath(os.path.join(HERE, "..", "..", "elixiary_logo.png"))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
COLS = ("id,name,slug,category,glassware,garnish,prep_time,difficulty,image_url,"
        "ingredients,instructions,flavor_profile,meta_description,is_mocktail,calories_kcal")


def fetch(slugs=None, mocktails=None, n=5):
    if slugs:
        safe = ",".join("'%s'" % s.replace("'", "") for s in slugs)
        where = f"slug IN ({safe})"
        order = "name"
    else:
        where = "is_mocktail" if mocktails else "NOT is_mocktail"
        order = "view_count DESC NULLS LAST, name"
    sql = (f"SELECT to_jsonb(x) FROM (SELECT {COLS} FROM curated_recipes "
           f"WHERE {where} AND image_url IS NOT NULL "
           f"AND jsonb_array_length(ingredients) > 0 ORDER BY {order} LIMIT {int(n) if not slugs else 1000}) x;")
    return pg.rows(sql)


def first_sentence(text, limit=110):
    if not text:
        return ""
    s = text.split(". ")[0].strip().rstrip(".") + "."
    return s if len(s) <= limit else ""


def page(r):
    e = html.escape
    ings = r["ingredients"][:7]
    rows = "".join(
        f'<li><span class="m">{e(i.get("measure") or "")}</span>'
        f'<span class="n">{e(i.get("name") or "")}</span></li>' for i in ings)
    more = len(r["ingredients"]) - len(ings)
    if more > 0:
        rows += f'<li class="more">+ {more} more on the recipe page</li>'
    kind = "Mocktail" if r.get("is_mocktail") else "Cocktail"
    chips = [c for c in (r.get("prep_time"), r.get("difficulty"),
                         r.get("glassware")) if c]
    chips_html = "".join(f"<span>{e(c)}</span>" for c in chips)
    name = e(re.sub(r"\s*\((cocktail|drink)\)$", "", r["name"], flags=re.I))
    size = 108 if len(r["name"]) <= 12 else 88 if len(r["name"]) <= 20 else 70
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500&family=Inter:wght@300;400;500&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1000px;height:1500px;overflow:hidden;background:#0f2a22}}
.photo{{position:absolute;inset:0;background:url('{e(r["image_url"])}') center 30%/cover}}
.fade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,26,20,.35) 0%,rgba(10,26,20,0) 18%,rgba(10,26,20,0) 38%,rgba(10,26,20,.82) 62%,#0b1f18 100%)}}
.top{{position:absolute;top:64px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;
  font:500 22px Inter,sans-serif;letter-spacing:.22em;text-transform:uppercase;color:#fff}}
.top .tag{{padding:12px 22px;border-radius:999px;background:rgba(255,255,255,.16);backdrop-filter:blur(14px)}}
.top img{{width:72px;height:72px}}
.card{{position:absolute;left:72px;right:72px;bottom:84px;color:#fff}}
h1{{font:400 {size}px/1.0 Fraunces,Georgia,serif;letter-spacing:-.02em;margin-bottom:18px}}
.desc{{font:300 28px/1.4 Inter,sans-serif;color:rgba(255,255,255,.82);max-width:800px;margin-bottom:28px}}
.chips{{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:30px}}
.chips span{{font:400 22px Inter,sans-serif;padding:10px 20px;border-radius:999px;border:1px solid rgba(255,255,255,.28);color:rgba(255,255,255,.92)}}
.glass{{background:rgba(255,255,255,.09);backdrop-filter:blur(22px);border-radius:28px;padding:30px 36px}}
.glass h2{{font:500 20px Inter,sans-serif;letter-spacing:.22em;text-transform:uppercase;color:#d8b26a;margin-bottom:16px}}
ul{{list-style:none}}
li{{display:grid;grid-template-columns:240px 1fr;gap:20px;font:400 28px/1.55 Inter,sans-serif}}
li .m{{color:#d8b26a;font-weight:500}}
li.more{{display:block;font-size:22px;color:rgba(255,255,255,.6);margin-top:6px}}
.foot{{display:flex;justify-content:space-between;margin-top:26px;font:400 24px Inter,sans-serif;color:rgba(255,255,255,.78)}}
.foot b{{font-weight:500;color:#fff}}
</style></head><body>
<div class="photo"></div><div class="fade"></div>
<div class="top"><span class="tag">{kind} recipe</span><img src="file://{LOGO}"></div>
<div class="card">
<h1>{name}</h1>
<p class="desc">{e(first_sentence(r.get("flavor_profile") or r.get("meta_description")))}</p>
<div class="chips">{chips_html}</div>
<div class="glass"><h2>Ingredients</h2><ul>{rows}</ul></div>
<div class="foot"><span>Full recipe at <b>elixiary.com</b></span><span>{e(("Garnish: " + r["garnish"]) if r.get("garnish") else "")}</span></div>
</div></body></html>"""


def meta(r):
    kind = "mocktail" if r.get("is_mocktail") else "cocktail"
    ing = ", ".join(i["name"] for i in r["ingredients"][:4] if i.get("name"))
    return {
        "title": f"{r['name']} {kind.title()} Recipe"[:100],
        "description": (f"How to make a {r['name']}: {ing}. "
                        f"{first_sentence(r.get('flavor_profile'), 200)} "
                        f"Full recipe, steps and swaps on Elixiary.")[:500],
        "link": f"https://elixiary.com/cocktails/{r['slug']}",
        "board": "Mocktails" if r.get("is_mocktail") else "Cocktail Recipes",
        "alt": f"A {r['name']} {kind} in a {r.get('glassware') or ''} glass".replace("  ", " "),
    }


FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1'
         '&family=Gloock&family=Inter:wght@300;400;500;600;700'
         '&family=Fraunces:opsz,wght@9..144,600;9..144,800&display=swap" rel="stylesheet">')








def measure(i):
    """'1 oz · 30 ml' when the amount is in ml, else the recipe's own wording."""
    if i.get("unit") == "ml" and isinstance(i.get("amount"), (int, float)):
        oz = i["amount"] / 30
        ozs = ("%g" % (round(oz * 4) / 4)) if oz >= 0.25 else "%g" % round(oz, 2)
        frac = {"0.25": "¼", "0.5": "½", "0.75": "¾", "1.25": "1¼", "1.5": "1½", "1.75": "1¾",
                "2.25": "2¼", "2.5": "2½", "2.75": "2¾"}
        return f"{frac.get(ozs, ozs)} oz", f"{i['amount']:g} ml"
    return (i.get("measure") or ""), ""




def doc(css, body):
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>'
            '*{margin:0;padding:0;box-sizing:border-box}html,body{width:1000px;height:1500px;overflow:hidden}'
            f'{css}</style></head><body>{body}</body></html>')







STYLES = {"glass": page}


def page_collection(title, recs, kicker):
    """One pin with several drinks: a grid of mini recipes."""
    e = html.escape
    cells = ""
    for r in recs[:6]:
        ings = "".join(f"<li><b>{e(measure(i)[0])}</b> {e(i.get('name') or '')}</li>" for i in r["ingredients"][:4])
        cells += (f"<div class=cell><i style=\"background-image:url('{e(r['image_url'])}')\"></i>"
                  f"<h3>{e(r['name'])}</h3><ul>{ings}</ul></div>")
    ts = 92 if len(title) <= 26 else 74 if len(title) <= 34 else 62
    return doc(f"""body{{background:#f6f0e6;font-family:Inter,sans-serif;color:#1b1b19}}
.k{{position:absolute;top:56px;left:0;right:0;text-align:center;font:600 19px Inter;letter-spacing:.3em;color:#a06a2c}}
h1{{position:absolute;top:92px;left:40px;right:40px;text-align:center;font:400 {ts}px/1 'Instrument Serif',serif;white-space:nowrap}}
.grid{{position:absolute;top:220px;left:40px;right:40px;bottom:110px;display:grid;grid-template-columns:1fr 1fr 1fr;grid-template-rows:1fr 1fr;gap:22px}}
.cell{{background:#fff;border-radius:22px;overflow:hidden;display:flex;flex-direction:column}}
.cell i{{height:330px;background:center 40%/cover}}
.cell h3{{font:400 31px/1.05 'Instrument Serif',serif;padding:14px 16px 6px}}
.cell ul{{list-style:none;padding:0 16px 12px}}.cell li{{font:400 17px/1.45 Inter;color:#3c3a36}}.cell li b{{color:#a06a2c;font-weight:600}}
.f{{position:absolute;left:0;right:0;bottom:40px;display:flex;justify-content:center;align-items:center;gap:14px;font:600 22px Inter;letter-spacing:.05em}}.f img{{width:46px}}""",
    f"""<div class=k>{e(kicker.upper())}</div><h1>{e(title)}</h1><div class=grid>{cells}</div>
<div class=f><img src="file://{LOGO}">Full recipes at elixiary.com</div>""")


def shoot(src, png):
    """Screenshot with a fresh Chrome profile, so a stale page is never reused."""
    with tempfile.TemporaryDirectory() as prof:
        subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--disable-gpu",
                        f"--user-data-dir={prof}", "--allow-file-access-from-files",
                        "--virtual-time-budget=10000", "--window-size=1000,1500",
                        f"--screenshot={png}", "file://" + src], check=True, capture_output=True)


def render(r, style="glass"):
    os.makedirs(OUT, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(STYLES[style](r))
        src = f.name
    png = os.path.join(OUT, r["slug"] + ("" if style == "glass" else "-" + style) + ".png")
    shoot(src, png)
    os.unlink(src)
    with open(os.path.join(OUT, r["slug"] + ".json"), "w") as f:
        json.dump(meta(r), f, indent=1, ensure_ascii=False)
    return png


def render_collection(title, slugs, kicker, name):
    recs = {r["slug"]: r for r in fetch(slugs=slugs)}
    recs = [recs[s] for s in slugs if s in recs]
    os.makedirs(OUT, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(page_collection(title, recs, kicker))
        src = f.name
    png = os.path.join(OUT, name + ".png")
    shoot(src, png)
    os.unlink(src)
    return png


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--cocktails", type=int)
    ap.add_argument("--mocktails", type=int)
    ap.add_argument("--style", default="glass", choices=list(STYLES) + ["all"])
    ap.add_argument("--shortlist", action="store_true", help="every drink in shortlist.csv")
    ap.add_argument("--collection", nargs=3, metavar=("TITLE", "KICKER", "NAME"),
                    help="one grid pin of the given slugs, e.g. '6 Christmas Mocktails' 'Holiday mocktails' xmas-mocktails")
    a = ap.parse_args()
    if a.collection:
        print(render_collection(a.collection[0], a.slugs, a.collection[1], a.collection[2]))
        return
    recs = []
    if a.shortlist:
        import csv
        a.slugs += [x["slug"] for x in csv.DictReader(open(os.path.join(HERE, "shortlist.csv")))]
    if a.slugs:
        recs += fetch(slugs=a.slugs)
    if a.cocktails:
        recs += fetch(mocktails=False, n=a.cocktails)
    if a.mocktails:
        recs += fetch(mocktails=True, n=a.mocktails)
    styles = list(STYLES) if a.style == "all" else [a.style]
    for r in recs:
        for st in styles:
            print(render(r, st))


if __name__ == "__main__":
    main()
