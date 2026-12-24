# IF-20261223-016 — cron de disparo: madrugada liberada e job ligado (relato)

**order_id:** IF-20261223-016 · **Gestor:** GESTOR-IF · **Executor:** OpenCode (`OPENCODE-WORKSPACE`) · **Data:** 2026-12-23

## RESULTADO

Funcional. O `cron-disparar.py` deixou de ter janela 06:00–23:00: agora dispara **24h de segunda a sábado** e continua **pulando domingo** (`skip: domingo`). Decisão do NMarlon de 2026-12-23 21:15 ("Quero sim, com certeza. Libera de madrugada também."). Teto 8/dia, trava de duplicação por `em_execucao`, pausa/rio, mapa sem Gerente, JSONL e exit codes permanecem intactos. A doc `2.1\DOCS\CRON-DISPARO.md` foi atualizada com a decisão e o estado ATIVO. O job `39d8e987eb53` foi **LIGADO** (`hermes cron resume 39d8e987eb53`): aparece como `[active]`/`scheduled`, `enabled: true`, rodou o catch-up das execuções perdidas às 21:34:33 (exit ok) e registrou no JSONL do launcher `skip: ordem-em-andamento IF-20261223-016` (a trava de duplicação, não janela); próximo run 21:45. OpenCode fez edição do script/doc, testes e commits; GESTOR-IF registrou/despachou, verificou na fonte, ligou o job, relata e fecha.

## status

CONCLUIDO. Janela 24h seg–sáb provada por dry-run; domingo continua skip; teto 8/dia e demais travas intactos; job ativo e com execução real (catch-up) registrada no JSONL.

## arquivos_alterados

