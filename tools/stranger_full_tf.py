"""Mr. Stranger's FULL TRANSFORMATION -- semi form to Ascendant.
Role `cyberpsychosis`; AFTER hands it to `unchained`.

EIGHT FRAMES, NOT SIXTEEN, and that is what was drawn rather than a
compromise forced on it. The sheet completes the whole arc on its own: it
starts on the semi form and frame 8 is the Ascendant. Asking for a second
sheet of frames 9-16 would mean continuing past the final shape.

   1  the semi form standing, crescent intact
   2  the crescent whitens, head starting back
   3  THE SNAP -- the crescent breaks into two horns, mouth open
   4  arms flung wide, horns tumbling clear, the wing opening
   5  off the ground, the wing sweeping forward
   6  wrapping, the shroud coming round him
   7  nearly closed, the almond taking shape
   8  the ASCENDANT

ANCHOR. The white-hair head blob cannot be used here -- the pale voids
punched through the wing membrane match it on both brightness and
saturation, so head tracking jumped 180 px between frames. The ink BOTTOM is
stable to 7 px across all eight (435-442) because the wing's lower points
come down to about where his boots were, so that is the anchor. Horizontal
is left cell-aligned for the same reason as the semi transformation: the
22 px of drift is the wing growing asymmetrically and then closing
symmetrically, which is the content.

The hybrid flood-fill key from the semi transformation is reused -- frames
2 and 3 put bright gold-white light at the throat, and a plain white-key
would hand it back at partial alpha.

Usage: stranger_full_tf.py
"""
from PIL import Image
import numpy as np
from scipy import ndimage

REF = "/home/user/Lites/sprites/stranger/ref/"
NAME = "stranger_cyberpsychosis"
DUR = [380, 220, 110, 160, 240, 260, 300, 800]
# 380 to stand in it, 110 on the snap -- the fastest frame -- and then it
# SLOWS as the shroud closes. A transformation that accelerated to the end
# would read as him doing it. This one is being done to him, so the closing
# is heavy and inevitable rather than quick.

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

A = np.asarray(Image.open(REF+"full_tf_sheet.png").convert("RGB")).astype(np.float32)
H, W, _ = A.shape; ch, cw = H//2, W//4
cells = [hybrid_key(A[r*ch:(r+1)*ch, c*cw:(c+1)*cw]) for r in range(2) for c in range(4)]

bot = []
for r in cells:
    ys, _ = np.nonzero(r[..., 3] > 40)
    bot.append(int(ys.max()))
TGT = int(np.median(bot))
print("ink bottom", min(bot), "-", max(bot), f"({max(bot)-min(bot)}px) -> all seated on {TGT}")

PADY = 44
CH2 = ch + PADY
canvas = np.zeros((8, CH2, cw, 4), np.float32)
for i, r in enumerate(cells):
    dy = TGT - bot[i] + PADY//2
    sy0 = max(0, -dy); dy0 = max(0, dy)
    hh = min(r.shape[0]-sy0, CH2-dy0)
    canvas[i, dy0:dy0+hh, :] = r[sy0:sy0+hh, :]

al = canvas[..., 3] > 40
ys, xs = np.nonzero(al.any(axis=0))
PT, PB, PS = 22, 12, 14
crop = canvas[:, max(0, ys.min()-PT):min(CH2, ys.max()+PB+1),
                 max(0, xs.min()-PS):min(cw, xs.max()+PS+1)]
print("crop %dx%d" % (crop.shape[2], crop.shape[1]))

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
ims = [Image.fromarray(locked[i], "RGBA") for i in range(8)]
ims[0].save(f"sprites/stranger/{NAME}.webp", save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True)
gi = [im.convert("RGB").quantize(colors=144, method=Image.Quantize.MEDIANCUT) for im in ims]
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
sil, inter = zip(*[step(locked[i], locked[i+1]) for i in range(7)])
print(f"SILHOUETTE median {np.median(sil):.1f}  max {max(sil):.1f}   "
      f"INTERIOR median {np.median(inter):.1f}")
print("  per step: " + " ".join(f"{v:.0f}" for v in sil))
