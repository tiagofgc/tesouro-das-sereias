# Tesouro das Sereias (código-fonte)

Jogo de atirar pedras preciosas e conchas no fundo do mar, feito para criança de 6 anos.
Versão guardada aqui: **v4.3** (com a otimização de desempenho e o modo leve automático).

O site jogável fica em outro repositório, público: `tiagofgc/tesouro-das-sereias`
(https://tiagofgc.github.io/tesouro-das-sereias/). Este repositório é o backup privado de tudo.

## Pastas

| Pasta | O que tem |
|---|---|
| `jogo/` | O jogo. `game.html` tem a lógica; `gen2.py` + `helpers.py` desenham as figuras (SVG); `build.py` junta tudo em `index.html`; `make_offline.py` gera `tesouro-das-sereias-offline.html` (arquivo único, fonte embutida, funciona sem internet). |
| `mockup/` | Desenhos da tela feitos antes do jogo (paisagem e retrato). |
| `pwa/` | Gera o site instalável (GitHub Pages): `build_pwa.py` e os ícones. |
| `apk/` | Projeto Android (WebView) que embala a versão offline num APK. |
| `versoes/` | APK pronto da v4.3. |

## Como gerar cada versão

Os scripts foram escritos para o ambiente do Claude e alguns têm caminhos fixos
(`/home/claude/mock` em `build.py`, `gen2.py` e nos mockups; `/mnt/project-files/...` em
`apk/build.sh` e `pwa/gerar_icones.py`). Ajuste esses caminhos para a pasta onde clonou o repositório.

1. **Jogo (index.html)**: copie `jogo/gen2.py` e `jogo/helpers.py` para a pasta de trabalho usada em
   `build.py` e rode `python3 jogo/build.py`.
2. **Versão offline**: dentro de `jogo/`, rode `python3 make_offline.py baloo.woff2`.
3. **Site PWA**: `python3 pwa/build_pwa.py <pasta_do_clone_do_site>` e faça push no repositório
   público. O `sw.js` muda de versão sozinho e o app instalado se atualiza.
4. **APK**: no Ubuntu, instale `aapt apksigner dalvik-exchange zipalign android-sdk-platform-23 openjdk`
   e rode `apk/build.sh <caminho/tesouro-das-sereias-offline.html> <saida.apk>`.
   Antes, aumente `versionCode` e `versionName` em `apk/AndroidManifest.xml`.

## Chave de assinatura do APK (importante)

O arquivo `debug.keystore` e as senhas dele (arquivo `.env`) **não estão no repositório** de propósito. Copie `.env.example` para `.env` e preencha as senhas. Guarde-o em lugar seguro e coloque-o
em `apk/` antes de rodar o `build.sh`. Se a chave for outra (o script cria uma nova quando não acha
nenhuma), o Android não instala o APK novo por cima do antigo, e para instalar é preciso desinstalar,
o que apaga o progresso das fases.
