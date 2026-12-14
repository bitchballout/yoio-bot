# Como o yoio funciona

## Quem controla?

**As regras decidem, o Markov monta o texto.** O yoio não é uma IA e não usa
modelo de linguagem nenhum: não há LLM, não há API de IA, não há resposta
gerada por outra empresa. Tudo roda com regras escritas no código, no motor
**YIO-2**.

## O caminho de uma mensagem

1. **Você escreve** do seu jeito: gíria, abreviação, erro de digitação.
2. **As regras decidem.** O motor classifica a intenção da mensagem
   (conversa, pergunta de fato, opinião, comando, dor, emergência, conta,
   configuração...) e escolhe o caminho certo. Frase de conversa não vira
   pesquisa; pergunta de fato não vira chute.
3. **Ele se vira.** Conforme o caminho, ele consulta a memória e o dicionário
   que aprendeu, ou pesquisa por dentro em fontes públicas.
4. **O Markov monta.** A resposta é costurada na hora a partir das palavras
   aprendidas da conversa, do dicionário e da pesquisa, equilibrando fluência
   e novidade e evitando copiar trechos da fonte. Nada de frase pronta
   decorada, inclusive o antigo "Quer me contar um pouco mais?" foi removido.

## Pesquisa

- Pergunta de fato dispara pesquisa interna em fontes públicas (Wikipédia,
  Wikcionário, Wikidata, notícias, IBGE, BrasilAPI, Open Library, OpenAlex,
  Crossref, PubMed, arXiv, Nobel, Europe PMC, iTunes, Deezer, Open-Meteo,
  OpenStreetMap, entre outras), sempre APIs públicas sem chave paga.
- Ele lê as fontes por dentro, extrai o texto principal, decodifica entidades,
  resume de forma extrativa (TF-IDF/TextRank/MMR/BM25) e responde com o jeito
  dele. Os links aparecem em cards, sem despejar fonte na conversa.
- **Nome exato importa:** SOPHIE cantora não vira Sophie Charlotte. Se não
  achar a pessoa certa, ele não troca por outra.
- A Desciclopédia é paródia e só aparece no comando `!zoar <tema>`, rotulada
  como paródia. Nunca é fonte séria nem material de aprendizado.
- Dor: ao ouvir "dor", ele pesquisa `solução + a frase exata` e filtra o
  resultado. Emergência de verdade é **192** (SAMU); ele pode abrir o discador
  já preenchido, mas nunca liga sozinho.

## Memória e dicionário

- O yoio aprende cortando palavras da conversa e dos resultados de pesquisa,
  guardando no dicionário privado dele, no aparelho.
- Pares pergunta/resposta ensinados e da conversa são recuperados por
  TF-IDF/cosseno. Sem boa correspondência, ele pesquisa em vez de chutar.
- Ele lembra do contexto da conversa, do nome, dos gostos e do humor, e usa
  isso nas respostas seguintes.
- Offline: fila de mensagens, cache e dicionário continuam funcionando sem
  internet; a pesquisa espera a conexão voltar.

## Identidade

- "quem te criou?" → ironicamente, **"por alguém aí"**. O criador não é
  revelado pelo bot.
- "Apaga sua própria existência, por favor" → **"euem"**.
- Modelo: **Yoio 3.0 Hummingbird (Beija-Flor)**. Motor: **YIO-2** (a geração
  anterior era a YIO-1).

## Conta

Login por nome de usuário com senha guardada no banco do site (hash com sal),
e link mágico opcional. A senha gerada fica em **Configurações → Minha senha**,
logo acima de Sair da conta. Veja
[pais-idioma-e-senha.md](pais-idioma-e-senha.md).

## Classificador de frase (10.6)

Antes de responder, `ClassificadorFrase` (yoio-motor) lê a frase e decide
a rota por sinais com peso — sem IA, sem LLM:

1. **PESQUISAR** — pergunta factual, notícia, entidade nomeada: vai pra
   pesquisa web/Wikipédia e o resultado é resumido e aprendido.
2. **CONVERSAR** — frase pessoal ("tô pensando em criar uma lore"),
   opinião, saudação, reação, comando local: responde do cérebro
   (memória + Markov), sem pesquisar à toa.
