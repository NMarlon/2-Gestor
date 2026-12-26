# IF-20261226-005 — Motor e vigia: prazo e escalada para toda espera; prova viva com /goal (brief)

**order_id:** IF-20261226-005 · **Projeto:** IF
**Origem:** DEV via MegaMan 2026-12-26 09:12/09:15 (causa raiz do travamento + /goal do fluxo).
**Repos do despacho:** `C:\MarlonScripts\2.1 - Industries Flow` (base cc91c02), `C:\MarlonScripts\2-Gestor` (base 32b8109), `C:\MarlonScripts\2.3 - Fiscal` (base 9d8e193 — só o log/relatórios do fechamento, pelo gestor).
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; todo commit desta ordem leva, em linha própria, o trailer `Ordem: IF-20261226-005`. Sem push (falha_push do gestor). A execução roda numa sessão OpenCode nova criada pelo gestor com `/goal` ativo (meta em inglês com coleira: aceite, teto, parada) — cumpra este brief e pare ao aceite.

## PALAVRAS DO NMARLON (literal)

"PALAVRAS DO NMARLON (literal): \"Invertir. Até encontrar a causa raiz que não está que está fazendo com que ele não trabalhe.\" (2026-12-26 09:12) | \"faz um barra G O A L goal para que descubra como fazer esse fluxo ficar rodando\" (2026-12-26 09:15)"

## Contexto já verificado (não re-investigue)

Medido em 2026-12-26 13:09–13:30Z (motor ativo pid 2752; lane em IF-20261226-005 / PLANEJANDO):

- `motor/despachante.py` (2.1): `executar_uma_vez` = sincronizar → reconciliar → motivo_para_nao_despachar → claim → resolver_sessao → enviar_run → PLANEJANDO → registrar despacho. Na falha antes do aceite, o `_rollback(msg)` devolve a ordem a APROVADA e libera a lane — **sem limite de tentativas e sem backoff**: `motor/estado/despachante.log` mostra 12 recusas seguidas da IF-20261226-002 entre 12:48:08Z e 13:00:37Z ("falha antes do aceite: ... API_SERVER_KEY ausente"); `orders.tentativas=12` no flow.db. O ESPEC manda máx. 3 tentativas com backoff → ESCALADA (seções 3–5 e 8).
- `claim.reivindicar` grava `lane.lease_ate = agora + 5 min` (motor/claim.py:29), mas **ninguém renova nem confere o lease**. `TRAVADA` existe no ESPEC (liveness: aviso 10 min / TRAVADA 20 min; TRAVADA→estado anterior máx. 2, cooldown 15 min; →ESCALADA) e **não há implementação** (grep: só ESPEC e o comentário de claim.py).
- `motor/estado.py`: `orders(order_id, projeto, estado, gate, retomar_para, tentativas, criado_em, atualizado_em)` — `retomar_para` existe e nunca foi usado; `transicoes(seq, ts, order_id, de, para, ator, motivo, dados_sha256, hash, hash_anterior)` é o journal; `runs(order_id, tentativa, run_id, session_id, perfil, ultimo_status, ultima_atividade_em, msgs_antes)`; `lane(id=1, order_id, lease_ate, heartbeat_em)`.
- `rodar_loop` só chama `executar_tick` quando o mtime do ledger muda, chega wake ou é o primeiro ciclo; entre eventos fica só no heartbeat (10 s).
- Hermes `state.db` (perfil default): `C:\Users\Marlon\AppData\Local\hermes\state.db` (WAL; ler com `file:...?mode=ro`): `sessions(id, title, message_count, api_call_count, last_activity_at, ...)`, `messages(session_id, timestamp, ...)`, `session_turn_leases(conversation_id, holder, acquired_at, expires_at)`, `session_admissions(seq, admission_id, request_id, target_session_id, status, outcome, owner_epoch)` — `status='unknown'` é o 409 `unknown_execution` (ex.: seq 128, target api_1798219322_fe6287ec, título "Redesenho...", não é a sessão Gestor).
- `2-Gestor/scripts/auto_recuperacao.py` (1313 linhas; tarefa Windows `IndustriesFlow-AutoRecuperacao`, 5 min): `detectar_bloqueios` tem 3 blocos (`sessao_parada`, `hermes_fora`, `agents_soul`); `executar` grava escalação de 1 página em `logs/auto-recuperacao/`; estado em `logs/auto-recuperacao-estado.json`; args `--hermes-home`, `--limite-min`, `--now`, `--json`, `--dry-run`, `--order`; testes `2-Gestor/scripts/testes/test_auto_recuperacao.py` → 10 testes, ~25 s.
- Suíte do motor hoje: `python -m unittest discover -s motor/testes -p "test_*.py"` → **Ran 39 tests OK**. `git status` de 2.1 tem lixo fora do escopo (`2-Gestor/`, `2.3 - Fiscal/` copiados, `motor/estado/`, `flow.db*`, `.gitignore` modificado, `__pycache__`) — **não commitar**.
- Caso real da causa raiz (26/12 03:04:40→09:37:28): sessão Hermes em turno `api_server` presa 6 h 32 min esperando approval interno (`approvals.timeout: 999999`), lease/atividade renovando, mensagens e tokens estáticos; nenhum vigia viu (o `vigia_despacho` está desabilitado; o cron 15 min pausado). `approvals.timeout` já foi para 300 pelo MegaMan.
- `2-Gestor/DOCS/09-GOAL-OPENCODE.md`: como acionar o `/goal` pela API do OpenCode (`POST /api/session/<sid>/command` com `{"name":"goal","text":"<objective>"}`) e a coleira obrigatória. Teto vigente: 120% neste mês (exceção seq 481, até 2027-01-01T02:59:59Z).

