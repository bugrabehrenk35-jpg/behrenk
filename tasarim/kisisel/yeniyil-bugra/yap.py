def page(n,H,pt,ps,iw,lh,gap,ib):
    open(n+'.html','w').write(f'''<!doctype html><html lang="tr"><meta charset="utf-8"><title>2027 güzel olacak</title><style>
@font-face{{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin.woff2)}}@font-face{{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-02AF}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{H}px;position:relative;overflow:hidden;background:#0b0a10 url(bg-{n}.jpg) 0 0/1080px {H}px;color:#fff;text-align:center}}
.p{{position:absolute;left:0;right:0;top:{pt}px;font:{ps}px/1.2 Ox;text-shadow:0 2px 18px rgba(4,10,22,.75),0 0 4px rgba(4,10,22,.5)}}
.i{{position:absolute;left:0;right:0;bottom:{ib}px;display:flex;justify-content:center;align-items:center;gap:{gap}px}}.i i{{width:2px;height:{lh*.8:.0f}px;background:#fff;opacity:.55}}</style><body>
<div class="p">Yeni yılımız kutlu olsun.</div>
<div class="i"><img src="../kubilay/logo-beyaz.png" style="height:{lh}px" alt="Yeni Gençlik Didim"><i></i><img src="../imza-kit/imza-beyaz.png" style="width:{iw}px" alt="Buğra Behrenk"></div></body></html>''')
page('post',1350,930,60,200,112,26,46);page('story',1920,1220,64,262,146,34,120)
