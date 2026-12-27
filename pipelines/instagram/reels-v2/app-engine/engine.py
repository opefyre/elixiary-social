#!/usr/bin/env python3
"""App-reels engine (A01-A07, organic app experiment 2027). Separate from the quiz engine (owner 2026-12-24: never touch that one).

A reel's reel.py imports this module and calls run(cfg). cfg keys:
  here      reel folder            title   composition title        css     the reel's frames/frame.html <style> text
  gaps      {line_id: gap_before_s} (default 0.4)                    until   seconds to render (None = whole voice + tail)
  layers    callable(T) -> list of layer dicts (T gives timings, see Timing)
  caps      dict(y, bg, ink, hot, font, size, radius, hide=set(line ids))   kinetic caption rail on the word stamps
  music     (file in pipelines/instagram/music, vol dB)             sfx     callable(T) -> [(t, file in skits/assets/sfx, vol dB)]
Layer dict: id, html (absolutely positioned markup using the reel's own CSS), t0, t1,
  inn: none|pop|rise|drop|slide-l|slide-r|stamp|flip|wipe-u   o: (x, y) transform origin px   idle: float px   kicks: [t, ...]
  cam: [(t, dur, scale, x, y), ...] moves the layer like a camera (scale about x, y).
  cfg push: [(t, dur, scale, x, y), ...] moves the whole frame (all layers, not captions) the same way.
  show: [(t, css selector), ...] makes parts of the layer visible at t (give them visibility:hidden in the html).
Run: <kvenv python> reel.py [--vo] [--until S] [--snap t1,t2] [--no-render]
"""
import json, os, re, shutil, subprocess, sys
import numpy as np, soundfile as sf

ROOT = os.path.expanduser("~/Desktop/Personal/Projects/elixiary-social")
SK = os.path.join(ROOT, ".claude/skills/elixiarysocial-ops/scripts")
IG = os.path.join(ROOT, "pipelines/instagram")
SH = os.path.join(IG, "reels-v2/001-negroni/samples/shared")
FX = os.path.join(IG, "skits/assets/sfx")
HF = ["npx", "-y", "hyperframes@0.8.106"]


def level_lines(vo, ids, target=-22.0, ceil=-1.0):
    """gate V5: every line at the same integrated loudness (BS.1770, LUFS) with headroom so the peak cap never decides the level.
    In place; prints lines whose peak would pass ceil (lower the target then). The mix normalises the reel to -14 LUFS."""
    import pyloudnorm as pyln
    for lid in ids:
        f = os.path.join(vo, lid + ".wav"); x, sr = sf.read(f)
        lu = pyln.Meter(sr, block_size=0.2).integrated_loudness(x); g = 10 ** ((target - lu) / 20)
        if np.max(np.abs(x)) * g > 10 ** (ceil / 20): print("level: peak cap on", lid); g = 10 ** (ceil / 20) / np.max(np.abs(x))
        if abs(20 * np.log10(g)) > 0.05: sf.write(f, x * g, sr)


