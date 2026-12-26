# IF-20261225-015 — Cutover do motor (ativação) (relato)

## RESULTADO
PARCIAL. A sombra de 15 min passou (23:39:19Z–23:55:46Z, 16m27s; única linha "haveria despacho de IF-20261225-015" às 23:39:38Z é a própria ordem 015, registrada 23:39:37Z e despachada 23:39:39Z — não é divergência nem duplicata). A ativação falhou: `ativar.ps1 -Aplicar` imprimiu "Tarefas criadas", mas só `IF-Motor-Watchdog` foi registrada — `New-ScheduledTaskTrigger -AtLogOn` sem `-User` retorna "Acesso negado" e o erro foi engolido pelo `$ErrorActionPreference='SilentlyContinue'`; `IF-Motor` e `IF-Motor-Tray` nunca existiram. O watchdog dispara a cada minuto desde 23:58:08Z (87 linhas "watchdog: motor iniciado" até 05:59:07Z) sem sucesso: `Start-Process -ArgumentList @($despachante, '--loop', '--ativo')` não põe aspas no caminho com espaço, então o `pythonw` recebe `C:\MarlonScripts\2.1` como script e morre; o heartbeat ficou parado em 23:55:46Z (pid 2728, `ativo:false`, processo morto). Cada tique do watchdog abre um console do PowerShell visível na sessão interativa — o "CMD" que o NMarlon viu. O NMarlon pausou, fechou o Hermes à força, reiniciou o PC, desabilitou e reabilitou as tarefas; o console voltou e ele desativou de novo. Motor inativo; cron de 15 min e `IndustriesFlow-VigiaDespacho` seguem ligados. Nenhum código foi alterado nesta ordem.

## status
PARCIAL — cutover não concluído; correção da fonte e reativação oculta vão em ordem nova (correção).

## arquivos_alterados
- 2-Gestor `1ed453e` (GESTOR-IF, trailer): `briefs/2026-12-25-fase-cutover-ativacao.md` (brief seq 569).
- 2.1: nenhum commit nesta ordem.
- este relato.

## comandos_executados
Sombra `python -m motor.despachante --loop` (pid 2728, 23:39:19Z–23:55:53Z); `python motor/ativar.ps1 -Aplicar` (rc=0, falso positivo); `Get-ScheduledTask -TaskName 'IF-Motor*'`; `Start-ScheduledTask -TaskName IF-Motor` (not found); sonda `Register-ScheduledTask -AtLogOn` sem `-User` → `Acesso negado`, com `-User` → OK (removida); leitura de `heartbeat.json`, `despachante.log`, `watchdog.log`.

## evidencia
- `despachante.log`: `23:39:20Z loop iniciado pid=2728 porta=8781 ativo=False`; `23:39:38Z inativo: haveria despacho de IF-20261225-015`; `23:39:40Z inativo: haveria nada ...`; `23:40:10Z inativo: haveria nada ...`.
- `heartbeat.json`: `{"ts":"2026-12-25T23:55:46Z","pid":2728,"ativo":false,...}` (vencido; pid 2728 não existe).
- `Get-ScheduledTask 'IF-Motor*'` (26/12 02:51): só `IF-Motor-Watchdog`, State=Ready, LogonType=Interactive, ação `powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "...\watchdog.ps1"`, LastRunTime 02:51:05, NextRunTime 02:53:04; `IF-Motor` e `IF-Motor-Tray` ausentes.
- `watchdog.log`: 87 ocorrências de `watchdog: motor iniciado (...)` de 23:58:08Z a 05:59:07Z (1/min); nenhuma linha de motor vivo.
- Sonda de registro: `-AtLogOn` sem `-User` → `ERRO: Acesso negado`; com `-User` → registrou e foi removida.
- `motor/estado/ativado.flag` existe (criado 23:56:01Z) — é o que faz o watchdog tentar iniciar.
- `despachante.py status --projeto IF`: `pausa: false`, `em_execucao: [IF-20261225-015]`.

## nao_testado
Motor `--loop --ativo` com heartbeat fresco; tarefas IF-Motor e IF-Motor-Tray; tray; desligamento do cron `39d8e987eb53` e da tarefa `IndustriesFlow-VigiaDespacho`; ordem de fumaça despachada pela sessão viva; painel.

## riscos
`IF-Motor-Watchdog` segue ativo e disparando a cada minuto (console visível + tentativa de motor); `IF-Motor` e `IF-Motor-Tray` não existem; motor inativo; `ativado.flag` presente; cron de 15 min e VigiaDespacho ainda no regime antigo; heartbeat vencido no diretório.

## proximo_passo
Ordem de correção no mesmo projeto: corrigir `instalar_tarefas.ps1` (AtLogOn com `-User`, erro não engolido, verificação das 3 tarefas, lançador oculto `wscript.exe`/VBS para tarefas PowerShell) e `watchdog.ps1` (aspas no caminho do `despachante.py` e confirmação do processo); reinstalar, ativar o motor, desligar cron/VigiaDespacho, provar heartbeat, logon sem janela, despacho pela sessão viva e painel.

## Onde está registrado
`2-Gestor/briefs/2026-12-25-fase-cutover-ativacao.md`; `2.1 - Industries Flow/motor/estado/{heartbeat.json,despachante.log,watchdog.log}`; `2.1 - Industries Flow/motor/{instalar_tarefas.ps1,watchdog.ps1,ativar.ps1}`; `2.1 - Industries Flow/DOCS/MOTOR-CUTOVER.md`.

Ordem: IF-20261225-015
