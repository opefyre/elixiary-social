#!/usr/bin/env python3
"""Schedule the pins in out/ on Pinterest @elixiary through the social publisher, 2 a day.

    python3 pipelines/pinterest/schedule_pins.py --plan              # print the order and times only
    python3 pipelines/pinterest/schedule_pins.py --queue --only 1    # queue the first one (a test)
    python3 pipelines/pinterest/schedule_pins.py --queue             # queue everything not yet queued

Order: Christmas pins first (before 25 Dec), New Year's drinks in the last days of December, then the rest
with a collection every 8th slot. Slots: 12:00Z and 21:00Z (owner 2026-12-09: noon and evening Lisbon, morning and afternoon New York).
Results go to schedule.json, so a rerun never queues a pin twice (the idempotency key is the pin name too).
Owner approved scheduling all pins on 2026-12-09.
"""
import argparse, datetime as dt, glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "instagram", "tools", "publish"))
from publish_reel import sp  # noqa: E402

ACCOUNT = "acc_0mwxgquc97hqz0um2kugz"           # pinterest:@elixiary
BOARDS = {"Cocktail Recipes": "271904964942075704", "Mocktails": "271904964942075705"}
OUT = os.path.join(HERE, "out")
LOG = os.path.join(HERE, "schedule.json")

CHRISTMAS = ["christmas-drinks", "holiday-mocktails", "mulled-wine", "eggnog", "hot-buttered-rum", "gluhwein",
             "mexican-hot-chocolate", "hot-spiced-apple-cider", "non-alcoholic-mulled-wine",
             "cranberry-spritz-mocktail", "hot-toddy", "irish-coffee", "rich-hot-cocoa"]
NEW_YEAR = ["spritz-bubbly", "champagne-cocktail", "french-75", "kir-royale", "bellini", "mimosa",
            "russian-spring-punch", "negroni-sbagliato"]


def pins():
    return {os.path.basename(p)[:-5]: json.load(open(p)) for p in glob.glob(os.path.join(OUT, "*.json"))}


def slots(start):
    t = start
    while True:
        for h in (12, 21):
            s = t.replace(hour=h, minute=0, second=0, microsecond=0)
            if s > start + dt.timedelta(minutes=20):
                yield s
        t += dt.timedelta(days=1)


def plan(now):
    allp = pins()
    have = lambda xs: [x for x in xs if x in allp]
    xmas, ny = have(CHRISTMAS), have(NEW_YEAR)
    collections = sorted(k for k in allp if allp[k]["link"] == "https://elixiary.com" and k not in xmas + ny)
    singles = sorted(k for k in allp if k not in xmas + ny + collections)
    rest = []
    while singles or collections:
        if collections and len(rest) % 8 == 0:
            rest.append(collections.pop(0))
        elif singles:
            rest.append(singles.pop(0))
        else:
            rest.append(collections.pop(0))
    order, gen, ny_from = [], slots(now), dt.datetime(2026, 12, 27, tzinfo=dt.timezone.utc)
    queue = list(xmas)
    for s in gen:
        if not queue and not ny and not rest:
            break
        if queue:
            name = queue.pop(0)
        elif ny and s >= ny_from:
            name = ny.pop(0)
        elif rest and (not ny or s < ny_from):
            name = rest.pop(0)
        else:
            name = ny.pop(0) if ny else rest.pop(0)
        order.append((name, s.strftime("%Y-%m-%dT%H:%M:%SZ")))
    return order, allp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--queue", action="store_true")
    ap.add_argument("--only", type=int)
    a = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc)
    log = json.load(open(LOG)) if os.path.exists(LOG) else {}
    if log:   # keep the times already queued; plan only the rest after the last one
        last = max(v["scheduled_at"] for v in log.values())
        now = max(now, dt.datetime.fromisoformat(last.replace("Z", "+00:00")))
    order, allp = plan(now)
    order = [(n, t) for n, t in order if n not in log]
    if a.only:
        order = order[:a.only]
    if a.plan or not a.queue:
        for n, t in order:
            print(t, allp[n]["board"], n)
        print(len(order), "pins")
        return
    c = sp()
    for n, t in order:
        m = allp[n]
        med = c.upload_file(os.path.join(OUT, n + ".png"))
        if med.get("problems"):
            print("media problem", n, med["problems"]); continue
        post = {"account_id": ACCOUNT, "type": "image", "caption": m["description"][:800], "media": [med["id"]],
                "scheduled_at": t, "metadata": {"content_id": n, "source": "elixiary-social pinterest"},
                "options": {"title": m["title"][:100], "link": m["link"],
                            "pinterest": {"board_id": BOARDS[m["board"]]}}}
        p = c.create_post(post, idempotency_key=f"elixiary-pinterest-{n}")
        chk = c.validate(p["id"])
        if not chk.get("valid"):
            print("invalid", n, chk.get("problems")); continue
        q = c.queue(p["id"])
        log[n] = {"post_id": p["id"], "scheduled_at": t, "status": q["status"]}
        json.dump(log, open(LOG, "w"), indent=1)
        print(t, q["status"], n)


if __name__ == "__main__":
    main()
