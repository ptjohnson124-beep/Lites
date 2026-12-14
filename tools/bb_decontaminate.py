#!/usr/bin/env python3
"""Take the white halo off a keyed sprite's soft edge.

hybrid_key unpremultiplies a near-white background out of partially covered
pixels, and on most of the cast that is enough. It is not enough wherever the
sprite's own edge is dark: a pixel that is 20% ink over white keeps most of
its white in RGB, and once the sprite is composited onto the tracker's
near-black panel that leftover shows as a pale rim. Measured across the
packed atlases, the share of soft-edge pixels sitting above 225 in every
channel was 52% on Nisal, 35% on Cole and 26% on Vergil -- against 0% on
Neven, who is pale enough that nobody would have seen it either way.

The fix does not touch alpha, so nothing about the silhouette, the
registration or the packing changes. It only replaces the COLOUR of a
soft pixel with the colour of the solid ink nearest to it, which is what
that pixel would have been if the edge had been drawn rather than keyed.

    python3.13 tools/bb_decontaminate.py web/vergil_atlas.webp [...]
    python3.13 tools/bb_decontaminate.py --all
"""
import glob, os, sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None   # the full-scale preview atlas is legitimately enormous
from scipy import ndimage

SOFT_LO, SOFT_HI = 0.04, 0.96
WHITE = 225


def fringe(a):
    al = a[..., 3] / 255.0
    soft = (al > SOFT_LO) & (al < SOFT_HI)
    if not soft.any():
        return soft, 0.0
    share = float((a[..., :3][soft].min(axis=1) > WHITE).mean())
    return soft, share


def decontaminate(path, write=True, src_bytes=None):
    import io as _io
    im = Image.open(_io.BytesIO(src_bytes) if src_bytes else path).convert("RGBA")
    a = np.asarray(im).astype(np.float32)
    soft, before = fringe(a)
    if before <= 0.02:
        print(f"{os.path.basename(path):26s} soft {int(soft.sum()):7d}  white {before*100:5.1f}%  clean, skipped")
        return False
    al = a[..., 3] / 255.0
    solid = al >= SOFT_HI
    if not solid.any():
        print(f"{os.path.basename(path):26s} no solid ink to borrow colour from, skipped")
        return False
    # nearest solid pixel for every pixel, then take that pixel's colour
    _, idx = ndimage.distance_transform_edt(~solid, return_indices=True)
    borrowed = a[..., :3][idx[0], idx[1]]
    out = a.copy()
    out[..., :3] = np.where(soft[..., None], borrowed, a[..., :3])
    after = fringe(out)[1]
    # NEVER MAKE IT WORSE. On the Glitch Husk the nearest solid ink is itself
    # pale, so borrowing its colour pushed the soft edge from 20% near-white
    # to 52% -- the opposite of the job. The measure cannot tell a real pale
    # edge from a keying halo, so where the result is not an improvement the
    # honest answer is to leave the sprite alone.
    if after >= before - 0.02:
        print(f"{os.path.basename(path):26s} soft {int(soft.sum()):7d}  white {before*100:5.1f}% -> {after*100:4.1f}%"
              "  NOT AN IMPROVEMENT, left alone")
        return False
    if write:
        # MATCH THE ORIGINAL ENCODING. Re-saving everything lossless inflated
        # the atlas set 12.0 MB -> 21.1 MB, +75%, because most of the cast was
        # packed lossy at quality 90 and only the recent ones are lossless.
        # A cosmetic edge fix is not worth 9 MB in a file that gets emailed
        # around, so the mode is read off the bytes being replaced: a lossless
        # WebP carries a VP8L chunk, a lossy one VP8-space.
        head = src_bytes if src_bytes is not None else open(path, "rb").read(64)
        was_lossless = b"VP8L" in head[:64]
        Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA").save(
            path, lossless=was_lossless, quality=(100 if was_lossless else 90), method=4)
    print(f"{os.path.basename(path):26s} soft {int(soft.sum()):7d}  white {before*100:5.1f}% -> {after*100:4.1f}%"
          + ("  written" if write else "  (dry run)"))
    return True


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    dry = "--dry" in args
    args = [x for x in args if not x.startswith("--")] or sorted(glob.glob("web/*_atlas.webp"))
    n = sum(1 for p in args if decontaminate(p, write=not dry))
    print(f"\n{n} atlas(es) changed")
