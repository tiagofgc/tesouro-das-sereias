import math, random
random.seed(7)
W,H=1600,1000
out=[]
A=out.append
COL={
 'R':('#ff8a9a','#e8173a','#7a0018'),
 'B':('#9fd4ff','#1f6fff','#0a2a8a'),
 'G':('#a8ffcb','#12c46a','#05623a'),
 'Y':('#fff4a3','#ffbe1a','#a85f00'),
 'P':('#e9b8ff','#9b37e8','#4b0a85'),
 'S':('#ffe3ec','#ff8fb6','#c23f74'),
}
SHAPE={'R':(6,0),'B':(4,0),'G':(8,22.5),'Y':(5,-90),'P':(3,-90)}
defs=[]
for k,(l,m,d) in COL.items():
    defs.append(f'''<radialGradient id="bub{k}" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="{l}"/><stop offset=".55" stop-color="{m}"/><stop offset="1" stop-color="{d}"/></radialGradient>
<radialGradient id="glow{k}"><stop offset=".6" stop-color="{m}" stop-opacity=".55"/><stop offset="1" stop-color="{m}" stop-opacity="0"/></radialGradient>''')
def pts(cx,cy,n,R,rot):
    return [(cx+R*math.cos(math.radians(rot+360*i/n)),cy+R*math.sin(math.radians(rot+360*i/n))) for i in range(n)]
def P(p): return ' '.join(f'{x:.1f},{y:.1f}' for x,y in p)
def gem(cx,cy,k,r=40,spark=False):
    l,m,d=COL[k]
    s=[f'<circle cx="{cx}" cy="{cy}" r="{r*1.18}" fill="url(#glow{k})"/>',
       f'<circle cx="{cx}" cy="{cy}" r="{r-2}" fill="url(#bub{k})" stroke="{d}" stroke-width="2.5"/>']
    if k=='S':
        # scallop shell
        R=r*0.72; base=(cx,cy+R*0.78)
        ribs=7; top=[]
        for i in range(ribs+1):
            a=math.radians(200+i*(140/ribs))
            top.append((cx+R*math.cos(a)*1.05,cy+R*0.25+R*math.sin(a)*1.15))
        path=f'M{base[0]:.1f},{base[1]:.1f} '
        for i in range(ribs):
            x1,y1=top[i];x2,y2=top[i+1]
            mx,my=(x1+x2)/2,(y1+y2)/2
            dx,dy=mx-cx,my-(cy+R*0.25)
            path+=f'L{x1:.1f},{y1:.1f} Q{mx+dx*0.18:.1f},{my+dy*0.18:.1f} {x2:.1f},{y2:.1f} '
        path+='Z'
        s.append(f'<path d="{path}" fill="#fff0f5" stroke="#c23f74" stroke-width="2.5" stroke-linejoin="round"/>')
        for i in range(1,ribs):
            x,y=top[i]; s.append(f'<line x1="{base[0]}" y1="{base[1]:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#ff8fb6" stroke-width="2.5" stroke-linecap="round"/>')
        s.append(f'<path d="M{cx-R*0.35:.1f},{base[1]:.1f} h{R*0.7:.1f} l-{R*0.12:.1f},{R*0.2:.1f} h-{R*0.46:.1f}z" fill="#ffc2d8" stroke="#c23f74" stroke-width="2"/>')
        s.append(f'<circle cx="{cx+R*0.05:.1f}" cy="{cy-R*0.05:.1f}" r="{R*0.2:.1f}" fill="#fffaf0" stroke="#e7d6c2" stroke-width="1.5"/>')
    else:
        n,rot=SHAPE[k]; R=r*0.7
        outer=pts(cx,cy,n,R,rot); inner=pts(cx,cy,n,R*0.5,rot)
        s.append(f'<polygon points="{P(outer)}" fill="{m}" stroke="{d}" stroke-width="2" stroke-linejoin="round"/>')
        for i in range(n):
            j=(i+1)%n
            shade=l if i%2==0 else d
            op=.75 if i%2==0 else .45
            s.append(f'<polygon points="{P([outer[i],outer[j],inner[j],inner[i]])}" fill="{shade}" opacity="{op}"/>')
        s.append(f'<polygon points="{P(inner)}" fill="{l}" opacity=".9" stroke="{d}" stroke-width="1" stroke-opacity=".5"/>')
    s.append(f'<ellipse cx="{cx-r*0.38:.1f}" cy="{cy-r*0.45:.1f}" rx="{r*0.28:.1f}" ry="{r*0.14:.1f}" fill="#fff" opacity=".85" transform="rotate(-35 {cx-r*0.38:.1f} {cy-r*0.45:.1f})"/>')
    s.append(f'<circle cx="{cx-r*0.12:.1f}" cy="{cy-r*0.66:.1f}" r="{r*0.05:.1f}" fill="#fff" opacity=".9"/>')
    if spark: s.append(star4(cx+r*0.5,cy-r*0.5,r*0.32))
    return '\n'.join(s)
