def page(n,H,bg,ht,hs,pt,ps,ib,z):
    open(n,'w').write(f'''<!doctype html><html lang="tr"><meta charset="utf-8"><title>Yeni yılınız kutlu olsun</title><style>
@font-face{{font-family:Ox;src:url(../../../fontlar-gecici/X-Oxygen700-latin.woff2)}}@font-face{{font-family:Ox;src:url(../../../fontlar-gecici/X-Oxygen700-latin-ext.woff2);unicode-range:U+0100-0130,U+0132-02AF}}
@font-face{{font-family:YT;src:url(../../../fontlar-gecici/Yellowtail.ttf)}}@font-face{{font-family:O5;src:url(../../../fontlar-gecici/Oswald-500.ttf)}}@font-face{{font-family:O7;src:url(../../../fontlar-gecici/Oswald-700.ttf)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{H}px;position:relative;overflow:hidden;background:#f1ede7 url({bg}) 0 0/1080px {H}px;color:#393536;text-align:center}}
.a{{position:absolute;left:0;right:0}}h1{{top:{ht}px;font:{hs}px/1.1 Ox;letter-spacing:-.01em;white-space:nowrap}}.p{{top:{pt}px;font:{ps}px/1.35 Ox;color:#5d5759}}
.imza{{bottom:{ib}px;display:flex;justify-content:center;align-items:center;gap:30px;zoom:{z}}}
.lg{{display:flex;flex-direction:column;align-items:center}}.lg img{{height:74px}}.lg span{{margin-top:12px;font:21px/1 O7;letter-spacing:.32em;padding-left:.32em}}
.ay{{width:2px;height:96px;background:rgba(57,53,54,.35)}}.ad2{{display:flex;flex-direction:column;align-items:center}}.ad2 .g{{font:52px/.9 YT}}.ad2 .u{{font:46px/1 O7;letter-spacing:.06em;margin-top:4px}}.ad2 .tt{{font:500 22px/1 O5;letter-spacing:.13em;margin-top:8px}}</style><body>
<h1 class="a">Yeni yılınız kutlu olsun</h1><div class="a p">Sağlık, huzur ve umut dolu bir yıl diliyorum.</div>
<div class="a imza"><div class="lg"><img src="logo-koyu.png" alt="Yeni Parti"><span>DİDİM</span></div><span class="ay"></span><div class="ad2"><span class="g">Gökhan</span><span class="u">UZMAN</span><span class="tt">İLÇE BAŞKANI</span></div></div></body></html>''')
page('post.html',1350,'bg-post.jpg',918,82,1024,38,62,1.05)
page('story.html',1920,'bg-story.jpg',1270,86,1384,41,150,1.2)
