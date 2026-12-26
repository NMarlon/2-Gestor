# IF-20261226-009 — App Android: notificação fixa do estado do Industries Flow (relato)

## RESULTADO
CONCLUIDO. App Android nativo (Java puro, AGP 8.5.2, minSdk 26 / target 34) em `2.1 - Industries Flow/app-android/` com **notificação fixa** do estado do Industries Flow, lido da subpágina privada do painel (Basic Auth), por polling configurável; APK debug em `app-android/dist/industries-flow-debug.apk` (28.601 bytes).

- Tela de ajustes: URL, usuário, senha, switch ligar/desligar, frequência (1/5/15/30/60 min), o que mostrar (título/detalhes), quais eventos avisam (nova ordem / fim / pausa), Testar conexão, Salvar.
- Foreground service (canal `if_estado`, IMPORTANCE_LOW): `Rodando · IF-…` / `Fila aguardando` / `Em pausa` / `Sem conexão`; eventos em canal `if_eventos`.
- Credenciais cifradas com AndroidKeyStore (AES/GCM 256) — não ficam em texto puro; nada hardcoded no repo.
- User-Agent de navegador obrigatório (sem ele o site devolve 403, medido), Basic Auth, HTTPS; BootReceiver; POST_NOTIFICATIONS pedido no Android 13+.
- Toolchain instalada pelo gestor: JDK 17 Temurin (`~/.jdks/temurin17`), Android SDK (`AppData/Local/Android/Sdk`, platform 34, build-tools 34.0.0, licenças aceitas), Gradle 8.7 (`~/tools/gradle-8.7`); caches aquecidos.
- Testes JVM `PainelParserTest`: 8 testes, 0 falhas; `clean test assembleDebug` → BUILD SUCCESSFUL em 46 s.

## status
CONCLUIDO — falta o teste físico do NMarlon no aparelho (aceite declarado na ordem). Push pendente (falha_push).

## arquivos_alterados
- 2.1, commit `be0d283` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-009`): 19 arquivos, +2638 — `app-android/` (gradle 4, README 110, Manifest, 7 classes Java, 2 vector icons, activity_main.xml, PainelParserTest, painel-exemplo.html) + `.gitignore` (linhas novas do app + a linha `contexto_compilado.md` que já estava modificada sem commit).
- Fora do commit (ignorados): `app-android/dist/industries-flow-debug.apk`, `local.properties`, `app/build/`, `.gradle/`.
- 2-Gestor: brief `briefs/2026-12-26-app-android-notificacao-industries-flow.md` (commit `06b5a35`, GESTOR-IF) + este relato.

## comandos_executados
- Gestor: downloads JDK 17 / cmdline-tools / Gradle 8.7; `sdkmanager --licenses` + `platform-tools platforms;android-34 build-tools;34.0.0`; warm-up de build (AGP 8.5.2) em scratch.
- `oc-brief.ps1 -Dir "C:/MarlonScripts/2.1 - Industries Flow" -Brief .../2026-12-26-app-android-notificacao-industries-flow.md -LogPath .../oc-app-android.log` → exit 0, 1 tentativa, `opencode/deepseek-v4.1-flash-free`.
- Verificação: `gradle.bat --no-daemon --console=plain clean test assembleDebug`; `aapt2 dump badging`; `sha256sum`; `grep` de segredo/User-Agent; `git show --stat`, `git status`.

## evidencia
- `clean test assembleDebug` → `BUILD SUCCESSFUL in 46s`, 60 tarefas; `tests="8" skipped="0" failures="0" errors="0"` (app/build/test-results/testDebugUnitTest/TEST-com.techfinder.industriesflow.PainelParserTest.xml).
- `aapt2 dump badging dist/industries-flow-debug.apk` → `package: name='com.techfinder.industriesflow' versionCode='1' versionName='1.0'`, `sdkVersion:'26'`, `targetSdkVersion:'34'`, permissões INTERNET, POST_NOTIFICATIONS, FOREGROUND_SERVICE, FOREGROUND_SERVICE_DATA_SYNC, RECEIVE_BOOT_COMPLETED, `application-label:'Industries Flow'`.
- `sha256sum dist/industries-flow-debug.apk` → `8c6ae10a13cb6ced7d9b4aab268ea340103fbb1a033d01e5fc06020be59ca3ee`, 28.601 bytes.
- `grep -n "User-Agent" PainelClient.java` → `Mozilla/5.0 (Linux; Android 13) IndustriesFlowApp/1.0`; `grep -rn "TF_PANEL\|TF_IF_TOKEN" app-android` → nada.
- `git show --stat be0d283` → 19 arquivos; `git status --short | grep app-android` → vazio (build/dist/local.properties ignorados).
- Fonte: GET com UA+Basic → 200 (33 KB) medido pelo gestor; sem UA → 403; sem auth → 401.

## nao_testado
- **Teste físico no aparelho do NMarlon** (aceite da ordem) — não há celular/adb na máquina; instalar o APK e ligar o acompanhamento.
- Sem emulador: tela, serviço e notificações não rodaram num Android real; verificado só por build + testes JVM do parser + leitura do código.
- Canais/permissão de notificação do Android não executados.

## riscos
- O parser do HTML do painel é acoplado à marcação (se o template mudar, quebra; há 8 testes com fixture sintética + amostra real).
- Android pode matar o serviço (START_STICKY + BootReceiver amenizam; algumas OEMs pedem "sem restrição de bateria").
- Push pendente (2.1 e 2-Gestor).

## proximo_passo
- NMarlon instalar `C:\MarlonScripts\2.1 - Industries Flow\app-android\dist\industries-flow-debug.apk` (permitir fontes desconhecidas), abrir o app, preencher usuário/senha do painel (TF_PANEL_USER/TF_PANEL_PASS no .env do Site), **Testar conexão** e ligar o acompanhamento.

## Perguntas do OpenCode
nenhuma

## Delegacao
- OpenCode (oc-brief, exit 0, deepseek-v4.1-flash-free, 1 tentativa): criou o projeto, testes, README, buildou e commitou `be0d283`.
- Gestor: preparo do toolchain (JDK/SDK/Gradle + licenças + warm-up), brief `06b5a35`, disparo, verificação (build limpo, 8 testes, aapt2, sha256, grep, git), relato/fechamento.

## Onde está registrado
`2.1 - Industries Flow/app-android/` (README, fontes, testes); commit `be0d283`; `app-android/dist/industries-flow-debug.apk`; `2-Gestor/briefs/2026-12-26-app-android-notificacao-industries-flow.md`; log `2-Gestor/logs/oc-app-android.log`.

Ordem: IF-20261226-009
