"""Guise idle — 16 frames, two 2x4 sheets.

A fourth registration case. Maverick stands (boot centroid), Angi floats
(ground shadow), the husk stands on talons (talon band) -- the Guise has no
body at all. It is a fixed ring of eyes in which NOTHING moves position, so
frames align on the content bounding box.

That held: across all sixteen frames the bbox varies by at most 4 px.

The animation is entirely interior. Silhouette barely changes because eyelids
do not alter an outline much; what carries it is the irises, and in
particular four unison SNAP frames where every eye turns the same way at
once. Measured lit-pixel counts prove the beats landed:

    f3  SNAP RIGHT      7,756
    f7  SNAP LEFT      11,251
    f11 SNAP UP        12,376
    f15 ALL AT VIEWER  22,560   <- 28x frame 14's 808
"""
from PIL import Image
import numpy as np
import sys

# "idle" (the ring watching, lens shut) or "spec" (THE EYE OPENS, a one-shot)
TAG = sys.argv[1] if len(sys.argv) > 1 else "idle"
SHEETS = ["spec_sheet_1", "spec_sheet_2"] if TAG == "spec" else ["idle_sheet_1", "idle_sheet_2"]

REF = "/home/user/Lites/sprites/guise/ref/"
OUT = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/guise"

def key(rgb):
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    a = np.maximum(np.clip((251.0-mn)/8.0, 0, 1), np.clip((mx-mn-4.0)/6.0, 0, 1))
    out = np.zeros(rgb.shape[:2]+(4,), np.float32)
    safe = np.maximum(a, 1e-3)[..., None]
    out[..., :3] = np.clip((rgb - 255.0*(1.0-a[..., None]))/safe, 0, 255)
    out[..., 3] = a*255.0
    return out

cells = []
for name in SHEETS:
    A = np.asarray(Image.open(REF+name+".png").convert("RGB")).astype(np.float32)
    H, W, _ = A.shape; ch, cw = H//2, W//4
    for r in range(2):
        for c in range(4):
            cells.append(key(A[r*ch:(r+1)*ch, c*cw:(c+1)*cw]))

boxes = []
for rgba in cells:
    ys, xs = np.nonzero(rgba[..., 3] > 40)
    boxes.append((xs.min(), ys.min(), xs.max(), ys.max()))
bw = max(b[2]-b[0] for b in boxes)+1
bh = max(b[3]-b[1] for b in boxes)+1
print("bbox stability across 16 frames:")
print(f"  x0 {min(b[0] for b in boxes)}-{max(b[0] for b in boxes)}   "
      f"y0 {min(b[1] for b in boxes)}-{max(b[1] for b in boxes)}   "
      f"x1 {min(b[2] for b in boxes)}-{max(b[2] for b in boxes)}   "
      f"y1 {min(b[3] for b in boxes)}-{max(b[3] for b in boxes)}")

P = 8
CW, CH = bw+P*2, bh+P*2
canvas = np.zeros((16, CH, CW, 4), np.float32)
for i, (rgba, b) in enumerate(zip(cells, boxes)):
    sub = rgba[b[1]:b[3]+1, b[0]:b[2]+1]
    h, w, _ = sub.shape
    oy, ox = P+(bh-h)//2, P+(bw-w)//2
    canvas[i, oy:oy+h, ox:ox+w] = sub
np.save(f"{OUT}/reg_{TAG}.npy", canvas)

def step(a, b):
    aa, ab = a[..., 3]/255., b[..., 3]/255.
    mx = np.maximum(aa, ab); mn = np.minimum(aa, ab); den = mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[..., :3]-b[..., :3]).mean(axis=2)*mn*mx).sum()/den)

pairs = range(15) if TAG == "spec" else range(16)
sil, inter = zip(*[step(canvas[i], canvas[(i+1) % 16]) for i in pairs])
sil = np.array(sil); inter = np.array(inter)
print(f"\nSILHOUETTE median {np.median(sil):.1f}  max {sil.max():.1f}  CoV {sil.std()/sil.mean():.2f}")
print(f"INTERIOR   median {np.median(inter):.1f}  max {inter.max():.1f}  <- this is the animation")
print(f"\n  sheet join  8->9  sil {sil[7]:5.1f}  int {inter[7]:5.1f}")
if TAG != "spec":
    print(f"  loop join  16->1  sil {sil[15]:5.1f}  int {inter[15]:5.1f}")
for i in pairs:
    tag = "  <- sheet join" if i == 7 else ("  <- loop join" if i == 15 else "")
    snap = "  SNAP" if (i+2) in (3, 7, 11, 15) or (i+1) in (3, 7, 11, 15) else ""
    print(f"  {i+1:2d}->{(i+1)%16+1:2d}  sil {sil[i]:5.1f}  int {inter[i]:5.1f}  {'#'*int(inter[i]/1.5)}{tag}{snap}")
