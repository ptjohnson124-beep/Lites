from PIL import Image
import numpy as np
A=np.asarray(Image.open("kev_spec_sheet.png").convert("RGB")).astype(np.float32)
S=A.shape[0]//4
def key(rgb):
    mn=rgb.min(axis=2); mx=rgb.max(axis=2)
    a=np.maximum(np.clip((251.0-mn)/8.0,0,1), np.clip((mx-mn-4.0)/6.0,0,1))
    o=np.zeros(rgb.shape[:2]+(4,),np.float32); s=np.maximum(a,1e-3)[...,None]
    o[...,:3]=np.clip((rgb-255.0*(1.0-a[...,None]))/s,0,255); o[...,3]=a*255.0
    return o
CW,CH=460,460; TX,TY=230,390
canvas=np.zeros((16,CH,CW,4),np.float32); info=[]
for i in range(16):
    cy,cx=divmod(i,4)
    cell=A[cy*S:(cy+1)*S, cx*S:(cx+1)*S]
    rgba=key(cell); ink=rgba[...,3]>40
    mn=cell.min(axis=2); mx=cell.max(axis=2)
    boot=(mx<80)&((mx-mn)<45)&ink
    rr=np.nonzero(boot.sum(axis=1)>4)[0]
    sole=rr.max()
    band=boot[max(0,sole-22):sole+1]
    by,bx=np.nonzero(band)
    dx=int(round(TX-bx.mean())); dy=int(round(TY-sole))
    h,w,_=rgba.shape
    sx0,sy0=max(0,-dx),max(0,-dy); dx0,dy0=max(0,dx),max(0,dy)
    ww=min(w-sx0,CW-dx0); hh=min(h-sy0,CH-dy0)
    canvas[i,dy0:dy0+hh,dx0:dx0+ww]=rgba[sy0:sy0+hh,sx0:sx0+ww]
    info.append(sole)
np.save("kevspec_reg.npy",canvas)
print("raw sole y:",info)
al=canvas[...,3]/255.; rgb=canvas[...,:3]; A2=al>40/255
for i in range(16):
    y,x=np.nonzero(A2[i])
    print("  f%-2d bot=%3d h=%3d xc=%6.1f w=%3d"%(i+1,y.max(),y.max()-y.min(),x.mean(),x.max()-x.min()))
def d(i,j):
    m=np.maximum(al[i],al[j])
    dc=np.abs(rgb[i]-rgb[j]).mean(axis=2)*np.minimum(al[i],al[j]); da=np.abs(al[i]-al[j])*255
    return float(((dc+da)*m).sum()/m.sum())
s=[d(i,i+1) for i in range(15)]
print("\nsteps 1->16:",[round(x,1) for x in s])
print("MEAN %.1f  max %.1f"%(np.mean(s),max(s)))
# teeth = the grin, must hold all 16
r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]
teeth=((r>205)&(g>195)&(b>190)&(al>0.5))
cnt=[int(teeth[i,60:200].sum()) for i in range(16)]
import statistics as st
m=st.median(cnt); print("\ngrin (head-band white):",cnt)
print("below 45%% of median:",[i+1 for i,c in enumerate(cnt) if c<0.45*m] or "none -- grin holds all 16")