def place_vo(here, gaps, start=0.03, tail=1.2):
    """lay the recorded lines on the clock with their gaps, write vo/master.wav and vo/timeline.json (lines + whisper word stamps)."""
    vo = os.path.join(here, "vo")
    if os.path.exists(os.path.join(vo, "lines.json")):   # directed takes (kokoro_reel.py, emotion presets); "text" = caption words
        L = json.load(open(os.path.join(vo, "lines.json"))); ids = [r["id"] for r in L]; texts = {r["id"]: r["text"] for r in L}
    else:
        ids = [l.split("|")[0] for l in open(os.path.join(vo, "lines.txt")).read().splitlines() if "|" in l]
        texts = {l.split("|")[0]: re.sub(r"\{[^}]*\}", "", l.split("|", 1)[1]) for l in open(os.path.join(vo, "lines.txt")).read().splitlines() if "|" in l}
    level_lines(vo, ids)

    def voiced(x, sr):
        f = int(sr * 0.01); e = np.array([np.sqrt(np.mean(x[i:i + f] ** 2)) for i in range(0, len(x) - f, f)])
        on = np.where(e > 10 ** (-40 / 20))[0]; return on[0] * 0.01, (on[-1] + 1) * 0.01
    cues, prev, sr0 = [], None, None
    for lid in ids:
        x, sr = sf.read(os.path.join(vo, lid + ".wav")); x = x.mean(1) if x.ndim > 1 else x; sr0 = sr0 or sr
        a, b = voiced(x, sr)
        t = start - a if prev is None else prev + gaps.get(lid, 0.4) - a
        cues.append({"id": lid, "t": round(t, 3), "file": f"vo/{lid}.wav", "speech": [round(t + a, 3), round(t + b, 3)], "text": texts[lid]})
        prev = t + b
    dur = round(prev + tail, 2); m = np.zeros(int(dur * sr0) + 1)
    for c in cues:
        x, _ = sf.read(os.path.join(here, c["file"])); x = x.mean(1) if x.ndim > 1 else x
        s = int(c["t"] * sr0); m[max(0, s):s + len(x)] += x[max(0, -s):len(m) - s]
    sf.write(os.path.join(vo, "master.wav"), m, sr0)
    from faster_whisper import WhisperModel
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", os.path.join(vo, "master.wav"), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(np.frombuffer(pcm, np.float32), word_timestamps=True, language="en")
    words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
    json.dump({"duration": dur, "lines": cues, "words": words}, open(os.path.join(vo, "timeline.json"), "w"), indent=1)
    for c in cues: print(c["id"], c["speech"])
    print("duration", dur); print(" ".join(w["w"] for w in words))


class Timing:
    """T.s('s02') line start, T.e('s02') line end, T.w('s02', 'eight', 2) start of the 2nd 'eight' in s02 (end=True for its end)."""
    def __init__(self, tl): self.tl = tl; self.B = {c["id"]: c["speech"] for c in tl["lines"]}
    def s(self, lid): return self.B[lid][0]
    def e(self, lid): return self.B[lid][1]
    def w(self, lid, word, n=1, end=False):
        s, e = self.B[lid]; norm = lambda t: re.sub(r"[^\w']", "", t).lower()
        alts = set(word.split("|"))   # "eight|8": whisper writes some numbers as digits
        ws = [x for x in self.tl["words"] if s - 0.3 <= x["s"] < e + 0.05 and norm(x["w"]) in alts]
        if len(ws) < n: sys.exit(f"word not found: {lid} {word}: {[x['w'] for x in self.tl['words'] if s - 0.3 <= x['s'] < e + 0.05]}")
        return ws[n - 1]["e" if end else "s"]


def align(toks, ws):
    """script tokens on whisper stamps when the word counts differ: equal words keep their stamp, a replaced run is spread
    evenly over the stamps it replaced, an inserted token takes the previous stamp."""
    import difflib
    n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=[n(t) for t in toks], b=[n(x["w"]) for x in ws], autojunk=False).get_opcodes():
        if op == "delete": continue
        for k, i in enumerate(range(i1, i2)):
            if op == "equal": j = j1 + k
            elif op == "replace": j = j1 + (k * (j2 - j1)) // (i2 - i1)
            else: j = max(0, j1 - 1)
            j = min(j, len(ws) - 1); out.append({"w": toks[i], "s": max(ws[j]["s"], out[-1]["s"] if out else 0), "e": ws[j]["e"]})
    return out


