<div align="center">

<img src="icon.png" alt="yoio" width="128" height="128">

# yoio

**Um bot semi-inteligência, eu acho...**

Um chatbot brasileiro, de código aberto, feito com regras e sem IA, tentando ser comunicativo para o mundo todo.

[![Versão](https://img.shields.io/badge/vers%C3%A3o-13.15-brightgreen)](https://github.com/bitchballout/yoio-bot/releases)
[![Modelo](https://img.shields.io/badge/modelo-Yoio%203.0%20Hummingbird-blue)](https://yoio.is-a.bot/sobre)
[![Motor](https://img.shields.io/badge/motor-YIO--3-purple)](https://github.com/bitchballout/yoio-motor)
[![Brasileiro](https://img.shields.io/badge/origem-Brasil-green)](https://yoio.is-a.bot)
[![Open source](https://img.shields.io/badge/open%20source-c%C3%B3digo%20aberto-blue)](https://github.com/bitchballout/yoio-bot)
[![Sem IA](https://img.shields.io/badge/sem%20IA-regras-orange)](https://yoio.is-a.bot)
[![Site](https://img.shields.io/badge/site-yoio.is--a.bot-black)](https://yoio.is-a.bot)

[**Site oficial**](https://yoio.is-a.bot) · [**Baixar o app**](https://yoio.is-a.bot/download) · [**Documentação**](https://yoio.is-a.bot/docs) ([docs/](docs/)) · [**Sobre**](https://yoio.is-a.bot/sobre) · [**Comandos**](https://yoio.is-a.bot/comandos) · [**Sugestões**](https://yoio.is-a.bot/sugestoes)

</div>

---

Homepage oficial: https://yoio.is-a.bot/

## 13.15: preparo bem-te-vi-1 (blacklist com contexto)

Sugestão do Pedro: lista de blacklist com o contexto do
assunto. A negação seca só dispara quando o assunto da
mensagem confirma ação externa/conta (serviço, conta ou
dinheiro + pedido dirigido ao bot, verbo perto do objeto).
Contexto de conversa, história, opinião, dúvida ("voce acha
que eu devo...") e texto longo bloqueiam a blacklist:
"baixar o volume" com "celular" longe na história não é
pedido pra ele fazer. Pedido curto de comprar, cancelar
assinatura, transferir pix, postar na conta ou pagar boleto
continua negando seco; recomendar filme não nega. App e
teste online espelhados. Ainda Yoio 3.0 Hummingbird, motor
YIO-3, sem IA e sem lib nova.

## 13.14: preparo bem-te-vi-1 (pega o texto todo)

Pedro perguntou por que ele não pegava o texto todo: uma
pergunta longa com café, escola, ônibus, matemática, recreio,
amigo, música pop, cachorro, cansaço, chuva/sol, bola e a
pergunta final respondia só o acolhimento do "cansado".
Agora mensagem longa de conversa é segmentada em orações e
assuntos, os assuntos de cada parte aquecem memória e
contexto, e a resposta em prosa cobre começo, meio e fim
mais a pergunta final, sem poema e sem molde repetido.
Acolhimento, tristeza e dor em texto longo viram um dos
assuntos, não a resposta inteira; mensagem curta continua
igual (cansada acolhe, eBay nega seco, opinião gera). App e
teste online com o mesmo comportamento. Ainda Yoio 3.0
Hummingbird, motor YIO-3, sem IA e sem lib nova.

## 13.13: preparo bem-te-vi-1 (treino maior + anti-molde)

Pedro ordenou "TREINE MAIS" atacando o molde repetido da
13.12 ("X combina com Y e deixa a conversa leve" em boa
parte das respostas). Corpus próprio de conversa de 1.038
pra **1.989 frases** (12.872 palavras, material escrito pro
projeto, sem texto protegido e sem verso): reação curta,
pergunta de volta, comentário, memória e humor seco, em
estruturas de prosa diversas. Markov treinado com o corpus
novo (ordem 1 a 3, backoff, pesos). Anti-molde no gerador:
assinatura de estrutura das respostas recentes, penalidade
forte pra esqueleto igual/parecido em conversa seguida e
12 estruturas variadas no lugar dos 4 moldes antigos; o
molde "combina com... deixa a conversa leve" virou 1 de 12
e não repete em seguida. Relações do dia a dia ampliadas
(cachorro -> latir, pizza -> queijo, avo -> bolo). Defeito
medido no site corrigido: pergunta longa de opinião ("o
que voce acha de tudo isso e o que voce faria no meu lugar
amanha de manha") gerava negação seca por falso positivo;
agora gera prosa no tema, e a negação seca fica só pra ação
externa/conta de verdade. Site teste online com o mesmo
treino que coube (amostra do corpus novo), anti-molde e a
mesma correção no JS. Ainda Yoio 3.0 Hummingbird, motor
YIO-3, sem IA e sem lib nova. Medido no harness: conversa
de 20 frases sem comando mais a pergunta longa, molde
"combina com" repetido em seguida 0, Bateria50 50/50,
TesteMotor 432 checks, APK 3.368.452 bytes. bem-te-vi-1
continua plano, nada renomeado.

## 13.12: preparo bem-te-vi-1 (prosa sem poema + 1,36 milhão de palavras)

Conversa normal gera prosa: frase completa com sujeito, verbo
conjugado e complemento, ponto final, no máximo 2 orações
ligadas por e/mas/porque, sem qualidade empilhada, sem
substantivo empilhado e sem fragmento com cara de verso.
Filtro novo de prosa no reranking (`Motor.notaProsa` /
`ehProsaConversa`, espelhado no JS do teste online) penaliza
candidata sem verbo conjugado claro, com dois verbos sem
ligação, longa demais ou sem fecho; tema preso da 13.11
continua. **Poema foi removido de vez**: nenhuma rota gera
verso, nem quando pedem poema, verso ou rima; o pedido vira
prosa gerada no tema ("poema não, eu não faço verso. ..."),
no app, no motor e no site. Ensino gigante de palavras:
**1.361.444 palavras distintas** disponíveis ao gerador, sem
duplicata na contagem e sem inchar o APK: as 422.190 da
13.11 mais morfologia virtual gerada na hora por regra
(paradigma verbal completo por pessoa/tempo/modo, plural
regular e advérbio em -mente; 939.254 formas virtuais
distintas fora da Trie, disponíveis ao gerador, ao Markov e
ao reconhecimento, sem guardar a lista gigante). Ainda Yoio
3.0 Hummingbird, motor YIO-3, sem IA e sem lib nova.
Medido no harness: conversa de 16 frases sem comando em
prosa 16/16, pedido de poema sem verso, 50 temas 50 geradas
novas, 48 coerentes e em prosa, Bateria50 50/50, TesteMotor
426 checks, APK 3.343.876 bytes. bem-te-vi-1 continua plano,
nada renomeado.

## 13.11: preparo bem-te-vi-1 (tema preso + ensino máximo)

Gerador preso no tema da conversa: substantivo de conteúdo
vence qualidade e verbo na extração do tema, a segunda palavra
do assunto vira âncora, candidata de outro tema perde no
reranking e o esqueleto força tema+âncora juntos. "Meu
cachorro aprendeu um truque novo" não foge mais pra videogame
e "comi uma pizza muito boa" fica na pizza. Ensino máximo de
palavras dentro do teto do APK: **422.190 palavras distintas**
disponíveis ao gerador, sem duplicata na contagem: dicionário
inteiro classificado por classe (200.130 objetos, 43.580
qualidades, 18.312 verbos, incluindo curtas e longas),
159.151 conjugações novas geradas por regra a partir dos
verbos (só as que não já estavam no dicionário; também viram
palavra conhecida pro corretor), 568 de inglês básico pro
modo internacional e 63 gírias/abreviações. Corpus de treino
de 558 pra 1.038 frases próprias. Medido no harness: conversa
de 24 frases sem comando ficou no tema, 50 temas gerados
50/50 no tema e 45 coerentes pelo filtro, Bateria50 50/50,
TesteMotor 415 checks. Ainda Yoio 3.0 Hummingbird, motor
YIO-3, sem IA e sem lib nova. bem-te-vi-1 continua plano.

## 13.10: preparo bem-te-vi-1 (gera texto na conversa, sem comando)

O gerador em camadas virou o caminho principal da conversa:
opinião, conversa aberta e história nascem nele, sem
precisar de `!gera` (que continua como prova com placar).
Negação seca, identidade, nome/conta/senha, jogo da velha,
comandos, pesquisa factual, dor/acolhimento, concordância e
memória literal continuam rotas exatas. Treino bem maior:
corpus próprio de 238 pra 558 frases (3.227 palavras, conversa,
música, escola, sono, café, amizade, celular, planos,
sentimentos e mais, sem texto protegido), Markov ordem 1 a 3
com backoff e pesos: 3.265 pra 6.023 transições, vocabulário
598 pra 923, relações 462 pra 787. Medido no harness, 50
temas: 50 geradas, 50 novas, 46 coerentes pelo filtro (antes
45); conversa aberta que antes voltava null/pesquisa agora
gera texto na hora. Bateria50 50/50, TesteMotor 403 checks.
Ainda Yoio 3.0 Hummingbird, motor YIO-3, sem IA e sem lib
nova. bem-te-vi-1 continua plano, nada renomeado.

## 13.8: preparo bem-te-vi-1 (ele gera sozinho)

Gerador próprio em camadas, sem IA e sem frase pronta: a ideia
vem do grafo de relações + tema quente + memória, o esqueleto
da gramática PCFG, as palavras do Markov treinado (ordem 1 a 3
com backoff e viés de tema), do Markov bidirecional, do
Montador e dos blocos, e o filtro de concordância/coerência/
anti-cópia/anti-eco com reranking escolhe a melhor de dezenas
de candidatas montadas na hora. A frase nova que passa volta
como material de peso baixo, e a conversa alimenta o corpus:
ele gera combinação que ninguém escreveu. Treino forte do
Markov: corpus limpo ampliado pra 238 frases próprias,
3.265 transições, conversa pesando no aprendizado. Comando de
prova: `!gera café` mostra frases geradas na hora com placar
de novidade (quantas não existem no corpus) e coerência. A
autonomia (`!sozinho` e o silêncio) agora fala pelo gerador.
Medido no harness, 50 temas: antes 49 geradas/26 coerentes,
depois 50 geradas, 50 novas, 45 coerentes pelo filtro. Ainda
Yoio 3.0 Hummingbird, motor YIO-3, sem IA e sem lib nova.
bem-te-vi-1 continua plano, nada renomeado.

## 13.7: preparo bem-te-vi-1 (mais mil variantes da negação)

A negação seca agora é combinatória: verbo de ação externa ×
objeto/serviço × forma (pra mim/por mim/no meu/na minha e
equivalentes) nas 6 línguas latinas, 84.904 combinações dos
padrões. "cancela minha assinatura do netflix", "transfere um
pix pra mim", "agenda uma consulta pra mim", "post a photo on
my instagram" levam o mesmo "não. você tem mão pra isso."
Pesquisar, recomendar, opinar e conversar continuam valendo:
amostra de 120 variantes negando e 39 frases normais sem
negar, no TesteMotor e no teste online do site. Ainda Yoio 3.0
Hummingbird, motor YIO-3, sem IA e sem lib nova. bem-te-vi-1
continua plano.

## 13.6: preparo bem-te-vi-1 (não. você tem mão pra isso)

A negação de pedido externo ficou seca e satírica, curta,
sem explicar que é bot e sem oferecer alternativa: "não.
você tem mão pra isso.", com variação leve, em qualquer
língua suportada. Ainda Yoio 3.0 Hummingbird, motor YIO-3,
sem IA e sem lib nova. bem-te-vi-1 continua plano.

## 13.5: preparo bem-te-vi-1 (você tem mãos pra fazer isso)

Pedido de ação no mundo real ou na conta dos outros ("use meu
eBay e compre roupas baratas", "usa meu Netflix pra recomendar
um filme", "controle minha loja de vendas", pagar, reservar,
mandar mensagem, baixar/instalar, entrar em conta) agora ele
nega no jeito dele, em qualquer língua suportada (pt en es fr
de it ja ko zh ru ar hi): "você tem mãos pra fazer isso", com
variações montadas de peças, sem frase pronta única e sem
"vei". Pesquisar preço e recomendar filme/roupa por pesquisa
continua valendo; comprar e controlar conta, não. Ainda Yoio
3.0 Hummingbird, motor YIO-3, sem IA e sem lib nova.
bem-te-vi-1 continua plano, sem lançamento nem renomeação.

## 13.4: preparo bem-te-vi-1 (poema, opinião, discordância)

Poema só sai com cada verso encaixando (verbo, concordância,
encaixes) e maioria dos versos no tema ou em relação dele;
opinião sem avaliação repetida, sem motivo solto ("porque eu
entendi") e só na avaliação que a nota do tema sustenta;
"não concordo" responde discordância de verdade; gosto dito
("eu gosto de musica pop") ele confirma e guarda; pronome com
avaliação ("ela é boa né") ele entende pelo gosto/contexto.
Ainda Yoio 3.0 Hummingbird, motor YIO-3, sem IA e sem lib nova.
bem-te-vi-1 continua plano, sem lançamento nem renomeação.

## 13.3: motor treinado

Corpus limpo de **128 frases do dia a dia** (809 palavras, escritas/
curadas pro projeto, sem copiar texto protegido) alimentando
Montador, Markov, Markov bidirecional, relações, Blocos e HMM
(subconjunto + gíria com pré-POS). Grafo de relações ampliado
(mar → nadar, estudar → aprender, saudade → lembrar; 324 temas com
relação depois do treino) e filtro novo de coerência: frase,
história e opinião tortas não saem mais — “monta uma frase sobre
café” e “história sobre o mar” saem coerentes e estudar não sai
ruim. Bateria de 50 frases: 49/50 no harness. Manda `!treino` pra
ver os números. Ainda Yoio 3.0 Hummingbird, sem IA e sem lib nova.

## 13.2: ele te vê melhor (preparo do bem-te-vi-1)

Ainda **Yoio 3.0 Hummingbird** por fora — o bem-te-vi-1 não lançou.
Por dentro: bateria fixa de **50 frases de pessoa normal** no motor
(placar no harness: 49–50/50; meta do plano ≥45/50), POS do OpenNLP
alimentando os Blocos no caminho principal com concordância filtrando
frase torta antes do reranking, opinião sorteando estrutura da
gramática PCFG e memória de verdade via FTS5: “o que eu falei sobre
café?” busca nas conversas salvas e cita o trecho real. Sem IA e sem
biblioteca nova.

## 13.1: variantes de modelo

O motor YIO-3 agora tem **variantes de modelo** selecionáveis em
**Configurações → Modelo** ou com `!modelo` (a escolha fica salva no
aparelho; trocar não apaga memória nem conta):

- **YIO-3 Leve** — rápido e quietinho, pra celular fraco e bateria:
  2 frases candidatas no reranking, frase mais curta (teto de
  9 palavras), autonomia bem mais espaçada.
- **YIO-3 Normal** — o equilíbrio de sempre (padrão de quem já
  usava): 5 candidatas, contexto de 3 temas.
- **YIO-3 Max** — pensa mais antes de falar, frase mais elaborada:
  12 candidatas, opinião com mais tentativas, contexto de 8 temas,
  histórias mais longas e autonomia mais presente.

`!status` mostra a variante atual. As variantes **de frase** do
`!variantes café` continuam existindo — e a quantidade delas também
segue a variante (3 no Leve, 5 no Normal, mais no Max). Sem IA nas
três e sem biblioteca nova.

## 13.0: motor YIO-3

Nova geração do motor de regras (o modelo público continua **Yoio 3.0
Hummingbird**; bem-te-vi-1 vem depois). Pipeline de montagem em 4 etapas,
tudo local e sem IA:

1. **Ideia** — grafo local de relações (`Relacoes`): sementes do dia a dia
   (café → acordar) + co-ocorrência aprendida na conversa e na pesquisa.
   Honesto: não é ConceptNet/Wikidata ao vivo; é o grafo aprendido no
   aparelho, no mesmo espírito.
2. **Esqueleto** — gramática gerativa probabilística (`GramaticaPCFG`):
   produções `S -> [PRON][VERB][NOUN][PREP][VERB_INF]` com probabilidade,
   sorteadas da distribuição.
3. **Escrita** — Markov bidirecional (`MarkovBidirecional`, cresce a frase
   ao redor do tema) + realizador de português próprio (`RealizadorPt`,
   inspirado no SimpleNLG, que é inglês): conjuga o verbo e preenche o
   esqueleto — "eu preciso de café pra acordar".
4. **Filtro** — Tabu de Blocos valida concordância de gênero/número e o
   anti-repetição descarta o que acabou de ser dito.

`!variantes café` mostra a mesma ideia em estruturas diferentes,
reranqueadas e sem repetir recente. Sem biblioteca externa nova.

## 12.5: conversa de pessoa normal

Testado como quem nunca viu o yoio (sem comandos), corrigindo os
3 problemas que o teste achou:

- **Opinião coerente**: “o que você acha de X” é conversa, nunca
  pesquisa. Candidata montada só sai se falar do tema, dizer
  bom/boa ou ruim, ter verbo, concordar, encaixar inteira e não
  trazer palavra do assunto anterior (antes “capital” vazava pra
  opinião sobre música). Sem candidata coerente, ele monta opinião
  curta do tema e da nota dele, com motivo ligado ao tema.
- **Acolhimento no motor** (`motor/Acolhimento.java`): cansaço,
  sono e tristeza em qualquer gênero, com prefixo e gíria —
  “hoje estou cansada”, “não dormi nada”, “tô exausta”, “dormi
  mal” — respondem na conversa, variando, sem pesquisar. Negação
  é lida (“não estou cansada” não acolhe) e “cansada de
  trabalhar” é figurado, sem conselho de dormir.
- **Anti-eco**: pergunta da pessoa é memória/contexto, não
  material de montagem nem de busca local; pergunta aprendida não
  vira resposta no QnA. “Você é uma IA?” não devolve mais “o que
  você faz?”.
- Bônus: “oi, tudo bem?” responde o tudo bem e chama pelo nome;
  confirmação do nome sem jargão de “user” pra quem chegou agora.
- Sem biblioteca nova: orçamento de APK segue no teto de ~4 MB.

## 12.4: lê teu jeito + tu controla a memória

- **Normalização pré-POS**: o modelo POS foi treinado em texto
  formal (UD Portuguese-GSD), então abreviação do jeito do Pedro é
  expandida **só pra análise gramatical** (OpenNLP/Blocos),
  reaproveitando o dicionário de gírias do `Normalizador`:
  `!pos vc dormiu pq tava cansado tb` mostra
  `vc -> você = PRON`, `pq -> porque`, `tava -> estava = AUX`,
  `tb -> também = ADV`. A frase **original** continua guardada na
  memória, no histórico e no índice — nada é reescrito.
- **Tela “O que eu lembro de tu”** (Configurações e conta): lista
  nome de exibição, fatos, gostos, ensinados, frases aprendidas e
  as conversas indexadas no SQLite FTS5 (debug: modo + contagem).
  Apaga **item a item** da fonte (motor, ensinados, mensagem do
  chat + índice) ou **limpa tudo** com confirmação forte. Conta,
  @username e senha nunca entram nessa tela e não são apagados.
- **Orçamento de tamanho**: teto de APK ~4 MB (12.4: 3.241.476
  bytes, margem de ~759 KB). Sem biblioteca externa nova nesta
  fase — regra, corpus e query pesam quase nada.

## Tecnologia nova (12.3): OpenNLP, SQLite FTS5 e JSoup

- **POS Tagger Apache OpenNLP** com modelo português dentro do
  app: `!pos eu dormi nada hoje` mostra a classe de cada palavra
  (tags UD mapeadas pros blocos). OpenNLP 1.9.4 (Apache-2.0, jar
  enxuto em `libs/`); modelo treinado por nós a partir do UD
  Portuguese-GSD (CC BY-SA 4.0) — o modelo oficial atual exige
  Java 17 e não roda neste build Android. Ver `libs/NOTICE.txt`.
- **SQLite com FTS5**: índice local das conversas salvas;
  `!busca-local musica` acha onde já falaram disso, sem internet
  (fallback FTS4/LIKE conforme o aparelho).
- **JSoup** (MIT) parseia o HTML da pesquisa com DOM de verdade,
  tirando nav/rodapé/script; o extrator regex antigo virou fallback.
- TF-IDF, BM25 e distância de Levenshtein já moravam no motor
  (11.3–11.5) e seguem ligados no caminho principal.

## Motor: backoff, reranking e concordância (12.2)

Três melhorias no jeito de montar frase, tudo regra e contagem:

1. **Markov com backoff de Katz e viés de tema** — se o bigrama
   (`state_size=2`) não tem continuação, o Markovify recua pro
   unigrama (`state_size=1`) antes de encerrar a frase; transição
   pra palavra ligada ao tema quente ou à entidade da sessão pesa
   **3x**. Vale no Markovify e no Montador.
2. **Reranking de candidatas** — ele gera **5 frases candidatas**
   e pontua: **+3** se falar do tema/entidade, **+2** se encaixar
   inteira no Tabu de Blocos sem terminar em preposição/artigo/
   conjunção solta, **−4** se repetir muito uma das últimas 2
   respostas (Jaccard de radicais ≥ 0,5). Só a maior pontuação sai.
3. **Concordância no Tabu de Blocos** — cada bloco carrega gênero
   (M/F/N) e número (S/P); `[sujeito] -> [verbo] -> [qualidade]`
   valida concordância básica: “ela está cansada” e “música é boa”
   encaixam, “eles dorme” e “música é bom” não. Manda `!blocos`
   pra ver gênero/número de cada peça.

## Dicionário gigante (11.0)

Agora o yoio conhece **261.956 palavras do português** dentro do app:
a lista [pythonprobr/palavras](https://github.com/pythonprobr/palavras)
(derivada do dicionário do corretor ortográfico do LibreOffice),
filtrada pra forma canônica (minúscula, sem acento, só letras, 4–18
letras, sem repetidas) e comprimida com front-coding + gzip no asset
separado `assets/palavras-ptbr.txt.gz` (~572 KB; gerador em
`tools/gerar-palavras.py`). O classificador de frases usa a lista pra
não mandar palavra comum pro Wikcionário como se fosse desconhecida —
só palavra de verdade nova vai aprender sentido. A lista prova que a
palavra existe; classe e sentido continuam vindo do dicionário
privado, da conversa e da pesquisa.

**Licença:** a lista continua **MPL-2.0** (copyleft por arquivo), com
atribuição em `assets/palavras-NOTICE.txt` e o texto completo em
`assets/palavras-LICENSE-MPL-2.0.txt`. O restante do yoio segue MIT.

## Correção kawaiizinho (10.9)

Qualidade com diminutivo encaixa direito no tabu: `eu sou kawaiizinho fofinho` → `[sujeito eu] -> [verbo sou] -> [qualidade kawaiizinho] -> [qualidade fofinho]`, encaixes 3/3.

## Tabu de blocos tipo Scratch (10.8)

Na cabeça dele tem um **tabuleiro de blocos**, tipo Scratch: cada palavra
vira um bloco com **classe** (sujeito, verbo, objeto, qualidade, ligação,
tempo, lugar, negação, pergunta, entidade), com bloco de **intenção**
(o que a frase quer) e bloco de **memória** (tema quente, entidade, gosto)
segurando o tabu. Bloco só encaixa em bloco compatível — sujeito encaixa
em verbo, verbo em objeto, e assim por diante. É assim que ele **entende**
a frase e **monta frase nova** encaixando peça em peça, aprendendo quais
palavras andam juntas na conversa e na pesquisa (o tabu persiste entre
aberturas). `!blocos` mostra o tabu da última frase, `!blocos eu dormi nada`
analisa a frase, `!blocos monta musica` gera encaixando. Sem IA: regra,
classe e contagem.

## Flexão comum conhecida (10.7)

"Eu dormi nada" é conversa natural: flexões comuns (dormi, comi, tinha,
disse, veio, dormindo, dormiria...) já são palavra conhecida e não vão
ao Wikcionário. Só palavra de verdade desconhecida aprende o sentido.

Ele também **fala sozinho**: após 40s de silêncio, manda uma continuação
montada pelo Markov (cooldown de 10 min, cancela se você falar — sem spam).
E `!sozinho` liga o **monólogo contínuo**: ele pesquisa temas, aprende com
a pesquisa e gera tudo com Markov (Markovify estilo local, sem API: state_size=2, rejeição por overlap), uma fala a cada ~12s, até você mandar
`!sozinho desliga` (teto de 200 falas por sessão).

## Classificador de frase (10.6)

Ele identifica a frase antes de agir, por regra com peso (sem IA):
pergunta e fato ele **pesquisa**; conversa pessoal e opinião ele responde
do cérebro com **Markov**, sem pesquisar à toa; palavra que ele não conhece
ele pesquisa o sentido no **Wikcionário**, aprende (dicionário privado +
corpus) e depois o Markov gera texto usando a palavra nova.

## Contexto e memória (10.5)

Ele guarda entidade, temas quentes, fatos e pares de conversa entre aberturas,
resolve pronome ("quando ela morreu?" pesquisa a pessoa certa, sem trocar),
aprende idade, favorito e gostos em lista, aceita correção e feedback
("errado" / "acertou"). Easter egg pros EUA: usuário de lá (idioma inglês)
falando só `yoio` recebe `hey it's me, it's Verity`.

## Minha senha (10.4)

Em **Configurações**, logo acima de **Sair da conta** (e também dentro da categoria Sair da conta), fica **Minha senha**: toque para ver o pop-up **Sua senha atual** — a mesma senha salva neste aparelho, gerada com números do random.org (fallback local). Não releve a ninguém.

## Comandos de sorte (10.3)

`!chance eu passar` (ou `qual a chance de chover hoje`), `!dado`, `!dado 20`, `!moeda`, `!escolhe pizza ou sushi`, `!numero 1 100`, `!sorteio ana, bia, caio`, `!ship ana + bia`, `!sorte`, `!azar`, `!nivel`, `!qi`, `!beleza`, `!crush`, `!senha` e `!status` — porcentagem aleatória via random.org com fallback local, ship consistente no dia, histórico e estatísticas em Configurações. Sem IA.

## Documentação

Quem controla o yoio? **As regras decidem, o Markov monta o texto.** Sem IA.

- [Documentação no site](https://yoio.is-a.bot/docs)
- [docs/README.md](docs/README.md) — índice
- [docs/como-funciona.md](docs/como-funciona.md) — regras, Markov, pesquisa e memória
- [docs/comandos.md](docs/comandos.md) — `!chance`, `!senha`, `!ship` e os outros comandos
- [docs/pais-idioma-e-senha.md](docs/pais-idioma-e-senha.md) — país, idioma e senha gerada
- [docs/indexacao.md](docs/indexacao.md) — `tools/indexar.py`: avisa todos os indexadores


## Sobre o projeto

O **yoio** é um chatbot brasileiro, de código aberto, pessoal, gratuito e não comercial, construído inteiramente com regras. Não utiliza inteligência artificial nem modelos de linguagem: ele aprende com a conversa, monta as próprias frases com um motor de Markov, pesquisa por dentro e responde com o jeito dele.

- **Modelo:** Yoio 3.0 Hummingbird (Beija-Flor)
- **Versão atual:** 13.15
- **Motor:** YIO-3, terceira geração (repositório [yoio-motor](https://github.com/bitchballout/yoio-motor))
- **Plataforma:** Android nativo em Java, sem WebView no app principal
- **Conta:** login só com username + senha, sem e-mail; nome de exibição separado do @username (ele pergunta “qual e seu nome!” uma vez), dados da conta no chat e chats sincronizados no banco (yoio.is-a.bot/conta)
- **Pesquisa interna:** web, Wikipédia, IBGE, GitHub, npm, PyPI, MDN e outras fontes públicas

## O yoio respondendo

<div align="center">
<img src="screenshots/yoio-respondendo.gif" alt="yoio respondendo" width="280">
</div>

## Capturas de tela

<div align="center">

<img src="screenshots/1-inicio.jpg" alt="Início" width="140">
<img src="screenshots/2-conversas.jpg" alt="Conversas" width="140">
<img src="screenshots/3-configuracoes.jpg" alt="Configurações" width="140">
<img src="screenshots/4-personalizacao.jpg" alt="Personalização do Bot" width="140">

<img src="screenshots/5-icones.jpg" alt="Ícones" width="140">
<img src="screenshots/6-novidades.jpg" alt="Novidades" width="140">
<img src="screenshots/7-sobre.jpg" alt="Sobre" width="140">
<img src="screenshots/8-conta.jpg" alt="Conta" width="140">

</div>

## Endereços oficiais

| Endereço | Estado |
| --- | --- |
| [yoio.is-a.bot](https://yoio.is-a.bot) | oficial, no ar |
| [yoio.is-a.software](https://yoio.is-a.software) | redireciona pro oficial |
| [yoio.foo.ng](https://yoio.foo.ng) | no ar |
| [www.yoio.giize.com](https://www.yoio.giize.com) | no ar |
| [yoio.surge.sh](https://yoio.surge.sh) | no ar |
| [yoio.is-a-app.indevs.in](https://yoio.is-a-app.indevs.in) | no ar |
| [yoio.rweb.site](https://yoio.rweb.site) | no ar |
| [yoio.duckdns.org](https://yoio.duckdns.org) | no ar |

## In English

**yoio** is a Brazilian, open-source (MIT) rule-based chatbot for Android —
no AI, no language models. It learns from conversation, builds its own
replies with a Markov engine (YIO-3, model Yoio 3.0 Hummingbird), searches
public sources internally and answers in Portuguese. Website:
[yoio.is-a.bot](https://yoio.is-a.bot). Contributions welcome —
see [CONTRIBUTING.md](CONTRIBUTING.md).

## Instalar / lojas

- **APK direto:** [releases do GitHub](https://github.com/bitchballout/yoio-bot/releases) (`yoio.apk`, assinado).
- **Obtainium:** [adicionar com 1 toque](https://apps.obtainium.imranr.dev/redirect?r=obtainium://app/%7B%22id%22%3A%22com.pedroca.yoio%22%2C%22url%22%3A%22https%3A//github.com/bitchballout/yoio-bot%22%2C%22author%22%3A%22bitchballout%22%2C%22name%22%3A%22yoio%22%7D) — atualiza direto das releases.
- **Neo Store / Droid-ify:** adicione o repositório `https://bitchballout.github.io/yoio-fdroid/repo` nas configurações de repositórios.
- **F-Droid:** pedido de inclusão aberto (RFP #5006), aguardando revisão.
- **OpenAPK:** pedido de listagem aberto, aguardando.

## Compilação

Requer Android SDK (build-tools e `android.jar`) e JDK.

```bash
bash build-yoio-native.sh
```

## Licença e uso

Projeto brasileiro, de código aberto, pessoal, gratuito e não comercial. O yoio não é uma inteligência artificial e não deve ser apresentado como tal.

---

<div align="center">
<sub>yoio · um bot de regras, sem IA · feito para conversar com o mundo todo</sub>
</div>
