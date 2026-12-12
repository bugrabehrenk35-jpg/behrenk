import numpy as np, cv2
from PIL import Image
src='/home/user/behrenk/tasarim/kisisel/profil-foto/profil-1-takim-1080.png'
im=cv2.imread(src)[:,:,:3].astype(np.float32)
hsv=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32)
H,W=im.shape[:2]; yy,xx=np.mgrid[0:H,0:W]
roi=(xx>425)&(xx<675)&(yy>425)&(yy<870)
L=im.mean(2)
shirt=roi&(L>165)&(hsv[...,1]<40)
sm=shirt.astype(np.uint8)
sm=cv2.morphologyEx(sm,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
core=cv2.erode(sm,np.ones((3,3),np.uint8)).astype(np.float32)
cv2.imwrite('gomlek-mask.png',(core*255).astype(np.uint8))
def nconv(img,m,s):
    num=cv2.GaussianBlur(img*m[...,None],(0,0),s); den=cv2.GaussianBlur(m,(0,0),s)[...,None]
    return num/np.maximum(den,1e-4)
low=nconv(im,core,14)          # smooth fabric, keeps broad light falloff
fine=im-cv2.GaussianBlur(im,(0,0),1.2)   # keep weave/grain
flat=low+fine*0.6
w=cv2.GaussianBlur(core,(0,0),1.0)[...,None]*0.88
out=np.clip(im*(1-w)+flat*w,0,255)
cv2.imwrite('takim-utu.png',out.astype(np.uint8))
a=Image.open(src).convert('RGB').crop((420,400,680,860)).resize((390,690),Image.LANCZOS)
b=Image.open('takim-utu.png').convert('RGB').crop((420,400,680,860)).resize((390,690),Image.LANCZOS)
c=Image.new('RGB',(780,690));c.paste(a,(0,0));c.paste(b,(390,0));c.save('utu-kiyas.png')
