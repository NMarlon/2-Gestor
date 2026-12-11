# GESTOR — P-12 FileFuse (app desktop)

**Estado:** 2026-12-10 15:20 · feedback corrigido e validado pela UI (clique real → "Feedback enviado" e linha no banco). Restam decisões do DEV: release, toolchain instalado e `planning/` fora do git.

> Número **provisório**: este projeto não tinha caderno nem `P-XX` em `02-PROJETOS.md`.
> P-12 é o primeiro livre depois de P-11. O Gerente confirma na próxima auditoria.

## Objetivo do DEV (10/12, palavras dele)

> "Tem um bug no feedback que ele não está enviando feedback. Eu quero que você dê uma
> olhada nisso. No File Fuse."

Comportamento observado por ele: *"Eu clico em enviar e não faz nada."*

## Papel e limites

Sessão declarada **GESTOR** pelo Marlon em 10/12. Repo do projeto:
`C:\MarlonScripts\FileFuse` (Rust + Slint). Escrita é do OpenCode; este caderno e os
briefs são a entrega do gestor.

## Diagnóstico verificado (não re-investigar)

O envio de feedback do app passa por `src/feedback.rs::submit()` e depende de
`telegram_config.json` (token do bot + chat_id) **ou** das variáveis
`FILEFUSE_TELEGRAM_BOT_TOKEN` / `FILEFUSE_TELEGRAM_CHAT_ID`. Medido em 10/12:

| Verificação | Resultado |
|---|---|
| `telegram_config.json` em `%APPDATA%\FileFuse` | **não existe** |
| `telegram_config.json` ao lado do exe e no cwd do repo | **não existe** |
| Env vars `FILEFUSE_TELEGRAM_*` no ambiente | **nenhuma** |
| Conteúdo do zip publicado `releases/0.2.1/FileFuse-v0.2.1-windows-x64.zip` | 5 arquivos (`filefuse.exe`, `filefuse-runner.exe`, `filefuse-updater.exe`, `README.md`, `SHA256SUMS.txt`), **sem** config |
| Binário instalado | `filefuse.exe` de 24/09 16:41, 22.784.512 B — o zip é de `f08c5ae` (v0.2.1); o FeedbackView single-window entrou em `53a5b24` (27/08) e está nele |
| `src/feedback.rs` | última alteração `2b6b610` (25/08); `telegram_config()` em `:76-90`, falha **antes de qualquer HTTP** |

Consequência: sem credencial, `submit()` devolve
`t!("feedback.error_telegram_build")` = *"Não foi possível preparar o envio ao Telegram."*
e nada é enviado — determinístico, em qualquer instalação.

O próprio repo já declara o defeito: `DOCS/01-NOTAS-CERTIFICACAO.md` —
*"'Enviar feedback' usa um token que não acompanha o pacote e vai falhar"*.

**Segundo defeito (explica o "não faz nada"):** ao falhar, o handler em `src/main.rs:1680-1684`
mostra `format!("{}: {error}", t!("feedback.return_error"))`, e `feedback.return_error`
(pt-BR, linha 239) é *"Não foi possível retornar ao aplicativo principal."* — mensagem
sem relação com o envio, renderizada em `Theme.success` (verde, `ui/appwindow.slint`).
O usuário lê como "nada aconteceu".

Caminho que funciona hoje: "Enviar por e-mail" (mailto para
`techfinder.solutions@gmail.com`), dependente de cliente de e-mail no PC.

## Decisão do DEV (10/12)

Destino do feedback: **banco MySQL da hospedagem HostGator**, não Supabase. O DEV forneceu
`marlo470_filefuse` (user `marlo470_hermes-tf-filefuse`, host `localhost`, senha = a de
`TF_DB_PASS` do `.env` do site). O caminho técnico é um **endpoint PHP no site**
`https://techfinder.dev.br/api/feedback.php`, porque o app não pode carregar credencial de
banco nem falar MySQL direto.

## Execução — T-P12-001a (site), concluída em 10/12

