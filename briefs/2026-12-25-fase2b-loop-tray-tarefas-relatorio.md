# IF-20261225-010 — Fase 2B: loop/wake/heartbeat + tray/watchdog/instalador (relato)

## RESULTADO
Fase 2B entregue em `2.1/motor/`, sem ativar e sem instalar tarefa (decisão de migração: virada e instalação no cutover da Fase 6, para não existirem dois despachantes). `despachante.py` ganhou `--loop [--ativo] [--porta N]`: servidor HTTP 127.0.0.1:8781 (`POST /wake` exige `X-IF-Token` contra `motor/estado/wake.token`; `GET /status` livre), laço com tick de 2 s por mtime do ledger (sem `--ativo` apenas registra o que faria), heartbeat em `motor/estado/heartbeat.json` a cada 10 s, instância única por porta ocupada, cliente `--wake`. Novos: `tray.ps1` (NotifyIcon: Ativo/Inativo/Parado, última ordem, Abrir status, Sair), `watchdog.ps1` (heartbeat >90 s reinicia via `pythonw --loop --ativo` só com `ativado.flag`), `instalar_tarefas.ps1` (`-Check` imprime IF-Motor/IF-Motor-Watchdog/IF-Motor-Tray e não instala; `-Aplicar` no cutover), `testes/test_fase2b_loop.py` (wake exige token; heartbeat; loop inativo não despacha). Docs: 3–6 linhas em README/ESPEC.

## status
CONCLUIDO — 13 testes OK; `--help` com `--loop/--ativo/--porta/--wake`; `instalar_tarefas.ps1 -Check` exit 0 sem instalar; `--simular` ok. Ativação adiada para a Fase 6.

## arquivos_alterados
- 2.1: `206b039` (OPENCODE-WORKSPACE, trailer) — `motor/despachante.py` (loop/wake/heartbeat), `motor/tray.ps1`, `motor/watchdog.ps1`, `motor/instalar_tarefas.ps1`, `motor/testes/test_fase2b_loop.py`, `motor/README.md`, `motor/ESPEC.md`; `553af29` (GESTOR-IF brief); relato (este commit).

## comandos_executados
`despachante.py despachar` (010, repo 2.1 base `0b39772`), `brief`, `oc-brief.ps1` (exit 0; free esgotado → `opencode-go/deepseek-v4.1-flash`), `python -m unittest discover -s motor/testes -p "test_*.py" -v`, `python -m motor.despachante --help`, `powershell ... instalar_tarefas.ps1 -Check`, `--uma-vez --simular`, `despachante.py falha-push`.

## evidencia
- `Ran 13 tests in 1.230s / OK`.
- `--help`: `--loop`, `--ativo`, `--porta`, `--wake` presentes.
- `-Check`: lista IF-Motor (AtLogOn, pythonw ... --loop --ativo), IF-Motor-Watchdog (1 min), IF-Motor-Tray (AtLogOn); "Modo Check: caminhos validos; nenhuma tarefa instalada (use -Aplicar no cutover da Fase 6)."; exit 0.
- `{"resultado": "nada", ..., "motivo": "ordem em execucao: IF-20261225-010", "simulado": true}`.

## nao_testado
Nada de loop real, wake HTTP real com gateway, tray na bandeja, tarefa agendada, watchdog ou kill/reboot (ativados só no cutover). `--loop` não foi iniciado nem em sombra. A prova viva (fechar → despachar ≤60 s, mesmo session_id, kill/reboot) fica para a Fase 6, quando o daemon for ativado.

## riscos
O daemon só despacha com `--ativo`; o watchdog só inicia com `ativado.flag` (dupla trava). `tray.ps1`/`watchdog.ps1`/`instalar_tarefas.ps1` não foram executados além do `-Check`; podem exigir ajuste no Windows real (permissão de tarefa, pythonw). Free tier esgotado: 2A e 2B rodaram no pago (teto 120% ativo). Push pendente (2-Gestor, 2.1).

## proximo_passo
Fase 3 (checagem barata `checar.py`, `ver.py`, blocos de regra do gestor, `flow propor`) como próxima ordem; depois Fase 4 (lastro/alucinação), 5 (observabilidade) e 6 (cutover, ativação, MegaMan ponte).

## Onde está registrado
`2.1/motor/{despachante.py,tray.ps1,watchdog.ps1,instalar_tarefas.ps1,testes/test_fase2b_loop.py,README.md,ESPEC.md}`; `2-Gestor/briefs/2026-12-25-fase2b-loop-tray-tarefas.md`; log `2-Gestor/logs/oc-fase2b-loop.log`; ledger (ordem/despacho 010).

Ordem: IF-20261225-010
