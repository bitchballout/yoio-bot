#!/bin/bash
set -e
cd ~/workspace/android-build
export JAVA_HOME=$PWD/jdk
export PATH=$JAVA_HOME/bin:$PATH
BT=$PWD/sdk/build-tools/android-14
AJAR=$PWD/sdk/platforms/android-34/android.jar
rm -rf out-yoio-native && mkdir -p out-yoio-native/classes out-yoio-native/dex out-yoio-native/compiled
$BT/aapt2 compile --dir yoio-native/res -o out-yoio-native/compiled/res.zip
$BT/aapt2 link -o out-yoio-native/unsigned.apk -I $AJAR --manifest yoio-native/AndroidManifest.xml out-yoio-native/compiled/res.zip
$JAVA_HOME/bin/javac -encoding UTF-8 -source 8 -target 8 -cp $AJAR -d out-yoio-native/classes yoio-native/src/com/pedroca/yoio/MainActivity.java
$BT/d8 --lib $AJAR --output out-yoio-native/dex $(find out-yoio-native/classes -name '*.class')
cd out-yoio-native/dex && zip -q ../unsigned.apk classes.dex && cd ../..
$BT/zipalign -f -p 4 out-yoio-native/unsigned.apk out-yoio-native/aligned.apk
$BT/apksigner sign --ks debug.keystore --ks-pass pass:android --key-pass pass:android --out ~/workspace/yoio.apk out-yoio-native/aligned.apk
echo BUILD_OK
