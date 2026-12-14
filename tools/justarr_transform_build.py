"""Justarr's transformation -- 16 frames, two 2x4 sheets.

Uniform -> the star lights through her shirt -> the uniform goes to cyan
wireframe and shatters -> her hair grows into starfield twintails -> the
Starbound regalia assembles piece by piece -> the virus surges (frame 13,
eyes blacked out, mouth open) -> she settles into the peace sign.

Four corrections. Only the last is about the animation; the rest are the
sheet fighting back.

1. CROSS-CELL BLEED. The figures are drawn past their cell boundaries, so
   neighbouring frames leak in -- 1756 px of frame 8's left tail sits inside
   frame 7's cell, and frame 6's antenna crosses up into frame 2. Measured
   raw, that put frame 2's "feet" 18 px below frame 1's and made frame 7
   exactly one cell wide. Two rules clean it: drop any component that touches
   a cell border and is not the figure, and drop any component lying entirely
   below the figure's lowest row. The first catches tails coming in from the
   sides, the second catches fragments of a neighbour's antenna that broke
   off above the border. Her own shatter shards float free INSIDE the cell,
   so both rules leave them alone.

2. HORIZONTAL ANCHOR. The generator slid her 35 px sideways across the
   clip, and nothing structural holds still: the foot band tracks the cyan
   thruster flames once they light at frame 9, and the centroid swings as the
   twintails bloom (width goes 166 -> 358, a 67% change). Her FACE is the
   constant, found by skin colour. It fails on exactly one frame: at frame 13
   her eyes black out and her mouth opens, which breaks the face into pieces
   too small to find. Her bare legs are detectable in all 16 and track the
   face to within 8 px, so frame 13's face is recovered as frame 14's face
   displaced by the difference between the two frames' leg centroids.

3. SCALE. Face-to-feet -- a real body height, measured between two landmarks
   that survive the costume change -- drifts 433 to 453 px, a 4.5% wobble of
   the kind already corrected on her regular idle. Normalised out by uniform
   resize. Frame 13 takes the mean of its neighbours' heights rather than its
   own broken measurement; scale varies smoothly, so interpolating it is
   safe in a way that interpolating a position would not be.

4. LIFT. What is left is seated feet-down on an imposed curve: flat while
   she stands through the shatter, up as the thrusters light, back to the
   ground by frame 16 so the last frame hands off to the transformed idle
   that takes over (ritualized -> crowned). The drawn lift is real -- her
   feet rise about 9 px at frame 9 -- but it arrives with jitter, so the
   curve keeps the intent and drops the noise.

Usage: justarr_transform_build.py
"""
from PIL import Image
import numpy as np
from scipy import ndimage

REF = "/home/user/Lites/sprites/justarr/ref/"
OUT = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/justarr"
SHEETS = ["trans_sheet_1", "trans_sheet_2"]
LIFT = [0, 0, 0, 0, 0, 0, 0, 0, 9, 10, 10, 9, 5, 5, 1, 0]
BROKEN_FACE = 12          # frame 13, zero-indexed

def key(rgb):
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    a = np.maximum(np.clip((251.0-mn)/8.0, 0, 1), np.clip((mx-mn-4.0)/6.0, 0, 1))
    out = np.zeros(rgb.shape[:2]+(4,), np.float32)
    safe = np.maximum(a, 1e-3)[..., None]
    out[..., :3] = np.clip((rgb - 255.0*(1.0-a[..., None]))/safe, 0, 255)
    out[..., 3] = a*255.0
    return out

def clean(r):
    ink = r[..., 3] > 40
    lab, n = ndimage.label(ink)
    if n == 0: return 0
    sizes = ndimage.sum(ink, lab, range(1, n+1))
    main = int(np.argmax(sizes)) + 1
    my, _ = np.nonzero(lab == main); main_bottom = my.max()
    border = set(lab[0].tolist()) | set(lab[-1].tolist()) | \
             set(lab[:, 0].tolist()) | set(lab[:, -1].tolist())
    border.discard(0)
    kill = np.zeros(n+1, bool)
    for c in border:
        c = int(c)
        if c != main: kill[c] = True
    for c in range(1, n+1):
        if c == main or kill[c]: continue
        ys, _ = np.nonzero(lab == c)
        if ys.min() > main_bottom: kill[c] = True
    rm = kill[lab]; r[rm] = 0.0
    return int(rm.sum())

def skin_mask(r):
    rgb = r[..., :3]; ink = r[..., 3] > 40
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    return ink & (R > 205) & (G > 158) & (G < 218) & (B > 142) & (B < 208) \
         & ((R-G) > 22) & ((R-G) < 62) & ((R-B) > 32) & ((R-B) < 76)

