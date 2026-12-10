import numpy as np, cv2
o=cv2.imread('foto2.png').astype(np.float32); f=cv2.imread('final-1080.png').astype(np.float32)
H,W=o.shape[:2]; m=np.zeros((H,W),np.float32)
cv2.ellipse(m,(532,387),(54,9),0,0,360,1,-1); m=cv2.GaussianBlur(m,(0,0),2.5)[...,None]
out=np.clip(o*(1-m)+f*m,0,255).astype(np.uint8); cv2.imwrite('karma-1080.png',out)
big=cv2.resize(out,(3240,3240),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
rng=np.random.default_rng(7); big=np.clip(big+rng.normal(0,0.9,big.shape[:2])[...,None],0,255)
cv2.imwrite('karma-3240.png',big.astype(np.uint8))
