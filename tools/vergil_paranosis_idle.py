"""Storm Paranosis Vergil -- the idle. 16 frames, two 2x4 sheets.

A loop of futility, which is what the condition is: the file says Viral
Paranosis clears only on incapacitation. He surfaces, he is briefly a
person, he is taken, he fights, he fails, he goes slack, and the same wires
crawl back to where they started.

  1-4    limp, wires slipping loose, tension gathering
  5-6    HIS EYE APPEARS under the hair -- the only moment anyone is home
  7      it tears into glitch bands and is gone
  8      he gets a hand on a cable
  9-10   THE PULL, the one time his body is tense
  11-12  the grip slips, he drops back
  13-16  limp, the wires settling into frame 1's arrangement

REGISTRATION: NONE, and that is correct rather than lazy. He hangs from
cables anchored above the frame, so the fixed point of the whole clip is
where those cables enter the top edge -- and the generator held it:

    cable bundle x   226.1-229.7   = 3.7 px
    ink top          0-1           = 1 px
    head x           239.0-253.1   = 14.2 px   <- his head lolling and lifting

The cells are already registered to better than four pixels. Correcting
anything here would be fighting noise, and correcting on the head would
cancel the 14 px of lolling that is the performance.

The hybrid flood-fill key is reused from Mr. Stranger's transformations:
the cyan beam and the purple glitch bands run bright, and a plain white-key
hands bright pixels back at partial alpha.
"""
from PIL import Image
import numpy as np
from scipy import ndimage

REF = "/home/user/Lites/sprites/vergil/ref/"
NAME = "vergil_paranosis_idle"
SHEETS = ["para_idle_sheet_1", "para_idle_sheet_2"]

# The eye is the clip. Frames 5 and 6 together hold 600 ms -- a fifth of the
# whole loop on the two frames where a person is visible -- and then frame 7
# takes it away in 120 ms. Slow to arrive, fast to lose. The pull that
# follows is the quickest run in the clip because it is panic, and it is
# over before it achieves anything.
DUR = [200, 200, 180, 160, 320, 280, 120, 160, 110, 130, 90, 150, 220, 240, 240, 220]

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
canvas = np.stack(cells)          # no shifting: already registered

al = canvas[..., 3] > 40
ys, xs = np.nonzero(al.any(axis=0))
PT, PB, PS = 4, 14, 14            # the cables are MEANT to run off the top edge
y0, y1 = max(0, ys.min()-PT), min(canvas.shape[1], ys.max()+PB+1)
x0, x1 = max(0, xs.min()-PS), min(canvas.shape[2], xs.max()+PS+1)
crop = canvas[:, y0:y1, x0:x1]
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
ims = [Image.fromarray(locked[i], "RGBA") for i in range(16)]
ims[0].save(f"sprites/vergil/{NAME}.webp", save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True)
gi = [im.convert("RGB").quantize(colors=144, method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save(f"sprites/vergil/{NAME}.gif", save_all=True, append_images=gi[1:],
           duration=DUR, loop=0, disposal=2, optimize=False)
raw = open(f"sprites/vergil/{NAME}.webp", "rb").read()
w = Image.open(f"sprites/vergil/{NAME}.webp"); tot = 0
for k in range(w.n_frames): w.seek(k); w.load(); tot += w.info.get("duration", 0)
print(f"webp {w.n_frames} frames, {tot} ms total (DUR sums to {sum(DUR)}), "
      f"ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")
print(f"  the eye: frames 5-6 hold {DUR[4]+DUR[5]} ms ({(DUR[4]+DUR[5])/sum(DUR)*100:.0f}% of the loop), "
      f"taken away in {DUR[6]} ms")

def step(a, b):
    aa, ab = a[..., 3]/255., b[..., 3]/255.
    mx = np.maximum(aa, ab); mn = np.minimum(aa, ab); den = mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[..., :3].astype(float)-b[..., :3]).mean(axis=2)*mn*mx).sum()/den)
sil, inter = zip(*[step(locked[i], locked[(i+1) % 16]) for i in range(16)])
sil = np.array(sil)
print(f"SILHOUETTE median {np.median(sil):.1f}  max {sil.max():.1f}  CoV {sil.std()/sil.mean():.2f}")
print(f"  sheet join 8->9 {sil[7]:.1f}   loop join 16->1 {sil[15]:.1f}")
f0 = Image.fromarray(locked[0], "RGBA")
bg = Image.new("RGBA", f0.size, (255, 255, 255, 255))
flat = Image.alpha_composite(bg, f0).convert("RGB")
t = flat.resize((int(flat.width*90/flat.height), 90), Image.LANCZOS)
g = np.asarray(t).astype(float).mean(axis=2)
print(f"  edge density @90px: {(np.abs(np.diff(g,axis=0)).mean()+np.abs(np.diff(g,axis=1)).mean())/2:.2f}")
