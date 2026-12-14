#!/usr/bin/env python3
"""Gera assets/dialetus.txt.gz a partir do mvfsillva/dialetus-service.

Fonte: https://github.com/mvfsillva/dialetus-service (MIT,
Copyright (c) 2018 Marcus Silva), database/dialects/*.json —
546 expressoes de 20 regioes brasileiras, com significados e exemplos.

Modificacoes pro yoio (documentadas em assets/dialetus-NOTICE.txt):
- vira TSV (regiao, expressao, significados, exemplo) comprimido gzip;
- exemplo/significado com palavroes fortes (porra, corno, foda) sai,
  a expressao fica;
- "oxe" do potiguares, que vinha sem significado, herda o do
  pernambuques (espanto, surpresa);
- sinonimos entram no fim dos significados.

Uso: python3 tools/gerar-dialetus.py [pasta-assets ...]
Sem argumento escreve em ../assets (relativo a este script).
"""
import gzip
import json
import os
import sys
import unicodedata
import urllib.request

BASE = "https://raw.githubusercontent.com/mvfsillva/dialetus-service/main"
REGIOES = [
    "alagoanes", "amazones", "baianes", "capixabes", "carioques",
    "catarines", "cearences", "gauches", "lageanes", "maranhes",
    "mineires", "paraense", "paraibanes", "paranes", "paulistes",
    "pernambuques", "piauies", "potiguares", "rondones", "sergipanes",
]
PALAVROES = ("porra", "corno", "foda", "caralho", "buceta", "merda")


def canonico(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def limpo(texto):
    t = canonico(texto)
    return not any(p in t for p in PALAVROES)


def baixar(regiao):
    url = "%s/database/dialects/%s.json" % (BASE, regiao)
    with urllib.request.urlopen(url) as r:
        return json.load(r)


def main():
    aqui = os.path.dirname(os.path.abspath(__file__))
    destinos = sys.argv[1:] or [os.path.join(aqui, "..", "assets")]
    linhas = [
        "# dialetus: expressoes regionais brasileiras (mvfsillva/dialetus-service, MIT)",
        "# regiao<TAB>expressao<TAB>significados (; )<TAB>exemplo",
    ]
    total = 0
    for regiao in REGIOES:
        for item in baixar(regiao):
            expressao = item["dialect"].strip()
            significados = [m.strip() for m in item.get("meanings", []) if limpo(m)]
            if not significados and canonico(expressao) == "oxe":
                significados = ["Espanto", "Surpresa"]
            for sin in item.get("synonyms", []):
                significados.append("sinônimo: " + sin.strip())
            exemplos = [e.strip() for e in item.get("examples", []) if limpo(e)]
            exemplo = exemplos[0] if exemplos else ""
            linhas.append("\t".join([
                regiao, expressao, "; ".join(significados), exemplo]))
            total += 1
    dados = ("\n".join(linhas) + "\n").encode("utf-8")
    for destino in destinos:
        os.makedirs(destino, exist_ok=True)
        caminho = os.path.join(destino, "dialetus.txt.gz")
        with gzip.open(caminho, "wb", compresslevel=9) as f:
            f.write(dados)
        print(caminho, os.path.getsize(caminho), "bytes")
    print("expressoes:", total, "regioes:", len(REGIOES))


if __name__ == "__main__":
    main()
