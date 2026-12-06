exec(open('/home/claude/mock/helpers.py').read())
defs.append('''
<linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe0c8"/><stop offset="1" stop-color="#f6bf9c"/></linearGradient>
<linearGradient id="tailA" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3fe6d0"/><stop offset=".6" stop-color="#14a7c9"/><stop offset="1" stop-color="#6a5cff"/></linearGradient>
<linearGradient id="tailB" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff9ad5"/><stop offset=".6" stop-color="#e94fa8"/><stop offset="1" stop-color="#9b37e8"/></linearGradient>
<radialGradient id="bag" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#d48cff"/><stop offset=".6" stop-color="#8a2be2"/><stop offset="1" stop-color="#4b0a85"/></radialGradient>
<radialGradient id="magic"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".4" stop-color="#ffe6ff" stop-opacity=".6"/><stop offset="1" stop-color="#ff9cf0" stop-opacity="0"/></radialGradient>
<pattern id="scales" width="22" height="16" patternUnits="userSpaceOnUse"><path d="M0,8 Q11,20 22,8" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2.5"/><path d="M-11,0 Q0,12 11,0 M11,0 Q22,12 33,0" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2.5"/></pattern>
''')
A(f'<rect width="{W}" height="{H}" fill="url(#sea)"/>')
for x0,w in [(60,110),(380,90),(700,130),(1000,90)]:
    A(f'<polygon points="{x0},0 {x0+w},0 {x0+w*2.2},{H} {x0+w*0.6},{H}" fill="url(#ray)" opacity=".5"/>')
for _ in range(40):
    x=random.uniform(0,W); y=random.choice([random.uniform(0,210),random.uniform(1300,1500)]); rr=random.uniform(3,10)
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="#fff" fill-opacity=".12" stroke="#fff" stroke-opacity=".5" stroke-width="1.5"/>')
# bottom rocks, weeds, sand
A('<path d="M0,1380 C150,1330 260,1370 360,1350 C460,1330 520,1380 600,1370 C700,1360 760,1330 860,1350 C980,1370 1080,1330 1200,1350 L1200,1600 L0,1600Z" fill="#0b3f78" opacity=".8"/>')
def weed(x,h,c,base=H-40,sw=1):
    d=f'M{x},{base} '; y=base
    for i in range(6):
        y2=y-h/6; d+=f'Q{x+26*sw*(1 if i%2 else -1)},{(y+y2)/2} {x},{y2} '; y=y2
    return f'<path d="{d}" stroke="{c}" stroke-width="15" fill="none" stroke-linecap="round"/>'
for x,h,c in [(25,330,'#1fbf7a'),(60,230,'#16a36a'),(470,180,'#2fd08a'),(735,200,'#1fbf7a'),(1140,300,'#1fbf7a'),(1175,220,'#16a36a')]:
    A(weed(x,h,c))
A(f'<path d="M0,1520 C200,1490 400,1540 600,1515 C800,1490 1000,1540 1200,1505 L1200,1600 L0,1600Z" fill="url(#sand)"/>')
def coral(x,y,c,s=1):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{c}" stroke-width="14" stroke-linecap="round"><path d="M0,0 C0,-40 -10,-60 -30,-80"/><path d="M0,-20 C10,-50 30,-60 35,-95"/><path d="M-12,-45 C-35,-50 -45,-60 -55,-70"/><path d="M22,-55 C40,-60 50,-70 55,-80"/></g>'
A(coral(560,1560,'#ff6f91',0.9)); A(coral(660,1565,'#ff9f43',0.75))

# ---------- board
BX0,BX1,BY0,BY1=60,1140,225,1135
A(f'<rect x="{BX0-14}" y="{BY0-14}" width="{BX1-BX0+28}" height="{BY1-BY0+28}" rx="40" fill="url(#gold)" filter="url(#sh)"/>')
A(f'<rect x="{BX0}" y="{BY0}" width="{BX1-BX0}" height="{BY1-BY0}" rx="28" fill="#0a3c78"/>')
A(f'<rect x="{BX0}" y="{BY0}" width="{BX1-BX0}" height="{BY1-BY0}" rx="28" fill="url(#sea)" opacity=".5"/>')
A(f'<path d="M{BX0},1060 C300,1040 500,1075 700,1050 C900,1030 1000,1060 {BX1},1045 L{BX1},{BY1-28} Q{BX1},{BY1} {BX1-28},{BY1} L{BX0+28},{BY1} Q{BX0},{BY1} {BX0},{BY1-28}Z" fill="url(#sand)" opacity=".9"/>')
for x,y in [(BX0-14,BY0-14),(BX1+14,BY0-14),(BX0-14,BY1+14),(BX1+14,BY1+14)]:
    A(f'<circle cx="{x}" cy="{y}" r="17" fill="#fffaf0" stroke="#e8d3b0" stroke-width="3"/><circle cx="{x-5}" cy="{y-5}" r="5" fill="#fff"/>')
