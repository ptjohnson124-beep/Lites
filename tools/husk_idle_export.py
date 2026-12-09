"""Export the Temper Husk idle: palette lock, 190 ms.

Started at 150 ms, which read as too quick for something this heavy -- a
bird this size does not breathe at four cycles a minute. 190 ms gives a
3.04 s cycle, still livelier than Angi's 200/220 since this is an animal
rather than a person holding still.

Each screen word is held two frames, so every word gets 380 ms on screen.
"""
from PIL import Image
import numpy as np

SP = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/husk"
MS = 190

c = np.load(f"{SP}/reg.npy")
al = c[..., 3] > 40
ys, xs = np.nonzero(al.any(axis=0)); P = 6
y0, y1 = max(0, ys.min()-P), min(c.shape[1], ys.max()+P+1)
x0, x1 = max(0, xs.min()-P), min(c.shape[2], xs.max()+P+1)
crop = c[:, y0:y1, x0:x1]
print("crop %dx%d" % (crop.shape[2], crop.shape[1]))

def build_palette(frames, n=160):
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
ims[0].save("sprites/temper_husk/temper_husk_idle.webp", save_all=True, append_images=ims[1:],
            duration=[MS]*16, loop=0, lossless=True)
gi = [im.convert("RGB").quantize(colors=160, method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save("sprites/temper_husk/temper_husk_idle.gif", save_all=True, append_images=gi[1:],
           duration=MS, loop=0, disposal=2, optimize=False)

raw = open("sprites/temper_husk/temper_husk_idle.webp", "rb").read()
w = Image.open("sprites/temper_husk/temper_husk_idle.webp"); tot = 0
for k in range(w.n_frames):
    w.seek(k); w.load(); tot += w.info.get("duration", 0)
print(f"webp {w.n_frames} frames, {tot} ms @ {MS} ms, ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")

def step(a, b):
    aa, ab = a[..., 3]/255., b[..., 3]/255.; mx = np.maximum(aa, ab)
    return (np.abs(aa-ab)*255*mx).sum()/mx.sum()
s = np.array([step(locked[i].astype(float), locked[(i+1) % 16].astype(float)) for i in range(16)])
print("final: median %.1f  max %.1f  CoV %.2f  | sheet join %.1f  loop join %.1f"
      % (np.median(s), s.max(), s.std()/s.mean(), s[7], s[15]))
f0 = Image.fromarray(locked[0], "RGBA")
bg = Image.new("RGBA", f0.size, (255, 255, 255, 255))
flat = Image.alpha_composite(bg, f0).convert("RGB")
t = flat.resize((int(flat.width*90/flat.height), 90), Image.LANCZOS)
g = np.asarray(t).astype(float).mean(axis=2)
ed = (np.abs(np.diff(g, axis=0)).mean()+np.abs(np.diff(g, axis=1)).mean())/2
print(f"edge density @90px: {ed:.2f}   (target under 22)")
