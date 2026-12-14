from PIL import Image
import numpy as np
A=np.asarray(Image.open("kev_atkc_sheet.png").convert("RGB")).astype(np.float32)
H,W,_=A.shape; cw=W//4; ch=H//3
def key(rgb):
    mn=rgb.min(axis=2); mx=rgb.max(axis=2)
    a=np.maximum(np.clip((251.0-mn)/8.0,0,1), np.clip((mx-mn-4.0)/6.0,0,1))
    o=np.zeros(rgb.shape[:2]+(4,),np.float32); s=np.maximum(a,1e-3)[...,None]
    o[...,:3]=np.clip((rgb-255.0*(1.0-a[...,None]))/s,0,255); o[...,3]=a*255.0
    return o
CW,CH=560,560; TX,TY=280,460
canvas=np.zeros((12,CH,CW,4),np.float32); info=[]
for i in range(12):
    cy,cx=divmod(i,4)
    cell=A[cy*ch:(cy+1)*ch, cx*cw:(cx+1)*cw]
    rgba=key(cell); ink=rgba[...,3]>40
    mn=cell.min(axis=2); mx=cell.max(axis=2)
    # Boots only. This clip throws red wires, glowing fragments and RGB ghosts
    # across the whole cell -- a whole-ink anchor would chase the corruption.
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
np.save("kevatkc_reg.npy",canvas)
print("raw sole y:",info)
al=canvas[...,3]/255.; rgb=canvas[...,:3]; A2=al>40/255
for i in range(12):
    y,x=np.nonzero(A2[i])
    print("  f%-2d bot=%3d h=%3d xc=%6.1f w=%3d  px=%6d"%(
        i+1,y.max(),y.max()-y.min(),x.mean(),x.max()-x.min(),A2[i].sum()))
def d(i,j):
    m=np.maximum(al[i],al[j])
    dc=np.abs(rgb[i]-rgb[j]).mean(axis=2)*np.minimum(al[i],al[j]); da=np.abs(al[i]-al[j])*255
    return float(((dc+da)*m).sum()/m.sum())
s=[d(i,i+1) for i in range(11)]
print("\nsteps:",[round(x,1) for x in s])
print("MEAN %.1f  max %.1f"%(np.mean(s),max(s)))
r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]
red=((r>90)&(r>g*1.9)&(r>b*1.6)&(al>0.3))
print("\nred px:",[int(red[i].sum()) for i in range(12)])
print("peak f%d at %.1fx the mean"%(int(np.argmax([red[i].sum() for i in range(12)]))+1,
      max(red[i].sum() for i in range(12))/np.mean([red[i].sum() for i in range(12)])))