def star4(x,y,s,c='#fff'):
    return f'<path d="M{x},{y-s} Q{x+s*0.15},{y-s*0.15} {x+s},{y} Q{x+s*0.15},{y+s*0.15} {x},{y+s} Q{x-s*0.15},{y+s*0.15} {x-s},{y} Q{x-s*0.15},{y-s*0.15} {x},{y-s}Z" fill="{c}" opacity=".95"/>'

# ---------- background
defs.append('''
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#19b3c9"/><stop offset=".45" stop-color="#0e6fa3"/><stop offset="1" stop-color="#0a2f6e"/></linearGradient>
<linearGradient id="ray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe2a8"/><stop offset="1" stop-color="#e0ac62"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3b0"/><stop offset=".35" stop-color="#ffc83a"/><stop offset=".7" stop-color="#e08a00"/><stop offset="1" stop-color="#ffe27a"/></linearGradient>
<linearGradient id="boardbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#062a55" stop-opacity=".55"/><stop offset="1" stop-color="#05224a" stop-opacity=".35"/></linearGradient>
<linearGradient id="tube" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity=".25"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".08"/><stop offset="1" stop-color="#ffffff" stop-opacity=".3"/></linearGradient>
<linearGradient id="fill" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#18e0c0"/><stop offset=".6" stop-color="#4fb8ff"/><stop offset="1" stop-color="#b98bff"/></linearGradient>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#001833" flood-opacity=".45"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
''')
for name,(l,m,d) in {'yel':('#fff08a','#ffc21a','#c47a00'),'grn':('#9dffb6','#22c55e','#0f7a36'),'blu':('#9fe3ff','#1ea7ff','#0a5fb0'),'pur':('#f3c2ff','#c05cff','#7a1fb8'),'ora':('#ffd29a','#ff8a1e','#c24e00'),'pink':('#ffc4dd','#ff5fa2','#b81d63')}.items():
    defs.append(f'<radialGradient id="btn{name}" cx="40%" cy="30%" r="80%"><stop offset="0" stop-color="{l}"/><stop offset=".6" stop-color="{m}"/><stop offset="1" stop-color="{d}"/></radialGradient>')
A(f'<rect width="{W}" height="{H}" fill="url(#sea)"/>')
for x0,w in [(150,120),(520,90),(900,140),(1250,100),(1450,80)]:
    A(f'<polygon points="{x0},0 {x0+w},0 {x0+w*2.2},{H} {x0+w*0.6},{H}" fill="url(#ray)" opacity=".55"/>')
# distant rocks
A('<path d="M0,820 C120,760 220,800 300,770 C380,740 420,800 520,790 L520,1000 L0,1000Z" fill="#0b3f78" opacity=".8"/>')
A('<path d="M1080,800 C1200,750 1300,790 1400,760 C1500,730 1560,780 1600,770 L1600,1000 L1080,1000Z" fill="#0b3f78" opacity=".8"/>')
# seaweed
def weed(x,h,c,sw=1):
    d=f'M{x},{H-40} '
    y=H-40
    for i in range(6):
        y2=y-h/6; d+=f'Q{x+28*sw*(1 if i%2 else -1)},{(y+y2)/2} {x},{y2} '; y=y2
    return f'<path d="{d}" stroke="{c}" stroke-width="16" fill="none" stroke-linecap="round"/>'
for x,h,c in [(30,420,'#1fbf7a'),(70,300,'#16a36a'),(345,260,'#2fd08a'),(1240,280,'#2fd08a'),(1560,440,'#1fbf7a'),(1520,320,'#16a36a')]:
    A(weed(x,h,c))
