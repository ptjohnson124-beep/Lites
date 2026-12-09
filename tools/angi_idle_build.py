"""Angi idle — 16 frames, two 2x4 sheets.

She FLOATS, so Maverick's boot-centroid registration is wrong here: anchoring
on the feet would cancel the very motion the animation is made of. The fixed
reference is the ground shadow, which the generator drew in a consistent spot
in every cell.

The generated float was also faulty: sheet 1 rose 34 px, sheet 2 fell only 10,
and frame 9 started 20 px below where frame 8 ended -- a visible pop at the
sheet join. The artwork is right and only the vertical placement is wrong, so
the curve is imposed here instead of being re-requested. Heights are matched
at both joins (7->7 at 8->9, 0->0 at 16->1) so neither join moves.

The shadow also shrinks and fades as she rises, which is what a real contact
shadow does and which the generator drew at a constant size.
"""
from PIL import Image
import numpy as np
import sys

REF = "/home/user/Lites/sprites/angi/ref/"
OUT = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/angi"

# which clip: "idle" (half-ritualized) or "ritual_idle" (the Cantor)
TAG = sys.argv[1] if len(sys.argv) > 1 else "idle"
if TAG == "transform":
    # a one-shot, not a loop. No float curve is imposed: whatever vertical
    # motion the frames were drawn with is the animation, and the clip has to
    # land exactly on the ritualized base at frame 16.
    HEIGHTS = None
    LIFT = 0.0
    SHEETS = ["transform_sheet_1", "transform_sheet_2"]
elif TAG == "ritual_idle":
    # she is finished and heavy: a 12 px drift, not a 34 px float
    HEIGHTS = [0,1,1,2,2,3,3,3, 3,3,3,2,2,1,1,0]
    LIFT = 12.0
    SHEETS = ["ritual_idle_sheet_1", "ritual_idle_sheet_2"]
else:
    HEIGHTS = [0,1,2,4,5,6,7,7, 7,7,6,5,4,2,1,0]
    LIFT = 34.0
    SHEETS = ["idle_sheet_1", "idle_sheet_2"]
HMAX = float(max(HEIGHTS)) if HEIGHTS else 1.0

def key(rgb):
    """white -> alpha, preserving antialiased edges"""
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    a = np.maximum(np.clip((251.0-mn)/8.0, 0, 1), np.clip((mx-mn-4.0)/6.0, 0, 1))
    out = np.zeros(rgb.shape[:2]+(4,), np.float32)
    safe = np.maximum(a, 1e-3)[..., None]
    out[..., :3] = np.clip((rgb - 255.0*(1.0-a[..., None]))/safe, 0, 255)
    out[..., 3] = a*255.0
    return out

cells = []
for si, name in enumerate(SHEETS):
    A = np.asarray(Image.open(REF+name+".png").convert("RGB")).astype(np.float32)
    H, W, _ = A.shape; ch, cw = H//2, W//4
    for r in range(2):
        for c in range(4):
            cells.append(dict(sheet=si, rgba=key(A[r*ch:(r+1)*ch, c*cw:(c+1)*cw])))

# split each cell into FIGURE and SHADOW at the empty band above the shadow
for i, c in enumerate(cells):
    ink = c["rgba"][..., 3] > 40
    present = ink.any(axis=1)
    h = len(present)
    gap_end = None
    run = 0
    for y, v in enumerate(present):
        if not v:
            run += 1
        else:
            if run > 4 and y > h*0.5:
                gap_end = y - run
            run = 0
    if gap_end is None:
        gap_end = int(h*0.95)
    c["split"] = gap_end
    c["fig"] = c["rgba"][:gap_end].copy()
    c["shadow"] = c["rgba"][gap_end:].copy()
    fi = c["fig"][..., 3] > 40
    fy, fx = np.nonzero(fi)
    c["feet"] = fy.max(); c["cx"] = fx.mean()
    c["top"] = fy.min()
    si_ = c["shadow"][..., 3] > 40
    sy, sx = np.nonzero(si_)
    c["sh_cx"] = sx.mean(); c["sh_top"] = gap_end + sy.min()
    c["sh_h"] = sy.max()-sy.min()+1; c["sh_w"] = sx.max()-sx.min()+1

