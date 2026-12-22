import json,re,urllib.request,urllib.parse,concurrent.futures as cf,sys,datetime as dt
from PIL import Image
R='/home/user/tmart-story/';sys.path.insert(0,R);import sana
# id: x,y,anchor,size,color,font,weight,extra
C={
'1223a':(864,441,'r',35,'#1b1b1b','Space Mono',700,dict(rot=2.6,t='{d}')),
'1223b':(540,1742,'c',34,'#ffcf9a','Inter',500,dict(t='Premyera: {d}, {w}')),
'1224a':(540,668,'c',36,'#ffffff','Inter',600,dict(t='{d}, {w}')),
'1224b':(1020,480,'r',50,'#10312b','IBM Plex Sans Condensed',700,{}),
'1225a':(1020,402,'r',46,'#e5261f','Figtree',800,{}),
'1225b':(532,960,'c',34,'#d81f4a','Inter',600,dict(rot=2)),
'1226a':(990,1275,'r',36,'#ffc9b5','Sora',700,{}),
'1226b':(1010,1628,'r',46,'#111111','DM Serif Display',400,{}),
'1227a':(870,1120,'c',44,'#ffffff','Overpass',900,dict(bg='#1259b0',line='#ffffff',lw=6)),
'1227b':(540,1715,'c',46,'#f1dcae','Rye',400,dict(t='{d}, {w}')),
'1228a':(540,1440,'c',50,'#ffffff','Space Mono',700,dict(t='{d}, {w}')),
'1228b':(540,1630,'c',42,'#ffffff','Jost',500,dict(t='{d}, {w}')),
'1229a':(540,1668,'c',34,'#3a2a1c','Josefin Sans',600,dict(t='{d}, {w}')),
'1229b':(540,1690,'c',42,'#ffd84a','Oswald',500,dict(t='{d}, {w}')),
'1230a':(540,294,'c',42,'#8a2a16','Newsreader',500,{}),
'1230b':(540,1690,'c',30,'#ffd21f','Press Start 2P',400,{}),
'1231b':(540,1750,'c',36,'#ffd57a','Unbounded',600,dict(t='{d}, {w}')),
'0101b':(72,418,'l',52,'#111111','Chakra Petch',700,dict(t='{d}, {w}')),
'0102a':(540,1650,'c',42,'#ffffff','Marcellus',400,dict(t='{d}, {w}')),
'0102b':(1015,325,'r',42,'#bfe0ff','Share Tech Mono',400,{}),
'0103a':(985,300,'r',36,'#cc2222','Roboto Slab',800,{}),
'0103b':(495,1470,'l',38,'#8c1f2c','Cormorant Garamond',700,{}),
'0104a':(540,1715,'c',40,'#ffe6b8','Righteous',400,dict(bg='#1b1b1b',r=28,px=34)),
'0104b':(1000,298,'r',38,'#ffe25a','Silkscreen',400,{}),
'0105a':(540,1700,'c',50,'#a3221a','Pirata One',400,dict(t='{d}, {w}')),
'0105b':(560,350,'l',54,'#d3180c','Barlow',800,{}),
'0106a':(540,470,'c',44,'#ffffff','Raleway',700,dict(t='{d}, {w}')),
'0106b':(970,322,'r',42,'#b3202c','Courier Prime',700,{}),
'0107a':(540,376,'c',40,'#8fd8f5','Quantico',400,dict(t='{d}, {w}')),
'0107b':(890,580,'c',36,'#222222','Abril Fatface',400,dict(rot=14)),
'0108a':(540,566,'c',42,'#777777','Red Hat Display',500,dict(t='{d}, {w}')),
'0108b':(1010,1345,'r',50,'#e8386d','DM Sans',800,{}),
'0109a':(540,1378,'c',38,'#c2452d','Instrument Sans',700,{}),
'0110a':(1020,490,'r',54,'#143b52','Baloo 2',800,{}),
'0110b':(540,512,'c',50,'#ffffff','Tilt Neon',400,dict(glow='#ffb300')),
'0111a':(1010,350,'r',54,'#111111','Hanken Grotesk',800,{}),
'0111b':(130,1552,'l',48,'#ffffff','Gochi Hand',400,dict(t='{d}, {w}')),
'0112a':(540,1690,'c',38,'#ffffff','Lexend',600,dict(t='{d}, {w}')),
'0112b':(1012,295,'r',50,'#111111','Bangers',400,dict(bg='#ffffff',line='#111111',r=0,px=22,py=16)),
'0113a':(890,1435,'r',40,'#ffffff','Exo',700,{}),
'0113b':(460,1662,'l',46,'#ffffff','Epilogue',800,{}),
'0114a':(62,440,'l',56,'#1b1033','Permanent Marker',400,{}),
'0114b':(985,594,'r',38,'#ffd34d','Encode Sans',800,dict(rot=3)),
'0115a':(1020,335,'r',50,'#ff9f0a','Outfit',400,{}),
'0115b':(540,1545,'c',52,'#ffffff','Yeseva One',400,dict(bg='#c81e3a',line='#fffaf0',r=50,px=44,py=26)),
'0116a':(540,1645,'c',42,'#31434d','Fredoka',600,dict(t='{d}, {w}')),
'0116b':(1020,297,'r',48,'#083a5e','Montserrat',800,{}),
'0117a':(540,1660,'c',44,'#ffb300','Racing Sans One',400,dict(t='{d}, {w}')),
'0117b':(540,1650,'c',46,'#ffffff','Karla',700,dict(t='{d}, {w}')),
'0118a':(1020,508,'r',66,'#d3142c','Teko',700,{}),
'0118b':(540,1655,'c',44,'#c43e00','Kanit',700,dict(t='{d}, {w}')),
'0119a':(540,1688,'c',44,'#ffe14d','Poppins',600,dict(t='{d}, {w}')),
'0119b':(860,345,'r',50,'#c8434f','Marck Script',400,dict(rot=1.5)),
'0120a':(1020,465,'r',56,'#1f8f63','Bricolage Grotesque',800,{}),
'0120b':(540,740,'c',42,'#ffffff','Tenor Sans',400,dict(t='Premyera: {d}')),
'0121a':(540,1690,'c',38,'#111111','Syne',700,{}),
'0121b':(60,1660,'l',38,'#e4002b','Dela Gothic One',400,{}),
}
P=json.load(open(R+'posts.json'));ch=urllib.parse.quote(''.join(sorted(set("0123456789-,: SanaPremyera"+''.join(sana.DAYS+sana.MON)+(''.join(sana.DAYS+sana.MON)).upper()+"H"))))
def font(a):
    n,w=a;k=n.replace(' ','')+str(w);u=f"https://fonts.googleapis.com/css2?family={n.replace(' ','+')}"+(f":wght@{w}" if w!=400 else '')+f"&text={ch}"
    css=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/4.0'}),timeout=30).read().decode()
    b=urllib.request.urlopen(re.search(r'url\((.*?)\)',css)[1],timeout=30).read();assert b[:4] in(b'\0\1\0\0',b'OTTO'),(k,b[:4]);open(R+f'fonts/{k}.ttf','wb').write(b)
import os
need={(v[5],v[6]) for v in C.values()};need={a for a in need if not os.path.exists(R+f"fonts/{a[0].replace(' ','')}{a[1]}.ttf")}
with cf.ThreadPoolExecutor(8) as e: list(e.map(font,need))
D={}
for p in P:
    k=p['id'][5:7]+p['id'][8:11]
    if k in C: x,y,a,s,c,f,w,o=C[k];D[p['id']]=dict(x=x,y=y,a=a,s=s,c=c,f=f.replace(' ','')+str(w),**o)
    else: print('sanasi bor:',p['id'])
json.dump(D,open(R+'dates.json','w'),indent=0,ensure_ascii=False)
def one(p): sana.draw(f"img/{p['id']}.jpg",p['image'],p['id'],dt.datetime.strptime(p['time'],'%Y-%m-%d %H:%M'));return p['id']
with cf.ProcessPoolExecutor(4) as e: list(e.map(one,P))
for n in range(3):
    W=Image.new('RGB',(2000,2844))
    for i,p in enumerate(P[n*20:n*20+20]): W.paste(Image.open(R+p['image']).resize((396,704)),(i%5*400,i//5*711))
    W.save(f'/tmp/tmart-ish/d{n}.png')
