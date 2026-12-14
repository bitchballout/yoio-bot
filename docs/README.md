# Documentação do yoio

O **yoio** é um chatbot brasileiro, open source (MIT), feito inteiramente com
regras. **Sem IA, sem modelo de linguagem.** Modelo atual: **Yoio 3.0
Hummingbird (Beija-Flor)**, motor **YIO-2**, app Android na versão **10.4**.

Versão bonita desta documentação: <https://yoio.is-a.software/docs>

## Quem controla o yoio?

Curto e direto:

- **As regras decidem** o que fazer com cada mensagem.
- **O Markov monta** o texto da resposta.
- **A pesquisa e a memória** dão o conteúdo.
- **O yoio é o bot inteiro**: regras + Markov + pesquisa + memória + dicionário.

O Markov não manda no bot. Ele é só a parte que escreve, costurando palavras
aprendidas na hora, sem frase pronta e sem copiar a fonte.

## Nesta pasta

| Documento | O que explica |
| --- | --- |
| [como-funciona.md](como-funciona.md) | O caminho de uma mensagem, regras, Markov, pesquisa, memória e dicionário |
| [comandos.md](comandos.md) | Comandos de sorte (`!chance`, `!ship`, `!dado`...), `!senha`, `!status` e `!zoar` |
| [pais-idioma-e-senha.md](pais-idioma-e-senha.md) | Página de país, idiomas, pesquisa localizada e a senha gerada |
| [indexacao.md](indexacao.md) | `tools/indexar.py`: um código avisa todos os indexadores |
| [material-3.md](material-3.md) | Componentes Material 3 estudados e como o yoio aplica (estilo Google, limpo) |
| [fdroid/](fdroid/) | Material de submissão ao F-Droid |

## Links

- Site: <https://yoio.is-a.software>
- Baixar: <https://yoio.is-a.software/download>
- Documentação no site: <https://yoio.is-a.software/docs>
- Comandos no site: <https://yoio.is-a.software/comandos>
- Código do app: <https://github.com/bitchballout/yoio-bot>
- Código do motor: <https://github.com/bitchballout/yoio-motor>
- Releases (APK assinado): <https://github.com/bitchballout/yoio-bot/releases>
