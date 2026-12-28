# IF-20261228-002 — relato: nenhum prompt/console na tela (CREATE_NO_WINDOW + auditor) — 1 tarefa bloqueada por ACL

## RESULTADO
CONCLUIDO COM PENDENCIA EXTERNA — causa do console medidida e fechada na fonte: `git.exe` chamado por pythonw/daemon sem `CREATE_NO_WINDOW` (fiscal_lib.run_git e motor/config.rodar_git) abria janela de console; corrigido nos 3 repos do fluxo + scripts do 2-Gestor; auditor determinístico `varrer_janelas.py` criado (exit 2 quando acha visivel-capaz); tarefa `AgendadorToDo-KeepAlive` trocada de `python.exe` para `pythonw.exe`. Resta 1 fonte visivel-capaz, bloqueada por ACL: tarefa `OpenCode Mobile - Iniciar` (AtLogOn, powershell direto) — `Marlon` tem só Read; Administradores tem Write; sessão não é elevada (UAC seria janela visível) → pendente do NMarlon com comando pronto.

## status
CONCLUIDO PARCIAL — 1 item bloqueado por permissão (tarefa OpenCode Mobile - Iniciar).

## arquivos_alterados
- `2.3 - Fiscal` `0416a57` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261228-002`): `scripts/fiscal_lib.py` (+9: `_kwargs_sem_janela()` → `creationflags=subprocess.CREATE_NO_WINDOW` em `nt`; aplicado em `_git_executavel` e `run_git`).
- `2.1 - Industries Flow` `22a5998` (OPENCODE-WORKSPACE): `motor/config.py` (`rodar_git`), `motor/despachante.py`, `motor/intake.py`, `motor/observador.py`, `motor/checar.py` (subprocessos com flag), `motor/ESPEC.md` (+1 linha §19).
- `2-Gestor` `40a2f6a` (OPENCODE-WORKSPACE): `scripts/varrer_janelas.py` (novo, 447 linhas), `scripts/testes/test_varrer_janelas.py` (novo, 177), `scripts/vigia_despacho.py`, `scripts/auto_recuperacao.py`, `scripts/cron-disparar.py`, `DOCS/03-ERROS-E-APRENDIZADOS.md` (E-086).
- `2-Gestor` `becddea` (GESTOR-IF): brief (registrado seq 781).
- Sistema (fora de repo): tarefa `AgendadorToDo-KeepAlive` → `pythonw.exe` (args iguais).

## comandos_executados
- OpenCode (1 rodada, `oc-brief -Dir "2.1 - Industries Flow"`, exit 0, free): edits + commits acima; log `logs/oc-certificar-sem-prompt.log`: `Ran 7 tests`, `Ran 15 tests`, `Ran 2 tests`, `Ran 53 tests` (OK).
- Gestor: suíte motor (12 módulos) `Ran 63 tests in 10.250s OK`; 2-Gestor `test_varrer_janelas+test_vigia_despacho+test_cron_disparar+test_auto_recuperacao` `Ran 53 tests in 95.803s OK`; `python scripts/varrer_janelas.py` → exit 2, `visivel_capaz=1`; `scratch/prova_janelas.py` (watcher EnumWindows, 5 cenários, RESULTADO OK); `scratch/fix_tarefas_janela.ps1` → tarefa 1 ok, tarefa 2 `Acesso negado` (Set-ScheduledTask 0x80070005; COM RegisterTaskDefinition idem; `schtasks /Change /DISABLE` idem).

## evidencia
- Auditor: `\OpenCode Mobile - Iniciar | Ready | visivel-capaz | powershell direto (WindowStyle Hidden nao basta; use wscript+rodar_oculto.vbs)`; `\AgendadorToDo-KeepAlive | Ready | oculto | pythonw.exe (sem console)`; `IF-Motor`, `IF-Motor-Watchdog`/`Tray` (wscript //B), `IndustriesFlow-*`, `HermesBackupTerabox` = oculto; `visivel_capaz=1`.
- Prova viva (janelas): (a) pythonw → git.exe SEM flag: 4 janelas `CASCADIA_HOSTING_WINDOW_CLASS` (título `C:\Program Files\Git\cmd\git.exe`) — a "plump"; (b) mesmo com `CREATE_NO_WINDOW`: 0; (c) `fiscal_lib.run_git` ATUAL: 0; (d) `fiscal_lib.run_git` ANTIGO (`git show 0b90272`): 4 janelas; (e) `motor.config.rodar_git` ATUAL: 0. RESULTADO: OK.
- Bloqueio: ACL `C:\Windows\System32\Tasks\OpenCode Mobile - Iniciar`: `DESKTOP-P05PR2E\Marlon Read, Synchronize`; `BUILTIN\Administradores FullControl`; `admin=False`. Comando para o NMarlon (PowerShell elevado): `$a = New-ScheduledTaskAction -Execute 'C:\WINDOWS\System32\wscript.exe' -Argument '//B //Nologo "C:\MarlonScripts\2.1 - Industries Flow\motor\rodar_oculto.vbs" "<ps1 do OpenCode Mobile>" -SoServidor -NoPause'; Set-ScheduledTask -TaskName 'OpenCode Mobile - Iniciar' -Action $a` (depois: `varrer_janelas.py` → exit 0).
- `git log` por repo: `0416a57` (2.3), `22a5998` (2.1), `40a2f6a` (2-Gestor) — todos `OPENCODE-WORKSPACE` + trailer.

## nao_testado
- Logon/reinicio real do Windows (sem reboot: prova por watcher de janelas nos cenários + auditor estático; `OpenCode Mobile - Iniciar` segue pendente).
- Restart do daemon após o fechamento (carrega `db2414e` da IF-001 e `22a5998`): fica para o adendo pós-fechamento.
- `varrer_janelas.py` usa heurística por nome de executável (GUI sem console) — falso-negativo possível de app GUI que crie console.

## riscos
- `OpenCode Mobile - Iniciar` continua podendo mostrar PowerShell no próximo logon até o NMarlon aplicar o comando.
- `varrer_janelas.py`: tarefas SoftLanding etc. saem `indeterminado` (sem executável no XML); não contam como visível-capaz.
- Mudanças de subprocess são conservadoras (só creationflags/kwargs); testes das suítes passaram.

## proximo_passo
- NMarlon (elevado) aplicar o `Set-ScheduledTask` da tarefa OpenCode ou autorizar; `varrer_janelas.py` deve sair exit 0.
- Gestor pós-fechamento: restart do daemon (pid de `heartbeat.json` → Stop-Process; watchdog sobe novo em ≤~85 s) para carregar `db2414e` (heartbeat blindado) + `22a5998`; conferir `loop iniciado pid=<novo>`, heartbeat fresco e janelas visíveis = 0.

## Delegacao
- OpenCode (1 rodada, free, exit 0): fix fiscal_lib (0416a57), fix motor (22a5998), auditor+script fixes+E-086 (40a2f6a).
- Gestor: brief (seq 781, becddea), correção da tarefa AgendadorToDo-KeepAlive (fora do repo), auditoria varrer_janelas, prova viva de janelas, bloqueio da tarefa OpenCode documentado, relato/fechamento.

## Perguntas do OpenCode
nenhuma

## Onde está registrado
`2.3 - Fiscal`: `scripts/fiscal_lib.py` (`0416a57`), ledger seq 769/770/771/772/780/781; `2.1`: `motor/config.py` etc. (`22a5998`), `motor/ESPEC.md`; `2-Gestor`: `scripts/varrer_janelas.py`, `scripts/testes/test_varrer_janelas.py`, `DOCS/03-ERROS-E-APRENDIZADOS.md` (E-086), `briefs/2026-12-28-certificar-sem-prompt-visivel.md`, logs `oc-certificar-sem-prompt.log`; scratch: `prova_janelas.py`, `fix_tarefas_janela.ps1`, `scan_janelas.ps1`.

Ordem: IF-20261228-002
