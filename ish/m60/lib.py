import os,random,math
S=os.environ['S'];A='/home/user/tmart/ad4/';V='/home/user/tmart/v2/';OUT=S+'/m60';os.makedirs(OUT,exist_ok=True)
P=lambda n:A+f'pack{n}.png'
def story(k,fonts,html,css=''):
    u='&'.join('family='+f for f in fonts.split('|'))
    open(f'{OUT}/{k}.html','w').write(f"<!DOCTYPE html><meta charset=utf-8><style>@import url('https://fonts.googleapis.com/css2?{u}&display=block');*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative}}.a{{position:absolute}}.f{{display:flex;justify-content:space-between;align-items:center}}.c{{left:0;right:0;text-align:center}}{css}</style><body>{html}</body>")
def bg(b): return f'<div class="a" style="inset:0;background:{b}"></div>'
def t(x,y,s,txt,font,c,e=''): return f'<div class="a" style="left:{x}px;top:{y}px;font-family:\'{font}\';font-size:{s}px;color:{c};line-height:1.05;{e}">{txt}</div>'
def tc(y,s,txt,font,c,e=''): return f'<div class="a c" style="top:{y}px;font-family:\'{font}\';font-size:{s}px;color:{c};line-height:1.05;{e}">{txt}</div>'
def im(f,x,y,w,e=''): return f'<img class="a" src="{f}" style="left:{x}px;top:{y}px;width:{w}px;{e}">'
def box(x,y,w,h,e='',i=''): return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{e}">{i}</div>'
def bowl(x,y,d,e=''): 
    s=d/650;return box(x,y,d,d,f'border-radius:50%;background:url({A}img/u8.jpg) {-157*s:.0f}px {-930*s:.0f}px/{1080*s:.0f}px;{e}')
def svg(i,e=''): return f'<svg class="a" width="1080" height="1920" viewBox="0 0 1080 1920" style="left:0;top:0;{e}">{i}</svg>'
TM='T&#8209;MART';AD='Somsa City yonida';HR='<span style="white-space:nowrap">10:00–22:00</span>'