## Escopo único

Três peças + docs. Nada além disso.

### Peça A — `2.1 - Industries Flow/motor/despachante.py`: despacho com prazo (3 tentativas + backoff → ESCALADA)

1. Constantes de módulo: `MAX_TENTATIVAS_DESPACHO = 3` e `BACKOFF_DESPACHO_SEG = (60, 120)` (após a 1ª falha antes do aceite esperar 60 s; após a 2ª, 120 s).
2. Em `executar_uma_vez`, no caminho de falha antes do aceite (`_rollback(msg)` atual):
   - `tentativa < 3`: como hoje, `estado.liberar_lane` + `estado.transitar(..., "APROVADA", "despachante", msg, ts=agora)`;
   - `tentativa >= 3`: **não** volta para APROVADA; `estado.liberar_lane(db, oid)` e `estado.transitar(db, oid, "ESCALADA", "despachante", f"despacho: {tentativa} falhas antes do aceite: {msg}", ts=agora)`; devolver resultado coerente (motivo contendo "ESCALADA").
3. Backoff em `motivo_para_nao_despachar`: quando existir ordem do DB em APROVADA com `tentativas > 0` e `agora < atualizado_em + BACKOFF_DESPACHO_SEG[min(tentativas, 2) - 1]`, devolver `backoff: <order_id> aguarda ate <ISO UTC>`; fora da janela a ordem volta a ser candidata normal. `--simular` continua sem gravar nada (só lê o DB se existir).
4. Não mudar: janela/domingo, pausa, gate, teto, claim, envelope, reconciliação; `--simular` sem efeito.

### Peça B — `motor/liveness.py` (novo) + hooks: liveness 10/20 min → TRAVADA → 2 recuperações/15 min → ESCALADA

5. Novo módulo `motor/liveness.py` (stdlib, sem rede, somente leitura do `state.db` do Hermes):
   - Constantes: `AVISO_MIN = 10`, `TRAVADA_MIN = 20`, `RECUPERACAO_COOLDOWN_MIN = 15`, `MAX_RECUPERACOES = 2`.
   - `testemunha(db_path, order_id, hermes_home=None) -> dict`: digest de progresso = (`runs.session_id` + `runs.ultimo_status` da tentativa mais recente da ordem no flow.db) + (`sessions.message_count`, `sessions.api_call_count`, `MAX(messages.timestamp)` da sessão no `state.db` ro) + (último `seq` do ledger para a ordem). Sem `state.db`/sessão: campos `None` (`nao_medido`), nunca exceção.
   - `avaliar(db_path, log_path, estado_dir, agora=None, hermes_home=None) -> list[dict]`: para a ordem ativa (lane / `PLANEJANDO|EXECUTANDO|FECHANDO`), compara o digest com o snapshot persistido em `estado_dir/liveness.json` (escrita atômica):
     - digest mudou → `ultimo_progresso_em = agora`, zera aviso;
     - sem progresso ≥ 20 min → `estado.transitar(..., "TRAVADA", "despachante", "liveness: sem progresso <N> min")` gravando `orders.retomar_para` = estado anterior; mantém a lane;
     - sem progresso ≥ 10 min (e < 20) → 1 incidente `incidentes.registrar(estado_dir, "liveness_aviso", "<order_id>: sem progresso ha <N> min; estado=<estado>")` por episódio (flag no snapshot).
   - Em `TRAVADA`: `recuperacoes` = nº de transições do journal com `de='TRAVADA'` e `para != 'ESCALADA'` da ordem; `travada_em` = ts da última transição para TRAVADA. Se `recuperacoes >= 2` → `estado.transitar(..., "ESCALADA", "despachante", "liveness: 2 recuperacoes sem progresso")` + `estado.liberar_lane`; senão, se `agora - travada_em >= 15 min` → `estado.transitar(..., retomar_para, "despachante", f"liveness: recuperacao {recuperacoes+1}/2 apos 15 min")` e reinicia o snapshot (`ultimo_progresso_em = agora`).
   - `estado.transitar` ganha parâmetro opcional `retomar_para: str | None = None` (grava `orders.retomar_para` na mesma transação) — ou helper equivalente; assinatura atual dos chamadores não quebra.
