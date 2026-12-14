# Material 3 no yoio

Estudo dos componentes do Material Design 3 (Material You), a partir de
https://m3.material.io/components , e como o yoio usa isso no site e no app.
Homepage oficial/canonical: https://yoio.is-a.software/

Regra do Pedro: **estilo Google, limpo, sem encher**. Material You não é
"muita decoração": é cor tonal, muito espaço, tipografia grande, cantos
arredondados e poucos elementos por tela. Se a página ficar cheia, está errado.

## Fundações

### Cor (Material You / dynamic color)
- Uma cor-fonte gera paletas tonais; a interface usa **papéis de cor**
  (color roles), não hex solto em cada elemento.
- Papéis principais: `primary`/`on-primary` (ação principal),
  `secondary`, `tertiary`, `surface`/`on-surface` (fundo e texto),
  `surface-variant`, `outline`, `error`.
- No yoio a cor-fonte é o **verde** do beija-flor: primary verde, containers
  tonais verdes claros no claro e escuros no dark.
- Dark automático (`prefers-color-scheme` no site; tema do sistema no app).
- Contraste mínimo: texto 4.5:1, elementos grandes/UI 3:1 (WCAG AA).
- Cor dinâmica (Android 12+): a paleta pode vir do papel de parede do
  usuário; no site usamos a paleta verde fixa como fallback de marca.

### Tipografia
- Escala de tipos: display, headline, title, body, label (large/medium/small).
- No yoio: Roboto/Google Sans, peso 500 nos títulos, títulos grandes,
  corpo legível, sem caixa alta gritando. Botão em sentence case.

### Forma (shape)
- Escala de cantos: extra-small 4, small 8, medium 12, large 16,
  extra-large 28, full (pill).
- No yoio: cards 28px, botões e chips pill (full), diálogos extra-large.

### Movimento e toque
- Movimento com propósito, curto e suave; nada piscando.
- Alvo de toque mínimo 48x48dp, mesmo se o desenho for menor.
- Espaçamento em múltiplos de 4/8, muito respiro entre seções.

## Componentes por categoria

Os componentes M3 se organizam por finalidade: ação, contenção,
comunicação, navegação, seleção e entrada de texto.

### Ação
- **Buttons**: cinco estilos por ênfase: filled (principal), filled tonal,
  elevated, outlined, text. Um filled por área; os outros são secundários.
  Tamanhos de XS a XL; no yoio, filled pill verde = "Baixar para Android".
- **Button groups / segmented buttons / split buttons**: ações relacionadas
  agrupadas; segmented serve para escolher uma opção entre poucas.
- **FAB (floating action button)**: a ação mais importante da tela, uma só.
  **Extended FAB** leva ícone + texto (mais claro). **FAB menu** abre várias
  ações relacionadas a partir do FAB.
- **Icon buttons**: ação com um toque só; variantes standard, filled,
  filled tonal, outlined; precisam de rótulo acessível.
- **Toolbars**: barra de ações frequentes da tela.

### Navegação
- **App bars** (topo): título + ações; variantes center-aligned, small,
  medium, large; mudam de tom ao rolar.
- **Navigation bar**: telas menores (celular), 3 a 5 destinos, indicador
  pill no item ativo. É o padrão para a navegação principal do app.
- **Navigation rail**: telas médias (tablet dobrado/paisagem), 3 a 7 destinos.
- **Navigation drawer**: telas maiores ou muitos destinos (5+); modal no
  celular, padrão/standard no expandido.
- **Tabs**: primary (destinos principais) e secondary (subdestinos),
  para trocar de vista dentro do mesmo contexto.
- **Search**: barra de busca + vista de busca com sugestões; no yoio a
  busca fica dentro do chat, sem seção separada de Pesquisa.

### Contenção
- **Cards**: conteúdo e ações sobre um assunto só. Três tipos: elevated,
  filled, outlined. Não aninhar card dentro de card. No yoio: cards
  outlined/filled tonais 28px, poucos por página (chance, senha, país).
- **Carousel**: coleção que rola para dentro/fora da tela (multi-browse,
  uncontained, hero). Usar com moderação; print único costuma bastar.
- **Lists**: linhas de itens com texto, ícone/avatar e ação; base de
  Configurações e Conversas no app.
