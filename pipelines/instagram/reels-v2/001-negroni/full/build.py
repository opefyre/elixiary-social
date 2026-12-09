#!/usr/bin/env python3
"""build.py <world> [--no-render] [--snap t1,t2,...]: assemble the full Negroni reel for one look, render it, mix, run gates.
The look = worlds/<world>.html (its <style> and THEME script) + engine/story.js + its rendered hook sample (samples/<w>/out/video.mp4).
Plates come from img/ (free Higgsfield web-UI stills, see prompts/queue.json); cues = Emma's ten lines (vo/timeline.json),
music t1 (designed drop in the silence before the twist), shared story foley + the hook foley of the sample."""
import json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(HERE); SM = os.path.join(EP, "samples")
IG = os.path.abspath(os.path.join(EP, "..", "..")); SK = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social/.claude/skills/elixiarysocial-ops/scripts")
sys.path.insert(0, SM); import make as samples  # noqa: E402  (hook SFX per world)
ELX, FK, KEN = samples.ELX, samples.FK, samples.KEN
TL = json.load(open(os.path.join(HERE, "vo/timeline.json"))); DUR = TL["duration"]
W = {w["w"].lower().strip(".,?!:"): w for w in TL["words"]}
def at(lid, word, n=1):
    s, e = next(c["speech"] for c in TL["lines"] if c["id"] == lid)
    ws = [w for w in TL["words"] if s - 0.15 <= w["s"] < e and re.sub(r"[^\w']", "", w["w"]).lower() == word]
    return ws[n - 1]["s"]
HOOK_END = 5.8
DESIGNED_DARK = {"poster"}   # the poster hook cuts to black on "no" by design (one frame before the word lands)

def story_sfx():
    s = []
    add = lambda t, f, v: s.append((t, f, v))
    add(at("l04", "an") - 0.12, f"{KEN}/casino/card-slide-2.ogg", -20)                 # diagram arrives
    add(at("l04", "camperi"), f"{ELX}/elx-pour-splash.wav", -24)
    add(at("l04", "vermouth"), f"{ELX}/elx-pour-splash.wav", -25)
    add(at("l04", "soda"), f"{ELX}/elx-soda-fizz.wav", -24)
    add(at("l05", "gin"), f"{ELX}/elx-ice-clink.wav", -14)
    for i in range(3): add(at("l06", "three") + i * 0.12 + 0.2, f"{KEN}/impact/impactGlass_light_00{i + 1}.ogg", -18)
    for i in range(3): add(at("l06", "one", i + 1), f"{KEN}/impact/impactWood_light_00{i + 1}.ogg", -17)
    add(at("l07", "except"), f"{KEN}/impact/impactWood_heavy_000.ogg", -15)
    for k in ("few", "drops", "gin"): add(at("l07", k) + 0.4, f"{FK}/drip.wav", -20)
    add(at("l08", "equal") - 0.2, f"{KEN}/casino/card-slide-5.ogg", -20)
    add(at("l08", "decades"), f"{KEN}/casino/card-shove-2.ogg", -20)
    add(at("l09", "today") - 0.1, f"{ELX}/elx-ice-clink.wav", -16)
    add(at("l09", "stirred"), f"{ELX}/elx-swirl.wav", -20)
    add(at("l09", "orange"), f"{ELX}/elx-snap.wav", -22)
    l10_end = next(c["speech"][1] for c in TL["lines"] if c["id"] == "l10")
    add(l10_end + 0.25, os.path.join(IG, "brand-sound/logo-a-clink.wav"), -10)   # the sonic logo right after "Ask Elixiary"
    return s

