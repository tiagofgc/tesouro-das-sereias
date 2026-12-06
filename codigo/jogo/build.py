import json, sys, os
NS={}
here=os.path.dirname(os.path.abspath(__file__))
os.chdir('/home/claude/mock')
exec(open('/home/claude/mock/gen2.py').read(), NS)
import math
os.chdir(here)
g=NS
COLX={'W':('#ffffff','#cfd8e8','#6b7a99'),'O':('#ffd9a8','#ff8a1e','#a33a00')}
for k,(l,m,d) in COLX.items():
    g['defs'].append(f'''<radialGradient id="bub{k}" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="{l}"/><stop offset=".55" stop-color="{m}"/><stop offset="1" stop-color="{d}"/></radialGradient>
<radialGradient id="glow{k}"><stop offset=".6" stop-color="{m}" stop-opacity=".55"/><stop offset="1" stop-color="{m}" stop-opacity="0"/></radialGradient>
<radialGradient id="pearl" cx="38%" cy="32%" r="70%"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#f3eefc"/><stop offset=".8" stop-color="#d9d0ee"/><stop offset="1" stop-color="#b9b0d6"/></radialGradient>''')
g['defs'].append('<radialGradient id="btnred" cx="40%" cy="30%" r="80%"><stop offset="0" stop-color="#ffb3b3"/><stop offset=".6" stop-color="#ff4d5e"/><stop offset="1" stop-color="#b3122a"/></radialGradient>')
DEFS=''.join(g['defs'])
def gemx(k,r=45):
    l,m,d=COLX[k]
    s=[f'<circle cx="0" cy="0" r="{r*1.18}" fill="url(#glow{k})"/>',f'<circle cx="0" cy="0" r="{r-2}" fill="url(#bub{k})" stroke="{d}" stroke-width="2.5"/>']
    if k=='W':
        s.append(f'<circle cx="0" cy="2" r="{r*0.52}" fill="url(#pearl)" stroke="#9a8fc0" stroke-width="2"/>')
        s.append(f'<ellipse cx="{-r*0.15}" cy="{-r*0.15}" rx="{r*0.16}" ry="{r*0.1}" fill="#fff" transform="rotate(-30 {-r*0.15} {-r*0.15})"/>')
        s.append(f'<path d="M{-r*0.4},{r*0.2} Q0,{r*0.45} {r*0.4},{r*0.2}" stroke="#fff" stroke-opacity=".6" stroke-width="2" fill="none"/>')
    else:
        pts=[]
        for i in range(10):
            rr=r*0.66 if i%2==0 else r*0.3
            a=math.radians(-90+i*36); pts.append(f'{rr*math.cos(a):.1f},{rr*math.sin(a):.1f}')
        s.append(f'<polygon points="{" ".join(pts)}" fill="#ffb35c" stroke="#a33a00" stroke-width="3" stroke-linejoin="round"/>')
        for i in range(5):
            a=math.radians(-90+i*72)
            for t in (0.25,0.42):
                s.append(f'<circle cx="{r*t*math.cos(a):.1f}" cy="{r*t*math.sin(a):.1f}" r="3" fill="#fff3e0"/>')
    s.append(f'<ellipse cx="{-r*0.38:.1f}" cy="{-r*0.45:.1f}" rx="{r*0.28:.1f}" ry="{r*0.14:.1f}" fill="#fff" opacity=".85" transform="rotate(-35 {-r*0.38:.1f} {-r*0.45:.1f})"/>')
    return ''.join(s)
def svg(body, vb):
    x,y,w,h=vb
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*2}" height="{h*2}" viewBox="{x} {y} {w} {h}"><defs>{DEFS}</defs>{body}</svg>'
A={}
# gems
import math
for k in 'RBGYPS':
    A['gem'+k]=(svg(g['gem'](0,0,k,45),(-55,-55,110,110)),(-55,-55,110,110))
for k in 'WO':
    A['gem'+k]=(svg(gemx(k),(-55,-55,110,110)),(-55,-55,110,110))