| Item | Resultado medido |
|---|---|
| Plano do OpenCode | aprovado com 9 decisões (413, 429, `config.example.php`, sem `?alvo=`) |
| Commit | `38212bb` · `OPENCODE-P12 <p12@2gestor.local>` · 7 arquivos, +452/−8 |
| Deploy | `deploy.py --upload --remote-dir /` → 96 arquivos, 1.754.803 B |
| Baseline | home `200`; `/api/feedback.php` `404` (não existia) |
| `GET /api/setup.php` com `X-Token` | `ok:true`, `filefuse.feedback: {garantida:true, linhas:0}` |
| `GET /api/feedback.php` sem token | `404` (não confirma existência) |
| `POST {}` | `400` |
| `POST` válido (`[TESTE P12]`) | `201` |
| `GET /api/feedback.php` com token | `{"ok":true,"linhas":1}` |
| Home depois | `200` |

A linha `[TESTE P12]` fica na tabela `feedback` como prova; pode ser apagada no phpMyAdmin
(`DELETE FROM feedback WHERE titulo LIKE '[TESTE P12]%'`).

**Rollback do endpoint:** apagar `api/feedback.php` no servidor (FTP) e refazer o deploy
anterior; `api/config.php` volta ao conteúdo sem as chaves `ff_db_*` no próximo upload sem
elas. O banco `marlo470_filefuse` e a tabela `feedback` são inofensivos se o endpoint sumir.

**O que não foi testado:** `429` (exigiria 6 POSTs e sujaria a tabela), `413` (corpo > 8 KB)
e `405` ficaram por revisão de código; `php -l` não roda nesta máquina (PHP ausente).

## T-P12-002 — Release 0.2.2 (10/12)

O DEV autorizou atualizar a release e determinou que o **OpenCode** faça a execução,
inclusive o teste da janela — o gestor briefa e mede, não clica.

**Medido até agora:**

| Item | Resultado |
|---|---|
| Commit | `e15a73e` · `OPENCODE-P12` · 10 arquivos |
| Versão | `Cargo.toml` e `Cargo.lock` = `0.2.2` |
| Tag/push | `v0.2.2` local e no `origin` (`git ls-remote` mostra `refs/tags/v0.2.2` → `e15a73e`) |
| Zip | `releases/0.2.2/FileFuse-v0.2.2-windows-x64.zip`, 14.088.435 B, 5 arquivos |
| SHA256 do zip | `02eb10d5e8c2c3f5419086e1c684f5081591b6011fd8244c852b67879def2498` |
| `SHA256SUMS.txt` | 3 exes, minúsculos, como decidido |
| Teste de UI | `feedback_ui_tests::feedback_ui_envia_pela_janela ... ok` (roda `cargo test`) |
| Secret do Actions | **existe**: `FILEFUSE_SIGNING_KEY` (lido via API com o PAT do wincred, sem imprimir) |
| Workflow Release | **in_progress** no commit `e15a73e`; Release `v0.2.2` ainda não existe |
| CI (fmt+clippy+test) | **failure** no `cargo fmt --check` — dívida pré-existente em `src/compiler.rs` e `src/bin/filefuse-signer.rs`, não nos arquivos desta tarefa; já falhava em `4e1232d` |

**Detalhe do teste de UI:** está em `src/main.rs:3376` e usa
`i-slint-backend-testing = "=1.17.1"` + `id:` nos widgets, com `build.rs` emitindo debug
info só fora de release (release continua sem overhead). Rodou 2× sem instabilidade.

## T-P12-002b — Site (concluído em 10/12)

Commit `f8c241b` (`OPENCODE-P12`), só `FileFuse/index.html`. Medido no ar:

| Verificação | Resultado |
|---|---|
| `HEAD /baixar/FileFuse-v0.2.2-windows-x64.zip` | `200`, `Content-Length: 14088435` |
| SHA256 do zip baixado do site | `02eb10d5e8c2c3f5419086e1c684f5081591b6011fd8244c852b67879def2498` (= local) |
| `grep -c "0.2.1"` na página | 0 (uma leitura intermediária deu 1 por cache; a página salva tem 0) |
| `grep -c "0.2.2"` | 19 |
| `grep -c "02eb10d5"` | 1 |
| Home | `200` |

O zip da 0.2.1 continua em `/baixar/` para rollback.

## T-P12-002c — Versionar o catálogo de frases (concluído em 10/12)

