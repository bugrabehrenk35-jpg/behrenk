import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
Z=2;W=1080*Z;F='../../../fontlar-gecici/Montserrat-900.ttf'
C=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)/255
def mk(name,Hh,top,cap):
    H=Hh*Z;R=np.random.default_rng(2);f=ImageFont.truetype(F,round(cap*Z/.7));B={c:f.getbbox(c) for c in '207'}
    gx,gy=26*Z,34*Z;hh=B['7'][3]-B['7'][1]
    cols=[max(B['2'][2]-B['2'][0],0),max(B[c][2]-B[c][0] for c in '07')]
    x0=(W-cols[0]-cols[1]-gx)//2;ms=[]
    for r,row in enumerate(('20','27')):
        for k,c in enumerate(row):
            L=Image.new('L',(W,H),0);b=B[c];xc=x0+(cols[0]+gx if k else 0)+(cols[k]-(b[2]-b[0]))//2
            ImageDraw.Draw(L).text((xc-b[0],top*Z+r*(hh+gy)+hh-b[3]),c,font=f,fill=255);ms.append(np.asarray(L,np.float32)/255)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    lit=1.0-.075*np.clip((xx/W*.55+yy/H*.75),0,1.3)
    fib=cv2.GaussianBlur(R.normal(0,1,(H,W)).astype(np.float32),(0,0),1.1*Z);gx1=fib-np.roll(fib,(2,2),(0,1))
    lit+=np.clip(gx1,-1,1)*.03+R.normal(0,.006,(H,W)).astype(np.float32)
    im=C('F7F4EF')*lit[...,None]
    al=np.clip(sum(ms),0,1)
    # dusen golge: yakin keskin, uzak yumusak
    sh=np.zeros((H,W),np.float32);N=26
    for i in range(1,N+1):
        d=i*2.5*Z;s=cv2.warpAffine(al,np.float32([[1,0,d],[0,1,d*1.05]]),(W,H));s=cv2.GaussianBlur(s,(0,0),(1.2+i*.62)*Z);sh=np.maximum(sh,s*(1-(i/N)**1.3)*.7)
    amb=cv2.GaussianBlur(al,(0,0),16*Z)*.16
    im*=(1-(sh+amb)[...,None]*(1-C('5A4B50')))
    for i,m in enumerate(ms):
        col=C('EC1E27') if i==3 else C('FFFDFA')
        # yuvarlatilmis kenar isigi
        h=cv2.GaussianBlur(m,(0,0),1.3*Z);nx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3);ny=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3);e=(nx+ny)*Z*1.3
        face=1.0-.03*np.clip((yy-top*Z)/(2*hh),0,1)+np.clip(gx1,-1,1)*.022
        c=col*face[...,None];c=c+np.clip(e,0,1)[...,None]*(1-c)*.4;c=c*(1-np.clip(-e,0,1)[...,None]*(.42 if i==3 else .24))
        im=im*(1-m[...,None])+c*m[...,None]
    cv2.imwrite(name,(np.clip(im,0,1)[...,::-1]*255).astype('uint8'),[1,95]);print(name,(top*Z+2*hh+gy)/Z)
mk('bg-post.jpg',1350,84,350);mk('bg-story.jpg',1920,260,430)
