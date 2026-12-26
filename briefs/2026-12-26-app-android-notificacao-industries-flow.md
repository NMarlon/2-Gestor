# IF-20261226-009 — App Android: notificação fixa com o estado do Industries Flow (brief)

**order_id:** IF-20261226-009 · **Projeto:** IF
**Origem:** DEV via MegaMan 2026-12-23 12:10 (fila aprovada pos. 29; despachada em 2026-12-26 16:07:59Z) — pedido registrado a partir da fila-estado; palavras literais do DEV não registradas (não inventar literal).
**Repos do despacho:** `2-Gestor` (base 9492155), `2.1 - Industries Flow` (base 2c6afb8), `2.3 - Fiscal` (base 477131b — só log do fechamento). **Entrega: `2.1 - Industries Flow/app-android/` (novo) + `.gitignore` do 2.1.**
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; commit com trailer `Ordem: IF-20261226-009`; sem push (falha_push do gestor).

## Descrição da ordem (literal do ledger)

"App Android no celular do NMarlon que se comunica com o estado do Industries Flow (subpagina privada do Painel no Tech Finder e/ou endpoint dela, ou forma que funcione bem) e mostra notificacao fixa com o passo/ordem em execucao atualmente (ou 'fila aguardando' quando nada roda), atualizando sozinha quando o passo muda; configuravel por ele (ligar/desligar, o que mostrar, frequencia, quais eventos avisam); caprichar na experiencia; credenciais do Painel/token com seguranca, nunca em texto puro no repo nem no chat. Aceitacao: notificacao fixa visivel mostrando a ordem atual, atualizando sozinha; teste fisico dele no aparelho confirma; commit sempre + push sempre (push bloqueado: relatar, nunca forcar outro caminho); relato com evidencia e certificacao de delegacao (quem executou o que)."

## Contexto já verificado (não re-investigue)

- **Fonte de dados: a subpágina privada do painel** (não existe endpoint JSON de leitura; `receber.php` é só POST). Medido pelo gestor em 2026-12-26:
  - `GET https://techfinder.dev.br/painel/industries-flow/` **sem User-Agent de navegador → 403** (bloqueio); sem auth → 401 Basic; com `User-Agent: Mozilla/5.0 (...)` + `Authorization: Basic base64(usuario:senha)` → **200**, ~33 KB de HTML. ⇒ o app DEVE mandar User-Agent de navegador em toda requisição (ex.: `Mozilla/5.0 (Linux; Android 13) IndustriesFlowApp/1.0`).
  - Credenciais: as do painel (Basic Auth) — `TF_PANEL_USER` / `TF_PANEL_PASS` no `.env` do Site (NUNCA imprimir). O app recebe as credenciais do usuário na tela de ajustes; nada hardcoded.
  - Amostra real do HTML do painel (estado de 26/12): `C:/Users/Marlon/AppData/Local/hermes/cache/scratch/painel-html-sample.html` (33 KB) — leia para ver a marcação exata.
  - Estrutura (PHP puro, sem JS):
    * `<section class="if-topo-estado if-topo-rodando|if-topo-pausa|if-topo-livre [if-topo-velho]" aria-label="Estado do fluxo">` → dentro, `<p class="if-topo-linha">` com `<strong class="if-topo-selo">Rodando</strong>` (ou `Em pausa`, ou `Livre`) e depois ` · IF-20261226-009 · IF · perfil default · última atividade há 4 min`; quando velho há antes `<span class="if-topo-qualifica">último estado conhecido</span> ·`; quando `Em pausa`, o texto depois do selo é o motivo.
    * Rodando: `<article class="if-card">` (um por ordem) com `<h3>TÍTULO</h3>` (descrição longa) e `<dl><dt>Ordem</dt><dd>IF-...</dd> <dt>Projeto</dt><dd>IF</dd> <dt>Status</dt><dd>em execucao</dd> <dt>Desde</dt><dd>26/12/2026 13:07 · há 4 min</dd> <dt>Perfil</dt><dd>default</dd> ...</dl>`.
    * Livre: `<p class="vazio">Nenhuma ordem em execução neste momento.</p>`.
    * Pausa: `<section ...if-topo-pausa ...>` e um `<p class="if-aviso ...">` com o motivo.
