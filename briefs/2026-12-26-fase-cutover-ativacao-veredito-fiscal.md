# IF-20261225-015 — Cutover do motor (ativação): veredito do Fiscal (adendo)

- **order_id:** IF-20261225-015 · **Projeto:** IF · **Fechamento:** seq 573, `2026-12-26T06:01:00Z` (03:01 BRT)
- **Relato registrado:** seq 570, `2026-12-26T06:00:58Z` — `PARCIAL` (cutover não concluído; ativação falhou).
- **Veredito do Fiscal:** seq 575, `2026-12-26T06:01:01Z`, `gravidade=sem_achado`, `pausa=false`, `achados=[]`; relatório `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-26T060101Z-IF-20261225-015.md`, hash `aa858fcd79d2234a2c575c0b7ddb693d59a482985f3dc688afdff5755acb4f40`.
- **Falhas de push registradas:** seq 571 (`2.1 - Industries Flow`, ahead 9) e seq 572 (`2-Gestor`, ahead 27) — guarda de sessão unattended; pendente do NMarlon.
- **fila_livre:** seq 576, `2026-12-26T06:01:08Z`.
- **Estado após fechar:** `status --projeto IF` → `pausa=false`, `em_execucao=[]`, `IF-20261225-015` concluída.

## Causa medida da falha de ativação

1. `instalar_tarefas.ps1`: `New-ScheduledTaskTrigger -AtLogOn` sem `-User` devolve `Acesso negado`; com `$ErrorActionPreference='SilentlyContinue'` o erro foi engolido e só `IF-Motor-Watchdog` (gatilho `-Once` com repetição) foi registrado; o script ainda imprimiu "Tarefas criadas".
2. `watchdog.ps1`: `Start-Process -ArgumentList @($despachante, '--loop', '--ativo')` não põe aspas no caminho com espaço — o `pythonw` recebe `C:\MarlonScripts\2.1` como script e morre; 87 tiques de 1 min (`watchdog.log`) sem motor vivo, heartbeat parado em `2026-12-25T23:55:46Z`.
3. A tarefa do watchdog roda `powershell.exe` em sessão interativa a cada 1 min: um console visível abre a cada tique — o "CMD" que o NMarlon viu e que o fez pausar, reiniciar o PC e desativar as tarefas.

## Encaminhamento

A correção da fonte (instalador com `-User`, erro não engolido, verificação das 3 tarefas, lançador oculto via `wscript.exe`/VBS para as tarefas PowerShell; watchdog com aspas e confirmação do processo) e a conclusão do cutover oculto vão em ordem de correção do mesmo projeto, com a regra de "nenhum console visível" escrita onde os agentes leem.

Ordem: IF-20261225-015