# sand
A(f'<path d="M0,930 C200,900 400,950 600,925 C800,900 1000,950 1200,920 C1400,895 1500,935 1600,915 L1600,1000 L0,1000Z" fill="url(#sand)"/>')
# coral
def coral(x,y,c,s=1):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{c}" stroke-width="14" stroke-linecap="round"><path d="M0,0 C0,-40 -10,-60 -30,-80"/><path d="M0,-20 C10,-50 30,-60 35,-95"/><path d="M-12,-45 C-35,-50 -45,-60 -55,-70"/><path d="M22,-55 C40,-60 50,-70 55,-80"/></g>'
A(coral(90,960,'#ff6f91',1.1)); A(coral(1490,955,'#ff9f43',1.0)); A(coral(300,965,'#c56cf0',0.8))
# bg bubbles
for _ in range(45):
    x=random.choice([random.uniform(0,380),random.uniform(1220,1600)]); y=random.uniform(30,900); r=random.uniform(3,11)
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" fill-opacity=".12" stroke="#fff" stroke-opacity=".5" stroke-width="1.5"/>')

# ---------- board
BX0,BX1,BY0,BY1=400,1200,40,960
A(f'<rect x="{BX0-14}" y="{BY0-14}" width="{BX1-BX0+28}" height="{BY1-BY0+10}" rx="38" fill="url(#gold)" filter="url(#sh)"/>')
A(f'<rect x="{BX0}" y="{BY0}" width="{BX1-BX0}" height="{BY1-BY0-18}" rx="26" fill="#0a3c78"/>')
A(f'<rect x="{BX0}" y="{BY0}" width="{BX1-BX0}" height="{BY1-BY0-18}" rx="26" fill="url(#sea)" opacity=".55"/>')
A(f'<path d="M{BX0},880 C600,860 800,895 1000,870 C1100,860 1150,875 {BX1},868 L{BX1},{BY1-44} Q{BX1},{BY1-18} {BX1-26},{BY1-18} L{BX0+26},{BY1-18} Q{BX0},{BY1-18} {BX0},{BY1-44}Z" fill="url(#sand)" opacity=".9"/>')
# pearls on frame corners
for x,y in [(BX0-14,BY0-14),(BX1+14,BY0-14),(BX0-14,BY1-4),(BX1+14,BY1-4)]:
    A(f'<circle cx="{x}" cy="{y}" r="16" fill="#fffaf0" stroke="#e8d3b0" stroke-width="3"/><circle cx="{x-5}" cy="{y-5}" r="5" fill="#fff"/>')
# grid
r=40; rowh=r*math.sqrt(3)
rows=["RRBBSGGYYP",
      "RSBBSGYPP",
      "SSGRRBYYPS",
      "GGRRBBYPS",
      "BGGP.SSPP.",
      ".YB..SR..",
      "..Y......."]
sparks={(0,3),(2,5),(1,7),(3,0),(4,6),(2,9)}
for ri,row in enumerate(rows):
    off = 0 if ri%2==0 else r
    for ci,k in enumerate(row):
        if k=='.': continue
        cx=BX0+r+off+ci*2*r; cy=BY0+r+6+ri*rowh
        A(gem(round(cx,1),round(cy,1),k,r,(ri,ci) in sparks))
# aim line with bounce
sx,sy=800,815
pts_line=[]
tx,ty=BX1-r, 528  # bounce point on right wall
for t in [i/14 for i in range(1,15)]:
    pts_line.append((sx+(tx-sx)*t, sy+(ty-sy)*t))
ex,ey= 1040, 432
for t in [i/6 for i in range(1,6)]:
    pts_line.append((tx+(ex-tx)*t, ty+(ey-ty)*t))
for i,(x,y) in enumerate(pts_line):
    A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{9-i*0.25:.1f}" fill="#fff" opacity="{0.95-i*0.03:.2f}"/>')
# ghost target
A(f'<circle cx="{ex}" cy="{ey}" r="38" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="10 8" opacity=".9"/>')
# pop effect near top right
for x,y,s,c in [(1150,330,22,'#fff7a8'),(1120,300,12,'#fff'),(1175,295,14,'#ffd1f0'),(1105,350,10,'#fff')]:
    A(star4(x,y,s,c))