# board
BX0,BX1,BY0,BY1=60,1140,225,1135
b=[]
b.append(f'<rect x="{BX0-14}" y="{BY0-14}" width="{BX1-BX0+28}" height="{BY1-BY0+28}" rx="40" fill="url(#gold)"/>')
b.append(f'<rect x="{BX0}" y="{BY0}" width="{BX1-BX0}" height="{BY1-BY0}" rx="28" fill="#0a3c78"/>')
b.append(f'<rect x="{BX0}" y="{BY0}" width="{BX1-BX0}" height="{BY1-BY0}" rx="28" fill="url(#sea)" opacity=".5"/>')
b.append(f'<path d="M{BX0},1060 C300,1040 500,1075 700,1050 C900,1030 1000,1060 {BX1},1045 L{BX1},{BY1-28} Q{BX1},{BY1} {BX1-28},{BY1} L{BX0+28},{BY1} Q{BX0},{BY1} {BX0},{BY1-28}Z" fill="url(#sand)" opacity=".9"/>')
for x,y in [(BX0-14,BY0-14),(BX1+14,BY0-14),(BX0-14,BY1+14),(BX1+14,BY1+14)]:
    b.append(f'<circle cx="{x}" cy="{y}" r="17" fill="#fffaf0" stroke="#e8d3b0" stroke-width="3"/><circle cx="{x-5}" cy="{y-5}" r="5" fill="#fff"/>')
A['board']=(svg(''.join(b),(26,191,1148,978)),(26,191,1148,978))
# bottom decor
H=1600
d=[]
d.append('<path d="M0,1380 C150,1330 260,1370 360,1350 C460,1330 520,1380 600,1370 C700,1360 760,1330 860,1350 C980,1370 1080,1330 1200,1350 L1200,1600 L0,1600Z" fill="#0b3f78" opacity=".8"/>')
for x,h,c in [(25,330,'#1fbf7a'),(60,230,'#16a36a'),(470,180,'#2fd08a'),(735,200,'#1fbf7a'),(1140,300,'#1fbf7a'),(1175,220,'#16a36a')]:
    d.append(g['weed'](x,h,c))
d.append('<path d="M0,1520 C200,1490 400,1540 600,1515 C800,1490 1000,1540 1200,1505 L1200,1600 L0,1600Z" fill="url(#sand)"/>')
d.append(g['coral'](560,1560,'#ff6f91',0.9)); d.append(g['coral'](660,1565,'#ff9f43',0.75))
A['bottom']=(svg(''.join(d),(0,1200,1200,400)),(0,1200,1200,400))
# mermaids
wand='<g><line x1="88" y1="-150" x2="104" y2="-205" stroke="#ffe27a" stroke-width="7" stroke-linecap="round"/><polygon points="'+g['starshape'](106,-215,24,10)+'" fill="#fff36a" stroke="#fff" stroke-width="3"/></g>'
A['queen']=(svg(g['mermaid'](215,1425,1.05,'#8b5cf6','#c084fc','tailA',crown=True,arm='up',extra=wand),(80,1140,320,460)),(80,1140,320,460))
A['queenCheer']=(svg(g['mermaid'](215,1425,1.05,'#8b5cf6','#c084fc','tailA',crown=True,arm='cheer'),(80,1140,320,460)),(80,1140,320,460))
A['maid']=(svg(g['mermaid'](1070,1440,1.0,'#ff7a3d','#ffb37a','tailB',flip=True,crown=False,arm='hold'),(900,1150,300,450)),(900,1150,300,450))
# bag body, neck at (0,0)
bx,by_=0,60
bag=f'<path d="M{bx-95},{by_+10} C{bx-120},{by_+120} {bx+120},{by_+120} {bx+95},{by_+10} C{bx+80},{by_-30} {bx+40},{by_-50} {bx+30},{by_-60} L{bx-30},{by_-60} C{bx-40},{by_-50} {bx-80},{by_-30} {bx-95},{by_+10}Z" fill="url(#bag)" stroke="#3a0866" stroke-width="4"/>'
bag+=f'<polygon points="{g["starshape"](bx,by_+40,34,15)}" fill="#ffd34d" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>'
bag+=f'<ellipse cx="{bx-50}" cy="{by_}" rx="16" ry="34" fill="#fff" opacity=".25" transform="rotate(20 {bx-50} {by_})"/>'
A['bag']=(svg(bag,(-115,-10,230,165)),(-115,-10,230,165))
# launcher
import math
cxL,cyL,sx,sy=600,1070,600,1015
l=[]; fan=f'M{cxL-130},{cyL+40} '; n=9
for i in range(n):
    a2=math.radians(180+(i+1)*180/n); am=math.radians(180+(i+.5)*180/n)
    fan+=f'Q{cxL+150*math.cos(am):.1f},{cyL+40+128*math.sin(am):.1f} {cxL+130*math.cos(a2):.1f},{cyL+40+110*math.sin(a2):.1f} '
