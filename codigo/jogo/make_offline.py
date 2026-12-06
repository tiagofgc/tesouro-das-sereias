# Gera a versão offline (fonte embutida) a partir de index.html. Uso: python3 make_offline.py baloo.woff2
import base64,sys
s=open('index.html').read()
b=base64.b64encode(open(sys.argv[1],'rb').read()).decode()
old='''<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&display=swap" rel="stylesheet">'''
s=s.replace(old,'')
s=s.replace('<style>',"<style>\n@font-face{font-family:'Baloo 2';font-style:normal;font-weight:400 800;font-display:block;src:url(data:font/woff2;base64,"+b+") format('woff2')}",1)
s=s.replace("if(state==='loading'&&toLoad===0){","if(state==='loading'&&toLoad===0&&fontOk){",1)
s=s.replace("let last=performance.now()","let fontOk=false;try{document.fonts.load(\"800 40px 'Baloo 2'\").then(()=>fontOk=true,()=>fontOk=true);setTimeout(()=>fontOk=true,2500);}catch(e){fontOk=true;}\nlet last=performance.now()",1)
open('tesouro-das-sereias-offline.html','w').write(s)