print("as generated — feet row per frame (lower = higher off the ground):")
print("  sheet1 " + " ".join(f"{c['feet']:4d}" for c in cells[:8]))
print("  sheet2 " + " ".join(f"{c['feet']:4d}" for c in cells[8:]))
print(f"  sheet join 8->9 jump: {abs(cells[7]['feet']-cells[8]['feet'])} px")
print(f"  loop join 16->1 jump: {abs(cells[15]['feet']-cells[0]['feet'])} px")
print(f"  sheet1 travel {max(c['feet'] for c in cells[:8])-min(c['feet'] for c in cells[:8])} px, "
      f"sheet2 travel {max(c['feet'] for c in cells[8:])-min(c['feet'] for c in cells[8:])} px")

CW, CH = 900, 620
GROUND = 560                      # where the shadow sits, fixed
TX = CW//2
canvas = np.zeros((16, CH, CW, 4), np.float32)

def paste(dst, src, dx, dy):
    h, w, _ = src.shape
    sx0, sy0 = max(0, -dx), max(0, -dy)
    dx0, dy0 = max(0, dx), max(0, dy)
    ww = min(w-sx0, dst.shape[1]-dx0); hh = min(h-sy0, dst.shape[0]-dy0)
    if ww <= 0 or hh <= 0: return
    a = src[sy0:sy0+hh, sx0:sx0+ww, 3:4]/255.0
    dst[dy0:dy0+hh, dx0:dx0+ww, :3] = dst[dy0:dy0+hh, dx0:dx0+ww, :3]*(1-a) + src[sy0:sy0+hh, sx0:sx0+ww, :3]*a
    dst[dy0:dy0+hh, dx0:dx0+ww, 3:4] = np.maximum(dst[dy0:dy0+hh, dx0:dx0+ww, 3:4], src[sy0:sy0+hh, sx0:sx0+ww, 3:4])

# for the one-shot, keep each frame's own drawn clearance above its shadow
if HEIGHTS is None:
    base = cells[0]["feet"] - cells[0]["sh_top"]
    DRAWN = [base - (c["feet"] - c["sh_top"]) for c in cells]

for i, c in enumerate(cells):
    lift = (DRAWN[i] if HEIGHTS is None else HEIGHTS[i]/HMAX*LIFT)
    # shadow first: shrinks and fades as she rises
    hf = 0.0 if HEIGHTS is None else HEIGHTS[i]/HMAX
    k = 1.0 - 0.28*hf
    sh = Image.fromarray(c["shadow"].astype(np.uint8), "RGBA")
    nw, nh = max(1, int(sh.width*k)), max(1, int(sh.height*k))
    sh = sh.resize((nw, nh), Image.LANCZOS)
    sa = np.asarray(sh).astype(np.float32).copy()
    sa[..., 3] *= (1.0 - 0.30*hf)
    si_ = sa[..., 3] > 20
    sy, sx = np.nonzero(si_)
    paste(canvas[i], sa, int(round(TX - sx.mean())), int(round(GROUND - sy.mean())))
    # figure: feet sit a fixed clearance above the ground, plus the lift
    paste(canvas[i], c["fig"],
          int(round(TX - c["cx"])),
          int(round(GROUND - 26 - lift - c["feet"])))

np.save(f"{OUT}/reg_{TAG}.npy", canvas)

def step(a, b):
    aa, ab = a[..., 3]/255., b[..., 3]/255.
    mx = np.maximum(aa, ab); mn = np.minimum(aa, ab); den = mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[..., :3]-b[..., :3]).mean(axis=2)*mn*mx).sum()/den)

pairs = range(15) if TAG == "transform" else range(16)
sil, inter = zip(*[step(canvas[i], canvas[(i+1) % 16]) for i in pairs])
sil = np.array(sil); inter = np.array(inter)
print(f"\nSILHOUETTE median {np.median(sil):.1f}  max {sil.max():.1f}  CoV {sil.std()/sil.mean():.2f}")
print(f"   (cast band 25-45, ceiling 70, CoV under 0.35)")
print(f"INTERIOR   median {np.median(inter):.1f}  max {inter.max():.1f}")
print(f"\n  sheet join  8->9  {sil[7]:.1f}")
if TAG != "transform":
    print(f"  loop join  16->1  {sil[15]:.1f}")
for i in pairs:
    tag = "  <- sheet join" if i == 7 else ("  <- loop join" if i == 15 else "")
    print(f"  {i+1:2d}->{(i+1)%16+1:2d}  {sil[i]:5.1f}  {'#'*int(sil[i]/1.5)}{tag}")
