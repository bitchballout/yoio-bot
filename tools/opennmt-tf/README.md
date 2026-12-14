# OpenNMT-tf no site do yoio

Site oficial: <https://yoio.is-a.bot> (principal em `/principal`, teste em
`/onlinepc` e `/onlinemobile`).

O tradutor escondido do site detecta o idioma do navegador e traduz tudo,
até os títulos. A cadeia de provedores é:

1. **OpenNMT-tf** — modelo nosso, servido em `/api/opennmt` quando configurado;
2. Google (gtx), MyMemory e Apertium — gratuitos, sem chave, no navegador.

## A verdade sobre o OpenNMT-tf

[OpenNMT-tf](https://opennmt.net/OpenNMT-tf/) é uma **biblioteca** (MIT) pra
treinar e servir modelo próprio com TensorFlow — **não é uma API pública
grátis**. Os modelos prontos oficiais são inglês↔alemão e catalão→outros;
não há modelo pronto de português pros 12 idiomas do site. Rodar um modelo
exige servidor próprio (o Cloudflare Pages é estático e não roda TensorFlow).

Por isso a integração é assim, sem fingir:

- o site já tenta o OpenNMT-tf **primeiro**, via `GET/POST /api/opennmt`;
- sem servidor configurado, a resposta é `enabled: false` e o fallback
  gratuito traduz na hora, sem atraso;
- quando houver modelo, é só ligar o servidor abaixo.

## Ligar um modelo (grátis, self-hosted)

1. Treine ou baixe um modelo OpenNMT-tf e exporte pra CTranslate2:
   `onmt-main --config data.yml --auto_config export --output_dir models/pt-en-ct2 --format ctranslate2`
   (documentação: <https://opennmt.net/OpenNMT-tf/serving.html>).
2. Instale a inferência: `pip install -r requirements.txt`
3. Rode o servidor desta pasta numa máquina sua:
   `OPENNMT_MODELS='{"pt-en":{"model":"models/pt-en-ct2","sp":"models/sp.model"}}' python3 server.py`
4. Exponha via HTTPS e ponha a URL `…/translate` na variável
   `OPENNMT_ENDPOINT` do projeto Cloudflare Pages `yoio`.

Contrato: `POST {"q","source","target"}` → `{"translatedText"}`.
Par sem modelo responde 501 e o site usa o fallback.