r=45; rowh=r*math.sqrt(3)
rows=["RRBBSGGYYPPS",
      "RSBBSGYPPSG",
      "SSGRRBYYPSGG",
      "GGRRBBYPSSB",
      "BGGP.SSPP.BB",
      ".YB..SR....",
      "..Y....R..B.",
      "..........."]
sparks={(0,3),(2,5),(1,7),(3,0),(4,6),(2,9),(0,11),(4,10)}
cells={}
for ri,row in enumerate(rows):
    off=0 if ri%2==0 else r
    for ci,k in enumerate(row):
        cx=BX0+r+off+ci*2*r; cy=BY0+r+4+ri*rowh
        cells[(ri,ci)]=(round(cx,1),round(cy,1))
        if k=='.': continue
        A(gem(round(cx,1),round(cy,1),k,r,(ri,ci) in sparks))
# launcher
sx,sy=600,1015
ex,ey=cells[(5,7)]   # empty next to ruby
# straight aim with bounce off left wall
wx=BX0+r
mx=2*wx-ex; # mirror target
t=(wx-sx)/(mx-sx); by=sy+(ey-sy)*t
pl=[]
for i in range(1,16): tt=i/16; pl.append((sx+(wx-sx)*tt, sy+(by-sy)*tt))
for i in range(0,7): tt=i/7; pl.append((wx+(ex-wx)*tt, by+(ey-by)*tt))
for i,(x,y) in enumerate(pl[1:]):
    A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{10-i*0.25:.1f}" fill="#fff" opacity="{0.95-i*0.025:.2f}"/>')
A(f'<circle cx="{ex}" cy="{ey}" r="43" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="10 8"/>')
cxL,cyL=sx,sy+55
A('<g filter="url(#sh)">')
fan=f'M{cxL-130},{cyL+40} '; n=9
for i in range(n):
    a1=math.radians(180+i*180/n); a2=math.radians(180+(i+1)*180/n); am=(a1+a2)/2
    fan+=f'Q{cxL+150*math.cos(am):.1f},{cyL+40+128*math.sin(am):.1f} {cxL+130*math.cos(a2):.1f},{cyL+40+110*math.sin(a2):.1f} '
A(f'<path d="{fan}Z" fill="#ffd6e6" stroke="#c23f74" stroke-width="5" stroke-linejoin="round"/>')
for i in range(1,n):
    a=math.radians(180+i*180/n)
    A(f'<line x1="{cxL}" y1="{cyL+40}" x2="{cxL+128*math.cos(a):.1f}" y2="{cyL+40+108*math.sin(a):.1f}" stroke="#ff8fb6" stroke-width="5" stroke-linecap="round"/>')
A('</g>')
A(f'<circle cx="{sx}" cy="{sy}" r="58" fill="url(#gold)" stroke="#a85f00" stroke-width="4"/><circle cx="{sx}" cy="{sy}" r="48" fill="#0a3c78"/>')
A(gem(sx,sy,'R',46,True))
ang=math.atan2(by-sy,wx-sx); px,py=sx+76*math.cos(ang),sy+76*math.sin(ang)
A(f'<polygon points="{P([(px+22*math.cos(ang),py+22*math.sin(ang)),(px+17*math.cos(ang+2.2),py+17*math.sin(ang+2.2)),(px+17*math.cos(ang-2.2),py+17*math.sin(ang-2.2))])}" fill="#fff" stroke="#c47a00" stroke-width="3" stroke-linejoin="round"/>')
def button(cx,cy,R,grad,icon,ring='#fff'):
    return '\n'.join([f'<g filter="url(#sh)"><circle cx="{cx}" cy="{cy+8}" r="{R}" fill="#000" opacity=".25"/>',
       f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#btn{grad})" stroke="{ring}" stroke-width="7"/>',
       f'<ellipse cx="{cx-R*0.25}" cy="{cy-R*0.5}" rx="{R*0.5}" ry="{R*0.22}" fill="#fff" opacity=".35"/></g>',icon])
