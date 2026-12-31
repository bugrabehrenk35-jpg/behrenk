import numpy as np,cv2,math
Z=2;W=1080*Z
C=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)/255
def arc(cx,cy,rx,ry,a,b,n=60):
    t=np.radians(np.linspace(a,b,n));return np.stack([cx+rx*np.cos(t),cy+ry*np.sin(t)],1)
def bez(p0,p1,p2,p3,n=60):
    t=np.linspace(0,1,n)[:,None];return (1-t)**3*np.array(p0)+3*(1-t)**2*t*np.array(p1)+3*(1-t)*t*t*np.array(p2)+t**3*np.array(p3)
G={'2':[np.vstack([arc(.31,.29,.29,.28,-168,12),bez((.594,.348),(.55,.56),(.2,.74),(.02,.985))]),bez((.02,.985),(.2,.96),(.42,1.0),(.64,.97))],
'0':[arc(.31,.5,.31,.49,-105,262,140)],
'7':[bez((.0,.03),(.2,.05),(.42,.0),(.64,.02)),bez((.64,.02),(.5,.3),(.34,.62),(.25,.99))]}
def res(p,step):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];s=np.arange(0,d[-1],step);return np.stack([np.interp(s,d,p[:,0]),np.interp(s,d,p[:,1])],1)
def mk(name,Hh,top,h,hz):
    H=Hh*Z;R=np.random.default_rng(12);h*=Z;yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    # gece zemini
    t=yy/H;im=np.repeat(np.repeat(C('070A16')[None,None],H,0),W,1)
    im=im+np.exp(-((yy-hz*Z)/(230*Z))**2)[...,None]*C('4A1A24')*.55+np.exp(-((yy-(top*Z+h/2))/(330*Z))**2-((xx-W/2)/(620*Z))**2)[...,None]*C('5A2C12')*.42
    # bulanik sahil isiklari (bokeh) ve sudaki izleri
    cols=[C('FFB65C'),C('FFD59A'),C('FF8A3C'),C('F03A3E'),C('FFE9CF')]
    bk=np.zeros((H,W,3),np.float32)
    for r0,r1,n,sp,a in((9,17,70,20,.34),(20,36,46,46,.2),(42,66,20,90,.12)):
        for _ in range(n):
            r=R.uniform(r0,r1)*Z;x=R.uniform(-20,1100)*Z;y=(hz-abs(R.normal(0,sp))-r1*.5)*Z;c=cols[R.choice(5,p=[.34,.26,.17,.13,.10])];b=a*R.uniform(.5,1.35)
            q=int(r+4);X,Y=int(x),int(y);x0,x1,y0,y1=max(0,X-q),min(W,X+q),max(0,Y-q),min(H,Y+q)
            if x0>=x1:continue
            d=np.hypot(xx[y0:y1,x0:x1]-X,yy[y0:y1,x0:x1]-Y);m=np.clip((r-d)/2.5+.5,0,1)*(.72+.42*(d/r)**6)
            bk[y0:y1,x0:x1]+=m[...,None]*c*b
    h0=hz*Z;hd=H-h0;Y=np.arange(hd,dtype=np.float32)[:,None];p=Y/hd
    w=np.zeros((hd,W),np.float32)
    for sy,sx,am in((120,8,1),(230,18,.7),(380,40,.5)):
        q=cv2.resize(R.normal(0,1,(sy,sx)).astype(np.float32),(W,hd),interpolation=cv2.INTER_CUBIC);w+=cv2.remap(q,np.repeat(np.arange(W,dtype=np.float32)[None],hd,0),np.repeat(p**.6*(hd-1),W,1).astype(np.float32),cv2.INTER_LINEAR)*am
    im+=bk;src=cv2.blur(im,(9,90*Z//2))
    mx=(np.arange(W,dtype=np.float32)[None]+w*(5+30*p)).astype(np.float32);my=np.clip(h0-1-Y*.62+w*(10+80*p),0,h0-1).astype(np.float32)
    rf=cv2.remap(src,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);im[h0:]=rf*(.95*np.clip(1-p*1.05,0,1)**.8)[...,None]+C('05070F')*.9
    # maytap
    tot=3.06*h;x=(W-tot)/2;core=np.zeros((H,W),np.uint8);NL=14;lay=[np.zeros((H,W),np.uint8) for _ in range(NL)];hot=np.zeros((H,W),np.uint8);i=0
    for ch in '2027':
        for st in G[ch]:
            P=res(st*[h,h]+[x,top*Z],1.6*Z)
            for a,b in zip(P[:-1],P[1:]):
                cv2.line(core,tuple(np.int32(a*8)),tuple(np.int32(b*8)),255,int(R.uniform(3.2,5.6)*Z),cv2.LINE_AA,3)
            for a in P:
                for _ in range(R.poisson(13)):
                    th=R.uniform(0,2*math.pi);L=min(R.exponential(15)+3,95)*Z;s0=R.uniform(0,.55)*L;u=np.array([math.cos(th),math.sin(th)])
                    q0=a+u*s0;q1=a+u*L*.8+[0,.0016*L*L/Z];q2=a+u*L+[0,.0030*L*L/Z]
                    v=int(np.clip(R.uniform(70,255)*(1-L/(125*Z)),30,255));l=lay[i%NL];i+=1;tk=1 if R.random()<.72 else 2
                    cv2.polylines(l,[np.int32(np.array([q0,q1,q2])*8)],False,v,tk,cv2.LINE_AA,3)
                    if R.random()<.05:cv2.circle(hot,tuple(np.int32(q2*8)),int(R.uniform(1,2.4)*Z*8),255,-1,cv2.LINE_AA,3)
        x+=(.62+.193)*h
    sp=sum(l.astype(np.float32) for l in lay)/255;co=core.astype(np.float32)/255;ho=hot.astype(np.float32)/255
    dist=cv2.GaussianBlur(co,(0,0),13*Z);dist/=dist.max()
    e=sp[...,None]*(C('FF8A2E')*(1-dist[...,None])+C('FFD890')*dist[...,None])*.95+ho[...,None]*C('FFE2A8')*1.1
    e+=cv2.GaussianBlur(co,(0,0),1.6*Z)[...,None]*C('FFF4DC')*2.6
    for s,k,c in((5,.95,'FFC46A'),(16,.75,'FF9838'),(55,.55,'E8601E'),(130,.35,'A83A1C')):e+=cv2.GaussianBlur(co+sp*.25,(0,0),s*Z)[...,None]*C(c)*k
    im=im+e;im[h0:]+=cv2.GaussianBlur(np.maximum(w-.7,0),(0,0),2)[...,None]*C('FF9A4A')*.16*np.clip(1-p*1.6,0,1)[...,None]*np.exp(-((xx[h0:]-W/2)/(360*Z))**2)[...,None]
    im=1-np.exp(-im*1.35);im+=R.normal(0,.012,(H,W,1)).astype(np.float32)
    cv2.imwrite(name,(np.clip(im,0,1)[...,::-1]*255).astype('uint8'),[1,95]);print(name,i)
import sys
mk('bg-post.jpg',1350,130,308,985);mk('bg-story.jpg',1920,330,308,1390)
