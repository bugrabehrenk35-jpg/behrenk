import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
S=3240
im=Image.open('crop2x4.png').convert('RGB').resize((S,S),Image.LANCZOS)
m=Image.open('foto2-mask.png').convert('L').resize((S,S),Image.LANCZOS)
a=np.asarray(m).astype(np.float32)/255; a=np.clip((a-0.04)/0.92,0,1)
rgb=np.asarray(ImageEnhance.Sharpness(im).enhance(1.1)).astype(np.float32)/255
rgb=np.clip((rgb-0.5)*1.06+0.5+0.03,0,1)
y,x=np.mgrid[0:S,0:S]/S
bg=0.965-0.07*np.clip(((x-0.5)**2+(y-0.35)**2)*2.2,0,1)
bgc=np.stack([bg*0.995,bg*0.997,bg],-1)
sh=np.asarray(m.filter(ImageFilter.GaussianBlur(75))).astype(np.float32)/255
bgc=bgc*(1-0.08*sh[...,None])
out=rgb*a[...,None]+bgc*(1-a[...,None])
Image.fromarray((out*255).astype(np.uint8)).save('hd-base.png')
