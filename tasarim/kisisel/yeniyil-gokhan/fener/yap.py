import random,math,subprocess,sys,numpy as np,cv2
S='/tmp/claude-0/s/316143371650/scratchpad/'
FN='''@font-face{font-family:Ox;src:url(../../../fontlar-gecici/X-Oxygen700-latin.woff2)}@font-face{font-family:Ox;src:url(../../../fontlar-gecici/X-Oxygen700-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-02AF}
@font-face{font-family:YT;src:url(../../../fontlar-gecici/Yellowtail.ttf)}@font-face{font-family:O5;src:url(../../../fontlar-gecici/Oswald-500.ttf)}@font-face{font-family:O7;src:url(../../../fontlar-gecici/Oswald-700.ttf)}@font-face{font-family:M9;src:url(../../../fontlar-gecici/Montserrat-900.ttf)}'''
def lan(x,y,w,rot,op):
    h=w*1.28
    return f'''<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f})" opacity="{op:.2f}"><circle r="{w*1.7:.0f}" fill="url(#hal)"/>
<path d="M{-w*.40} {-h*.42}Q0 {-h*.66} {w*.40} {-h*.42}Q{w*.54} {-h*.1} {w*.36} {h*.46}Q0 {h*.54} {-w*.36} {h*.46}Q{-w*.54} {-h*.1} {-w*.40} {-h*.42}Z" fill="url(#lan)"/>
<path d="M{-w*.13} {-h*.53}Q{-w*.2} 0 {-w*.12} {h*.5}M{w*.13} {-h*.53}Q{w*.2} 0 {w*.12} {h*.5}" stroke="#b8400f" stroke-opacity=".35" stroke-width="{w*.022}" fill="none"/>
<ellipse cy="{h*.47}" rx="{w*.35}" ry="{w*.065}" fill="#7a2408"/><ellipse cy="{h*.455}" rx="{w*.17}" ry="{w*.06}" fill="#fff6cf"/></g>'''
def lanterns(H,hz,ty0,ty1,big):
    R=random.Random(21);P=[(x,y,w) for x,y,w in big];out=[]
    def ok(x,y,w):
        if ty0-w*.9<y<ty1+w*.9 and 98-w*.2<x<982+w*.2:return False
        return all(math.hypot(x-a,(y-b)*.8)>(w+c)*.78 for a,b,c in P)
    n=0
    for lo,hi,cnt in((46,66,11),(24,38,24),(10,18,60)):
        k=t=0
        while k<cnt and t<6000:
            t+=1;x=R.uniform(20,1060);y=R.uniform(40,hz-26);w=R.uniform(lo,hi)
            if lo>=24 and y>hz-110:continue
            if ok(x,y,w):P.append((x,y,w));k+=1
    P.sort(key=lambda q:q[2])
    return ''.join(lan(x,y,w,R.uniform(-7,7),min(1,.62+w/90)) for x,y,w in P)
def col(x,top,bot,w,cap=True):
    s=f'<rect x="{x-w*.74}" y="{bot-w*.2}" width="{w*1.48}" height="{w*.2}" rx="4" fill="url(#m)"/><rect x="{x-w*.62}" y="{bot-w*.42}" width="{w*1.24}" height="{w*.22}" rx="{w*.1}" fill="url(#m)"/><path d="M{x-w*.43} {top+w*.5}L{x+w*.43} {top+w*.5}L{x+w*.5} {bot-w*.4}L{x-w*.5} {bot-w*.4}Z" fill="url(#m)"/>'
    for i in range(1,8):
        t=i/8-.5;s+=f'<path d="M{x+t*w*.86} {top+w*.6}L{x+t*w} {bot-w*.46}" stroke="#4a2440" stroke-opacity=".42" stroke-width="{w*.035}"/>'
    for i in range(1,8):
        yy=top+w*.5+(bot-top-w)*i/8;s+=f'<path d="M{x-w*.48} {yy}H{x+w*.48}" stroke="#3a1a38" stroke-opacity=".35" stroke-width="2"/>'
    if cap:
        s+=f'<rect x="{x-w*.56}" y="{top+w*.17}" width="{w*1.12}" height="{w*.34}" fill="url(#m)"/>'
        for q in(-1,1):s+=f'<circle cx="{x+q*w*.58}" cy="{top+w*.38}" r="{w*.21}" fill="{"#ffc993" if q<0 else "#a9617a"}"/><circle cx="{x+q*w*.58}" cy="{top+w*.38}" r="{w*.1}" fill="none" stroke="#5a2c48" stroke-width="{w*.045}"/>'
        s+=f'<rect x="{x-w*.76}" y="{top}" width="{w*1.52}" height="{w*.18}" rx="2" fill="url(#m)"/>'
    return s
