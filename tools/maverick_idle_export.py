from PIL import Image
import numpy as np
SP="/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/mav"
c=np.load(f"{SP}/reg4.npy")
al=c[...,3]>40
ys,xs=np.nonzero(al.any(axis=0)); P=6
y0,y1=max(0,ys.min()-P),min(c.shape[1],ys.max()+P+1)
x0,x1=max(0,xs.min()-P),min(c.shape[2],xs.max()+P+1)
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
def snap(f):
    rgb=f[...,:3].reshape(-1,3)
    d=((rgb[:,None,:]-pal[None,:,:])**2).sum(axis=2)
    out=np.zeros(f.shape,np.uint8)
    out[...,:3]=pal[d.argmin(axis=1)].reshape(f.shape[0],f.shape[1],3)
    out[...,3]=(f[...,3]>40)*255
    return out
locked=np.stack([snap(f) for f in crop])
q=(locked[...,:3][locked[...,3]>0]//16)
print("colours after lock: %d" % len(set(map(tuple,q))))

MS=90
ims=[Image.fromarray(locked[i],"RGBA") for i in range(16)]
ims[0].save("sprites/maverick/maverick_idle.webp",save_all=True,append_images=ims[1:],
            duration=[MS]*16,loop=0,lossless=True)
gi=[im.convert("RGB").quantize(colors=96,method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save("sprites/maverick/maverick_idle.gif",save_all=True,append_images=gi[1:],
           duration=MS,loop=0,disposal=2,optimize=False)
raw=open("sprites/maverick/maverick_idle.webp","rb").read()
w=Image.open("sprites/maverick/maverick_idle.webp"); tot=0
for k in range(w.n_frames): w.seek(k); w.load(); tot+=w.info.get("duration",0)
print(f"webp {w.n_frames} frames, {tot} ms, {MS} ms/frame, ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")

from PIL import ImageDraw
S=0.72; cw,chh=int(crop.shape[2]*S),int(crop.shape[1]*S)
out=Image.new("RGB",(cw*8,chh*2+36),(252,252,254)); d=ImageDraw.Draw(out)
for i in range(16):
    im=Image.fromarray(locked[i],"RGBA"); bg=Image.new("RGBA",im.size,(255,255,255,255))
    bg.alpha_composite(im); r,col=divmod(i,8)
    out.paste(bg.convert("RGB").resize((cw,chh),Image.LANCZOS),(col*cw,r*(chh+18)+18))
    d.text((col*cw+3,r*(chh+18)+3),f"f{i+1}",fill=(180,30,50))
out.save(f"{SP}/contact4.png")

# ---------------------------------------------------------------------------
# The heels column did not survive generation: measured crown travel was 3.0px
# on a 309px figure, 1.0%, with the highest frames at 1,2,3,4,16 rather than
# the 2,5,8,12,16 asked for — residual row noise, not a bounce. Rather than
# burn another generation on it, the bounce is added here as a vertical
# stretch anchored at the sole, which is what rising onto the balls of the
# feet actually does to a body's outline. It does not bend knees or flex
# ankles; it lengthens the figure from the floor. Translating instead would
# lift his feet off the ground.
# ---------------------------------------------------------------------------
HEELS=[2,3,0,2,3,1,0,3,1,0,2,3,1,0,2,3]
K=0.011

def bob(canvas,k):
    out=np.zeros_like(canvas)
    for i in range(canvas.shape[0]):
        al=canvas[i,...,3]>40
        rows=np.nonzero(al.any(axis=1))[0]
        if not len(rows): continue
        sole=rows.max(); s=1.0+HEELS[i]*k
        im=Image.fromarray(canvas[i].astype(np.uint8),"RGBA")
        im=im.resize((canvas.shape[2],int(round(canvas.shape[1]*s))),Image.LANCZOS)
        a=np.asarray(im).astype(np.float32)
        r2=np.nonzero((a[...,3]>40).any(axis=1))[0]
        dy=sole-r2.max(); src0=max(0,-dy); dst0=max(0,dy)
        hh=min(a.shape[0]-src0, canvas.shape[1]-dst0)
        out[i,dst0:dst0+hh]=a[src0:src0+hh]
    return out

full=np.load(f"{SP}/reg4.npy")
bobbed=bob(full,K)
alb=bobbed[...,3]>40
ys,xs=np.nonzero(alb.any(axis=0))
y0b,y1b=max(0,ys.min()-P),min(bobbed.shape[1],ys.max()+P+1)
x0b,x1b=max(0,xs.min()-P),min(bobbed.shape[2],xs.max()+P+1)
cb=bobbed[:,y0b:y1b,x0b:x1b]
palb=build_palette(list(cb),96)
def snapb(f):
    rgb=f[...,:3].reshape(-1,3)
    d=((rgb[:,None,:]-palb[None,:,:])**2).sum(axis=2)
    out=np.zeros(f.shape,np.uint8)
    out[...,:3]=palb[d.argmin(axis=1)].reshape(f.shape[0],f.shape[1],3)
    out[...,3]=(f[...,3]>40)*255
    return out
lb=np.stack([snapb(f) for f in cb])
imsb=[Image.fromarray(lb[i],"RGBA") for i in range(16)]
imsb[0].save("sprites/maverick/maverick_idle_bob.webp",save_all=True,append_images=imsb[1:],
             duration=[MS]*16,loop=0,lossless=True)
gb=[im.convert("RGB").quantize(colors=96,method=Image.Quantize.MEDIANCUT) for im in imsb]
gb[0].save("sprites/maverick/maverick_idle_bob.gif",save_all=True,append_images=gb[1:],
           duration=MS,loop=0,disposal=2,optimize=False)
rb=open("sprites/maverick/maverick_idle_bob.webp","rb").read()
print(f"bobbed: {cb.shape[2]}x{cb.shape[1]}, ANMF {rb.count(b'ANMF')}, {len(rb)/1024:.0f} KB")
