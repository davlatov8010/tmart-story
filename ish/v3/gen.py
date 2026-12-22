import os,random
S=os.environ['S'];V='/home/user/tmart/v2/';A='/home/user/tmart/ad4/'
css="""@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Bodoni+Moda:ital,opsz,wght@0,6..96,700;1,6..96,700&family=Inter:wght@300;500;600;800&family=IBM+Plex+Sans+Condensed:wght@500;700&family=Figtree:wght@600;800;900&family=Big+Shoulders+Display:wght@700;900&display=block');
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative}.a{position:absolute}.f{display:flex;justify-content:space-between;align-items:baseline}"""
def im(f,x,y,w,e=''): return f'<img class="a" src="{f}" style="left:{x}px;top:{y}px;width:{w}px;{e}">'
D={}
# 1 CHEK
zz=','.join(f'{i*2.5:.1f}% {"100%" if i%2 else "98.9%"}' for i in range(40,-1,-1))
random.seed(4);bars=''.join(f'<i style="display:inline-block;height:110px;width:{random.choice([3,5,8,11])}px;background:#1b1b1b;margin-right:{random.choice([4,6,9])}px"></i>' for _ in range(44))
ln=lambda a,b,e='':f'<div class="f" style="margin:15px 0;{e}"><span>{a}</span><span>{b}</span></div>'
dash='<div style="border-top:4px dashed #1b1b1b;margin:26px 0"></div>'
D['23a']=f'''<div class="a" style="inset:0;background:#b9a5f5"></div><div class="a" style="inset:0;background:radial-gradient(circle at 30% 20%,rgba(255,255,255,.45),transparent 55%)"></div>
<div class="a" style="left:140px;top:170px;width:800px;transform:rotate(-2.6deg);filter:drop-shadow(0 40px 40px rgba(50,20,110,.42))"><div style="background:linear-gradient(90deg,#efece6,#fffefb 9%,#fbf9f4 52%,#f0ede7 56%,#fdfcf8 62%,#eeebe4);clip-path:polygon(0 0,100% 0,{zz});padding:62px 58px 80px;font-family:Space Mono;color:#1b1b1b;font-size:35px">
<div style="text-align:center;font-weight:700;font-size:86px;letter-spacing:4px;line-height:1">T&#8209;MART</div><div style="text-align:center;font-size:29px;margin-top:14px">Somsa City yonida · 10:00–22:00</div>{dash}{ln('Sana:','<b id=dt style="visibility:hidden">23-dekabr</b>')}{dash}
<div style="text-align:center;font-weight:700;font-size:46px;margin-bottom:24px">KAYFIYAT CHEKI</div>
{ln('1 x issiq ramyon','bor')}{ln('1 x chaqilgan tuxum','bor')}{ln('1 x yaqin do‘st','bor')}{ln('0 x g‘am-tashvish','0,00')}{ln('0 x yomon kayfiyat','0,00')}{dash}
{ln('<b>JAMI:</b>','<b>MAZZA</b>','font-size:62px')}{ln('Qaytim:','tabassum')}{dash}
<div style="text-align:center;white-space:nowrap;overflow:hidden">{bars}</div><div style="text-align:center;font-size:30px;margin-top:24px">Xaridingiz uchun rahmat!<br>Yana och qoling :)</div></div></div>
{im(A+'pack3.png',765,1435,280,'transform:rotate(13deg);filter:drop-shadow(0 30px 24px rgba(50,20,110,.5))')}{im(A+'chili.png',30,1555,210,'transform:rotate(50deg);filter:drop-shadow(0 20px 14px rgba(50,20,110,.45))')}'''
# 2 DORAMA AFISHASI
bod="font-family:'Bodoni Moda';font-weight:700"
D['23b']=f'''<div class="a" style="inset:0;background:#170308"></div>{im(A+'img/u6.jpg',0,-20,1080,'filter:contrast(1.08) saturate(1.05)')}
<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(60,4,18,.75),rgba(60,4,18,.12) 26%,transparent 45%,rgba(35,2,10,.93) 72%,#1c0208)"></div>
<div class="a" style="left:0;right:0;top:262px;text-align:center;color:#f6dcc0;font-family:Inter;font-weight:500;font-size:33px;letter-spacing:9px">T&#8209;MART TAQDIM ETADI</div>
<div class="a" style="left:0;right:0;top:1030px;text-align:center;color:#fff;{bod};font-style:italic;font-size:212px;line-height:.86;text-shadow:0 8px 40px rgba(60,0,10,.9)">Qaynoq<br>sevgi</div>
<div class="a" style="left:0;right:0;top:1470px;text-align:center;color:#ffc7a0;font-family:Inter;font-weight:500;font-size:37px">U sovuqdan kirib keldi. Ramyon esa kutayotgan edi.</div>
<div class="a" style="left:70px;right:70px;top:1550px;text-align:center;color:#e8cdb8;font-family:'Big Shoulders Display';font-weight:700;font-size:40px;line-height:1.28;letter-spacing:1px">BOSH ROLLARDA  UGRA · TUXUM · KO‘K PIYOZ<br>ACHCHIQ ROLDA  BULDAK<br><span style="color:#fff">HAR KUNI 10:00–22:00 · SOMSA CITY YONIDA</span></div>'''
# 3 OB-HAVO
gl='background:rgba(255,255,255,.17);border:2px solid rgba(255,255,255,.26);border-radius:46px;backdrop-filter:blur(34px)'
hr=[('10:00','🚪','Ochildik'),('13:00','🍜','Tushlik'),('17:00','🍪','Gazak'),('19:00','🧑‍🤝‍🧑','Do‘stlar'),('22:00','🌙','Yopildik')]
rw=lambda i,t,v,l,w,c:f'<div style="display:flex;align-items:center;height:98px;border-top:2px solid rgba(255,255,255,.2);font-size:38px;font-weight:600"><span style="width:76px;font-size:50px">{i}</span><span style="width:270px">{t}</span><span style="flex:1;height:14px;border-radius:9px;background:rgba(0,0,0,.24);position:relative"><i style="position:absolute;left:{l}%;width:{w}%;height:14px;border-radius:9px;background:{c}"></i></span><span style="width:215px;text-align:right">{v}</span></div>'
D['24a']=f'''{im(V+'s1.jpg',-60,-60,1200,'filter:blur(7px) saturate(1.25) brightness(.82)')}<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(24,62,128,.5),rgba(20,30,80,.42))"></div>
<div class="a" style="inset:0;color:#fff;font-family:Inter"><div class="a" style="left:0;right:0;top:262px;text-align:center"><div style="font-size:58px;font-weight:500">T&#8209;MART</div><div style="font-size:212px;font-weight:300;line-height:1.08;letter-spacing:-9px">Qaynoq</div><div style="font-size:44px;font-weight:600">Kosada bug‘ kutilmoqda</div></div>
<div class="a" style="left:60px;right:60px;top:720px;{gl};padding:34px 28px 38px"><div style="font-size:31px;font-weight:600;opacity:.85;padding:0 14px 24px">Ishtaha soatma-soat ortib boradi</div><div style="display:flex;justify-content:space-between;text-align:center">{''.join(f'<div style="width:20%"><div style="font-size:34px;font-weight:600">{a}</div><div style="font-size:74px;line-height:1.45">{b}</div><div style="font-size:31px;font-weight:600">{c}</div></div>' for a,b,c in hr)}</div></div>
<div class="a" style="left:60px;right:60px;top:1090px;{gl};padding:30px 42px 14px"><div style="font-size:31px;font-weight:600;opacity:.85;padding-bottom:22px">Bugungi prognoz</div>{rw('❄️','Tashqarida','sovuq',2,24,'#8fd0ff')}{rw('🍜','Kosada','qaynoq',62,36,'linear-gradient(90deg,#ffc93c,#ff3d2e)')}{rw('🌶️','Buldakda','bo‘ron',74,26,'#ff3d2e')}</div>
<div class="a" style="left:60px;right:60px;top:1535px;{gl};padding:32px 42px;font-size:38px;font-weight:600">Tavsiya: soyabon emas, tayoqcha oling.</div></div>'''
# 4 FORMULA
px="font-family:'IBM Plex Sans Condensed';font-weight:700"
def el(x,y,n,s,t,bg,c='#fff'): return f'<div class="a" style="left:{x}px;top:{y}px;width:300px;height:340px;background:{bg};color:{c};padding:22px 26px;{px}"><div style="font-size:42px;line-height:1">{n}</div><div style="font-size:182px;line-height:1.06;letter-spacing:-5px">{s}</div><div style="font-size:38px;margin-top:2px;white-space:nowrap">{t}</div></div>'
D['24b']=f'''<div class="a" style="inset:0;background:#e9f0ee"></div><div class="a" style="left:60px;top:262px;{px};color:#10312b;font-size:128px;line-height:.98;letter-spacing:-3px">Baxt formulasi<br>topildi</div>
{el(60,570,1,'Ug','Ugra','#e9a400','#10312b')}{el(390,570,2,'Sh','Achchiq sho‘rva','#d3321d')}{el(720,570,3,'Tx','Tuxum','#fff','#10312b')}
{el(60,940,4,'Kp','Ko‘k piyoz','#1f8a4c')}{el(390,940,5,'Ds','Do‘st','#3457c9')}
<div class="a" style="left:720px;top:940px;width:300px;height:340px;border:7px dashed #10312b;color:#10312b;display:grid;place-items:center;{px};font-size:230px;line-height:1">=</div>
<div class="a" style="left:60px;top:1310px;width:960px;height:340px;overflow:hidden;background:#10312b">{im(A+'img/u8.jpg',330,-505,760)}<div class="a" style="inset:0;background:linear-gradient(90deg,#10312b 38%,rgba(16,49,43,.0) 62%)"></div><div class="a" style="left:30px;top:24px;color:#fff;{px}"><div style="font-size:42px;line-height:1">6</div><div style="font-size:182px;line-height:1.06;letter-spacing:-5px">Tm</div><div style="font-size:38px">T&#8209;MART, Somsa City yonida</div></div></div>'''
# 5 METRO
def stn(x,y,t,tx,ty,anc='start',s=50,r=24): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#1a1a1a" stroke-width="11"/><text x="{tx}" y="{ty}" text-anchor="{anc}" font-size="{s}" font-weight="800" fill="#1a1a1a">{t}</text>'
D['25a']=f'''<svg class="a" width="1080" height="1920" style="left:0;top:0;font-family:Figtree"><rect width="1080" height="1920" fill="#f6f5f1"/><path d="M-20 1290Q260 1190 520 1310T1100 1240V1390Q800 1470 520 1440T-20 1430z" fill="#cfe6f3"/>
<g fill="none" stroke-width="34" stroke-linejoin="round" stroke-linecap="round"><path d="M1100 640H900L640 900V1010" stroke="#2f74d0"/><path d="M-20 760H190L440 1010" stroke="#23a05a"/><path d="M170 545V850L480 1160H600L800 1360V1590" stroke="#e5261f"/></g>
<text x="60" y="345" font-size="104" font-weight="900" fill="#1a1a1a" letter-spacing="-3">Ochlikdan baxtgacha</text><text x="60" y="415" font-size="46" font-weight="600" fill="#1a1a1a">bitta bekat: qizil yo‘nalish</text>
{stn(170,560,'Qorin g‘urillashi',225,577)}{stn(900,640,'Ish',900,590,'middle')}{stn(90,760,'Uy',90,710,'middle')}
<rect x="395" y="975" width="300" height="225" rx="112" fill="#fff" stroke="#1a1a1a" stroke-width="13"/><text x="545" y="1108" text-anchor="middle" font-size="66" font-weight="900" fill="#e5261f">T&#8209;MART</text><text x="725" y="1078" font-size="44" font-weight="800" fill="#1a1a1a">Somsa City</text><text x="725" y="1130" font-size="44" font-weight="800" fill="#1a1a1a">yonida</text>
{stn(700,1260,'Ramyon tanlash',650,1320,'end')}{stn(800,1400,'O‘zing pishir',745,1417,'end')}{stn(800,1590,'BAXT',740,1614,'end',84,34)}
<g transform="translate(60 1545)"><rect width="330" height="116" rx="20" fill="#1a1a1a"/><text x="165" y="50" text-anchor="middle" font-size="32" font-weight="600" fill="#fff">Poyezdlar har kuni</text><text x="165" y="94" text-anchor="middle" font-size="40" font-weight="900" fill="#ffd21f">10:00–22:00</text></g></svg>'''
# 6 CHIPTA
bs="font-family:'Big Shoulders Display';font-weight:900";fd=lambda a,b:f'<div><div style="font:500 29px Inter;color:#7c6a72">{a}</div><div style="{bs};font-size:62px;line-height:1.12;white-space:nowrap">{b}</div></div>'
D['25b']=f'''<div class="a" style="inset:0;background:linear-gradient(180deg,#ff9d8a,#ffc7a6 48%,#ffe6c9)"></div><div class="a" style="left:640px;top:330px;width:560px;height:560px;border-radius:50%;background:#fff3d6;opacity:.75"></div>
<div class="a" style="left:60px;top:262px;{bs};font-size:176px;line-height:.9;color:#4a1026">Koreyaga<br>uchamizmi?</div>
<div class="a" style="left:70px;top:650px;width:940px;transform:rotate(-2deg);filter:drop-shadow(0 44px 40px rgba(120,30,30,.38));color:#4a1026"><div style="background:#fffdf9;border-radius:38px;overflow:hidden;-webkit-mask-image:radial-gradient(circle 34px at 0 392px,transparent 98%,#000),radial-gradient(circle 34px at 100% 392px,transparent 98%,#000);-webkit-mask-composite:source-in">
<div class="f" style="background:#d81f4a;color:#fff;padding:26px 46px;align-items:center"><span style="{bs};font-size:64px;line-height:1">T&#8209;MART AIR</span><span style="font:600 32px Inter">Mazali reys</span></div>
<div class="f" style="padding:38px 46px 30px;align-items:center"><div><div style="{bs};font-size:150px;line-height:.95">OCH</div><div style="font:600 32px Inter">och qorin</div></div><svg width="230" height="110" viewBox="0 0 230 110"><path d="M8 88Q115 -30 222 88" fill="none" stroke="#d81f4a" stroke-width="6" stroke-dasharray="4 17" stroke-linecap="round"/><g transform="translate(115 30) rotate(90) scale(2.5) translate(-12 -12)"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.500V19l-2 1.500V22l3.500-1 3.500 1v-1.500L13 19v-5.500z" fill="#d81f4a"/></g></svg><div style="text-align:right"><div style="{bs};font-size:150px;line-height:.95">KOR</div><div style="font:600 32px Inter">Koreya ta’mi</div></div></div>
<div style="border-top:5px dashed #e6c9c3;margin:0 46px"></div>
<div style="padding:34px 46px 40px;display:grid;grid-template-columns:1fr 1fr;gap:26px 30px">{fd('Chiqish joyi','Somsa City yonida')}{fd('Uchish vaqti','10:00–22:00')}{fd('Yo‘lovchi','Siz va do‘stingiz')}{fd('Viza','Kerak emas')}</div>
<div style="height:270px;background:url({A}img/u8.jpg) 50% 71%/1080px"></div></div></div>'''
for k,h in D.items(): open(f'{S}/p_{k}.html','w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style><body>{h}</body>')
