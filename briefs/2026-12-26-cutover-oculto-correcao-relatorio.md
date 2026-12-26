# IF-20261226-001 — Cutover oculto: correção na fonte, tarefas ocultas, motor ativo (relato)

## RESULTADO
CONCLUIDO na correção e ativação; a prova de despacho pela sessão viva é a ordem de fumaça IF-20261226-002, registrada antes deste fechamento e despachada pelo motor logo após o `fechar` (o motor não despacha com ordem aberta) — evidência no relato da 002. Quatro causas corrigidas na fonte em 2 rodadas OpenCode (commit 4acadc7 + ajuste da4fe64): (1) `instalar_tarefas.ps1` agora usa `-AtLogOn -User`, não engole erro, confere as 3 tarefas e lança as tarefas PowerShell via `wscript.exe //B //Nologo motor\rodar_oculto.vbs <script.ps1>`; (2) `watchdog.ps1` cita o caminho no `Start-Process` e confirma o processo (pid/exit); (3) motor lançado como módulo `pythonw.exe -m motor.despachante --loop --ativo` com cwd na raiz do 2.1 (antes `...\motor\despachante.py` por caminho → `ImportError: attempted relative import`); (4) testes e docs de contrato. Regra escrita: `2-Gestor/AGENTS.md`, canônico `DOCS/12-REGRAS-OCULTAS-2026-12-26.md` (+`00-INDICE`), `2.1/REGRAS.md` regra 26, `RESUMO-1-PAGINA.md`, `HAIFBE-ERROS-E-APRENDIZADOS.md` E6. Cutover: `ativar.ps1 -Aplicar` criou as 3 tarefas; o watchdog (wscript) iniciou o motor às 12:40:14Z (pid 8752); heartbeat fresco `ativo:true`; 8781 LISTENING; tray iniciado pela tarefa; cron `39d8e987eb53` pausado; `IndustriesFlow-VigiaDespacho` Disabled; nenhuma janela de console visível (0 antes/depois).

## status
CONCLUIDO — cutover oculto ativado; prova de despacho pela sessão viva fica na ordem de fumaça IF-20261226-002, pós-fechamento.

