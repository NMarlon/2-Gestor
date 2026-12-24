# IF-20261224-010 — claim atômico no cron-disparar (correção E-075) (relato)

## RESULTADO

CONCLUÍDO. Contenção do loop E-075 em 06:01:34 (despacho da IF-20261224-006 → `em_execucao`, cron passou a pular); IF-20261224-006 fechada às 06:04:39 sem reexecutar nada (veredito seq 334 `sem_achado`, pausa=false; fila_livre seq 335). Correção registrada como `IF-20261224-010` às 06:04:54, despachada 06:05:27: claim atômico por `order_id` no `cron-disparar.py` (commit `0aa8cee`, OPENCODE-WORKSPACE), testes 8/8 OK, E-075 atualizado com o episódio da 006 (9 disparos) e a regra nova, `CRON-DISPARO.md` atualizado (commit `40c3045`). Push do 2-Gestor NÃO feito: bloqueado pela política da sessão unattended; `falha_push` registrada para 006 (seq 340) e 010 (seq 341); 3 commits locais à frente de `origin/master` aguardam push manual.

## status

CONCLUIDO — contenção feita, 006 fechada sem reexecução e correção entregue com testes verdes; pendência única: push manual do 2-Gestor (`falha_push` registrada).

## arquivos_alterados

- 2-Gestor (origin master): `scripts/cron-disparar.py`, `scripts/testes/test_cron_disparar.py`, `DOCS/03-ERROS-E-APRENDIZADOS.md` — commit `0aa8cee` (OPENCODE-WORKSPACE, `Ordem: IF-20261224-010`); `briefs/2026-12-24-if-20261224-010-cron-claim-atomico.md` — commit `7a21bad` (GESTOR-IF); `briefs/2026-12-24-p16-altgr-w-shortcuts-fix-veredito-fiscal.md` — commit `11bd1b0` (GESTOR-P16, `Ordem: IF-20261224-006`).
- 2.1 - Industries Flow (sem remoto): `DOCS/CRON-DISPARO.md` — commit `40c3045` (OPENCODE-WORKSPACE, `Ordem: IF-20261224-010`).
- 2.3 - Fiscal: `log/industries-flow.jsonl` + `relatorios/2026-12-24T013611Z-IF-20261223-018.md`, `relatorios/2026-12-24T064915Z-IF-20261224-005.md`, `relatorios/2026-12-24T090434Z-IF-20261224-006.md` — commit `fb7e64a` (GESTOR-IF, `Ordem: IF-20261224-006`).

## comandos_executados

- Contenção: `despachante.py despachar --order IF-20261224-006 --repo MacroHard-Todo --repo 2-Gestor --gestor GESTOR-P16 --ator megaman` (06:01:34); encerramento por TerminateProcess da 9ª sessão duplicada (pid 25884/29104, 06:04:27); `despachante.py fechar --order IF-20261224-006 --ator megaman` (06:04:39).
- Correção: `despachante.py registrar-ordem --projeto IF ... --ator megaman` (06:04:54, `IF-20261224-010`); `despachar --order IF-20261224-010 --repo 2-Gestor --repo "2.1 - Industries Flow" --gestor GESTOR-IF` (06:05:27); `brief --order IF-20261224-010 --ator gestor` (06:08:57, seq 338); `commit-agent.sh GESTOR-IF` (`7a21bad`); `oc-brief.ps1 -Dir 2-Gestor -Brief ... -Detach` (OpenCode, exit 0 às 06:12:5x, `opencode/deepseek-v4.1-flash-free`, tentativa 2; tentativa 1 `subq-savant-1.4-free` indisponível); `python scripts/testes/test_cron_disparar.py` (8 testes OK, 11.949 s).
- Fiscal/guardas: `falha-push` 006 e 010 (06:11:08, seq 340-341); `commit-agent.sh GESTOR-IF` no Fiscal (`fb7e64a`); `git status`/`rev-list` nos três repos.

## evidencia

