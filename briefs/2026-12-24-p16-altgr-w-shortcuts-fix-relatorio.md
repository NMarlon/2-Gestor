# IF-20261224-006 — AltGr+W (issue #37, v0.4.3-beta.2) no fork e testado (relato)

## RESULTADO

CONCLUÍDO. Merge limpo do upstream `v0.4.3-beta.2` no `master` de `C:\MarlonScripts\MacroHard-Todo`: commit `7d25f1f1bca003e26dbbce967ebe62ac25fd5842` de `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>` com trailer `Ordem: IF-20261224-006` (pais `05eb650…` e `3a90cc98…`), 26 arquivos do upstream (553 inserções, 55 remoções; `shortcuts.rs` novo com 216 linhas), versões `0.4.3-beta.2` nos 7 manifests + `Cargo.lock`; push `origin master` `05eb650..7d25f1f` ok (`HEAD` = `origin/master`), `git status --short` vazio. Preservado: `git diff 05eb650..HEAD -- local/ docs/GESTOR.md` vazio; `git diff 3a90cc98..HEAD --stat` só `docs/GESTOR.md` + `local/**`; 12 commits locais intactos; `package-lock.json` segue `0.4.2` (não editado). Testes: `npm ci` exit 0; `npm test` 67 arquivos / 591 testes passed exit 0 (tentativa 1 teve 1 flake de timeout de 5000 ms em `tests/mobile-text-input.test.ts`, teste pré-existente); `shortcut-recording.test.ts` isolado 3/3; `verify.mjs --skip-mobile` passou release consistency, tsc, vitest 591/591, build do frontend e build do agent-bridge e parou no `cargo fmt --check` exit 1 (77 diffs em 9 arquivos Rust, 7 intocados pelo merge — diferença do rustfmt 1.11.0-stable; nada reformatado); `cargo check` exit 0; `cargo test --lib shortcuts` 3/3; `cargo test --lib` completo (gestor) 30/30. Fix provado: `git grep -n "KeyW" -- apps/desktop/src-tauri/src/` = 0; `lib.rs:1302` `shortcuts::init(app.handle())`; `shortcuts.rs` `Bindings` default vazio (`register` sai com `key` vazia); `docs/shortcuts.md:7` "Global shortcuts are off by default". Caderno commitado em `f369779` (GESTOR-P16) e enviado (`7d25f1f..f369779`).

## status

CONCLUIDO — v0.4.3-beta.2 no master com push, diffs preservados e testes verdes; `verify.mjs` só parou no `cargo fmt --check` (versão do rustfmt).

## arquivos_alterados