- **Toolchain Android já instalado pelo gestor (usar exatamente):**
  - JDK 17: `JAVA_HOME=C:/Users/Marlon/.jdks/temurin17` (Temurin 17.0.21.1; `bin/java.exe` ok).
  - Android SDK: `C:/Users/Marlon/AppData/Local/Android/Sdk` (`platforms/android-34`, `build-tools/34.0.0`, `platform-tools`; licenças aceitas).
  - Gradle 8.7: `C:/Users/Marlon/tools/gradle-8.7/bin/gradle.bat` — caches `~/.gradle` já aquecidos pelo gestor (AGP 8.5.2 e dependências baixadas; um `assembleDebug` de aquecimento levou 2m05s na 1ª vez, agora é rápido). Não há `gradlew` no projeto: chame o gradle do caminho acima.
  - Build que funciona (bash do Hermes):
    ```
    export JAVA_HOME="C:/Users/Marlon/.jdks/temurin17"
    export ANDROID_HOME="C:/Users/Marlon/AppData/Local/Android/Sdk"
    cd "C:/MarlonScripts/2.1 - Industries Flow/app-android"
    /c/Users/Marlon/tools/gradle-8.7/bin/gradle.bat --no-daemon --console=plain test assembleDebug
    ```
    `local.properties` (não commitar): `sdk.dir=C\:\\Users\\Marlon\\AppData\\Local\\Android\\Sdk`.
- `2.1 - Industries Flow/.gitignore` existe e JÁ tem uma modificação não commitada (linha `contexto_compilado.md`): mantenha-a e só acrescente as linhas novas (não reverta o que está lá).
- O painel é HTTPS com certificado válido (não precisa de HTTP claro).

## Escopo único

### 1. Projeto Android `2.1 - Industries Flow/app-android/` — Java puro, sem AndroidX/Compose/Kotlin, sem libs de terceiros (só `junit:junit:4.13.2` para teste)

Gradle: AGP **8.5.2**; `compileSdk 34`; `minSdk 26`; `targetSdk 34`; namespace/applicationId `com.techfinder.industriesflow`; versionName `1.0`. `settings.gradle` com `pluginManagement` (google, mavenCentral, gradlePluginPortal) e `dependencyResolutionManagement` (google, mavenCentral, `FAIL_ON_PROJECT_REPOS`); `gradle.properties` com `org.gradle.jvmargs=-Xmx2048m` e `android.useAndroidX=false`; `build.gradle` raiz com `id 'com.android.application' version '8.5.2' apply false`.

