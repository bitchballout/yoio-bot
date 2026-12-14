#!/usr/bin/env python3
"""Gera assets/palavras-ptbr.txt.gz a partir de pythonprobr/palavras.

Fonte: https://github.com/pythonprobr/palavras (palavras.txt, derivada
do dicionario do corretor ortografico do LibreOffice), licenca MPL-2.0.
Filtro: forma canonica (minuscula, sem acento), so letras a-z, 4-18
letras, sem repetidas. Compressao: front-coding + gzip.
A lista gerada continua MPL-2.0 (arquivo separado); o yoio segue MIT.
Uso: python3 tools/gerar-palavras.py [palavras.txt]
"""
import gzip, re, sys, unicodedata, urllib.request
URL = "https://raw.githubusercontent.com/pythonprobr/palavras/master/palavras.txt"
def canon(w):
    w = unicodedata.normalize("NFD", w.lower().strip())
    return "".join(c for c in w if unicodedata.category(c) != "Mn")
texto = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 \
    else urllib.request.urlopen(URL).read().decode("utf-8")
palavras = sorted({canon(l) for l in texto.splitlines()
                   if re.fullmatch(r"[a-z]{4,18}", canon(l))})
linhas = ["# palavras-ptbr: lista filtrada de pythonprobr/palavras",
          "# (derivada do dicionario LibreOffice pt_BR), licenca MPL-2.0.",
          "# Ver palavras-NOTICE.txt e palavras-LICENSE-MPL-2.0.txt.",
          f"# {len(palavras)} palavras canonicas, front-coding+gzip."]
anterior = ""
for w in palavras:
    i = 0
    while i < len(anterior) and i < len(w) and anterior[i] == w[i]:
        i += 1
    linhas.append(f"{i}{w[i:]}"); anterior = w
with gzip.open("assets/palavras-ptbr.txt.gz", "wt", encoding="utf-8",
               compresslevel=9) as f:
    f.write("\n".join(linhas) + "\n")
print(len(palavras), "palavras")
