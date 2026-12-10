import numpy as np, sys
from PIL import Image, ImageFilter
src,dst,maskp,k=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])
im=Image.open(src).convert('RGB')
hsv=np.asarray(im.convert('HSV')).astype(np.float32)/255
h,s,v=hsv[...,0]*360,hsv[...,1],hsv[...,2]
H,W=v.shape
y,x=np.mgrid[0:H,0:W]
subj=np.asarray(Image.open(maskp).convert('L').resize((W,H)))>128
region=(y<660*k)&(x>300*k)&(x<780*k)
skin=subj&region&(((h<=45)|(h>=345)))&(s>0.12)&(s<0.75)&(v>0.28)
teeth=np.asarray(Image.open('dis-mask.png').resize((W,H))).astype(np.float32)/255
m=np.asarray(Image.fromarray((skin*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3*k))).astype(np.float32)/255
m=m*(1-np.clip(teeth*3,0,1))
ycc=np.asarray(im.convert('YCbCr')).astype(np.float32)
Y,Cb,Cr=ycc[...,0],ycc[...,1],ycc[...,2]
# smooth blotchy redness: blur chroma only
bl=lambda a,r:np.asarray(Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)
Cb2=bl(Cb,5*k); Cr2=bl(Cr,5*k)
Cb2=Cb*0.3+Cb2*0.7; Cr2=Cr*0.3+Cr2*0.7
# less orange/red, a touch brighter
Cr2=128+(Cr2-128)*0.86; Cb2=128+(Cb2-128)*0.90
Y2=np.clip(Y*1.04+3,0,255)
# very light luminance smoothing (keeps beard texture mostly)
Yb=bl(Y2,1.6*k); Y2=Y2*0.8+Yb*0.2
mm=m
out=np.stack([Y*(1-mm)+Y2*mm,Cb*(1-mm)+Cb2*mm,Cr*(1-mm)+Cr2*mm],-1)
Image.fromarray(np.clip(out,0,255).astype(np.uint8),'YCbCr').convert('RGB').save(dst)
