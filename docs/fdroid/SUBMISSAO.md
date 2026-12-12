# Submissão do yoio ao F-Droid

Estado em 2026-12-12: pacote pronto, submissão pendente de conta GitLab do Pedro
(o F-Droid só aceita merge request ou RFP no GitLab dele; não dá pra enviar sem login).

## O que já está pronto neste repo
- Licença MIT, código público, zero dependências e zero binários (.jar/.so/.aar).
- `build-fdroid.sh`: build a partir do repo (aapt2 + javac + d8 + zipalign),
  testado localmente, gera APK não assinado de ~1 MB, só permissão INTERNET.
- Fastlane pt-BR e en-US: título, descrições, ícone, 8 prints, changelog do
  versionCode 83.
- `docs/fdroid/com.pedroca.yoio.yml`: metadata pronto pra copiar pra
  `metadata/com.pedroca.yoio.yml` no fdroiddata, com AntiFeature NonFreeNet
  declarado (login opcional Clerk/Auth0 + APIs públicas de pesquisa).

## Passo do Pedro (único bloqueio)
1. Criar/entrar na conta em gitlab.com.
2. Fork de https://gitlab.com/fdroid/fdroiddata, branch `com.pedroca.yoio`.
3. Adicionar `metadata/com.pedroca.yoio.yml` (conteúdo de
   `docs/fdroid/com.pedroca.yoio.yml`), commit `New App: com.pedroca.yoio`.
4. Abrir merge request pra `fdroid/fdroiddata:master` com o template
   "App inclusion", título `New app: yoio`. A CI deles builda e testa.
   Alternativa mais simples: issue de RFP em https://gitlab.com/fdroid/rfp
   pedindo o empacotamento, colando este resumo.

## Riscos que os revisores podem apontar (honesto)
- **3 meses de desenvolvimento público**: a política pede isso (ou usuários
  comprovados). O yoio é de dezembro/2026; podem pedir pra esperar.
- **Auto-update dentro do app**: o botão "Verificar e atualizar" baixa o APK
  do GitHub. A política só permite com opt-in explicando que ignora as
  checagens do F-Droid; provável pedido de remoção numa build F-Droid.
- **NonFreeNet**: login opcional Clerk/Auth0 e APIs de pesquisa — declarado
  como anti-feature, não desqualifica.
- Chave publicável do Clerk no código: é pública por design, mas eles vão ver.
- Application ID `com.pedroca.yoio` não é domínio próprio (só recomendado).
- Antes do MR, ideal: lançar uma versão nova (ex. 10.1) com tag `v10.1`
  contendo build-fdroid.sh + Fastlane, e atualizar o `commit:` do yml.
