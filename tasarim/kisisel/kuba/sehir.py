import cv2,numpy as np
K='/tmp/claude-0/s/316143371650/scratchpad/kuba/'
a=cv2.imread(K+'dji.jpg');m=cv2.imread(K+'hm.png',0)
cv2.fillPoly(m,[np.array([(262,160),(380,160),(380,206),(361,206),(256,166)])],0)
a=a[395:,370:1900];m=m[395:,370:1900];z=(a.shape[1]*2,a.shape[0]*2)
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);g=cv2.createCLAHE(2.2,(6,6)).apply(g)
g=cv2.resize(g,z,interpolation=cv2.INTER_LANCZOS4);g=cv2.addWeighted(g,1.5,cv2.GaussianBlur(g,(0,0),3),-.5,0)
m=cv2.GaussianBlur(cv2.resize(m,z,interpolation=cv2.INTER_CUBIC),(0,0),1.4)
t=np.clip((g/255.-.16)/.62,0,1)[...,None]**1.15
d=np.array([84,37,14.]);l=np.array([176,226,255.])   # lacivert -> krem
o=d*(1-t)+l*t;cv2.imwrite('sehir.png',np.dstack([o,m]).astype('uint8'));print(z)