Arquivos (mínimo):
- `app/src/main/java/com/techfinder/industriesflow/EstadoPainel.java` — POJO: `selo`, `topoTexto`, `orderId`, `titulo`, `status`, `desde`, `velho` (boolean).
- `.../PainelParser.java` — `public static EstadoPainel parse(String html)` por regex, tolerante a espaços/quebras: seção `if-topo-estado` até `</section>` (`velho` = a tag de abertura contém `if-topo-velho`); `selo` = texto de `<strong ... if-topo-selo ...>…</strong>`; `topoTexto` = texto do `<p ... if-topo-linha ...>…</p>` da seção (strip tags + entidades + colapsar espaços); `orderId` = primeiro `IF-\d{8}-\d{3}` do `topoTexto` (senão `<dt>Ordem</dt>\s*<dd>…</dd>` do 1º `if-card`); se `selo`="Rodando": 1º `<article class="if-card">…</article>` → `titulo` (h3), `status` (`<dt>Status</dt>`→dd), `desde` (`<dt>Desde</dt>`→dd); decodificar `&amp; &lt; &gt; &quot; &#039; &nbsp;`.
- `.../ArmazenamentoSeguro.java` — usuário e senha cifrados com chave do **AndroidKeyStore** (alias `if_app_key`, AES/GCM 256, `setRandomizedEncryptionRequired(true)`), guardando `Base64(iv):Base64(ciphertext)` no SharedPreferences `if_prefs`; `salvarSegredo(ctx, chave, valor)` / `lerSegredo(ctx, chave)` (falha → ""); nunca logar nem imprimir.
- `.../PainelClient.java` — `consultar(url, usuario, senha)`: `HttpURLConnection` GET (timeouts 10 s), headers `User-Agent: Mozilla/5.0 (Linux; Android 13) IndustriesFlowApp/1.0`, `Accept: text/html`, `Authorization: Basic base64(usuario:senha)`; 200 → `PainelParser.parse`; 401 → "Usuário ou senha inválidos (401)"; outro → "HTTP <código>"; IOException → "Sem conexão: …". Devolve resultado com `estado` ou `erro`; nunca loga a senha.
- `.../MonitorService.java` — **foreground service** (`startForeground` imediato com notificação "Consultando…"):
  * canal fixo `if_estado` (IMPORTANCE_LOW, sem som) → notificação fixa id 1: `setOngoing(true)`, `setOnlyAlertOnce(true)`, `setContentIntent` → MainActivity;
  * polling em thread própria (`HandlerThread`/`ScheduledExecutorService`), intervalo = pref `freq_min` (1/5/15/30/60; default 5), com consulta imediata no start;
  * notificação fixa: **Rodando** → título `Rodando · <orderId>`, texto = título curto da ordem (se `mostrar_titulo`, cortar ~90 chars) e, se `mostrar_detalhes`, incluir `status`/`desde` (BigTextStyle com `topoTexto`); **Livre** → título `Fila aguardando`, texto `Nenhuma ordem em execução.`; **Em pausa** → título `Em pausa`, texto = motivo; **erro** → título `Sem conexão`, texto = erro (mantém o último estado em subtexto, se houver); sempre `setSubText("Atualizado " + HH:mm)` (hora local);
  * eventos (canal `if_eventos`, IMPORTANCE_DEFAULT, id 2), só se o checkbox respectivo estiver ligado, comparando com o último estado persistido (`ultimo_selo`, `ultimo_order` em `if_prefs`): `avisar_novo` (Rodando com orderId diferente do último), `avisar_fim` (Rodando→Livre), `avisar_pausa` (vira Em pausa); texto curto; toque abre MainActivity;
  * `onStartCommand` → `START_STICKY`; `onDestroy` para o loop.
- `.../MainActivity.java` + `app/src/main/res/layout/activity_main.xml` (ScrollView) — tela de ajustes: URL (default `https://techfinder.dev.br/painel/industries-flow/`), usuário, senha (`inputType=textPassword`); switch **Ligar acompanhamento** (on → salva, pede `POST_NOTIFICATIONS` no Android 13+, `startForegroundService(MonitorService)`; off → `stopService`); frequência (1, 5, 15, 30, 60 min; default 5); checkboxes **o que mostrar** (`mostrar_titulo`, `mostrar_detalhes`); checkboxes **quais eventos avisam** (`avisar_novo`, `avisar_fim`, `avisar_pausa`); botão **Testar conexão** (consulta em thread → Toast/TextView com selo + orderId ou o erro); botão **Salvar**. Campo senha em branco = manter a atual; nada de credencial em log.
- `.../BootReceiver.java` — `BOOT_COMPLETED`: se pref `ligado` → `startForegroundService` (try/catch).
- `app/src/main/AndroidManifest.xml`: permissões `INTERNET`, `POST_NOTIFICATIONS`, `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_DATA_SYNC`, `RECEIVE_BOOT_COMPLETED`; `<application android:label="Industries Flow">`; MainActivity MAIN/LAUNCHER exportada; `MonitorService` `android:foregroundServiceType="dataSync"` e `exported="false"`; `BootReceiver` exportado com filtro `BOOT_COMPLETED`. Ícones vector simples: `res/drawable/ic_stat_flow.xml` (notificação) e `res/drawable/ic_launcher_flow.xml` (app).
- `app/src/test/java/com/techfinder/industriesflow/PainelParserTest.java` — JUnit 4, ≥5 testes com HTML sintético: (1) Rodando com card (selo/topo/orderId/titulo/status/desde); (2) Livre; (3) Em pausa com motivo; (4) `if-topo-velho` → `velho=true`; (5) HTML sem seção → não estoura (selo vazio). Pode também copiar a amostra real para `app/src/test/resources/painel-exemplo.html` (sem credenciais) e fazer 1 smoke (selo não vazio).
- `app-android/README.md` — o que é; compilar (comandos do toolchain); instalar (adb install -r ou copiar o APK e abrir permitindo "fontes desconhecidas"); configurar (usuário/senha do painel = TF_PANEL_USER/TF_PANEL_PASS no .env do Site; URL default); como funciona (polling/frequência/notificação); segurança (Keystore, nada hardcoded, HTTPS); limitações (depende do site; parsing do HTML do painel; falta o teste físico no aparelho).