scx,scy=830,1045
arrows=f'''<g fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"><path d="M{scx-52},{scy-12} A54,54 0 0 1 {scx+30},{scy-46}"/><path d="M{scx+52},{scy+12} A54,54 0 0 1 {scx-30},{scy+46}"/></g>
<polygon points="{scx+18},{scy-64} {scx+46},{scy-50} {scx+22},{scy-28}" fill="#fff"/><polygon points="{scx-18},{scy+64} {scx-46},{scy+50} {scx-22},{scy+28}" fill="#fff"/>'''
A(button(scx,scy,72,'pur',arrows)); A(gem(scx,scy,'B',32))

# ---------- top bar
TY=110; R0=68
def home_icon(L,y): return f'''<g fill="#fff"><polygon points="{L},{y-38} {L+42},{y-2} {L-42},{y-2}" stroke="#fff" stroke-width="8" stroke-linejoin="round"/><rect x="{L-29}" y="{y-4}" width="58" height="40" rx="6"/></g><rect x="{L-10}" y="{y+12}" width="20" height="24" rx="4" fill="#ff8a1e"/>'''
def pause_icon(L,y): return f'<g fill="#fff"><rect x="{L-27}" y="{y-32}" width="20" height="64" rx="7"/><rect x="{L+7}" y="{y-32}" width="20" height="64" rx="7"/></g>'
def sound_icon(L,y): return f'''<g fill="#fff"><rect x="{L-38}" y="{y-16}" width="20" height="32" rx="5"/><polygon points="{L-22},{y-16} {L+4},{y-38} {L+4},{y+38} {L-22},{y+16}" stroke="#fff" stroke-width="6" stroke-linejoin="round"/></g><g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"><path d="M{L+18},{y-16} Q{L+30},{y} {L+18},{y+16}"/><path d="M{L+30},{y-30} Q{L+54},{y} {L+30},{y+30}"/></g>'''
def bulb_icon(L,y): return f'''<circle cx="{L}" cy="{y-10}" r="27" fill="#fff"/><rect x="{L-14}" y="{y+10}" width="28" height="16" fill="#fff"/><rect x="{L-12}" y="{y+28}" width="24" height="9" rx="4" fill="#fff"/><path d="M{L-7},{y+8} L{L-7},{y-5} Q{L-7},{y-14} {L},{y-10} Q{L+7},{y-14} {L+7},{y-5} L{L+7},{y+8}" fill="none" stroke="#1ea7ff" stroke-width="4" stroke-linecap="round"/><g stroke="#fff" stroke-width="6" stroke-linecap="round"><line x1="{L-48}" y1="{y-26}" x2="{L-39}" y2="{y-20}"/><line x1="{L+48}" y1="{y-26}" x2="{L+39}" y2="{y-20}"/><line x1="{L}" y1="{y-60}" x2="{L}" y2="{y-50}"/></g>'''
A(button(95,TY,R0,'ora',home_icon(95,TY)))
A(button(255,TY,R0,'yel',pause_icon(255,TY)))
A(button(945,TY,R0,'grn',sound_icon(945,TY)))
A(button(1105,TY,R0,'blu',bulb_icon(1105,TY)))
def starshape(cx,cy,R,r2,n=5,rot=-90):
    p=[]
    for i in range(n*2):
        rr=R if i%2==0 else r2; a=math.radians(rot+i*180/n); p.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    return P(p)
Sx,Sy=600,112
A(f'<g filter="url(#sh)"><polygon points="{starshape(Sx,Sy,95,48)}" fill="#ff9a3c" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>')
for i in range(5):
    a=math.radians(-90+i*72)
    for t in (0.5,0.66,0.8): A(f'<circle cx="{Sx+95*t*math.cos(a):.1f}" cy="{Sy+95*t*math.sin(a):.1f}" r="4" fill="#ffd9a8"/>')