l.append(f'<path d="{fan}Z" fill="#ffd6e6" stroke="#c23f74" stroke-width="5" stroke-linejoin="round"/>')
for i in range(1,n):
    a=math.radians(180+i*180/n)
    l.append(f'<line x1="{cxL}" y1="{cyL+40}" x2="{cxL+128*math.cos(a):.1f}" y2="{cyL+40+108*math.sin(a):.1f}" stroke="#ff8fb6" stroke-width="5" stroke-linecap="round"/>')
l.append(f'<circle cx="{sx}" cy="{sy}" r="58" fill="url(#gold)" stroke="#a85f00" stroke-width="4"/><circle cx="{sx}" cy="{sy}" r="48" fill="#0a3c78"/>')
A['launcher']=(svg(''.join(l),(455,950,290,170)),(455,950,290,170))
# starfish
Sx,Sy=100,100
st=f'<polygon points="{g["starshape"](Sx,Sy,95,48)}" fill="#ff9a3c" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>'
for i in range(5):
    a=math.radians(-90+i*72)
    for t in (0.5,0.66,0.8): st+=f'<circle cx="{Sx+95*t*math.cos(a):.1f}" cy="{Sy+95*t*math.sin(a):.1f}" r="4" fill="#ffd9a8"/>'
A['starfish']=(svg(st,(0,0,200,200)),(0,0,200,200))
# buttons (center 90,90)
C=90; R=68
btn=g['button']
icons={
 'home':('ora',g['home_icon'](C,C)),
 'pause':('yel',g['pause_icon'](C,C)),
 'sound':('grn',g['sound_icon'](C,C)),
 'mute':('grn',g['sound_icon'](C,C).replace('<g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"><path d="M108,74 Q120,90 108,106"/><path d="M120,60 Q144,90 120,120"/></g>','')+f'<g stroke="#fff" stroke-width="9" stroke-linecap="round"><line x1="{C+14}" y1="{C-18}" x2="{C+46}" y2="{C+18}"/><line x1="{C+46}" y1="{C-18}" x2="{C+14}" y2="{C+18}"/></g>'),
 'hint':('blu',g['bulb_icon'](C,C)),
 'play':('grn',f'<polygon points="{C-22},{C-38} {C+38},{C} {C-22},{C+38}" fill="#fff" stroke="#fff" stroke-width="10" stroke-linejoin="round"/>'),
 'next':('ora',f'<g fill="#fff" stroke="#fff" stroke-width="8" stroke-linejoin="round"><rect x="{C-40}" y="{C-12}" width="44" height="24" rx="4"/><polygon points="{C},{C-36} {C+40},{C} {C},{C+36}"/></g>'),
 'exit':('red',f'<rect x="{C-40}" y="{C-42}" width="46" height="84" rx="6" fill="none" stroke="#fff" stroke-width="9"/><circle cx="{C-4}" cy="{C}" r="5" fill="#fff"/><g stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"><line x1="{C+2}" y1="{C}" x2="{C+44}" y2="{C}"/><polyline points="{C+28},{C-16} {C+46},{C} {C+28},{C+16}"/></g>'),
 'levels':('pink',''.join(f'<rect x="{C-38+dx}" y="{C-38+dy}" width="32" height="32" rx="9" fill="#fff"/>' for dx in (0,44) for dy in (0,44))),
 'restart':('pink',f'<path d="M{C+30},{C-22} A38,38 0 1 0 {C+38},{C+8}" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/><polygon points="{C+14},{C-44} {C+50},{C-36} {C+30},{C-6}" fill="#fff"/>'),
}
for name,(grad,ic) in icons.items():
    A['b_'+name]=(svg(btn(C,C,R,grad,ic),(0,0,180,185)),(0,0,180,185))
scx=scy=90
arrows=f'''<g fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"><path d="M{scx-52},{scy-12} A54,54 0 0 1 {scx+30},{scy-46}"/><path d="M{scx+52},{scy+12} A54,54 0 0 1 {scx-30},{scy+46}"/></g>
<polygon points="{scx+18},{scy-64} {scx+46},{scy-50} {scx+22},{scy-28}" fill="#fff"/><polygon points="{scx-18},{scy+64} {scx-46},{scy+50} {scx-22},{scy+28}" fill="#fff"/>'''
A['b_swap']=(svg(btn(scx,scy,72,'pur',arrows),(0,0,180,185)),(0,0,180,185))
assets={k:v[0] for k,v in A.items()}
tpl=open('game.html').read()
html=tpl.replace('/*ASSETS*/{}', json.dumps(assets))
open('index.html','w').write(html)
print(len(html))
