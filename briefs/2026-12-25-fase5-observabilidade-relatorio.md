# IF-20261225-013 — Fase 5: observabilidade (snapshot, ociosidade, incidentes, relatório 21:30) (relato)

## RESULTADO
Fase 5 entregue em `2.1/motor/`: `observador.py` (`gerar_snapshot` com `gerado_em, heartbeat_em, estado_motor, ordem_ativa, fila, pausas, teto, ociosidade, nao_medido, incidentes_recentes`; escrita atômica `.tmp`→`os.replace` de `estado.json` e `painel.md`), regra de ociosidade (ordem aprovada sem despacho/gate/ordem aberta, quinta–sábado, >5 min → alerta), `incidentes.py` (append em `incidentes.jsonl` + `recentes`), `relatorio.py` (relatório 21:30 determinístico; domingo retorna None e não cria arquivo), 4 testes novos (`test_fase5_observabilidade.py`) e linhas em README/ESPEC §13.

## status
CONCLUIDO — 25 testes OK; `python -m motor.observador --json` devolveu as chaves com `estado_motor: parado`, `heartbeat_em: null`, `nao_medido: ["heartbeat: arquivo ausente"]`; `python -m motor.relatorio --json` gerou `motor/estado/relatorio-2026-12-25-2130.md`.

## arquivos_alterados
- 2.1: `3deb1a6` (OPENCODE-WORKSPACE, trailer) — `motor/observador.py`, `motor/incidentes.py`, `motor/relatorio.py`, `motor/testes/test_fase5_observabilidade.py`, README/ESPEC; `0312ee1` (GESTOR-IF brief); relato (este commit). Runtime `motor/estado/*` não commitado.

## comandos_executados
`despachante.py despachar` (013, 2.1 base `ac15730`), `brief`, `oc-brief.ps1` (exit 0, `opencode-go/deepseek-v4.1-flash`), `unittest` (25), `python -m motor.observador --json`, `python -m motor.relatorio --json`, `despachante.py falha-push`.

## evidencia
- `Ran 25 tests in 1.642s / OK`.
- Observador: chaves `['gerado_em','heartbeat_em','estado_motor','ordem_ativa','fila','pausas','teto','ociosidade','nao_medido','incidentes_recentes']`; `estado_motor=parado`, `ociosidade={"minutos": null, "alerta": false, "motivo": "ordem em execucao: IF-20261225-013"}`, `nao_medido=["heartbeat: arquivo ausente"]`.
- Relatório: `{"gerado": true, "arquivo": "C:\\MarlonScripts\\2.1 - Industries Flow\\motor\\estado\\relatorio-2026-12-25-2130.md"}`.

## nao_testado
Publicação do snapshot no painel do site (sync HostGator) não foi integrada — fica para o cutover; painel.md/estado.json são arquivos locais. O heartbeat real (`--loop`) não existe porque o daemon não foi ativado. `estado.json` real não foi gerado em `motor/estado` (só em memória/CLI); o CLI --json não grava.

## riscos
`estado_motor=parado` porque o loop não foi ativado (Fase 6). O relatório 21:30 depende de agendamento que ainda não existe (é o `instalar_tarefas.ps1` + `relatorio.py` no cutover). Push pendente (2-Gestor, 2.1).

## proximo_passo
Fase 6 (cutover: intake de aprovação, consulta do MegaMan, ativação do daemon/tarefas, calibragem do lastro, runbook e desligamento do disparo antigo) como última ordem.

## Onde está registrado
`2.1/motor/{observador.py,incidentes.py,relatorio.py,testes/test_fase5_observabilidade.py}`; `2-Gestor/briefs/2026-12-25-fase5-observabilidade.md`; log `2-Gestor/logs/oc-fase5-observabilidade.log`.

Ordem: IF-20261225-013
