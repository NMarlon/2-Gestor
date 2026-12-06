# Avaliação de empacotamento — app de genealogia (SvelteKit)

**Data:** 2026-12-06 · **Autor:** Gestor (sessão delegada) · **Status:** avaliação técnica, sem código
**Projeto:** app de genealogia — import GEDCOM 1.000–10.000 pessoas, offline-first, arquivos
locais, SQLite, distribuição na Play Store. **Frontend decidido: SvelteKit.**

> Nota de numeração: não existe projeto de genealogia registrado em `DOCS/02-PROJETOS.md`
> (último é P-09). O diretório `P-10-Genealogia` é **provisório** — o número só vale depois
> que o Gerente registrar o projeto. Nada aqui foi medido em app real: são fatos de
> documentação oficial, com URL e data de acesso. Onde não há fonte, está marcado
> **NÃO VERIFICADO**.

---

## 0. Resumo executivo

| Opção | Serve para este app? | Motivo curto |
|---|---|---|
| **PWA + TWA (Bubblewrap)** | Parcial | Instala e publica na Play Store, mas é Chrome: sem FS nativo, sem plugin nativo, e o cofre de dados é o storage do navegador (evictável). |
| **Capacitor** | **Sim — melhor encaixe** | Shell nativo com WebView do sistema, plugin de SQLite real (SQLCipher) e de filesystem, publica na Play Store como app nativo normal, roda a mesma build SvelteKit no Windows via PWA. |
| **Electron** | Só para o desktop | Maduro e trivial com SvelteKit, mas ~244 MiB e **zero** alvo móvel — não resolve a Play Store. |

**Recomendação:** Capacitor para Android (e iOS depois), PWA instalável no Windows.
Electron/Tauri só se o Windows exigir app de desktop "de verdade" com acesso a arquivo
fora do sandbox do navegador.

---

## (a) PWA — instalabilidade em Windows, Android e limites no iOS

**Critérios de instalação no Chrome** (fonte: web.dev, "What does it take to be installable?",
https://web.dev/articles/install-criteria — acesso 2026-12-06; página atualizada em 2024-09-19):

- servido em **HTTPS**;
- **manifest** com `short_name` ou `name`, ícones de **192 px e 512 px**, `start_url`,
  `display` = `fullscreen` | `standalone` | `minimal-ui` | `window-controls-overlay`,
  e `prefer_related_applications` ausente ou `false`;
- heurística de engajamento: usuário clicou na página ao menos uma vez e passou ≥ 30 s nela.

**Windows (Edge/Chrome).** Instalado, o PWA tem ícone próprio na barra de tarefas/Start,
aparece na busca do sistema e abre em janela própria; a documentação da Microsoft acrescenta
que PWAs "can be submitted to app stores, such as the Microsoft Store"
(https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps-chromium/ — acesso
2026-12-06). O ícone de instalação aparece **na barra de endereço** quando os critérios são
atendidos (MDN, https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Installing
— acesso 2026-12-06). Instalado, o app abre mesmo offline (mesma fonte).

**Android (Chrome).** O comando de instalação fica **no menu do navegador** ("Instalar app" /
"Adicionar à tela inicial"), não num prompt automático (MDN, mesma URL).

**iOS — limites que importam para um app local-first** (todos verificados):

1. **Sem prompt de instalação.** Só "Adicionar à tela de início" manual no Safari (MDN).
2. **Risco de perda de dados.** O Safari apaga proativamente os dados de uma origem que não
   recebeu interação do usuário nos **últimos sete dias** — "its data created from script will
   be deleted"; cookies de servidor são isentos
   (https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria
   — acesso 2026-12-06). Um banco de genealogia guardado em IndexedDB/OPFS pode sumir.
   Web app salvo na Tela de Início usa a cota de navegador (~60% do disco), não a de WebView
   (~15%) — mesma fonte.
3. **Web Push só a partir do iOS 16.4 e só para app adicionado à Tela de Início**
   (https://webkit.org/blog/13966/webkit-features-in-safari-16-4/ — acesso 2026-12-06).

**Acesso a arquivo local no PWA.** Duas APIs, com pegadinhas:

- **File System Access API** (`showOpenFilePicker`, handles persistentes): MDN marca como
  "**Limited availability** … not Baseline because it does not work in some of the most
  widely-used browsers" (https://developer.mozilla.org/en-US/docs/Web/API/Window/showOpenFilePicker
  — acesso 2026-12-06). Na prática: Chromium desktop; não no Safari/Firefox.
- **OPFS** (origin private file system): Baseline amplamente disponível desde **março de 2023**
  (https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system
  — acesso 2026-12-06), mas é **privado da origem**, invisível ao usuário — não serve para
  "abrir o GEDCOM da pasta do cliente" com handle duradouro.

**Import GEDCOM em qualquer PWA:** `<input type="file">` funciona em todo lugar (é upload,
não acesso a sistema de arquivos). Exportar de volta para uma pasta escolhida pelo usuário é
que fica restrito ao Chromium desktop.

---

## (b) TWA via Bubblewrap — PWA na Play Store

**Dá para publicar? Sim.** O TWA é o contêiner suportado para leve o PWA à Play Store. O
Bubblewrap gera o projeto Android, e a documentação do Chrome trata explicitamente do
empacotamento AAB e da assinatura
(https://developer.chrome.com/docs/android/trusted-web-activity/android-for-web-devs —
acesso 2026-12-06).

**Requisitos / o que a Play Store e o Chrome exigem:**

- **Digital Asset Links**: arquivo `https://<seu-domínio>/.well-known/assetlinks.json`
  declarando pacote + fingerprint SHA-256 do certificado. Sem ele o app **não abre como TWA**:
  abre como **Chrome Custom Tab**, com barra de endereço (mesma fonte).
- **AAB obrigatório** para apps novos na Play desde agosto de 2021; com AAB, a assinatura de
  distribuição é feita pela Play (Play App Signing), e a chave do Bubblewrap vira *upload key*
  (mesma fonte).
- **Critérios de instalabilidade do PWA** (seção a) + checagem de qualidade:
  a doc do web.dev é explícita — "Web content in a Trusted Web Activity must meet the PWA
  installability criteria" (https://web.dev/articles/using-a-pwa-in-your-android-app —
  acesso 2026-12-06).