A(f'<text x="{Sx}" y="{Sy+26}" font-family="DejaVu Sans" font-weight="bold" font-size="72" fill="#fff" text-anchor="middle" stroke="#c24e00" stroke-width="5" paint-order="stroke">3</text></g>')

# ---------- mermaids
def mermaid(x,y,s,hair,hair2,tail,flip=False,crown=False,arm='up',extra=''):
    f=-1 if flip else 1
    g=[f'<g transform="translate({x},{y}) scale({s*f},{s})" filter="url(#sh)">']
    # back hair
    g.append(f'<path d="M-70,-150 C-80,-230 80,-235 72,-150 C78,-100 70,-60 85,-20 C60,-10 45,-40 40,-60 L-40,-60 C-45,-30 -70,-5 -92,-15 C-72,-60 -76,-100 -70,-150Z" fill="{hair}"/>')
    # tail
    g.append(f'<path d="M-36,-8 C-48,60 -20,115 50,128 L62,100 C20,92 0,60 34,-8Z" fill="url(#{tail})"/>')
    g.append(f'<path d="M-36,-8 C-48,60 -20,115 50,128 L62,100 C20,92 0,60 34,-8Z" fill="url(#scales)"/>')
    g.append(f'<path d="M50,128 C78,160 128,160 145,128 C118,128 100,110 92,88 C86,108 76,116 62,100Z" fill="url(#{tail})" stroke="#fff" stroke-opacity=".5" stroke-width="3"/>')
    g.append('<path d="M60,122 Q95,135 128,135 M68,112 Q92,118 115,118" stroke="#fff" stroke-opacity=".5" stroke-width="3" fill="none"/>')
    # torso
    g.append('<path d="M-34,0 C-38,-35 -44,-58 -38,-80 L38,-80 C44,-58 38,-35 34,0Z" fill="url(#skin)"/>')
    g.append(f'<path d="M-38,0 Q0,14 38,0 L36,-12 Q0,0 -36,-12Z" fill="{hair2}"/>')
    for sx_ in (-15,15):
        g.append(f'<path d="M{sx_-15},-50 Q{sx_},-74 {sx_+15},-50 Q{sx_},-42 {sx_-15},-50Z" fill="#fff0f5" stroke="{hair2}" stroke-width="3"/>')
    # arms
    if arm=='cheer':
        g.append('<path d="M-36,-72 C-62,-90 -80,-120 -90,-152" stroke="#f6c3a2" stroke-width="18" fill="none" stroke-linecap="round"/>')
        g.append('<path d="M36,-72 C62,-90 80,-120 90,-152" stroke="#f6c3a2" stroke-width="18" fill="none" stroke-linecap="round"/>')
        # open waving hand (left)
        g.append('<g fill="#f6c3a2"><circle cx="-92" cy="-160" r="14"/><rect x="-108" y="-190" width="8" height="24" rx="4" transform="rotate(-20 -104 -178)"/><rect x="-98" y="-196" width="8" height="26" rx="4" transform="rotate(-6 -94 -183)"/><rect x="-88" y="-195" width="8" height="25" rx="4" transform="rotate(8 -84 -183)"/><rect x="-78" y="-188" width="8" height="20" rx="4" transform="rotate(22 -74 -178)"/></g>')
        # thumbs up (right)
        g.append('<g fill="#f6c3a2" stroke="#d9987a" stroke-width="2.5"><rect x="72" y="-186" width="16" height="34" rx="8" transform="rotate(-18 80 -160)"/><rect x="74" y="-166" width="40" height="34" rx="11"/></g><g stroke="#d9987a" stroke-width="2.5" stroke-linecap="round"><line x1="86" y1="-157" x2="111" y2="-157"/><line x1="86" y1="-148" x2="111" y2="-148"/><line x1="86" y1="-139" x2="109" y2="-139"/></g>')
    elif arm=='up':
        g.append('<path d="M-36,-72 C-60,-60 -70,-30 -60,-10" stroke="#f6c3a2" stroke-width="18" fill="none" stroke-linecap="round"/>')
        g.append('<path d="M36,-72 C62,-90 80,-120 88,-150" stroke="#f6c3a2" stroke-width="18" fill="none" stroke-linecap="round"/>')
    else:
        g.append('<path d="M36,-72 C70,-80 88,-70 100,-48" stroke="#f6c3a2" stroke-width="18" fill="none" stroke-linecap="round"/>')
        g.append('<path d="M-36,-72 C-55,-55 -50,-25 -30,-15" stroke="#f6c3a2" stroke-width="18" fill="none" stroke-linecap="round"/>')
    # neck & head
    g.append('<rect x="-10" y="-98" width="20" height="24" fill="#f6c3a2"/>')
    g.append('<circle cx="0" cy="-148" r="56" fill="url(#skin)"/>')
    # bangs
    g.append(f'<path d="M-60,-140 C-70,-205 60,-220 62,-140 C50,-170 30,-180 12,-176 C10,-160 -5,-150 -20,-150 C-15,-165 -18,-172 -22,-174 C-38,-170 -52,-158 -60,-140Z" fill="{hair}"/>')
    g.append(f'<path d="M-30,-196 C-10,-205 20,-204 36,-192" stroke="#fff" stroke-opacity=".35" stroke-width="6" fill="none" stroke-linecap="round"/>')
    # face
    for ex_ in (-21,21):
        g.append(f'<ellipse cx="{ex_}" cy="-138" rx="11" ry="14" fill="#2b1a3a"/><circle cx="{ex_+4}" cy="-143" r="4.5" fill="#fff"/><circle cx="{ex_-4}" cy="-133" r="2" fill="#fff"/>')
        g.append(f'<path d="M{ex_+(12 if ex_>0 else -12)},-148 L{ex_+(19 if ex_>0 else -19)},-153 M{ex_+(9 if ex_>0 else -9)},-152 L{ex_+(14 if ex_>0 else -14)},-159" stroke="#2b1a3a" stroke-width="3" stroke-linecap="round"/>')
        g.append(f'<ellipse cx="{ex_*1.75}" cy="-118" rx="10" ry="6" fill="#ff7aa8" opacity=".55"/>')
    g.append('<path d="M-12,-115 Q0,-102 12,-115" stroke="#b33a5f" stroke-width="4" fill="#ff8fb0" stroke-linecap="round"/>')
    if crown:
        g.append('<path d="M-40,-196 L-46,-240 L-24,-218 L0,-252 L24,-218 L46,-240 L40,-196 Q0,-206 -40,-196Z" fill="url(#gold)" stroke="#a85f00" stroke-width="3" stroke-linejoin="round"/>')
        g.append('<circle cx="0" cy="-214" r="9" fill="#e8173a" stroke="#fff" stroke-width="2"/><circle cx="-26" cy="-206" r="6" fill="#1f6fff"/><circle cx="26" cy="-206" r="6" fill="#12c46a"/>')
        for px_,py_ in ((-46,-240),(0,-252),(46,-240)): g.append(f'<circle cx="{px_}" cy="{py_}" r="5" fill="#fffaf0"/>')
    else:
        g.append(f'<g transform="translate(-44,-180) rotate(-20)"><path d="M0,0 Q12,-26 24,0 Q12,8 0,0Z" fill="#ffd6e6" stroke="#c23f74" stroke-width="2.5"/><circle cx="12" cy="-2" r="4" fill="#fff"/></g>')
    g.append(extra)
    g.append('</g>')
    return '\n'.join(g)

