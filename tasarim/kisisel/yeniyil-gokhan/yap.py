import re
s=open('/tmp/claude-0/s/316143371650/scratchpad/ozel/erzurum-gokhan/yap.py').read()
i=s.index('<h1 class="a">');j=s.index('<div class="a imza">')
s=s[:i]+'<h1 class="a">Yeni yılınız<br>kutlu olsun</h1>\n<div class="a p">Sağlık, huzur ve umut dolu bir yıl diliyorum.</div>\n'+s[j:]
s=s.replace('Başımız sağ olsun','Yeni yılınız kutlu olsun').replace('#0c0d0f url','#0E1C3D url').replace(';text-shadow:0 0 18px #0c0d0f,0 0 8px #0c0d0f','')
s=s[:s.index("page('post.html'")]+"page('post.html',1350,'bg-post.jpg',62,132,392,42,62,1.05)\npage('story.html',1920,'bg-story.jpg',256,150,630,43,150,1.2)\n"
exec(s)
