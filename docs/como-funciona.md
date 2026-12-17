# Como o yoio funciona

## Quem controla?

**As regras decidem, o Markov monta o texto.** O yoio não é uma IA e não usa
modelo de linguagem nenhum: não há LLM, não há API de IA, não há resposta
gerada por outra empresa. Tudo roda com regras escritas no código, no motor
**YIO-3**.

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

## Corretor visível e fila offline (12.0)

- **Chip "vc quis dizer...?"** — quando o corretor fuzzy (Trie +
  Levenshtein/Jaro-Winkler) arruma uma palavra digitada, a correção
  aparece embaixo da mensagem ("vc jgoa muito" → chip "vc quis dizer
  joga?"). Tocar reenvia a frase corrigida; ignorar não trava nada, a
  resposta segue normal. Nome próprio/entidade exata (SOPHIE, Olivia
  no meio da frase), comando e domínio nunca ganham chip.
  Código: `motor/CorrecaoVisivel.java`.
- **Fila offline com card** — sem internet, pergunta de pesquisa entra
  numa fila persistida (`motor/FilaOffline.java`), com card na conversa
  listando o que está esperando e botão ✕ pra cancelar. Quando a
  conexão volta, ele pesquisa na ordem em que foi mandado e responde
  no chat de cada pergunta, sem duplicar e sem perder ao fechar o app.

## Identidade

- "quem te criou?" → ironicamente, **"por alguém aí"**. O criador não é
  revelado pelo bot.
- "Apaga sua própria existência, por favor" → **"euem"**.
- Modelo: **Yoio 3.0 Hummingbird (Beija-Flor)**. Motor: **YIO-3** (a geração
  anterior era a YIO-1).

## Conta

Login só por nome de usuário com senha guardada no banco do site (hash com sal),
sem e-mail e sem link mágico (removidos na 11.9). A senha gerada fica em **Configurações → Minha senha**,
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

## Trie, corretor de digitação e TextRank (11.5)

- **Trie / árvore de prefixos** (`motor/Trie.java`): as 261.956
  palavras do dicionário pt-BR moram numa árvore em que prefixo é
  compartilhado ("casa", "casamento" e "casarão" dividem c-a-s-a;
  são 885.652 nós, bem menos que as letras somadas). Procurar
  palavra ou completar prefixo custa o tamanho da palavra, não o
  da lista. Vê com `!prefixo casa`.
- **Corretor de digitação** (`motor/Corretor.java`): distância de
  Damerau-Levenshtein (troca de letras vizinhas custa 1) buscada
  com poda dentro da Trie — ramo que já passou do limite é
  cortado, sem varrer o dicionário todo — e Jaro-Winkler pra
  desempatar candidatas (começo igual pesa mais, porque no
  celular erra-se mais o fim da palavra). O classificador corrige
  antes de declarar palavra desconhecida: "vc jgoa muito" e
  "kawaiiznho" viram conversa conhecida, sem Wikcionário à toa.
  Empate de verdade não corrige: palavra nova continua nova.
  Vê com `!corrige kawaiiznho`.
- **Stemming reforçado** (`motor/Radical.java`, RSLP): superlativo
  (lindíssimo/lindo), -ança/-ante/-ente (esperança/esperar,
  importante/importância), futuro (cantarão/cantará/cantar),
  plural -ões→-ão (botões/botão, corações/coração) e exceções
  (lápis, ônibus) intactas. Passo nominal que cortou não deixa o
  verbal cortar de novo.
- **TextRank de verdade** (`motor/Resumo.java`): semelhança pela
  fórmula original (palavras em comum / log dos tamanhos) sobre
  radicais sem palavra de ligação, iteração até convergir, MMR
  contra repetição — e TextRank de palavras (grafo de
  co-ocorrência, janela de 4) extraindo as palavras-chave do
  texto pesquisado. Vê com `!resumo <texto grande>`.

## Naive Bayes, HMM/Viterbi e BM25 (11.4)

Mais tecnologia clássica de PLN por regra e contagem, sem IA:

- **Naive Bayes multinomial** (`motor/NaiveBayes.java`): o
  classificador probabilístico do filtro de spam. Prior da classe ×
  probabilidade de cada termo (palavra + radical + bigrama), em log,
  com suavização de Laplace. Treinado em exemplos de frase de fato
  contra frase pessoal, ele é o segundo voto da rota: placar de
  sinais apertado ele desempata, e fato com palavra nova ("preço do
  dólar", "resultado do campeonato") pesquisa em vez de cair no
  Wikcionário como palavra desconhecida. Vê com `!bayes <frase>`,
  que mostra o posterior e as palavras que empurraram.
- **HMM + Viterbi** (`motor/Hmm.java`): etiquetador clássico de
  classes. Estados ocultos são as classes dos blocos do tabu; ele
  aprende início, transição entre classes e emissão de palavra (com
  recuo pro sufixo quando a palavra é nova) de frases etiquetadas e
  de cada frase que o motor aprende. O Viterbi acha, por programação
  dinâmica em log, a sequência de classes mais provável da frase
  inteira — palavra desconhecida ganha classe pelo contexto
  (`eu vi um blorpf ontem` → objeto) e o tabu usa isso. Vê com
  `!hmm <frase>`.
- **BM25** (`motor/Bm25.java`): a fórmula Okapi de busca, com
  saturação de frequência (k1) e normalização por tamanho (b), agora
  sobre palavra + radical + bigrama, documento repetido fora e
  índice invertido. Ranqueia trecho de pesquisa e frase guardada;
  relevância normalizada 0..1 com limiar pra não devolver frase
  solta. Vê com `!bm25 <frase>`.

## TF-IDF, stemming e n-gram (11.3)

Tecnologia clássica de PLN por regra e contagem, sem IA:

- **Stemming pt-BR** (`motor/Radical.java`, inspirado no RSLP): passos
  em ordem (advérbio, diminutivo/aumentativo, sufixo nominal, sufixo
  verbal, plural, vogal final) com tamanho mínimo de radical.
  `cantoras/cantando/cantou/cantar` caem em `cant`, `criação/criar`
  em `cri`, exceção (`mais`, `português`) fica intacta. Vê com
  `!radical <palavra>`.
- **TF-IDF** (`motor/Tfidf.java`): frase parecida por cosseno sobre
  palavra + radical + bigrama de radicais (n-gram), TF sublinear
  (1+ln tf), IDF suavizado e índice invertido; frase repetida não
  entra duas vezes. Vê com `!tfidf <frase>`.
- **Markov n-gram interpolado** (`motor/Markov.java`): contagens de
  4/3/2/1-gram combinadas por backoff suave
  (P = .55·P4 + .25·P3 + .15·P2 + .05·P1): contexto longo manda
  quando existe, sem zerar as outras continuações.

## Leitura de frase (11.2)

Tecnologia nova do motor, sem IA: a classe `Leitura` lê a frase do
jeito que a pessoa digita — letra alongada (`dormiiiii` vira
`dormi`, mas `disse` continua `disse`), flexão com troca ortográfica
(`machuquei` resolve pra `machucar`, `cheguei` pra `chegar`),
entidade nomeada, negação com escopo (`não dormi` nega o dormir),
tempo relativo e número por extenso (`vinte e três` = 23). O
classificador usa esses sinais pra não mandar palavra conhecida pro
Wikcionário nem pergunta sobre o próprio yoio, hora, pedido
criativo ou conselho pessoal pra pesquisa web. Dá pra ver com
`!leitura <frase>`: mostra os sinais e a rota escolhida.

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


## 12.2 — backoff, viés de tema, reranking e concordância

- **Backoff de Katz**: no Markovify (`state_size=2`), estado sem
  continuação — ou só com fim de frase e a frase ainda curta —
  recua pro unigrama (`state_size=1`, última palavra) antes de
  encerrar. No Montador, bigrama sem continuação recua pro
  unigrama do corpus (frequência) antes de desistir do candidato.
- **Viés de tema 3x**: transição pra palavra ligada ao tema quente
  (`ContextoLongo.assunto()`) ou à entidade atual
  (`EstadoDialogo.entidade()`) da sessão pesa 3x no sorteio, no
  Markovify e no Montador.
- **Reranking** (`motor/Reranking.java`): montar texto, blocos,
  Markovify e opinião geram 5 candidatas e pontuam +3 (tema/
  entidade na frase), +2 (encaixe completo do Tabu, sem terminar
  pendurada), −4 (Jaccard de radicais ≥ 0,5 com uma das últimas 2
  respostas do bot). Empate fica com a primeira candidata.
- **Concordância** (`motor/Blocos.java`): bloco tem gênero M/F/N e
  número S/P inferidos por léxico/terminação. Sujeito→verbo cobra
  número; sujeito/objeto→qualidade cobra gênero e número quando a
  qualidade flexiona. N (neutro/desconhecido) não bloqueia.
  `!blocos` mostra gênero/número e se alguma peça está brigando.

## 12.3 — OpenNLP POS, SQLite FTS5 e JSoup

- **POS Tagger** (`motor/PosOpenNlp.java`): Apache OpenNLP 1.9.4
  (Apache-2.0) com modelo português treinado do UD
  Portuguese-GSD (CC BY-SA 4.0, `tools/treinar-pos/`). O modelo
  oficial pt atual exige OpenNLP 2.5.4/Java 17, incompatível com
  este build Android (javac 8 + d8) — testado e documentado em
  `libs/NOTICE.txt`. Tags UD mapeiam pras classes dos blocos;
  comando `!pos <frase>`; sem modelo carregado, o HMM local segue.
- **Busca local** (`motor/BuscaLocal.java` + `BancoLocal`):
  SQLite do Android com FTS5 (`unicode61 remove_diacritics 2`),
  fallback FTS4 e depois LIKE. Indexa as mensagens das conversas
  salvas a cada save; `!busca-local <termo>` busca sem internet.
  É só índice: apagar o banco não perde conversa. H2 não entrou
  porque o SQLite já vem no Android, sem jar extra.
- **JSoup** (`motor/HtmlJsoup.java`, MIT): texto principal da
  pesquisa via DOM (article/main, sem nav/header/footer/script),
  links absolutos e meta; regex antigo é o fallback.
- TF-IDF/BM25/Levenshtein já existiam (11.3–11.5) e foram
  reforçados com testes no caminho principal.

## 12.4 — Normalização pré-POS e memória visível

- **Choque UD × jeito do Pedro**: o POS foi treinado em corpus
  formal (UD Portuguese-GSD); `vc`, `pq`, `tb`, `agr`, `hj`,
  `tava` sairiam etiquetados errado. A camada leve
  `Normalizador.expandirParaPos` reaproveita o dicionário de
  gírias/abreviações que já existia e expande **só pra análise**
  (OpenNLP e Blocos), com acento que o modelo espera
  (`vc -> você`, `tb -> também`). A entrada original não muda:
  memória, histórico, corpus e FTS5 guardam o que a pessoa
  escreveu. `!pos` mostra original -> normalizado.
- **Gestão de memória/privacidade**: tela “O que eu lembro de
  tu” (Configurações e conta) lista nome de exibição, fatos,
  gostos/não-gostos, ensinados, frases aprendidas e as conversas
  indexadas no FTS5, com debug do índice (modo FTS5/FTS4/LIKE e
  contagem). Apagar item tira da fonte (motor/prefs/mensagem do
  chat) e do índice; limpar tudo zera memória, ensinados, corpus
  aprendido e conversas salvas, com confirmação forte. Conta,
  @username e senha ficam fora dessa tela.
- **Orçamento de APK**: teto ~4 MB; 12.4 tem 3.241.476 bytes
  (margem de ~759 KB). Fases seguintes sem biblioteca externa
  nova: foco em regras, corpus limpo e queries SQLite.

## 13.1 — Variantes de modelo: Leve, Normal, Max

`motor/VarianteModelo.java`: três variantes **de modelo** do YIO-3,
escolhidas em Configurações → Modelo ou com `!modelo leve|normal|max`
e salvas no aparelho (`modelo:variante`; padrão Normal, quem já usava
não muda nada até escolher). Trocar não apaga memória nem conta — só
muda os parâmetros de montagem:

| | Leve | Normal | Max |
| --- | --- | --- | --- |
| Candidatas no reranking | 2 | 5 | 12 |
| Teto de palavras da montagem | 9 | 16 | 20 |
| Temas de contexto no viés | 1 | 3 | 8 |
| Frases do `!variantes` | 3 | 5 | 8 |
| Frases da história montada | 2 | 3 | 5 |
| Silêncio pra autonomia | 120s | 40s | 25s |
| Cooldown da autonomia | 30 min | 10 min | 5 min |

Leve é pra celular fraco/bateria (frase curta, autonomia quieta);
Max explora mais candidatas e PCFG antes de responder, com frase
mais elaborada. `!status` mostra a variante atual. As variantes de
frase da 13.0 (`!variantes café`) continuam — são outra coisa.

## 13.0 — Motor YIO-3: ideia, esqueleto, escrita, filtro

O motor interno virou **YIO-3** (terceira geração; o modelo público segue
Yoio 3.0 Hummingbird). A montagem de frase ganhou um pipeline em 4 etapas:

1. **Ideia** (`Relacoes`): grafo local de relações — sementes (café →
   acordar, sono → descansar) mais co-ocorrência aprendida na conversa e
   na pesquisa cortada. Não é ConceptNet/Wikidata ao vivo: montar funciona
   offline, então a relação mora no aparelho.
2. **Esqueleto** (`GramaticaPCFG`): gramática gerativa probabilística;
   cada estrutura `S -> [PRON][VERB][NOUN][PREP][VERB_INF]` tem
   probabilidade e é sorteada da distribuição.
3. **Escrita** (`MarkovBidirecional` + `RealizadorPt`): o Markov cresce a
   frase pros dois lados ao redor do tema; o realizador de português
   (próprio, inspirado no SimpleNLG inglês) conjuga o verbo — preciso,
   quero, durmo — e preenche o esqueleto.
4. **Filtro** (Tabu de Blocos): concordância de gênero/número valida a
   frase e o anti-repetição descarta variante igual ao que acabou de sair.

Comando novo: `!variantes café` — a mesma ideia em frases diferentes
("eu preciso de café pra acordar", "café me ajuda a acordar", "sem café
eu não acordo direito"), reranqueadas. Sem biblioteca externa nova e sem
IA: regra, grafo e estatística clássica.

## 12.5 — Pessoa normal: opinião, acolhimento e anti-eco

- **Opinião é conversa**: o classificador trata “o que você acha
  de X” como conversa por definição (antes somava pergunta
  factual + “?” e caía em pesquisa). A montagem gera várias
  candidatas e `Motor.opiniaoCoerente` só deixa passar a que fala
  do tema, diz bom/boa ou ruim, tem verbo, concorda, encaixa
  inteira no Tabu e não traz palavra do tema quente anterior.
  Sem candidata coerente, `opiniaoCurta` monta do tema e da nota
  (bom/boa conforme o gênero da palavra-tema) com motivo ligado.
- **Acolhimento** (`motor/Acolhimento.java`): cansaço, sono,
  tristeza e ansiedade lidos no motor, qualquer gênero, prefixo
  e gíria, com negação por escopo e “cansado de X” figurado
  separado. Rota conversa sempre; resposta roda entre variantes.
- **Anti-eco**: pergunta explícita não entra no corpus do
  Montador nem nos índices TF-IDF/BM25/Markov (fica na memória e
  no contexto); QnA recusa par cuja resposta é pergunta; e
  `Motor.ehEco` barra candidata igual a turno da pessoa.

## 13.2 — Bateria de 50, POS nos blocos, opinião PCFG, memória FTS5

Preparo do bem-te-vi-1 sem lançar nem renomear (modelo público segue
Yoio 3.0 Hummingbird, motor YIO-3 Leve/Normal/Max):

- **Bateria50** (`motor/Bateria50.java`): 50 frases de pessoa normal
  em conversa contínua, critério programático por caso (responde,
  pesquisa sem inventar, não fala “vei”, opinião coerente). Placar
  no harness 49–50/50; meta do plano ≥45/50 pro lançamento.
- **POS → Blocos**: `Motor.analisarComPos` — classe do OpenNLP (com
  pré-POS de gíria) vence bloco desconhecido/objeto genérico no
  caminho principal; HMM desempata. `filtrarConcordancia` tira
  candidata grotesca (“eles dorme”) antes do reranking.
- **Opinião PCFG**: produções de opinião próprias na gramática;
  estrutura sorteada, realizada com tema+avaliação+relação e
  filtrada pela mesma coerência da 12.5.
- **Memória FTS5**: `BuscaLocal.Fonte` liga o BancoLocal ao motor;
  “o que eu falei sobre X” cita trecho real das conversas salvas e
  o contexto buscado aquece tema/relações antes de opinar. Apagar
  na tela de memória tira do índice — não volta como contexto.

## 13.3 — Treino do motor (corpus limpo + relações)

`motor/Treino.java`: 128 frases naturais do dia a dia (809
palavras), escritas/curadas pro projeto sem copiar texto
protegido, aplicadas uma vez por motor (idempotente) no
Montador, Markov, MarkovBidirecional, Relacoes, Blocos e HMM
(subconjunto de 1 a cada 4 + exemplos de gíria/abreviação
etiquetados pela forma normalizada pré-POS; o original da pessoa
nunca é alterado). É material de montagem, não resposta pronta:
a frase final continua montada, filtrada e reranqueada.

- **Relações**: sementes do dia a dia ampliadas em
  `motor/Relacoes.java` (mar → nadar, estudar → aprender,
  saudade → lembrar, história → contar…); depois do treino são
  324 temas com relação (co-ocorrência do corpus incluída).
- **Coerência**: `Motor.fraseMontadaCoerente` (encaixe inteiro no
  Tabu, verbo, sem bloco desconhecido, no máximo 2 verbos) +
  `tocaRelacao` (texto sobre tema toca relação forte dele) +
  história só passa com cada frase coerente; senão as variantes
  PCFG/relação assumem. Opinião limitada a 12 palavras e 2
  verbos, com penalidade de comprimento no reranking.
- **Velocidade**: rodadas de opinião e tentativas do Montador
  reduzidas pro corpus maior não deixar a resposta lenta
  (opinião ~0,6–0,9s no harness aquecido).
- `!treino` mostra os números reais no chat.