## arquivos_alterados
- 2.1: `4acadc7` e `da4fe64` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-001`) — `motor/rodar_oculto.vbs` (novo), `motor/instalar_tarefas.ps1`, `motor/watchdog.ps1`, `motor/testes/test_fase2b_oculto.py` (novo), `DOCS/MOTOR-CUTOVER.md`, `REGRAS.md`, `RESUMO-1-PAGINA.md`, `motor/README.md`, `motor/ESPEC.md`.
- 2-Gestor: `7d9c060` (brief), `a4415e2` (regra: `AGENTS.md`, `DOCS/12-REGRAS-OCULTAS-2026-12-26.md`, `DOCS/00-INDICE.md`, `DOCS/HAIFBE-ERROS-E-APRENDIZADOS.md` E6), relato (este commit).
- 2.3: log e relatório do veredito (commit após fechar).

## comandos_executados
`python -m unittest discover -s motor/testes -p "test_*.py" -v`; `python -m motor.despachante --uma-vez --simular`; `powershell -File motor/instalar_tarefas.ps1 -Check`; `powershell -File motor/ativar.ps1 -Aplicar`; `Get-ScheduledTask -TaskName IF-Motor*`; `Start-ScheduledTask IF-Motor-Tray`; `hermes cron pause 39d8e987eb53`; `Disable-ScheduledTask IndustriesFlow-VigiaDespacho`; `Get-CimInstance Win32_Process` + `Get-Process MainWindowHandle`; enumeração de janelas (EnumWindows, console visíveis antes/depois); `python -m motor.observador --json`; `oc-brief.ps1` (2 rodadas, `opencode/deepseek-v4.1-flash-free`, exit 0).

## evidencia
- Testes: `Ran 35 tests in 4.273s` / `OK`; `simular` rc=0: `{"resultado": "nada", ..., "motivo": "ordem em execucao: IF-20261226-001", "simulado": true}`.
- `instalar_tarefas.ps1 -Check`: `1) IF-Motor ... pythonw.exe -m motor.despachante --loop --ativo (cwd: C:\MarlonScripts\2.1 - Industries Flow)`; `2) IF-Motor-Watchdog ... wscript.exe //B //Nologo "...\rodar_oculto.vbs" "...\watchdog.ps1"`; `3) IF-Motor-Tray ... wscript.exe ... tray.ps1`; exit 0.
- `ativar.ps1 -Aplicar` rc=0: `OK: tarefa IF-Motor registrada.`, `OK: tarefa IF-Motor-Watchdog registrada.`, `OK: tarefa IF-Motor-Tray registrada.`, `Tarefas criadas: IF-Motor, IF-Motor-Watchdog, IF-Motor-Tray.`
- `Get-ScheduledTask 'IF-Motor*'`: 3 tarefas `Ready`; IF-Motor trigger `MSFT_TaskLogonTrigger`, ação pythonw `-m motor.despachante --loop --ativo` cwd 2.1; watchdog/tray `wscript.exe //B //Nologo` + VBS.
- Watchdog/motor: `watchdog.log` `2026-12-26T12:40:14Z watchdog: motor iniciado pid=8752`; `despachante.log` `12:40:13Z loop iniciado pid=8752 porta=8781 ativo=True`; `12:40:15Z resultado=nada ... ordem em execucao: IF-20261226-001`.
- Heartbeat: `{"ts": "2026-12-26T12:46:17Z", "pid": 8752, "ativo": true, "ultima_ordem": "IF-20261225-015", "ultimo_motivo": "ordem em execucao: IF-20261226-001"}` (lido 12:46:24Z); `netstat`: `127.0.0.1:8781 LISTENING 8752`; `GET /status` respondeu (ts 12:42:46Z).
- Processos: `8752 pythonw.exe MainWindowHandle=0 :: pythonw.exe -m motor.despachante --loop --ativo`; tray `7016 powershell.exe MainWindowHandle=0 :: ... motor\tray.ps1` (duplicado `12500` encerrado; ficou o da tarefa); watchdog só existe durante o tique.
- Janelas: enumeração de janelas de console visíveis (`ConsoleWindowClass`/`CASCADIA*`) → `[ANTES] janelas_console_visiveis=0` e `[DEPOIS] janelas_console_visiveis=0` após tiques do watchdog.
- Regime antigo desligado: `Paused job: ... (39d8e987eb53)`; `hermes cron list` → `39d8e987eb53 [paused]`; `Get-ScheduledTask IndustriesFlow-*` → `VigiaDespacho Disabled`, `AutoRecuperacao/CertificacaoEficiencia/SyncEstadoPainel Ready`.
- Observador: `estado.json` 12:46:40Z `estado_motor: ativo`, `heartbeat_em: 12:46:37Z`, `ordem_ativa: IF-20261226-001`.

## nao_testado
Logoff/logon real (não dá para derrubar a sessão): provado por ação/trigger das tarefas (pythonw/wscript, `-AtLogOn -User`), início por `Start-ScheduledTask` e tiques reais do watchdog; ícone do tray visível (processo ativo, sem captura visual); despacho da ordem de fumaça 002 (pós-fechamento; relato da 002); push (guarda de sessão unattended).

## riscos
Push pendente dos 2 repos (falha_push registrada); a prova de despacho pela sessão viva só fecha com a 002; `motor/estado/estado.json`/`painel.md` ainda não alimentam o painel do site (sync lê despachante/ledger; pendência conhecida); `lastro` com falsos positivos (fora do escopo).

## proximo_passo
Conferir na 002: evento `despacho` do motor, `flow.db` em PLANEJANDO com run/session, sessão `Gestor` do perfil default recebendo o run, `estado.json`, painel do site sincronizado; depois fechar a 002. Leituras de painel/pós-fechamento no adendo.

## Delegacao
OpenCode (`OPENCODE-WORKSPACE`) executou o código em 2 rodadas (`opencode/deepseek-v4.1-flash-free`, exit 0; commits 4acadc7 e da4fe64; logs `2-Gestor/logs/oc-cutover-oculto.log` e `oc-cutover-oculto-ajuste.log`). Gestor: brief, regra/docs, operação de cutover (ativar/tarefas/cron/vigia/tray), medições e provas.

## Onde está registrado
2.1: `motor/{rodar_oculto.vbs,instalar_tarefas.ps1,watchdog.ps1,testes/test_fase2b_oculto.py}`, `DOCS/MOTOR-CUTOVER.md`, `REGRAS.md`; 2-Gestor: `briefs/2026-12-26-cutover-oculto-correcao.md`, `DOCS/12-REGRAS-OCULTAS-2026-12-26.md`, `AGENTS.md`; logs `2-Gestor/logs/oc-cutover-oculto*.log`.

Ordem: IF-20261226-001
