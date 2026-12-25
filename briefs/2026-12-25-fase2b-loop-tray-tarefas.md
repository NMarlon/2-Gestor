# IF-20261225-010 — Fase 2B: loop/wake/heartbeat + tray + tarefas (prontos, ativação adiada) (brief)

- **order_id:** IF-20261225-010 · **Projeto:** IF
- **Origem:** DEV via MegaMan 17:40 (seguir Fases 1–6); Fase 2A aceita (veredito 519 sem_achado).
- **Repo:** `C:\MarlonScripts\2.1 - Industries Flow` (base `0b39772…`).
- **Executor:** OpenCode, `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261225-010`; sem push.
- **Decisão de migração desta ordem:** entregar o daemon e os scripts de instalação **sem ativar e sem instalar tarefas**; a virada do interruptor e a instalação ficam para o cutover da Fase 6 (evita dois despachantes durante a migração). O `--loop` só despacha com `--ativo`; sem `--ativo` apenas escuta e registra o que faria.

## PALAVRAS DO NMARLON (literal)
"Eu mesmo rodo, mas já pode seguir com todas as outras fases né? O que mais falta?" (17:40).

## Contexto verificado (NÃO re-investigue)

- `motor/despachante.py` (Fase 2A) já tem `executar_uma_vez(db, log, agora, simular, api, registrar)` e CLI `--uma-vez/--simular`; `motor/config.py` tem `BASE_URL`, `LOG_FISCAL`, `DESPACHANTE_PY`, `PONTE_PY`, `HERMES_HOME`; `motor/estado.py` tem DB/lane/transições; `motor/ponte.py`; `motor/ledger.py`; `motor/envelope.py`; testes `test_fase1_contrato.py` (4) e `test_fase2_despacho.py` (6) → `Ran 10 tests OK`.
- Python do host: `python` (3.11) e `pythonw` no mesmo diretório.
- Regra do NMarlon (Definições, item 12): coisa viva de fundo precisa de tray icon com status e "Sair", e scripts visuais/background via pythonw sem janela de console.

## Escopo único (2.1/motor/)

1. **`despachante.py`**: acrescentar `--loop [--ativo] [--porta N]`:
   - servidor HTTP local em `127.0.0.1:<porta>` (default 8781) com `POST /wake` (exige header `X-IF-Token` igual ao token de `motor/estado/wake.token`, criado com 0600 se não existir; 401 sem token; 200 `{"ok": true}`) e `GET /status` (200 com o heartbeat em JSON; sem token).
   - laço: a cada 2 s verifica mtime do ledger; mudou → chama `executar_uma_vez` (se `--ativo`) ou registra "inativo: haveria ..." em `motor/estado/despachante.log` (se sem `--ativo`); a cada 10 s grava `motor/estado/heartbeat.json` (`ts`, `pid`, `ativo`, `ultima_ordem`, `ultimo_motivo`); instância única: se a porta estiver ocupada, sai com aviso (exit 0) sem derrubar o outro.
   - `--wake` (cliente): POST no /wake local com o token; exit 0/1. Opcional.
   - Sem mudar o comportamento de `--uma-vez/--simular`.
2. **`tray.ps1`** (novo; WinForms `NotifyIcon`, sem console): lê `motor/estado/heartbeat.json` a cada 5 s; ícone/balloon com estado (Ativo/Inativo/Parado + última ordem); menu com "Abrir status" (mostra o JSON) e "Sair" (mata o PID do heartbeat e fecha o tray); se não houver heartbeat, mostra "Parado".
3. **`watchdog.ps1`** (novo): lê `heartbeat.json`; se ausente ou `ts` com mais de 90 s, inicia `pythonw motor/despachante.py --loop --ativo` (somente quando existir `motor/estado/ativado.flag`; sem o flag, só registra "motor inativo — nao inicia" e sai 0), grava linha em `motor/estado/watchdog.log`; não duplica se já houver processo vivo.
4. **`instalar_tarefas.ps1`** (novo): `-Check` (default) só valida caminhos e imprime as 3 tarefas que criaria (IF-Motor: at logon, pythonw --loop --ativo; IF-Motor-Watchdog: a cada 1 min, powershell -File watchdog.ps1; IF-Motor-Tray: at logon, powershell -WindowStyle Hidden -File tray.ps1) e sai 0 sem instalar; `-Aplicar` cria via `Register-ScheduledTask` (não rodar `-Aplicar` nesta ordem). Achar `pythonw.exe` ao lado do `python` atual.
5. **`testes/test_fase2b_loop.py`** (novo; sem gateway real, sem instalar tarefa): (a) `test_wake_exige_token`: sobe o servidor com `iniciar_wake(porta=0, ...)` (função auxiliar exposta) e confirma 401 sem token e 200 com token; (b) `test_heartbeat_grava`: chama `gravar_heartbeat(estado_dir, ...)` e lê o JSON com `ts/pid/ativo/ultima_ordem/ultimo_motivo`; (c) `test_loop_inativo_nao_despacha`: com um ledger temporário contendo 1 ordem APROVADA e sem `--ativo`, um tick do loop grava motivo "inativo" e NÃO chama `executar_uma_vez` (injetado fake). Rodar `python -m unittest discover -s motor/testes -p "test_*.py" -v` → 13 testes OK.
6. **`README.md`/`ESPEC.md`**: 3–6 linhas: 2B pronta (loop/wake/heartbeat/tray/watchdog/instalar), ativação e tarefas adiadas para a Fase 6, comandos `--loop [--ativo]`, `instalar_tarefas.ps1 -Check`.

## Proibido

Rodar `--loop` real, `instalar_tarefas.ps1 -Aplicar`, `Register-ScheduledTask`, `schtasks`, matar processo, chamar gateway/sessão; tocar em `ponte.py`/`config.py` de forma a mudar o default; alterar os testes existentes; push; `git add -A`; segredos.

## Critério de aceite

1. `python -m unittest discover -s motor/testes -p "test_*.py" -v` → `Ran 13 tests ... OK`.
2. `python -m motor.despachante --help` mostra `--loop`, `--ativo`, `--porta`, `--wake`.
3. `powershell -NoProfile -ExecutionPolicy Bypass -File motor/instalar_tarefas.ps1 -Check` → imprime as 3 tarefas e exit 0, sem instalar.
4. `python -m motor.despachante --uma-vez --simular` continua respondendo `nada`/motivo (colar).
5. Commit `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261225-010` em 2.1, só `motor/**` + README/ESPEC; sem push; colar `git show --stat`.

## Contrato de retorno
`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, delegação, bloqueios.

Ordem: IF-20261225-010
