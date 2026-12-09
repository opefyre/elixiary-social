#!/usr/bin/env python3
"""prep_img.py: img/raw (paid Seedream stills, credits.md) → img/pl (1080×1920 full-bleed plates: each neon sign fitted into the
safe box x 90–940, y ~340–1320 so tags sit above and captions below) and img/el (small neon props keyed to alpha by luminance,
soft radial edge). Where the fit needs more wall than the still has, the canvas is extended with a blurred, darkened mirror.
Writes img/layout.json (points of interest in reel coordinates). Run with the vrolen venv (PIL + numpy)."""
import json, os, numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, "img/raw")
os.makedirs(os.path.join(HERE, "img/pl"), exist_ok=True); os.makedirs(os.path.join(HERE, "img/el"), exist_ok=True)
PAD = 1200
def padded(im):   # mirror-extend every side by PAD, blurred and darkened toward the outside (wet street / brick read on)
    W, H = im.size; pass
    a = np.asarray(im).astype(np.float32); big = np.pad(a, ((PAD, PAD), (PAD, PAD), (0, 0)), mode="symmetric")
    b = np.asarray(Image.fromarray(big.astype(np.uint8)).filter(ImageFilter.GaussianBlur(45))).astype(np.float32)
    yy, xx = np.mgrid[0:H + 2 * PAD, 0:W + 2 * PAD]
    d = np.maximum(np.maximum(PAD - xx, xx - (W + PAD - 1)), np.maximum(PAD - yy, yy - (H + PAD - 1))).clip(0)
    dbot = np.clip(yy - (H + PAD - 1), 0, None); side = np.maximum(np.maximum(PAD - xx, xx - (W + PAD - 1)), PAD - yy).clip(0)
    f = np.where(side > 0, np.clip(1 - side / 260, 0.18, 1), np.clip(1 - dbot / 1600, 0.6, 1))[..., None]   # below the still: a wet-street reflection, barely darkened
    d = np.where(side > 0, side, dbot // 3)   # the reflection keeps more detail (feathers over ~480 px); night = np.array([22, 18, 27], np.float32)
    night = np.array([22, 18, 27], np.float32); m = np.clip(1 - d / 160, 0, 1)[..., None]; out = (big * m + b * (1 - m)) * f + night * (1 - f)   # the mirror feathers into its blur: no seam
    return Image.fromarray(out.astype(np.uint8))
BOX = (90, 420, 940, 1330)   # where the sign goes in the reel frame
PLATES = {   # name: raw still, the sign's bounding box in raw pixels, optional target box
    "group": ("el_group", (389, 828, 1368, 1339), (130, 800, 950, 1260)),   # centred under a three-row hook
    "spritz": ("el_spritz", (742, 435, 1485, 1792), None),
    "negroni": ("el_negroni", (768, 614, 1331, 1280), None),
    "margarita": ("el_margarita", (512, 358, 1613, 1818), None),
    "oldfashioned": ("el_oldfashioned", (333, 486, 1434, 1690), None),
    "espresso": ("el_espresso", (640, 579, 1382, 1628), None),
}
POI = {"espresso": {"beans": [(947, 671), (1024, 655), (1116, 671)]}, "oldfashioned": {"stool": [(1216, 1250)]},
       "group": {"signs": [(450, 1150), (580, 1100), (720, 1100), (930, 1050), (1200, 1050)]}}
layout = {}
for n, (src, (x0, y0, x1, y1), tb) in PLATES.items():
    bx0, by0, bx1, by1 = tb or BOX
    k = min((bx1 - bx0) / (x1 - x0), (by1 - by0) / (y1 - y0))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; tx, ty = (bx0 + bx1) / 2, (by0 + by1) / 2
    ox, oy = cx - tx / k, cy - ty / k                                     # raw pixel at the reel's (0, 0)
    im = padded(Image.open(os.path.join(R, src + ".png")).convert("RGB"))
    im.crop((round(ox + PAD), round(oy + PAD), round(ox + PAD + 1080 / k), round(oy + PAD + 1920 / k))).resize((1080, 1920), Image.LANCZOS).save(os.path.join(HERE, "img/pl", n + ".png"))
    to = lambda p: (round((p[0] - ox) * k), round((p[1] - oy) * k))
    layout[n] = {"k": round(k, 3), "sign": [*to((x0, y0)), *to((x1, y1))], **{q: [to(p) for p in ps] for q, ps in POI.get(n, {}).items()}}
PROPS = {"camera": ("el_camera", (1180, 700, 1700, 1450)), "disco": ("el_disco", (980, 380, 1690, 1400)), "moon": ("el_moon", (880, 780, 1250, 1150))}
for n, (src, box) in PROPS.items():
    im = np.asarray(Image.open(os.path.join(R, src + ".png")).convert("RGB").crop(box)).astype(np.float32) / 255
    lum = im.max(2); a = np.clip((lum - 0.52) / 0.33, 0, 1) ** 1.4          # the tube and its hot glow; dark brick → transparent
    h, w = a.shape; yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2))
    a *= np.clip((1.0 - r) / 0.25, 0, 1)                                     # soft radial edge: no box corners
    Image.fromarray(np.dstack([im * 255, a[..., None] * 255]).astype(np.uint8), "RGBA").save(os.path.join(HERE, "img/el", n + ".png"))
json.dump(layout, open(os.path.join(HERE, "img/layout.json"), "w"), indent=1); print(json.dumps(layout))
