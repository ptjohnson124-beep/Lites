r"""Mika's idle -- 16 frames, two 2x4 sheets. The machine is busy; she is not.

A NEW PROBLEM: THE GENERATOR DREW A FLOOR. Every cell has a grey horizontal
line under the figure, rows 509-511, running 268 px wide against boots that
are barely a third of that. Left in, it would key as part of her and seat
the sprite on a visible shelf.

It is removed by its own geometry rather than by a hand-tuned row number:
inside the bottom band of each cell, any row whose ink is more than 1.8x as
wide as the median of the forty rows above it is a drawn line, not a
character, and is cleared. That tests the thing that makes it a floor -- it
is far wider than anything attached to her -- so it survives the figure
moving between frames.

THE TWO TELLS. The record says her real power "stays hidden HERE too", so
the idle hints exactly once and deniably: a specular glint across her
headset band on frame 9, and a few pixels of lift at one corner of her mouth
on 10-11. Her eyes do not change, and the drone does not react.

TIMING. The grin is held at 260 ms per frame, NOT rushed. "You could miss
it" is a property of its SIZE, not its duration -- make it both tiny and
brief and nobody ever sees it at all. The glint is the opposite: 110 ms, the
shortest frame in the clip, because a specular flash that lingers stops
reading as a flash.
"""
from PIL import Image
import numpy as np
from scipy import ndimage

REF = "/home/user/Lites/sprites/mika/ref/"
NAME = "mika_idle"
SHEETS = ["idle_sheet_1", "idle_sheet_2"]
DUR = [240, 220, 230, 250, 280, 250, 220, 240, 110, 260, 260, 240, 220, 230, 230, 240]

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

def strip_floor(r):
    """Remove the drawn ground line and drop shadow.

    Three earlier attempts failed and each failure says something about the
    artefact. Clearing rows by width left antialiased remnants. Measuring
    the boots' span from a fixed band above the bottom measured the wrong
    thing, because the line sits below the boots. Dropping it as a
    disconnected component failed because the line runs edge to edge THROUGH
    her boots, so it is one component with the whole figure.

    What actually distinguishes it is VERTICAL SUPPORT. Her soles have boot
    above them; a drawn floor has nothing above it but white. So within the
    bottom band, any horizontal run of ink longer than 25 px with no ink
    six rows above it is floor, and goes. Pixels outside the boots' span
    are cleared outright, which takes the line's wings and the drop shadow.
    """
    ink = r[..., 3] > 40
    ys = np.nonzero(ink.any(axis=1))[0]
    if not len(ys): return 0
    bot = ys.max()
    ref = ink[max(0, bot-50):max(1, bot-25)]
    bx = np.nonzero(ref.any(axis=0))[0]
    if not len(bx): return 0
    x0, x1 = max(0, bx.min()-2), bx.max()+2
    before = int(ink.sum())
    lo = max(6, bot-20)
    r[lo:bot+1, :x0] = 0.0
    r[lo:bot+1, x1+1:] = 0.0
    for y in range(lo, bot+1):
        row = r[y, :, 3] > 40
        if not row.any(): continue
        above = (r[y-6, :, 3] > 40)
        idx = np.nonzero(row)[0]
        runs = np.split(idx, np.where(np.diff(idx) != 1)[0]+1)
        for run in runs:
            if len(run) > 25 and not above[run].any():
                r[y, run] = 0.0
    return before - int((r[..., 3] > 40).sum())

cells = []
for name in SHEETS:
    A = np.asarray(Image.open(REF+name+".png").convert("RGB")).astype(np.float32)
    H, W, _ = A.shape; ch, cw = H//2, W//4
    for r in range(2):
        for c in range(4):
            cells.append(hybrid_key(A[r*ch:(r+1)*ch, c*cw:(c+1)*cw]))
print("floor px cleared per frame:", [strip_floor(c) for c in cells])

figs = []
for rgba in cells:
    ink = rgba[..., 3] > 40
    lum = rgba[..., :3].mean(axis=2)
    dark = ink & (lum < 90)
    lab, n = ndimage.label(dark)
    if n:
        sz = ndimage.sum(dark, lab, range(1, n+1))
        big = [j+1 for j in range(n) if sz[j] > 800]
        if big: dark = np.isin(lab, big)
    dy, dx = np.nonzero(dark)
    feet = int(dy.max())
    by, bx = np.nonzero(dark[feet-16:feet+1])
    figs.append(dict(rgba=rgba, feet=feet, cx=bx.mean()))

ft = np.array([f["feet"] for f in figs], float)
cx = np.array([f["cx"] for f in figs], float)
print(f"foot line {ft.min():.0f}-{ft.max():.0f} ({ft.max()-ft.min():.0f}px)   "
      f"boot x {cx.min():.1f}-{cx.max():.1f} ({cx.max()-cx.min():.1f}px)  -> both corrected")

CH0, CW0 = cells[0].shape[0], cells[0].shape[1]
PADX, PADY = 90, 40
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
ims[0].save(f"sprites/mika/{NAME}.webp", save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True)
gi = [im.convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save(f"sprites/mika/{NAME}.gif", save_all=True, append_images=gi[1:],
           duration=DUR, loop=0, disposal=2, optimize=False)
raw = open(f"sprites/mika/{NAME}.webp", "rb").read()
w = Image.open(f"sprites/mika/{NAME}.webp"); tot = 0
for k in range(w.n_frames): w.seek(k); w.load(); tot += w.info.get("duration", 0)
print(f"webp {w.n_frames} frames, {tot} ms total (DUR sums to {sum(DUR)}), "
      f"ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")
print(f"  glint frame 9 at {DUR[8]} ms (shortest); grin frames 10-11 held {DUR[9]+DUR[10]} ms")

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