def build(w):
    d = os.path.join(HERE, w); comp = os.path.join(d, "comp"); a = os.path.join(comp, "assets"); os.makedirs(a, exist_ok=True)
    for f in os.listdir(os.path.join(SM, "shared/js")): shutil.copy(os.path.join(SM, "shared/js", f), a)
    for f in os.listdir(os.path.join(SM, "shared/fonts")):
        if f.endswith(".woff2"): shutil.copy(os.path.join(SM, "shared/fonts", f), a)
    shutil.copy(os.path.join(SM, "shared/grain.png"), a)
    shutil.copy(os.path.join(IG, "..", "..", "elixiary_logo.png"), os.path.join(a, "logo.png"))
    for f in ("story.js", "story.css"): shutil.copy(os.path.join(HERE, "engine", f), a)
    shutil.copy(os.path.join(HERE, "story-timing.js"), a)
    shutil.copy(os.path.join(SM, w, "out", "video.mp4"), os.path.join(a, "hook.mp4"))
    src = open(os.path.join(HERE, "worlds", w + ".html")).read()
    for m in set(re.findall(r'assets/((?:img|clip)-[\w.-]+)', src)):   # plates and clips named in the world file
        kind, name = m.split("-", 1)
        shutil.copy(os.path.join(HERE, "img" if kind == "img" else "clips", name), os.path.join(a, m))
    head, body = src.split("<!--body-->")
    story = ""
    if "<!--story-->" in head: head, story = head.split("<!--story-->")
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<title>001 Negroni full reel: {w}</title>
<script src="assets/gsap.min.js"></script>
<script src="assets/timing.js"></script>
<script>
{open(os.path.join(HERE, "story-timing.js")).read()}
</script>
<link rel="stylesheet" href="assets/story.css" />
{head}
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{DUR}">
  <div id="story">{story}</div>
  <video id="hook" class="clip" src="assets/hook.mp4" data-start="0" data-duration="6.4" muted playsinline></video>
{body}
</div>
<script>
{open(os.path.join(HERE, "engine", "story.js")).read()}
</script>
<script>document.fonts.ready.then(() => {{ window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = window.STORY_TL; }});</script>
</body>
</html>
"""
    open(os.path.join(comp, "index.html"), "w").write(html)
    return d

def cues(w, d):
    c = []
    for ln in TL["lines"]: c.append({"file": os.path.join(HERE, ln["file"]), "t": ln["t"], "vol": 0, "bus": "vo"})
    m = os.path.join(IG, "music/t1-explainer-warm.mp3"); cut, back = 25.25, at("l07", "except") - 0.05
    c.append({"file": m, "t": 0.0, "from": 8.156, "dur": cut, "vol": -11, "fade_in": 0.08, "fade_out": 0.35, "bus": "music"})
    c.append({"file": m, "t": back, "from": 8.156 + back, "dur": DUR - back, "vol": -11, "fade_in": 0.04, "fade_out": 1.2, "bus": "music"})
    hook = [x for x in samples.SFX[w] if x[0] < HOOK_END]
    for t, f, v in hook + story_sfx() + [tuple(x) for x in WORLD_SFX.get(w, [])]:
        c.append({"file": f, "t": round(t, 3), "vol": v, "bus": "sfx"})
    out = os.path.join(d, "out"); os.makedirs(out, exist_ok=True)
    json.dump(c, open(os.path.join(out, "cues.json"), "w"), indent=1)
    return out

WORLD_SFX = {}   # extra per-look foley (set below as looks are built)
try:
    WORLD_SFX = json.load(open(os.path.join(HERE, "worlds", "sfx.json")))
    WORLD_SFX = {k: [(t, os.path.expanduser(f).replace("$ELX", ELX).replace("$FK", FK).replace("$KEN", KEN), v) for t, f, v in L] for k, L in WORLD_SFX.items()}
except FileNotFoundError: pass

def run(cmd, **k):
    print("$", " ".join(cmd), flush=True); r = subprocess.run(cmd, **k); r.check_returncode(); return r

if __name__ == "__main__":
    w = sys.argv[1]; d = build(w)
    if "--snap" in sys.argv:
        ts = sys.argv[sys.argv.index("--snap") + 1]
        run(["npx", "-y", "hyperframes@0.8.106", "snapshot", "comp", "--at", ts, "-o", os.path.join(d, "snaps")], cwd=d); sys.exit()
    if "--lint" in sys.argv: run(["npx", "-y", "hyperframes@0.8.106", "lint", "comp"], cwd=d); sys.exit()
    out = cues(w, d)
    if "--no-render" not in sys.argv:
        run(["npx", "-y", "hyperframes@0.8.106", "render", "comp", "-f", "30", "-q", "delivery", "--workers", sys.argv[sys.argv.index("--workers") + 1] if "--workers" in sys.argv else "2", "-o", os.path.join(out, "video.mp4")], cwd=d)
    # D1 caps video at 25 Mbps: heavy grain or halftone looks can exceed it, so re-encode those under the cap (visually lossless)
    vb = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=bit_rate", "-of", "csv=p=0", os.path.join(out, "video.mp4")], capture_output=True, text=True).stdout or 0) / 1e6
    if vb > 23:
        tmp = os.path.join(out, "video.capped.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(out, "video.mp4"), "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-maxrate", "20M", "-bufsize", "40M",
             "-profile:v", "high", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", "-an", tmp])
        os.replace(tmp, os.path.join(out, "video.mp4"))
    # balance gate A1-A3: lower any effect that crowds the voice (writes the corrected cues back before mixing)
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", d, "--duration", str(DUR), "--fix", os.path.join(out, "cues.balanced.json")], capture_output=True)
    if os.path.exists(os.path.join(out, "cues.balanced.json")): shutil.copy(os.path.join(out, "cues.balanced.json"), os.path.join(out, "cues.json"))
    run(["python3", os.path.join(SK, "mix.py"), out, "--root", d])
    subprocess.run(["python3", os.path.join(SK, "audio_balance.py"), os.path.join(out, "cues.json"), "--root", d, "--duration", str(DUR)])
    subprocess.run(["python3", os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(DUR), "--breaths", "25.2"] + (["--allow-dark"] if w in DESIGNED_DARK else []))
