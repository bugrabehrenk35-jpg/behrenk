import random,math
from PIL import Image
im=Image.open('../imza-kit/imza-beyaz.png').convert('RGBA');a=im.split()[3]
rows=[any(v>40 for v in a.crop((0,y,im.width,y+1)).getdata()) for y in range(im.height)]
y=im.height-1
while not rows[y]:y-=1
while rows[y]:y-=1
while not rows[y]:y-=1
k=y
while rows[k]:k-=1
if y-k<120:
    y=k
    while not rows[y]:y-=1
im=im.crop((0,0,im.width,y+1));im.crop(im.getbbox()).save('isim.png');print(im.size)
R=random.Random(7)
def col(x,top,bot,w,flute=True,cap=True):
    s=f'<rect x="{x-w*.72}" y="{bot-16}" width="{w*1.44}" height="16" rx="5" fill="url(#m)"/><rect x="{x-w*.6}" y="{bot-28}" width="{w*1.2}" height="13" rx="6" fill="url(#m)"/>'
    s+=f'<path d="M{x-w*.43} {top+26}L{x+w*.43} {top+26}L{x+w*.5} {bot-27}L{x-w*.5} {bot-27}Z" fill="url(#m)"/>'
    if flute:
        for i in range(1,6):
            t=i/6-.5;s+=f'<path d="M{x+t*w*.86} {top+32}L{x+t*w} {bot-32}" stroke="#7d6a55" stroke-opacity=".5" stroke-width="2.6"/>'
    for i in range(1,5):
        yy=top+26+(bot-top-53)*i/5;s+=f'<path d="M{x-w*.47} {yy}H{x+w*.47}" stroke="#7d6a55" stroke-opacity=".28" stroke-width="1.6"/>'
    if cap:
        s+=f'<rect x="{x-w*.55}" y="{top+8}" width="{w*1.1}" height="19" fill="url(#m)"/>'
        for q in(-1,1):s+=f'<circle cx="{x+q*w*.58}" cy="{top+20}" r="11" fill="#eadcc4"/><circle cx="{x+q*w*.58}" cy="{top+20}" r="5.5" fill="none" stroke="#8d7860" stroke-width="2.4"/>'
        s+=f'<rect x="{x-w*.72}" y="{top}" width="{w*1.44}" height="10" rx="2" fill="#f4e9d6"/>'
    return s
