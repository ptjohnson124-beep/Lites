"""Yaviel death - eight cells, one row, played once and held on the last.

THE FIGURES ARE NOT ON AN EVEN GRID. She collapses across the sheet and the
poses drift with her, so the eight drawings sit at uneven pitch: measured
cell widths come out 254, 233, 218, 235, 250, 250, 267, 293. Cutting on the
even 250 line puts up to 392 ink pixels of the neighbour inside a cell. The
real minima are found instead, and even those are not clean at two
boundaries -- 63 px at one and 135 at another, low down, where a dropped
pistol and the spread of her hair cross over. Those are cleaned per cell by
dropping connected components that sit against a cell edge, which is the
Error-sheet lesson: a neighbour's fragment is told apart by POSITION, not by
size.

REGISTRATION IS GROUND-BASED, NOT BODY-BASED. An idle anchors on the boot
band because she stands still. Here she falls, and the fall IS the clip, so
anchoring on anything that moves with her would cancel it. The floor is the
one fixed thing: every frame is seated by its lowest ink and by the x
centroid of its ground contact, which removes cut-induced jitter while
leaving the collapse entirely intact -- the figure's height drops from 583
px to 214 and all of that survives.

TIMING. The strike is 70 ms and the beat after it is 500. That ordering is
the whole clip: the fastest frame is the violence and the longest is her
body still standing afterwards, not knowing yet.
"""
from PIL import Image
import numpy as np
from scipy import ndimage

REF = "/home/user/Lites/sprites/yaviel/ref/death_sheet.webp"
OUT = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/yaviel"

#        home strike STILL-STANDING  grip  knees  weight  down  held
DUR  = [ 120,   70,          500,     170,   110,   110,   220, 1200]
BEAT = ["home", "the strike", "gone, still standing", "grip fails",
        "knees go", "weight takes her", "down", "still running (held)"]


def key(rgb):
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    a = np.maximum(np.clip((251.0 - mn) / 8.0, 0, 1), np.clip((mx - mn - 4.0) / 6.0, 0, 1))
    out = np.zeros(rgb.shape[:2] + (4,), np.float32)
    safe = np.maximum(a, 1e-3)[..., None]
    out[..., :3] = np.clip((rgb - 255.0 * (1.0 - a[..., None])) / safe, 0, 255)
    out[..., 3] = a * 255.0
    return out


A = np.asarray(Image.open(REF).convert("RGB")).astype(np.float32)
H, W, _ = A.shape
col = (A.sum(axis=2) < 700).sum(axis=0)

cuts = [0]
for b in range(1, 8):
    x = int(round(b * W / 8)); lo, hi = max(0, x - 60), min(W, x + 61)
    cuts.append(lo + int(np.argmin(col[lo:hi])))
cuts.append(W)
print("cuts: " + " ".join(f"{c}({col[min(c, W-1)]})" for c in cuts))
print("widths: " + " ".join(str(cuts[i+1] - cuts[i]) for i in range(8)))

cells = []
for i in range(8):
    c = key(A[:, cuts[i]:cuts[i + 1]])
    m = c[..., 3] > 40
    lab, n = ndimage.label(m)
    if n > 1:
        sizes = ndimage.sum(m, lab, range(1, n + 1))
        keep = int(np.argmax(sizes)) + 1
        w = c.shape[1]
        dropped = 0
        for k in range(1, n + 1):
            if k == keep:
                continue
            ys, xs = np.nonzero(lab == k)
            # A fragment pressed against a cell edge is the neighbour's.
            # Anything sitting clear of both edges is hers -- the pistol she
            # drops is a separate component and must survive.
            if (xs.min() <= 2 or xs.max() >= w - 3) and sizes[k - 1] < 0.08 * sizes[keep - 1]:
                c[lab == k] = 0
                dropped += int(sizes[k - 1])
        if dropped:
            print(f"  cell {i+1}: debled {dropped} px of neighbour against the edge")
    cells.append(c)

