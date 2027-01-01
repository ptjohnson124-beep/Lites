from PIL import Image
import numpy as np
from scipy import ndimage
a=np.asarray(Image.open("ralkis_idle3_sheet.png").convert("RGBA")).astype(int)
rgb=a[...,:3]; al=a[...,3]; L=rgb.mean(axis=2)
mx=rgb.max(axis=2); mn=rgb.min(axis=2); sat=mx-mn

# pass 1: flood the bright desaturated smoke in from the image border
bgcand=(L>95)&(sat<34)
lab,n=ndimage.label(bgcand)
border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
bg=np.isin(lab,list(border))

# pass 2: of what survives, keep only what hangs off the solid dark body
keepmask=(al>40)&(~bg)
core=(L<70)&(al>150)
core=ndimage.binary_opening(core,iterations=2)
lab2,n2=ndimage.label(core)
sz=np.array(ndimage.sum(np.ones_like(lab2),lab2,range(1,n2+1)))
bodies=np.isin(lab2,[i+1 for i,s in enumerate(sz) if s>2000])
lab3,n3=ndimage.label(keepmask)
touch=set(np.unique(lab3[bodies]))-{0}
keep=np.isin(lab3,list(touch))
removed=int((keepmask&~keep).sum())
print("pass1 removed %.1f%% of image; pass2 dropped a further %d detached px"%(100*bg.mean(),removed))

out=a.copy()
out[~keep,3]=0
# pass 3: de-halo — any surviving pixel that is bright+grey gets its alpha scaled down
h=keep&(L>110)&(sat<30)
out[h,3]=(out[h,3]*0.0).astype(int)
print("pass3 cleared %d halo px"%int(h.sum()))
Image.fromarray(out.astype(np.uint8)).save("ralkis_idle3_keyed.png")
Image.fromarray(out[150:540,0:170].astype(np.uint8)).save("ralkis_key_preview.png")
k=out[...,3]>12
print("remaining ink %.1f%% of image"%(100*k.mean()))
