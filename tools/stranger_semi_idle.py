"""Mr. Stranger's SEMI IDLE -- 16 frames, two 2x4 sheets. Role `crowned`.

This is NOT his normal idle. That one is a man holding still with nothing
happening and one event in it. This one is a man BURNING: `semiRitualized`
costs him +7 Ritual Pressure and -2 PMF every round, and the clip has to
look expensive.

THE SHEETS CAME BACK CLEANER THAN ANY OTHER IN THE PROJECT:

    foot line     491-492   = 1 px
    boot-band x   171-177   = 6 px
    figure height 482-492   = 10 px  (2.0%)
    figure WIDTH  229-317   = 88 px  (34%)  <- the wing, which is the animation
    gold pixels   11-89                     <- the crescent, peaking at frame 7

That last column is the motion table verifying itself. The prompt asked for
the collar to build to a hard PULSE on frame 7, and the gold area peaks at
frame 7 with 89 px against a resting 11-30. The wing opens across frames
1-7 and folds back across 8-16, exactly as written.

So registration is trivial: boot band, bottom-centre, correcting one pixel
vertically and six horizontally. Nothing normalised, nothing amplified --
the 2% height variation is the tremor the prompt asked for and is left
alone.

The hybrid flood-fill key is reused for the crescent pulse and the lit
chest cross, which run bright enough that a plain white-key would hand them
back at partial alpha.
"""
from PIL import Image
import numpy as np
from scipy import ndimage

REF = "/home/user/Lites/sprites/stranger/ref/"
NAME = "stranger_crowned"
SHEETS = ["semi_idle_sheet_1", "semi_idle_sheet_2"]

# Faster than his normal idle's 220 ms base, because this state is active in
# a way standing still is not -- but the PULSE on frame 7 is held at 320 and
# the frame after it at 260, so the one moment the collar flares is also the
# one moment the clip stops. Same snap-and-hold grammar as his other two
# clips, scaled to an idle.
DUR = [210, 200, 190, 180, 180, 190, 320, 260, 220, 210, 200, 200, 200, 210, 220, 220]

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
        big = [j+1 for j in range(n) if sz[j] > 1200]
        if big: dark = np.isin(lab, big)
    dy, dx = np.nonzero(dark)
    feet = int(dy.max())
    by, bx = np.nonzero(dark[feet-20:feet+1])
    figs.append(dict(rgba=rgba, feet=feet, cx=bx.mean()))

ft = np.array([f["feet"] for f in figs], float)
cx = np.array([f["cx"] for f in figs], float)
print(f"foot line {ft.min():.0f}-{ft.max():.0f} ({ft.max()-ft.min():.0f}px)   "
      f"boot x {cx.min():.1f}-{cx.max():.1f} ({cx.max()-cx.min():.1f}px)  -> both corrected")

CH0, CW0 = cells[0].shape[0], cells[0].shape[1]
PADX, PADY = 60, 40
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
PT, PB, PS = 26, 10, 12
crop = canvas[:, max(0, ys.min()-PT):min(CH, ys.max()+PB+1),
                 max(0, xs.min()-PS):min(CW, xs.max()+PS+1)]
print("crop %dx%d   top gap %.1f%%" % (crop.shape[2], crop.shape[1], PT/crop.shape[1]*100))

def build_palette(frames, n=128):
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
ims[0].save(f"sprites/stranger/{NAME}.webp", save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True)
gi = [im.convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save(f"sprites/stranger/{NAME}.gif", save_all=True, append_images=gi[1:],
           duration=DUR, loop=0, disposal=2, optimize=False)
raw = open(f"sprites/stranger/{NAME}.webp", "rb").read()
w = Image.open(f"sprites/stranger/{NAME}.webp"); tot = 0
for k in range(w.n_frames): w.seek(k); w.load(); tot += w.info.get("duration", 0)
print(f"webp {w.n_frames} frames, {tot} ms total (DUR sums to {sum(DUR)}), "
      f"ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")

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
