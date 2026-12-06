#!/bin/bash
# Gera o APK do Tesouro das Sereias.
# Requer (Ubuntu): apt-get install aapt apksigner dalvik-exchange zipalign android-sdk-platform-23 openjdk
# Uso: ./build.sh [caminho/do/index.html] [saida.apk]
set -euo pipefail
cd "$(dirname "$0")"
# Senhas da chave de assinatura ficam no arquivo .env (fora do Git). Modelo: .env.example
[ -f ../.env ] && set -a && . ../.env && set +a
[ -f .env ] && set -a && . ./.env && set +a
: "${KEYSTORE_FILE:=debug.keystore}"
: "${KEYSTORE_ALIAS:=androiddebugkey}"
: "${KEYSTORE_PASS:?Defina KEYSTORE_PASS no arquivo .env (veja .env.example)}"
: "${KEY_PASS:=$KEYSTORE_PASS}"
# Guarde debug.keystore: com a mesma chave o APK novo instala por cima sem perder o progresso.
JOGO=${1:-/mnt/project-files/jogo/tesouro-das-sereias-offline.html}
SAIDA=${2:-out/tesouro-das-sereias.apk}
AJ=/usr/lib/android-sdk/platforms/android-23/android.jar
rm -rf build && mkdir -p build/classes assets out
python3 preparar_html.py "$JOGO" assets/index.html baloo2-latin.woff2
javac -nowarn -Xlint:-options -source 8 -target 8 -bootclasspath "$AJ" -d build/classes src/com/sereias/tesouro/*.java
dalvik-exchange --dex --output=build/classes.dex build/classes
aapt package -f -M AndroidManifest.xml -S res -A assets -I "$AJ" -F build/base.apk
(cd build && aapt add base.apk classes.dex >/dev/null)
zipalign -f -p 4 build/base.apk build/aligned.apk
[ -f "$KEYSTORE_FILE" ] || keytool -genkeypair -keystore "$KEYSTORE_FILE" -storepass "$KEYSTORE_PASS" -keypass "$KEY_PASS" \
  -alias "$KEYSTORE_ALIAS" -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Android Debug,O=Android,C=US"
apksigner sign --ks "$KEYSTORE_FILE" --ks-key-alias "$KEYSTORE_ALIAS" --ks-pass env:KEYSTORE_PASS --key-pass env:KEY_PASS --out "$SAIDA" build/aligned.apk
apksigner verify --verbose "$SAIDA" | head -5
ls -la "$SAIDA"