# launcher: big clam shell
cxL,cyL=800,870
A(f'<g filter="url(#sh)">')
# fan shell back
fan='M{0},{1} '.format(cxL-120,cyL+40)
n=9
for i in range(n):
    a1=math.radians(180+i*180/n); a2=math.radians(180+(i+1)*180/n); am=(a1+a2)/2
    x2,y2=cxL+120*math.cos(a2),cyL+40+105*math.sin(a2)
    xm,ym=cxL+138*math.cos(am),cyL+40+122*math.sin(am)
    fan+=f'Q{xm:.1f},{ym:.1f} {x2:.1f},{y2:.1f} '
fan+='Z'
A(f'<path d="{fan}" fill="#ffd6e6" stroke="#c23f74" stroke-width="5" stroke-linejoin="round"/>')
for i in range(1,n):
    a=math.radians(180+i*180/n)
    A(f'<line x1="{cxL}" y1="{cyL+40}" x2="{cxL+118*math.cos(a):.1f}" y2="{cyL+40+103*math.sin(a):.1f}" stroke="#ff8fb6" stroke-width="5" stroke-linecap="round"/>')
A('</g>')
# gold ring holding gem
A(f'<circle cx="{sx}" cy="{sy}" r="54" fill="url(#gold)" stroke="#a85f00" stroke-width="4"/>')
A(f'<circle cx="{sx}" cy="{sy}" r="44" fill="#0a3c78"/>')
A(gem(sx,sy,'R',42,True))
# arrow pointer
ang=math.atan2(ty-sy,tx-sx)
px,py=sx+70*math.cos(ang),sy+70*math.sin(ang)
A(f'<polygon points="{P([(px+20*math.cos(ang),py+20*math.sin(ang)),(px+16*math.cos(ang+2.2),py+16*math.sin(ang+2.2)),(px+16*math.cos(ang-2.2),py+16*math.sin(ang-2.2))])}" fill="#fff" stroke="#c47a00" stroke-width="3" stroke-linejoin="round"/>')

# swap button (next gem)
def button(cx,cy,R,grad,icon,ring='#fff'):
    s=[f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy+8}" r="{R}" fill="#000" opacity=".25"/>',
       f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#btn{grad})" stroke="{ring}" stroke-width="7"/>',
       f'<ellipse cx="{cx-R*0.25}" cy="{cy-R*0.5}" rx="{R*0.5}" ry="{R*0.22}" fill="#fff" opacity=".35"/></g>',icon]
    return '\n'.join(s)
# swap
scx,scy=1050,870
arrows=f'''<g fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round">
<path d="M{scx-52},{scy-12} A54,54 0 0 1 {scx+30},{scy-46}"/><path d="M{scx+52},{scy+12} A54,54 0 0 1 {scx-30},{scy+46}"/></g>
<polygon points="{scx+18},{scy-64} {scx+46},{scy-50} {scx+22},{scy-28}" fill="#fff"/>
<polygon points="{scx-18},{scy+64} {scx-46},{scy+50} {scx-22},{scy+28}" fill="#fff"/>'''
A(button(scx,scy,72,'pur',arrows))
A(gem(scx,scy,'B',32))
# small curved arrow from launcher to swap hint? skip

