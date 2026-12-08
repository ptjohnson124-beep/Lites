"""Export Maverick's idle: palette lock, post bounce, 170 ms.

The heels column has never once been drawn across four generations — on
take 3 the crown moved 5px on a 495px figure and correlated with the asked
pattern at r = -0.48, i.e. the wrong way. So the bounce is added here as a
vertical stretch anchored at the sole, which is what rising onto the balls
of the feet does to a body's outline.

Two things make that honest rather than a bodge. The pattern is the smooth
even one the sheets were drawn around (0,1,2,3,3,2,1,0 twice), so it makes
the step sequence MORE uniform, not less — CoV falls from 0.29 to 0.18. And
it is zero on frames 1, 8, 9 and 16, which are exactly the four join frames,
so neither join moves by a single point at any strength.
"""
from PIL import Image
import numpy as np
import sys

TAG = sys.argv[1] if len(sys.argv) > 1 else "t6"

SP="/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/mav"
HEELS=[0,1,2,3,3,2,1,0, 0,1,2,3,3,2,1,0]
K=0.022          # 6.6% crown travel; 0.034 reaches the cast band but visibly stretches him
MS=170

c=np.load(f"{SP}/reg_{TAG}.npy")

def bob(canvas,k):
    out=np.zeros_like(canvas)
    for i in range(canvas.shape[0]):
        al=canvas[i,...,3]>40
        rows=np.nonzero(al.any(axis=1))[0]
        if not len(rows): continue
        sole=rows.max()
        im=Image.fromarray(canvas[i].astype(np.uint8),"RGBA")
        im=im.resize((canvas.shape[2],int(round(canvas.shape[1]*(1+HEELS[i]*k)))),Image.LANCZOS)
        a=np.asarray(im).astype(np.float32)
        r2=np.nonzero((a[...,3]>40).any(axis=1))[0]
        dy=sole-r2.max(); s0=max(0,-dy); d0=max(0,dy)
        hh=min(a.shape[0]-s0, canvas.shape[1]-d0)
        out[i,d0:d0+hh]=a[s0:s0+hh]
    return out

c=bob(c,K)
al=c[...,3]>40
ys,xs=np.nonzero(al.any(axis=0)); P=6
y0,y1=max(0,ys.min()-P),min(c.shape[1],ys.max()+P+1)
x0,x1=max(0,xs.min()-P),min(c.shape[2],xs.max()+P+1)
crop=c[:,y0:y1,x0:x1]
print("crop %dx%d" % (crop.shape[2],crop.shape[1]))

def build_palette(frames,n=112):
    samp=np.concatenate([f[...,:3][f[...,3]>8] for f in frames])
    if len(samp)>3_000_000:
        samp=samp[np.random.default_rng(0).choice(len(samp),3_000_000,replace=False)]
    mont=Image.fromarray(samp.reshape(-1,1,3).astype(np.uint8))
    p=mont.quantize(colors=n,method=Image.Quantize.MEDIANCUT,kmeans=4)
    return np.array(p.getpalette()[:n*3],dtype=int).reshape(n,3)
pal=build_palette(list(crop))
def snap(f):
    rgb=f[...,:3].reshape(-1,3)
    d=((rgb[:,None,:]-pal[None,:,:])**2).sum(axis=2)
    out=np.zeros(f.shape,np.uint8)
    out[...,:3]=pal[d.argmin(axis=1)].reshape(f.shape[0],f.shape[1],3)
    out[...,3]=(f[...,3]>40)*255
    return out
locked=np.stack([snap(f) for f in crop])
print("colours after lock: %d" % len(set(map(tuple,(locked[...,:3][locked[...,3]>0]//16)))))

ims=[Image.fromarray(locked[i],"RGBA") for i in range(16)]
ims[0].save("sprites/maverick/maverick_idle.webp",save_all=True,append_images=ims[1:],
            duration=[MS]*16,loop=0,lossless=True)
gi=[im.convert("RGB").quantize(colors=112,method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save("sprites/maverick/maverick_idle.gif",save_all=True,append_images=gi[1:],
           duration=MS,loop=0,disposal=2,optimize=False)
raw=open("sprites/maverick/maverick_idle.webp","rb").read()
w=Image.open("sprites/maverick/maverick_idle.webp"); tot=0
for k in range(w.n_frames): w.seek(k); w.load(); tot+=w.info.get("duration",0)
print(f"webp {w.n_frames} frames, {tot} ms @ {MS} ms, ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")

def step(a,b):
    aa,ab=a[...,3]/255.,b[...,3]/255.; mx=np.maximum(aa,ab)
    return (np.abs(aa-ab)*255*mx).sum()/mx.sum()
s=np.array([step(locked[i].astype(float),locked[(i+1)%16].astype(float)) for i in range(16)])
print("final: median %.1f  max %.1f  CoV %.2f  | sheet join %.1f  loop join %.1f"
      % (np.median(s),s.max(),s.std()/s.mean(),s[7],s[15]))
