# IF-20261228-002 — Certificar que nenhum prompt/console aparece na tela do NMarlon (fechar as janelas na fonte)

**order_id:** IF-20261228-002 · **Projeto:** IF · **Repos do despacho:** `2.1 - Industries Flow`, `2-Gestor`, `2.3 - Fiscal` (bases do despacho seq 780: 2-Gestor `411fd2d`, 2.1 `db2414e`, 2.3 `5884ff4`).
**Origem:** MegaMan (vigia) 2026-12-28 00:13, posição 27.5; ordem do NMarlon 2026-12-26 23:56. **Executor:** OpenCode (`OPENCODE-WORKSPACE`), trailer `Ordem: IF-20261228-002`, sem push.

## PALAVRAS DO NMARLON (letra por letra, 2026-12-26 23:56)
"Lembrando aconteceu hoje de aparecer aquele plump de comando muito ruim Quero aqui certifique-se que não vai ter nenhum prompt de comando aparecendo pode adicionar isso na fila também."

## Contexto já verificado (não re-investigue) — achados do gestor em 28/12 00:20–00:40

1. **Causa provável do "plump de comando" no fluxo:** o daemon do motor roda como `pythonw.exe` (sem console). Ele chama `despachante.py`/`fiscal.py` via `sys.executable` (pythonw — sem janela), mas lá dentro `2.3 - Fiscal/scripts/fiscal_lib.py::run_git` (e `_git_executavel`) executam **`git.exe`** (app de console) com `subprocess.run([...])` **sem `creationflags=subprocess.CREATE_NO_WINDOW`** → no Windows um filho console criado por pai sem console **abre uma janela de console visível**. `motor/config.py::rodar_git` (motor/config.py:73) tem o mesmo defeito. Em 26/12 houve despachos/auditorias (`despachar`/`fechar` → vários `git rev-parse/status/...`), cada um podendo piscar console.
2. Outros `subprocess.run` do fluxo: `2.1` `motor/despachante.py` (~201 `_teto_real`, ~377 `_registrar_real`), `motor/intake.py` (~74), `motor/observador.py` (~72), `motor/checar.py` (~189) — usam `sys.executable` (pythonw → sem janela), mas devem receber o flag por segurança. `2-Gestor/scripts/vigia_despacho.py` (~94), `auto_recuperacao.py` (~332 `rodar_cmd`), `cron-disparar.py` (~164, ~512) idem. `Site/scripts/sincronizar_fila_estado.py` e `certificacao_eficiencia.py` também usam `sys.executable` — não tocar no Site (fora do despacho).
3. **Tarefas agendadas (medidas):** `IF-Motor`=pythonw ok; `IF-Motor-Watchdog`/`IF-Motor-Tray`=wscript+wrapper `motor\rodar_oculto.vbs` ok; `HermesBackupTerabox`, `IndustriesFlow-*`=pythonw ok; `Hermes Mobile`/`PainelHermes-*`/`VigiaP06`=Disabled. **Problemas:** `\AgendadorToDo-KeepAlive` (Ready, domingos 12:00, `.venv\Scripts\python.exe` → console) e `\OpenCode Mobile - Iniciar` (Ready, AtLogOn, `powershell.exe -NoProfile -WindowStyle Hidden` — pelo próprio `rodar_oculto.vbs` "WindowStyle Hidden sozinho NÃO basta": console aparece no logon). **O gestor corrige as duas tarefas (fora do brief)** — não mexa em tarefa agendada.
4. Startup: `Hermes_Gateway.vbs` e `TrayProjects.vbs` (wscript com Run …,0,False) ok; `liga-hotspot.ps1` é .ps1 solto (Windows não executa .ps1 do Startup; não é do fluxo) — só citar.
5. Regra: `2-Gestor/DOCS/12-REGRAS-OCULTAS-2026-12-26.md` (regra 26) e `motor/rodar_oculto.vbs` (cabeçalho explica o porquê). Não existe ainda auditor determinístico de "fonte de janela".

## Escopo único (só isto)

1. **`2.3 - Fiscal/scripts/fiscal_lib.py`**: helper `_kwargs_sem_janela()` → `{"creationflags": subprocess.CREATE_NO_WINDOW}` se `os.name == "nt"` (senão `{}`); aplicar em `_git_executavel` (~247) e `run_git` (~311), sem mexer em retorno/erros/`shell=False`/`capture_output`. `git` continua vindo de `git_exe()`.
2. **`2.1 - Industries Flow/motor/config.py::rodar_git`** (`~73`) e os 5 `subprocess.run` do motor listados no contexto 2 → `creationflags=subprocess.CREATE_NO_WINDOW` quando `os.name == "nt"` (helper em `config.py`, ex. `flags_sem_janela()`; imports locais ok). Nada mais no motor muda (loop/heartbeat/retomada intactos).
3. **`2-Gestor/scripts/vigia_despacho.py` (`rodar` ~94), `auto_recuperacao.py` (`rodar_cmd` ~332), `cron-disparar.py` (~164 e ~512)** → mesmo flag no Windows (não no `Popen` que já tem `DETACHED_PROCESS`, se for o mesmo). Se algum teste mockar `subprocess.run` e quebrar por kwarg a mais, ajuste o teste só para aceitar `**kwargs`.
4. **Auditor novo `2-Gestor/scripts/varrer_janelas.py`** (stdlib; `--json` opcional; exit 0 = nenhuma fonte visível-capaz, 2 = achou): coleta via `powershell -NoProfile -Command` (rodado com `CREATE_NO_WINDOW`) as tarefas não-Microsoft (`Get-ScheduledTask` → TaskName, TaskPath, State, Execute, Arguments), os `Run`/`RunOnce` de HKCU/HKLM, as pastas Startup (user/all) e o `cron/jobs.json` do Hermes; classifica cada entrada:
   - **oculto**: `pythonw.exe`, `wscript.exe` com `//B` (wrapper), `mshta`? não; executáveis GUI sem console;
   - **visivel-capaz**: `python.exe`, `cmd.exe`, `powershell.exe`/`pwsh.exe` direto (sem wrapper), `.bat`/`.cmd`, `wscript` sem `//B`, `.ps1` solto em Startup (anotar como "não executado pelo Windows" em vez de visivel-capaz), item `Disabled` não conta;
   - saída: tabela `nome | estado | classificação | motivo` + resumo `visivel_capaz=N`; allowlist opcional `--allow` só para relatório (não esconder achado).
   Testes `2-Gestor/scripts/testes/test_varrer_janelas.py` (unitários da função `classificar(tarefa)` com fixtures — sem tocar no sistema real).
