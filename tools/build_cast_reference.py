#!/usr/bin/env python3
"""Rebuild sprites/CAST_STYLE_REFERENCE.png from the ORIGINAL generations.

The old reference was composited from the packed atlases, whose cells are
about 198 px tall -- already downscaled five to seven times from the art
they came from. As a style anchor that is self-defeating: it shows a
generator a blurred copy of the thing it is being asked to match, and
linework and cel edges are exactly what gets lost first.

The accepted base PNGs are the original output, ~1400 px of drawn figure
each. This builds the reference from those instead.

Figures are set at their MEASURED DRAWN HEIGHTS (docs/CAST_PROPORTIONS.md),
so the line-up also teaches relative scale, and the common scale is chosen
as the largest that upscales NOBODY -- bound here by Angi, who is the
tallest character against the smallest source.
"""
from PIL import Image
import numpy as np

# (file, drawn height from CAST_PROPORTIONS.md, label)
CAST = [
    ("sprites/justarr/ref/ACCEPTED_regular.png",  158.4, "Justarr"),
    ("sprites/john/ref/ACCEPTED_john_base.png",   180.0, "John"),
    ("sprites/stranger/ref/ACCEPTED_base.png",    194.8, "Mr. Stranger"),
    ("sprites/angi/ref/ACCEPTED_half_ritual_base.png", 215.5, "Angi"),
]
OUT_H = 1040          # tallest figure in the finished sheet
GAP   = 46

def tight(path):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(float)
    ink = a.mean(axis=2) < 238
    ys, xs = np.nonzero(ink)
    return im.crop((xs.min(), ys.min(), xs.max()+1, ys.max()+1))

figs = [(tight(p), h, n) for p, h, n in CAST]
# px per drawn unit that upscales nobody
ppu = min(im.height/h for im, h, _ in figs)
scale = OUT_H / (max(h for _, h, _ in figs) * ppu)
ppu *= scale
print(f"px per drawn unit {ppu:.2f}  (nothing upscaled: "
      f"{', '.join(f'{n} {im.height}->{int(h*ppu)}' for im, h, n in figs)})")

tiles = []
for im, h, n in figs:
    th = int(round(h*ppu))
    tw = max(1, int(round(im.width * th/im.height)))
    tiles.append((im.resize((tw, th), Image.LANCZOS), n))

W = sum(t[0].width for t in tiles) + GAP*(len(tiles)+1)
H = OUT_H + GAP*2
out = Image.new("RGB", (W, H), (255, 255, 255))
x = GAP
base = H - GAP
for im, n in tiles:
    out.paste(im, (x, base-im.height))
    x += im.width + GAP
out.save("sprites/CAST_STYLE_REFERENCE.png")
print("wrote sprites/CAST_STYLE_REFERENCE.png", out.size)