O workflow `Release Windows` falhou no `cargo test`:
`couldn't read src\../planning/frases_bemvindo.json`. O arquivo (1.228.101 B, 3.096 frases)
nunca esteve no git; o DEV não respondeu ao formulário em 10 min, então apliquei o default
reversível e registrado: **versionar o arquivo** e mover só a tag `v0.2.2` para o novo
commit (o Release nunca foi publicado). Reverter = `git rm --cached` + `git tag -f` de volta.

- Commit `92ae59e` (`OPENCODE-P12`), só `planning/frases_bemvindo.json` (3.096 frases).
- `origin/main` = `92ae59e`; `origin refs/tags/v0.2.2^{}` = `92ae59e`; working tree limpo.
- Workflow `Release Windows` **in_progress** nesse commit; o `cargo test (locked)` já passou
  (o arquivo era o único bloqueio). O CI de fmt/clippy segue vermelho por dívida
  pré-existente (`src/compiler.rs`, `src/bin/filefuse-signer.rs`).
- Relatório do executor: o `git push` saiu com exit 1 por causa do
  `git-credential-manager.exe` (helper global inexecutável), **não** do transporte; o
  `ls-remote` confirma que main e tag chegaram. Dívida de ambiente, registrada.
- Blob no git = 1.187.819 B (LF); worktree = 1.228.101 B (CRLF); `core.autocrlf=true`.

**Release no GitHub — medido em 10/12 20:15**

| Item | Resultado |
|---|---|
| Release `v0.2.2` | publicado, `draft: false`, `prerelease: false`, 20:14:42Z |
| Assets | `filefuse.exe`, `filefuse-runner.exe`, `filefuse-updater.exe`, `SHA256SUMS.txt` + os 4 `.sig` (129 B cada) |
| Hashes dos binários baixados do Release | **batem** com o `SHA256SUMS.txt` do Release (3 de 3) |
| `Verify signatures` no workflow | **skipped** — o passo de verificação não roda (provável `if` com `secrets`, que não é permitido em `if`). Assinatura gerada, não verificada no CI; verificação criptográfica **não testada** por mim. |
| Run do workflow | `completed / cancelled` — o cancelamento foi só no `Post Cache cargo`; steps 5–9 e 11 (`Publish`) todos `success` |
| Binários do Release × zip do site | builds diferentes do mesmo commit `92ae59e` (hashes diferentes). Site entrega o zip local; o updater entrega os do Release. |

**Dívidas abertas no repo:** `cargo fmt --check` vermelho em `src/compiler.rs` e
`src/bin/filefuse-signer.rs` (CI falha desde `4e1232d`); `Verify signatures` skipped;
`credential.helper` global aponta para um `git-credential-manager.exe` inexecutável (faz o
push sair com exit 1 mesmo funcionando).

## T-P12-003 — Atualização automática: diagnóstico e correção (11/12)

**Diagnóstico (medido em 11/12):** o fluxo de update está correto — `start_check` no início
(24 h de intervalo, `update_state`) ou botão manual; consulta
`GET https://api.github.com/repos/NMarlon/FileFuse/releases/latest`; se achar versão maior,
abre "Atualização do FileFuse — Deseja atualizar?"; se falhar, mostra "Não foi possível
procurar atualizações agora." O defeito é a consulta: **repo privado devolve 404 sem
token** — medido `HTTP 404 {"message":"Not Found"}`. Sem token embutido (proibido), a
janela nunca abre. A release 0.2.2 não mudou isso.

**Decisão do DEV:** manter o código privado e publicar **só os executáveis** numa repo
pública; ele aceitou duas repos.

**Desenho:** repo pública `NMarlon/FileFuse-Releases` só com artefatos assinados; o app
consulta `releases/latest` dela. Código muda uma constante; o mais é workflow.

**Fase 1 — feita pelo gestor (conta/credencial, não código):**
- Repo pública `NMarlon/FileFuse-Releases` criada (com README; `private=false`, `main`).
- Secret `RELEASES_PAT` gravado na repo privada (token do Credential Manager, via `gh`,
  sem imprimir); `FILEFUSE_SIGNING_KEY` continua. Conferido por API: os dois secrets.
- O executor não recebe o token: não precisa.

