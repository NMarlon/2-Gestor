# Regras das execuções ocultas — nenhum console visível (NMarlon, 2026-12-26)

**Origem:** ordem do MegaMan de 2026-12-26 02:43 (registrada em `IF-20261226-001`):
"corrija o CMD visível na fonte e escreva a regra onde os agentes leem".
Regra vigente do NMarlon: "nenhum prompt/console visível na área de trabalho dele,
só se ele ordenar — motor oculto com Tray Icon (status + SAIR)".

## A regra

1. **Nenhuma janela/console visível** (CMD, PowerShell, console Python, terminal) pode
   abrir na área de trabalho do NMarlon por automação. Exceção única: o **Tray Icon**
   do motor (status + SAIR), presença deliberada e aprovada.
2. **Tarefa agendada do Windows que roda PowerShell** (ou outro app de console) na
   sessão interativa é proibida como está: `powershell.exe -WindowStyle Hidden` **não**
   garante janela oculta — o host de console abre janela (no watchdog de 1 min vira um
   CMD piscando a cada tique). Use lançador sem console:
   `wscript.exe //B //Nologo "<motor>\rodar_oculto.vbs" "<script.ps1>"`, que executa o
   PowerShell com `WScript.Shell.Run ..., 0, False` (estilo de janela oculto, sem
   console). Python agendado roda com **`pythonw.exe`**, nunca `python.exe`.
3. **Subprocesso de console a partir de processo sem console** deve nascer com
   `CREATE_NO_WINDOW` (ou janela oculta); filho de console não pode piscar janela.
4. **Falha de registro/execução não se engole.** O instalador registra cada tarefa em
   `try/catch`, confere com `Get-ScheduledTask` que **as três** existem e só diz
   "criadas" depois; falha → mensagem `ERRO: tarefa <nome>` e exit diferente de 0.
   `New-ScheduledTaskTrigger -AtLogOn` exige
   `-User "$env:USERDOMAIN\$env:USERNAME"` (sem `-User` → "Acesso negado").
5. **Caminho com espaço em `Start-Process -ArgumentList`** precisa de aspas explícitas:
   array não cita; o filho recebe o caminho cortado e morre calado.
6. **Prova ao instalar/mudar tarefa:** `Get-ScheduledTask` + `Get-ScheduledTaskInfo` e
   que nenhuma janela visível nova apareceu (contar janelas de console antes/depois;
   processos do motor com `MainWindowHandle = 0`).
7. **Vale para todo agente/script** que instala automação nesta máquina (motor, vigia,
   sync, backup, etc.). Tray = única UI visível; qualquer outra UI/aviso só com ordem
   expressa do NMarlon.

## Referência de implementação

- `2.1 - Industries Flow/motor/rodar_oculto.vbs` — lançador oculto para scripts
  PowerShell (`wscript.exe //B //Nologo ...`).
- `2.1 - Industries Flow/motor/instalar_tarefas.ps1` — `-AtLogOn -User`, verificação das
  3 tarefas, tarefas PowerShell via `wscript.exe` + VBS.
- `2.1 - Industries Flow/motor/watchdog.ps1` — caminho do `despachante.py` citado no
  `Start-Process`, log de sucesso/falha com pid/exit.
- `2.1 - Industries Flow/DOCS/MOTOR-CUTOVER.md` — runbook e verificação "sem janela".
