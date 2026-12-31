import subprocess
from PIL import Image
for ad,renk in(('beyaz','#fff'),('koyu','#393536')):
    open('imza.html','w').write('''<meta charset="utf-8"><style>@font-face{font-family:A;src:url(../../fontlar-gecici/Allura-latin.woff2)}@font-face{font-family:P;src:url(../../fontlar-gecici/Oswald-700.ttf)}@font-face{font-family:M;src:url(../../fontlar-gecici/Oswald-500.ttf)}*{margin:0}body{width:500px;height:300px;background:#000;display:flex;align-items:center;justify-content:center;color:#fff}div{display:flex;flex-direction:column;align-items:center}.g{font:92px/.9 A;-webkit-text-stroke:1.5px #fff;padding:0 20px}.u{font:58px/1 P;letter-spacing:.06em;margin:0 -.06em 0 0}.t{font:500 27px/1 M;letter-spacing:.13em;margin:9px -.13em 0 0}</style><div><span class="g">Mahir</span><span class="u">KARADON</span><span class="t">İLÇE SEKRETERİ</span></div>''')
    subprocess.run(['node','../../render.mjs','imza.html','/tmp/i.png','500','300','','5'],check=True)
    a=Image.open('/tmp/i.png').convert('L');r=tuple(int(renk[1:][i]*2 if len(renk)==4 else renk[1+2*i:3+2*i],16) for i in range(3))
    o=Image.new('RGBA',a.size,r+(0,));o.putalpha(a);o=o.crop(a.getbbox());o.save(f'imza-{ad}.png');print(ad,o.size)