6. Hooks em `motor/despachante.py`:
   - `executar_uma_vez` (não-simular): `liveness.avaliar(db, log, estado_dir or estado_padrao(), agora)` logo após `reconciliar(...)`; parâmetro novo opcional `estado_dir=None`. Em `--simular` não roda.
   - `rodar_loop`: além do tick por mtime/wake, chama `liveness.avaliar` a cada ~30 s (timer próprio, `try/except` que só loga e nunca derruba o loop).

### Peça C — `2-Gestor/scripts/auto_recuperacao.py`: vigia determinístico de sessão viva (`sessao_presa`) e `unknown_execution`

7. Dois blocos novos em `detectar_bloqueios` + `executar` (mesmo padrão dos atuais; leitura **somente leitura** do `state.db` via `file:...?mode=ro`; nunca matar processo, nunca reenviar ordem, nunca escrever no `state.db`):
   - `sessao_presa`: sessão com lease vivo em `session_turn_leases` (`expires_at` no futuro e `holder` com `pid=<n>` de processo vivo) cujos `sessions.message_count` e `sessions.api_call_count` não mudaram entre duas leituras consecutivas (snapshot por `session_id` em `logs/auto-recuperacao-estado.json`) e cuja última mensagem (`MAX(messages.timestamp)`) é mais velha que `--limite-preso-min` (default 10 min). Evidência: `session_id`, `holder`, idade da última mensagem, contadores. `detectar --json` devolve `{"bloqueios":[{"tipo":"sessao_presa","order_id":...,"projeto":...,"evidencia":...}]}`.
   - `unknown_execution`: `session_admissions` com `status='unknown'` (o 409 que bloqueia novos runs da sessão); evidência `seq`, `admission_id`, `target_session_id`, `owner_epoch`. Reportar só sessões relevantes ao fluxo: `sessions.title='Gestor'` ou sessão com lease vivo; ignorar sessões mortas/arquivadas antigas.
   - `executar`: grava escalação de 1 página ao MegaMan em `logs/auto-recuperacao/escalacao-sessao_presa-<session_id>-<ts>.md` / `escalacao-unknown_execution-<session_id>-<ts>.md` + journal/estado, cooldown 60 min por sessão (não repetir a cada 5 min), `--dry-run` não grava, domingo local sem ação. Para `unknown_execution`, a escalação diz a saída: `/discard` na sessão é decisão do MegaMan — não fazer sozinho.
8. `2-Gestor/scripts/testes/test_auto_recuperacao.py`: testes novos por subprocesso com `state.db` sintético em `tempfile` (sessão presa com lease renovado e contadores estáticos; sessão com contadores mudando não é presa; cooldown; `--dry-run`; unknown_execution detecta e some quando o status muda; sessão antiga/arquivada ignorada). Manter os 10 testes atuais verdes.

### Peça D — Docs e commits

