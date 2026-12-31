import numpy as np,cv2,subprocess,sys
from skimage.morphology import skeletonize
S='/tmp/claude-0/s/316143371650/scratchpad/';Z=2;W=1080*Z;K='/home/user/behrenk/tasarim/fontlar-gecici/'
C=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)/255
def text(n,Hh,css,t):
    open(S+n+'.html','w').write(f'<meta charset=utf-8><style>@font-face{{font-family:P;src:url({K}CaveatBrush-latin.woff2)}}@font-face{{font-family:M;src:url({K}Montserrat-900.ttf)}}*{{margin:0}}body{{background:#000;color:#fff;width:1080px;height:{Hh}px;overflow:hidden;position:relative}}div{{position:absolute;left:0;right:0;text-align:center;white-space:nowrap;line-height:1.4;{css}}}</style><div>{t}</div>')
    subprocess.run(['node','../../render.mjs',S+n+'.html',S+n+'.png','1080',str(Hh),'',str(Z)],check=True);return cv2.imread(S+n+'.png',0)
def dist(line):return cv2.distanceTransform(255-line,cv2.DIST_L2,5)
def mk(n,Hh,y1,y2):
    H=Hh*Z;R=np.random.default_rng(6);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    # 2027: kose yuvarlatilmis dis hat
    a=text(f'na-{n}',Hh,f'top:{y1}px;font:372px/1.4 M;letter-spacing:.015em','2027').astype(np.float32)/255
    a=(cv2.GaussianBlur(a,(0,0),7*Z)>.5).astype(np.uint8);l1=np.zeros((H,W),np.uint8);cs,_=cv2.findContours(a,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    for c in cs:
        p=c[:,0].astype(np.float32);k=9*Z;ker=np.hanning(2*k+1);ker/=ker.sum();p=np.stack([np.convolve(np.r_[p[-k:,i],p[:,i],p[:k,i]],ker,'valid') for i in(0,1)],1)
        cv2.polylines(l1,[np.int32(p*8)],True,255,2,cv2.LINE_AA,3)
    # el yazisi: orta hat
    b=text(f'nb-{n}',Hh,f'top:{y2}px;font:210px/1.4 P;letter-spacing:.02em','güzel olacak').astype(np.float32)/255
    b=(cv2.GaussianBlur(b,(0,0),2.6*Z)>.5).astype(np.uint8);nk,lb,stt,cen=cv2.connectedComponentsWithStats(b);dots=[cen[i] for i in range(1,nk) if stt[i,4]<(40*Z)**2 and stt[i,3]<44*Z]
    for i in range(1,nk):
        if stt[i,4]<(40*Z)**2 and stt[i,3]<44*Z:b[lb==i]=0
    print(n,'nokta',len(dots))
    q=cv2.resize((b>0).astype(np.uint8),(1080,Hh),interpolation=cv2.INTER_AREA);sk=skeletonize(q>0).astype(np.uint8)*255
    s2=cv2.GaussianBlur(cv2.resize(sk,(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32),(0,0),3.2*Z);s2/=s2.max();l2=(skeletonize(s2>.2)*255).astype(np.uint8)
    for p in dots:cv2.line(l2,(int(p[0]-2*Z),int(p[1]+4*Z)),(int(p[0]+2*Z),int(p[1]-4*Z)),255,2)
    D=[dist((l1>120).astype(np.uint8)*255),dist(l2)];rad=[6.2*Z,5.6*Z];col=[(C('FF1E28'),C('FFB9AE')),(C('FFB45C'),C('FFF6E0'))]
    # tugla duvar: yukseklik + renk
    bh,bw=50*Z,132*Z;row=np.floor(yy/bh);wob=cv2.resize(R.normal(0,1,(H//(30*Z),W//(30*Z))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*1.3*Z
    u=xx+(row%2)*bw/2;bx=np.floor(u/bw);fx=u-bx*bw+wob;fy=yy-row*bh+np.roll(wob,40,1)
    e=np.minimum(np.minimum(fx,bw-fx),np.minimum(fy,bh-fy))/Z;hgt=np.clip((e-2.6)/4.5,0,1);hgt=hgt*hgt*(3-2*hgt)
    tb=R.uniform(.62,1.25,(64,64)).astype(np.float32);tr=R.uniform(-.05,.05,(64,64)).astype(np.float32);bi,ri=bx.astype(int)%64,row.astype(int)%64
    n1=cv2.GaussianBlur(R.normal(0,1,(H,W)).astype(np.float32),(0,0),1.2*Z);n1/=n1.std();n2=cv2.GaussianBlur(R.normal(0,1,(H,W)).astype(np.float32),(0,0),6*Z);n2/=n2.std()
    alb=C('8C5A4C')[None,None]*(tb[ri,bi]+.08*n1+.09*n2)[...,None];alb[...,0]+=tr[ri,bi];mor=C('6E6560')*(1+.10*n1+.06*n2)[...,None];alb=mor*(1-hgt[...,None])+alb*hgt[...,None]
    hh=hgt*3.2*Z+n1*.42*Z+n2*.5*Z;gx=cv2.Sobel(hh,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(hh,cv2.CV_32F,0,1,ksize=3)/8
    lit=np.repeat(np.repeat((C('1A2038')*.30)[None,None],H,0),W,1)*(1-.35*gy)[...,None]
    tubes=[]
    for d,r,(c,_),pw in zip(D,rad,col,(.62,.8)):
        t=np.clip((r-d)/Z+.5,0,1).astype(np.float32);tubes.append(t);small=cv2.resize(t,(W//4,H//4),interpolation=cv2.INTER_AREA);L=0
        for s,k in((9,.34),(24,.62),(62,.85),(150,.75)):L=L+cv2.GaussianBlur(small,(0,0),s*Z/4,borderType=cv2.BORDER_CONSTANT)*k*(s/14)**.55
        L=cv2.resize(L,(W,H),interpolation=cv2.INTER_CUBIC);sm=cv2.GaussianBlur(cv2.resize(L,(W//4,H//4)),(0,0),4)
        lx=cv2.resize(cv2.Sobel(sm,cv2.CV_32F,1,0,ksize=3),(W,H));ly=cv2.resize(cv2.Sobel(sm,cv2.CV_32F,0,1,ksize=3),(W,H));m=np.hypot(lx,ly)+.02
        sh=np.clip(1-1.15*(gx*lx/m+gy*ly/m),.15,2.1);lit+=(L*sh)[...,None]*c*3.6*pw
    ao=.55+.45*np.clip(hgt+.25,0,1);im=alb*lit*ao[...,None]
    # tupun duvara dusen ince golgesi + tutucular
    for t in tubes:im*=(1-.38*cv2.GaussianBlur(np.roll(t,(7*Z,3*Z),(0,1)),(0,0),2.2*Z))[...,None]
    for l,step in((l1,900),(l2,420)):
        ys,xs=np.nonzero(l>120);P=[]
        for k in R.permutation(len(xs))[:4000]:
            if all((xs[k]-p)**2+(ys[k]-o)**2>(95*Z)**2 for p,o in P):P.append((int(xs[k]),int(ys[k])))
        for p,o in P:cv2.circle(im,(p,o),8*Z,(.05,.04,.045),-1,cv2.LINE_AA)
    # tup
    for d,r,(c,h),t in zip(D,rad,col,tubes):
        k=np.clip(d/r,0,1);core=np.clip(1-(k/.74)**2.4,0,1)[...,None];tb_=(c*1.25)*(1-core)+h*1.9*core;tb_*=(1-.35*np.clip((k-.8)/.2,0,1))[...,None]
        im=im*(1-t[...,None])+tb_*t[...,None]
        for s,g in((3,.30),(9,.26),(26,.20),(80,.12)):
            q=cv2.resize(cv2.GaussianBlur(cv2.resize(t,(W//2,H//2)),(0,0),s*Z/2),(W,H));im+=q[...,None]*c*g*(s/6)**.5
    f=np.clip((yy/Z-(Hh-430))/330,0,1)[...,None]*.72;im=im*(1-f)+C('07070C')*f
    im=1-np.exp(-im*1.55);im+=R.normal(0,.013,(H,W,1)).astype(np.float32)
    cv2.imwrite(f'bg-{n}.jpg',(np.clip(im,0,1)[...,::-1]*255).astype('uint8'),[1,95])
{'post':lambda:mk('post',1350,60,456),'story':lambda:mk('story',1920,300,704)}[sys.argv[1]]()
