# IF-20261228-005 — relato: página do Hues and Cues Android no site Tech Finder com download do APK (pt/en/es)

## RESULTADO
CONCLUIDO — página pública do jogo no ar em 3 idiomas: `https://techfinder.dev.br/projetos/hues-and-cues.html` (+ `/en/` e `/es/`), com apresentação do jogo e botão **"Baixar o APK (Android)"** apontando para `/downloads/HuesAndCues-0.1.0-debug.apk` (200; 59.935.628 bytes; `Content-Type: application/vnd.android.package-archive`). APK compilado pelo gestor do repo privado `NMarlon/Hues-And-Cues` (main `06c10cb`, versionName 0.1.0, versionCode 1, minSdk 26): JDK 17 (Temurin, baixado no scratch) + Android SDK local (`%LOCALAPPDATA%\Android\Sdk`, platform 34/build-tools 34.0.0) + Gradle 8.9 → `BUILD SUCCESSFUL in 15m 54s` (36 tasks); sha256 `3c75f290b5da0b37f61aaa7d61552214a480e7f407c8ecb5e5fcc32666763240`. Página: `Case · Jogo`, tabuleiro 480 cores (12×40, A–L, 1–40), dica de 1 palavra, 2ª dica de até 2 palavras, 2 palpites, pontuação por proximidade; modos local, online P2P WebRTC com QR, bots; requisitos Android 8.0+; versão de teste (debug). Cards novos no topo dos índices (pt/en/es), contadores 18→19 e Produtos 13→14; capa `assets/img/projetos/hues-and-cues.svg` (grade 12×40); `sitemap.xml` +3 URLs; `scripts/deploy.py` `PUBLISHABLE_DIRS` += `"downloads"`.

## status
CONCLUIDO. Site publicado por FTP: `Upload concluido: 88 arquivos. 61.601.212 bytes.`; todas as conferências no ar deram 200.

## arquivos_alterados
- `Site TechFinder Servicos` `b457c2e` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261228-005`; push `9e1667a..b457c2e` ok): `assets/img/projetos/hues-and-cues.svg` (novo), `downloads/HuesAndCues-0.1.0-debug.apk` (novo, 59.935.628 B), `projetos/hues-and-cues.html`, `en/projetos/hues-and-cues.html`, `es/projetos/hues-and-cues.html` (novos), `projetos/index.html`, `en/projetos/index.html`, `es/projetos/index.html`, `scripts/deploy.py` (+1), `sitemap.xml` (+9).
- `2-Gestor` `5cb7c26` (GESTOR-IF): brief (seq 816); este relato.

## comandos_executados
- Gestor: `git ls-remote`/clone raso do repo privado do jogo → leitura de docs/regras → download JDK 17 (Adoptium) → `bash ./gradlew :app:assembleDebug --console=plain --no-daemon` (env JAVA_HOME/ANDROID_HOME) → cópia do APK para `downloads/` → `despachante.py despachar --repo Site TechFinder` (seq 815) → `despachante.py brief` (seq 816) → `oc-brief.ps1 -Dir Site TechFinder` → verificação independente (`git show --stat`, curls, sha256 do APK baixado pelo ar) → push (site, 2-Gestor).
- OpenCode (1 rodada, free, exit 0, `logs/oc-pagina-hues-and-cues.log`): páginas pt/en/es, cards+contadores, capa SVG, `gen-sitemap.py`, `deploy.py` (PUBLISHABLE_DIRS + upload FTP), commit.

## evidencia
- `git show --stat b457c2e`: 10 files, `1133 insertions(+), 18 deletions(-)`; `git status --short` limpo; push `9e1667a..b457c2e HEAD -> main` (0/0).
- Deploy (log OpenCode): `Upload concluido: 88 arquivos. 61.601.212 bytes.`; `enviado downloads/HuesAndCues-0.1.0-debug.apk (59.935.628 bytes)`.
- No ar (meu curl): `/projetos/hues-and-cues.html` **200**; `/en/...` **200**; `/es/...` **200**; `/projetos/` **200**; `/` **200**; `/downloads/HuesAndCues-0.1.0-debug.apk` **200**, `Content-Length: 59935628`, `Content-Type: application/vnd.android.package-archive`; página pt contém 2× "Baixar o APK"; `en` 2× "Download the APK"; `es` 2× "Descargar el APK"; índice contém `hues-and-cues.html` (1); `sitemap.xml` tem 3 URLs `hues-and-cues`.
- APK baixado pelo ar: `59935628` bytes, sha256 `3c75f290b5da0b37f61aaa7d61552214a480e7f407c8ecb5e5fcc32666763240` (igual ao local).

## nao_testado
- Instalação/execução do APK num aparelho Android (sem aparelho/emulador aqui; build `assembleDebug` exit 0 e o APK é o mesmo que `export-apk.ps1` geraria).
- Teste visual do SVG/capas em navegador (só conferido o SVG por leitura/parse e o HTML por curl).

## riscos
- APK é **debug** (0.1.0) — 60 MB; a página diz "versão de teste (debug)" e requisitos (Android 8.0+, instalar apps desconhecidos). Se quiser release assinado, é decisão do NMarlon (fora do escopo).
- GitHub avisou `GH001: Large files detected` no push (60 MB > 50 MB); o repo aceitou (limite 100 MB/arquivo). Se crescer, avaliar LFS.
- `scripts/deploy.py` agora publica `downloads/` (pasta de nível raiz) — qualquer arquivo futuro em `downloads/` sobe junto num deploy completo.

## proximo_passo
- NMarlon: abrir a página no navegador, baixar o APK no celular e testar; se quiser, pedir versão release assinada (nome/ícone).
- Próxima da fila: IF-20261228-006 (icone/thumbnail do site Tech Finder — og:image) já registrada, aguardando a vez.

## Delegacao
- OpenCode (1 rodada, free, exit 0): páginas, cards, capa, sitemap, deploy.py, commit + deploy FTP.
- Gestor: build do APK (clone privado, JDK/SDK, gradle), despacho complementar 815, brief 816, verificação independente (curls + sha256), pushes, relato/fechamento.

## Perguntas do OpenCode
nenhuma

## Onde está registrado
Site: `projetos/hues-and-cues.html` (+en/es), `downloads/HuesAndCues-0.1.0-debug.apk`, `assets/img/projetos/hues-and-cues.svg`, `scripts/deploy.py`, `sitemap.xml`, commit `b457c2e`; `2-Gestor`: `briefs/2026-12-28-pagina-hues-and-cues.md`, `logs/oc-pagina-hues-and-cues.log`, este relato; `2.3 - Fiscal`: ledger seq 815 (despacho), 816 (brief), este relato.

Ordem: IF-20261228-005