def captions(T, caps):
    """one chunk per spoken line (split at ~26 characters per row, max 2 rows), words appear on their stamps."""
    out = []
    for c in T.tl["lines"]:
        if c["id"] in caps.get("hide", set()): continue
        s, e = c["speech"]
        ws = [dict(x) for x in T.tl["words"] if s - 0.3 <= x["s"] < e + 0.05]
        for i in range(len(ws) - 1, 0, -1):   # whisper splits "twenty -four": join a piece that starts with a hyphen
            if ws[i]["w"].startswith("-"): ws[i - 1]["w"] += ws[i]["w"]; ws[i - 1]["e"] = ws[i]["e"]; del ws[i]
        text = c["text"]
        for k, v in caps.get("spell", {}).items(): text = text.replace(k, v)
        toks = re.findall(r"\S+", text.replace("...", "... ").replace("…", "… "))
        if len(toks) == len(ws):   # show the script's words (spelling, numbers as written) on whisper's stamps
            for x, t in zip(ws, toks): x["w"] = t
        elif ws:   # counts differ ("225" vs "two hundred..."): always show the SCRIPT's words; stamps from matched words, the rest spread in between
            ws = align(toks, ws)
        chunk, n = [], 0
        for x in ws:
            chunk.append(x); n += len(x["w"]) + 1
            if n > 40 and x["w"][-1:] in ".,?!:" or n > 48:
                out.append(chunk); chunk, n = [], 0
        if chunk: out.append(chunk)
    res = []
    for i, ch in enumerate(out):
        t0 = ch[0]["s"] - 0.05; t1 = out[i + 1][0]["s"] - 0.06 if i + 1 < len(out) and out[i + 1][0]["s"] - ch[-1]["e"] < 0.8 else ch[-1]["e"] + 0.35
        res.append({"id": f"cap{i}", "t0": round(t0, 3), "t1": round(t1, 3), "words": [{"w": x["w"].replace("~", "\u00a0"), "s": x["s"]} for x in ch]})   # "~" in a spell map = no line break
    return res


