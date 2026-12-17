# Comandos do yoio

Estilo bot de zap: porcentagem e número aleatório. Os números vêm do
**random.org** quando há internet, com reserva local (`SecureRandom`) offline.
Sem IA em nenhum comando. Dentro do app, `!comandos` mostra a lista e
`!status` mostra versão, motor, histórico e estatísticas de uso.

## Sorte e porcentagem

| Comando | O que faz | Exemplo |
| --- | --- | --- |
| `!chance <coisa>` | Porcentagem de chance, com frase que muda conforme a faixa | `!chance eu passar` |
| `qual a chance de...` | O mesmo, sem o `!` | `qual a chance de chover hoje` |
| `!ship nome + nome` | Compatibilidade da dupla, consistente o dia todo e igual invertendo a ordem | `!ship ana + bia` |
| `!dado` / `!dado 20` | Rola um dado (6 lados por padrão) | `!dado 20` |
| `!moeda` | Cara ou coroa | `!moeda` |
| `!escolhe a ou b` | Escolhe uma das opções | `!escolhe pizza ou sushi` |
| `!numero 1 100` | Número aleatório no intervalo | `!numero 1 100` |
| `!sorteio a, b, c` | Sorteia um nome da lista | `!sorteio ana, bia, caio` |
| `!sorte` | Sua sorte em % | `!sorte` |
| `!azar` | Seu azar em % | `!azar` |
| `!nivel` | Seu nível em % | `!nivel` |
| `!qi` | QI brincalhão | `!qi` |
| `!beleza` | Beleza em % | `!beleza` |
| `!crush` | Chance com o crush em % | `!crush` |

## Senha e conta

| Comando | O que faz |
| --- | --- |
| `!senha` / `qual minha senha` | Abre o pop-up "Sua senha atual" (senha salva neste aparelho) |
| `dados da minha conta` | Nome, user, país, idioma, conversas salvas e versão da conta logada |
| `qual meu nome` | Seu nome de exibição (separado do user) |
| `qual meu user` | Seu @username |
| `meu nome é X` / `muda meu nome pra X` | Bota/troca o nome de exibição, sem mudar o user |

A senha mostrada é a salva neste aparelho, a mesma de
**Configurações → Minha senha** (acima de Sair da conta):
*"sua senha atual, por favor não releve a ninguém"*. No servidor a conta
guarda só o hash da senha — não dá pra recuperar a senha de lá, e ela não
vai pro histórico da conversa. Senha, hash e token nunca aparecem no
resumo de `dados da minha conta`.

Sem nome de exibição, o yoio pergunta **"qual e seu nome!"** uma vez e a
próxima resposta curta vira o nome. Também dá pra editar em
**Configurações → Nome** ou em yoio.is-a.bot/conta.

## Sistema

| Comando | O que faz |
| --- | --- |
| `!status` | Versão, motor e variante atual (Leve/Normal/Max), contagem por comando e histórico recente |
| `!modelo` | Mostra a variante de modelo atual e as três opções |
| `!modelo leve` / `!modelo normal` / `!modelo max` | Troca a variante do motor YIO-3 (salva no aparelho; também em Configurações → Modelo). Leve: rápido e quietinho, pra celular fraco e bateria. Normal: o equilíbrio de sempre (padrão). Max: pensa mais antes de falar, frase mais elaborada. Trocar não apaga memória nem conta |
| `!treino` | Números reais do treino do motor (frases, palavras, relações, corpus) |
| `!variantes café` | A mesma ideia em frases diferentes (variantes de frase, não de modelo; quantidade segue a variante) |
| `!comandos` / `!ajuda` | Lista de comandos |
| `!zoar <tema>` | Desciclopédia, rotulada como paródia, nunca fonte séria |
| `pesquisa <tema>` | Pesquisa forçada (também `procura`, `busca`, `explica`, `compara`, `notícias`, `imagens`, `solução`, `como resolver`, `o que fazer`) |
| `wifi` | Abre o painel de Wi-Fi do Android (ele não cria internet) |
| `socorro` / `acidente` | Pode abrir o discador com 192 preenchido, sem ligar sozinho |

Estatísticas dos comandos de sorte também ficam em **Configurações →
Comandos de sorte**.
| `!leitura <frase>` | Mostra entidade, negação, tempo, número e a rota da frase |
| `!radical <palavra>` | Stemming pt-BR: mostra o radical da palavra |
| `!tfidf <frase>` | Frases guardadas mais parecidas (TF-IDF + radical + bigrama) |
| `!bayes <frase>` | Rota da frase por Naive Bayes: posterior pesquisar/conversar e palavras que empurraram |
| `!hmm <frase>` | Classes dos blocos por HMM + Viterbi, olhando a frase inteira |
| `!bm25 <frase>` | Frases guardadas mais relevantes (BM25 + radical + bigrama) |
| `!corrige <palavra>` | Corretor de digitação: Levenshtein + Jaro-Winkler na Trie do dicionário |
| `!prefixo <inicio>` | Completar prefixo na Trie das 261.956 palavras |
| `!resumo <texto>` | Frases centrais e palavras-chave do texto (TextRank + MMR) |
| `!blocos` | Mostra o tabu de blocos (tipo Scratch) da última frase: intenção, memória e cada palavra com sua classe encaixando |
| `!blocos <frase>` | Analisa a frase no tabu de blocos |
| `!blocos monta <tema>` | Gera frase nova encaixando blocos palavra/classe/intenção/memória |

## Jogo da velha (11.6, card clicável na 11.8)

| Comando | O que faz |
| --- | --- |
| `jogo da velha` / `!velha` | Abre o card do tabuleiro no chat: você é o X e começa, o yoio é o O — é só tocar na casa livre (botões de revanche, sair e nível no próprio card) |
| `1` a `9` | Joga na casa do tabuleiro (também `centro` e `canto superior esquerdo` etc.) |
| `!velha facil` | Yoio joga quase aleatório |
| `!velha normal` | Ganha e bloqueia, mas erra às vezes de propósito (dá pra ganhar dele) |
| `!velha dificil` | Minimax completo: nunca perde, no máximo empata |
| `!velha placar` | Placar salvo no aparelho (você x yoio, empates) |
| `revanche` | Outra partida no mesmo nível |
| `sair do jogo` | Encerra a partida |

## Conta e chats no banco (11.6)

Entrando com username e senha, o app recebe um token de sessão e
sincroniza as conversas com o banco do site (Cloudflare KV):
`POST /api/contas` (cria/confere e devolve token), `GET/PUT/DELETE
/api/chats` (chats da conta, com token), `GET /api/eu` e
`POST /api/sair`. A página https://yoio.is-a.bot/conta mostra os
chats salvos no navegador. Senha guardada com PBKDF2 + salt; o token
de sessão só fica no banco como hash.

## Palavra de concordar (11.7)

Ele aprendeu a concordar: `concordo`, `eu concordo contigo`,
`concordo demais`, `concordo que <assunto>` e o `tá` curto
(`tá`, `tá bom`, `tá certo`, `tá combinado`) são entendidos
como concordância, respondem local sem pesquisar, e ele usa a
palavra de volta variando. `Você concorda?` ele responde
"concordo. tá certo isso aí." Não confunde: `não concordo` /
`discordo` é o contrário, e `tá chovendo` continua sendo o tá
de "está". `significado de concordo` explica no dicionário.
