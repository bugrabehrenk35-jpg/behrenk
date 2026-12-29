def page(n,H,ty,hy,fs,fy,fw,fx,cw,sw,sb,ky,gh):
    open(n,'w').write(f'''<!doctype html><html lang="tr"><meta charset="utf-8"><title>Bağımsızlık bombalanamaz</title><style>
@font-face{{font-family:An;src:url(../../fontlar-gecici/Anton-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-024F}}@font-face{{font-family:An;src:url(../../fontlar-gecici/Anton-latin.woff2);unicode-range:U+0000-00FF,U+0131,U+2000-206F}}
@font-face{{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-024F}}@font-face{{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin.woff2);unicode-range:U+0000-00FF,U+0131,U+2000-206F}}
*{{margin:0}}body{{width:1080px;height:{H}px;position:relative;overflow:hidden;background:linear-gradient(#F3B02E 35%,#F8D27A 72%);color:#0E2554}}
.a{{position:absolute;left:0;right:0;top:{ty}px;text-align:center;font:44px/1.2 Ox}}
h1{{position:absolute;left:0;right:0;top:{hy}px;text-align:center;font:400 {fs}px/1 An;white-space:nowrap}}h1 span{{display:block}}
.c{{position:absolute;left:50%;bottom:0;width:{cw}px;transform:translateX(-50%)}}.g{{position:absolute;left:0;right:0;bottom:0;height:{gh}px;background:linear-gradient(rgba(10,27,64,0),rgba(10,27,64,.92) 62%)}}
.f{{position:absolute;left:{fx}px;top:{fy}px;width:{fw}px}}
.d{{position:absolute;inset:0;background:url(doku.png) 0 0/520px;mix-blend-mode:overlay;opacity:.42}}
.i{{position:absolute;left:0;right:0;bottom:{sb}px;display:flex;justify-content:center;align-items:center;gap:{sw*.13:.0f}px}}.i i{{width:2px;height:{sw*.45:.0f}px;background:#fff;opacity:.55}}
.k{{position:absolute;right:22px;bottom:{ky}px;font:15px/1.35 Ox;color:#fff;opacity:.75;text-align:right}}</style><body>
<img class="c" src="sehir.png" alt="Havana sahili"><div class="g"></div><img class="f" src="bayrak.png" alt="Dalgalanan Küba bayrağı"><div class="a">Küba halkının yanındayız.</div>
<h1><span>BAĞIMSIZLIK</span><span style="font-size:{fs*.742:.0f}px;margin-top:{fs*.03:.0f}px">BOMBALANAMAZ</span></h1><div class="d"></div>
<div class="i"><img src="../kubilay/logo-beyaz.png" style="height:{sw*.56:.0f}px" alt="Yeni Gençlik Didim"><i></i><img src="../imza-kit/imza-beyaz.png" style="width:{sw}px" alt="Buğra Behrenk"></div><div class="k">Fotoğraflar: Guillaume Baviere (CC BY 2.0)<br>RenaatPeeters (CC BY-SA 4.0)</div></body></html>''')
page('post2.html',1350,44,140,208,518,710,185,1130,200,46,14,330)
page('story2.html',1920,250,352,212,760,860,110,1500,262,130,40,560)
