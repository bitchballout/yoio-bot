# Submissão do yoio ao F-Droid

Estado em 2026-12-14: RFP aberta e aguardando revisão humana —
https://gitlab.com/fdroid/rfp/-/work_items/5006 ("yoio (com.pedroca.yoio)"),
status To do, sem responsável atribuído. Só houve o relatório automático do
F-Droid Bot (2026-12-12) e um comentário nosso em 2026-12-14 atualizando a
versão pra 11.5 e pedindo revisão quando houver disponibilidade. Não existe
botão de pedir review/atribuir responsável pra conta do autor; quem atribui
é a equipe. Não pingar mantenedores (spam) — se passar muito tempo sem
resposta humana, um único comentário curto de follow-up na própria issue.

## O que está pronto neste repo (11.5, versionCode 98)
- Licença MIT, código público, zero dependências e zero binários
  (.jar/.so/.aar). Única exceção de licença: a lista de palavras embutida
  (`assets/palavras-ptbr.txt.gz`) é MPL-2.0, com texto e NOTICE em `assets/`.
- `build-fdroid.sh`: build a partir do repo (aapt2 + javac + d8 + zipalign),
  gera `yoio-unsigned.apk`. Testado em 2026-12-14 a partir do HEAD:
  BUILD_OK, 1.708.490 bytes, package com.pedroca.yoio, 11.5/98, só a
  permissão INTERNET, minSdk 24, targetSdk 34.
- Fastlane pt-BR e en-US: título, descrições (atualizadas pra 11.5), ícone,
  8 prints, changelogs até o versionCode 98.
- `docs/fdroid/com.pedroca.yoio.yml`: metadata pronto pra copiar pra
  `metadata/com.pedroca.yoio.yml` no fdroiddata — build 11.5/98 no commit
  da tag v11.5 (`995b8c4`), AutoUpdateMode Version + UpdateCheckMode Tags,
  AntiFeature NonFreeNet declarado (login opcional no servidor do dev +
  Clerk/Auth0, APIs públicas de pesquisa; sem conta funciona).

## Se um revisor pedir o merge request no fdroiddata
1. Fork de https://gitlab.com/fdroid/fdroiddata, branch `com.pedroca.yoio`.
2. Adicionar `metadata/com.pedroca.yoio.yml` (conteúdo de
   `docs/fdroid/com.pedroca.yoio.yml`), commit `New App: com.pedroca.yoio`.
3. Merge request pra `fdroid/fdroiddata:master`, template "App inclusion",
   título `New app: yoio`. A CI deles builda e testa.

## Riscos que os revisores podem apontar (honesto)
- **3 meses de desenvolvimento público**: a política pede isso (ou usuários
  comprovados). O yoio é de dezembro/2026; podem pedir pra esperar.
- **Auto-update dentro do app**: o botão "Verificar e atualizar" baixa o APK
  do GitHub. A política só permite com opt-in explicando que ignora as
  checagens do F-Droid; provável pedido de remoção numa build F-Droid.
- **NonFreeNet**: login opcional (servidor do dev + Clerk/Auth0) e APIs de
  pesquisa — declarado como anti-feature, não desqualifica.
- Chaves publicáveis do Clerk/Auth0 no código: públicas por design, mas
  eles vão ver.
- Application ID `com.pedroca.yoio` não é domínio próprio (só recomendado).
