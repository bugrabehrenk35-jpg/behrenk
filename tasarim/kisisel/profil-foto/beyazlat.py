import numpy as np, sys
from PIL import Image, ImageFilter
src,dst,k=sys.argv[1],sys.argv[2],float(sys.argv[3])  # k = scale vs 1080
im=Image.open(src).convert('RGB')
hsv=np.asarray(im.convert('HSV')).astype(np.float32)/255
h,s,v=hsv[...,0]*360,hsv[...,1],hsv[...,2]
H,W=v.shape
y,x=np.mgrid[0:H,0:W]
cx,cy,rx,ry=532*k,389*k,60*k,7*k
ell=(((x-cx)/rx)**2+((y-cy)/ry)**2)<=1
teeth=ell&(h>=18)&(h<=62)&(v>0.6)&(s<0.72)
m=Image.fromarray((teeth*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0*k))
m=np.asarray(m).astype(np.float32)/255
s2=s*(1-0.5*m); v2=np.clip(v*(1+0.07*m)+0.02*m,0,1)
out=np.stack([hsv[...,0],s2,v2],-1)
Image.fromarray((out*255).astype(np.uint8),'HSV').convert('RGB').save(dst)
Image.fromarray((m*255).astype(np.uint8)).save('dis-mask.png')
