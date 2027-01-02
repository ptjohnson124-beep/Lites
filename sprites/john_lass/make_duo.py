"""John and Lass together, as in the sketch: him on the left, her in front.

Her bat and sleeve cross his coat. Run from the repo root.
"""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

TALL = 0.90       # her height against his, off the sketch
LASS_X = 1000     # where her cutout starts, in his 2x pixels


def cutout(im, gaps):
    """Drop the white paper. gaps: also drop enclosed white at least this big."""
    rgb = np.asarray(im.convert('RGB')).astype(float)
    lab, n = ndimage.label(rgb.min(axis=2) >= 247)
    outer = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    bg = np.isin(lab, outer[outer > 0])
    if gaps:
        size = np.bincount(lab.ravel())
        size[0] = 0
        bg |= np.isin(lab, np.nonzero(size >= gaps)[0])
    # pull the edge in a pixel, so no pale rim shows where they cross
    a = Image.fromarray((~bg * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))
    out = im.convert('RGBA')
    out.putalpha(a.filter(ImageFilter.GaussianBlur(0.7)))
    return out.crop(a.getbbox())


john = Image.open('sprites/john/ref/john_plain_APPROVED.png')
john = cutout(john.resize((john.width * 2, john.height * 2), Image.LANCZOS), 0)
lass = cutout(Image.open('sprites/lass/ref/lass_base_APPROVED.png'), 50)
s = john.height * TALL / lass.height
lass = lass.convert('RGBa').resize((round(lass.width * s), round(lass.height * s)),
                                   Image.LANCZOS).convert('RGBA')

M = 60
W = max(john.width, LASS_X + lass.width) + 2 * M
H = john.height + 2 * M
duo = Image.new('RGBA', (W, H), (255, 255, 255, 255))
duo.alpha_composite(john, (M, H - M - john.height))
duo.alpha_composite(lass, (M + LASS_X, H - M - lass.height))
duo.convert('RGB').save('sprites/john_lass/john_lass_duo.png')
print(duo.size, john.size, lass.size)