5. **`2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`**: `## E-086 — console piscando na tela do NMarlon: git.exe/console chamado por pythonw sem CREATE_NO_WINDOW (2026-12-26)` (formato dos E-; citar fiscal_lib.run_git, motor/config.rodar_git, motivos; regra: todo subprocesso de console a partir de pythonw/daemon leva `creationflags=CREATE_NO_WINDOW`; tarefa agendada jamais usa python.exe nem powershell direto — só pythonw ou wscript+rodar_oculto.vbs). Último E atual = E-085 (novo = E-086).
6. **`motor/ESPEC.md`** (1 linha no §19): subprocessos de console do motor/fiscal rodam com `CREATE_NO_WINDOW` (regra 26 — nada visível).

## Fora do escopo (o gestor faz): mexer em tarefas agendadas (`AgendadorToDo-KeepAlive`, `OpenCode Mobile - Iniciar`), restart do daemon, prova viva de janela. NÃO rode `schtasks`, `Set-ScheduledTask`, `Start-ScheduledTask`, nem inicie o motor.

## Proibido

- Tocar `motor/flow.db`, `motor/estado/*` reais, Site, `2.1/motor/retomada.py`, `liveness.py`; mexer em tarefa agendada/registry; push; `git add -A`/`.`/`--amend`; janela/console visível (todos os seus subprocessos com CREATE_NO_WINDOW ou via `sys.executable` pythonw); imprimir segredo; inventar regra; rodar `test_fiscal.py` inteiro (é longo; rode só o teste novo/afetados: `python -m unittest scripts.test_fiscal.<Classe> -v` + `python -m py_compile scripts/fiscal_lib.py`); suíte do motor completa (`motor.testes.test_fase1_contrato ... test_fase9_heartbeat` módulo a módulo, ~15 s); 2-Gestor: `python -m unittest scripts.testes.test_varrer_janelas scripts.testes.test_vigia_despacho scripts.testes.test_cron_disparar scripts.testes.test_auto_recuperacao` (ajuste o path conforme o layout real de `scripts/testes`).

## Critério de aceite (verificável)

1. `git diff --stat` por repo: 2.3 só `scripts/fiscal_lib.py` (+~10); 2.1 só `motor/config.py`, `motor/despachante.py`, `motor/intake.py`, `motor/observador.py`, `motor/checar.py`, `motor/ESPEC.md` (+2 linhas); 2-Gestor só `scripts/varrer_janelas.py` (novo), `scripts/testes/test_varrer_janelas.py` (novo), `scripts/vigia_despacho.py`, `scripts/auto_recuperacao.py`, `scripts/cron-disparar.py`, `DOCS/03-ERROS-E-APRENDIZADOS.md`.
2. Testes: fiscal (teste/medido: `grep -n "CREATE_NO_WINDOW" scripts/fiscal_lib.py`), motor (suíte 63+ OK, colar `Ran N tests`), 2-Gestor (varrer_janelas + vigia_despacho + cron_disparar + auto_recuperacao OK, colar).
3. Rodar `python "C:/MarlonScripts/2-Gestor/scripts/varrer_janelas.py"` (do jeito que estiver) e colar a saída (esperado: apontar `AgendadorToDo-KeepAlive` e `OpenCode Mobile - Iniciar` como visível-capaz — o gestor corrige as tarefas; relatar o resto).
4. Commits `OPENCODE-WORKSPACE` + trailer em cada repo tocado; `git log` colado.

## Commits (sem push)

```
cd "C:/MarlonScripts/2.3 - Fiscal" && bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "fix(fiscal): subprocessos de console (git) com CREATE_NO_WINDOW" -m "Ordem: IF-20261228-002" -- scripts/fiscal_lib.py
cd "C:/MarlonScripts/2.1 - Industries Flow" && bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "fix(motor): subprocessos do motor/fiscal com CREATE_NO_WINDOW (nada visivel na tela)" -m "Ordem: IF-20261228-002" -- motor/config.py motor/despachante.py motor/intake.py motor/observador.py motor/checar.py motor/ESPEC.md
cd "C:/MarlonScripts/2-Gestor" && bash scripts/commit-agent.sh OPENCODE-WORKSPACE -m "feat(vigia): varrer_janelas.py (auditor de fontes de console visivel) + CREATE_NO_WINDOW nos scripts + E-086" -m "Ordem: IF-20261228-002" -- scripts/varrer_janelas.py scripts/testes/test_varrer_janelas.py scripts/vigia_despacho.py scripts/auto_recuperacao.py scripts/cron-disparar.py DOCS/03-ERROS-E-APRENDIZADOS.md
```

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (testes/saída do auditor), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`. Se faltar decidir algo: UMA linha `Decidir GESTOR-IF: ...` no fim; nenhuma pergunta aberta.

Ordem: IF-20261228-002
