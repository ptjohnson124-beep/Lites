from PIL import Image
import numpy as np, glob, os
fs=sorted(glob.glob("ralkis_idle_reg/f*.png"))
A=[Image.open(f).convert("RGBA") for f in fs]
N=np.array([np.asarray(x).astype(float) for x in A])
def step(i,j):
    x,y=N[i],N[j]; ai,aj=x[...,3]/255.,y[...,3]/255.
    mn=np.minimum(ai,aj); mx=np.maximum(ai,aj)
    return ((np.abs(x[...,:3]-y[...,:3]).mean(axis=2)*mn+np.abs(ai-aj)*255)*mx).sum()/max(mx.sum(),1)
n=len(A); st=np.array([step(i,(i+1)%n) for i in range(n)])
w=1.0/np.clip(st,8,None); w=w/w.sum()
TOTAL=2380
dur=[int(round(min(260,max(100,TOTAL*x))/10.0))*10 for x in w]
print("durations",dur,"total",sum(dur),"ms   fps~%.1f"%(1000*n/sum(dur)))
A[0].save("ralkis_idle.webp",save_all=True,append_images=A[1:],duration=dur,loop=0,
          lossless=True,quality=100,method=6,disposal=2)
# GIF with MAXCOVERAGE
G=[]
for im in A:
    bg=Image.new("RGBA",im.size,(0,0,0,0)); bg.alpha_composite(im)
    rgb=bg.convert("RGB")
    q=rgb.quantize(colors=255,method=Image.Quantize.MAXCOVERAGE)
    al=np.asarray(bg)[...,3]
    idx=np.asarray(q).copy(); idx[al<=12]=255
    g=Image.fromarray(idx,mode="P"); g.putpalette(q.getpalette()[:765]+[0,0,0]); g.info["transparency"]=255
    G.append(g)
G[0].save("ralkis_idle.gif",save_all=True,append_images=G[1:],duration=dur,loop=0,
          transparency=255,disposal=2,optimize=False)
for p in ["ralkis_idle.webp","ralkis_idle.gif"]:
    im=Image.open(p); d=[]
    for i in range(im.n_frames):
        im.seek(i); im.load(); d.append(im.info["duration"])
    print("%-20s %sx%s n=%d total=%dms"%(p,im.size[0],im.size[1],im.n_frames,sum(d)))
print("ANMF chunks:",open("ralkis_idle.webp","rb").read().count(b"ANMF"))
