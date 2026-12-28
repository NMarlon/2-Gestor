# IF-20261228-002 — adendo do veredito (sem_achado), restart do daemon (01+02) e pendência da tarefa OpenCode

- **order_id:** IF-20261228-002 · **Projeto:** IF · repos: `2.1` (22a5998), `2.3` (0416a57), `2-Gestor` (40a2f6a).
- **Veredito:** seq 787 · `sem_achado` · `pausa=false` · hash `27d16ff1e1d833a970a585d0b9cf1bfdb224981c91d49c3857e223f90a254742` · `nao_verificado`: F11 (2.3 sem remoto) · `fora_de_escopo`: 2 · relatório `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-28T034001Z-IF-20261228-002.md`.
- **pre-averiguar:** `ordem=true brief=true brief_antes_do_primeiro_commit=true sessao_opencode=1 commits_com_trailer=5 relato=true prova_de_uso=2`; `perguntas=0 achados=0` exit 0.
- `fila_livre` seq 788 (03:40:08Z), `proxima: null` (sem próxima aprovada — 016 segue com gate).

## Restart do daemon pós-fechamento (prova viva pedida na IF-20261228-001 e nesta)

Lane livre (status `em_execucao: []`, `pausa: false`) → `Stop-Process -Id 10580 -Force` (cmdline conferida `pythonw -m motor.despachante --loop --ativo`) → watchdog subiu **pid 30100** às 03:42:02Z:
- `despachante.log`: `2026-12-28T03:42:02Z loop iniciado pid=30100 porta=8781 ativo=True`; `retomada: detectar deve_retomar=True motivo=daemon reiniciado: pid 10580 -> 30100`; `retomada: lane livre`.
- `heartbeat.json`: `{"ts":"2026-12-28T03:42:06Z","pid":30100,"ativo":true,...}` e renovando a cada 10 s (03:42:26Z observado).
- `MainWindowHandle` do pid novo = 0; janelas console visíveis na máquina = 0.
- Código novo em memória: `db2414e` (heartbeat blindado, IF-20261228-001) + `22a5998` (CREATE_NO_WINDOW, IF-20261228-002). As duas pendências de restart ficam resolvidas por aqui.

## Pendência do NMarlon — tarefa `OpenCode Mobile - Iniciar` (ACL)

`varrer_janelas.py` continua `visivel_capaz=1`: `\OpenCode Mobile - Iniciar | Ready | visivel-capaz | powershell direto (WindowStyle Hidden nao basta)` (AtLogOn; rodou no último logon 25/12 22:03). Tentativas de correção: `Set-ScheduledTask` → `Acesso negado` (0x80070005); COM `RegisterTaskDefinition` → `E_ACCESSDENIED`; `schtasks /Change /DISABLE` → `Acesso negado`. ACL de `C:\Windows\System32\Tasks\OpenCode Mobile - Iniciar`: `DESKTOP-P05PR2E\Marlon Read, Synchronize`; `BUILTIN\Administradores FullControl`; sessão atual `admin=False` (UAC seria janela visível → proibido). **Comando pronto (PowerShell elevado)**:
```
$a = New-ScheduledTaskAction -Execute 'C:\WINDOWS\System32\wscript.exe' -Argument '//B //Nologo "C:\MarlonScripts\2.1 - Industries Flow\motor\rodar_oculto.vbs" "<ps1 do OpenCode Mobile>" -SoServidor -NoPause'
Set-ScheduledTask -TaskName 'OpenCode Mobile - Iniciar' -Action $a
```
(ou: `Disable-ScheduledTask -TaskName 'OpenCode Mobile - Iniciar'` se não usar mais). Depois: `python "C:/MarlonScripts/2-Gestor/scripts/varrer_janelas.py"` deve sair exit 0.

Já corrigido por mim (ACL permitia): `\AgendadorToDo-KeepAlive` → `pythonw.exe` (semanais, domingo 12:00; rodou 27/12 12:00 com python.exe).

Ordem: IF-20261228-002
