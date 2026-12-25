import sys,numpy as np
from PIL import Image,ImageFilter
S=sys.argv[1]
a=Image.blend(Image.open(S+'l4.png').convert('RGB'),Image.open(S+'sr.png').convert('RGB'),.6)
m=Image.open(S+'mask.png').convert('L').resize(a.size,Image.LANCZOS).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(2))
g=np.asarray(a.convert('L')).astype('uint8')
import cv2
o_=cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((21,21),np.uint8));t=((g.astype(int)-o_>38)&(cv2.medianBlur(g,51)<75)).astype('uint8')
n,lb,stt,_=cv2.connectedComponentsWithStats(t);k=np.zeros_like(t)
for i in range(1,n):
    x,y,w,h,ar=stt[i]
    if y>1500 and x>1150 and w<30 and h<30:k[lb==i]=1
print('leke',k.sum());g=cv2.inpaint(g,cv2.dilate(k,np.ones((9,9),np.uint8)),7,cv2.INPAINT_TELEA).astype(float)/255;g=np.clip((g-.09)/.8,0,1)**.95
d,l=np.array([26,20,18.]),np.array([250,240,224.])
rgb=(d+(l-d)*g[...,None]).clip(0,255).astype('uint8')
o=Image.fromarray(np.dstack([rgb,np.asarray(m)]),'RGBA').crop((0,0,1716,2280));o.save('inonu.png')
T='''<!doctype html><html lang="tr"><meta charset="utf-8"><title>İsmet İnönü, 25 Aralık</title><style>
@font-face{font-family:LG;src:url(../../fontlar-gecici/X-LeagueGothic400-latin.woff2)}
@font-face{font-family:LG;src:url(../../fontlar-gecici/X-LeagueGothic400-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-02AF}
@font-face{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin.woff2)}
@font-face{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-02AF}
@font-face{font-family:YT;src:url(../../fontlar-gecici/Yellowtail.ttf)}@font-face{font-family:O5;src:url(../../fontlar-gecici/Oswald-500.ttf)}@font-face{font-family:O7;src:url(../../fontlar-gecici/Oswald-700.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%(H)spx;position:relative;overflow:hidden;background:#E6DAC6;color:#2A2221;font-family:Ox}
.p{position:absolute;right:0;bottom:%(B)spx;width:%(W)spx;display:block}
.s{position:absolute;left:60px;top:%(st)spx}.s p{font-size:%(sf)spx;line-height:1.32}
.s h1{font:%(q)spx/1.13 LG;margin-top:18px;white-space:nowrap}.s h1 b{font-weight:400;color:#C4161D}
.s .k{margin-top:26px;font-size:%(kf)spx}
.b{position:absolute;left:0;right:0;bottom:0;height:%(B)spx;background:#EC1E27;color:#fff}
%(X)s
.imza{display:flex;align-items:center;gap:24px;zoom:%(z)s}
.lg{display:flex;flex-direction:column;align-items:center}.lg img{height:74px}.lg span{margin-top:12px;font:21px/1 O7;letter-spacing:.32em;padding-left:.32em}
.ay{width:2px;height:96px;background:rgba(255,255,255,.55)}
.ad2{display:flex;flex-direction:column;align-items:center}.ad2 .g{font:52px/.9 YT}.ad2 .u{font:46px/1 O7;letter-spacing:.06em;margin-top:4px}.ad2 .tt{font:500 16px/1 O5;letter-spacing:.13em;margin-top:8px}
</style><body>
<img class="p" src="inonu.png" alt="İsmet İnönü">
<div class="s"><p>“Siz orada yalnız<br>düşmanı değil,</p><h1>MİLLETİN<br>MAKÛS<br>TALİHİNİ DE<br><b>YENDİNİZ.”</b></h1><p class="k">Mustafa Kemal’den<br>İsmet Paşa’ya<br>1 Nisan 1921</p></div>
<div class="b"><div class="n"><h2>İsmet İnönü</h2><p>1884-1973</p><p>Vefatının 53. yılında saygıyla</p></div>
<div class="imza"><div class="lg"><img src="logo-beyaz.png" alt="Yeni Parti"><span>DİDİM</span></div><span class="ay"></span><div class="ad2"><span class="g">Gökhan</span><span class="u">UZMAN</span><span class="tt">YENİ PARTİ DİDİM İLÇE BAŞKANI</span></div></div></div>
</body></html>'''
open('post.html','w').write(T%dict(H=1350,B=236,W=815,st=70,sf=42,q=140,kf=31,z='.9',X='.b{display:flex;align-items:center;justify-content:space-between;padding:0 60px}.n h2{font-size:64px;line-height:1.1}.n p{font-size:31px;line-height:1.35}'))
open('story.html','w').write(T%dict(H=1920,B=520,W=860,st=262,sf=45,q=138,kf=34,z='1.08',X='.b{text-align:center;padding-top:44px}.n h2{font-size:84px;line-height:1.1}.n p{font-size:38px;line-height:1.35}.imza{justify-content:center;margin-top:34px}'))
