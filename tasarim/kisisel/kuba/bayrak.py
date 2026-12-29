import numpy as np,sys
from PIL import Image,ImageFilter
K='/tmp/claude-0/s/316143371650/scratchpad/kuba/'
a=Image.open(K+'b1.jpg').convert('RGB');m=Image.open(K+'fm.png').convert('L').resize(a.size,Image.LANCZOS).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.5))
bb=m.point(lambda v:255*(v>40)).getbbox();a=a.crop(bb);m=m.crop(bb)
x=np.asarray(a).astype(float)/255;r,g,b=x[...,0],x[...,1],x[...,2]
mx=x.max(2)+1e-3
B=lambda w:np.asarray(Image.fromarray((w*255).astype('uint8')).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(1.2))).astype(float)/255
wr=B(np.clip(((r-np.maximum(g,b))/mx-.22)/.2,0,1));wb=B(np.clip(((b-r)/mx-.34)/.16,0,1))*(1-wr);ww=1-wr-wb
L=x.max(2)
sr=np.clip((r/ np.percentile(r[wr>.9],60)),0,1.06)**.75;sw=np.clip(L/np.percentile(L[ww>.9],72),0,1.05)**1.25;sb=np.clip(L/np.percentile(L[wb>.9],75),0,1.35)
C=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])
o=wr[...,None]*C('EC1E27')*sr[...,None]+ww[...,None]*C('FFF6E6')*sw[...,None]+wb[...,None]*C('17408F')*sb[...,None]
im=Image.fromarray((np.clip(o,0,1)*255).astype('uint8'));im.putalpha(m);im.save('bayrak.png');print(im.size)
n=np.random.default_rng(3).normal(0,1,(700,700));n=Image.fromarray(np.clip(128+n*46,0,255).astype('uint8'));n.save('doku.png')
