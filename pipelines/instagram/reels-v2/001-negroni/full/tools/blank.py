#!/usr/bin/env python3
"""blank.py <in.png> <out.png> <op> [...]: remove generated text from a plate. Coordinates are plate px (1080x1920 basis).
ops:  v:x0,y0,x1,y1            vertical interpolation per column between rows y0-1 and y1+1
      copy:x0,y0,x1,y1,sy       copy rows sy.. (same columns) over the rect (keeps paper texture)
      hfill:x0,y0,x1,y1,thr     pixels brighter than thr (letters) replaced by linear interpolation along the row
                                between the nearest darker pixels (gold letters on a dark board)"""
import subprocess, sys, numpy as np
src, dst, ops = sys.argv[1], sys.argv[2], sys.argv[3:]
w, h = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", src]).decode().split(","))
img = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]), np.uint8).reshape(h, w, 3).astype(float)
k = w / 1080
for op in ops:
    kind, a = op.split(":"); v = [int(round(float(x) * k)) for x in a.split(",")]
    if kind == "v":
        x0, y0, x1, y1 = v; top, bot = img[y0 - 1, x0:x1], img[y1 + 1, x0:x1]
        for y in range(y0, y1 + 1):
            f = (y - y0 + 1) / (y1 - y0 + 2); img[y, x0:x1] = top * (1 - f) + bot * f
    elif kind == "h":      # horizontal interpolation per row between columns x0-1 and x1+1
        x0, y0, x1, y1 = v; L, R = img[y0:y1, x0 - 1].copy(), img[y0:y1, x1 + 1].copy()
        for x in range(x0, x1 + 1):
            f = (x - x0 + 1) / (x1 - x0 + 2); img[y0:y1, x] = L * (1 - f) + R * f
    elif kind == "copy":
        x0, y0, x1, y1, sy = v; img[y0:y1, x0:x1] = img[sy:sy + (y1 - y0), x0:x1]
    elif kind == "hfill":
        x0, y0, x1, y1 = v[:4]; thr = float(a.split(",")[4])
        for y in range(y0, y1):
            row = img[y, x0:x1]; lum = row.mean(1); bad = lum > thr
            if not bad.any(): continue
            idx = np.arange(len(row)); good = ~bad
            if good.sum() < 2: continue
            for c in range(3): row[bad, c] = np.interp(idx[bad], idx[good], row[good, c])
            img[y, x0:x1] = row
    elif kind == "fill":   # flat colour = median of the rect's 2 px border (flat-vector panels)
        x0, y0, x1, y1 = v; r = img[y0:y1, x0:x1]
        b = np.concatenate([r[:2].reshape(-1, 3), r[-2:].reshape(-1, 3), r[:, :2].reshape(-1, 3), r[:, -2:].reshape(-1, 3)])
        img[y0:y1, x0:x1] = np.median(b, 0)
    elif kind in ("dfill", "vband"):
        # dfill:x0,y0,x1,y1,thr: dark glyphs on a light ground, interpolated along the row
        # vband:x0,yt0,yb0,x1,yt1,yb1,thr: bright letters inside a slanted band, interpolated down each column
        f = [float(x) * k for x in a.split(",")]
        if kind == "dfill":
            x0, y0, x1, y1 = map(int, f[:4]); thr = float(a.split(",")[4])
            for y in range(y0, y1):
                row = img[y, x0:x1]; bad = row.mean(1) < thr; good = ~bad
                if bad.any() and good.sum() > 1:
                    idx = np.arange(len(row))
                    for c in range(3): row[bad, c] = np.interp(idx[bad], idx[good], row[good, c])
        else:
            x0, yt0, yb0, x1, yt1, yb1 = f[:6]; thr = float(a.split(",")[6])
            for x in range(int(x0), min(int(x1), w)):
                u = (x - x0) / (x1 - x0); yt, yb = int(yt0 + u * (yt1 - yt0)), int(yb0 + u * (yb1 - yb0))
                col = img[yt:yb, x]; bad = col.mean(1) > thr
                bad = bad | np.roll(bad, 1) | np.roll(bad, -1) | np.roll(bad, 2) | np.roll(bad, -2); good = ~bad
                if bad.any() and good.sum() > 1:
                    idx = np.arange(len(col))
                    for c in range(3): col[bad, c] = np.interp(idx[bad], idx[good], col[good, c])
    elif kind == "poly":   # poly:x0,ya0,yb0,x1,ya1,yb1,r,g,b: slanted band filled flat (+ paper noise), for signs
        f = [float(x) for x in a.split(",")]; x0, ya0, yb0, x1, ya1, yb1 = [q * k for q in f[:6]]; rgb = np.array(f[6:9])
        rng = np.random.default_rng(1)
        for x in range(int(x0), min(int(x1), w)):
            u = (x - x0) / (x1 - x0); ya, yb = int(ya0 + u * (ya1 - ya0)), int(yb0 + u * (yb1 - yb0))
            img[ya:yb, x] = rgb + rng.normal(0, 3.5, (yb - ya, 1))
p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-i", "-", dst], input=np.clip(img, 0, 255).astype(np.uint8).tobytes())
print(dst, "ok" if p.returncode == 0 else "FAILED")
