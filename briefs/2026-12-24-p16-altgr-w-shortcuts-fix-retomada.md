# Brief · IF-20261224-006 · retomada após timeout do wrapper (AltGr+W / v0.4.3-beta.2 no fork)

**order_id:** `IF-20261224-006`
**Projeto:** P-16 · **Origem:** DEV via MegaMan (decisão NMarlon 2026-12-23 11:58)
**Brief anterior (mesma ordem):** `briefs/2026-12-24-p16-altgr-w-shortcuts-fix.md` (sha256 `9ad82d04…`, evento seq 328) — leia-o para o escopo completo. **Este brief só fecha o que faltou após o timeout.**
**Repos do despacho:** `C:\MarlonScripts\MacroHard-Todo` (origin = https://github.com/NMarlon/MacroHard-Todo.git; `upstream`/`fork` nunca recebem push)
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; trailer `Ordem: IF-20261224-006`.

## Contexto já verificado (não re-investigue)

- A execução anterior (04:14–04:54Z) foi **morta pelo timeout do wrapper em 2400 s (exit 124)** enquanto o `cargo test` ainda compilava; o que ela já fez está medido e permanece:
  1. `git fetch upstream --tags` → `upstream/master` = `3a90cc98…` = `v0.4.3-beta.2`.
  2. Merge `--no-ff` de `upstream/master` em `master` = commit `7d25f1f1bca003e26dbbce967ebe62ac25fd5842` (pai 1 `05eb650…`, pai 2 `3a90cc98…`, autor `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261224-006`, 26 arquivos, 0 conflito) e **push ok** (`05eb650..7d25f1f`); `origin/master` = `HEAD`.
  3. `npm ci` exit 0 (306 pacotes, 7m; postinstall do esbuild bloqueado pela policy, vitest funciona).
  4. `npm test` 1ª tentativa: 1 falha por timeout de 5 s em `tests/mobile-text-input.test.ts` (disco frio); 2ª tentativa (04:24–04:25Z): **67 arquivos / 591 testes passaram**, exit 0. `npx vitest run apps/desktop/tests/shortcut-recording.test.ts` → **3/3 PASS**.
  5. `node scripts/verify.mjs --skip-mobile`: passou release consistency (v0.4.3-beta.2), tsc core/desktop/agent-bridge, vitest (67/67), build frontend, build agent-bridge; **parou em `cargo fmt --check` (exit 1)**: 77 diffs em 9 arquivos Rust — 7 deles (`crypto.rs`, `graph.rs`, `logging.rs`, `secret.rs`, `sync.rs`, `updater.rs`, `widget_frame.rs`) que o merge nem tocou → é diferença do `rustfmt 1.11.0-stable` desta máquina contra o código do upstream; **não reformatar** (o diff do merge tem de ser exatamente o do upstream).
  6. `cargo check --manifest-path apps/desktop/src-tauri/Cargo.toml` → exit 0 (13m10s).
  7. `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --lib shortcuts` → **3 passed** (`shortcuts::tests::conflict_does_not_release_or_save`, `save_failure_restores_old_binding_and_disable_releases_it`, `shortcuts_are_opt_in_and_require_a_non_shift_modifier`), exit 0 (`cargo-shortcut-test.txt`).
  8. `cargo test --manifest-path apps/desktop/src-tauri/Cargo.toml --lib` completo → **30 passed, 0 failed**, exit 0 (`cargo-test-lib.txt`).
- Pasta de evidência já com: `git-antes.txt`, `git-fetch.txt`, `git-merge.txt`, `git-push.txt`, `git-depois.txt`, `npm-ci.txt`, `npm-test.txt`, `npm-test-attempt1.txt`, `vitest-shortcut.txt`, `verify.txt`, `cargo-check.txt`, `cargo-shortcut-test.txt`, `cargo-test-lib.txt` em `C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\cache\scratch\p16-ev-altgr-20261224\`.
- O `master` local está limpo (`git status --short` vazio) em `7d25f1f`; `target/` já compilado (rerun incremental de `cargo test --lib shortcuts` = ~6 s).

## Escopo único (só o que falta; NÃO refazer merge nem testes pesados)

1. **Não altere nenhum arquivo do repo** (nem código, nem formatação, nem `package-lock.json`). Não faça novo commit, merge, push ou `git add`.
2. Grave `estatico.txt` na pasta de evidência com a saída de (rodar da raiz do repo):
   - `git grep -n "KeyW" -- apps/desktop/src-tauri/src/` → esperado **0 linhas** (exit 1);
   - `git grep -n "shortcuts::init" -- apps/desktop/src-tauri/src/lib.rs` → mostra a chamada (~linha 1302);
   - `sed -n '1,30p' apps/desktop/src-tauri/src/shortcuts.rs` e `git grep -n "fn register" -A6 -- apps/desktop/src-tauri/src/shortcuts.rs` (mostrar `Bindings` com `quick`/`widget` `Default` vazio e que `register` só age com `key` não vazia);
   - `git grep -n "Ctrl+Alt+W" -- apps/desktop/src-tauri/src/` → só o teste de `shortcuts.rs` (não há registro fixo de atalho no startup);
   - `git grep -n "Global shortcuts are off by default" -- docs/shortcuts.md` e `git grep -n -i "global shortcuts" -- apps/desktop/src/components/settings/SettingsPage.tsx | head -5`;
   - `git log -1 --format='%H %an <%ae> | %s | %b'`; `git status --short`; `git rev-parse HEAD origin/master`.
3. Grave `fechamento.txt` na pasta de evidência: resumo passou/falhou por etapa (com exit codes) e a nota do `cargo fmt --check` (77 diffs / 9 arquivos / 7 intocados pelo merge / rustfmt 1.11.0-stable).
4. Retorne o relatório final no contrato abaixo (é o que fecha o contrato do brief original).

## Proibido

- Editar qualquer arquivo versionado do repo; reformatar Rust (`cargo fmt`); novo commit/merge/push; `git add -A`/`.`; mexer em `package-lock.json`, `local/**`, `docs/GESTOR.md`, `2-Gestor/**`, `2.3 - Fiscal/**`; tocar no app instalado/dados do DEV/HostGator/credenciais/autostart/Tailscale; instalar/rebuildar artefatos; imprimir segredo.
- Reexecutar `verify.mjs` inteiro (já se sabe que para no `cargo fmt --check`) nem refazer `npm ci`.

## Critério de aceite (verificável)

1. `estatico.txt` e `fechamento.txt` existem na pasta de evidência e contêm as saídas pedidas (números medidos).
2. `git status --short` vazio; `git rev-parse HEAD` = `git rev-parse origin/master` = `7d25f1f1bca003e26dbbce967ebe62ac25fd5842`; `git log -1` ainda o mesmo merge commit `7d25f1f` (0 commits novos).
3. Relatório final no contrato de retorno.

## Contrato de retorno

`RESULTADO`, `status` (CONCLUIDO | PARCIAL | BLOQUEADO + frase), `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`.

Ordem: IF-20261224-006