- `C:\MarlonScripts\MacroHard-Todo`: merge `7d25f1f` (26 arquivos do upstream); caderno `f369779` (`docs/GESTOR.md`); push `05eb650..7d25f1f` e `7d25f1f..f369779` em `origin/master`.
- `C:\MarlonScripts\2-Gestor`: brief `briefs/2026-12-24-p16-altgr-w-shortcuts-fix.md` (sha256 `9ad82d04…`), este relato, `DOCS/04-TAREFAS.md` (T-P16-004).
- Evidência (fora de repo): `...\profiles\macrohard-p16\cache\scratch\p16-ev-altgr-20261224\` (`git-*.txt`, `npm-ci.txt`, `npm-test-attempt1.txt`, `npm-test.txt`, `vitest-shortcut.txt`, `verify.txt`, `cargo-check.txt`, `cargo-shortcut-test.txt`, `gestor-npm-test.txt`, `gestor-cargo-fmt-check.txt`, `gestor-cargo-test-lib.txt`).
- Não tocado: `upstream`/`fork` (só leitura), `package-lock.json`, `local/**`, app instalado no PC (0.4.2), `todo-data.json`, HostGator, credenciais, autostart; sem instalador/portátil gerado.

## comandos_executados

- GESTOR-P16: `python scripts/despachante.py brief --order IF-20261224-006 --arquivo ... --ator gestor` (exit 0, seq 328, 07:13:46Z); `oc-brief.ps1 -Detach` (log `logs\oc-20261224-p16-altgr-w-shortcuts-fix.log`; tentativa 1 `subq-savant-1.4-free` indisponível; tentativa 2 `opencode/deepseek-v4.1-flash-free` exit 124 — timeout de 2397 s encerrou a árvore do `opencode-cli` às 07:54Z); commits e push (workaround E-076: `git -c credential.helper= -c credential.helper=manager push`).
- OpenCode: `git fetch upstream --tags`; `git merge --no-ff upstream/master`; `git push origin master`; `npm ci`; `npm test` (2x); `npx vitest run apps/desktop/tests/shortcut-recording.test.ts`; `node scripts/verify.mjs --skip-mobile`; `cargo check`; `cargo test --lib shortcuts`.
- GESTOR-P16 (medição): `git log/rev-parse/show/diff/grep`, leitura de `lib.rs`/`shortcuts.rs`/`docs/shortcuts.md`/versões, `cargo test --lib`, `despachante.py relato`.

## evidencia

- Merge `7d25f1f1bca003e26dbbce967ebe62ac25fd5842` | `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>` | `merge(upstream): v0.4.3-beta.2 — global shortcuts opt-in + AltGr+W fix (#37) no fork` | `Ordem: IF-20261224-006`; pais `05eb65033c3545a939a16d7a2afcc97fdba24318` / `3a90cc98a21e0190bc737c931878bbca5aa20fdd`; `git show --stat HEAD` = 26 arquivos, 553 inserções, 55 remoções; `git status --short` vazio; `origin/master` = `HEAD`.
- `git diff 05eb650..HEAD -- local/ docs/GESTOR.md` = 0 linhas; `git diff 3a90cc98..HEAD --stat` = 22 arquivos, 5361 inserções (`docs/GESTOR.md` + `local/**`); `git diff 05eb650..HEAD --name-only -- apps/desktop/src-tauri/src/` = só `lib.rs`, `shortcuts.rs`, `storage.rs`.
- Versões `0.4.3-beta.2` em `package.json`, `apps/desktop`, `apps/agent-bridge`, `packages/core`, `apps/mobile`, `apps/desktop/src-tauri/Cargo.toml`, `tauri.conf.json` + `Cargo.lock`; `check-release` OK (9 manifests + CHANGELOG, prerelease=true).
- `npm-test.txt`: `Test Files 67 passed (67)`, `Tests 591 passed (591)`, `npm_test_exit=0`; `shortcut-recording.test.ts (3 tests)` ok; `vitest-shortcut.txt`: `3 passed (3)`, exit 0; `verify.txt`: `verify_exit=1` em `FAILED: Rust format check (exit code 1)`, 77 `Diff in` em 9 arquivos; `cargo-check.txt`: `cargo_check_exit=0` (13m10s); `cargo-shortcut-test.txt`: `3 passed; 0 failed; 27 filtered out`, exit 0; `gestor-cargo-test-lib.txt`: `30 passed; 0 failed`, exit 0.
- Fix: `git grep -n "KeyW" -- apps/desktop/src-tauri/src/` = 0; `lib.rs:1302`; `shortcuts.rs:6-10` `#[derive(Clone, Default, …)] pub struct Bindings { quick: String, widget: String }`; `shortcuts.rs:43-46` `if key.is_empty() { return Ok(()); }`; `docs/shortcuts.md:7`.
- Commits do gestor: `MacroHard-Todo` `f369779de41df9adfe17bb88741b00ab2b5728c0` (GESTOR-P16, push `7d25f1f..f369779` ok).

## nao_testado

- App GUI/instalado: nada do app 0.4.2 do PC foi atualizado ou aberto; sem clique na tela Settings → General → Global Shortcuts; sem instalador/portátil.
- `verify.mjs --skip-mobile` não fechou verde (parou no `cargo fmt --check`); `cargo check` e `cargo test --lib` rodados à parte.
- `apps/mobile` (Expo) typecheck fora (`--skip-mobile`); `npm audit` (8 vulnerabilidades) e postinstall `esbuild` bloqueado pelo npm não tratados (fora do escopo).

## riscos

- `cargo fmt --check` reprova com o rustfmt instalado (1.11.0-stable): 77 diffs em 9 arquivos, 7 não tocados pelo merge; é pré-existente ao merge e vale para qualquer clone até o upstream reformatar ou o rustfmt alinhar; nada foi reformatado.
- Timeout do `oc-brief` (2397 s) atingido no primeiro build Rust (check 13m10s + test 11m16s): a sessão OpenCode morreu antes do relatório final.
- `npm test` tentativa 1 com 1 flake de 5000 ms em `tests/mobile-text-input.test.ts`; `package-lock.json` segue `0.4.2` (`npm install` pode reescrevê-lo); app deste PC continua 0.4.2 (sem a correção AltGr+W) — a ordem era trazer/testar no fork, não instalar.

## proximo_passo

- Veredito do fiscal e fechamento pelo MegaMan. Decisão do DEV: instalar/gerar portátil com 0.4.3-beta.2 (não pedido), issue/PR upstream sobre `cargo fmt --check` com rustfmt 1.11.0-stable e `package-lock.json` 0.4.2, envio das docs (`local/docs/FEATURE-*`) aos autores; ordem futura de build Rust com timeout maior no `oc-brief`.

## Onde está registrado

- Caderno: `C:\MarlonScripts\MacroHard-Todo\docs\GESTOR.md` (seção "Ordem IF-20261224-006" + Estado), commit `f369779`, push `7d25f1f..f369779` (`NMarlon/MacroHard-Todo`, `master`).
- `C:\MarlonScripts\2-Gestor`: brief (sha256 `9ad82d04…`, evento `brief` seq 328), este relato (evento `relato`), `DOCS/04-TAREFAS.md` (T-P16-004); ordem seq 288 no JSONL `2.3 - Fiscal`.
- Evidência: `...\profiles\macrohard-p16\cache\scratch\p16-ev-altgr-20261224\`; log `2-Gestor\logs\oc-20261224-p16-altgr-w-shortcuts-fix.log`.

## Delegacao

- Delegado ao OpenCode (`oc-brief.ps1 -Detach`, exit 124): merge, push, testes e evidências; o wrapper encerrou a sessão no timeout antes do relatório final. Não delegado (GESTOR-P16): brief/registro, medição independente, `cargo test --lib` completo, caderno, commits/push, relato.

Ordem: IF-20261224-006
