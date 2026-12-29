import cv2,numpy as np,math
K='/tmp/claude-0/s/316143371650/scratchpad/kuba/'
R=np.random.default_rng(5);Z=2;W,H=1080*Z,1920*Z
SX,SY,SR=540*Z,880*Z,250*Z
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
d=np.hypot(xx-SX,yy-SY)/Z
C=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)],np.float32)/255
v=np.clip(yy/(1300*Z),0,1)[...,None]
im=C('1E0410')*(1-v)+C('7A1020')*v
im+=np.exp(-(d/330)**2)[...,None]*C('C8242F')*.42+np.exp(-(d/620)**1.6)[...,None]*C('8E1524')*.35
# sehir
a=cv2.imread(K+'dji.jpg');m=cv2.imread(K+'hm.png',0)
k,lb,q,_=cv2.connectedComponentsWithStats((m<128).astype('uint8'))   # delikleri kapat
for i in range(1,k):
    if q[i,1]>0:m[lb==i]=255
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
x0,x1=800,1840;a=a[400:,x0:x1];m=m[400:,x0:x1];s=W/a.shape[1];z=(W,int(a.shape[0]*s))
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);g=cv2.createCLAHE(2.6,(6,6)).apply(g);g=cv2.resize(g,z,interpolation=cv2.INTER_LANCZOS4)
g=cv2.addWeighted(g,1.6,cv2.GaussianBlur(g,(0,0),3),-.6,0);m=cv2.GaussianBlur(cv2.erode(cv2.resize(m,z,interpolation=cv2.INTER_CUBIC),np.ones((5,5),np.uint8)),(0,0),1.3)
top=H-z[1]-0;print('silüet y',top/Z, 'yükseklik',z[1]/Z)
t=np.clip((g/255.-.2)/.62,0,1).astype(np.float32)**1.5
dd=d[top:];light=np.exp(-((dd-250)/430)**2)
c=C('040B20')+t[...,None]*(C('2C5F96')*.55+light[...,None]*C('F3DDD0')*.95)
# denizde yansima
hz=(522-400)*s;yr=yy[top:]-top
sea=np.clip((yr-hz*1.35)/(40*Z),0,1)
n=cv2.resize(R.normal(0,1,(z[1]//5,W//46)).astype(np.float32),z,interpolation=cv2.INTER_CUBIC)
wd=(70+(yr-hz)/Z*.22)*Z
col=np.exp(-((xx[top:]-SX)/np.maximum(wd,1))**2)*np.clip(n*.9+.35,0,1.3)*sea*np.clip(1-(yr-hz)/(620*Z),0,1)
blue=cv2.GaussianBlur(cv2.resize(((a[...,0].astype(int)-a[...,2])>12).astype(np.float32),z),(0,0),6)
c+= (col*blue)[...,None]*C('FFF3D6')*.85
al=(m/255.)[...,None].astype(np.float32);im[top:]=im[top:]*(1-al)+c*al
f=np.clip((yy-1500*Z)/(330*Z),0,1)[...,None]*.8;im=im*(1-f)+C('040B20')*f
# yildiz
p=np.array([[SX+(SR if k%2==0 else SR*.382)*math.sin(k*math.pi/5),SY-(SR if k%2==0 else SR*.382)*math.cos(k*math.pi/5)] for k in range(10)])
st=np.zeros((H,W),np.uint8);cv2.fillPoly(st,[np.round(p*8).astype(np.int32)],255,cv2.LINE_AA,3);st=st.astype(np.float32)/255
im+=(cv2.GaussianBlur(st,(0,0),26*Z)*.5+cv2.GaussianBlur(st,(0,0),7*Z)*.22)[...,None]*C('FF9A62')
im=im*(1-st[...,None])+C('FFF6E2')*st[...,None]
im+=R.normal(0,.028,(H,W,1)).astype(np.float32)
cv2.imwrite('gece.jpg',(np.clip(im,0,1)[...,::-1]*255).astype('uint8'),[1,95])
