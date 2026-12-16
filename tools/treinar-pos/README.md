# Treinar o modelo POS português (OpenNLP)

O `assets/yoio-pt-pos.bin` foi treinado com Apache OpenNLP 1.9.4
a partir do UD Portuguese-GSD (CC BY-SA 4.0):

1. Baixar `pt_gsd-ud-train.conllu` de
   https://github.com/UniversalDependencies/UD_Portuguese-GSD
2. Converter pra `palavra_TAG` por linha (só tokens simples,
   sem multiword `3-4` nem vazios `3.1`).
3. `javac -cp libs/opennlp-pos-1.9.4.jar TreinarPos.java`
4. `java -cp .:libs/opennlp-pos-1.9.4.jar TreinarPos pt-pos.train assets/yoio-pt-pos.bin`
   (100 iterações, cutoff 5, 9.616 frases → modelo ~1,2 MB)

O modelo oficial pt do OpenNLP (UD 1.3) exige OpenNLP
2.5.4/Java 17, que não roda neste build Android (javac 8 + d8);
o 1.9.4 é Java 8. Ver `libs/NOTICE.txt`.
