import re,json,sys,base64,subprocess
s=open('/mnt/project-files/jogo/index.html').read()
def get(k):
    m=re.search(r'"%s":\s*\["((?:[^"\\]|\\.)*)"'%k,s) or re.search(r'"%s":\s*"((?:[^"\\]|\\.)*)"'%k,s)
    return json.loads('"'+m.group(1)+'"')
def uri(svg): return 'data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()
q,gb,gr,gg=[uri(get(k)) for k in ('queen','gemB','gemR','gemG')]
def icon(sc, rx):
    # sc: scale of content (1 = full, 0.8 = maskable safe zone)
    o=(1-sc)*256
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="512" height="512" viewBox="0 0 512 512">
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2aa8ff"/><stop offset="1" stop-color="#1050b8"/></linearGradient>
<linearGradient id="sd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe3a3"/><stop offset="1" stop-color="#e9b862"/></linearGradient></defs>
<rect width="512" height="512" rx="{rx}" fill="url(#bg)"/>
<path d="M0,420 C120,395 260,440 512,405 L512,512 L0,512Z" fill="url(#sd)"/>
<g transform="translate({o},{o}) scale({sc})">
<image href="{q}" x="20" y="20" width="330" height="474"/>
<image href="{gb}" x="330" y="90" width="150" height="150"/>
<image href="{gr}" x="320" y="250" width="150" height="150"/>
<image href="{gg}" x="215" y="370" width="140" height="140"/>
</g></svg>'''
for name,sc,rx in (('icon',1,0),('maskable',0.78,0)):
    open(f'{name}.svg','w').write(icon(sc,rx))
    open(f'{name}.html','w').write(f'<html><body style="margin:0">{icon(sc,rx)}</body></html>')
