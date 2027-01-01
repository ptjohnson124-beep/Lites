from PIL import Image
import numpy as np, glob
A=[Image.open(f).convert("RGBA") for f in sorted(glob.glob("ralkis_atk_reg/f*.png"))]
N=np.array([np.asarray(x).astype(float) for x in A]); n=len(A); TOTAL=1370
def step(i,j):
    x,y=N[i],N[j]; ai,aj=x[...,3]/255.,y[...,3]/255.
    mn=np.minimum(ai,aj); mx=np.maximum(ai,aj)
    return ((np.abs(x[...,:3]-y[...,:3]).mean(axis=2)*mn+np.abs(ai-aj)*255)*mx).sum()/max(mx.sum(),1)
# one-shot clip: frame i is held for a time set by the step LEAVING it; last frame holds
st=np.array([step(i,i+1) for i in range(n-1)]+[0.0]); st[-1]=st[:-1].mean()
w=np.clip(st,8,None)**-0.8; w=w/w.sum()
dur=[int(round(min(200,max(60,TOTAL*x))/10.0))*10 for x in w]
s=TOTAL/sum(dur); dur=[int(round(min(200,max(60,d*s))/10.0))*10 for d in dur]
print("steps    ",[round(float(x)) for x in st])
print("durations",dur,"total",sum(dur),"ms")
A[0].save("ralkis_attack.webp",save_all=True,append_images=A[1:],duration=dur,loop=0,
          lossless=True,quality=100,method=6,disposal=2)
G=[]
for im in A:
    bg=Image.new("RGBA",im.size,(0,0,0,0)); bg.alpha_composite(im)
    q=bg.convert("RGB").quantize(colors=255,method=Image.Quantize.MAXCOVERAGE)
    al=np.asarray(bg)[...,3]; idx=np.asarray(q).copy(); idx[al<=12]=255
    g=Image.fromarray(idx,mode="P"); g.putpalette(q.getpalette()[:765]+[0,0,0]); g.info["transparency"]=255
    G.append(g)
G[0].save("ralkis_attack.gif",save_all=True,append_images=G[1:],duration=dur,loop=0,
          transparency=255,disposal=2,optimize=False)
for p in ["ralkis_attack.webp","ralkis_attack.gif"]:
    im=Image.open(p); d=[]
    for i in range(im.n_frames):
        im.seek(i); im.load(); d.append(im.info["duration"])
    print("%-22s %sx%s n=%d total=%dms"%(p,im.size[0],im.size[1],im.n_frames,sum(d)))
print("ANMF:",open("ralkis_attack.webp","rb").read().count(b"ANMF"))
