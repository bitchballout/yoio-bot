#!/usr/bin/env python3
"""Servidor de tradução OpenNMT-tf do yoio (grátis, self-hosted).

O OpenNMT-tf (https://opennmt.net/OpenNMT-tf/) é uma biblioteca pra treinar
e servir modelo próprio — não é uma API pública. Este servidor roda um
modelo treinado com OpenNMT-tf e exportado pra CTranslate2 (o formato de
inferência recomendado pela própria documentação), e expõe o contrato que
o site espera em /api/opennmt:

    POST /translate  {"q": "...", "source": "pt", "target": "en"}
    ->               {"translatedText": "...", "engine": "OpenNMT-tf"}
    GET  /health     -> {"enabled": true, "pairs": ["pt-en", ...]}

Configuração por variável de ambiente OPENNMT_MODELS (JSON), um modelo por
par de idiomas, com o SentencePiece usado no treino (opcional):

    OPENNMT_MODELS='{"pt-en": {"model": "models/pt-en-ct2", "sp": "models/sp.model"}}'

Sem modelo pro par pedido, responde 501 e o site usa o fallback gratuito.
Pra publicar: rode isto numa máquina/VPS grátis sua, exponha via HTTPS e
ponha a URL (…/translate) na variável OPENNMT_ENDPOINT do Cloudflare Pages.
"""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MODELS = json.loads(os.environ.get("OPENNMT_MODELS", "{}"))
_cache = {}


def load(pair):
    if pair in _cache:
        return _cache[pair]
    cfg = MODELS.get(pair)
    if not cfg:
        return None
    import ctranslate2  # import tardio: só quem serve modelo precisa dele

    translator = ctranslate2.Translator(cfg["model"], device="cpu")
    sp = None
    if cfg.get("sp"):
        import sentencepiece

        sp = sentencepiece.SentencePieceProcessor(model_file=cfg["sp"])
    _cache[pair] = (translator, sp)
    return _cache[pair]


def translate(text, source, target):
    loaded = load(f"{source}-{target}")
    if loaded is None:
        return None
    translator, sp = loaded
    tokens = sp.encode(text, out_type=str) if sp else text.split()
    result = translator.translate_batch([tokens])[0]
    pieces = result.hypotheses[0]
    if sp:
        return sp.decode(pieces)
    return " ".join(pieces).replace(" ▁", "").replace("▁", " ").strip()


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("content-type", "application/json; charset=utf-8")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.rstrip("/") in ("", "/health"):
            self._json(200, {"enabled": bool(MODELS), "pairs": sorted(MODELS)})
        else:
            self._json(404, {"error": "not-found"})

    def do_POST(self):
        if self.path.rstrip("/") not in ("", "/translate"):
            return self._json(404, {"error": "not-found"})
        try:
            length = min(int(self.headers.get("content-length") or 0), 65536)
            body = json.loads(self.rfile.read(length) or b"{}")
        except Exception:
            return self._json(400, {"error": "json"})
        q = str(body.get("q") or body.get("text") or "")[:2000]
        source = str(body.get("source") or body.get("sl") or "")[:12]
        target = str(body.get("target") or body.get("tl") or "")[:12]
        if not q or not source or not target:
            return self._json(400, {"error": "dados"})
        try:
            out = translate(q, source, target)
        except Exception as exc:  # modelo quebrado não derruba o site
            return self._json(502, {"error": f"opennmt: {exc}"})
        if out is None:
            return self._json(501, {"enabled": False, "error": "sem-modelo-pro-par"})
        self._json(200, {"translatedText": out, "engine": "OpenNMT-tf"})

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8765"))
    print(f"OpenNMT-tf yoio em :{port} pares={sorted(MODELS)}")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