def tree(x,b,h,big=False):
    n=5 if big else 4;s=f'<rect x="{x-h*.035}" y="{b-h*.1}" width="{h*.07}" height="{h*.12}" fill="#5b3a22"/>'
    for i in range(n):
        w=h*(.33-.052*i)*(1.05 if big else 1);y0=b-h*.08-i*h*.165;t=y0-h*.3
        s+=f'<path d="M{x} {t}Q{x+w*.35} {y0-h*.09} {x+w} {y0}Q{x+w*.5} {y0+h*.035} {x} {y0+h*.02}Q{x-w*.5} {y0+h*.035} {x-w} {y0}Q{x-w*.35} {y0-h*.09} {x} {t}Z" fill="url(#t)"/>'
        s+=f'<path d="M{x-w} {y0}Q{x-w*.6} {y0-h*.045} {x-w*.45} {y0-h*.07}Q{x-w*.4} {y0-h*.02} {x-w} {y0}Z" fill="#fff" opacity=".85"/>'
        if big:
            for j in range(4-i//2):
                u=(j+.5)/(4-i//2)*2-1;c=R.choice(['#ffd36b','#ffd36b','#e8424a','#fff1c9']);lx=x+u*w*.72;ly=y0-h*.012-abs(u)*4+4
                s+=f'<circle cx="{lx}" cy="{ly}" r="13" fill="{c}" opacity=".28"/><circle cx="{lx}" cy="{ly}" r="6" fill="{c}"/>'
    if big:
        ty=b-h*.08-(n-1)*h*.165-h*.3;p=' '.join(f'{x+(25 if k%2==0 else 10.5)*math.sin(k*math.pi/5):.1f},{ty-6-(25 if k%2==0 else 10.5)*math.cos(k*math.pi/5):.1f}' for k in range(10))
        s+=f'<circle cx="{x}" cy="{ty-6}" r="60" fill="url(#g)"/><polygon points="{p}" fill="#ffd66e"/>'
    return s
def globe():
    r=345
    fl=''.join((lambda q,d,z:f'<circle cx="{d*math.cos(q):.1f}" cy="{d*math.sin(q):.1f}" r="{z:.1f}" fill="#fff" opacity="{R.uniform(.55,.95):.2f}"/>')(R.uniform(0,6.283),r*.97*math.sqrt(R.random()),R.uniform(1.8,5)) for _ in range(120))
    st=''.join(f'<circle cx="{R.uniform(-330,330):.0f}" cy="{R.uniform(-330,20):.0f}" r="1.6" fill="#fff" opacity=".6"/>' for _ in range(50))
    B=205
    return f'''<ellipse cx="0" cy="505" rx="330" ry="34" fill="#000" opacity=".35" filter="url(#bl)"/>
<circle r="{r+70}" fill="url(#hal)"/>
<g clip-path="url(#k)"><rect x="-345" y="-345" width="690" height="690" fill="url(#sky)"/>{st}
<circle cx="62" cy="-238" r="32" fill="#fff3d0"/><circle cx="62" cy="-238" r="78" fill="url(#g)"/>
<path d="M-345 128H345V345H-345Z" fill="#2c6f86"/><path d="M-345 128H345" stroke="#a9dbe0" stroke-width="2" opacity=".6"/>
<path d="M-345 150Q-230 118 -120 160T130 150T345 158V345H-345Z" fill="#cfe3ea"/>
{tree(-272,196,150)}{tree(292,205,165)}
{col(-160,-150,B,50)}{col(-45,-150,B,50)}<rect x="-205" y="-184" width="205" height="35" fill="url(#m)"/><path d="M-205 -166H0" stroke="#8d7860" stroke-opacity=".5" stroke-width="2"/><path d="M-208 -184Q-160 -204 -105 -194T3 -184Z" fill="#fff"/>
{tree(130,250,355,True)}
<path d="M-345 215Q-200 178 -60 212T170 232T345 205V345H-345Z" fill="#fff"/><path d="M-345 262Q-150 225 40 262T345 250V345H-345Z" fill="#e3eef3"/>
<g transform="translate(18,238)"><rect x="-27" y="-34" width="54" height="42" rx="3" fill="#c9202b"/><rect x="-5" y="-34" width="10" height="42" fill="#ffd66e"/><path d="M0 -34C-26 -62 -30 -34 0 -34C26 -62 30 -34 0 -34" fill="none" stroke="#ffd66e" stroke-width="6"/></g>
<g transform="translate(222,252)"><rect x="-22" y="-28" width="44" height="34" rx="3" fill="#f4e9d6"/><rect x="-4" y="-28" width="8" height="34" fill="#c9202b"/><path d="M0 -28C-20 -50 -24 -28 0 -28C20 -50 24 -28 0 -28" fill="none" stroke="#c9202b" stroke-width="5"/></g>
{fl}</g>
<circle r="{r}" fill="url(#cam)"/><circle r="{r-2}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="4"/>
<path d="M-292 -95A307 307 0 0 1 -120 -282" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="17" stroke-linecap="round"/><path d="M-303 -35A306 306 0 0 1 -301 -52" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="17" stroke-linecap="round"/><path d="M250 175A306 306 0 0 1 165 257" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="12" stroke-linecap="round"/>
<path d="M-222 318Q0 352 222 318L232 352Q0 388 -232 352Z" fill="url(#go)"/><path d="M-226 348Q0 386 226 348L276 478Q0 520 -276 478Z" fill="url(#wo)"/><path d="M-276 476Q0 518 276 476L282 500Q0 544 -282 500Z" fill="url(#go)"/>
<path id="yol" d="M-250 451Q0 489 250 451" fill="none"/><text text-anchor="middle" font-family="PF" font-size="66" fill="#ffe3a0" letter-spacing="14"><textPath href="#yol" startOffset="50%">DİDİM</textPath></text>'''
def page(n,H,gy,gs,ty,fs,iy,iw):
    pts=[(x,y) for x,y in((R.uniform(0,1080),R.uniform(0,H)) for _ in range(int(H/9))) if not(60<x<1020 and ty-20<y<iy+iw*.8+20)]
    bg=''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.uniform(1.5,6):.1f}" fill="#fff" opacity="{R.uniform(.12,.55):.2f}"/>' for x,y in pts)
    open(n,'w').write(f'''<!doctype html><html lang="en"><meta charset="utf-8"><title>Merry Christmas</title><style>
@font-face{{font-family:PF;src:url(../../fontlar-gecici/PlayfairDisplay-600.ttf)}}@font-face{{font-family:GV;src:url(../../fontlar-gecici/GreatVibes.ttf)}}
*{{margin:0}}body{{width:1080px;height:{H}px;position:relative;overflow:hidden;background:#0d3b2e}}svg{{position:absolute;inset:0}}
.m{{position:absolute;left:0;right:0;top:{ty}px;text-align:center;font:{fs}px/1.15 GV;color:#fff6e2;white-space:nowrap}}.im{{position:absolute;left:50%;top:{iy}px;width:{iw}px;transform:translateX(-50%)}}</style><body>
<svg width="1080" height="{H}"><defs><clipPath id="k"><circle r="345"/></clipPath><filter id="bl"><feGaussianBlur stdDeviation="16"/></filter>
<radialGradient id="bg" cx=".5" cy="{gy/H:.2f}" r=".75"><stop offset="0" stop-color="#1f6a50"/><stop offset=".55" stop-color="#0f4434"/><stop offset="1" stop-color="#072419"/></radialGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#15345c"/><stop offset=".45" stop-color="#4b7a9c"/><stop offset=".68" stop-color="#f3c79a"/></linearGradient>
<linearGradient id="m"><stop offset="0" stop-color="#fff6e6"/><stop offset=".45" stop-color="#eadbc2"/><stop offset="1" stop-color="#b39a7c"/></linearGradient>
<linearGradient id="t" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f8a5b"/><stop offset="1" stop-color="#0d4a33"/></linearGradient>
<radialGradient id="g"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".85"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient>
<radialGradient id="hal"><stop offset=".78" stop-color="#ffe9b8" stop-opacity=".42"/><stop offset="1" stop-color="#ffe9b8" stop-opacity="0"/></radialGradient>
<radialGradient id="cam" cx=".42" cy=".36" r=".66"><stop offset=".6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#d9f1ff" stop-opacity=".42"/></radialGradient>
<linearGradient id="go"><stop offset="0" stop-color="#9c6b1f"/><stop offset=".35" stop-color="#ffe6a3"/><stop offset=".65" stop-color="#e2b04c"/><stop offset="1" stop-color="#8a5a15"/></linearGradient>
<linearGradient id="wo"><stop offset="0" stop-color="#3a120f"/><stop offset=".4" stop-color="#8e2620"/><stop offset="1" stop-color="#340f0c"/></linearGradient></defs>
<rect width="1080" height="{H}" fill="url(#bg)"/>{bg}<g transform="translate(540,{gy}) scale({gs})">{globe()}</g></svg>
<div class="m">Merry Christmas</div><img class="im" src="isim.png" alt="Buğra Behrenk"></body></html>''')
page('post.html',1350,425,1,965,150,1165,215)
page('story.html',1920,700,1.12,1310,166,1545,270)
