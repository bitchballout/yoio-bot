#!/usr/bin/env python3
"""
indexar.py — indexação universal do yoio.

Um código só pra avisar TODOS os indexadores que aceitam aviso:
  - IndexNow (global + Bing, Yandex, Seznam, Naver, Yep, Amazonbot)
  - Yandex: ping do sitemap
  - Brave: não tem API pública de ping (formulário web) — o script
    imprime os links prontos pra colar em search.brave.com/submit-url
  - Wayback Machine: Save Page Now (arquiva = link permanente/crawl)
  - Google: ping de sitemap foi descontinuado (404) e o Google NÃO
    participa do IndexNow. Pra ele vale: sitemap no robots.txt +
    descoberta natural, ou Search Console na conta do dono.

Como funciona: lê o sitemap.xml do site (ou um arquivo local),
pega todas as URLs e manda pra cada indexador. A única "chave" é a
do IndexNow, que é PÚBLICA por design: ela fica num arquivo .txt no
próprio site (qualquer um pode ver) e só prova que você controla o
domínio. Não é senha, não dá acesso a nada.

Uso:
  python3 tools/indexar.py                 # avisa todo mundo
  python3 tools/indexar.py --dry-run       # só mostra o que faria
  python3 tools/indexar.py --so indexnow   # só IndexNow
  python3 tools/indexar.py --sem-wayback   # pula o arquivo
  python3 tools/indexar.py --sitemap caminho/sitemap.xml
  python3 tools/indexar.py --url https://yoio.is-a.software/docs

Sem dependências: só a biblioteca padrão do Python 3.
"""
import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

SITE = "https://yoio.is-a.software"
HOST = "yoio.is-a.software"
# Chave pública do IndexNow (arquivo no site: /<chave>.txt). Não é segredo.
INDEXNOW_KEY = "57d8539346c40be298498791a45d23df"

# Todos os endpoints IndexNow participantes (indexnow.org).
# Mandar pra um só já compartilha com os outros, mas o Pedro pediu
# todos — então manda pra todos e mostra o resultado de cada um.
INDEXNOW_ENDPOINTS = [
    ("IndexNow global", "https://api.indexnow.org/indexnow"),
    ("Bing", "https://www.bing.com/indexnow"),
    ("Yandex", "https://yandex.com/indexnow"),
    ("Seznam", "https://search.seznam.cz/indexnow"),
    ("Naver", "https://searchadvisor.naver.com/indexnow"),
    ("Yep", "https://indexnow.yep.com/indexnow"),
    ("Amazonbot", "https://indexnow.amazonbot.amazon/indexnow"),
]

UA = "yoio-indexar/1.0 (+https://yoio.is-a.software/docs)"


def http(url, data=None, headers=None, timeout=30):
    """GET/POST simples. Devolve (status, corpo). Nunca levanta."""
    req = urllib.request.Request(url, data=data, headers={"User-Agent": UA, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(500).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read(500).decode("utf-8", "replace")
    except Exception as e:  # rede, DNS, timeout...
        return None, f"{type(e).__name__}: {e}"


def ler_sitemap(origem):
    """URLs do sitemap (remoto ou arquivo local)."""
    if origem.startswith("http"):
        req = urllib.request.Request(origem, headers={"User-Agent": UA})
        corpo = urllib.request.urlopen(req, timeout=30).read().decode()
    else:
        corpo = open(origem, encoding="utf-8").read()
    raiz = ET.fromstring(corpo)
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [e.text.strip() for e in raiz.findall(".//s:loc", ns) if e.text]
    if not urls:  # sitemap sem namespace
        urls = [e.text.strip() for e in raiz.iter() if e.tag.endswith("loc") and e.text]
    return urls


def indexnow(urls, dry):
    corpo = json.dumps({
        "host": HOST,
        "key": INDEXNOW_KEY,
        "keyLocation": f"{SITE}/{INDEXNOW_KEY}.txt",
        "urlList": urls,
    }).encode()
    ok = 0
    for nome, endpoint in INDEXNOW_ENDPOINTS:
        if dry:
            print(f"  [dry] IndexNow {nome}: POST {endpoint} ({len(urls)} URLs)")
            continue
        status, resp = http(endpoint, data=corpo,
                            headers={"Content-Type": "application/json; charset=utf-8"})
        marca = "OK " if status in (200, 202) else "   "
        if status in (200, 202):
            ok += 1
        print(f"  {marca} IndexNow {nome}: HTTP {status} {resp.strip()[:80]}")
    return ok


def ping_sitemap(dry):
    sitemap = f"{SITE}/sitemap.xml"
    alvos = [
        ("Yandex sitemap ping",
         "https://yandex.com/ping?sitemap=" + urllib.parse.quote(sitemap, safe="")),
        # Google (404) e Bing (410) descontinuaram o ping de sitemap;
        # ficam aqui comentados pra ninguém tentar de novo à toa.
    ]
    for nome, url in alvos:
        if dry:
            print(f"  [dry] {nome}: GET {url}")
            continue
        status, _ = http(url)
        print(f"  {'OK ' if status == 200 else '   '} {nome}: HTTP {status}")


def brave(urls):
    # Brave não tem API de ping: é formulário web, 1 URL por vez.
    print("  Brave (manual, sem API): cole em https://search.brave.com/submit-url")
    for u in urls[:3]:
        print(f"    - {u}")


def wayback(urls, dry):
    for u in urls:
        alvo = "https://web.archive.org/save/" + u
        if dry:
            print(f"  [dry] Wayback: GET {alvo}")
            continue
        status, _ = http(alvo, timeout=60)
        print(f"  {'OK ' if status in (200, 302) else '   '} Wayback {u}: HTTP {status}")


def main():
    ap = argparse.ArgumentParser(description="Avisa todos os indexadores do yoio.")
    ap.add_argument("--dry-run", action="store_true", help="só mostra, não manda nada")
    ap.add_argument("--so", choices=["indexnow", "sitemap", "wayback", "brave"],
                    help="roda só uma parte")
    ap.add_argument("--sem-wayback", action="store_true", help="pula o Wayback (é o mais lento)")
    ap.add_argument("--sitemap", default=f"{SITE}/sitemap.xml",
                    help="URL ou caminho do sitemap.xml")
    ap.add_argument("--url", action="append", help="URL extra pra incluir (repetível)")
    args = ap.parse_args()

    urls = ler_sitemap(args.sitemap)
    for u in args.url or []:
        if u not in urls:
            urls.append(u)
    print(f"{len(urls)} URLs do sitemap:")
    for u in urls:
        print(f"  {u}")
    print("dry-run: nada será enviado\n" if args.dry_run else "")

    partes = [args.so] if args.so else ["indexnow", "sitemap", "brave"] + (
        [] if args.sem_wayback else ["wayback"])
    for parte in partes:
        print(parte + ":")
        if parte == "indexnow":
            indexnow(urls, args.dry_run)
        elif parte == "sitemap":
            ping_sitemap(args.dry_run)
        elif parte == "brave":
            brave(urls)
        elif parte == "wayback":
            wayback(urls, args.dry_run)
    print("\nLembrete: aviso aceito != indexado garantido. Quem decide é cada buscador.")
    print("Google não participa do IndexNow: pra ele, sitemap no robots.txt + Search Console.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