D='''<defs><radialGradient id="hal"><stop offset="0" stop-color="#ffb347" stop-opacity=".75"/><stop offset=".4" stop-color="#ff8a3a" stop-opacity=".28"/><stop offset="1" stop-color="#ff7a3a" stop-opacity="0"/></radialGradient>
<linearGradient id="lan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8531c"/><stop offset=".5" stop-color="#ff9a33"/><stop offset="1" stop-color="#ffe58a"/></linearGradient>
<linearGradient id="m" x1="0" x2="1"><stop offset="0" stop-color="#ffd9a6"/><stop offset=".35" stop-color="#f0a97e"/><stop offset="1" stop-color="#6d3558"/></linearGradient>
<linearGradient id="gr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a1c46"/><stop offset=".35" stop-color="#1b1238"/><stop offset="1" stop-color="#0f0c28"/></linearGradient></defs>'''
def rn(h,o,H,k):subprocess.run(['node','../../../render.mjs',h,o,'1080',str(H),'',str(k)],check=True)
def make(n,H,hz,g,T,ty,sz,ib,z,big,cols):
    R=random.Random(3);st=''.join(f'<circle cx="{R.uniform(0,1080):.0f}" cy="{R.uniform(0,hz*.5):.0f}" r="{R.uniform(.7,1.8):.1f}" fill="#fff" opacity="{R.uniform(.25,.8):.2f}"/>' for _ in range(110))
    open(f'gok-{n}.html','w').write(f'''<!doctype html><meta charset="utf-8"><style>*{{margin:0}}body{{width:1080px;height:{H}px;overflow:hidden;background:linear-gradient(#15113f 0,#33206b {hz*.3:.0f}px,#7b2d80 {hz*.55:.0f}px,#d9486f {hz*.78:.0f}px,#ff8a55 {hz*.92:.0f}px,#ffc46e {hz}px)}}</style><svg width="1080" height="{H}">{D}{st}{lanterns(H,hz,T[0],T[1],big)}</svg>''')
    rn(f'gok-{n}.html',S+f'g-{n}.png',H,2)
    a=cv2.imread(S+f'g-{n}.png')[:,:,:3].astype(np.float32);Z=2;h0=hz*Z;hd=H*Z-h0;W=1080*Z;N=np.random.default_rng(4)
    Y=np.arange(hd,dtype=np.float32)[:,None];p=Y/hd;w=np.zeros((hd,W),np.float32)
    for sy,sx,am in((190,12,1),(330,26,.7),(520,60,.5)):
        q=cv2.resize(N.normal(0,1,(sy,sx)).astype(np.float32),(W,hd),interpolation=cv2.INTER_CUBIC)
        w+=cv2.remap(q,np.repeat(np.arange(W,dtype=np.float32)[None],hd,0),np.repeat(p**.6*(hd-1),W,1).astype(np.float32),cv2.INTER_LINEAR)*am
    b=cv2.blur(a,(3,41));mx=(np.arange(W,dtype=np.float32)[None]+w*(4+34*p)).astype(np.float32);my=np.clip(h0-1-Y*1.9+w*(6+90*p),0,h0-1).astype(np.float32)
    r=cv2.remap(b,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    a[h0:]=r*(.86-.25*p)[...,None]+np.array([60,22,20],np.float32)*(.25*p)[...,None]
    a+=N.normal(0,2,a.shape[:2])[...,None];cv2.imwrite(f'bg-{n}.jpg',np.clip(a,0,255).astype('uint8'),[1,94])
    # karsi kiyi ve isiklari
    c=f'<path d="M0 {hz}V{hz-20}Q120 {hz-46} 260 {hz-26}T520 {hz-14}T760 {hz-30}T1080 {hz-22}V{hz}Z" fill="#43204f"/>'
    for _ in range(95):
        x=R.uniform(0,1080);c+=f'<circle cx="{x:.0f}" cy="{hz-R.uniform(2,13):.0f}" r="{R.uniform(1.2,2.4):.1f}" fill="{R.choice(["#ffe9a8","#ffd07a","#fff"])}"/>'
    gnd=f'<path d="M0 {g-8}Q150 {g-26} 330 {g+10}T640 {g+26}T900 {g-6}T1080 {g-16}V{H}H0Z" fill="url(#gr)"/>'
    open(n+'.html','w').write(f'''<!doctype html><html lang="tr"><meta charset="utf-8"><title>Hoş geldin 2027</title><style>{FN}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{H}px;position:relative;overflow:hidden;background:#15113f url(bg-{n}.jpg) 0 0/1080px {H}px;color:#fff;text-align:center}}svg{{position:absolute;left:0;top:0}}
.a{{position:absolute;left:0;right:0}}.h{{top:{ty[0]}px;font:{sz[0]}px/1 Ox}}.y{{top:{ty[1]}px;font:{sz[1]}px/1 M9;letter-spacing:-.02em;color:#FFF3D2;text-shadow:0 0 60px rgba(255,150,70,.55)}}.p{{top:{ty[2]}px;font:{sz[2]}px/1.35 Ox}}
.imza{{bottom:{ib}px;display:flex;justify-content:center;align-items:center;gap:30px;zoom:{z}}}.lg{{display:flex;flex-direction:column;align-items:center}}.lg img{{height:74px}}.lg span{{margin-top:12px;font:21px/1 O7;letter-spacing:.32em;padding-left:.32em}}
.ay{{width:2px;height:96px;background:rgba(255,255,255,.4)}}.ad2{{display:flex;flex-direction:column;align-items:center}}.ad2 .g{{font:52px/.9 YT}}.ad2 .u{{font:46px/1 O7;letter-spacing:.06em;margin-top:4px}}.ad2 .tt{{font:500 22px/1 O5;letter-spacing:.13em;margin-top:8px}}</style><body>
<svg width="1080" height="{H}">{D}{c}{cols}{gnd}</svg>
<div class="a h">Hoş geldin</div><div class="a y">2027</div><div class="a p">Sağlık, huzur ve umut dolu bir yıl diliyorum.</div>
<div class="a imza"><div class="lg"><img src="logo-beyaz.png" alt="Yeni Parti"><span>DİDİM</span></div><span class="ay"></span><div class="ad2"><span class="g">Gökhan</span><span class="u">UZMAN</span><span class="tt">İLÇE BAŞKANI</span></div></div></body></html>''')
def temple(t,g,w):
    return col(96,t,g+8,w)+col(262,t,g+14,w)+f'<rect x="28" y="{t-w*.78}" width="302" height="{w*.8}" fill="url(#m)"/><path d="M28 {t-w*.38}H330" stroke="#5a2c48" stroke-opacity=".5" stroke-width="3"/><path d="M22 {t-w*.78}H338V{t-w*.98}H22Z" fill="url(#m)"/>'+col(968,t+70,g+8,w)
if __name__=='__main__':
    make('post',1350,940,1085,(50,482),(64,124,400),(74,250,41),56,1.05,[(520,600,112),(735,735,84),(410,800,66)],temple(600,1085,74))
    make('story',1920,1370,1545,(230,740),(256,326,646),(84,290,42),130,1.2,[(560,900,136),(790,1080,96),(430,1150,78)],temple(890,1545,90))