def html(cfg, T, layers, caps, until):
    css = cfg["css"].replace("../img/", "assets/").replace("url(grain.png)", "url(assets/grain.png)")
    css = re.sub(r"url\(([\w-]+\.woff2)\)", r"url(assets/\1)", css)
    cc = cfg["caps"]
    css += f"""
#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}
.L{{position:absolute;left:0;top:0;width:1080px;height:1920px;visibility:hidden}}
.cap{{position:absolute;left:100px;width:880px;top:{cc['y']}px;text-align:center;visibility:hidden;z-index:20}}
.cap .rb{{display:inline-block;background:{cc['bg']};color:{cc['ink']};font:{cc['font']};border-radius:{cc.get('radius', '18px')};padding:14px 26px 16px;max-width:880px;text-transform:none;letter-spacing:0;box-shadow:0 8px 18px rgba(0,0,0,.18)}}
.cap .cw{{display:none;margin:0 .14em}}
"""
    parts = []
    for l in layers:
        parts.append(f'<div class="L" id="{l["id"]}" style="z-index:{l.get("z", 1)}">{l["html"]}</div>')
    capsh = "\n".join(f'<div class="cap" id="{c["id"]}"><div class="rb">' + "".join(f'<span class="cw">{x["w"]}</span>' for x in c["words"]) + "</div></div>" for c in caps)
    js = """
const L = %s, CAPS = %s, END = %s, HOT = %s, PUSH = %s;
const tl = gsap.timeline({paused: true});
for (const l of L) {
  const el = document.getElementById(l.id), t1 = Math.min(l.t1 ?? END, END), o = l.o || [540, 960];
  const tor = o[0] + 'px ' + o[1] + 'px';
  tl.set(el, {visibility: 'visible', transformOrigin: tor}, l.t0);
  if (t1 < END) tl.set(el, {visibility: 'hidden'}, t1);
  const st = Math.max(l.t0, 0.0001), d0 = l.t0 === 0;   // frame 0 is never blank: things on screen at 0 only pulse
  if (l.inn === 'pop') d0 ? tl.fromTo(el, {scale: 1.06}, {scale: 1, duration: 0.3, ease: 'power2.out', immediateRender: false}, 0)
                       : tl.fromTo(el, {scale: 0.4}, {scale: 1, duration: 0.32, ease: 'back.out(2.2)', immediateRender: false}, st);
  if (l.inn === 'stamp') tl.fromTo(el, {scale: 1.7}, {scale: 1, duration: 0.18, ease: 'power3.in', immediateRender: false}, st);
  if (l.inn === 'rise') tl.fromTo(el, {y: 700}, {y: 0, duration: 0.42, ease: 'back.out(1.3)', immediateRender: false}, st);
  if (l.inn === 'drop') tl.fromTo(el, {y: -900}, {y: 0, duration: 0.4, ease: 'bounce.out', immediateRender: false}, st);
  if (l.inn === 'slide-l') tl.fromTo(el, {x: -1200}, {x: 0, duration: 0.36, ease: 'power3.out', immediateRender: false}, st);
  if (l.inn === 'slide-r') tl.fromTo(el, {x: 1200}, {x: 0, duration: 0.36, ease: 'power3.out', immediateRender: false}, st);
  if (l.inn === 'wipe-u') tl.fromTo(el, {clipPath: 'inset(100%% 0%% 0%% 0%%)'}, {clipPath: 'inset(0%% 0%% 0%% 0%%)', duration: 0.32, ease: 'power3.inOut', immediateRender: false}, st);
  if (l.inn === 'flip') tl.fromTo(el, {rotationX: -90}, {rotationX: 0, duration: 0.34, ease: 'back.out(1.8)', immediateRender: false}, st);
  if (l.idle) tl.fromTo(el.firstElementChild, {y: 0}, {y: -l.idle, duration: Math.max(0.6, t1 - l.t0), ease: 'sine.inOut', immediateRender: false}, l.t0);
  (l.show || []).forEach(([t, sel]) => el.querySelectorAll(sel).forEach(n => tl.set(n, {visibility: 'visible'}, t)));   // parts start hidden in CSS
  (l.kicks || []).forEach(t => { tl.to(el, {scale: 1.08, duration: 0.1, ease: 'power2.out'}, t); tl.to(el, {scale: 1, duration: 0.35, ease: 'power2.inOut'}, t + 0.1); });
  (l.cam || []).forEach(([t, d, s, x, y]) => tl.to(el, {scale: s, x: (1 - s) * (x - 540), y: (1 - s) * (y - 960), transformOrigin: '50%% 50%%', duration: d, ease: 'power2.inOut'}, t));
}
for (const c of CAPS) {
  const el = document.getElementById(c.id), ws = el.querySelectorAll('.cw');
  tl.set(el, {visibility: 'visible'}, c.t0); if (c.t1 < END) tl.set(el, {visibility: 'hidden'}, c.t1);
  tl.fromTo(el.firstElementChild, {scale: 0.88}, {scale: 1, duration: 0.14, ease: 'back.out(2.2)', immediateRender: false}, c.t0);
  c.words.forEach((w, i) => { const on = i === 0 ? c.t0 : Math.max(c.t0, w.s - 0.04);
    tl.set(ws[i], {display: 'inline-block'}, on); tl.fromTo(ws[i], {y: 8}, {y: 0, duration: 0.12, ease: 'power3.out', immediateRender: false}, on); });
}
PUSH.forEach(([t, d, s, x, y]) => tl.to('#stage', {scale: s, x: (1 - s) * (x - 540), y: (1 - s) * (y - 960), transformOrigin: '50%% 50%%', duration: d, ease: 'power2.inOut'}, t));   // whole-frame camera, captions stay put
if (document.getElementById('grain')) tl.to('#grain', {x: 40, y: -30, duration: END, ease: 'steps(' + Math.round(END * 12) + ')'}, 0);
tl.set({}, {}, END);
window.__timelines = window.__timelines || {}; window.__timelines['main'] = tl;
""" % (json.dumps(layers), json.dumps(caps), until, json.dumps(cc.get("hot", "")), json.dumps(cfg.get("push", [])))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>{cfg['title']}</title>
<script src="assets/gsap.min.js"></script><style>{css}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-width="1080" data-height="1920" data-duration="{until}">
<div id="stage" style="position:absolute;left:0;top:0;width:1080px;height:1920px">
{chr(10).join(parts)}
</div>
{capsh}
</div>
<script>{js}</script>
</body></html>"""


def run(cfg):
    here = cfg["here"]; args = sys.argv[1:]
    if "--vo" in args or not os.path.exists(os.path.join(here, "vo/timeline.json")): place_vo(here, cfg.get("gaps", {}))
    tl = json.load(open(os.path.join(here, "vo/timeline.json"))); T = Timing(tl)
    until = float(args[args.index("--until") + 1]) if "--until" in args else (cfg.get("until") or tl["duration"])
    layers = [l for l in cfg["layers"](T) if l["t0"] < until]
    caps = [c for c in captions(T, cfg["caps"]) if c["t0"] < until]
    comp = os.path.join(here, "comp"); a = os.path.join(comp, "assets")
    if os.path.exists(comp): shutil.rmtree(comp)
    os.makedirs(a)
    shutil.copy(os.path.join(SH, "js/gsap.min.js"), a); shutil.copy(os.path.join(SH, "grain.png"), a)
    for f in os.listdir(os.path.join(here, "frames")):
        if f.endswith(".woff2"): shutil.copy(os.path.join(here, "frames", f), a)
    page = html(cfg, T, layers, caps, until)
    for m in sorted(set(re.findall(r"\.\./img/([^\"')]+)", cfg["css"] + "".join(l["html"] for l in layers)))):
        os.makedirs(os.path.dirname(os.path.join(a, m)), exist_ok=True); shutil.copy(os.path.join(here, "img", m), os.path.join(a, m))
    page = page.replace("../img/", "assets/")
    open(os.path.join(comp, "index.html"), "w").write(page)
    if "--snap" in args:
        subprocess.run(HF + ["snapshot", "comp", "--at", args[args.index("--snap") + 1], "-o", "snaps"], cwd=here, check=True); return
    out = os.path.join(here, "out"); os.makedirs(out, exist_ok=True)
    cues = [{"file": os.path.join(here, c["file"]), "t": c["t"], "vol": 0, "bus": "vo"} for c in tl["lines"] if c["t"] < until]
    mf, mv, mfrom = (tuple(cfg["music"]) + (0.0,))[:3]   # optional 3rd value: start the track this many seconds in
    cues.append({"file": os.path.join(IG, "music", mf), "t": 0.0, "from": mfrom, "dur": until, "vol": mv, "fade_in": 0.05, "fade_out": 0.35, "bus": "music"})
    cues += [{"file": os.path.join(FX, f), "t": round(t, 3), "vol": v, "bus": "sfx"} for (t, f, v) in cfg["sfx"](T) if t < until]
    json.dump(cues, open(os.path.join(out, "cues.json"), "w"), indent=1)
    if "--no-render" in args: return
    for f in ("final.mp4", "video.mp4"):
        if os.path.exists(os.path.join(out, f)): os.remove(os.path.join(out, f))
    subprocess.run(HF + ["render", "comp", "-f", "30", "-q", "delivery", "--workers", "3", "-o", os.path.join(out, "video.mp4")], cwd=here, check=True)
    v = os.path.join(out, "video.mp4")
    br = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "format=bit_rate", "-of", "csv=p=0", v], capture_output=True, text=True).stdout or 0) / 1e6
    if br < 6.5:   # flat looks compress under the 6 Mbps floor of gate D1: re-encode at a fixed 8 Mbps (BT.709, High, GOP 60)
        t = os.path.join(out, "video_br.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-preset", "slow",
                        "-b:v", "8M", "-minrate", "8M", "-maxrate", "8M", "-bufsize", "8M", "-x264-params", "nal-hrd=cbr", "-g", "60",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", "-an", t], check=True)
        os.replace(t, v); print(f"bitrate {br:.2f} Mbps -> re-encoded at 8 Mbps")
    if br > 23:   # grain looks run past the 25 Mbps Instagram limit: CRF 18 with a 20 Mbps ceiling (14-build bitrate cap)
        t = os.path.join(out, "video_br.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-preset", "slow",
                        "-crf", "18", "-maxrate", "20M", "-bufsize", "40M", "-g", "60",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", "-an", t], check=True)
        os.replace(t, v); print(f"bitrate {br:.2f} Mbps -> capped (CRF 18, max 20 Mbps)")
    py = sys.executable
    cj = os.path.join(out, "cues.json")   # gates A1-A3: effects stay under the voice (lowers sfx vols in place when needed)
    subprocess.run([py, os.path.join(SK, "audio_balance.py"), cj, "--root", here, "--duration", str(until), "--fix", cj])
    subprocess.run([py, os.path.join(SK, "mix.py"), out, "--root", here, "--tp", str(cfg.get("tp", -2.0)), "--under", str(cfg.get("under", 20)), "--lift", "1.5"], check=True)
    subprocess.run([py, os.path.join(SK, "gates.py"), os.path.join(out, "final.mp4"), "--expect", str(until)])
    subprocess.run([py, os.path.join(SK, "voice_music_check.py"), os.path.join(out, "stems"), "--music", "music_ridden.wav"])   # AU7