**Fase 2 — brief T-P12-003a (OpenCode):** `REPOSITORY = "FileFuse-Releases"`; workflow
publica na repo pública (`repository`, `token: RELEASES_PAT`, `target_commitish: main`),
`env` do secret no job para o `Verify signatures` parar de ser `skipped`, gate
`if: startsWith(github.ref, 'refs/tags/v')`; bump **0.2.3**; teste `#[ignore]`
`update_publico_encontra_versao_nova`; zip `releases/0.2.3/`; tag `v0.2.3`.

**Fases 3 e 4:** verificação pelo gestor (`/releases/latest` sem token → 200, teste real) e
site para 0.2.3.

**Resultado medido em 11/12 14:35 (run `48796765636`, commit `9b2809f`):**

| Verificação | Resultado |
|---|---|
| Workflow `Release Windows` | **success** (com `timeout-minutes: 60`) |
| `GET /repos/NMarlon/FileFuse-Releases/releases/latest` **sem token** | `200`, tag `v0.2.3`, 8 assets |
| Teste `update_publico_encontra_versao_nova` (`--ignored`) | **ok** — o cliente vê a `v0.2.3` e os assets |
| `Verify signatures` no CI | **success** (deixou de ser `skipped`) |
| Download anônimo de `filefuse.exe` | `200`, 22.654.464 B; SHA256 `e595829b…afca1` = o do `SHA256SUMS.txt` |
| `filefuse.exe.sig` anônimo | `200`, 129 B |

**Site (T-P12-003b) — medido em 11/12 14:50:** commit `472b262` (só `FileFuse/index.html`,
8+/8−); página com `0.2.2` = 0, `0.2.3` = 7, hash `40bc11f0` = 1 e hash antigo = 0;
zip `/baixar/FileFuse-v0.2.3-windows-x64.zip` → `200`, `Content-Length 14088036`, SHA256
`40bc11f0…4222` idêntico ao local; home `200`; zip 0.2.2 preservado para rollback.
O deploy leva o site inteiro, mas o `git status` do repo só tem `??` em `briefs/` e
`Planejamento/`, ambos em `EXCLUDED_DIRS` do `deploy.py`.

**Primeiro disparo da v0.2.3 — falhou por timeout (11/12):** o run `48790641831` (commit
`3c1da96`) cancelou o `Build release` aos 30 min; `Publish` ficou `skipped` e o release
público não existe. A 0.2.2 tinha levado 29 min no runner. Correção T-P12-003c: subir o
`timeout-minutes` do job para 60 (uma linha) e mover só a tag `v0.2.3` para o commit novo.

**Limites conhecidos:** a tag na repo pública aponta para o commit do README, não para o
build; e o 0.2.2 instalado nunca verá a 0.2.3 (aponta para a repo privada) — a transição
exige uma instalação manual.

## T-P12-001c — por que "não acontece nada" (reproduzido em 10/12)

O DEV relatou que, mesmo com o binário novo, o clique em "Enviar feedback" não faz nada.
Reproduzi com o binário `aa53caa` e clique real de mouse (SendInput), não UIA:

1. Preenchi Título e Descrição na view, o botão ficou azul (habilitado).
2. Clique real no botão → **tela idêntica**, banco parado em 2 linhas.
3. Clique em "Fechar" → volta à main e a barra mostra:
   **"Status: informe um título para o feedback."**

**Causa raiz:** na instanciação do `FeedbackView` (`ui/appwindow.slint:1805-1818`) as 7
propriedades usam binding unidirecional (`feedback-title: root.feedback-title;`). O
`LineEdit` grava na propriedade da view; o `AppWindow` — e portanto o Rust — nunca recebe.
O handler lê `get_feedback_title()` vazio, o `submit` falha na validação **antes de
qualquer HTTP** e nada é enviado.
**Segundo defeito:** a mensagem de erro vai para `app.set_status_message(...)` (barra da
tela principal, `appwindow.slint:1044`), mas a view mostra `feedback-status-message`, que
nenhum código alimenta (`grep set_feedback_status_message` = 0).

Correção T-P12-001c entregue no commit `8407d01` (`OPENCODE-P12`): 5 bindings `<=>` em
`ui/appwindow.slint` e 3 chamadas para `feedback-status-message` em `src/main.rs`.

