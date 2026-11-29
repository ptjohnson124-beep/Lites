from PIL import Image
import numpy as np, os, glob
from scipy import ndimage
fs=sorted(glob.glob("mcp_consume_raw/f*.png"))
ims=[np.asarray(Image.open(f).convert("RGBA")).astype(int) for f in fs]
PAD=90
Wm=max(c.shape[1] for c in ims)+2*PAD; Hm=max(c.shape[0] for c in ims)+2*PAD
C=[]
for c in ims:
    o=np.zeros((Hm,Wm,4),int); x0=(Wm-c.shape[1])//2
    o[PAD:PAD+c.shape[0],x0:x0+c.shape[1]]=c; C.append(o)
def darkmask(c):
    rgb=c[...,:3]; mx=rgb.max(axis=2)
    return (mx<90)&(c[...,3]>120)
def cen(m):
    ys,xs=np.nonzero(m); return ys.mean(), xs.mean()
ry,rx=cen(darkmask(C[0]))
A=[]
for i,c in enumerate(C):
    y,x=cen(darkmask(c))
    dy,dx=int(round(ry-y)),int(round(rx-x))
    A.append(np.roll(np.roll(c,dy,0),dx,1))
    print("f%02d dy=%3d dx=%3d"%(i+1,dy,dx))
clean=[]
for k,x in enumerate(A):
    m=x[...,3]>12; lab,n=ndimage.label(m)
    sz=np.array(ndimage.sum(np.ones_like(lab),lab,range(1,n+1)))
    main=int(sz.argmax())+1
    grow=ndimage.binary_dilation(lab==main,iterations=8)
    keep=(lab==main)
    for i,s in enumerate(sz):
        if i+1==main: continue
        comp=(lab==i+1)
        if (comp&grow).any(): keep|=comp
    y=x.copy(); y[~keep]=0; clean.append(y)
S=np.zeros(clean[0].shape[:2],bool)
for x in clean: S|=(x[...,3]>12)
ys,xs=np.nonzero(S); M=3
y0,y1=ys.min()-M,ys.max()+1+M; x0,x1=xs.min()-M,xs.max()+1+M
print("canvas %dx%d"%(x1-x0,y1-y0))
os.makedirs("mcp_consume_reg",exist_ok=True)
for i,x in enumerate(clean):
    Image.fromarray(x[y0:y1,x0:x1].astype(np.uint8)).save("mcp_consume_reg/f%02d.png"%(i+1))
