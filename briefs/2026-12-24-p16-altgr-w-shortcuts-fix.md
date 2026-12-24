# Brief · IF-20261224-006 · P-16: trazer a correção AltGr+W (issue #37, v0.4.3-beta.2) para o fork e testar

**order_id:** `IF-20261224-006`
**Projeto:** P-16 · **Origem:** DEV via MegaMan (decisão NMarlon 2026-12-23 11:58; fila aprovada, posição 28)
**Repos do despacho:** `C:\MarlonScripts\MacroHard-Todo` (com remoto `origin` = https://github.com/NMarlon/MacroHard-Todo.git; `upstream` e `fork` são só leitura — **nunca** push neles)
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; todo commit desta ordem leva, em linha própria, o trailer `Ordem: IF-20261224-006`.

## Contexto já verificado (não re-investigue)

- **Problema (issue #37 do `lei-ctyh/MacroHardTodo`, aberta por NMarlon em 2026-12-23T04:28:59Z, label `bug`, state `open`):** no Windows o `AltGr` chega como `Ctrl+Alt`; em teclado ABNT2 `AltGr+W` digita `?`. O app registrava globalmente `Ctrl+Alt+W` (desktop widget) e `Ctrl+Alt+T` (quick add) sem opção de desativar, então interceptava o `?` em todo o Windows. Comentário do mantenedor `lei-ctyh` em 2026-12-23T08:18:47Z: corrigido em beta (atalhos globais desligados por padrão; tela Settings → General → Global Shortcuts para gravar/limpar; aviso/confirmação para combos `Ctrl+Alt`).
- **Correção oficial lançada:** release `v0.4.3-beta.2` (prerelease, publicada 2026-12-23T08:00:43Z) = tag `3a90cc98a21e0190bc737c931878bbca5aa20fdd` = `upstream/master` medido por `git ls-remote upstream` hoje. Tags upstream: `v0.4.3-beta.1` = `41def4904e895c91e08b4a7749e43c0aa2a9a0ef`, `v0.4.3-beta.2` = `3a90cc98…`. O repo local só tem tags até `v0.4.2`.
- **Commits upstream desde `e8bb3c4` (= base do fork, ancestral do `master` local):** 4 commits (`72eaded5` fix(desktop): keep completed sections visible and make global shortcuts opt-in (#36,#37); `41def490` v0.4.3-beta.1; `079e20c2` feat(desktop): record custom global shortcuts and confirm AltGr conflicts (#37); `3a90cc98` v0.4.3-beta.2); 26 arquivos (apps/desktop/src-tauri/src/{lib.rs,shortcuts.rs,storage.rs}, tauri.conf.json, Cargo.toml/Cargo.lock, SettingsPage.tsx, shortcutRecording.ts, MainPane.tsx, App.tsx, adapter/api.ts, styles.css, testes novos `apps/desktop/tests/shortcut-recording.test.ts` (3 it) e `task-empty-state.test.ts`, i18n en/zh-CN, docs/shortcuts.md e .zh-CN.md, `package.json` de root e de cada workspace, `apps/mobile/app.config.ts`, CHANGELOG.md).
- **O que o diff faz (lido no patch oficial):** `lib.rs` deixa de registrar `Ctrl+Alt+T`/`Ctrl+Alt+W` fixos no startup e passa a chamar `shortcuts::init(app)`; `shortcuts.rs` (novo, 216 linhas) lê `shortcuts.json` em `app_data_dir` (padrão `Bindings{quick:"",widget:""}` = **opt-in**: nada é registrado, logo `AltGr+W` não é mais interceptado); expõe comandos `get_shortcuts`/`set_shortcut` com detecção de conflito/duplicata e `parse()` que exige modificador não-shift; tem 3 testes Rust (`shortcuts::tests::shortcuts_are_opt_in_and_require_a_non_shift_modifier`, `conflict_does_not_release_or_save`, `save_failure_restores_old_binding_and_disable_releases_it`). `shortcutRecording.ts` (novo) tem 3 testes vitest (inclui `AltGr` → `Ctrl+Alt+W` → decisão `confirm`).
- **Estado local medido (2026-12-24 ~07:10Z):** `master` = `05eb650` (`git status --short` vazio), base `e8bb3c4` + 12 commits locais P-16; os commits locais tocam **só** `docs/GESTOR.md` e `local/**` (22 arquivos) — **zero sobreposição** com os 26 arquivos upstream. Remotes: `origin` (NMarlon/MacroHard-Todo, push ok), `upstream` (lei-ctyh/MacroHardTodo, pushurl `no_push`, fetch spec `+refs/heads/*:refs/remotes/upstream/*`), `fork` (NMarlon/MacroHardTodo, pushurl `no_push`). Sem remote-tracking `upstream/*` local ainda (precisa `git fetch upstream`). Sem hooks em `.git/hooks`.
- **Lock/versões:** `package-lock.json` (local e no tag upstream) continua `0.4.2` — o release upstream não o atualizou; os `package.json`/Cargo/tauri vão a `0.4.3-beta.2` no merge. `node_modules` ainda não existe no repo.
- **Ambiente:** Windows 11; Node v26.12.1, npm 12.2.2; `cargo`/`rustc` 1.100.1 (`stable-x86_64-pc-windows-msvc`); VS 2022 BuildTools instalado (`C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools`). `apps/mobile` sem dependências (Expo) — typecheck mobile fica fora. O repo foi clonado com `core.ignorecase=true`; o checkout está limpo.
- **Fora do escopo:** app instalado no PC (`%LOCALAPPDATA%\Programs\MacroHard-Todo-Local`, 0.4.2, PID 37292 e seu sync com o HostGator), dados do DEV, servidor local, autostart, release/publicação.

## Escopo único

Trazer a correção do issue #37 (v0.4.3-beta.2) para o `master` de `C:\MarlonScripts\MacroHard-Todo` por **merge do upstream** (sem reescrever histórico) e **testar de verdade** o resultado. Só isto.

### 1. Merge upstream → master (um commit de merge, sem conflito)

1. Antes de tocar: registre `git rev-parse HEAD` (esperado `05eb650…`), `git status --short` (vazio), `git remote -v`.
2. `git fetch upstream` (só leitura; opcional `git fetch upstream --tags` para trazer `v0.4.3-beta.1/.2`) e confira `git rev-parse upstream/master` = `3a90cc98a21e0190bc737c931878bbca5aa20fdd` (se o upstream mudou desde hoje 07:10Z, **não** faça o merge automático desse outro commit: pare e reporte o SHA medido).
3. `git -c user.name="OPENCODE-WORKSPACE" -c user.email="opencode-workspace@2gestor.local" merge --no-ff upstream/master -m "merge(upstream): v0.4.3-beta.2 — global shortcuts opt-in + AltGr+W fix (#37) no fork" -m "Ordem: IF-20261224-006"`.
   - Esperado: merge limpo (sem conflitos), 1 commit de merge com pai 1 `05eb650` e pai 2 `3a90cc98`.
   - **Se conflitar: PARE** e reporte a lista de arquivos/hunks em conflito e o estado (`git status --short`). Proibido resolver por sua conta, fazer rebase/reset/abort e re-tentar de outro jeito.
4. Confira o resultado: `git show --stat --oneline HEAD` (26 arquivos do upstream), `git log --oneline --graph -6`, `git diff HEAD^1..HEAD --name-only` (= 26 arquivos), `git diff 05eb650..HEAD -- local/ docs/GESTOR.md` (**vazio**), `git log --oneline 3a90cc98..HEAD` (os 12 commits locais antigos continuam lá), `git diff 3a90cc98..HEAD --stat` (= só `docs/GESTOR.md` e `local/**`). Versões: `package.json`, `apps/desktop/package.json`, `apps/agent-bridge/package.json`, `packages/core/package.json`, `apps/mobile/package.json`, `apps/desktop/src-tauri/Cargo.toml`, `apps/desktop/src-tauri/tauri.conf.json` = `0.4.3-beta.2`.
5. Push: `git push origin master` (só `origin`; `--force` proibido). Se falhar, cole o erro no relato (não force).

### 2. Testar (rodar de verdade da raiz `C:\MarlonScripts\MacroHard-Todo` e colar saída)

1. `npm ci` (root + workspaces core/desktop/agent-bridge). Se recusar por causa do `package-lock.json` `0.4.2`, **não edite o lock**: cole a mensagem exata e siga com `npm install --no-package-lock` se isso destravar (registre qual usou).
2. `npm test` → esperado exit 0; confirmar na saída os testes novos: `apps/desktop/tests/shortcut-recording.test.ts` (3 testes) e `task-empty-state.test.ts`. Rode também isolado: `npx vitest run apps/desktop/tests/shortcut-recording.test.ts` → 3 passed.
3. `node scripts/verify.mjs --skip-mobile` (gate do repo: check-release, tsc core/desktop/agent-bridge, vitest, build frontend, build agent-bridge, cargo fmt --check se houver rustfmt, `cargo check`, `cargo test --lib` do Tauri). A primeira compilação Rust baixa crates e demora vários minutos — espere (não mate por 600 s; use timeout proporcional/background se precisar). Se alguma etapa falhar por ambiente (ex.: rustfmt ausente, sem rede para crates), colete a mensagem exata, rode o restante possível e diga o que falhou.
4. Prova específica do fix: `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --lib shortcuts` → os 3 `shortcuts::tests::*` PASS; `git grep -n "KeyW" -- apps/desktop/src-tauri/src/` → **0** ocorrências de registro fixo de `Ctrl+Alt+W`; citar as linhas de `lib.rs` (`shortcuts::init(app)`) e `shortcuts.rs` (`Bindings::default()` vazio + `register` só com `key` não vazia); `docs/shortcuts.md` com "Global shortcuts are off by default".
5. Evidência: grave a saída textual (stdout+stderr+exit code) de cada comando em `C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\cache\scratch\p16-ev-altgr-20261224\` (`git-antes.txt`, `git-merge.txt`, `git-depois.txt`, `npm-test.txt`, `vitest-shortcut.txt`, `verify.txt`, `cargo-shortcut-test.txt`) — sem segredo algum.

## Proibido

- `rebase`, `reset --hard`, `--amend`, `push --force`, `git add -A`/`git add .`/`commit -a`; push em `upstream`/`fork`; publicar/release/tag no GitHub; editar `package-lock.json`.
- Tocar em `local/**` ou `docs/GESTOR.md` (o caderno, o brief, o relato e `04-TAREFAS.md` são do GESTOR-P16), nem em `2-Gestor/**`, `2.1 - Industries Flow/**`, `2.3 - Fiscal/**`.
- Editar/"consertar" código ou teste que veio do upstream: o diff após o merge tem de ser exatamente o do upstream. Se algo quebrar por causa do código: PARE e reporte.
- Instalar, abrir, fechar ou reiniciar o app do DEV (`%LOCALAPPDATA%\Programs\MacroHard-Todo-Local\macrohard-todo.exe`), tocar em `todo-data.json`, HostGator, credenciais, Startup/Run, Tailscale ou qualquer outro projeto. Não rodar o exe compilado contra os dados do DEV.
- Gerar instalador/portável (`dist/`, `local/windows/*.ps1`) ou mexer no serviço local. Não imprimir segredo (.env, senha, token).

## Critério de aceite (verificável)

1. `git log -1 --format='%H | %an <%ae> | %s | %b'` = merge commit de `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261224-006`; `git rev-parse HEAD^1` = `05eb650…`; `git rev-parse HEAD^2` = `3a90cc98…`; `git status --short` vazio; `git rev-parse origin/master` = `git rev-parse HEAD`.
2. `git diff 05eb650..HEAD -- local/ docs/GESTOR.md` vazio; `git diff 3a90cc98..HEAD --stat` = só `docs/GESTOR.md` + `local/**`; `git show --stat HEAD` = os 26 arquivos upstream; versões `0.4.3-beta.2` em `package.json`, `apps/*/package.json`, `packages/core/package.json`, `apps/desktop/src-tauri/Cargo.toml`, `tauri.conf.json`.
3. `npm test` exit 0 (colar resumo), `shortcut-recording.test.ts` 3/3 PASS.
4. `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --lib shortcuts` exit 0 com 3 `shortcuts::tests::*` PASS.
5. `node scripts/verify.mjs --skip-mobile`: saída colada etapa por etapa (passou/falhou, exit code); falha de ambiente com mensagem exata e motivo.
6. Evidência gravada em `...\scratch\p16-ev-altgr-20261224\`; 0 segredo.

## Contrato de retorno

Responder no fim com: `RESULTADO`, `status` (CONCLUIDO | PARCIAL | BLOQUEADO + frase), `arquivos_alterados` (por repo, com hash do commit de merge e do push), `comandos_executados`, `evidencia` (caminhos e números medidos), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, o que foi delegado e o que não foi.

Ordem: IF-20261224-006
