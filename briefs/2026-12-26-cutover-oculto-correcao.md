# IF-20261226-001 — Cutover oculto: corrigir CMD visível na fonte e concluir a ativação (brief)

- **order_id:** IF-20261226-001 · **Projeto:** IF
- **Origem:** DEV via MegaMan 2026-12-26 02:43 (retomada HAIFBE; anterior IF-20261225-015 fechou PARCIAL, veredito 575).
- **Repos do despacho:** `2.1 - Industries Flow` (base `85e6098…`), `2-Gestor` (base `HEAD` no despacho).
- **Executor:** OpenCode (`OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261226-001`); sem push. Instalação/ativação das tarefas fica com o gestor depois da verificação.

## PALAVRAS DO NMARLON (literal)
"Vejo que suas mensagens são /queued, tem outras formas de mandar mensagem pro Hermes, você consegue?" (2026-12-26 02:43).

Ordem do MegaMan (derivada, não literal): "1) corrija o CMD visível na fonte e escreva a regra onde os agentes leem; 2) complete o cutover oculto; 3) prova viva: logon sem janela, motor ativo, heartbeat fresco, ordem despachando pela sessão viva do gestor, painel mostrando; 4) relate curto ao MegaMan."

## Contexto já verificado (NÃO re-investigue)

Medido nesta máquina em 2026-12-26 02:44–03:04 (sessão HAIFBE):
- `2.1 - Industries Flow/motor/`: Fases 0–6 entregues; `python -m unittest discover -s motor/testes -p "test_*.py" -v` → 29 OK.
- **Bug 1 (registro silencioso):** `motor/instalar_tarefas.ps1` usa `$ErrorActionPreference='SilentlyContinue'` e `New-ScheduledTaskTrigger -AtLogOn` **sem `-User`** → o cmdlet devolve `Acesso negado` (sonda: sem `-User` → "Acesso negado"; com `-User "$env:USERDOMAIN\$env:USERNAME"` → registra OK). Resultado: só `IF-Motor-Watchdog` (gatilho `-Once` com repetição) foi criado; `IF-Motor` e `IF-Motor-Tray` não existem; o script ainda imprime "Tarefas criadas". Hoje `Get-ScheduledTask 'IF-Motor*'` mostra só `IF-Motor-Watchdog` (Ready, LogonType Interactive, `powershell.exe ... -WindowStyle Hidden -File "...watchdog.ps1"`).
- **Bug 2 (console visível):** as tarefas PowerShell do motor rodam `powershell.exe -WindowStyle Hidden` na sessão interativa; o host de console abre janela visível a cada tique de 1 min do watchdog — é o "CMD" que o NMarlon viu e que o fez pausar/fechar o Hermes/reiniciar o PC. `-WindowStyle Hidden` não basta para console app no Task Scheduler interativo; é preciso um lançador sem console (`wscript.exe` + VBS com `Run ..., 0, False`).
- **Bug 3 (watchdog não inicia o motor):** `motor/watchdog.ps1` chama `Start-Process -FilePath $pythonw -ArgumentList @($despachante, '--loop', '--ativo')`; `Start-Process` com array **não cita** o caminho com espaço, então o `pythonw` recebe `C:\MarlonScripts\2.1` como script e morre na hora. `watchdog.log`: 87 linhas `watchdog: motor iniciado (...)` de `2026-12-25T23:58:08Z` a `2026-12-26T05:59:07Z` (1/min), heartbeat parado em `2026-12-25T23:55:46Z` (`pid 2728`, `ativo:false`, processo morto).
- `motor/estado/ativado.flag` existe (criado 23:56:01Z); `IF-Motor-Watchdog` segue ativo disparando 1/min; `IF-Motor` e `IF-Motor-Tray` ausentes; cron Hermes `39d8e987eb53` (15 min) e tarefa `IndustriesFlow-VigiaDespacho` ainda ligados.
- `pythonw.exe` em `C:\Users\Marlon\AppData\Local\Programs\Python\Python311\pythonw.exe`; `wscript.exe` em `C:\Windows\System32\wscript.exe`.

## Escopo único (2.1/motor/, docs e testes)

1. **Novo `motor/rodar_oculto.vbs`** (lançador oculto genérico, ASCII sem acento): uso `wscript.exe //B //Nologo "motor\rodar_oculto.vbs" "<caminho-do-script.ps1>" [args...]`. Executa `powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "<script>" <args>` via `CreateObject("WScript.Shell").Run comando, 0, False` (`wscript.exe` é GUI, não cria console; o filho nasce com janela oculta). Sem argumento → `WScript.Quit 2`. Citar corretamente argumentos com espaço (aspas internas dobradas). Comentário no topo explicando que é o único caminho permitido para tarefa PowerShell no Task Scheduler.

2. **`motor/instalar_tarefas.ps1`:**
   - `-AtLogOn -User "$env:USERDOMAIN\$env:USERNAME"` para `IF-Motor` e `IF-Motor-Tray`.
   - Ações: `IF-Motor` = `$pythonw` com argumento `"`"$despachante`" --loop --ativo"` e WorkingDirectory `$motorDir` (sem console); `IF-Motor-Watchdog` e `IF-Motor-Tray` = `$env:SystemRoot\System32\wscript.exe` com argumento `//B //Nologo "`"$vbs`" "`"$watchdog`""` (idem `$tray`), WorkingDirectory `$motorDir`. `$vbs = motor\rodar_oculto.vbs` entra na lista de caminhos obrigatórios do `-Check`.
   - Settings por tarefa (`New-ScheduledTaskSettingsSet`): `-MultipleInstances IgnoreNew -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable`; `-ExecutionTimeLimit ([TimeSpan]::Zero)` para `IF-Motor` e `IF-Motor-Tray` (loop/tray são longos), 5 min para o watchdog.
   - Sem erro engolido: `$ErrorActionPreference='Stop'`; registrar cada tarefa em `try/catch` com `Write-Output "ERRO: tarefa <Nome>: <mensagem>"`; após registrar, conferir com `Get-ScheduledTask` que as 3 existem; só então imprimir "Tarefas criadas: ..." e sair 0; qualquer falha → sair 1 (não mentir). `-Check` continua sem instalar: valida caminhos (incluindo o .vbs) e imprime as 3 tarefas mostrando `wscript.exe //B //Nologo ...`.

