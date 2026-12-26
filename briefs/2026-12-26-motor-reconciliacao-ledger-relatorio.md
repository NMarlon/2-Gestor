# IF-20261226-004 — Reconciliação do ciclo de vida do motor pelo ledger (relato)

## RESULTADO
CONCLUIDO. `motor/despachante.py` ganhou `reconciliar(db, log, agora)` (129 linhas), chamada em `executar_uma_vez` após `sincronizar` e antes de `motivo_para_nao_despachar`, que avança o DB pelo ledger: `brief` pós-despacho → `EXECUTANDO`, `relato` pós-despacho → `FECHANDO`, `fechamento` → `CONCLUIDA` + `liberar_lane`; ordem `APROVADA` com `despacho` no ledger (despachada fora do motor) vira `CONCLUIDA` se tem `fechamento` ou `ESCALADA` se não tem (não re-despacha). Fecha a lacuna medida: sem isso a lane ficaria ocupada para sempre após o primeiro despacho real e a linha APROVADA da 003 (criada entre registrar e despachar à mão) viraria candidata a despacho duplicado. Testes novos em `test_fase2c_reconciliacao.py` (4); 39 testes OK.

## status
CONCLUIDO — reconciliação e testes; o motor em execução precisa ser reiniciado para carregar o código (operação do gestor, após fechar esta ordem).

## arquivos_alterados
- 2.1 `cc91c02` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-004`): `motor/despachante.py` (+129), `motor/testes/test_fase2c_reconciliacao.py` (novo, 244 linhas), `motor/ESPEC.md` (+2), `DOCS/MOTOR-CUTOVER.md` (+2/-1).
- 2-Gestor `4146aa5` (GESTOR-IF): brief da ordem; este relato (commit seguinte).

## comandos_executados
`python -m unittest discover -s motor/testes -p "test_*.py" -v` (39 testes); `git show --stat HEAD`; `grep`/leitura do `reconciliar`; `oc-brief.ps1` (`opencode/deepseek-v4.1-flash-free`, exit 0; log `logs/oc-motor-reconciliacao.log`).

## evidencia
- `Ran 39 tests in 4.902s` / `OK` (35 anteriores + 4 novos).
- `git show cc91c02 --stat`: `motor/despachante.py | 129 +`, `test_fase2c_reconciliacao.py | 244 +`, `motor/ESPEC.md | 2 +`, `DOCS/MOTOR-CUTOVER.md | 3 +-`; autor OPENCODE-WORKSPACE; trailer `Ordem: IF-20261226-004`.
- Código lido: `reconciliar` (linhas 87–194) usa `ledger.ler_eventos`, `estado.transitar` e `estado.liberar_lane`; chamado na linha 396, logo após `sincronizar(db, log)`; `--simular` não reconcilia.
- Testes novos: brief→EXECUTANDO, relato→FECHANDO, fechamento→CONCLUIDA+lane livre; APROVADA com despacho fora do motor → CONCLUIDA/ESCALADA; idempotência; simular não reconcilia.

## nao_testado
Execução real no processo do motor (pid 8752 ainda roda o código anterior; será reiniciado e a 002 despachada em seguida); nenhuma cryto/API; sem push.

## riscos
Reiniciar o motor (Stop-Process no pid 8752 + `Start-ScheduledTask IF-Motor`) é passo de operação do gestor logo após fechar; sem isso a 002 continua falhando com o módulo antigo em cache. Push pendente dos 2 repos (falha_push).

## proximo_passo
Reiniciar o motor para carregar o código novo e observar o despacho da `IF-20261226-002` (evento `despacho`, `flow.db` PLANEJANDO, sessão `Gestor` do default, heartbeat, painel); fechar a 002 com o relato da prova viva.

## Onde está registrado
`2.1 - Industries Flow/motor/despachante.py`, `motor/testes/test_fase2c_reconciliacao.py`, `motor/ESPEC.md`, `DOCS/MOTOR-CUTOVER.md`; `2-Gestor/briefs/2026-12-26-motor-reconciliacao-ledger.md`; log `2-Gestor/logs/oc-motor-reconciliacao.log`.

Ordem: IF-20261226-004
