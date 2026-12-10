import numpy as np, cv2
o=cv2.imread('foto2.png').astype(np.float32); r=cv2.imread('rl.png').astype(np.float32)
# keep the cheek mole from the original
m=np.zeros(o.shape[:2],np.float32); cv2.circle(m,(587,307),7,1,-1); m=cv2.GaussianBlur(m,(0,0),3)[...,None]
r=r*(1-m)+o*m
lab=cv2.cvtColor(np.clip(r,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
L,A,B=lab[...,0],lab[...,1],lab[...,2]
H,W=L.shape; yy,xx=np.mgrid[0:H,0:W]
ell=((xx-532)/58.0)**2+((yy-386)/11.0)**2<=1
teeth=ell&(L>150)&(B>128)&(yy>=381)
mk=cv2.GaussianBlur(teeth.astype(np.float32),(0,0),1.2)
cv2.imwrite('dis-mask2.png',(mk*255).astype(np.uint8))
B2=128+(B-128)*(1-0.55*mk); A2=128+(A-128)*(1-0.3*mk); L2=np.clip(L+6*mk,0,255)
out=cv2.cvtColor(np.dstack([L2,A2,B2]).clip(0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
out=out.astype(np.float32); mk3=mk[...,None]
out=r*(1-mk3)+out*mk3
fm=np.zeros((H,W),np.float32); cv2.ellipse(fm,(532,330),(190,250),0,0,360,1,-1); fm=cv2.GaussianBlur(fm,(0,0),20)[...,None]
out=np.clip(o*(1-fm)+out*fm,0,255).astype(np.uint8)
cv2.imwrite('final-1080.png',out)
big=cv2.resize(out,(3240,3240),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
sm=cv2.imread('foto2-mask.png',0).astype(np.float32)/255; sm=cv2.resize(sm,(3240,3240),interpolation=cv2.INTER_LINEAR)
sm=cv2.GaussianBlur(sm,(0,0),3)[...,None]
bl=cv2.GaussianBlur(big,(0,0),2.0); big=big+0.45*(big-bl)*sm
rng=np.random.default_rng(7); big=np.clip(big+rng.normal(0,0.9,big.shape[:2])[...,None]*(1-sm),0,255)
cv2.imwrite('final-3240.png',big.astype(np.uint8))