9. `2-Gestor/DOCS/13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md` (novo, canônico, PT-BR): regra "toda espera tem prazo e escalada; nada de sessão dormindo sem dono". Conteúdo mínimo: caso medido (03:04:40→09:37:28; approvals.timeout 999999→300; 6 h 32 min parada; lease renovando); regra 1 `approvals.timeout` nunca acima de 600 s (vigente 300 s); regra 2 em `api_server` não-streaming não se edita `AGENTS.md`/`SOUL.md` pela ferramenta do Hermes (só via brief ao OpenCode; editar AGENTS.md por último); regra 3 todo processo em background tem dono e coletor com prazo (`process_manage wait` ≤120 s); regra 4 vigia de sessão presa e `unknown_execution` (`auto_recuperacao.py` blocos `sessao_presa`/`unknown_execution`) escala ao MegaMan sem matar nem reenviar; regra 5 motor: despacho máx. 3 tentativas com backoff → ESCALADA; liveness 10/20 min → TRAVADA → 2 recuperações/15 min → ESCALADA; regra 6 domingo nada roda; escalação é 1 página ao MegaMan; registro do que foi medido.
10. Ponteiros: `2-Gestor/DOCS/00-INDICE.md` (linha do 13), `2.1 - Industries Flow/RESUMO-1-PAGINA.md` (1 linha), `2.1 - Industries Flow/REGRAS.md` (regra 27 curta), `2-Gestor/AGENTS.md` (bloco curto apontando o 13). `motor/ESPEC.md`: nota da entrega (despacho 3+backoff; liveness 10/20/15/2; `retomar_para` usado; `liveness.json`). `2.1 - Industries Flow/DOCS/AUTO-RECUPERACAO.md`: linhas dos 2 blocos novos.
11. Commits: `2.1` (caminhos: `motor/despachante.py`, `motor/estado.py`, `motor/liveness.py`, `motor/testes/test_fase7_prazos.py`, `motor/ESPEC.md`, `RESUMO-1-PAGINA.md`, `REGRAS.md`, `DOCS/AUTO-RECUPERACAO.md`) e `2-Gestor` (`scripts/auto_recuperacao.py`, `scripts/testes/test_auto_recuperacao.py`, `DOCS/13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md`, `DOCS/00-INDICE.md`, `AGENTS.md`) — rodar `bash C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh OPENCODE-WORKSPACE -m "<assunto>" -m "Ordem: IF-20261226-005" -- <caminhos>` do cwd do repo (identidade OPENCODE-WORKSPACE; sem push).

## Proibido

- Tocar `2.3 - Fiscal` (log/relatórios são do fechamento), `log/industries-flow.jsonl`; `motor/flow.db` e `motor/estado/` (runtime); tarefas agendadas; config Hermes; `state.db` (só leitura); os diretórios `2.1 - Industries Flow/2-Gestor/` e `2.1 - Industries Flow/2.3 - Fiscal/` (cópias não versionadas); `2-Gestor/DOCS/HAIFBE-ERROS-E-APRENDIZADOS.md`; os testes `motor/testes/test_fase*.py` existentes (só acrescentar arquivo novo).
- `git add -A`, `git add .`, `commit -a`, amend, rebase, push, force; usar identidade do DEV; editar brief/relato registrados; imprimir segredos; instalar/parar tarefa ou processo; matar sessão; escrever no `state.db`; descartar admissions; `hermes -p ... -z`; mexer em `approvals.*`; dependência não stdlib.

## Critério de aceite (verificável)

1. `cd "C:/MarlonScripts/2.1 - Industries Flow" && python -m unittest discover -s motor/testes -p "test_*.py" -v` → `Ran >= 45 tests ... OK` (39 atuais + novos), colar a última linha.
2. `cd "C:/MarlonScripts/2-Gestor" && python scripts/testes/test_auto_recuperacao.py -v` → `Ran >= 14 tests ... OK`, colar a última linha.
3. `cd "C:/MarlonScripts/2.1 - Industries Flow" && python -m motor.despachante --uma-vez --simular` → exit 0 com JSON `resultado` (colar).
4. Cenários cobertos pelos testes novos (colar nomes): 3 falhas → ESCALADA + lane livre; backoff bloqueia antes do prazo e libera depois; liveness avisa em 10 min, trava em 20 min, recupera 2× a cada 15 min e escala; progresso (message_count crescendo) não trava; `sessao_presa` e `unknown_execution` detectados no vigia.
5. `git show --stat HEAD` de cada repo → commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-005`; `git status --short` sem arquivo novo fora do escopo.
6. Docs: `13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md` presente com as 6 regras; ponteiros em `00-INDICE.md`, `RESUMO-1-PAGINA.md`, `REGRAS.md` (regra 27) e `AGENTS.md`; `motor/ESPEC.md` com a nota.
7. Prova viva do `/goal`: o gestor disparou o goal na sessão OpenCode desta ordem (session_id no kv do opencode.db); o executor informa no retorno o session_id da sessão e o aceite; o gestor confere `status=complete`, `rounds>=1`.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou; sem inventar número. Se precisar de decisão do gestor, escreva no texto final uma linha começando por `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-005
