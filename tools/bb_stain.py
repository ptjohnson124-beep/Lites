#!/usr/bin/env python3
"""Stain a packed clip with blood, after generation, deterministically.

WHY IN THE PIPELINE AND NOT IN THE PROMPT. A generator draws blood freshly in
every cell: different shape, different volume, different place. Across eight
cells that is not an animation, it is eight unrelated drawings with red on
them. Staining here is frame-coherent by construction -- the pool is the SAME
pool one step larger, the runs are the SAME runs one step longer -- and it is
seeded, so re-running produces identical output and the atlas stays
reproducible. It is also tunable forever without spending a generation, which
is the whole reason the project generates clean art and finishes it in post.

WHAT IT RESPECTS. Soak and runs are masked to the sprite's own alpha and can
never paint outside the figure. Pool and spatter are ground effects and are
allowed outside it, which is why --pad-bottom exists: a clip cropped tight to
a standing figure has nowhere to put a pool, and padding changes the cell
geometry, so the tool says what it did and leaves re-packing to bb_atlas.

ABSORPTION. Fabric drinks and metal beads. Rather than ask for a mask nobody
has, absorbency is read off local brightness: her jacket and undershirt are
the matte dark of the figure and take the stain fully, while plating,
highlights and lit panels shed it. Crude, and right often enough to matter.

    python3.13 tools/bb_stain.py --clip sprites/yaviel/death.webp \
        --out sprites/yaviel/death_stained.webp --start 2 --pad-bottom 40

Every amount is 0..2 where 1 is the default weight; pass 0 to switch a layer
off entirely. --preview writes a contact sheet so a pass can be judged before
it is packed.
"""
import argparse, math, os
import numpy as np
from PIL import Image

DEEP = np.array([90, 13, 18], np.float32)      # body of the stain
RIM  = np.array([142, 27, 33], np.float32)     # brighter edge, keeps it cel


def read_clip(path):
    im = Image.open(path)
    frames, durs = [], []
    try:
        i = 0
        while True:
            im.seek(i)
            frames.append(np.asarray(im.convert("RGBA")).astype(np.float32))
            durs.append(im.info.get("duration", 100))
            i += 1
    except EOFError:
        pass
    return frames, durs


def ramp(i, start, n, curve):
    """0 before `start`, rising to 1 by the last frame."""
    if i < start or n - 1 <= start:
        return 0.0
    return float(((i - start) / (n - 1 - start)) ** curve)


def figure(f, thr=40):
    return f[..., 3] > thr


def auto_source(mask):
    """Default wound point: the base of the neck, found off the BODY.

    Not the top of the ink. Yaviel carries a rifle and a sword crossed on her
    back with all four ends clear of her outline, so the topmost ink is a
    muzzle and a blade tip -- a first version put the wound there and bled her
    from the gun. Body is measured the way CAST_PROPORTIONS.md measures it,
    rows carrying at least 22% of the widest row's mass, which skips thin
    hardware and finds the torso. The neck sits just above that.
    """
    ys, xs = np.nonzero(mask)
    if not len(ys):
        return None
    per = mask.sum(axis=1)
    thick = np.nonzero(per >= 0.22 * per.max())[0]
    if not len(thick):
        return float(xs.mean()), float(ys.min())
    top, bot = int(thick.min()), int(thick.max())
    h = max(1, bot - top)
    # Just inside the top of the remaining mass. On a BEHEADED body that top
    # edge IS the neck, which is the case this tool is for. On an intact
    # figure it lands mid-skull and is wrong -- pass --source for those.
    y = top + 0.05 * h
    band = (ys >= top) & (ys <= top + 0.12 * h)
    x = float(xs[band].mean()) if band.any() else float(xs.mean())
    return x, float(y)


def absorbency(rgb, mask):
    """1 where the surface drinks, falling off where it is bright or lit."""
    lum = rgb[..., :3].mean(axis=2) / 255.0
    a = np.clip(1.25 - 1.45 * lum, 0.0, 1.0)
    return a * mask


def paint(dst, amount, colour):
    """Lay flat colour over the frame by coverage, keeping alpha as it was."""
    a = np.clip(amount, 0, 1)[..., None]
    dst[..., :3] = dst[..., :3] * (1 - a) + colour * a


def add_soak(f, mask, src, amt, radius):
    if amt <= 0 or src is None:
        return
    H, W = mask.shape
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.hypot(xx - src[0], yy - src[1])
    field = np.exp(-d / max(1.0, radius)) * absorbency(f, mask) * amt
    core = np.clip(field * 1.35 - 0.12, 0, 1)
    edge = np.clip(field * 2.2 - 0.9, 0, 1)
    paint(f, core, DEEP)
    paint(f, edge, RIM)


def add_runs(f, mask, src, amt, rng, down=(0.0, 1.0)):
    """Streaks that fall with gravity and stop where the figure stops."""
    if amt <= 0 or src is None:
        return
    H, W = mask.shape
    n = int(10 * amt)
    for _ in range(n):
        x = src[0] + rng.normal(0, 7)
        y = src[1] + rng.normal(0, 4)
        length = int(abs(rng.normal(70, 34)) * amt) + 8
        w = rng.choice([1, 1, 2, 2, 3])
        drift = rng.normal(0, 0.22)
        for s in range(length):
            x += down[0] + drift * 0.5
            y += down[1]
            xi, yi = int(round(x)), int(round(y))
            if not (0 <= xi < W and 0 <= yi < H) or not mask[yi, xi]:
                break
            k = 1.0 - s / float(length)
            x0, x1 = max(0, xi - w), min(W, xi + w + 1)
            f[yi, x0:x1, :3] = f[yi, x0:x1, :3] * (1 - 0.85 * k) + DEEP * 0.85 * k


