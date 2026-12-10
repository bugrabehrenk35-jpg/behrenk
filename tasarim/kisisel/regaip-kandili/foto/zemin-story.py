import numpy as np, sys
from PIL import Image, ImageFilter
W,H=2160,3840
OY=700
rng=np.random.default_rng(11)
y=np.linspace(0,1,H)[:,None]*np.ones((1,W)); x=np.ones((H,1))*np.linspace(0,1,W)[None,:]
def lerp(stops,t):
    out=np.zeros(t.shape+(3,))
    for (t0,c0),(t1,c1) in zip(stops,stops[1:]):
        m=(t>=t0)&(t<=t1); f=((t-t0)/(t1-t0))[m][:,None]
        out[m]=np.array(c0)*(1-f)+np.array(c1)*f
    return out/255
sky=lerp([(0,(3,5,16)),(.3,(8,12,36)),(.5,(18,22,58)),(.68,(38,32,78)),(.78,(92,52,96)),(.83,(150,84,92)),(1,(60,36,50))],y)
# milky way haze: diagonal band of noise
def noise(s,b):
    a=(rng.random((H//s,W//s))*255).astype(np.uint8)
    return np.asarray(Image.fromarray(a).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(b))).astype(np.float32)/255
band=np.exp(-((y-0.08-0.55*(1-x))/0.13)**2)
neb=(noise(60,40)*0.6+noise(20,12)*0.4)
neb=np.clip((neb-0.42)*2.2,0,1)*band
sky+=neb[...,None]*np.array([0.13,0.11,0.19])
dust=np.clip((noise(30,18)-0.55)*3,0,1)*band
sky-=dust[...,None]*0.03
# stars
st=np.zeros((H,W),np.float32); col=np.zeros((H,W,3),np.float32)
n=4200
ys=(rng.random(n)**1.25)*H*0.78; xs=rng.random(n)*W
# more stars along band
mb=rng.random(n)<0.45
t=rng.random(n); xs[mb]=t[mb]*W; ys[mb]=(0.08+0.55*(1-t[mb])+rng.normal(0,.06,mb.sum()))*H
mag=rng.random(n)**4.5
temps=np.array([[1,.85,.7],[1,.95,.9],[.9,.95,1],[.8,.88,1]])
for i in range(n):
    yi,xi=int(ys[i]),int(xs[i])
    if not(0<=yi<H and 0<=xi<W):continue
    b=0.35+mag[i]*2.4; c=temps[rng.integers(4)]
    st[yi,xi]+=b; col[yi,xi]=c
star=np.asarray(Image.fromarray(np.clip(st*120,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.9))).astype(np.float32)/255*3.4
halo=np.asarray(Image.fromarray(np.clip((st>1.4)*255,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9))).astype(np.float32)/255*1.1
colb=np.stack([np.asarray(Image.fromarray((col[...,k]*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) for k in range(3)],-1).astype(np.float32)/255
colb[colb.sum(-1)==0]=1
fade=np.clip(1-(y-0.55)/0.3,0,1)
sky+=(star+halo)[...,None]*colb*fade[...,None]
# building
b0=Image.open(sys.argv[1]).convert('RGBA');b=Image.new('RGBA',(W,H),(0,0,0,0));b.paste(b0,(0,OY))
ba=np.asarray(b).astype(np.float32)/255
A0=Image.fromarray((ba[...,3]*255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
A=(np.asarray(A0).astype(np.float32)/255)[...,None]
rgb=np.clip(ba[...,:3]/np.maximum(ba[...,3:],0.35),0,1)
# contrast S-curve + vertical falloff (lit from below)
L=rgb.mean(-1,keepdims=True)
yl=(y*H-OY)/2700
fall=(0.62+0.38*np.clip((yl-0.3)/0.55,0,1))[...,None]
rgb=np.clip(rgb*fall,0,1); rgb=rgb**1.08
# back glow behind building
alpha_img=Image.fromarray((A[...,0]*255).astype(np.uint8))
glow=np.asarray(alpha_img.filter(ImageFilter.GaussianBlur(70))).astype(np.float32)/255
sky+=glow[...,None]*np.array([0.30,0.20,0.14])*0.55
out=sky*(1-A)+rgb*A
# vignette
v=1-0.38*np.clip(((x-0.5)**2*1.6+(y-0.5)**2*0.8),0,1)**1.2
out*=v[...,None]
# bottom fade for signature
bf=np.clip((y-0.72)/0.16,0,1)[...,None]
out=out*(1-bf*0.88)+np.array([7,7,13])/255*bf*0.88
# grain
out+=rng.normal(0,0.012,(H,W,1))
Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8)).save(sys.argv[2],quality=96)
