from PIL import Image
import numpy as np, glob, sys
SRC = sys.argv[1] if len(sys.argv)>1 else "ralkis_idle2_reg/f*.png"
OUT = sys.argv[2] if len(sys.argv)>2 else "ralkis_idle"
TOTAL = int(sys.argv[3]) if len(sys.argv)>3 else 2380
A=[Image.open(f).convert("RGBA") for f in sorted(glob.glob(SRC))]
N=np.array([np.asarray(x).astype(float) for x in A]); n=len(A)
def step(i,j):
    x,y=N[i],N[j]; ai,aj=x[...,3]/255.,y[...,3]/255.
    mn=np.minimum(ai,aj); mx=np.maximum(ai,aj)
    return ((np.abs(x[...,:3]-y[...,:3]).mean(axis=2)*mn+np.abs(ai-aj)*255)*mx).sum()/max(mx.sum(),1)
st=np.array([step(i,(i+1)%n) for i in range(n)])
# gentle inverse weighting: hold on small steps, move fast through big ones,
# but clamp so the settle beats never become a visible freeze
w=np.clip(st,10,None)**-0.7; w=w/w.sum()
dur=[int(round(min(230,max(110,TOTAL*x))/10.0))*10 for x in w]
# renormalise back onto the target total
scale=TOTAL/sum(dur)
dur=[int(round(min(230,max(110,d*scale))/10.0))*10 for d in dur]
print("steps   ",[round(float(s)) for s in st])
print("durations",dur,"total",sum(dur),"ms  (%.1f fps avg)"%(1000*n/sum(dur)))
A[0].save(OUT+".webp",save_all=True,append_images=A[1:],duration=dur,loop=0,
          lossless=True,quality=100,method=6,disposal=2)
G=[]
for im in A:
    bg=Image.new("RGBA",im.size,(0,0,0,0)); bg.alpha_composite(im)
    q=bg.convert("RGB").quantize(colors=255,method=Image.Quantize.MAXCOVERAGE)
    al=np.asarray(bg)[...,3]; idx=np.asarray(q).copy(); idx[al<=12]=255
    g=Image.fromarray(idx,mode="P"); g.putpalette(q.getpalette()[:765]+[0,0,0]); g.info["transparency"]=255
    G.append(g)
G[0].save(OUT+".gif",save_all=True,append_images=G[1:],duration=dur,loop=0,
          transparency=255,disposal=2,optimize=False)
for p in [OUT+".webp",OUT+".gif"]:
    im=Image.open(p); d=[]
    for i in range(im.n_frames):
        im.seek(i); im.load(); d.append(im.info["duration"])
    print("%-22s %sx%s n=%d total=%dms"%(p,im.size[0],im.size[1],im.n_frames,sum(d)))
print("ANMF chunks:",open(OUT+".webp","rb").read().count(b"ANMF"))
