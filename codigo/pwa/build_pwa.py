# Gera o site PWA (GitHub Pages) a partir da versão offline do jogo.
# Uso: python3 build_pwa.py <pasta_saida>   (ícones em pwa/icons/ são copiados)
import sys,os,shutil,hashlib,json
here=os.path.dirname(os.path.abspath(__file__))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
src=open(os.path.join(here,'..','jogo','tesouro-das-sereias-offline.html'),encoding='utf-8').read()
head='''<meta name="theme-color" content="#1a78e0">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
'''
reg='''<script>
if('serviceWorker' in navigator){
  const t0=Date.now();let had=!!navigator.serviceWorker.controller;
  navigator.serviceWorker.register('sw.js').then(r=>{setInterval(()=>r.update().catch(()=>{}),30*60*1000);}).catch(()=>{});
  // Versão nova: recarrega sozinho só se o jogo acabou de abrir (não interrompe uma partida).
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(had&&Date.now()-t0<8000)location.reload();had=true;});
}
</script>
'''
assert '</title>' in src and '</body>' in src
s=src.replace('</title>','</title>\n'+head,1)
i=s.rfind('</body>'); s=s[:i]+reg+s[i:]
icons=['icon-192.png','icon-512.png','maskable-192.png','maskable-512.png','apple-touch-icon.png']
for f in icons: shutil.copy(os.path.join(here,'icons',f),out)
open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(s)
man={"name":"Tesouro das Sereias","short_name":"Sereias","id":"./","start_url":"./","scope":"./",
 "display":"fullscreen","display_override":["fullscreen","standalone"],"orientation":"portrait",
 "background_color":"#0b3f78","theme_color":"#1a78e0","lang":"pt-BR","description":"Jogo de atirar pedras preciosas com as sereias.",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},
          {"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"},
          {"src":"maskable-192.png","sizes":"192x192","type":"image/png","purpose":"maskable"},
          {"src":"maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}
open(os.path.join(out,'manifest.webmanifest'),'w').write(json.dumps(man,ensure_ascii=False,indent=1))
files=['./','index.html','manifest.webmanifest']+icons
h=hashlib.sha256()
for f in files[1:]: h.update(open(os.path.join(out,f),'rb').read())
ver=h.hexdigest()[:12]
sw='''const V='sereias-%s';
const FILES=%s;
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(FILES.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting()));});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  const u=new URL(e.request.url); if(u.origin!==location.origin)return;
  e.respondWith(caches.open(V).then(c=>c.match(e.request,{ignoreSearch:true}).then(r=>r||(e.request.mode==='navigate'?c.match('./'):null)).then(r=>r||fetch(e.request))));
});
'''%(ver,json.dumps(files))
open(os.path.join(out,'sw.js'),'w').write(sw)
open(os.path.join(out,'.nojekyll'),'w').write('')
print('versao',ver)