# left mermaid: queen with wand
wand='<g><line x1="88" y1="-150" x2="104" y2="-205" stroke="#ffe27a" stroke-width="7" stroke-linecap="round"/><polygon points="'+starshape(106,-215,24,10)+'" fill="#fff36a" stroke="#fff" stroke-width="3"/></g>'
mx_,my_=215,1425
A(mermaid(mx_,my_,1.05,'#8b5cf6','#c084fc','tailA',crown=True,arm='up',extra=wand))
# magic stream from wand to cluster
wx_,wy_=mx_+106*1.05, my_-215*1.05
tx_,ty_=cells[(4,1)]
A(f'<circle cx="{wx_:.0f}" cy="{wy_:.0f}" r="70" fill="url(#magic)"/>')
cols=['#ff8fd8','#fff36a','#8ff3ff','#c9a3ff','#ffffff']
for i in range(22):
    t=i/21
    x=wx_+(tx_-wx_)*t + math.sin(t*9)*30*(1-t)
    y=wy_+(ty_-wy_)*t - math.sin(t*math.pi)*120
    A(star4(round(x,1),round(y,1),round(16-8*t+random.uniform(-3,3),1),cols[i%5]))
A(f'<circle cx="{tx_}" cy="{ty_}" r="95" fill="url(#magic)"/>')
for k in range(8):
    a=math.radians(k*45); A(star4(round(tx_+70*math.cos(a),1),round(ty_+70*math.sin(a),1),14,cols[k%5]))

