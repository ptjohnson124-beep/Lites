"""Export the Guise idle: palette lock, 130 ms.

The fastest clip in the project. Angi holds still at 200/220, the husk
breathes at 190; this one is meant to read as frantic, and 130 ms gives a
2.08 s cycle so the unison snaps go past almost too quickly to catch -- which
is the intent. Nobody should be able to tell how many eyes there are.
"""
from PIL import Image
import numpy as np

import sys
SP = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/guise"

TAG = sys.argv[1] if len(sys.argv) > 1 else "idle"
if TAG == "spec":
    # THE EYE OPENS: a one-shot that builds, then holds on the last frame.
    # The feed hands a one-shot back to the resting clip when it finishes,
    # so the long tail is the beat before it returns to watching.
    DUR = [200,160,140,130,120,120,120,120, 120,120,130,140,160,200,260,400]
    NAME = "guise_eye_opens"; LOOP = 1
else:
    DUR = [130]*16; NAME = "guise_idle"; LOOP = 0
MS = DUR[0]

c = np.load(f"{SP}/reg_{TAG}.npy")
al = c[..., 3] > 40
ys, xs = np.nonzero(al.any(axis=0)); P = 4
y0, y1 = max(0, ys.min()-P), min(c.shape[1], ys.max()+P+1)
x0, x1 = max(0, xs.min()-P), min(c.shape[2], xs.max()+P+1)
crop = c[:, y0:y1, x0:x1]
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
ims[0].save(f"sprites/guise/{NAME}.webp", save_all=True, append_images=ims[1:],
            duration=DUR, loop=LOOP, lossless=True)
gi = [im.convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save(f"sprites/guise/{NAME}.gif", save_all=True, append_images=gi[1:],
           duration=DUR, loop=LOOP, disposal=2, optimize=False)

raw = open(f"sprites/guise/{NAME}.webp", "rb").read()
w = Image.open(f"sprites/guise/{NAME}.webp"); tot = 0
for k in range(w.n_frames):
    w.seek(k); w.load(); tot += w.info.get("duration", 0)
print(f"webp {w.n_frames} frames, {tot} ms total (DUR sums to {sum(DUR)}), ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")

def step(a, b):
    aa, ab = a[..., 3]/255., b[..., 3]/255.; mx = np.maximum(aa, ab)
    return (np.abs(aa-ab)*255*mx).sum()/mx.sum()
rng = range(15) if TAG == "spec" else range(16)
s = np.array([step(locked[i].astype(float), locked[(i+1) % 16].astype(float)) for i in rng])
if TAG == "spec":
    print("final: median %.1f  max %.1f  CoV %.2f  | sheet join %.1f  (one-shot)"
          % (np.median(s), s.max(), s.std()/s.mean(), s[7]))
else:
    print("final: median %.1f  max %.1f  CoV %.2f  | sheet join %.1f  loop join %.1f"
          % (np.median(s), s.max(), s.std()/s.mean(), s[7], s[15]))
