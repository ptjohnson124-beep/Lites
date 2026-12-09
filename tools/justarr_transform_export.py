"""Export Justarr's transformation: palette lock, one-shot timing.

The timing carries the story, so it is not flat. Three accelerations and
two holds:

  1-2   260/180  she is standing in her uniform and then registers it
  3-4   140/160  the star lights through her shirt, the wireframe climbs
  5-8   90-110   the uniform SHATTERS and the hair blooms -- the fastest
                 run in the clip, because this is the violent part
  9-12  120-130  the thrusters light and the regalia assembles, steadier
  13    420      THE SURGE. Eyes blacked out, mouth open. The longest hold
                 in the clip by a factor of three, because this is the one
                 frame that says the delusion is driving, not her
  14-16 160/150/600  she comes back, settles, and the last frame holds

The final frame is where the tracker stops: the sprite feed's HOLD_LAST set
contains "ritualized", and AFTER maps ritualized -> crowned, so this clip
plays once, freezes on frame 16, and the transformed idle takes over. Frame
16 is therefore drawn and timed to match the first frame of that idle.
"""
from PIL import Image
import numpy as np

DUR = [260, 180, 140, 160, 90, 90, 100, 110, 120, 120, 120, 130, 420, 160, 150, 600]
NAME = "justarr_ritualized"
SP = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/justarr"

c = np.load(f"{SP}/reg_transform.npy")
al = c[..., 3] > 40
ys, xs = np.nonzero(al.any(axis=0))
PT, PB, PS = 26, 12, 14
y0, y1 = max(0, ys.min()-PT), min(c.shape[1], ys.max()+PB+1)
x0, x1 = max(0, xs.min()-PS), min(c.shape[2], xs.max()+PS+1)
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
ims[0].save(f"sprites/justarr/{NAME}.webp", save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True)
gi = [im.convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save(f"sprites/justarr/{NAME}.gif", save_all=True, append_images=gi[1:],
           duration=DUR, loop=0, disposal=2, optimize=False)
raw = open(f"sprites/justarr/{NAME}.webp", "rb").read()
w = Image.open(f"sprites/justarr/{NAME}.webp"); tot = 0
for k in range(w.n_frames): w.seek(k); w.load(); tot += w.info.get("duration", 0)
print(f"webp {w.n_frames} frames, {tot} ms total (DUR sums to {sum(DUR)}), "
      f"ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")
print(f"  shatter run frames 5-8 at {DUR[4]}-{DUR[7]} ms; the surge at frame 13 holds {DUR[12]} ms")
for idx in (0, 12, 15):
    f0 = Image.fromarray(locked[idx], "RGBA")
    bg = Image.new("RGBA", f0.size, (255, 255, 255, 255))
    flat = Image.alpha_composite(bg, f0).convert("RGB")
    t = flat.resize((int(flat.width*90/flat.height), 90), Image.LANCZOS)
    g = np.asarray(t).astype(float).mean(axis=2)
    print(f"  edge density @90px frame {idx+1}: "
          f"{(np.abs(np.diff(g,axis=0)).mean()+np.abs(np.diff(g,axis=1)).mean())/2:.2f}")