- Contenção: último `disparo` da 006 em `estado-disparo.jsonl` = 06:00:33 (pid 25884, 9º); `em_execucao=[IF-20261224-006]` após 06:01:34; 006 já tinha briefs seq 328/329 e relato seq 330 (05:02:15) e nada foi reexecutado; fechamento 06:04:39 → `veredito seq=334 gravidade=sem_achado pausa=false`, relatório `relatorios/2026-12-24T090434Z-IF-20261224-006.md`.
- Testes (rodados pelo MegaMan às 06:13): `test_tick_duplo_segundo_pula`, `test_claim_pid_vivo_pula_mesmo_vencido`, `test_claim_vencido_e_pid_morto_retoma`, `test_dry_run_com_claim_ativo_pula_sem_gravar`, `test_claim_stale_dry_run_nao_grava` + 3 de gate — `Ran 8 tests in 11.949s` / `OK`.
- Tick duplo independente (fixture `IF-20261224-902`, 06:14): 1º tick exit 2 `disparo: IF-20261224-902 projeto=IF perfil=default pid=11452`; claim `{"order_id": "IF-20261224-902", ..., "pid": 11452, "ts": "2026-12-24T12:00:00-03:00", "ts_epoch": 1798124400.0}`; 2º tick exit 0 `skip: disparo-em-andamento IF-20261224-902 pid=11452`; JSONL com 1 `disparo` + 1 `skip`.
- Git: 2-Gestor `0aa8cee` 3 arquivos +371/-4 (`Ordem: IF-20261224-010`); 2.1 `40c3045`; `origin/master...HEAD` = `0 3` (push pendente). `E-075` atualizado em `2-Gestor\DOCS\03-ERROS-E-APRENDIZADOS.md` (episódio 006 + regra nova); `CRON-DISPARO.md` com passo 5 do claim, tabela de peças, risco e evidência.

## nao_testado

- Disparo real de sessão pelo cron com o claim novo (provado com `--comando-disparo` falso e fixture); o cron segue ativo (`jobs.json` enabled/scheduled, último run 05:45:33 ok, tick 06:00:33 disparou a 006).
- Push real do 2-Gestor: bloqueado pela política unattended (não retentado).

## riscos

- Push pendente: 3 commits locais no 2-Gestor (`7a21bad`, `11bd1b0`, `0aa8cee`) à frente de `origin/master`; `falha_push` registrada (seq 340/341). MegaMan/DEV precisa empurrar (E-076: `git -c credential.helper= -c credential.helper=manager push origin master`).
- Claim ativo com pid morto segura a ordem até o TTL (60 min) antes de retomar — intencional (E-075).
- No Fiscal, `estado/modelos-*` apareceu modificado pelo vigia das 06:10; não é desta ordem e não foi commitado.

## proximo_passo

- MegaMan/DEV: push manual do 2-Gestor; a próxima aprovada global é `IF-20261224-007` após o fechamento desta; ver o adendo do veredito fiscal desta ordem (seq/gravidade/pausa).

## Delegacao

- Delegado ao OpenCode (`oc-brief.ps1 -Detach`, exit 0, `opencode/deepseek-v4.1-flash-free`): edição do `cron-disparar.py`, testes, E-075 e `CRON-DISPARO.md`, commits `0aa8cee` e `40c3045`. Não delegado (MegaMan): contenção/despacho 006 (06:01:34), encerramento da sessão duplicada, fechamento da 006 (06:04:39), registro/despacho/brief/relato/fechar da 010, verificação independente (testes + tick duplo), commits de gestor, `falha_push` e commit do Fiscal — atos de governança/estado do fluxo, não delegáveis.

## Onde está registrado

- Fiscal: `log/industries-flow.jsonl` seq 331-338 (006: despacho 331, fechamento 332, modelos 333, veredito 334, fila_livre 335; 010: ordem 336, despacho 337, brief 338); `falha_push` seq 340-341; relatórios em `relatorios/`.
- 2-Gestor: brief `briefs/2026-12-24-if-20261224-010-cron-claim-atomico.md` (commit `7a21bad`, sha no evento brief 338); este relato; `DOCS/03-ERROS-E-APRENDIZADOS.md` (E-075). 2.1: `DOCS/CRON-DISPARO.md`.

Ordem: IF-20261224-010
