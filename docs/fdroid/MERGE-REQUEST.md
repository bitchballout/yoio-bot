# Merge request no fdroiddata — texto pronto

- Fork: `fdroid/fdroiddata` na conta do criador (público, branch não protegida)
- Branch: `com.pedroca.yoio`
- Arquivo único: `metadata/com.pedroca.yoio.yml`
  (conteúdo de `docs/fdroid/com.pedroca.yoio.yml`)
- Commit: `New App: com.pedroca.yoio`
- Título do MR: `New app: yoio`
- Destino: `fdroid/fdroiddata:master`
- Antes de abrir: push na branch do fork e esperar a pipeline do fork passar.

## Descrição do MR (colar no GitLab)

## Abstract for new app inclusion

yoio is a Brazilian rule-based chatbot for Android. It is explicitly not AI
and not an LLM: replies are mounted locally by rules (its own YIO-2 engine:
Markov/n-gram generation, TF-IDF/BM25/TextRank, Naive Bayes phrase
classification, HMM + a Scratch-like block board, a 261,956-word Portuguese
dictionary in a Trie with fuzzy correction). It learns words and phrases from
the conversation, remembers context, answers in informal Brazilian Portuguese
(and can reply in 11 other languages), plays tic-tac-toe in a tappable card,
has luck commands (`!chance`, `!dado`, `!ship`...), an offline queue that
researches queued questions when the connection returns, and an optional
username-only account (no e-mail) that syncs chats. Without an account and
without internet the chatbot still works locally; research answers may query
public APIs (Wikipedia, Wikidata, DuckDuckGo and others), declared as
NonFreeNet.

Screenshots, icon, summary, description and changelogs are in the upstream
repo under `fastlane/metadata/android/` (en-US and pt-BR):
https://github.com/bitchballout/yoio-bot/tree/main/fastlane/metadata/android

Why I wrote it: I wanted a chatbot with its own personality that is not AI —
a bot that learns from talking, in Brazilian Portuguese slang, free and open
source (MIT). Unlike AI chat clients in F-Droid, there is no model, no API key
and no server needed for the conversation itself; the whole engine is in the
app and readable in the repo (also split out as
https://github.com/bitchballout/yoio-motor).

Build: no Gradle, no dependencies. `build-fdroid.sh` in the repo root builds
with aapt2 + javac + d8 + zipalign and produces the unsigned
`yoio-unsigned.apk`. Tested from a clean clone of the v12.1 tag
(commit 710622f225992e01a77c7f621bb6633e49c01157): BUILD_OK,
com.pedroca.yoio 12.1/104, permissions INTERNET + ACCESS_NETWORK_STATE only,
minSdk 24, targetSdk 34, unsigned.

Notes for reviewers, declared upfront:

- The app is new: public development started in December 2026, so it does
  **not** yet meet the 6-month public maintenance requirement, and I am not
  claiming an exception. I am opening the MR so the recipe can be reviewed;
  I understand if it has to wait.
- AntiFeature NonFreeNet is declared: optional username-only account on my
  server (chat sync) and public search APIs for research answers. The
  chatbot works without an account.
- The in-app "Verificar e atualizar" button is manual only: it checks a
  version file on GitHub and, if the user confirms, opens the GitHub release
  APK download in the browser. It never downloads or installs by itself.
  Happy to remove or gate it for the F-Droid build if required.
- The bundled Portuguese word list (`assets/palavras-ptbr.txt.gz`) is
  MPL-2.0 (from pythonprobr/palavras / LibreOffice pt_BR), with the license
  text and NOTICE in `assets/`; the rest of the app is MIT.
- Reproducible builds are not set up yet; the upstream APK is signed with my
  own key and built by a slightly different script, so I did not add
  `Binaries:`. Guidance welcome.

## Checklist

### Policy

* [ ] The app complies with the inclusion policy. **Declared above: public
  development started in December 2026, so the 6-month requirement is not
  met yet and no exception is claimed.**
* [x] The original app author has been notified (and does not oppose the
  inclusion). I am the author.
* [x] The upstream app source code repo contains the app metadata in a
  Fastlane folder structure, including the `en-US` locale, summary,
  description, images, icon and changelog.

### Docs

* [x] I read the CONTRIBUTING guide.
* [x] The metadata follows the best practice in the templates.
* [x] I read the Build Metadata Reference.
* [x] I read the Quick Start Guide.

### Merge Request Setup

* [x] The title of this merge request follows "New app: app name" format.
* [x] My fdroiddata fork is public and the branch is not protected.
* [x] Related RFP issue referenced: https://gitlab.com/fdroid/rfp/-/work_items/5006
* [x] Only one app in this MR.

### Metadata

* [x] Metadata is in `metadata/com.pedroca.yoio.yml`, valid YAML, LF endings.
* [x] No summary/description/changelog/images added here; they are upstream.
* [x] Releases are tagged (v12.1) and auto update is enabled
  (AutoUpdateMode: Version, UpdateCheckMode: Tags).
* [x] There is an issue tracker and author contact via the source repo.
* [x] AuthorName is added.
* [x] No external repos / srclibs.
* [ ] Reproducible Builds: not enabled yet, reasons declared above.
* [x] No abi split needed (single small APK, ~1.7 MB, no native code).
* [x] Only the latest version is in the metadata.
* [x] No disabled versions.
* [x] The `commit` field is the full hash.
* [x] Category chosen from the list (Messaging; avoided the wide Internet
  category, and it is not an AI chat).

### Pipeline

* [ ] All pipelines pass. (Check the fork pipeline before opening; fix or
  explain warnings in the Reports tab.)

Closes rfp#5006

/label ~"New App"