# ---------- left panel buttons
L=200
home=f'''<g fill="#fff"><polygon points="{L},{120-40} {L+46},{120-2} {L-46},{120-2}" stroke="#fff" stroke-width="8" stroke-linejoin="round"/><rect x="{L-32}" y="{120-4}" width="64" height="44" rx="6"/></g><rect x="{L-11}" y="{120+14}" width="22" height="26" rx="4" fill="#ff8a1e"/>'''
A(button(L,120,78,'ora',home))
pause=f'<g fill="#fff"><rect x="{L-30}" y="{300-36}" width="22" height="72" rx="8"/><rect x="{L+8}" y="{300-36}" width="22" height="72" rx="8"/></g>'
A(button(L,300,78,'yel',pause))
sy2=480
sound=f'''<g fill="#fff"><rect x="{L-42}" y="{sy2-18}" width="22" height="36" rx="5"/><polygon points="{L-24},{sy2-18} {L+6},{sy2-42} {L+6},{sy2+42} {L-24},{sy2+18}" stroke="#fff" stroke-width="6" stroke-linejoin="round"/></g>
<g fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"><path d="M{L+20},{sy2-18} Q{L+34},{sy2} {L+20},{sy2+18}"/><path d="M{L+34},{sy2-34} Q{L+60},{sy2} {L+34},{sy2+34}"/></g>'''
A(button(L,sy2,78,'grn',sound))
hy=660
bulb=f'''<circle cx="{L}" cy="{hy-12}" r="30" fill="#fff"/><rect x="{L-16}" y="{hy+10}" width="32" height="18" fill="#fff"/><rect x="{L-14}" y="{hy+30}" width="28" height="10" rx="4" fill="#fff"/>
<path d="M{L-8},{hy+8} L{L-8},{hy-6} Q{L-8},{hy-16} {L},{hy-12} Q{L+8},{hy-16} {L+8},{hy-6} L{L+8},{hy+8}" fill="none" stroke="#1ea7ff" stroke-width="4" stroke-linecap="round"/>
<g stroke="#fff" stroke-width="6" stroke-linecap="round"><line x1="{L-54}" y1="{hy-28}" x2="{L-44}" y2="{hy-22}"/><line x1="{L+54}" y1="{hy-28}" x2="{L+44}" y2="{hy-22}"/><line x1="{L}" y1="{hy-68}" x2="{L}" y2="{hy-56}"/></g>'''
A(button(L,hy,78,'blu',bulb))

# octopus mascot bottom-left
ox,oy=215,850
tent=''
for i,dx in enumerate([-48,-26,-6,14,34,52]):
    tent+=f'<path d="M{ox+dx*0.7},{oy+10} Q{ox+dx},{oy+50} {ox+dx*1.25},{oy+40+(10 if i%2 else 0)}" stroke="#ff7eb3" stroke-width="16" fill="none" stroke-linecap="round"/>'
A(f'<g filter="url(#sh)">{tent}<ellipse cx="{ox}" cy="{oy-14}" rx="58" ry="52" fill="#ff7eb3"/><ellipse cx="{ox-18}" cy="{oy-40}" rx="18" ry="10" fill="#fff" opacity=".4"/>'
  f'<ellipse cx="{ox-20}" cy="{oy-14}" rx="12" ry="15" fill="#fff"/><ellipse cx="{ox+20}" cy="{oy-14}" rx="12" ry="15" fill="#fff"/>'
  f'<circle cx="{ox-17}" cy="{oy-11}" r="7" fill="#2b1a3a"/><circle cx="{ox+23}" cy="{oy-11}" r="7" fill="#2b1a3a"/><circle cx="{ox-15}" cy="{oy-14}" r="2.5" fill="#fff"/><circle cx="{ox+25}" cy="{oy-14}" r="2.5" fill="#fff"/>'
  f'<path d="M{ox-12},{oy+8} Q{ox},{oy+20} {ox+12},{oy+8}" stroke="#7a1f4a" stroke-width="4" fill="none" stroke-linecap="round"/>'
  f'<circle cx="{ox-38}" cy="{oy+2}" r="8" fill="#ff4f8f" opacity=".6"/><circle cx="{ox+38}" cy="{oy+2}" r="8" fill="#ff4f8f" opacity=".6"/></g>')
# octopus waving tentacle holding star
A(f'<path d="M{ox+50},{oy-10} Q{ox+90},{oy-30} {ox+95},{oy-70}" stroke="#ff7eb3" stroke-width="16" fill="none" stroke-linecap="round"/>')
A(star4(ox+100,oy-90,20,'#fff7a8'))

# ---------- right panel: level starfish
Rx=1410
def starshape(cx,cy,R,r2,n=5,rot=-90):
    p=[]
    for i in range(n*2):
        rr=R if i%2==0 else r2
        a=math.radians(rot+i*180/n); p.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    return P(p)
A(f'<g filter="url(#sh)"><polygon points="{starshape(Rx,125,95,48)}" fill="#ff9a3c" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>')
for i in range(5):
    a=math.radians(-90+i*72)
    for t in (0.45,0.62,0.78):
        A(f'<circle cx="{Rx+95*t*math.cos(a):.1f}" cy="{125+95*t*math.sin(a):.1f}" r="4" fill="#ffd9a8"/>')