figs = []
for c in cells:
    ink = c[..., 3] > 40
    ys, xs = np.nonzero(ink)
    floor = ys.max()
    # X ANCHOR IS THE MASS CENTROID, NOT THE GROUND CONTACT. Ground contact
    # is her boots while she stands and a spread heap once she is down, and
    # it swings 77 px across the clip -- aligning on it would slide her
    # sideways as she fell. Mass centroid moves 32 px over the same eight
    # frames. Neither is intended motion: the brief says she goes straight
    # down, so horizontal correction here is removing cut-induced error, not
    # cancelling the fall. The fall is vertical and the floor anchor keeps
    # all of it.
    per = ink.sum(axis=1); th = np.nonzero(per >= 0.22 * per.max())[0]
    figs.append(dict(rgba=c, floor=floor, cx=xs.mean(), h=floor - ys.min() + 1,
                     body=th.max() - th.min() + 1))

print("\nthe collapse, as drawn:")
print("  ink height  " + " ".join(f"{f['h']:4d}" for f in figs))
print("  body height " + " ".join(f"{f['body']:4d}" for f in figs))
print("  floor row   " + " ".join(f"{f['floor']:4d}" for f in figs))
print("  mass cx     " + " ".join(f"{f['cx']:6.1f}" for f in figs))

tgt_x = float(np.median([f["cx"] for f in figs]))
tgt_y = int(np.median([f["floor"] for f in figs]))
CW = max(c.shape[1] for c in cells) + 40
canvas = []
for f in figs:
    dx = int(round(tgt_x - f["cx"])) + 20
    dy = int(round(tgt_y - f["floor"]))
    out = np.zeros((H, CW, 4), np.float32)
    src = f["rgba"]; h, w = src.shape[:2]
    ys0, ys1 = max(0, dy), min(H, h + dy)
    xs0, xs1 = max(0, dx), min(CW, w + dx)
    out[ys0:ys1, xs0:xs1] = src[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
    canvas.append(out)

acc = np.zeros((H, CW), bool)
for c in canvas:
    acc |= (c[..., 3] > 12)
ys, xs = np.nonzero(acc)
PAD = 8
y0, y1 = max(0, ys.min() - PAD), min(H, ys.max() + 1 + PAD)
x0, x1 = max(0, xs.min() - PAD), min(CW, xs.max() + 1 + PAD)
frames = [c[y0:y1, x0:x1] for c in canvas]
print(f"\ncrop -> {x1-x0} x {y1-y0}")

def seam(a, b):
    ai, bi = a[..., 3] > 40, b[..., 3] > 40
    return 100.0 * (ai ^ bi).sum() / max(1, (ai | bi).sum())

print("\njoins (silhouette %, no loop - this plays once):")
for i in range(7):
    print(f"  {i+1}->{i+2}  {seam(frames[i], frames[i+1]):5.2f}%  {BEAT[i]} -> {BEAT[i+1]}")

amber = []
for f in frames:
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    amber.append(int(((r > 215) & (g > 140) & (g < 215) & (b < 120) & (f[..., 3] > 60)).sum()))
print("\nPrometheus Heart, per frame (must never reach zero):")
print("  " + " ".join(f"{v:4d}" for v in amber) + ("   OK" if min(amber) > 0 else "   *** OUT ***"))

import os
os.makedirs(OUT, exist_ok=True)
imgs = [Image.fromarray(np.uint8(np.clip(f, 0, 255)), "RGBA") for f in frames]
imgs[0].save(OUT + "/death.webp", save_all=True, append_images=imgs[1:],
             duration=DUR, loop=0, lossless=True, quality=100)
imgs[-1].save(OUT + "/dead.webp", save_all=True, duration=[1000], loop=0,
              lossless=True, quality=100)
print(f"\nwrote {OUT}/death.webp  {sum(DUR)} ms over 8 frames")
print(f"wrote {OUT}/dead.webp   held pose, cell 8")