3. **`motor/watchdog.ps1`:** montar o argumento citado (`$argumentos = "`"$despachante`" --loop --ativo"`), `Start-Process ... -ArgumentList $argumentos -WorkingDirectory $raiz -WindowStyle Hidden -PassThru`; esperar ~2 s; se `HasExited` → `Write-Log "watchdog: motor falhou ao iniciar exit=$($proc.ExitCode)"`; senão `Write-Log "watchdog: motor iniciado pid=$($proc.Id)"`. Manter as checagens atuais (flag, heartbeat ≤90 s, não duplicar se já vivo).

4. **`motor/testes/test_fase2b_oculto.py`** (novo; Windows): pelo menos 3 testes:
   - `test_rodar_oculto_executa_ps1`: cria `.ps1` temporário que grava um marcador em arquivo temporário; roda `cscript.exe //Nologo motor\rodar_oculto.vbs <tmp.ps1>` (cscript para aguardar) e confere o marcador em até 10 s.
   - `test_watchdog_cita_caminho_do_despachante`: contrato estático de `watchdog.ps1` (contém a montagem citada do caminho do `despachante.py`, ex.: regex para `\"\{0\}\" --loop --ativo`/equivalente usado).
   - `test_tarefas_powershell_usam_wscript_e_atlogon_com_user`: contrato estático de `instalar_tarefas.ps1` (contém `wscript`, `rodar_oculto.vbs`, `-AtLogOn` com `-User`, e não usa mais `New-ScheduledTaskTrigger -AtLogOn` sem `-User`).
   Ajustar os regex ao texto final; testes devem passar de verdade.

5. **Docs (2.1):** `DOCS/MOTOR-CUTOVER.md` — atualizar passos/critérios: tarefas PowerShell só via `wscript.exe //B //Nologo rodar_oculto.vbs <script.ps1>`; `-AtLogOn -User`; conferir as 3 tarefas; verificação "nenhuma janela nova" (contar janelas de console visíveis antes/depois de `Start-ScheduledTask` e conferir `MainWindowHandle=0` nos processos do motor); registrar o incidente de 25/12 (só watchdog, console a cada minuto, watchdog sem aspas). `REGRAS.md` — nova regra 26 curta: nenhum console/janela visível na área de trabalho do NMarlon (automação roda oculta: pythonw, ou wscript //B + VBS para PowerShell; tray é a única presença visível; tarefa de console em sessão interativa é proibida) apontando o canônico `2-Gestor/DOCS/12-REGRAS-OCULTAS-2026-12-26.md`. `RESUMO-1-PAGINA.md` — 1 linha de ponteiro para a regra 26. `motor/README.md` e `motor/ESPEC.md` — 1–2 linhas: `rodar_oculto.vbs` e regra de janela oculta.

6. **Commit em 2.1** como `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261226-001`, caminhos explícitos (`motor/rodar_oculto.vbs`, `motor/instalar_tarefas.ps1`, `motor/watchdog.ps1`, `motor/testes/test_fase2b_oculto.py`, `DOCS/MOTOR-CUTOVER.md`, `REGRAS.md`, `RESUMO-1-PAGINA.md`, `motor/README.md`, `motor/ESPEC.md`). Sem push.

## Proibido

Instalar/iniciar/remover tarefas reais (`instalar_tarefas.ps1 -Aplicar`, `ativar.ps1 -Aplicar`, `Start-ScheduledTask`), rodar `--loop`/`--ativo`, mexer em `motor/estado/` (runtime) ou `motor/flow.db`, tocar 2-Gestor/2.3, push, `git add -A`, alterar testes existentes, chamar API/gateway, ler imprimir segredos, instalar dependências.

## Critério de aceite (verificável)

1. `python -m unittest discover -s motor/testes -p "test_*.py" -v` → `Ran >=32 tests ... OK` (colar a linha final).
2. `cscript //Nologo motor\rodar_oculto.vbs <tmp.ps1>` grava o marcador (colar).
3. `powershell -NoProfile -ExecutionPolicy Bypass -File motor\instalar_tarefas.ps1 -Check` → exit 0; saída mostra as 3 tarefas, com `wscript.exe //B //Nologo` nas duas PowerShell e `pythonw.exe "…despachante.py" --loop --ativo` na IF-Motor (colar as 3 linhas).
4. `Select-String` em `instalar_tarefas.ps1` mostrando `rodar_oculto.vbs`, `wscript`, `-AtLogOn -User`; e em `watchdog.ps1` a linha do `Start-Process` com o caminho citado (colar).
5. `git show --stat HEAD` = commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-001`; `git status --short` sem arquivos novos fora dos caminhos do escopo.
6. Docs: `REGRAS.md` regra 26 + ponteiro; `DOCS/MOTOR-CUTOVER.md` com a regra de janela oculta e o incidente; README/ESPEC citam o VBS.

## Contrato de retorno
`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou; sem inventar número.

Ordem: IF-20261226-001
