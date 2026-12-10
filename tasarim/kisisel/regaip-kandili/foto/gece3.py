import numpy as np, sys
from PIL import Image, ImageFilter
src=Image.open(sys.argv[1]).convert('RGB')
W,H=2160,2700
im=src.resize((W,H),Image.LANCZOS)
a=np.asarray(im).astype(np.float32)/255
hsv=np.asarray(im.convert('HSV')).astype(np.float32)/255
h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
sky=((h>0.52)&(h<0.70)&(s>0.35)&(v>0.45)).astype(np.uint8)*255
yy=np.arange(H)[:,None]*np.ones((1,W))*1350/H
sky[yy>1000]=0
from PIL import ImageDraw
raw=Image.fromarray(sky).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
for sx in range(0,W,40): 
  if raw.getpixel((sx,5))==255: ImageDraw.floodfill(raw,(sx,5),128)
conn=(np.asarray(raw)==128)
bluewin=(sky>0)&(~conn)
sky=(conn*255).astype(np.uint8)
m=Image.fromarray(sky).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(2))
m.save('sky-mask.png')
M=np.asarray(m).astype(np.float32)[...,None]/255
L=(a[...,0]*.3+a[...,1]*.59+a[...,2]*.11)[...,None]
# night base
night=a*np.array([0.26,0.28,0.42])
# warm floodlight, stronger lower and on bright walls
k=(np.clip((yy-300)/850,0,1)**1.3)[...,None]*0.8+0.12
warm=np.array([1.0,0.74,0.46])*(L**1.6)*k*0.85
build=night+warm
# windows: dark pixels in building zone
win=(((L[...,0]<0.38)|bluewin)&(yy>560)&(yy<1150)&(s<0.75)).astype(np.float32)
win=np.asarray(Image.fromarray((win*255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32)/255
amber=np.array([1.0,0.68,0.30])
build=build*(1-win[...,None]*0.85)+amber*(0.55+0.45*(1-L))*win[...,None]*0.85
glow=np.asarray(Image.fromarray((win*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(28))).astype(np.float32)/255
build=build+amber*glow[...,None]*0.6
# green trees darker
green=((h>0.17)&(h<0.45)&(s>0.3)).astype(np.float32)[...,None]
build=build*(1-green*0.72)
out=build*(1-M)  # sky -> transparent black
rgba=np.dstack([np.clip(out,0,1)*255,(1-M[...,0])*255]).astype(np.uint8)
Image.fromarray(rgba,'RGBA').save(sys.argv[2])
