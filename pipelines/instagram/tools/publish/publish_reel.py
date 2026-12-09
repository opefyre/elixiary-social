#!/usr/bin/env python3
"""publish_reel.py: hand a finished reels-v2 episode to the owner's social-publisher (https://social.opefyre.com).

    python3 publish_reel.py <episode dir> --account sandbox --at 2026-11-01T19:00:00Z            # draft + validate only
    python3 publish_reel.py <episode dir> --account sandbox --at <UTC Z> --queue                  # sandbox: full test run
    python3 publish_reel.py <episode dir> --account acc_0mvp4trrjxspeyhkzs903 --at <UTC Z> --queue --owner-yes "<his words, date>"
    python3 publish_reel.py --status <post id>     |    python3 publish_reel.py --list [--account acc_0mvp4trrjxspeyhkzs903]

Reads <episode>/delivery/: final.mp4, cover.jpg, caption.txt, pinned-comment.txt (posted as the first comment; pin it in the
app). Writes the result to <episode>/delivery/publish.json. Rules (owner, 2026-10-27): queueing IS publishing, so a live
account is queued only with --owner-yes (his approval of this reel AND its time, quoted); try new flows on `sandbox` first;
never print the key. The idempotency key is derived from the account, the episode and the video's hash, so a rerun never
creates a second post for the same file."""
import argparse, hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from client import SocialPublisher, SocialPublisherError

BASE = "https://social.opefyre.com"
KEY_FILE = os.path.expanduser("~/.config/social-publisher/keys/elixiary.key")
LIVE = "acc_0mvp4trrjxspeyhkzs903"   # Instagram @elixiary.app (renamed from elixiary.ai 2026-12-09; the id never changes)

def sp():
    return SocialPublisher(BASE, open(KEY_FILE).read().strip())

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()[:12]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode", nargs="?"); ap.add_argument("--account", default="sandbox"); ap.add_argument("--at")
    ap.add_argument("--queue", action="store_true"); ap.add_argument("--owner-yes"); ap.add_argument("--audio-name"); ap.add_argument("--trial", choices=["performance","manual"], help="post as a Trial Reel; performance = graduate to the main grid automatically if it performs well (owner default since 2026-11-09)")
    ap.add_argument("--status"); ap.add_argument("--list", action="store_true")
    a = ap.parse_args(); c = sp()
    if a.status:
        p = c.get_post(a.status); print(json.dumps({k: p.get(k) for k in ("id", "account_id", "status", "scheduled_at", "published", "last_error")}, indent=1)); return
    if a.list:
        for p in c.list_posts(account_id=a.account if a.account != "sandbox" else None, limit=50).get("posts", []):
            print(p["id"], p.get("account_id"), p["status"], p.get("scheduled_at"), (p.get("metadata") or {}).get("content_id"))
        return
    ep = os.path.abspath(a.episode); name = os.path.basename(ep); d = os.path.join(ep, "delivery")
    if a.queue and a.account == LIVE and not a.owner_yes:
        sys.exit(f"refused: queueing on {LIVE} publishes it; pass --owner-yes with the owner's approval of this reel and time")
    if a.at and not a.at.endswith("Z"): sys.exit("--at must be UTC with Z, e.g. 2026-11-01T19:00:00Z")
    video, cover = os.path.join(d, "final.mp4"), os.path.join(d, "cover.jpg")
    caption = open(os.path.join(d, "caption.txt")).read().strip()
    first = open(os.path.join(d, "pinned-comment.txt")).read().strip() if os.path.exists(os.path.join(d, "pinned-comment.txt")) else None
    v, cv = c.upload_file(video), c.upload_file(cover)
    probs = (v.get("problems") or []) + (cv.get("problems") or [])
    print("media", v["id"], v.get("status"), f'{v.get("duration_s")} s {v.get("width")}x{v.get("height")}', "problems:", probs or "none")
    if probs: sys.exit("fix the media problems first (06 ADOPTING §4 ffmpeg line)")
    opts = {"share_to_feed": True, "audio_name": a.audio_name or f"Elixiary · {name.split('-', 1)[1].replace('-', ' ')}"}
    if first: opts["first_comment"] = first
    if a.trial: opts["trial"] = "SS_PERFORMANCE" if a.trial == "performance" else "MANUAL"
    post = {"account_id": a.account, "type": "reel", "caption": caption, "media": [v["id"]], "cover_media_id": cv["id"],
            "options": opts, "metadata": {"content_id": name, "source": "elixiary-social reels-v2"}}
    if a.at: post["scheduled_at"] = a.at
    p = c.create_post(post, idempotency_key=f"elixiary-{a.account}-{name}-{sha(video)}")
    chk = c.validate(p["id"]); print("post", p["id"], p["status"], "valid:", chk.get("valid"), chk.get("problems") or "")
    out = {"post_id": p["id"], "account": a.account, "scheduled_at": a.at, "status": p["status"], "valid": chk.get("valid"),
           "video_sha": sha(video), "owner_yes": a.owner_yes}
    if a.queue and chk.get("valid"):
        q = c.queue(p["id"]); out["status"] = q["status"]; print("queued:", q["status"], q.get("scheduled_at"))
    log = os.path.join(d, "publish.json"); hist = json.load(open(log)) if os.path.exists(log) else []
    hist.append(out); json.dump(hist, open(log, "w"), indent=1)

if __name__ == "__main__":
    try: main()
    except SocialPublisherError as e: sys.exit(f"social-publisher {e.status} {e.code}: {e} {getattr(e, 'details', '') or ''}")
