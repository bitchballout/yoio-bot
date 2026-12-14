# Indexação universal

Um código só avisa todos os indexadores que aceitam aviso:
[`tools/indexar.py`](../tools/indexar.py).

## Uso

```bash
python3 tools/indexar.py              # avisa todo mundo
python3 tools/indexar.py --dry-run    # só mostra o que faria
python3 tools/indexar.py --sem-wayback
python3 tools/indexar.py --so indexnow
```

Sem dependências: só Python 3 (biblioteca padrão). Ele lê o
`sitemap.xml` do site e manda todas as URLs pra cada indexador.

## Quem recebe

| Indexador | Como | Automático? |
|---|---|---|
| Bing, Yandex, Seznam, Naver, Yep, Amazonbot | IndexNow (todos os endpoints) | sim |
| Yandex | ping do sitemap | sim |
| Wayback Machine | Save Page Now (arquiva cada página) | sim |
| Brave | formulário web, 1 URL por vez | manual (script imprime os links) |
| Google | **não** participa do IndexNow; ping de sitemap descontinuado | sitemap no `robots.txt` + Search Console |

DuckDuckGo, Ecosia, Qwant e Startpage usam o índice do Bing/Google,
então já são cobertos indiretamente.

## A chave do IndexNow não é senha

Ela é pública por design: fica num arquivo `.txt` no próprio site e
só prova que você controla o domínio. Não dá acesso a nenhuma conta.

## Honestidade

Aviso aceito (HTTP 200) **não** é indexação garantida: é um pedido de
crawl. Quem decide entrar no índice, e quando, é cada buscador.