- `C:\MarlonScripts\2-Gestor`: `scripts\cron-disparar.py` (remove `JANELA_INICIO`/`JANELA_FIM` e o skip `fora-da-janela`; mantém `weekday() == 6`; docstring/exemplos atualizados; commit `f470a70`, OPENCODE-WORKSPACE), `briefs\2026-12-23-if-20261223-016-cron-disparo-madrugada.md` (brief, GESTOR-IF, `1559029`), este relato e o adendo do veredito (GESTOR-IF).
- `C:\MarlonScripts\2.1 - Industries Flow` (SEM remoto): `DOCS\CRON-DISPARO.md` (decisão de 2026-12-23 21:15, janela 24h seg–sáb, job ATIVO, testes e seção Fase B2 atualizados; commit `f794495`, OPENCODE-WORKSPACE).
- `C:\MarlonScripts\2.3 - Fiscal` (SEM remoto): `log\industries-flow.jsonl` e `relatorios\` (escritos pelos scripts no despacho/fechamento).
- Fora de repo: `C:\Users\Marlon\AppData\Local\hermes\cron\jobs.json` (job `39d8e987eb53` ativo), `cron\output\estado-disparo.jsonl` (linha nova de skip às 21:34:33), `cron\executions.db` (execução `b6b7374d498b4da3bc316a186125fe5f` completed). Launcher instalado `C:\Users\Marlon\AppData\Local\hermes\scripts\cron_disparo_industries.py` não mudou (diff vazio contra o versionado; não duplica a janela).

## comandos_executados

- `python scripts\despachante.py status --projeto IF` → `pausa:false`, `em_execucao:[]`, `proxima_aprovada:IF-20261221-001`
- `python scripts\despachante.py registrar-ordem --projeto IF --origem "DEV via MegaMan" --decisao "2026-12-23 21:15 NMarlon via MegaMan..." --descricao "..." --ator megaman` → `IF-20261223-016`
- `python scripts\despachante.py despachar --order IF-20261223-016 --repo "C:/MarlonScripts/2-Gestor" --repo "C:/MarlonScripts/2.1 - Industries Flow" --repo "C:/MarlonScripts/2.3 - Fiscal" --gestor GESTOR-IF --ator megaman`
- `python scripts\despachante.py brief --order IF-20261223-016 --arquivo "C:/MarlonScripts/2-Gestor/briefs/2026-12-23-if-20261223-016-cron-disparo-madrugada.md" --ator gestor`
- `bash scripts\commit-agent.sh GESTOR-IF -m "brief: ..." -m "Ordem: IF-20261223-016" -- briefs/2026-12-23-if-20261223-016-cron-disparo-madrugada.md` → `1559029`
- `powershell -File scripts\oc-brief.ps1 -Dir "C:/MarlonScripts/2-Gestor" -Brief <brief> -LogPath logs/oc-cron-madrugada.log -TimeoutSec 1800 -Detach` → exit 0; modelo `opencode/deepseek-v4.1-flash-free` (tentativa 2; `subq-savant-1.4-free` indisponível); commits `f470a70` (2-Gestor) e `f794495` (2.1)
- Testes: `python scripts\cron-disparar.py --dry-run ...` (sábado/domingo/madrugada/fixtures/teto; saídas em evidência)
- `hermes cron resume 39d8e987eb53` → `Resumed job ... 39d8e987eb53`; `hermes cron list` → `[active]`
- `"C:/Program Files/Git/cmd/git.exe" push origin master` (2-Gestor) → `5a3667a..f470a70 master -> master`, `rev-list --left-right --count origin/master...master` = `0 0` (após o push; warning de GCM sem efeito)
- `python scripts\despachante.py relato --order IF-20261223-016 --arquivo <este> --delegacao opencode --ator megaman`; commit/push; `python scripts\despachante.py fechar --order IF-20261223-016 --ator megaman`; commit Fiscal (log+relatório) e adendo do veredito no 2-Gestor/push.

## evidencia

- **Mudança no script (diff `f470a70`):** removidas as linhas `JANELA_INICIO = 6` / `JANELA_FIM = 23` e o bloco `if agora.hour >= JANELA_FIM or agora.hour < JANELA_INICIO: ... fora-da-janela`; mantido `if agora.weekday() == 6: ... skip domingo`. `ast.parse` OK; `grep -n "fora-da-janela\|JANELA" scripts/cron-disparar.py` → sem ocorrências.
- **Testes reais (gestor, 2026-12-23 21:32, Python do sistema; fixture = cópia do JSONL real até a seq 236, antes do despacho da 016):**
  - domingo: `--dry-run --simular-agora 2026-12-27T02:00` → `skip: domingo` (exit 0); `2026-12-27T10:00` → `skip: domingo`
  - madrugada de dia útil: `--simular-agora 2026-12-24T02:00 --despachante-log <copia-pre-016>` → `dry-run: dispararia IF-20261221-001 projeto=IF perfil=default` (exit 0; sem `fora-da-janela`)
  - segunda: `--simular-agora 2026-12-28T02:00 --despachante-log <copia>` → `dry-run: dispararia IF-20261221-001 projeto=IF perfil=default`
  - sábado: `--simular-agora 2026-12-26T02:00 --despachante-log <copia>` → `dry-run: dispararia IF-20261221-001 projeto=IF perfil=default`
  - 23:59 de dia útil: `--simular-agora 2026-12-24T23:59 --despachante-log <copia>` → `dry-run: dispararia IF-20261221-001 projeto=IF perfil=default`
  - status real (016 em execução), madrugada: `--simular-agora 2026-12-24T02:00` → `skip: ordem-em-andamento IF-20261223-016` (prova que não é janela e a trava de duplicação segue valendo)
  - teto diário: `--simular-agora 2026-12-24T12:00 --log-arquivo <teto8.jsonl> --despachante-log <copia>` → `skip: teto-diario`
- **Job ligado (fonte: `hermes cron list`, `cron/jobs.json`, `cron/executions.db`, `cron/output/estado-disparo.jsonl`):**
  - antes: `paused`, `enabled:false`; depois de `hermes cron resume 39d8e987eb53`: `[active]`, `state:"scheduled"`, `enabled:true`, `next_run_at:"2026-12-23T21:45:00-03:00"`.
  - o resume disparou um **catch-up real** das execuções perdidas: `last_run_at 2026-12-23T21:34:33.817663-03:00 ok`, execução `b6b7374d498b4da3bc316a186125fe5f` `completed`, dispatch `catch-up after missed fire: scheduled 18:30, ran 21:34:30` (`missed ×12 (collapsed into one catch-up run)`).
  - JSONL do launcher, linha nova: `{"acao": "skip", "motivo": "ordem-em-andamento IF-20261223-016", "order_id": "IF-20261223-016", "ts": "2026-12-23T21:34:33-03:00"}` — decisão real do job ativo na madrugada/noite, sem `fora-da-janela`.
- **Launcher instalado:** `diff scripts/cron_disparo_industries.py <HERMES_HOME>/scripts/cron_disparo_industries.py` → vazio.
- **Doc:** commit `f794495` em `2.1 - Industries Flow` (cabeçalho com Ordem 016/ATIVO, decisão literal citada, itens de janela/teto marcados DECIDIDOS, seção Fase B2 atualizada).
- **Git:** `2-Gestor` `f470a70` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261223-016`), push `origin/master` 0/0; `2.1 - Industries Flow` `f794495` (OPENCODE-WORKSPACE, trailer; **sem remoto**); `2.3 - Fiscal` **sem remoto** (log/relatório commitados pelo gestor com trailer após o fechamento).

