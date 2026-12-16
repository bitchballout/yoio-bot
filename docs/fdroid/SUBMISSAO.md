# Submissão do yoio ao F-Droid

Estado em 2026-12-16: RFP aberta e aguardando revisão humana —
https://gitlab.com/fdroid/rfp/-/work_items/5006 ("yoio (com.pedroca.yoio)"),
status To do, sem responsável atribuído. Só houve o relatório automático do
F-Droid Bot (2026-12-12) e um comentário nosso em 2026-12-14 atualizando a
versão e pedindo revisão quando houver disponibilidade. Não pingar
mantenedores (spam).

Além do RFP, o merge request no fdroiddata está preparado:
`docs/fdroid/MERGE-REQUEST.md` tem branch, commit, título e a descrição
completa no template atual ("App inclusion"), com checklist honesto.

## O que está pronto neste repo (12.1, versionCode 104)
- Licença MIT, código público, zero dependências e zero binários
  (.jar/.so/.aar). Única exceção de licença: a lista de palavras embutida
  (`assets/palavras-ptbr.txt.gz`) é MPL-2.0, com texto e NOTICE em `assets/`.
- `build-fdroid.sh`: build a partir do repo (aapt2 + javac + d8 + zipalign),
  gera `yoio-unsigned.apk`. Testado em 2026-12-16 a partir de clone limpo da
  tag v12.1 (commit `710622f225992e01a77c7f621bb6633e49c01157`): BUILD_OK,
  1.732.490 bytes, package com.pedroca.yoio, 12.1/104, permissões INTERNET +
  ACCESS_NETWORK_STATE, minSdk 24, targetSdk 34, sem assinatura.
- Fastlane pt-BR e en-US: título, descrições, ícone, 10 prints, changelogs
  até o versionCode 104.
- `docs/fdroid/com.pedroca.yoio.yml`: metadata pronto pra copiar pra
  `metadata/com.pedroca.yoio.yml` no fdroiddata — categoria Messaging,
  build 12.1/104 no commit completo da tag v12.1, AutoUpdateMode Version +
  UpdateCheckMode Tags, AntiFeature NonFreeNet declarado (conta opcional só
  com username no servidor do dev + APIs públicas de pesquisa; sem conta
  funciona; Clerk/Auth0 removidos na 11.9), MaintainerNotes com o build sem
  Gradle, a lista MPL-2.0 e o atualizador manual.

## Abrir o merge request no fdroiddata
1. Fork de https://gitlab.com/fdroid/fdroiddata (público), branch
   `com.pedroca.yoio` (não protegida, nunca na master do fork).
2. Adicionar só `metadata/com.pedroca.yoio.yml`, commit
   `New App: com.pedroca.yoio`, push e esperar a pipeline do fork passar.
3. Merge request pra `fdroid/fdroiddata:master`, título `New app: yoio`,
   descrição de `docs/fdroid/MERGE-REQUEST.md` (liga o RFP #5006).

## Riscos que os revisores podem apontar (honesto)
- **6 meses de desenvolvimento público**: o template atual do fdroiddata
  pede app mantido publicamente por pelo menos 6 meses (ou exceção
  declarada). O yoio é de dezembro/2026; o MR declara isso sem reivindicar
  exceção — podem pedir pra esperar ou fechar até lá.
- **Auto-update dentro do app**: o botão "Verificar e atualizar" é manual,
  confere a versão no GitHub e, se o usuário confirmar, abre o download do
  APK da release no navegador. Não baixa nem instala sozinho, mas ignora as
  checagens do F-Droid; provável pedido de remoção/gate na build F-Droid.
- **NonFreeNet**: conta opcional (servidor do dev) e APIs de pesquisa —
  declarado como anti-feature, não desqualifica.
- **Reproducible builds**: não configurado; sem `Binaries:` na receita.
  Se entrar assinado pela chave do F-Droid, não dá pra ligar depois.
- Application ID `com.pedroca.yoio` não é domínio próprio (só recomendado).
