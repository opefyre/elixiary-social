#!/usr/bin/env python3
"""Post the Pinterest pins on Instagram and Threads too, one a day (owner 2026-12-28).

    python3 pipelines/pinterest/crosspost_pins.py --plan            # captions and dates only
    python3 pipelines/pinterest/crosspost_pins.py --queue           # schedule everything not yet scheduled

Rules: the 2:3 pin is widened to 4:5 (Instagram's API refuses taller), never cropped; short caption ending
"Recipe link in bio."; Christmas and New Year pins skipped; 15:00Z daily (reels go at 12:00/18:00).
Needs Pillow (run with a venv python). Log: crosspost.json.
"""
import argparse, datetime as dt, json, os, re, sys, tempfile
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "instagram"))
sys.path.insert(0, os.path.join(HERE, "..", "instagram", "tools", "publish"))
from schedule_pins import CHRISTMAS, NEW_YEAR, OUT, pins  # noqa: E402
import urllib.request

ACC = {"instagram": "acc_0mvp4trrjxspeyhkzs903", "threads": "acc_0my78jwzfogzijl39iidm"}
LOG = os.path.join(HERE, "crosspost.json")
SKIP = set(CHRISTMAS + NEW_YEAR)


def widen(src, dst):
    im = Image.open(src).convert("RGB"); W, H = round(im.height * 4 / 5), im.height; pad = (W - im.width) // 2
    bg = Image.new("RGB", (W, H))
    bg.paste(im.crop((0, 0, 4, H)).resize((pad + 40, H)), (0, 0))
    bg.paste(im.crop((im.width - 4, 0, im.width, H)).resize((pad + 40, H)), (W - pad - 40, 0))
    bg = bg.filter(ImageFilter.GaussianBlur(8)); bg.paste(im, (pad, 0))
    bg.resize((1080, 1350), Image.LANCZOS).save(dst, quality=92)


def site(url):
    """Recipe from the page's JSON-LD (the recipe database login no longer works, 2026-12-28)."""
    h = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode()
    for b in re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>', h, re.S):
        try:
            d = json.loads(b)
        except ValueError:
            continue
        for x in (d if isinstance(d, list) else d.get("@graph", [d])):
            if isinstance(x, dict) and x.get("@type") == "Recipe":
                return x
    return None


FR = {"0.25": "¼", "0.5": "½", "0.75": "¾", "1.25": "1¼", "1.5": "1½", "1.75": "1¾", "2.5": "2½", "0.33": "⅓"}


def nice(i):
    i = re.sub(r"^1 splash\b", "A splash of", i.strip())
    i = re.sub(r"\b(\d+\.\d+)\b", lambda m: FR.get(m.group(1), m.group(1)), i)
    return i


def tag(s):
    return "#" + re.sub(r"[^a-z0-9]", "", s.lower())


def clean(name):
    return re.sub(r"\s*\((cocktail|drink)\)$", "", name, flags=re.I)


def caption(slug, m, r):
    if r is None:  # a collection pin: "6 Gin Cocktails…: A, B, C."
        title, rest = m["description"].split(":", 1)
        drinks = rest.split(".")[0].strip()
        return f"{title}\n\n{drinks}.\n\nWhich one are you making first? 👇\nRecipe link in bio.\n\n" + ("#mocktails #homebar #drinkrecipes" if m["board"] == "Mocktails" or "ocktail" not in title else "#cocktailrecipes #homebar #cocktails")
    name = clean(r["name"])
    ings = [nice(i) for i in r.get("recipeIngredient", []) if i.strip()]
    line = ", ".join(ings[:6]) + (", and more" if len(ings) > 6 else "") + "." if ings else ""
    fl = re.split(r"(?<=[.!?])\s", (r.get("description") or "").strip())[0].strip()
    fl = fl if 0 < len(fl) <= 160 and not fl.endswith("!") and not fl.lower().startswith(("discover", "learn", "try")) else ""
    kind = "#mocktail" if m["board"] == "Mocktails" else "#cocktailrecipe"
    parts = [name, line, fl, "Recipe link in bio.", f"{tag(re.sub(r'[(].*?[)]', '', name))} {kind} #homebar"]
    return "\n\n".join(p for p in parts if p)


def main():
    a = argparse.ArgumentParser(); a.add_argument("--plan", action="store_true"); a.add_argument("--queue", action="store_true")
    a.add_argument("--start", default=None); a = a.parse_args()
    allp = pins(); order = json.load(open(os.path.join(HERE, "schedule.json")))
    names = [n for n, v in sorted(order.items(), key=lambda kv: kv[1]["scheduled_at"]) if n in allp and n not in SKIP
             and not n.endswith("-repost")]
    names += sorted(n for n in allp if n not in names and n not in SKIP)
    singles = [n for n in names if allp[n]["link"] != "https://elixiary.com"]
    rows = {n: site(allp[n]["link"]) for n in singles}
    start = dt.date.fromisoformat(a.start) if a.start else dt.date.today() + dt.timedelta(1)
    log = json.load(open(LOG)) if os.path.exists(LOG) else {}
    plan = [(n, f"{start + dt.timedelta(i)}T15:00:00Z", caption(n, allp[n], rows.get(n) if n in singles else None) if (n not in singles or rows.get(n)) else None) for i, n in enumerate(names)]
    if a.plan:
        for n, t, c in plan: print(t, n, "\n" + c + "\n---")
        print(len(plan), "pins"); return
    if not a.queue: return
    from publish_reel import sp
    s = sp(); tmp = tempfile.mkdtemp()
    for n, t, c in plan:
        if all(log.get(f"{ch}:{n}", {}).get("status") == "scheduled" for ch in ACC): continue
        jpg = os.path.join(tmp, n + ".jpg"); widen(os.path.join(OUT, n + ".png"), jpg)
        med = s.upload_file(jpg)
        for ch, acc in ACC.items():
            k = f"{ch}:{n}"
            if log.get(k, {}).get("status") == "scheduled": continue
            try:
                po = s.create_post({"account_id": acc, "type": "image", "caption": c, "media": [med["id"]], "scheduled_at": t,
                                    "metadata": {"content_id": n, "source": "elixiary-social pin-crosspost"}}, idempotency_key=f"elixiary-pinx-{ch}-{n}")
                v = s.validate(po["id"])
                st = s.queue(po["id"]).get("status") if v["valid"] else "INVALID " + "; ".join(v["problems"])
            except Exception as e:
                st, po = "ERR " + str(e)[:200], {"id": None}
            log[k] = {"post_id": po["id"], "at": t, "status": st, "owner_yes": "Yes, schedule them (2026-12-28)"}
            json.dump(log, open(LOG, "w"), indent=1)
            if st != "scheduled": print(k, st, flush=True)
    import collections; print(collections.Counter(v["status"] for v in log.values()))


if __name__ == "__main__":
    main()