A(f'<text x="{Rx}" y="{150}" font-family="DejaVu Sans" font-weight="bold" font-size="72" fill="#fff" text-anchor="middle" stroke="#c24e00" stroke-width="5" paint-order="stroke">3</text></g>')

# progress tube
tx0,ty0,tw,th=Rx-38,300,76,520
A(f'<g filter="url(#sh)"><rect x="{tx0-8}" y="{ty0-8}" width="{tw+16}" height="{th+16}" rx="{(tw+16)/2}" fill="url(#gold)"/></g>')
A(f'<rect x="{tx0}" y="{ty0}" width="{tw}" height="{th}" rx="{tw/2}" fill="#06305e"/>')
frac=0.62; fh=th*frac
A(f'<clipPath id="tc"><rect x="{tx0}" y="{ty0}" width="{tw}" height="{th}" rx="{tw/2}"/></clipPath>')
A(f'<g clip-path="url(#tc)"><rect x="{tx0}" y="{ty0+th-fh}" width="{tw}" height="{fh}" fill="url(#fill)"/>'
  f'<path d="M{tx0},{ty0+th-fh} q{tw/4},-10 {tw/2},0 t{tw/2},0 v10 h-{tw}z" fill="#d8c4ff"/>')
for _ in range(14):
    A(f'<circle cx="{random.uniform(tx0+10,tx0+tw-10):.0f}" cy="{random.uniform(ty0+th-fh+20,ty0+th-10):.0f}" r="{random.uniform(3,7):.1f}" fill="#fff" opacity=".55"/>')
A('</g>')
A(f'<rect x="{tx0}" y="{ty0}" width="{tw}" height="{th}" rx="{tw/2}" fill="url(#tube)"/>')
A(f'<rect x="{tx0+12}" y="{ty0+20}" width="10" height="{th-40}" rx="5" fill="#fff" opacity=".35"/>')
# stars at milestones
for f,got in [(0.33,True),(0.6,True),(0.9,False)]:
    yy=ty0+th-th*f
    c='#ffd21f' if got else '#5b7ca8'
    st='#fff' if got else '#9fb6d6'
    A(f'<polygon points="{starshape(Rx+90,yy,34,15)}" fill="{c}" stroke="{st}" stroke-width="5" stroke-linejoin="round" filter="url(#sh)"/>')
    A(f'<line x1="{tx0+tw+4}" y1="{yy}" x2="{Rx+56}" y2="{yy}" stroke="{st}" stroke-width="4" stroke-dasharray="6 5"/>')
# treasure chest at top of tube
cx2,cy2=Rx,265
A(f'''<g filter="url(#sh)"><rect x="{cx2-62}" y="{cy2-20}" width="124" height="62" rx="10" fill="#a0522d" stroke="#5a2a10" stroke-width="4"/>
<path d="M{cx2-62},{cy2-20} Q{cx2},{cy2-80} {cx2+62},{cy2-20}Z" fill="#c0683a" stroke="#5a2a10" stroke-width="4"/>
<rect x="{cx2-62}" y="{cy2-24}" width="124" height="12" fill="url(#gold)"/>
<rect x="{cx2-12}" y="{cy2-60}" width="24" height="102" fill="url(#gold)"/>
<rect x="{cx2-14}" y="{cy2-14}" width="28" height="30" rx="6" fill="#ffe27a" stroke="#a85f00" stroke-width="3"/>
<circle cx="{cx2}" cy="{cy2+1}" r="5" fill="#5a2a10"/></g>''')
for x,y,s in [(cx2-70,cy2-50,16),(cx2+72,cy2-40,12),(cx2+40,cy2-72,10)]:
    A(star4(x,y,s,'#fff7a8'))
# decorative gems on sand right
A(gem(1300,935,'G',24)); A(gem(1345,948,'P',20)); A(gem(560,940,'Y',0.1) if False else '')

svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{"".join(defs)}</defs>{"".join(out)}</svg>'
open('/home/claude/mock/tela.svg','w').write(svg)
open('/home/claude/mock/tela.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{{margin:0;background:#000}}</style></head><body>{svg}</body></html>')