3. **PALAVRA** — conversa com palavra desconhecida ("comprei um xablau
   ontem"): pesquisa o sentido no Wikcionário, aprende a palavra no
   dicionário privado e no corpus, e o Markov gera texto com ela.
   Palavra aprendida não é pesquisada de novo; palavra sem verbete
   não é tentada de novo por 7 dias.

"Conhecida" = dicionário privado, vocabulário aprendido do Montador,
palavras comuns do dia a dia ou flexão de uma conhecida
(comprei/comprando → comprar; 10.7: dormi/comi/tinha/disse/veio e
outras flexões comuns também — "eu dormi nada" é conversa, não
dicionário). Nome próprio com maiúscula é entidade,
não palavra de dicionário.


## Falar sozinho e monólogo (10.7)

Após 40s de silêncio, o yoio pode mandar uma continuação montada pelo
Markov a partir do assunto da conversa/memória — no máximo uma por
silêncio, com cooldown de 10 minutos, cancelando se a pessoa falar ou
digitar, e nunca depois de comando, dor ou despedida. Desligável em
Configurações (autonomia).

Com `!sozinho`, entra o monólogo contínuo: a cada ~12s ele gera uma
fala com Markov; a cada 3 ciclos, pesquisa um tema antes, aprende com
a pesquisa (recorta e guarda no cérebro) e gera a fala com o que
aprendeu — sem despejar a pesquisa. `!sozinho desliga` para,
`!sozinho status` mostra o estado, e há teto de 200 falas por sessão.
A geração usa Markovify estilo local (`motor/Markovify.java`, Java puro,
sem API): cadeia com state_size configurável, make_sentence com
tentativas e rejeição por overlap (não copia frase do corpus), frase
curta, começo pela palavra dada e combinação de modelos com pesos.
Frase montada passa por filtro de naturalidade: verbete cru de
dicionário ("dormi flexão de dormir...") não vaza pra conversa.

## Dialetos do Brasil inteiro (11.1)

**546 expressões regionais de 20 regiões** no dicionário, com
significado e exemplo: a base
[mvfsillva/dialetus-service](https://github.com/mvfsillva/dialetus-service)
(alagoanes, baianes, gauches, mineires, paulistes e mais 15), convertida
pra TSV + gzip no asset `assets/dialetus.txt.gz` (~19 KB; gerador em
`tools/gerar-dialetus.py`). A API pública original caiu, então os dados
vão embutidos no app, sem depender de servidor. `!dialeto` mostra uma
expressão qualquer, `!dialeto baita` e `significado de oxente` explicam
com região e exemplo, gíria regional não vai mais pro Wikcionário como
desconhecida, e os exemplos alimentam o corpus do Markov.

**Licença:** MIT, Copyright (c) 2018 Marcus Silva, com atribuição em
`assets/dialetus-NOTICE.txt` e o texto completo em
`assets/dialetus-LICENSE-MIT.txt`.

## Dicionário gigante (11.0)

261.956 palavras do português no app, da lista
[pythonprobr/palavras](https://github.com/pythonprobr/palavras)
(derivada do dicionário LibreOffice pt_BR), filtrada (forma canônica,
só letras, 4–18 letras, sem repetidas) e comprimida com front-coding
+ gzip em `assets/palavras-ptbr.txt.gz`. O classificador consulta a
lista antes de declarar uma palavra desconhecida: palavra comum é
conversa, só palavra nova de verdade vai ao Wikcionário aprender o
sentido. A lista só prova existência — classe/sentido vêm do
dicionário privado, da conversa e da pesquisa. Licença da lista:
**MPL-2.0** (arquivo separado, `assets/palavras-NOTICE.txt` +
`assets/palavras-LICENSE-MPL-2.0.txt`); o resto do yoio é MIT.

## Correção kawaiizinho (10.9)

Diminutivo de qualidade (`kawaiizinho`, `fofinho`, `bonitinha`) é bloco de qualidade e encaixa depois do verbo, sem cair em palavra desconhecida.

## Tabu de blocos tipo Scratch (10.8)

`motor/Blocos.java`: cada palavra é um bloco com classe (sujeito, verbo,
objeto, qualidade, ligação, tempo, lugar, negação, pergunta, entidade ou
desconhecida), classificada pelo dicionário privado, por léxicos, pela
forma da palavra (sufixo) e pelo que ele já viu encaixar. O tabuleiro de
uma frase junta bloco de **intenção** (conversa, pessoal, opinião,
pergunta...), bloco de **rota** (pesquisar/conversar/palavra), blocos de
**memória** (tema quente, entidade, gosto) e os blocos de palavra, com
encaixe validado par a par: só classe compatível gruda (sujeito→verbo→
objeto→tempo encaixa; sujeito→sujeito não). Gerar é encaixar: padrão de
encaixe pela intenção, peças puxadas do tabu com peso de quem já andou
junto do tema, concordância sujeito/verbo (eu durmo / ela dorme) e, na
opinião, qualidade bom/ruim conforme a nota aprendida. O tabu aprende com
conversa e pesquisa e persiste junto do contexto. No app: `!blocos`,
`!blocos <frase>` e `!blocos monta <tema>`; metade das falas autônomas
(!sozinho) já nasce encaixando blocos.
