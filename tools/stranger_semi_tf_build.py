"""Mr. Stranger's SEMI TRANSFORMATION -- 16 frames, two 2x4 sheets.

Role `ritualized`: plays once, holds the last frame, and AFTER hands off to
`crowned`. Frame 16 is therefore drawn to match the accepted semi sprite.

TWO THINGS HERE ARE NEW TO THE PIPELINE.

1. THE KEY. Every previous clip was keyed by distance from white, which is
   exact as long as nothing in the art IS white. This clip detonates: frames
   7 to 10 are white light on white paper. A white-key reads that light as
   background and hands back a figure at partial alpha, so the explosion
   composites grey and soft -- measured side by side on black, the brightest
   part of frame 8 lost most of its punch.

   So the background is found by FLOOD FILL instead: near-white pixels that
   are CONNECTED TO THE CELL BORDER are background, and near-white pixels
   enclosed by the figure are light. That alone gives hard aliased edges, so
   the two are combined -- the flood interior, eroded by two pixels, is
   forced to full opacity and keeps its raw colour, and the white-key
   supplies the soft boundary everywhere else. Bright light at full
   strength, antialiased silhouette.

2. THE ANCHOR, and what is deliberately NOT anchored. He starts standing,
   drops to one knee at frame 5, reaches out at 9, and rises again at 13,
   while dozens of frame fragments fly outward around him. Four horizontal
   anchors were measured across the clip -- dark-mass centroid, dark bbox
   centre, the white-hair blob and the sword -- and they drift 50, 52, 65
   and 89 px respectively. None is stable, because none of the drift is
   error: he genuinely staggers back and shifts his weight. Correcting it
   would cancel the performance, so X IS NOT CORRECTED AT ALL. The cells are
   a regular grid and the generator kept him composed inside them, so
   cell-aligned placement is the generator's own staging, preserved.

   VERTICALLY the ground must not move, and there the drift IS error: the
   two sheets disagree. Sheet 1's kneeling frames rest their coat hem at
   row 459 and sheet 2's sit 28 px higher, while both sheets' STANDING
   frames agree to within 4 px -- so sheet 2's kneel was simply drawn
   smaller. Each frame is therefore seated on its own floor, measured as
   the lowest row of the LARGE DARK MASSES only (components over 1500 px
   with luminance under 140). That ignores both the debris, which is small,
   and the detonation glow, which is bright -- at frame 8 the light leaves
   almost no dark pixels at all, which is why the stricter boot-only
   threshold had to be abandoned.

Nothing is normalised and nothing is amplified. This is a one-shot and the
drawn motion is the content, as with Angi's transformation.

Usage: stranger_semi_tf_build.py
"""
from PIL import Image
import numpy as np
from scipy import ndimage

REF = "/home/user/Lites/sprites/stranger/ref/"
OUT = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/stranger"
SHEETS = ["semi_tf_sheet_1", "semi_tf_sheet_2"]

def hybrid_key(rgb, thr=246, erode=2):
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    wa = np.maximum(np.clip((251.0-mn)/8.0, 0, 1), np.clip((mx-mn-4.0)/6.0, 0, 1))
    near = mn > thr
    lab, n = ndimage.label(near)
    border = set(lab[0].tolist()) | set(lab[-1].tolist()) | \
             set(lab[:, 0].tolist()) | set(lab[:, -1].tolist())
    border.discard(0)
    bg = np.isin(lab, list(border)) if border else np.zeros_like(near)
    core = ndimage.binary_erosion(~bg, np.ones((3, 3)), iterations=erode)
    out = np.zeros(rgb.shape[:2]+(4,), np.float32)
    safe = np.maximum(wa, 1e-3)[..., None]
    soft = np.clip((rgb - 255.0*(1.0-wa[..., None]))/safe, 0, 255)
    out[..., :3] = np.where(core[..., None], rgb, soft)
    out[..., 3] = np.where(core, 255.0, wa*255.0)
    return out

cells = []
for name in SHEETS:
    A = np.asarray(Image.open(REF+name+".png").convert("RGB")).astype(np.float32)
    H, W, _ = A.shape; ch, cw = H//2, W//4
    for r in range(2):
        for c in range(4):
            cells.append(hybrid_key(A[r*ch:(r+1)*ch, c*cw:(c+1)*cw]))

figs = []
for rgba in cells:
    ink = rgba[..., 3] > 40
    lum = rgba[..., :3].mean(axis=2)
    m = ink & (lum < 140)
    lab, n = ndimage.label(m)
    if n:
        sz = ndimage.sum(m, lab, range(1, n+1))
        big = [j+1 for j in range(n) if sz[j] > 1500]
        if big: m = np.isin(lab, big)
        else:   m = ink
    else:
        m = ink
    ys, xs = np.nonzero(m)
    ay, ax = np.nonzero(ink)
    figs.append(dict(rgba=rgba, floor=int(ys.max()), dark=int(m.sum()),
                     debris=int(ink.sum()), allw=ax.max()-ax.min()+1))

fl = np.array([f["floor"] for f in figs], float)
TGT = float(np.median(fl))
print(f"{'f':>3}{'floor':>8}{'shift':>8}{'dark px':>10}{'full width':>12}")
for i, f in enumerate(figs):
    print(f"{i+1:>3}{f['floor']:>8}{TGT-f['floor']:>8.0f}{f['dark']:>10}{f['allw']:>12}")
print(f"\nfloor {fl.min():.0f}-{fl.max():.0f} ({fl.max()-fl.min():.0f}px) -> all seated on {TGT:.0f}")
print("horizontal: left uncorrected on purpose (see the header)")

CH0, CW0 = cells[0].shape[0], cells[0].shape[1]
PADY = 40
CW, CH = CW0, CH0 + PADY
canvas = np.zeros((16, CH, CW, 4), np.float32)
for i, f in enumerate(figs):
    dy = int(round(TGT - f["floor"])) + PADY//2
    src = f["rgba"]
    sy0 = max(0, -dy); dy0 = max(0, dy)
    hh = min(src.shape[0]-sy0, CH-dy0)
    canvas[i, dy0:dy0+hh, :] = src[sy0:sy0+hh, :]
np.save(f"{OUT}/reg_semi_tf.npy", canvas)

def step(a, b):
    aa, ab = a[..., 3]/255., b[..., 3]/255.
    mx = np.maximum(aa, ab); mn = np.minimum(aa, ab); den = mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[..., :3]-b[..., :3]).mean(axis=2)*mn*mx).sum()/den)
sil, inter = zip(*[step(canvas[i], canvas[i+1]) for i in range(15)])
sil = np.array(sil); inter = np.array(inter)
print(f"\nSILHOUETTE median {np.median(sil):.1f}  max {sil.max():.1f}")
print(f"INTERIOR   median {np.median(inter):.1f}  max {inter.max():.1f}")
print("  per step: " + " ".join(f"{v:.0f}" for v in sil))
print(f"  sheet join 8->9 {sil[7]:.1f}")