# right mermaid with bag
bx,by_=890,1500
A(mermaid(1070,1440,1.0,'#ff7a3d','#ffb37a','tailB',flip=True,crown=False,arm='hold'))
# bag (held by mermaid's hand at ~ (1060+95,1430) flipped -> 965,1430)
A('<g filter="url(#sh)">')
A(f'<path d="M{bx-95},{by_+10} C{bx-120},{by_+120} {bx+120},{by_+120} {bx+95},{by_+10} C{bx+80},{by_-30} {bx+40},{by_-50} {bx+30},{by_-60} L{bx-30},{by_-60} C{bx-40},{by_-50} {bx-80},{by_-30} {bx-95},{by_+10}Z" fill="url(#bag)" stroke="#3a0866" stroke-width="4"/>')
A('</g>')
# gems peeking out of bag
for k,(dx,dy,rr) in zip('YRSGB',[(-28,-70,24),(4,-82,26),(32,-68,24),(-6,-58,22),(22,-50,18)]):
    A(gem(bx+dx,by_+dy,k,rr))
A(f'<path d="M{bx-36},{by_-52} Q{bx},{by_-38} {bx+36},{by_-52}" stroke="#ffd34d" stroke-width="9" fill="none" stroke-linecap="round"/>')
A(f'<path d="M{bx+36},{by_-52} C{bx+50},{by_-40} {bx+52},{by_-20} {bx+44},{by_-8}" stroke="#ffd34d" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="{bx+44}" cy="{by_-6}" r="8" fill="#ffd34d"/>')
A(f'<path d="M{bx+36},{by_-52} C{bx+60},{by_-80} {bx+70},{by_-90} 968,1392" stroke="#ffd34d" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="970" cy="1392" r="12" fill="#f6c3a2"/>')
# bag decoration: star patch
A(f'<polygon points="{starshape(bx,by_+40,34,15)}" fill="#ffd34d" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>')
A(f'<ellipse cx="{bx-50}" cy="{by_}" rx="16" ry="34" fill="#fff" opacity=".25" transform="rotate(20 {bx-50} {by_})"/>')
# 3 progress stars over bag
for i,(dx,got) in enumerate([(-215,True),(-140,True),(-65,False)]):
    yy=by_-150-(14 if i==1 else 0)
    A(f'<polygon points="{starshape(bx+dx,yy,32,14)}" fill="{"#ffd21f" if got else "#5b7ca8"}" stroke="{"#fff" if got else "#9fb6d6"}" stroke-width="5" stroke-linejoin="round" filter="url(#sh)"/>')
# flying gems from board into bag
src=[cells[(5,8)],cells[(5,9)],cells[(4,9)]]
for j,((gx,gy),k) in enumerate(zip(src,'YYY')):
    endx,endy=bx-10+j*15, by_-95
    # trail
    for i in range(10):
        t=0.25+i*0.05+j*0.12
        if t>0.95: break
        x=gx+(endx-gx)*t+math.sin(t*math.pi)*90
        y=gy+(endy-gy)*t
        A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3+i*0.6:.1f}" fill="#fff6b0" opacity="{0.25+i*0.06:.2f}"/>')
    t=min(0.95,0.75+j*0.12)
    x=gx+(endx-gx)*t+math.sin(t*math.pi)*90; y=gy+(endy-gy)*t
    A(gem(round(x,1),round(y,1),k,30-j*3,True))
# empty spots where those gems were -> soft sparkle
for (gx,gy) in src:
    A(f'<circle cx="{gx}" cy="{gy}" r="40" fill="none" stroke="#fff6b0" stroke-width="3" stroke-dasharray="4 8" opacity=".8"/>')

svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{"".join(defs)}</defs>{"".join(out)}</svg>'
open('/home/claude/mock/tela2.svg','w').write(svg)
open('/home/claude/mock/tela2.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{{margin:0;background:#000}}</style></head><body>{svg}</body></html>')