## nao_testado

- Disparo real de uma sessão de gestor pelo cron em horário de madrugada: não forçado (não rodei `hermes cron run` para não abrir sessão real); a prova é o dry-run + o run real de catch-up às 21:34 que decidiu `skip: ordem-em-andamento`, sem motivo de janela.
- O próximo tick depois do fechamento desta ordem não foi observado nesta sessão (ver riscos).

## riscos

- **Pendentes legados no log do despachante:** `IF-20261221-001` (Fase 0 do Fiscal, aprovada, com brief/relato da era Gerente mas sem `despacho`/`fechamento` → aparece `pendente`) e `IF-20261223-010` (órfão/duplicata da posição 20.4, executada como `IF-20261223-011` em P-04). Com o job ATIVO, quando esta ordem fechar (`em_execucao` vazio) o próximo tick escolhe `IF-20261221-001` e abre sessão `default` com a ordem curta. Isso é o comportamento desenhado do cron (lê o status do despachante); a fila oficial é do MegaMan. Decisão do MegaMan/NMarlon: regularizar esses órfãos (fechar/pausar) ou aceitar o disparo.
- Teto 8/dia e trava global de um escritor continuam conservadores (custo real depende do modelo da sessão disparada).
- Perfil `IF→default` segue provisório (demais travas como estavam).
- Catch-up no resume: 12 ticks perdidos colapsaram em 1 execução (sem efeito colateral aqui porque a trava de duplicação barrou).

## proximo_passo

- MegaMan/NMarlon decidirem o destino de `IF-20261221-001` e `IF-20261223-010` na fila (com o job ativo e a fila livre, o próximo tick dispara o primeiro pendente); se não for para disparar, `hermes cron pause 39d8e987eb53` ou regularizar os registros.
- Job segue ativo `*/15`, janela 24h seg–sáb, domingo nunca, teto 8/dia.

## Delegacao

OpenCode (`OPENCODE-WORKSPACE`) executou a edição do `scripts/cron-disparar.py` e de `DOCS/CRON-DISPARO.md`, rodou os testes e fez os commits `f470a70` (2-Gestor) e `f794495` (2.1), em 1 execução do canal oficial `oc-brief.ps1 -Detach` (log `2-Gestor\logs\oc-cron-madrugada.log`, exit 0, modelo `opencode/deepseek-v4.1-flash-free`). GESTOR-IF leu regras/fontes, escreveu e registrou o brief, registrou/despachou a ordem, verificou na fonte (diff, testes de dry-run, `ast.parse`, `diff` do launcher), ligou o job (`hermes cron resume`), confere cron/JSONL, escreve este relato, registra relato/feche, adendo e commits de registro/push. Não delegado: brief, registro/despacho, `hermes cron resume`, verificação independente, relato, fechamento, adendo e commits do gestor/Fiscal. Nenhum `SOUL.md`/`AGENTS.md` tocado.

## Onde está registrado

- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` (`IF-20261223-016`, seq 236–238+)
- Brief: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-016-cron-disparo-madrugada.md`
- Relato: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-016-cron-disparo-madrugada-relatorio.md`
- Script: `C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py`; launcher `scripts\cron_disparo_industries.py`
- Doc: `C:\MarlonScripts\2.1 - Industries Flow\DOCS\CRON-DISPARO.md`
- Job: `39d8e987eb53` (`hermes cron list`) · log do launcher `C:\Users\Marlon\AppData\Local\hermes\cron\output\estado-disparo.jsonl`
- Log do OpenCode: `C:\MarlonScripts\2-Gestor\logs\oc-cron-madrugada.log` (ignorado pelo git)