def add_pool(f, mask, amt, rng):
    """One ellipse on the ground under the figure, growing with the ramp."""
    if amt <= 0:
        return
    H, W = mask.shape
    ys, xs = np.nonzero(mask)
    if not len(ys):
        return
    cy, cx = ys.max(), float(xs.mean())
    rx = 26 + 86 * amt
    ry = 5 + 15 * amt
    yy, xx = np.mgrid[0:H, 0:W]
    e = ((xx - cx) / rx) ** 2 + ((yy - (cy - 2)) / ry) ** 2
    body = np.clip((1.0 - e) * 3.2, 0, 1)
    rim = np.clip((1.0 - np.abs(e - 0.86) * 9.0), 0, 1) * (e < 1.25)
    paint(f, body * 0.96, DEEP)
    paint(f, rim * 0.75, RIM)
    f[..., 3] = np.maximum(f[..., 3], np.clip(body * 255 * 0.96, 0, 255))


def add_spatter(f, mask, src, amt, rng):
    if amt <= 0 or src is None:
        return
    H, W = mask.shape
    for _ in range(int(55 * amt)):
        ang = rng.uniform(-2.5, -0.6)
        r = abs(rng.normal(0, 46)) * amt
        x = int(round(src[0] + math.cos(ang) * r * rng.choice([-1, 1])))
        y = int(round(src[1] + math.sin(ang) * r * 0.45 + abs(rng.normal(0, 18))))
        if not (0 <= x < W and 0 <= y < H):
            continue
        s = max(1, int(abs(rng.normal(0, 1.6))))
        f[max(0, y - s):y + s + 1, max(0, x - s):x + s + 1, :3] = DEEP
        f[max(0, y - s):y + s + 1, max(0, x - s):x + s + 1, 3] = 255


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clip", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--start", type=int, default=2, help="first bleeding frame")
    ap.add_argument("--curve", type=float, default=0.75,
                    help="<1 floods early, >1 holds back then floods late")
    ap.add_argument("--soak", type=float, default=1.0)
    ap.add_argument("--runs", type=float, default=1.0)
    ap.add_argument("--pool", type=float, default=1.0)
    ap.add_argument("--pool-start", type=int, default=-1,
                    help="first frame with a pool; -1 = same as --start. "
                         "Blood takes time to reach the floor, so a figure "
                         "that stays standing for a few frames wants this "
                         "later than the soak.")
    ap.add_argument("--spatter", type=float, default=1.0)
    ap.add_argument("--radius", type=float, default=52.0, help="soak falloff, px")
    ap.add_argument("--pad-bottom", type=int, default=0,
                    help="transparent rows added under the figure for the pool")
    ap.add_argument("--source", default="",
                    help="'x,y;x,y;...' wound point per frame; blank = auto. "
                         "Auto assumes a headless body and puts the wound just "
                         "inside the top of the figure's mass. A body that "
                         "tips over as it falls needs the points given.")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--preview", default="")
    args = ap.parse_args()

    frames, durs = read_clip(args.clip)
    n = len(frames)
    print(f"{os.path.basename(args.clip)}: {n} frames, {frames[0].shape[1]}x{frames[0].shape[0]}")

    if args.pad_bottom:
        frames = [np.concatenate([f, np.zeros((args.pad_bottom, f.shape[1], 4), np.float32)])
                  for f in frames]
        print(f"  padded {args.pad_bottom}px under the figure -- cell geometry CHANGED, repack")

    src_list = None
    if args.source.strip():
        src_list = [tuple(float(v) for v in p.split(",")) for p in args.source.split(";")]
        if len(src_list) != n:
            raise SystemExit(f"--source has {len(src_list)} points, clip has {n} frames")

    for i, f in enumerate(frames):
        t = ramp(i, args.start, n, args.curve)
        if t <= 0:
            continue
        rng = np.random.default_rng(args.seed + i * 1009)   # per-frame, reproducible
        mask = figure(f)
        src = src_list[i] if src_list else auto_source(mask)
        add_soak(f, mask, src, args.soak * t, args.radius)
        add_runs(f, mask, src, args.runs * t, rng)
        add_spatter(f, mask, src, args.spatter * t * 0.6, rng)
        ps = args.start if args.pool_start < 0 else args.pool_start
        add_pool(f, mask, args.pool * ramp(i, ps, n, args.curve), rng)
        print(f"  frame {i+1:2d}  ramp {t:4.2f}" + (f"  wound at {src[0]:.0f},{src[1]:.0f}" if src else ""))

    imgs = [Image.fromarray(np.uint8(np.clip(f, 0, 255)), "RGBA") for f in frames]
    imgs[0].save(args.out, save_all=True, append_images=imgs[1:],
                 duration=durs, loop=0, lossless=True, quality=100)
    print(f"wrote {args.out}  {sum(durs)} ms")

    if args.preview:
        strip = np.concatenate([np.asarray(im.convert("RGB")) for im in imgs], axis=1)
        Image.fromarray(strip).save(args.preview)
        print(f"wrote {args.preview}")


if __name__ == "__main__":
    main()
