"""Export Mr. Stranger's SEMI TRANSFORMATION. Role `ritualized`.

The timing is a bomb going off, so it is shaped like one: a long quiet
beat, a hard accelerating run into the blast, the blast itself on the
shortest frame in the project, and then a held peak.

  1      280   standing. A beat of nothing, so the fall has something to fall from.
  2-4    220/160/130   the collar cracks and his knee goes. Accelerating.
  5-7    110/100/90    down on one knee, the light climbing out of him
  8       70   THE DETONATION. The shortest frame in the whole project.
               A blast you can read is not a blast.
  9      320   THE PEAK. Blinding white, held four and a half times as long
               as the frame that caused it. This is the top of the clip.
  10-12  150   the pieces stop, turn, and swing back toward his spine
  13-15  160/180/220   the wing locks together and he stands up, decelerating
  16     600   the new shape, holding, ready to hand off to `crowned`

Snap-then-hold again, as in his idle's collar clamp -- the same man, the
same mechanism, two orders of magnitude apart.
"""
from PIL import Image
import numpy as np

DUR = [280, 220, 160, 130, 110, 100, 90, 70, 320, 150, 150, 150, 160, 180, 220, 600]
NAME = "stranger_ritualized"
SP = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/stranger"

c = np.load(f"{SP}/reg_semi_tf.npy")
al = c[..., 3] > 40
ys, xs = np.nonzero(al.any(axis=0))
PT, PB, PS = 20, 14, 16
y0, y1 = max(0, ys.min()-PT), min(c.shape[1], ys.max()+PB+1)
x0, x1 = max(0, xs.min()-PS), min(c.shape[2], xs.max()+PS+1)
crop = c[:, y0:y1, x0:x1]
print("crop %dx%d" % (crop.shape[2], crop.shape[1]))

def build_palette(frames, n=160):
    """160 rather than the usual 128: the blast needs a long white-to-grey
       ramp and the gold armature needs its own, and at 128 the two fight."""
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
gi = [im.convert("RGB").quantize(colors=160, method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save(f"sprites/stranger/{NAME}.gif", save_all=True, append_images=gi[1:],
           duration=DUR, loop=0, disposal=2, optimize=False)
raw = open(f"sprites/stranger/{NAME}.webp", "rb").read()
w = Image.open(f"sprites/stranger/{NAME}.webp"); tot = 0
for k in range(w.n_frames): w.seek(k); w.load(); tot += w.info.get("duration", 0)
print(f"webp {w.n_frames} frames, {tot} ms total (DUR sums to {sum(DUR)}), "
      f"ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")
print(f"  blast {DUR[7]} ms -> peak held {DUR[8]} ms ({DUR[8]/DUR[7]:.1f}x)")
# how bright does the blast actually get, at play size
for idx in (0, 7, 8, 15):
    f0 = Image.fromarray(locked[idx], "RGBA")
    bg = Image.new("RGBA", f0.size, (255, 255, 255, 255))
    flat = Image.alpha_composite(bg, f0).convert("RGB")
    t = flat.resize((int(flat.width*90/flat.height), 90), Image.LANCZOS)
    g = np.asarray(t).astype(float).mean(axis=2)
    m = np.asarray(Image.fromarray(locked[idx][..., 3]).resize(t.size)) > 40
    print(f"  frame {idx+1:2d}: mean luminance over the figure {g[m].mean():5.1f}")
