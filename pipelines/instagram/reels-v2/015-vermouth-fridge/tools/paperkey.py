"""paperkey.py in.png out.png: cut a torn-paper collage piece off its grey background, keeping the white torn edge and tape.
The white paper border is brighter than the grey ground: find it, close it, fill its inside, keep the largest piece."""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
im = Image.open(sys.argv[1]).convert("RGB"); im.thumbnail((1600, 1600)); a = np.asarray(im).astype(float)
h, w = a.shape[:2]; k = max(8, w // 40); g = a.mean(2)
bgv = np.median(np.concatenate([g[:k, :k].ravel(), g[:k, -k:].ravel(), g[-k:, :k].ravel(), g[-k:, -k:].ravel()]))
white = g > bgv + 14
white = ndimage.binary_closing(white, iterations=6)
fg = ndimage.binary_fill_holes(white)
fg = ndimage.binary_opening(fg, iterations=3)
lab, n = ndimage.label(fg)
if n: sz = ndimage.sum(fg, lab, range(1, n + 1)); fg = lab == (np.argmax(sz) + 1)
alpha = Image.fromarray((fg * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))
o = im.convert("RGBA"); o.putalpha(alpha); o = o.crop(o.getbbox()); o.save(sys.argv[2]); print(sys.argv[2], o.size)
