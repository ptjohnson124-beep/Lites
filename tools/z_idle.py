r"""Z's idle -- 16 frames, two 2x4 sheets. The leg vents; she does not care.

THE MOTION TABLE VERIFIED ITSELF. Measuring the orange-brown billow's pixel
area per frame, with no reference to what was drawn:

    smoke px  7138 6900 7371 7737 8037 8502 9249 9959 | 14726 11413 9721 8513 8387 7883 7823 7930
              \________ the build across sheet 1 ____/   \_ THE VENT _/\____ the decay ____/

It climbs 40% across the first eight frames, nearly doubles on frame 9, and
decays back to its starting value by 16. The white-hot core area peaks on
frame 9 too. The event landed exactly where the table put it.

THE 55 px OF HORIZONTAL "DRIFT" IS NOT DRIFT. Boot-band x reads 221.6,
203.3, 187.1, 168.4 across row one and then 222.4, 204.9, 186.9, 169.5
across row two -- the same descending step of about 17.7 px per column,
repeating. That is not the character moving; it is the sheet's figures
sitting on a pitch narrower than 1448/4, so each successive figure lands
further left inside its nominal cell. Per-frame boot anchoring removes it
completely, which is what the pipeline does anyway.

Vertically the sheet is near-perfect: the foot line varies ONE pixel across
all sixteen frames.
"""
from PIL import Image
import numpy as np
from scipy import ndimage

REF = "/home/user/Lites/sprites/z/ref/"
NAME = "z_idle"
SHEETS = ["idle_sheet_1", "idle_sheet_2"]

# 190 ms base. The vent is 90 ms -- the sharpest frame -- and then the clip
# SLOWS into the aftermath: 220, 240, 220. Frame 11 is the longest in the
# loop, and frame 11 is her blink. The joke needs the hold: the leg
# detonates, and the longest beat in the animation is her shutting her eyes
# for a moment, one beat late.
DUR = [200, 190, 190, 190, 180, 180, 180, 170, 90, 220, 240, 220, 200, 200, 200, 200]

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
    dark = ink & (lum < 80)
    lab, n = ndimage.label(dark)
    if n:
        sz = ndimage.sum(dark, lab, range(1, n+1))
        big = [j+1 for j in range(n) if sz[j] > 1000]
        if big: dark = np.isin(lab, big)
    dy, dx = np.nonzero(dark)
    feet = int(dy.max())
    by, bx = np.nonzero(dark[feet-18:feet+1])
    figs.append(dict(rgba=rgba, feet=feet, cx=bx.mean()))

ft = np.array([f["feet"] for f in figs], float)
cx = np.array([f["cx"] for f in figs], float)
print(f"foot line {ft.min():.0f}-{ft.max():.0f} ({ft.max()-ft.min():.0f}px)   "
      f"boot x {cx.min():.1f}-{cx.max():.1f} ({cx.max()-cx.min():.1f}px, the grid pitch) -> both corrected")

CH0, CW0 = cells[0].shape[0], cells[0].shape[1]
PADX, PADY = 120, 40
CW, CH = CW0+PADX, CH0+PADY
TX, FLOOR = CW//2, int(np.median(ft)) + PADY//2
canvas = np.zeros((16, CH, CW, 4), np.float32)
for i, f in enumerate(figs):
    dx = int(round(TX - f["cx"])); dy = int(round(FLOOR - f["feet"]))
    src = f["rgba"]; h_, w_, _ = src.shape
    sx0, sy0 = max(0, -dx), max(0, -dy); dx0, dy0 = max(0, dx), max(0, dy)
    ww = min(w_-sx0, CW-dx0); hh = min(h_-sy0, CH-dy0)
    canvas[i, dy0:dy0+hh, dx0:dx0+ww] = src[sy0:sy0+hh, sx0:sx0+ww]

al = canvas[..., 3] > 40
ys, xs = np.nonzero(al.any(axis=0))
PT, PB, PS = 26, 10, 14
crop = canvas[:, max(0, ys.min()-PT):min(CH, ys.max()+PB+1),
                 max(0, xs.min()-PS):min(CW, xs.max()+PS+1)]
print("crop %dx%d   top gap %.1f%%" % (crop.shape[2], crop.shape[1], PT/crop.shape[1]*100))

def build_palette(frames, n=144):
    samp = np.concatenate([f[..., :3][f[..., 3] > 8] for f in frames])
    if len(samp) > 3_000_000:
        samp = samp[np.random.default_rng(0).choice(len(samp), 3_000_000, replace=False)]
    mont = Image.fromarray(samp.reshape(-1, 1, 3).astype(np.uint8))
    p = mont.quantize(colors=n, method=Image.Quantize.MEDIANCUT, kmeans=4)
    return np.array(p.getpalette()[:n*3], dtype=int).reshape(n, 3)

pal = build_palette(list(crop))
def snap(f):
    rgb = f[..., :3].reshape(-1, 3)
    d = ((rgb[:, None, :]-pal[None, :, :])**2).sum(axis=2)
    out = np.zeros(f.shape, np.uint8)
    out[..., :3] = pal[d.argmin(axis=1)].reshape(f.shape[0], f.shape[1], 3)
    out[..., 3] = (f[..., 3] > 40)*255
    return out

locked = np.stack([snap(f) for f in crop])
print("colours after lock: %d" % len(set(map(tuple, (locked[..., :3][locked[..., 3] > 0]//16)))))
ims = [Image.fromarray(locked[i], "RGBA") for i in range(16)]
ims[0].save(f"sprites/z/{NAME}.webp", save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True)
gi = [im.convert("RGB").quantize(colors=144, method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save(f"sprites/z/{NAME}.gif", save_all=True, append_images=gi[1:],
           duration=DUR, loop=0, disposal=2, optimize=False)
raw = open(f"sprites/z/{NAME}.webp", "rb").read()
w = Image.open(f"sprites/z/{NAME}.webp"); tot = 0
for k in range(w.n_frames): w.seek(k); w.load(); tot += w.info.get("duration", 0)
print(f"webp {w.n_frames} frames, {tot} ms total (DUR sums to {sum(DUR)}), "
      f"ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")
print(f"  the vent: frame 9 at {DUR[8]} ms; her blink on frame 11 holds {DUR[10]} ms, the longest in the loop")

def step(a, b):
    aa, ab = a[..., 3]/255., b[..., 3]/255.
    mx = np.maximum(aa, ab); mn = np.minimum(aa, ab); den = mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[..., :3].astype(float)-b[..., :3]).mean(axis=2)*mn*mx).sum()/den)
sil, inter = zip(*[step(locked[i], locked[(i+1) % 16]) for i in range(16)])
sil = np.array(sil); inter = np.array(inter)
print(f"SILHOUETTE median {np.median(sil):.1f}  max {sil.max():.1f}  CoV {sil.std()/sil.mean():.2f}")
print(f"INTERIOR   median {np.median(inter):.1f}")
print(f"  sheet join 8->9 {sil[7]:.1f}   loop join 16->1 {sil[15]:.1f}")
f0 = Image.fromarray(locked[0], "RGBA")
bg = Image.new("RGBA", f0.size, (255, 255, 255, 255))
flat = Image.alpha_composite(bg, f0).convert("RGB")
t = flat.resize((int(flat.width*90/flat.height), 90), Image.LANCZOS)
g = np.asarray(t).astype(float).mean(axis=2)
print(f"  edge density @90px: {(np.abs(np.diff(g,axis=0)).mean()+np.abs(np.diff(g,axis=1)).mean())/2:.2f}")
