import numpy as np, cv2
from PIL import Image
im=cv2.imread('takim-utu.png').astype(np.float32); H,W=im.shape[:2]
S=4  # supersample for clean edges
def poly_mask(pts):
    m=np.zeros((H*S,W*S),np.uint8); cv2.fillPoly(m,[(np.array(pts)*S).astype(np.int32)],255)
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
cx=546
P=[(490,476),(497,479.5),(505,483.5),(520,488.5),(cx,492),(566,487.5),(576,482),(584,477),(584,490),(cx,506),(505,496),(490,493)]
m=poly_mask(P)
cl=np.median(im[484:490,486:496].reshape(-1,3),0); cr=np.median(im[483:488,584:596].reshape(-1,3),0)
yy,xx=np.mgrid[0:H,0:W]
t=np.clip((xx-503)/(581-503),0,1)[...,None]
fill=cl*(1-t)+cr*t
top=np.interp(xx,[490,497,505,520,cx,566,576,584],[476,479.5,483.5,488.5,492,487.5,482,477])
d=yy-top
fill=fill*(0.80+0.20*np.clip(d/5,0,1))[...,None]   # neck shadow on collar band
fill=fill*(1-0.10*np.exp(-((xx-cx)**2)/120))[...,None]  # inner fold shading          # slight falloff toward bottom
seam=np.exp(-((xx-cx)**2)/2.0)*np.clip((yy-496)/6,0,1)*(yy<=507)
fill=fill*(1-0.18*seam)[...,None]
fill+=np.random.default_rng(2).normal(0,1.5,im.shape)
out=im*(1-m[...,None])+fill*m[...,None]
# soft shadow cast by collar onto the knot
sh=poly_mask([(497,493),(cx,506),(583,490),(583,494),(cx,511),(497,497)])*(1-m)
sh=cv2.GaussianBlur(sh,(0,0),1.2)
out=out*(1-0.35*sh[...,None])
out=np.clip(out,0,255).astype(np.uint8)
cv2.imwrite('takim-yaka.png',out)
a=Image.open('takim-utu.png').convert('RGB').crop((440,440,660,560)).resize((880,480),Image.LANCZOS)
b=Image.open('takim-yaka.png').convert('RGB').crop((440,440,660,560)).resize((880,480),Image.LANCZOS)
c=Image.new('RGB',(880,960));c.paste(a,(0,0));c.paste(b,(0,480));c.save('yaka-kiyas.png')