- **Divider**: linha fina que separa grupos sem pesar.
- **Sheets**: bottom sheet (de baixo) e side sheet (lateral) para conteúdo
  secundário; modal bloqueia o fundo, standard convive com ele.
- **Dialogs**: superfície focada para decisão/tarefa curta. Basic (título,
  texto, até 2-3 ações, confirmar no fim) e full-screen para tarefa complexa.
  No yoio: pop-up "Sua senha atual" e Novidades são diálogos básicos.

### Comunicação
- **Badges**: notificação, contagem ou status em ícone/item de navegação;
  pequeno (ponto) ou grande (número).
- **Snackbar**: aviso curto embaixo da tela, com ação opcional (desfazer);
  some sozinho, não usar para erro importante.
- **Progress indicators**: linear/circular, determinado (sabe o %) ou
  indeterminado. **Loading indicator**: esperas curtas.
- **Tooltips**: rótulo breve ao segurar/passar o mouse.

### Seleção
- **Checkbox**: selecionar vários itens, ou ligar/desligar um item;
  estado indeterminado existe para seleção parcial.
- **Radio button**: uma opção só dentro de um conjunto.
- **Switch**: liga/desliga imediato de uma configuração (ex.: modo escuro,
  Simsimi local). Não usar para ação que precisa confirmar.
- **Chips**: compactos, 32dp de altura. Quatro tipos: assist (ação/sugestão
  contextual), filter (filtrar), input (item inserido, removível),
  suggestion (sugestão dinâmica). No yoio: chips pill de versão/modelo.
- **Sliders**: escolher valor num intervalo; contínuo ou com passos.
- **Menus**: lista temporária de escolhas ancorada num botão/campo.
- **Date & time pickers**: escolher data (ou intervalo) e horário.

### Entrada de texto
- **Text fields**: filled ou outlined, com label, texto de apoio e erro
  claros. No yoio: campo de mensagem do chat e campo de país na busca.

## Widgets Android (tela inicial)

Widget não é cópia pequena do app: é **uma informação ou ação rápida**,
legível de relance, com detalhe dentro do app.

- Tamanhos em células da grade (ex.: 2x1, 2x2, 4x2, 4x4); projetar o menor
  tamanho útil primeiro e revelar mais nos maiores, sem só aumentar a fonte.
- Preencher as células de ponta a ponta; usar o raio de canto do sistema
  (até 28dp) e padding interno (12-16dp).
- Cor dinâmica do papel de parede + tema claro/escuro explícitos;
  papéis `widgetBackground`/`surface`, `onSurface`, `primary` de destaque.
- Toque mínimo 48x48dp; preview fiel no seletor de widgets; nome e
  descrição únicos e claros.
- Implementação moderna: Jetpack Glance (`GlanceTheme`,
  `SizeMode.Responsive`), que compila para RemoteViews.
- No yoio já existem widgets/atalhos; novos widgets devem seguir isto:
  um job só (ex.: abrir conversa, chance rápida), cor dinâmica, preview real.

## Como o yoio aplica (site e app)

- Site (is-a.software): fundo branco/escuro automático, verde tonal,
  hero simples centralizado, botão filled pill, no máximo 3 cards,
  chips de versão, links pill, muito espaço. Download e docs seguem isto.
- App: navegação simples, listas em Configurações (inclui "Minha senha"
  perto de "Sair da conta"), diálogos básicos para senha/Novidades,
  campo de mensagem pill, ícones tocáveis com alvo grande.
- Nunca: blobs, gradientes pesados, carrossel sem necessidade, sombra em
  tudo, texto pequeno demais, cor fora da paleta, página cheia.

## Checklist antes de publicar tela nova

1. Um filled (ação principal) só por área?
2. Cor por papel (primary/surface/on-surface), dark testado, contraste ok?
3. Cantos na escala (cards 28, pill em botão/chip)?
4. Toque >= 48dp e texto legível sem zoom?
5. Poucos elementos, muito espaço, estilo Google?
6. Componente certo para o job (switch x checkbox, snackbar x diálogo,
   navigation bar x tabs)?
7. Se for widget: um job, tamanhos responsivos, cor dinâmica, preview fiel?

Fontes: https://m3.material.io/components e páginas de cada componente
(botões, navegação, cards, chips, diálogos, sheets, pickers, progresso).
