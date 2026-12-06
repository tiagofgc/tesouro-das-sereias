import math, random
random.seed(7)
W,H=1200,1600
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