**Medido depois do fix, com clique real de mouse no binário novo:**
- `cargo test`: 67 passaram, 1 ignorado (o teste real), + 39 + 2 + 2 nos demais alvos.
- preencher Título e Descrição → botão habilita → clique em "Enviar feedback" →
  a view volta para a main com **"Status: Feedback enviado. Obrigado por ajudar o
  FileFuse!"** e o banco foi de **3 para 4 linhas**.
- O `FeedbackWindow` legado (`appwindow.slint:3105`, handlers em `main.rs`) continua no
  repo sem uso — dívida registrada, fora do escopo.

## Execução — T-P12-001b (app), concluída em 10/12

| Item | Resultado medido |
|---|---|
| Commit | `aa53caa` · `OPENCODE-P12 <p12@2gestor.local>` · 23 arquivos, +183/−225 |
| `cargo test` | 39 passed, 0 failed (bin principal) + 2 e 2 (signer/updater) |
| `grep telegram` em `src/` e `ui/` | 0 |
| `grep error_telegram` em `locales/` | 0 |
| Binário | `target/release/filefuse.exe`, 22.637.056 B, 12:48 |
| Banco após o teste real | `GET` com token → `{"ok":true,"linhas":2}` |
| UI | **não exercitada**: exige clique na janela; pendente |

O executor errou o mapeamento na primeira tentativa (categorias em inglês → `400`), corrigiu
e o teste real passou. O detalhe técnico do erro vai ao `troubleshooting`; a tela mostra
`feedback::user_message()` — `error_send` para rede/400/413/5xx e `error_send_rate` para `429`.

## Riscos novos (10/12)

- **Toolchain instalado na máquina.** O executor instalou Rustup (11:13), Windows SDK
  10.0.18362 e 10.0.26100 e VS Build Tools 2022 para compilar. `C:\Users\Marlon\.cargo\bin`
  já está no PATH do usuário. Nada foi desinstalado.
- **`planning/frases_bemvindo.json` fora do git.** `src/phrase_engine.rs:9` usa
  `include_str!("../planning/frases_bemvindo.json")`; o arquivo (1,2 MB) **nunca esteve**
  no git e agora está só na máquina, protegido por `.git/info/exclude`. Checkout limpo
  **não compila**. O executor o restaurou a partir do binário 0.2.1 (3.096 frases) para
  conseguir compilar. Decisão necessária: versionar o arquivo ou gerá-lo no build.
- A linha `[TESTE P12] app` fica na tabela junto com a `[TESTE P12]` do gestor.

## Plano da T-P12-001b (app) — em execução

1. `src/feedback.rs` reescrito: sai o Telegram inteiro; entra POST para o endpoint, com
   `submit_at()` para teste local e `#[ignore] envio_real_ao_endpoint` para o teste real.
2. `src/main.rs` + `ui/appwindow.slint`: `feedback.error_send` na falha e status em
   `Theme.error`, não em verde.
3. `locales/*.yml` (18): saem as 5 `error_telegram*`, entram `feedback.error_send` e
   `feedback.error_send_rate`.
4. `DOCS/01-NOTAS-CERTIFICACAO.md` atualizado; `telegram_config.example.json` removido.
5. **Aceite:** `cargo test` verde; teste real → `Ok`; `grep telegram` em `src/` e `ui/` = 0;
   `cargo build --release`; commit `OPENCODE-P12`.
6. **Fora de escopo:** publicar release, mudar a Store, mexer na telemetria.

## Riscos

- **Spam na tabela:** o endpoint não tem token; o limite de 5/hora por hash de IP é a única
  barreira. Aceitável para o volume do app; se crescer, captcha ou fila no servidor.
- **Sem fila offline:** feedback perdido se a rede cair. Registrado como próximo passo,
  não entra nesta tarefa.
- **A build instalada em casa é a 0.2.1 (24/09).** Qualquer teste do executável novo exige
  `cargo build --release`; o binário sai do `target/`, não do zip.

## Perguntas abertas

- Publicar release nova (0.3.0) e atualizar o site: decidir depois do aceite, é ato do DEV.
- Apagar a linha `[TESTE P12]` da tabela depois do aceite (phpMyAdmin) — ação do DEV ou
  ficar como registro de teste.
