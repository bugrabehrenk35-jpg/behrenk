def page(n,H,ht,hs,pt,ps,ib,z):
    open(n+'.html','w').write(f'''<!doctype html><html lang="tr"><meta charset="utf-8"><title>Mutlu yıllar</title><style>
@font-face{{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin.woff2)}}@font-face{{font-family:Ox;src:url(../../fontlar-gecici/X-Oxygen700-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-02AF}}@font-face{{font-family:O7;src:url(../../fontlar-gecici/Oswald-700.ttf)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{H}px;position:relative;overflow:hidden;background:#04201c url(bg-{n}.jpg) 0 0/1080px {H}px;color:#fff;text-align:center}}
.a{{position:absolute;left:0;right:0}}h1{{top:{ht}px;font:{hs}px/1.1 Ox}}.p{{top:{pt}px;font:{ps}px/1.4 Ox;color:#f6e7c6}}
.imza{{bottom:{ib}px;display:flex;justify-content:center;align-items:center;gap:30px;zoom:{z}}}.lg{{display:flex;flex-direction:column;align-items:center}}.lg img{{height:74px}}.lg span{{margin-top:12px;font:21px/1 O7;letter-spacing:.32em;padding-left:.32em}}.ay{{width:2px;height:96px;background:rgba(255,255,255,.4)}}</style><body>
<h1 class="a">Yeni yılınız kutlu olsun</h1><div class="a p">2027 hepimize sağlık, huzur<br>ve bereket getirsin.</div>
<div class="a imza"><div class="lg"><img src="logo-beyaz.png" alt="Yeni Parti"><span>DİDİM</span></div><span class="ay"></span><img src="imza-beyaz.png" style="height:150px" alt="Mahir Karadon, İlçe Sekreteri"></div></body></html>''')
page('post',1350,690,84,812,46,60,1.05);page('story',1920,960,86,1086,48,150,1.2)
