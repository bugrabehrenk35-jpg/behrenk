import numpy as np,cv2,sys
from PIL import Image,ImageDraw,ImageFont
Z=2;W=1080*Z
C=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)/255
def mk(n,Hh,cy,fs):
    H=Hh*Z;R=np.random.default_rng(31);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    f=ImageFont.truetype('../../fontlar-gecici/PlayfairDisplay-600.ttf',fs*Z);L=Image.new('L',(W,H));d=ImageDraw.Draw(L)
    d.text((W/2,cy*Z),'2027',font=f,fill=255,anchor='mm',features=['lnum'],stroke_width=5*Z,stroke_fill=255);m=np.asarray(L)
    b=Image.fromarray(m).getbbox();print(n,[v/Z for v in b])
    r=np.hypot((xx-W/2)/(760*Z),(yy-cy*Z)/(640*Z));im=C('02110F')+(np.exp(-r**2*1.7)[...,None]*C('0E5A4B'))*.8
    # zeminde yumusak dalga isigi
    w=cv2.resize(R.normal(0,1,(7,4)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);im*=(1+.16*w)[...,None]
    di=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5)/Z
    ys,xs=np.nonzero(m>127);dv=di[ys,xs];p=np.exp(-dv/7)+.42;p/=p.sum()
    NL=10;lay=[np.zeros((H,W),np.uint8) for _ in range(NL)];N=125000;idx=R.choice(len(xs),N,p=p)
    for i,k in enumerate(idx):
        x,y=xs[k]+R.normal(0,.8*Z),ys[k]+R.normal(0,.8*Z);v=int(np.clip(255*R.beta(1.5,2.6),18,255));rr=R.choice([.55,.8,1.1,1.6],p=[.5,.3,.15,.05])*Z
        cv2.circle(lay[i%NL],(int(x*8),int(y*8)),int(rr*8),v,-1,cv2.LINE_AA,3)
    # sagdan ruzgarla dagilan toz
    M=26000;idx=R.choice(len(xs),M,p=p)
    for i,k in enumerate(idx):
        t=R.exponential(1.0);dx=(28+95*t)*t*Z*(.35+.65*(xs[k]/W));ph=xs[k]/(170*Z)+ys[k]/(210*Z);x=xs[k]+dx;y=ys[k]-dx*.30+np.sin(ph+dx/(120*Z))*26*Z*min(t,1.6)+R.normal(0,5*Z)*t
        v=int(np.clip(235*np.exp(-t*.62)*R.uniform(.25,1),10,255));cv2.circle(lay[i%NL],(int(x*8),int(y*8)),int(R.choice([.5,.75,1.1])*Z*8),v,-1,cv2.LINE_AA,3)
    g=sum(l.astype(np.float32) for l in lay)/255
    sh=np.clip((yy-b[1])/(b[3]-b[1]),0,1);tone=(C('FFE3A0')*(1-sh)[...,None]+C('E39A34')*sh[...,None])
    bandg=.82+.45*np.exp(-(((xx*.9+yy*.55)-(W*.62+cy*Z*.2))/(150*Z))**2)
    body=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.5*Z)
    im=im*(1-.55*body[...,None])+body[...,None]*C('7A4A12')*.42
    e=(g*bandg)[...,None]*tone*1.02;sm=cv2.resize(np.clip(g,0,3),(W//4,H//4),interpolation=cv2.INTER_AREA)
    for s,k,c in((3,.30,'FFD27A'),(12,.26,'FFB648'),(45,.22,'D98A2B'),(120,.18,'A87024')):e+=cv2.resize(cv2.GaussianBlur(sm,(0,0),s*Z/4),(W,H),interpolation=cv2.INTER_CUBIC)[...,None]*C(c)*k
    # parlayan kivilcimlar
    fl=np.zeros((H,W),np.float32)
    for k in R.choice(len(xs),46,p=p):
        X,Y=int(xs[k]),int(ys[k]);q=int(R.uniform(9,30)*Z);x0,x1,y0,y1=max(0,X-q),min(W,X+q),max(0,Y-q),min(H,Y+q);u=np.abs(xx[y0:y1,x0:x1]-X)/q;v=np.abs(yy[y0:y1,x0:x1]-Y)/q
        fl[y0:y1,x0:x1]+=np.clip(1-u,0,1)**2*np.exp(-(v*q/(1.0*Z))**2)+np.clip(1-v,0,1)**2*np.exp(-(u*q/(1.0*Z))**2)+np.exp(-(u*u+v*v)*40)
    e+=fl[...,None]*C('FFF3CF')*1.1
    # netlik disi buyuk toz
    for _ in range(95):
        q0=abs(R.normal(0,1));rr=R.uniform(4,26)*Z;X=int(R.uniform(0,W));Y=int((cy+R.normal(60,330))*Z);q=int(rr+4);x0,x1,y0,y1=max(0,X-q),min(W,X+q),max(0,Y-q),min(H,Y+q)
        if x0>=x1 or y0>=y1:continue
        dd=np.hypot(xx[y0:y1,x0:x1]-X,yy[y0:y1,x0:x1]-Y);e[y0:y1,x0:x1]+=(np.clip((rr-dd)/(rr*.35),0,1))[...,None]*C('FFC765')*R.uniform(.05,.20)
    im=1-np.exp(-(im+e)*1.4);im+=R.normal(0,.011,(H,W,1)).astype(np.float32);cv2.imwrite(f'bg-{n}.jpg',(np.clip(im,0,1)[...,::-1]*255).astype('uint8'),[1,95])
{'post':lambda:mk('post',1350,345,420),'story':lambda:mk('story',1920,600,420)}[sys.argv[1]]()
