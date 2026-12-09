"""whiteedge.py in.png out.png [px]: add the collage's white cut-paper edge around a transparent cut-out."""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
im = Image.open(sys.argv[1]).convert("RGBA"); px = int(sys.argv[3]) if len(sys.argv) > 3 else 18
pad = px * 2; big = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); big.paste(im, (pad, pad), im)
a = np.asarray(big)[..., 3] > 40
ring = ndimage.binary_dilation(a, iterations=px)
edge = Image.fromarray((ring * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
base = Image.new("RGBA", big.size, (252, 250, 245, 0)); base.putalpha(edge)
base.alpha_composite(big); base = base.crop(base.getbbox()); base.save(sys.argv[2]); print(sys.argv[2], base.size)