### 2. Build + APK

- `gradle --no-daemon --console=plain test assembleDebug` → `BUILD SUCCESSFUL`.
- Copiar o APK para **`2.1 - Industries Flow/app-android/dist/industries-flow-debug.apk`** (criar `dist/`; NÃO commitar).
- `C:/Users/Marlon/AppData/Local/Android/Sdk/build-tools/34.0.0/aapt2.exe dump badging <apk> | head -20` para conferir.

### 3. `.gitignore` (raiz do 2.1) — acrescentar

```
app-android/.gradle/
app-android/build/
app-android/app/build/
app-android/local.properties
app-android/dist/
app-android/.idea/
```

### 4. Commit (um só, no 2.1 — OPENCODE-WORKSPACE, trailer)

Caminhos explícitos: `.gitignore` e `app-android/` (só fontes: .java, .gradle, .xml, .md, testes e fixture; SEM `build/`, `dist/`, `local.properties`, `.gradle/`). Rodar do cwd do 2.1:
`bash C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh OPENCODE-WORKSPACE -m "feat: app Android de notificacao do estado do Industries Flow (IF-20261226-009)" -m "Ordem: IF-20261226-009" -- .gitignore app-android`

## Proibido

Tocar `motor/`, `2.3 - Fiscal`, `Site TechFinder Servicos` (sem site/deploy), `2-Gestor` (só o gestor commita lá), outros projetos; `git add -A`/`.`/`commit -a`/amend/rebase/push/force; credencial no repo/chat/log; dependência além de junit (sem AndroidX/Kotlin/Compose); mudar AGP/Gradle/JDK.

## Critério de aceite (verificável)

1. `gradle --no-daemon --console=plain test assembleDebug` → `BUILD SUCCESSFUL`; `app/build/test-results/test/TEST-*.xml` com `tests="≥5"` e `failures="0"` (colar as linhas).
2. `ls -la app-android/dist/industries-flow-debug.apk`; `aapt2 dump badging` → `package: name='com.techfinder.industriesflow'`, `versionName='1.0'`, `sdkVersion:'26'`, `targetSdkVersion:'34'`, permissões INTERNET/FOREGROUND_SERVICE/POST_NOTIFICATIONS/RECEIVE_BOOT_COMPLETED.
3. `grep -rn "TF_PANEL\|TF_IF_TOKEN" app-android` → **nada**; `grep -n "User-Agent" app-android/app/src/main/java/com/techfinder/industriesflow/PainelClient.java` → presente.
4. `git show --stat HEAD` → commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-009`; só `.gitignore` e `app-android/**` (sem `build/`, `dist/`, `local.properties`, `.gradle/`); `git status --short | grep app-android` → vazio (ignorados).
5. Colar trecho do README e o `git show --stat`.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou; sem inventar número. Se precisar de decisão do gestor, linha final começando por `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-009
