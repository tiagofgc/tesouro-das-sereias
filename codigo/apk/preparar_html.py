"""Copia o jogo (index.html) para assets/, trocando a fonte online por uma embutida
e fazendo window.close() fechar o app Android."""
import base64, sys, re
src, dst, fonte = sys.argv[1], sys.argv[2], sys.argv[3]
h = open(src, encoding='utf-8').read()
b64 = base64.b64encode(open(fonte, 'rb').read()).decode()
css = ("<style>@font-face{font-family:'Baloo 2';font-style:normal;font-weight:400 800;"
       "src:url(data:font/woff2;base64,%s) format('woff2')}</style>" % b64)
ponte = ("<script>window.close=function(){setTimeout(function(){"
         "if(window.AndroidApp)AndroidApp.exit()},1500)};</script>")
n0 = len(h)
h = re.sub(r'<link[^>]*fonts\.(googleapis|gstatic)\.com[^>]*>\s*', '', h)
if "font-family:'Baloo 2'" in h and '@font-face' in h and len(h) == n0:
    css = ''  # fonte ja embutida (arquivo offline)
h = h.replace('<style>', css + ponte + '<style>', 1)
assert 'AndroidApp' in h and 'googleapis' not in h and '@font-face' in h
open(dst, 'w', encoding='utf-8').write(h)
print('ok', dst, len(h))
