#!/usr/bin/env python3.13
"""Palette-lock a set of animation frames to one shared palette.

AI-generated sheets draw every frame independently, so flat areas drift in
colour frame to frame. A jacket black measured across one idle took 24
different values in 24 frames and the clip held 327,838 distinct RGB values.
That drift reads as shimmer, and no amount of GIF tuning fixes it, because it
is in the source frames rather than in the encoder.

This forces every frame through one palette built from the whole clip, so a
given surface is the same colour in every frame.

Usage: python3.13 tools/bb_palette_lock.py <in_dir> <out_dir> [colours]
"""
from PIL import Image
import numpy as np, glob, os, sys

def build_palette(frames, n):
    samp = np.concatenate([f[..., :3][f[..., 3] > 8] for f in frames])
    if len(samp) > 3_000_000:
        samp = samp[np.random.default_rng(0).choice(len(samp), 3_000_000, replace=False)]
    mont = Image.fromarray(samp.reshape(-1, 1, 3).astype(np.uint8))
    p = mont.quantize(colors=n, method=Image.Quantize.MEDIANCUT, kmeans=4)
    return np.array(p.getpalette()[:n * 3], dtype=int).reshape(n, 3)

def lock(im, pal):
    h, w, _ = im.shape
    flat = im[..., :3].astype(int).reshape(-1, 3)
    out = np.empty(len(flat), dtype=np.int32)
    for i in range(0, len(flat), 200_000):
        c = flat[i:i + 200_000]
        out[i:i + 200_000] = ((c[:, None, :] - pal[None, :, :]) ** 2).sum(2).argmin(1)
    return np.dstack([pal[out].reshape(h, w, 3).astype(np.uint8), im[..., 3]])

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    ind, outd = sys.argv[1], sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 72
    fs = sorted(glob.glob(os.path.join(ind, "*.png")))
    if not fs: sys.exit("no PNGs in " + ind)
    frames = [np.array(Image.open(f).convert("RGBA")) for f in fs]
    before = len(set(map(tuple, np.concatenate([f[..., :3][f[..., 3] > 8] for f in frames]))))
    pal = build_palette(frames, n)
    os.makedirs(outd, exist_ok=True)
    locked = []
    for f, src in zip(frames, fs):
        L = lock(f, pal)
        locked.append(L)
        Image.fromarray(L).save(os.path.join(outd, os.path.basename(src)))
    after = len(set(map(tuple, np.concatenate([f[..., :3][f[..., 3] > 8] for f in locked]))))
    print("%d frames | distinct RGB %d -> %d | palette %d" % (len(fs), before, after, n))

if __name__ == "__main__":
    main()
