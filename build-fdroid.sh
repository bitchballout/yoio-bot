#!/bin/bash
# Build do yoio a partir deste repositório, sem Gradle; dependencias
# so os jars versionados em libs/ (OpenNLP POS + JSoup, ver libs/NOTICE.txt):
# aapt2 + javac + d8 + zipalign, gerando yoio-unsigned.apk (sem assinatura).
# É o build usado pela receita do F-Droid (docs/fdroid/com.pedroca.yoio.yml).
set -e
cd "$(dirname "$0")"
SDK="${ANDROID_HOME:-$ANDROID_SDK_ROOT}"
[ -n "$SDK" ] || { echo "Defina ANDROID_HOME"; exit 1; }
BT=$(ls -d "$SDK"/build-tools/* | sort -V | tail -1)
AJAR=$(ls "$SDK"/platforms/android-*/android.jar | sort -V | tail -1)
JAVAC="${JAVA_HOME:+$JAVA_HOME/bin/}javac"
[ -n "$JAVA_HOME" ] && export PATH="$JAVA_HOME/bin:$PATH"
rm -rf build-fdroid && mkdir -p build-fdroid/classes build-fdroid/dex build-fdroid/compiled
"$BT/aapt2" compile --dir res -o build-fdroid/compiled/res.zip
"$BT/aapt2" link -o build-fdroid/unsigned.apk -I "$AJAR" \
  --manifest AndroidManifest.xml -A assets build-fdroid/compiled/res.zip
"$JAVAC" -encoding UTF-8 -source 8 -target 8 -cp "$AJAR:libs/opennlp-pos-1.9.4.jar:libs/jsoup-1.18.3.jar" \
  -d build-fdroid/classes $(find src -name "*.java")
"$BT/d8" --lib "$AJAR" --output build-fdroid/dex $(find build-fdroid/classes -name '*.class') libs/opennlp-pos-1.9.4.jar libs/jsoup-1.18.3.jar
(cd build-fdroid/dex && zip -q ../unsigned.apk classes.dex)
"$BT/zipalign" -f -p 4 build-fdroid/unsigned.apk yoio-unsigned.apk
echo "BUILD_OK yoio-unsigned.apk"
