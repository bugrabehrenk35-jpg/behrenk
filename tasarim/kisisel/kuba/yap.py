def page(n,H,ty,hy,fs,fy,fw,fx,sb,sh,sw,gap,ky):
    open(n,'w').write(f'''<!doctype html><html lang="tr"><meta charset="utf-8"><title>Bağımsızlık bombalanamaz</title><style>
@font-face{{font-family:An;src:url(../../fontlar-gecici/Anton-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-024F}}@font-face{{font-family:An;src:url(../../fontlar-gecici/Anton-latin.woff2);unicode-range:U+0000-00FF,U+0131,U+2000-206F}}
@font-face{{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-024F}}@font-face{{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin.woff2);unicode-range:U+0000-00FF,U+0131,U+2000-206F}}
*{{margin:0}}body{{width:1080px;height:{H}px;position:relative;overflow:hidden;background:#EC1E27;color:#FFF6E6}}
.a{{position:absolute;left:0;right:0;top:{ty}px;text-align:center;font:44px/1.2 Ox}}
h1{{position:absolute;left:0;right:0;top:{hy}px;text-align:center;font:400 {fs}px/1.17 An;white-space:nowrap}}h1 span{{display:block;line-height:1}}
.f{{position:absolute;left:{fx}px;top:{fy}px;width:{fw}px}}
.d{{position:absolute;inset:0;background:url(doku.png) 0 0/520px;mix-blend-mode:overlay;opacity:.42}}
.i{{position:absolute;left:0;right:0;bottom:{sb}px;display:flex;justify-content:center;align-items:center;gap:{gap}px}}.i i{{width:2px;height:{int(sh*.8)}px;background:#fff;opacity:.55}}
.k{{position:absolute;right:22px;bottom:{ky}px;font:17px/1 Ox;opacity:.8}}</style><body>
<img class="f" src="bayrak.png" alt="Dalgalanan Küba bayrağı"><div class="a">Küba halkının yanındayız.</div><h1><span style="font-size:{fs}px">BAĞIMSIZLIK</span><span style="font-size:{fs*.742:.0f}px;margin-top:{fs*.03:.0f}px">BOMBALANAMAZ</span></h1><div class="d"></div>
<div class="i"><img src="../kubilay/logo-beyaz.png" style="height:{sh}px" alt="Yeni Gençlik Didim"><i></i><img src="../imza-kit/imza-beyaz.png" style="width:{sw}px" alt="Buğra Behrenk"></div>
<div class="k">Fotoğraf: Guillaume Baviere, CC BY 2.0</div></body></html>''')
page('post.html',1350,44,140,208,520,900,90,46,112,200,26,14)
page('story.html',1920,250,352,212,760,1010,50,112,146,262,34,40)
