import sys,numpy as np
from PIL import Image,ImageFilter
S=sys.argv[1]
a=np.asarray(Image.open(S+'src.png').convert('L')).astype(float)
m=np.asarray(Image.open(S+'mask.png').convert('L').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))).astype(float)/255
g=np.clip((a-14)*1.04,0,255)
f=np.ones(1688);f[1440:1650]=(1+np.cos(np.linspace(0,np.pi,210)))/2;f[1650:]=0
g=22+(g-22)*np.where(np.arange(1688)<1440,1,f)[:,None]
g=np.clip(g,22,255)
Image.fromarray(np.dstack([g,g*.99,g*.985,m*255]).clip(0,255).astype('uint8'),'RGBA').save('inonu.png')
T='''<!doctype html><html lang="tr"><meta charset="utf-8"><title>İsmet İnönü, Buğra Behrenk</title><style>
@font-face{font-family:AN;src:url(../../fontlar-gecici/Anton-latin.woff2)}
@font-face{font-family:AN;src:url(../../fontlar-gecici/Anton-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-02AF}
@font-face{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin.woff2)}
@font-face{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-02AF}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%(H)spx;position:relative;overflow:hidden;background:#EC1E27;color:#fff;font-family:Ox}
.h{position:absolute;left:56px;white-space:nowrap;font-family:AN;line-height:1;transform-origin:0 0}
.t{position:absolute;left:0;right:0;bottom:0;top:%(b)spx;background:#161616}
.p{position:absolute;right:0;top:%(y)spx;width:%(w)spx}
.c{position:absolute;left:60px;top:%(cy)spx}.c h2{font-size:%(c1)spx;line-height:1.24}.c h3{font-size:%(c2)spx;line-height:1.3;margin-top:%(m)spx}.c p{font-size:%(c3)spx;line-height:1.35}
.i{position:absolute;left:60px;bottom:%(ib)spx;display:flex;align-items:center;gap:%(ig)spx}.i .l{height:%(il)spx}.i .im{width:%(iw)spx}.ay{width:2px;height:calc(%(il)spx*.86);background:rgba(255,255,255,.5)}
</style><body>
<div class="h" id="a" style="top:%(h1)spx">YENİ BİR</div><div class="h" id="b" style="top:%(h2)spx">DÜNYA KURULUR</div>
<div class="t"></div><img class="p" src="inonu.png" alt="İsmet İnönü">
<div class="c"><h2>Türkiye de<br>bu dünyada<br>yerini bulur.</h2><h3>İsmet İnönü</h3><p>Nisan 1964</p><p style="margin-top:%(m)spx">Vefatının<br>53. yılında<br>saygıyla</p></div>
<div class="i"><img class="l" src="logo-beyaz.png" alt="Yeni Gençlik Didim"><span class="ay"></span><img class="im" src="imza-beyaz.png" alt="Buğra Behrenk"></div>
<script>document.fonts.ready.then(()=>{for(const i of['a','b']){const e=document.getElementById(i);e.style.fontSize='100px';e.style.fontSize=100*(i=='a'?%(w1)s:968)/e.offsetWidth+'px'}})</script>
</body></html>'''
def y(n,H,y0,s,**k):
    open(n,'w').write(T%dict(H=H,y=y0,w=round(1280*s),b=round(y0+1432*s),**k))
y('post.html',1350,472,.47,cy=575,c1=58,c2=42,c3=33,m=26,h1=70,h2=330,w1=726,ib=30,ig=26,il=112,iw=200)
y('story.html',1920,745,.56,cy=930,c1=64,c2=47,c3=38,m=40,h1=245,h2=586,w1=968,ib=112,ig=34,il=146,iw=262)
