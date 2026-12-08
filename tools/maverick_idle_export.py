"""Palette-lock and export Maverick's idle, in two orderings for comparison."""
from PIL import Image
import numpy as np, sys

SP="/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/mav"
c=np.load(f"{SP}/reg.npy")

al=c[...,3]>40
ys,xs=np.nonzero(al.any(axis=0))
PAD=8
y0,y1=max(0,ys.min()-PAD),min(c.shape[1],ys.max()+PAD+1)
x0,x1=max(0,xs.min()-PAD),min(c.shape[2],xs.max()+PAD+1)
crop=c[:,y0:y1,x0:x1]
print("crop %dx%d" % (crop.shape[2],crop.shape[1]))

def build_palette(frames,n=96):
    samp=np.concatenate([f[...,:3][f[...,3]>8] for f in frames])
    if len(samp)>3_000_000:
        samp=samp[np.random.default_rng(0).choice(len(samp),3_000_000,replace=False)]
    mont=Image.fromarray(samp.reshape(-1,1,3).astype(np.uint8))
    p=mont.quantize(colors=n,method=Image.Quantize.MEDIANCUT,kmeans=4)
    return np.array(p.getpalette()[:n*3],dtype=int).reshape(n,3)

pal=build_palette(list(crop),96)
print("palette locked to %d colours" % len(pal))

def snap(f):
    rgb=f[...,:3]; a=f[...,3]
    flat=rgb.reshape(-1,3)
    d=((flat[:,None,:]-pal[None,:,:])**2).sum(axis=2)
    idx=d.argmin(axis=1)
    out=np.zeros(f.shape,np.uint8)
    out[...,:3]=pal[idx].reshape(rgb.shape)
    out[...,3]=(a>40)*255
    return out

locked=np.stack([snap(f) for f in crop])
rgbq=(locked[...,:3][locked[...,3]>0]//16)
print("distinct colours after lock: %d" % len(set(map(tuple,rgbq))))

ORDERS={
 "a_natural": list(range(16)),
 "b_reordered": [0,6,9,11,12,15,13,10,14,8,4,5,1,2,3,7],
}
MS=120
for name,order in ORDERS.items():
    ims=[Image.fromarray(locked[i],"RGBA") for i in order]
    ims[0].save(f"{SP}/mav_{name}.webp", save_all=True, append_images=ims[1:],
                duration=[MS]*len(ims), loop=0, lossless=True)
    gi=[im.convert("RGB").quantize(colors=96,method=Image.Quantize.MEDIANCUT) for im in ims]
    gi[0].save(f"{SP}/mav_{name}.gif", save_all=True, append_images=gi[1:],
               duration=MS, loop=0, disposal=2, optimize=False)
    w=Image.open(f"{SP}/mav_{name}.webp")
    n=getattr(w,"n_frames",1); tot=0
    for k in range(n):
        w.seek(k); w.load(); tot+=w.info.get("duration",0)
    print(f"  {name}: {n} frames, {tot} ms, {MS} ms/frame")
