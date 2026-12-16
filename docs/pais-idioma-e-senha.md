# País, idioma e senha

## Página de país

Na primeira abertura, antes do login, o yoio pergunta o seu país:

- **🇧🇷 BR** e **🇺🇸 EUA**: botões redondos, um toque e pronto.
- **🔎 Search**: esconde os botões e abre um campo pra digitar e confirmar
  **qualquer país**. Todos são aceitos, nenhum é recusado; país não
  reconhecido é salvo como digitado, com inglês como idioma padrão.

Quem já tinha conta também vê a página uma vez, se ainda não tiver país salvo.
Pra trocar depois: **Configurações → País / idioma**.

## Idiomas

O yoio fala e pesquisa na língua do seu país. Idiomas da interface e das
respostas: português, inglês, espanhol, francês, alemão, italiano, japonês,
coreano, chinês, russo, árabe e hindi.

- A resposta final é traduzida do português pra língua do usuário quando
  necessário (links e e-mails são protegidos na tradução).
- A pesquisa é localizada: Wikipédia e Wikcionário na língua do usuário,
  notícias com país/idioma certos, clima e mapas com nomes no idioma local.
- Em português do Brasil, nada muda: ele fala como sempre falou.

## Senha gerada

- O botão **🎲 Gerar senha** no login, o comando `!senha` e a linha
  **Minha senha** em Configurações usam **a mesma senha**, salva no aparelho.
- Os números vêm do **random.org**. Sem internet, o aparelho gera localmente
  com `SecureRandom` e avisa que foi local.
- Ao ver a senha, abre o pop-up:

  > **Sua senha atual**
  > sua senha atual, por favor não releve a ninguém

- A senha nunca é registrada em log nem entra na exportação de dados locais.
- A senha mostrada é a **salva neste aparelho**. No servidor, a conta
  guarda só o **hash** (PBKDF2) — não dá pra recuperar a senha de lá.

## Nome sem ser o user (12.1)

- Nome de exibição separado do @username: o user continua o mesmo pra
  entrar, o nome é como o yoio te chama e aparece no menu e em
  **Configurações → Nome**.
- Sem nome, ele pergunta **"qual e seu nome!"** uma vez; a próxima
  resposta curta vira o nome ("depois" pula). Troca depois com
  `muda meu nome pra X`, nas Configurações ou em yoio.is-a.bot/conta.
- O nome fica no aparelho e na conta no servidor (campo `nome`,
  `PUT /api/conta` com o token da sessão).
- `dados da minha conta`, `qual meu nome` e `qual meu user` respondem
  com os dados reais da conta logada, sem senha/hash/token.

## Easter egg dos EUA (10.5)

Se o usuário dos EUA (idioma inglês) falar só `yoio`, ele responde
`hey it's me, it's Verity`. Em outro país/idioma, a frase não aparece.
