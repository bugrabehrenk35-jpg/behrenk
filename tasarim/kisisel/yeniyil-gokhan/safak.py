import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
F='../../fontlar-gecici/Montserrat-900.ttf';Z=2;W=1080*Z
C=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)/255
def mk(name,Hh,hor,total):
    H=Hh*Z;R=np.random.default_rng(4);hz=hor*Z
    # rakam olculeri
    fs=100;f=ImageFont.truetype(F,fs);b=[f.getbbox(c) for c in '227'];hh=b[0][3]-b[0][1];gap=.07*hh
    wd=[x[2]-x[0] for x in b];k=total*Z/(sum(wd)+hh*1.03+3*gap)
    f=ImageFont.truetype(F,round(fs*k));L=Image.new('L',(W,H),0);d=ImageDraw.Draw(L)
    bx=[f.getbbox(c) for c in '227'];hh=bx[0][3]-bx[0][1];gap=.07*hh;x=(W-(sum(q[2]-q[0] for q in bx)+hh*1.03+3*gap))/2
    def put(c,q,x):d.text((x-q[0],hz-q[3]),c,font=f,fill=255);return x+q[2]-q[0]+gap
    x=put('2',bx[0],x);r=hh*.515;sx=x+r;sy=hz-hh/2;x+=2*r+gap;x=put('2',bx[1],x);x=put('7',bx[2],x)
    dg=np.asarray(L,np.float32)/255
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    st=[(0,'0E1C3D'),(.34,'2B3765'),(.6,'8A5478'),(.8,'E07F62'),(.93,'F9B567'),(1,'FFD890')]
    t=np.clip(yy[:,0]/hz,0,1);sky=np.stack([np.interp(t,[a for a,_ in st],[C(c)[i] for _,c in st]) for i in range(3)],1)
    im=np.repeat(sky[:,None],W,1).astype(np.float32)
    # ince bulut seritleri
    n=np.zeros((H,W),np.float32)
    for o in range(4):n+=cv2.resize(R.normal(0,1,(26*2**o,3*2**o)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.55**o
    cl=np.clip((n-.45)/1.5,0,1)*np.exp(-((yy/hz-.7)/.24)**2);im=im*(1-cl[...,None]*.42)+C('FFC79A')*cl[...,None]*.42
    di=np.hypot(xx-sx,yy-sy)/r
    g1=((np.exp(-(di/2.1)**2)*.55)[...,None]*C('FF9A4A'));g2=((np.exp(-(di/1.32)**4)*.5)[...,None]*C('FFC27A'))
    im=1-(1-np.clip(im,0,1))*(1-g1)*(1-g2)
    sun=np.clip((r-np.hypot(xx-sx,yy-sy))/2+.5,0,1);v=np.clip((yy-sy+r)/(2*r),0,1)[...,None]
    sc=C('FFFBEA')*(1-v)+C('FFE9A8')*v
    im=im*(1-sun[...,None])+sc*sun[...,None]
    ws=np.clip(im*(1-dg[...,None])+(im*.45+C('FFE6CC')*.55)*dg[...,None],0,1)
    im=np.clip(im*(1-dg[...,None])+dg[...,None],0,1)
    # deniz: gercek dalgali yansima
    hd=H-hz;Y=np.arange(hd,dtype=np.float32)[:,None];p=Y/hd
    w=np.zeros((hd,W),np.float32)
    for o,(sy0,sx0,am) in enumerate(((150,9,1),(260,20,.7),(420,44,.45))):
        g=R.normal(0,1,(sy0,sx0)).astype(np.float32);q=cv2.resize(g,(W,hd),interpolation=cv2.INTER_CUBIC)
        # uzakta sik, yakinda genis dalga
        my=np.repeat((p**.55*(hd-1)),W,1).astype(np.float32);w+=cv2.remap(q,np.repeat(np.arange(W,dtype=np.float32)[None],hd,0),my,cv2.INTER_LINEAR)*am
    mx=(np.arange(W,dtype=np.float32)[None]+w*(3+46*p)*Z/2).astype(np.float32)
    my=(hz-1-Y*1.0+w*(3+60*p)*Z/2);my=np.clip(my,0,hz-1).astype(np.float32)
    rf=cv2.remap(cv2.GaussianBlur(ws,(0,0),2.2*Z),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    fr=np.clip(.80-.62*p**.6,0,1)[...,None];sea=rf*fr*C('F2D3D0')+C('1A1C40')*(1-fr)*.8
    gl=np.exp(-((np.arange(W)[None]-sx)/(r*(.55+1.1*p)))**2)*np.clip(w*.8-.25,0,1)*np.clip(1-p*1.35,0,1)
    sea+=gl[...,None]*C('FFDFA8')*.62
    sea=sea*(1-np.clip((p-.38)/.4,0,1)[...,None]*.55)+C('0A1630')*np.clip((p-.38)/.4,0,1)[...,None]*.55
    im[hz:]=sea
    im+=R.normal(0,.014,(H,W,1)).astype(np.float32)
    cv2.imwrite(name,(np.clip(im,0,1)[...,::-1]*255).astype('uint8'),[1,95]);print(name,hh/Z,(hz-hh)/Z)
mk('bg-post.jpg',1350,800,960);mk('bg-story.jpg',1920,1130,960)