- **Três falhas contam como crash** desde o Chrome 86: (1) não verificar os digital asset
  links no lançamento; (2) não responder **HTTP 200** para requisição offline; (3) navegação
  retornando 404/5xx (mesma fonte).
- **Política da Play.** A política de Spam proíbe "apps whose primary purpose is to … provide
  a webview of a website without permission from the website owner or administrator", e há
  cláusula de "Repetitive Content"
  (https://support.google.com/googleplay/android-developer/answer/9899034 — acesso 2026-12-06).
  Como o site é seu, o texto não te atinge literalmente; o risco real é rejeição por
  **funcionalidade mínima** — e um app que só empacota o site tem menos a oferecer nessa régua.
  **NÃO VERIFICADO:** taxa de aprovação; nenhuma fonte mede isso.

**Limitações duras do TWA (é um Chrome, não um app nativo):**

- **Sem acesso a filesystem nativo e sem SQLite nativo.** O conteúdo roda no motor do Chrome;
  o contêiner "shares storage with the browser" (web.dev, mesma URL). Banco = IndexedDB/OPFS,
  não arquivo `.sqlite` no disco do aparelho. Não existe plugin nativo: nada de
  `@capacitor-community/sqlite`, nada de SAF do Android.
- **Primeiro lançamento offline quebra.** O service worker ainda não foi registrado, então o
  usuário que baixa da Play e abre sem rede vê a **página de erro do Chrome**. A correção
  documentada é escrever uma `LauncherActivity` própria que checa rede antes de lançar
  (https://developer.chrome.com/docs/android/trusted-web-activity/offline-first — acesso
  2026-12-06). Isso é código Android nativo, não configuração.
- **Trabalho em background** limitado ao que o service worker faz (sem serviço persistente).
  **NÃO VERIFICADO** para casos específicos de sync em background; a doc não promete nada.
- **Ferramenta:** `@bubblewrap/cli` 1.28.1, publicado 2026-12-01; requer Node ≥ 18; o próprio
  README diz "This is not an officially supported Google product"
  (https://github.com/GoogleChromeLabs/bubblewrap — acesso 2026-12-06).

**Leitura para este projeto:** TWA resolve "estar na Play Store", mas **não** resolve
"arquivo local + SQLite de verdade". Se o requisito é o app gravar/ler `.sqlite` e GEDCOM na
pasta do usuário, o TWA não entrega — e o requisito teria que virar "importa/exporta pelo
seletor do navegador".

---

## (c) Capacitor — versão atual e modelo

**Versão em 2026: 9.x.** Fatos do registro npm (https://registry.npmjs.org/@capacitor/core —
acesso 2026-12-06):

| Pacote | Versão | Publicado |
|---|---|---|
| `@capacitor/core` | **9.1.0** | 2026-12-04 |
| `@capacitor/core` 9.0.0 (GA) | 9.0.0 | 2026-11-30 |
| `@capacitor/core` 8.0.0 (GA anterior) | 8.0.0 | 2025-12-08 |
| `@capacitor/android` / `@capacitor/ios` | 9.1.0 | 2026-12-04 |
| `@capacitor/filesystem` | 9.0.0 | 2026-11-30 |
| `@capacitor-community/sqlite` | **8.1.1** | 2026-08-06 |
| `@capacitor/electron` | 2.5.0 | **2021-09-07** (parado) |

Cadência: um major por ano, entre novembro e dezembro (8.0 em 2025-12-08, 9.0 em 2026-11-30).
A doc já está em v9 (https://capacitorjs.com/docs — acesso 2026-12-06).

**Modelo:** "cross-platform native runtime" que cria um **contêiner nativo** com o **WebView
do sistema** — WKWebView no iOS, WebView do Android — expondo APIs nativas por plugins em
Swift/Java/JS; o mesmo código roda no navegador como PWA, com o plugin caindo para
implementação web (https://capacitorjs.com/docs, https://capacitorjs.com/docs/web/progressive-web-apps
— acesso 2026-12-06).

**Diferença para Tauri** (a pergunta é pertinente, mas Tauri fica fora do escopo de
distribuição móvel aqui): o Tauri se anuncia por "**smaller bundle size by using the system's
native webview**" (https://v2.tauri.app/start/ — acesso 2026-12-06) — ou seja, os dois usam
WebView do sistema; o que muda é o **núcleo**: Tauri é Rust e não tem runtime de plugin
JS-para-nativo no mesmo molde do Capacitor. A diferença que **realmente** separa Capacitor de
Electron é outra: Electron **empacota** Chromium + Node; Capacitor e Tauri usam o WebView que
já existe no aparelho.

**Requisitos do Capacitor 9** (https://capacitorjs.com/docs/updating/9-0 — acesso 2026-12-06):

- iOS: **Xcode 27+**, deployment target **iOS 16.0+**, Swift 6 (novo `App.swift` com `@main`);
- Android: **minSdk 26**, `compileSdk`/`targetSdk` **37**, **AGP 9**, **JDK 21**;
- o runtime do Cordova agora é opcional e só entra no build se houver plugin Cordova
  (economiza um pouco de tamanho).

**SQLite — `@capacitor-community/sqlite` 8.1.1**
(https://github.com/capacitor-community/sqlite — acesso 2026-12-06):

- Nativo (iOS/Android): SQLite real no aparelho, com **SQLCipher** para criptografia —
  inclusive quando o banco não é cifrado, a lib usada é o SQLCipher, e o README avisa que isso
  cai em regulação de exportação de criptografia dos EUA (relatório anual de autoclassificação).
- **Electron**: suportado, com `better-sqlite3-multiple-ciphers`.
- **Web/PWA**: não é SQLite nativo — é `jeep-sqlite` + `sql.js` (WASM) com os dados em
  **IndexedDB**. Versões travadas: `jeep-sqlite@2.8.0` e `sql.js@1.11.0`, e `sql-wasm.wasm`
  tem que vir do `sql.js` 1.11.0 (1.13+ falha com "function import requires a callable").
- Peer dependency declarada: `@capacitor/core >= 8.0.0` — cobre o 9.x por semver, mas o
  release mais novo do plugin é **anterior** ao GA do Capacitor 9 (2026-08-06 vs 2026-11-30).
  O README no master já aponta para o guia "Updating to Capacitor 9". **Risco a medir no
  primeiro build real** (não verificado em app compilado): compatibilidade binária do plugin
  com o core 9.
- Pegadinhas de Android listadas pelo próprio README: JDK 21, AGP 9.4.1, `minSdk 26`,
  `targetSdk 37`, e excluir `build-data.properties` no `build.gradle`.

**Filesystem:** `@capacitor/filesystem` 9.0.0 (2026-11-30) — leitura/escrita em diretórios do
app e, com permissões, em pastas compartilhadas do Android. **NÃO VERIFICADO:** o conjunto
exato de diretórios permitidos no Android 14+/15+ sem SAF; consultar a doc do plugin antes de
prometer "abrir a pasta do cliente".

**Plataformas:** a doc só lista **iOS, Android e Web/PWA**. O pacote `@capacitor/electron`
parou na 2.5.0 (2021) — **não existe alvo Electron mantido**. Windows com Capacitor = PWA
instalado (ou Electron/Tauri separado).

**Publicação:** "Because Capacitor apps are normal native apps at the end of the day, the way
they are deployed to the Google Play Store is just like any other native Android app"
(https://capacitorjs.com/docs/android/deploying-to-google-play — acesso 2026-12-06). Ou seja:
AAB assinado, Play App Signing, mesma trilha de qualquer app — sem DAL, sem `assetlinks.json`.

---

## (d) Electron

- **Versão:** 45.6.1, publicado 2026-12-03 (npm, acesso 2026-12-06). Maturidade: mantido pela
  OpenJS Foundation, usado por VS Code entre outros
  (https://github.com/electron/electron — acesso 2026-12-06).
- **Arquitetura:** "based on Node.js and Chromium" (README do repo, mesma URL) — empacota o
  navegador inteiro dentro de cada app.
- **Tamanho e memória:** não há número oficial da Electron. Medição de terceiro (uma execução,
  macOS, autor admite N=1): app demo **244 MiB** e **~409 MB** de RAM com 6 janelas, contra
  8,6 MiB e ~172 MB no Tauri (https://www.gethopp.app/blog/tauri-vs-electron, 2025-04-09,
  acesso 2026-12-06). Serve como ordem de grandeza, **não** como benchmark do seu app.
- **Móvel: não existe.** Electron é Windows/macOS/Linux. Não publica na Play Store.
- **Com SvelteKit:** caminho conhecido — `adapter-static` gera o build e o Electron carrega
  via `file://`; SQLite pelo `better-sqlite3` no processo principal. Esforço baixo, mas é uma
  **segunda stack** para manter (main/preload/IPC, empacotador, assinatura de código).

---

## (e) Comparação

| Critério | PWA + TWA | Capacitor 9 | Electron |
|---|---|---|---|
| Acesso a arquivo local | Só via seletor do navegador; handle persistente só em Chromium desktop (MDN: "Limited availability") | **Sim**, plugin nativo de filesystem (escopo de diretórios a confirmar) | **Sim, total** (Node `fs`) |
| SQLite | Não nativo. `jeep-sqlite`/`sql.js` em IndexedDB; ou OPFS | **Nativo**, com SQLCipher | **Nativo**, `better-sqlite3` |
| Offline real | Sim, mas storage do navegador pode ser evictado (Safari: 7 dias sem interação) e o 1º launch offline no TWA quebra sem código nativo extra | Sim — arquivo no disco do app | Sim — arquivo no disco |
| Play Store | **Sim**, via AAB + DAL + critérios de PWA; risco de régua de "funcionalidade mínima" | **Sim**, app nativo normal | **Não** |
| Windows | **Sim** — instalar pelo Edge/Chrome; até Microsoft Store | Só como PWA instalado | **Sim**, instalador próprio |
| Tamanho | ~0 (é o site) | Base nativa + web assets. **NÃO VERIFICADO:** APK/AAB final | **~244 MiB** medidos por terceiro (N=1) |
| Esforço de dev | Menor para publicar; maior para contornar falta de FS/SQLite nativo | Médio: projeto Android + iOS, plugin, `cap sync` a cada build | Médio: main/preload/IPC + empacotador; **sem** móvel |
| iOS | Add to Home Screen, sem prompt, push só 16.4+, dados evictáveis | Sim (Xcode 27, iOS 16+) | Não |

**Esforço de build SvelteKit** (comum às três): `@sveltejs/kit` 3.5.0 (2026-12-04). Atenção —
no SvelteKit 3 **não existe mais `svelte.config.js`**; a config foi para `vite.config.js`
(https://svelte.dev/docs/kit/adapter-static — acesso 2026-12-06). Para shell nativo é preciso
`ssr = false` + `adapter-static` com `fallback` (modo SPA), porque não há servidor Node dentro
do app. **NÃO VERIFICADO:** não há guia oficial Capacitor+SvelteKit na doc do Capacitor
(URL testada retorna 404); o caminho é o genérico "qualquer projeto JS moderno".

---

## Riscos e pendências

1. **`@capacitor-community/sqlite` 8.1.1 é anterior ao Capacitor 9 GA.** Compilar um app
   mínimo e rodar as queries do import GEDCOM antes de fechar a escolha. (não verificado)
2. **Escopo de filesystem no Android moderno** — confirmar quais diretórios o plugin alcança
   sem SAF; é o que decide se o usuário "abre a pasta dele".
3. **Tamanho final do AAB** do Capacitor: não medido, não estimar para o cliente.
4. **Desempenho com 10.000 pessoas:** SQLite aguenta com folga, mas **não há medição** deste
   app; o gargalo provável é o parse do GEDCOM em JS, não o banco. Medir com arquivo real.
5. **TWA não atende** o requisito "gravar `.sqlite`/GEDCOM no disco do usuário" — se esse
   requisito for inegociável, TWA sai da mesa.
6. **Electron não atende** a Play Store — só entra como complemento desktop.

## Fontes (todas acessadas em 2026-12-06)

- web.dev — critérios de instalabilidade: https://web.dev/articles/install-criteria (atualizada 2024-09-19)
- web.dev — PWA em app Android / TWA, storage compartilhado, crashes: https://web.dev/articles/using-a-pwa-in-your-android-app
- Chrome for Developers — conceitos de Android para dev web (AAB, Play App Signing, DAL): https://developer.chrome.com/docs/android/trusted-web-activity/android-for-web-devs
- Chrome for Developers — TWA offline-first: https://developer.chrome.com/docs/android/trusted-web-activity/offline-first
- MDN — instalar/desinstalar PWAs: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Installing
- MDN — cotas e evicção de storage (Safari, 7 dias): https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria
- MDN — `showOpenFilePicker` ("Limited availability"): https://developer.mozilla.org/en-US/docs/Web/API/Window/showOpenFilePicker
- MDN — OPFS (Baseline desde 2023-03): https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system
- WebKit — Safari 16.4, Web Push em web apps da Tela de Início: https://webkit.org/blog/13966/webkit-features-in-safari-16-4/
- Microsoft Learn — PWAs no Edge (ícones, taskbar, Microsoft Store): https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps-chromium/
- Google Play — política de Spam (webview sem permissão, conteúdo repetitivo): https://support.google.com/googleplay/android-developer/answer/9899034
- Bubblewrap (CLI 1.28.1, 2026-12-01; Node ≥ 18; "not an officially supported Google product"): https://github.com/GoogleChromeLabs/bubblewrap
- Capacitor docs v9: https://capacitorjs.com/docs · PWA: https://capacitorjs.com/docs/web/progressive-web-apps · Play: https://capacitorjs.com/docs/android/deploying-to-google-play · upgrade 9.0: https://capacitorjs.com/docs/updating/9-0
- `@capacitor-community/sqlite` 8.1.1: https://github.com/capacitor-community/sqlite
- Registro npm (versões e datas de publicação): https://registry.npmjs.org/@capacitor/core · /@capacitor-community/sqlite · /@capacitor/filesystem · /@capacitor/electron · /electron · /@tauri-apps/cli · /@sveltejs/kit · /@bubblewrap/cli
- Tauri — "smaller bundle size by using the system's native webview": https://v2.tauri.app/start/
- Electron — README (Node.js + Chromium): https://github.com/electron/electron
- Gethopp — medição de tamanho/memória Electron vs Tauri, 2025-04-09, N=1, macOS: https://www.gethopp.app/blog/tauri-vs-electron
- SvelteKit — `adapter-static` (SvelteKit 3, config em `vite.config.js`): https://svelte.dev/docs/kit/adapter-static