def measure(r):
    ink = r[..., 3] > 40
    rgb = r[..., :3]
    jet = ink & (rgb[..., 2] > 150) & (rgb[..., 1] > 150) & (rgb[..., 0] < rgb[..., 2]-40)
    sy, _ = np.nonzero(ink & ~jet); feet = int(sy.max())
    ys, _ = np.nonzero(ink); top = int(ys.min())
    sk = skin_mask(r)
    # face: topmost sizeable skin mass in the upper third
    cut = top + 0.26*(feet-top)
    lab, n = ndimage.label(sk)
    face = None
    for c in range(1, n+1):
        m = lab == c
        if int(m.sum()) < 250: continue
        yy, xx = np.nonzero(m)
        if yy.min() > cut: continue
        if face is None or yy.min() < face[0]:
            face = (yy.min(), xx.mean(), yy.mean())
    # legs: skin below 42% of the body, works on every frame
    legs = sk.copy(); legs[:int(top + 0.42*(feet-top))] = False
    ly, lx = np.nonzero(legs)
    return dict(feet=feet, top=top, face=face, legx=lx.mean(), legy=ly.mean())

cells = []
for name in SHEETS:
    A = np.asarray(Image.open(REF+name+".png").convert("RGB")).astype(np.float32)
    H, W, _ = A.shape; ch, cw = H//2, W//4
    for r in range(2):
        for c in range(4):
            cells.append(key(A[r*ch:(r+1)*ch, c*cw:(c+1)*cw]))
print("bleed removed:", [clean(r) for r in cells])

m = [measure(r) for r in cells]
missing = [i+1 for i, x in enumerate(m) if x["face"] is None]
print("frames with no findable face:", missing)

# recover the broken frame from its neighbour, displaced by the leg centroid
nb = BROKEN_FACE + 1
fx = [x["face"][1] if x["face"] else None for x in m]
fy = [x["face"][2] if x["face"] else None for x in m]
fx[BROKEN_FACE] = fx[nb] + (m[BROKEN_FACE]["legx"] - m[nb]["legx"])
print(f"  frame {BROKEN_FACE+1} face x recovered as {fx[nb]:.1f} + "
      f"({m[BROKEN_FACE]['legx']:.1f}-{m[nb]['legx']:.1f}) = {fx[BROKEN_FACE]:.1f}")

body = [m[i]["feet"] - fy[i] if fy[i] is not None else None for i in range(16)]
body[BROKEN_FACE] = (body[BROKEN_FACE-1] + body[BROKEN_FACE+1]) / 2.0
b = np.array(body, float)
print(f"\nbody height (face->feet) {b.min():.0f}-{b.max():.0f} = "
      f"{(b.max()-b.min())/b.mean()*100:.1f}%  -> normalised")
print("  " + " ".join(f"{int(v):4d}" for v in b))

target = float(np.median(b))
figs = []
for i, r in enumerate(cells):
    k = target/b[i]
    if abs(k-1) > 1e-4:
        im = Image.fromarray(r.astype(np.uint8), "RGBA")
        im = im.resize((max(1, int(round(im.width*k))), max(1, int(round(im.height*k)))), Image.LANCZOS)
        r = np.asarray(im).astype(np.float32)
    mm = measure(r)
    # x comes from the pre-computed face table (which holds the recovered
    # value for frame 13), scaled by the same factor as the image. Measuring
    # it again after the resize would re-run the detector that fails there.
    figs.append(dict(rgba=r, feet=mm["feet"], x=fx[i]*k))

ft = np.array([f["feet"] for f in figs], float)
xs = np.array([f["x"] for f in figs], float)
print(f"anchor x spread {xs.max()-xs.min():.1f}px (removed)   "
      f"foot line {ft.min():.0f}-{ft.max():.0f}")
print("  drawn feet   " + " ".join(f"{int(v):4d}" for v in ft))
print("  imposed lift " + " ".join(f"{v:4d}" for v in LIFT))

CW, CH = 1040, 760
TX, FLOOR = CW//2, CH-56
canvas = np.zeros((16, CH, CW, 4), np.float32)
for i, f in enumerate(figs):
    dx = int(round(TX - f["x"])); dy = int(round(FLOOR - LIFT[i] - f["feet"]))
    src = f["rgba"]; h_, w_, _ = src.shape
    sx0, sy0 = max(0, -dx), max(0, -dy); dx0, dy0 = max(0, dx), max(0, dy)
    ww = min(w_-sx0, CW-dx0); hh = min(h_-sy0, CH-dy0)
    canvas[i, dy0:dy0+hh, dx0:dx0+ww] = src[sy0:sy0+hh, sx0:sx0+ww]
np.save(f"{OUT}/reg_transform.npy", canvas)

def step(a, b_):
    aa, ab = a[..., 3]/255., b_[..., 3]/255.
    mx = np.maximum(aa, ab); mn = np.minimum(aa, ab); den = mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[..., :3]-b_[..., :3]).mean(axis=2)*mn*mx).sum()/den)
sil, inter = zip(*[step(canvas[i], canvas[i+1]) for i in range(15)])
sil = np.array(sil); inter = np.array(inter)
print(f"\nSILHOUETTE median {np.median(sil):.1f}  max {sil.max():.1f}")
print(f"INTERIOR   median {np.median(inter):.1f}  max {inter.max():.1f}")
print("  per step: " + " ".join(f"{v:.0f}" for v in sil))
print(f"  sheet join 8->9 {sil[7]:.1f}")
