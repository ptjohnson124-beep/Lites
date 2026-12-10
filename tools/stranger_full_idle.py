"""Mr. Stranger's ASCENDANT IDLE -- 16 frames, two 2x4 sheets. Role `unchained`.

THE INSTRUCTION THAT MATTERED HELD. The prompt's whole weight was on a
negative: the vast shell breathes, and the man at the top does not move in
any frame, including through the flinch. Cropping all sixteen heads and
laying them side by side shows one face, one set of closed eyes, one fall
of hair, sixteen times. A thing that size breathing around a face that
never reacts is the horror of the state, and it survived.

MEASURED:

    shell WIDTH    201-362   = 161 px   (80% from narrowest to widest)
    shell height   525-536   = 11 px    (2.0%)
    ink top        3-9       = 6 px

The width swing is far past the "about one tenth of its own width" the
prompt asked for, and it is better for it -- at this scale a tenth would
have been invisible and 80% reads as something enormous drawing breath.
Height barely moves, which is right: it breathes sideways, like a lung, not
like a jumping thing.

ANCHOR: the white-hair head blob, not the ink box. The horn tips are the
topmost ink and they shift a few pixels frame to frame, so seating on the
ink top would pass that jitter to the whole shape -- and the one thing this
clip must not do is move his head. Anchoring ON the head guarantees it.
"""
from PIL import Image
import numpy as np
from scipy import ndimage

REF = "/home/user/Lites/sprites/stranger/ref/"
NAME = "stranger_unchained"
SHEETS = ["full_idle_sheet_1", "full_idle_sheet_2"]

# The slowest clip in the project, at 4030 ms. It should feel geological.
# Frame 5 holds at its widest, frame 9 at its narrowest -- and then frame 10
# is 90 ms, the flinch, a twentieth of the loop. Everything either side of
# it is four times slower. That ratio is the whole joke: it moves like a
# continent and then, once, it twitches.
DUR = [280, 260, 250, 240, 320, 260, 260, 280, 300, 90, 180, 260, 260, 250, 260, 280]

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
    rgb = rgba[..., :3]
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    hair = ink & (mn > 170) & ((mx-mn) < 38)
    hair[int(rgba.shape[0]*0.30):] = False          # top third only
    lab, n = ndimage.label(hair)
    sz = ndimage.sum(hair, lab, range(1, n+1))
    j = int(np.argmax(sz)) + 1
    hy, hx = np.nonzero(lab == j)
    ys, xs = np.nonzero(ink)
    figs.append(dict(rgba=rgba, hx=hx.mean(), hy=hy.mean(), hn=int((lab == j).sum()),
                     w=xs.max()-xs.min()+1))

hx = np.array([f["hx"] for f in figs]); hy = np.array([f["hy"] for f in figs])
w = np.array([f["w"] for f in figs], float)
print(f"head blob x {hx.min():.1f}-{hx.max():.1f} ({hx.max()-hx.min():.1f}px)   "
      f"y {hy.min():.1f}-{hy.max():.1f} ({hy.max()-hy.min():.1f}px)   -> anchored on the head")
print(f"shell width {w.min():.0f}-{w.max():.0f} ({(w.max()-w.min())/w.min()*100:.0f}% swing) -> left alone, it is the breath")

CH0, CW0 = cells[0].shape[0], cells[0].shape[1]
PADX, PADY = 70, 30
CW, CH = CW0+PADX, CH0+PADY
TX, TY = CW//2, float(np.median(hy)) + PADY//2
canvas = np.zeros((16, CH, CW, 4), np.float32)
for i, f in enumerate(figs):
    dx = int(round(TX - f["hx"])); dy = int(round(TY - f["hy"]))
    src = f["rgba"]; h_, w_, _ = src.shape
    sx0, sy0 = max(0, -dx), max(0, -dy); dx0, dy0 = max(0, dx), max(0, dy)
    ww = min(w_-sx0, CW-dx0); hh = min(h_-sy0, CH-dy0)
    canvas[i, dy0:dy0+hh, dx0:dx0+ww] = src[sy0:sy0+hh, sx0:sx0+ww]

al = canvas[..., 3] > 40
ys, xs = np.nonzero(al.any(axis=0))
PT, PB, PS = 18, 16, 16
crop = canvas[:, max(0, ys.min()-PT):min(CH, ys.max()+PB+1),
                 max(0, xs.min()-PS):min(CW, xs.max()+PS+1)]
print("crop %dx%d" % (crop.shape[2], crop.shape[1]))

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
wv = Image.open(f"sprites/stranger/{NAME}.webp"); tot = 0
for k in range(wv.n_frames): wv.seek(k); wv.load(); tot += wv.info.get("duration", 0)
print(f"webp {wv.n_frames} frames, {tot} ms total (DUR sums to {sum(DUR)}), "
      f"ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")
print(f"  the flinch: frame 10 at {DUR[9]} ms against a {int(np.median(DUR))} ms median")

def step(a, b):
    aa, ab = a[..., 3]/255., b[..., 3]/255.
    mx = np.maximum(aa, ab); mn = np.minimum(aa, ab); den = mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[..., :3].astype(float)-b[..., :3]).mean(axis=2)*mn*mx).sum()/den)
sil, inter = zip(*[step(locked[i], locked[(i+1) % 16]) for i in range(16)])
sil = np.array(sil)
print(f"SILHOUETTE median {np.median(sil):.1f}  max {sil.max():.1f}  CoV {sil.std()/sil.mean():.2f}")
print(f"  sheet join 8->9 {sil[7]:.1f}   loop join 16->1 {sil[15]:.1f}")
