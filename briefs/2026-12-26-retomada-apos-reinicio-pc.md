# IF-20261226-013 — Retomada após reinício do PC (brief)

**order_id:** IF-20261226-013 · **Projeto:** IF (fluxo IF / motor, repo `2.1 - Industries Flow`)
**Origem:** fila aprovada pos. 39 (`retomada-apos-reinicio-pc`), aprovação NMarlon 2026-12-24 16:26 (depois do reinício daquele dia); registrada pelo vigia em 2026-12-26 18:16:54Z (seq 708), despachada pelo motor (seq 709).
**Repos do despacho:** `2-Gestor`, `2.1 - Industries Flow`, `2.3 - Fiscal`. **A entrega é no `2.1 - Industries Flow`** (brief/relato em 2-Gestor; ledger/veredito em 2.3).
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; commit com trailer `Ordem: IF-20261226-013`; sem push (gestor registra falha_push).

## PALAVRAS DO NMARLON
Não registradas na fila-estado — não inventar citação. Aprovação: NMarlon 2026-12-24 16:26.

## Descrição da ordem (literal do ledger)

"Retomada apos reinicio do PC: fluxo continua de onde parou (ordem interrompida retoma sem duplicar/perder). Escopo: o mecanismo de retomada apos reinicio do PC — ao voltar, o fluxo reconcilia o estado (motor/fila/sessao viva), retoma a ordem interrompida de onde parou e nao duplica nem perde ordem. Ambiguidade (nao da pra saber se a ordem rodou) escala em vez de redespachar as cegas. Limites: NAO reiniciar o PC do NMarlon nem matar processos dele p/ testar; prova em simulacao/ambiente isolado ou teste controlado que nao interrompa o trabalho dele; nenhum prompt/console visivel na tela dele (processo oculto, status por bandeja/painel); segredos fora de brief/relato/commit; teto OpenCode Go 120% em dezembro, 90% em janeiro. Aceitacao: mecanismo real provado (interrupcao simulada -> retomada sem duplicar/perder), evidencia, plano escrito antes de executar; gestor delega ao OpenCode tudo que for delegavel; commit sempre + push sempre (push bloqueado: relatar, nunca forcar outro caminho); relato curto com evidencia e certificacao de delegacao (quem executou o que)."

## Contexto já verificado (não re-investigue)

- Motor em `C:\MarlonScripts\2.1 - Industries Flow\motor\`; daemon real rodando agora (`heartbeat.json` pid 9548; código em memória é o de antes desta ordem). **Não matar, não reiniciar o daemon nem o PC** — o código novo vale no próximo start (watchdog/reinício).
- `motor/ESPEC.md` §8 já diz: "Reconciliação no boot após reboot/kill; nada de reenvio às cegas." — hoje **não implementado** de fato.
- `motor/despachante.py`: `sincronizar` (cria ordens do ledger no DB), `reconciliar` (avança estados pelo ledger: fechamento→CONCLUIDA+libera lane; relato→FECHANDO; brief→EXECUTANDO; APROVADA+despacho fora do motor→CONCLUIDA/ESCALADA), ciclo `executar_uma_vez`/`executar_tick`, loop `rodar_loop(porta, ativo, db_path, log_path, estado_dir, intervalo, heartbeat_intervalo, liveness_intervalo)` (threads: wake HTTP local; lê heartbeat anterior de `estado/heartbeat.json`; a cada 2 s tick se ledger mudou; `liveness.avaliar` a cada 30 s; heartbeat a cada 10 s). `--loop` sem `--ativo` é sombra (não pode gravar DB/ledger).
- Lacunas medidas (é isto que a ordem resolve):
  1. Reinício com ordem em `PLANEJANDO`/`EXECUTANDO`/`FECHANDO` (lane ocupada): nada avisa a sessão viva para continuar; o `liveness` só marca TRAVADA→recupera→ESCALADA (20 min / +15 min) e a ordem morre escalada sem retomar. O OpenCode/sessão interrompido no meio não recebe nudge.
  2. Reinício com ordem em `DESPACHANDO` (daemon morreu entre claim e aceite): `reconciliar` ignora DESPACHANDO; `liveness` ignora (ESTADOS_LIVENESS=(PLANEJANDO,EXECUTANDO,FECHANDO)); `motivo_para_nao_despachar` devolve "ordem em execucao: <id>" para sempre → **deadlock permanente** da lane.
  3. `claim.reivindicar` grava `lease_ate` de 5 min mas ninguém renova nem checa expiração — não usar lease como prova de reinício.
- Ferramentas existentes: `estado.py` (`inicializar`, `criar_ordem`, `transitar(db, oid, para, ator, motivo, ts=, retomar_para=)` — grava journal `transicoes` e permite `de==para`; `liberar_lane(db, oid=None)`; `listar_ordens`; `gravar_run`; `conectar`; `parse_agora`/`fmt_utc`; `TERMINAIS`), `incidentes.registrar(estado_dir, tipo, detalhe, agora=)` (JSONL), `ledger.ler_eventos(log)`/`despacho_existe`/`ordem_aberta`, `ponte.resolver_sessao(perfil)`/`ponte.enviar_run(perfil, session_id, texto, idem_key)`/`ponte.obter_status(perfil, run_id)`, `config.carregar_projetos()` (IF → `{"perfil":"default","gestor":"GESTOR-IF",...}`), `config.HERMES_HOME` (= `C:\Users\Marlon\AppData\Local\hermes`), `config.FLOW_DB`, `config.LOG_FISCAL`, `config.MOTOR_DIR`, `motor/estado/` (heartbeat.json, liveness.json, despachante.log, incidentes.jsonl, wake.token, ativado.flag).
- `flow.db`: `orders(order_id, projeto, estado, gate, retomar_para, tentativas, criado_em, atualizado_em)`, `lane(id=1, order_id, lease_ate, heartbeat_em)`, `transicoes(seq, ts, order_id, de, para, ator, motivo, ...)`, `runs(order_id, tentativa, run_id, session_id, perfil, ultimo_status, ultima_atividade_em, msgs_antes)`.
- `~/.hermes/state.db` (715 MB, `HERMES_HOME/state.db`): tabela `messages(id, session_id, role, content, ...)`; a mensagem do envelope começa com `ORDEM: <order_id>` e é `role='user'`.
- Suíte do motor hoje: **46 testes OK** (10 módulos `motor/testes/test_fase*.py`), rodados por módulo: `python -m unittest motor.testes.<modulo>` (a pasta `motor/testes` não tem `__init__.py`; `discover -s motor/testes` falha — use o laço: `for f in motor/testes/test_*.py; do python -m unittest motor.testes.$(basename $f .py); done`).

## Escopo único (repo `2.1 - Industries Flow`)

### A. Novo `motor/retomada.py` (stdlib apenas; sem rede própria — usa `ponte` injetável; determinístico com `agora`/`boot_em`/`pid` parametrizáveis; nunca imprime segredo)

Constantes: `BOOT_FILE="boot.json"`, `PENDENTE_FILE="retomada-pendente.json"`, `ATIVOS=("DESPACHANDO","PLANEJANDO","EXECUTANDO","FECHANDO","TRAVADA")`, `MAX_RETOMADAS=2`, `MAX_TENTATIVAS_ENVIO=10`, `VALIDADE_SEG=900`.

Funções (nomes/assinaturas exatamente assim; docstrings curtas):

1. `boot_time_utc() -> str | None`
   - Windows: `ctypes.windll.kernel32.GetTickCount64()` (ms de uptime) → `fmt_utc(now_utc() - timedelta(milliseconds=ticks))`; qualquer erro/`sys.platform != "win32"` → `None`.

2. `detectar(estado_dir, boot_em, pid=None) -> dict` → `{"deve_retomar": bool, "motivo": str}`
   - Lê `estado/boot.json` (escrito por `ao_iniciar`; formato `{"boot_em","pid","ts"}`) e `estado/heartbeat.json` (pid do daemon anterior). `pid` default `os.getpid()`.
   - Sem `boot.json` anterior: se há `heartbeat.json` com `pid` diferente → `{"deve_retomar": True, "motivo": "sem boot.json anterior; heartbeat de pid anterior"}`; senão `False` ("primeiro start sem heartbeat anterior").
   - Com `boot.json`: `boot_em` atual diferente de `prev["boot_em"]` (ambos presentes) → `True` ("reinicio do PC: boot A -> B"); senão `prev["pid"] != pid` → `True` ("daemon reiniciado: pid A -> B"); senão `False` ("mesmo boot e mesmo pid").

3. `ordem_ativa(db_path) -> dict | None`
   - Primeiro `lane.order_id` (join em `orders`); se vago, primeira ordem em `ATIVOS` (ordenar `atualizado_em DESC, order_id`); devolve `{"order_id","projeto","estado","tentativas","retomar_para"}`; DB ausente → `None`.

4. `_contar_retomadas(db_path, order_id) -> int` — `SELECT COUNT(*) FROM transicoes WHERE order_id=? AND ator='retomada'`.

5. `_prova_despacho(db_path, log_path, order_id, hermes_home=None) -> str | None` (só para ordem em `DESPACHANDO`)
   - (a) `runs`: última linha de `order_id` com `run_id` não vazio → `"run <run_id> tentativa <t>"`.
   - (b) ledger: evento `despacho` da ordem → `"ledger despacho seq <seq>"`.
   - (c) `state.db` do Hermes **somente leitura** (`sqlite3.connect(f"file:{p.as_posix()}?mode=ro", uri=True, timeout=5)` em `Path(hermes_home or config.HERMES_HOME)/"state.db"`): `SELECT id, content FROM messages WHERE role='user' ORDER BY id DESC LIMIT 200`; se algum `content` contiver `f"ORDEM: {order_id}"` → `"mensagem na sessao Hermes (msg <id>)"`.
   - Cada fonte em `try/except` (erro = fonte ignorada). Nada achado → `None`.

6. `_nota(order_id, projeto, estado, retomar_para=None) -> str` — texto curto (≤ 1.200 chars), pt-BR, começando por `[RETOMADA APOS REINICIO DO PC]`; dizer que NÃO é ordem nova, que o motor reconciliou estado/lane/sessão; mandar: (1) rodar `python motor/checar.py --order <id>` em `2.1 - Industries Flow` e ler brief/estado vivo; (2) conferir o que já está feito (git status/log dos repos, briefs, relatórios, commits com trailer `Ordem: <id>`) e continuar do ponto em que parou, sem repetir o que já está registrado nem reenviar despacho; (3) se não houver como saber se uma etapa rodou, registrar exceção/escalada em vez de refazer; (4) ao concluir, relato curto + fechamento pelo fluxo normal. Se `estado=="FECHANDO"`: dizer que o relato já está registrado e falta concluir o fechamento. Se `estado=="TRAVADA"`: dizer que o liveness travou e que a ordem volta para `retomar_para or "PLANEJANDO"`.

7. `ao_iniciar(db_path, log_path, estado_dir, agora=None, boot_em=None, pid=None, log_fn=None) -> dict`
   - `boot_em = boot_em if boot_em is not None else boot_time_utc()`; `det = detectar(est, boot_em, pid=pid)`; grava `boot.json` atômico (tmp + `os.replace`) `{"boot_em": boot_em, "pid": pid or os.getpid(), "ts": agora_iso}`; log via `log_fn` (default: nada).
   - `det["deve_retomar"]` falso → `{"acao":"nada","motivo":det["motivo"]}`.
   - Roda `from . import despachante; despachante.reconciliar(db_path, log_path, agora=agora)` (import tardio para evitar ciclo).
   - `ordem = ordem_ativa(db)`; `None` → log "retomada: lane livre" e `{"acao":"nada","motivo":"lane livre"}`.
   - `estado=="DESPACHANDO"`: `prova = _prova_despacho(...)`; se prova → `estado.transitar(db, oid, "PLANEJANDO", "retomada", f"retomada: despacho interrompido com prova ({prova})", ts=agora)` e segue (estado vira PLANEJANDO); se não → `estado.transitar(db, oid, "ESCALADA", "retomada", "retomada: despacho interrompido sem prova de aceite; ambiguidade - nao reenvia", ts=agora)`, `estado.liberar_lane(db, oid)`, `incidentes.registrar(est, "retomada_ambigua", f"{oid}: despacho interrompido apos reinicio sem prova de aceite; escalado sem reenviar", agora=agora)`, log e devolve `{"acao":"escalada","order_id":oid,"motivo":"ambiguidade no despacho"}`.
   - `st` em `("PLANEJANDO","EXECUTANDO","FECHANDO","TRAVADA")`: `n = _contar_retomadas(db, oid)`; se `n >= MAX_RETOMADAS` → `estado.transitar(db, oid, "ESCALADA", "retomada", "retomada: teto de 2 retomadas sem conclusao", ts=agora)`, `estado.liberar_lane(db, oid)`, `incidentes.registrar(est, "retomada_teto", f"{oid}: {n} retomadas apos reinicio sem conclusao; escalado", agora=agora)`, devolve `{"acao":"escalada","order_id":oid,"motivo":"teto de retomadas"}`.
   - Senão: `perfil = (config.carregar_projetos().get(projeto) or {}).get("perfil") or "default"`; `idem_key = f"{oid}#retomada{n+1}"`; grava `retomada-pendente.json` atômico `{"order_id","projeto","estado","perfil","idem_key","texto","tentativas":0,"criado_em":agora_iso,"boot_em":boot_em}`; log; devolve `{"acao":"pendente","order_id":oid,"estado":st,"idem_key":idem_key}`.
   - Nenhuma exceção pode escapar para derrubar o loop: em erro inesperado, log e devolve `{"acao":"erro","motivo":str(exc)}` (try/except no corpo, registrando incidente `retomada_erro`).

8. `tentar_enviar(db_path, log_path, estado_dir, api=None, agora=None, log_fn=None) -> dict`
   - Lê `retomada-pendente.json`; ausente/inválido → `{"acao":"nada"}`.
   - Idade (`agora - criado_em`) > `VALIDADE_SEG` → `incidentes.registrar(est, "retomada_expirada", f"{oid}: pendente expirou sem envio")`, remove o pendente, `{"acao":"expirada"}`.
   - `tentativas >= MAX_TENTATIVAS_ENVIO` → incidente `"retomada_falhou"`, remove pendente, `{"acao":"desistiu"}`.
   - Ordem terminal (`estado.TERMINAIS`) ou em `ESCALADA` ou sumiu → remove pendente, `{"acao":"nada","motivo":"ordem terminal"}`.
   - `api = api or ponte`; `session = api.resolver_sessao(perfil)`; `resp = api.enviar_run(perfil, session, texto, idem_key)`; em exceção: `tentativas += 1`, regrava o pendente atômico, log, `{"acao":"falhou","tentativas":n,"erro":str(exc)[:200]}` (sem registrar transição).
   - Sucesso (`run_id = resp.get("run_id")`; `session = resp.get("session_id") or session`): `estado.transitar(db, oid, <estado atual da ordem>, "retomada", f"retomada: nota enviada run {run_id} sessao {session} idem {idem_key}", ts=agora)`; remove o pendente; log; `{"acao":"enviada","order_id":oid,"run_id":run_id,"session_id":session,"idem_key":idem_key}`.

### B. `motor/despachante.py` — integração no loop (só no caminho `--loop --ativo`; NÃO mexer em `executar_uma_vez`/`executar_tick`/`--simular`/`--loop` sem `--ativo`)

- Importar `retomada` junto dos módulos do motor.
- Em `rodar_loop`, depois de ler o heartbeat anterior e antes do `while True` (e antes do `_append_log("loop iniciado…")` ou logo após):
```python
    if ativo:
        try:
            retomada.ao_iniciar(db, log, est, log_fn=lambda m: _append_log(est, m))
        except Exception as exc:  # noqa: BLE001 - retomada nunca derruba o loop
            _append_log(est, f"retomada erro: {exc}")
```
- Dentro do `while True:` (a cada volta, barato quando não há pendente):
```python
            if ativo:
                try:
                    retomada.tentar_enviar(db, log, est, log_fn=lambda m: _append_log(est, m))
                except Exception as exc:  # noqa: BLE001
                    _append_log(est, f"retomada erro: {exc}")
```
- Nada mais muda no arquivo (reconciliar/liveness/claim/despacho intactos).

### C. `motor/ESPEC.md` — 1 bullet em §8 (Regras), sem reescrever o resto:

"- **Retomada no boot** (`motor/retomada.py`): depois de reinício do PC ou kill, o loop ativo reconcilia pelo ledger e, havendo ordem ativa, envia **uma** nota de retomada à sessão viva (`Idempotency-Key <order_id>#retomada<N>`, teto 2 por ordem, gravada em `transicoes` com `ator='retomada'`), dizendo para continuar de onde parou sem repetir o feito; `DESPACHANDO` interrompido só vira `PLANEJANDO` com prova (run/ledger/mensagem); sem prova → `ESCALADA` + incidente, sem reenvio."

### D. Novo `motor/testes/test_fase8_retomada.py` (unittest, stdlib; `tempfile.TemporaryDirectory`; FakeAPI interno; **nunca** rede, **nunca** `flow.db`/ledger/estado reais; `hermes_home` apontando para tmp)

FakeAPI com `resolver_sessao(perfil)->"sess-1"` e `enviar_run(perfil, session, texto, idem)->{"run_id":"run-1","session_id":session}` guardando chamadas; variante que levanta exceção nas N primeiras chamadas.
Helper: criar `flow.db` (`estado.inicializar` + `criar_ordem` + `transitar` até o estado + ocupar `lane` via SQL) e ledger JSONL mínimo (ordem/despacho/brief/relato/fechamento conforme o caso).

Testes obrigatórios (nomes livres, pelo menos estes cenários):
1. `detectar`: boot diferente → `deve_retomar=True`; mesmo boot + pid diferente → True; mesmo boot + mesmo pid → False; sem boot.json + heartbeat de outro pid → True; sem nada → False.
2. Lane livre + reinício → `ao_iniciar` devolve `acao="nada"`, 0 chamadas API, nenhum pendente.
3. Ordem em EXECUTANDO (lane) + reinício → `ao_iniciar` devolve `acao="pendente"` com `idem_key="<oid>#retomada1"`; `tentar_enviar` com FakeAPI → `acao="enviada"`, **1** chamada, texto contém `[RETOMADA APOS REINICIO DO PC]`, o `order_id` e instrução de continuar sem repetir; transição `ator="retomada"` com `de==para=="EXECUTANDO"`; pendente removido; `tentar_enviar` de novo → `nada` e 0 chamadas novas; `tentativas` intacto (não incrementa).
4. Segundo reinício da mesma ordem → `#retomada2`; terceiro → `acao="escalada"` (teto 2), ordem `ESCALADA`, lane livre, incidente `retomada_teto`, 0 chamadas API.
5. Ordem em EXECUTANDO + `fechamento` no ledger → `ao_iniciar` conclui pela reconciliação: ordem `CONCLUIDA`, lane livre, 0 chamadas API, nenhum pendente.
6. Ordem em DESPACHANDO **com prova** (linha em `runs` com `run_id`; e outro teste com mensagem em `state.db` tmp contendo `ORDEM: <oid>`) → `ao_iniciar` transita para `PLANEJANDO` (ator `retomada`) e gera pendente / nota enviada; nunca volta para APROVADA.
7. Ordem em DESPACHANDO **sem prova** (sem runs, sem despacho no ledger, `hermes_home` tmp sem state.db ou sem a mensagem) → `acao="escalada"`, ordem `ESCALADA`, lane livre, incidente `retomada_ambigua`, 0 chamadas API, **não** houve POST/`enviar_run` e ordem não voltou a APROVADA.
8. Falha da API: 2 exceções e depois ok → pendente mantido com `tentativas=2` e MESMO `idem_key`; na 3ª `tentar_enviar` → `enviada`, 3 chamadas no total (2 falhas + 1 ok), pendente removido.
9. Pendente expirado (idade > 900 s) → `ao_enviar`(tentar_enviar) devolve `expirada`, incidente `retomada_expirada`, pendente removido, 0 chamadas; e pendente com `tentativas=10` → `desistiu` + incidente `retomada_falhou`.
10. Ordem em `FECHANDO` → nota cita concluir o fechamento; ordem `TRAVADA` (com `retomar_para="EXECUTANDO"`) → nota cita a volta para EXECUTANDO.
11. `ao_iniciar` grava `boot.json` (campos `boot_em/pid/ts`) e é idempotente no mesmo boot/pid (segunda chamada com mesmo pid → `nada`, sem pendente).
12. Integração mínima no loop: rodando `retomada.ao_iniciar` + `retomada.tentar_enviar` na mesma sequência que `rodar_loop` faz (ativo=True), o resultado é o do cenário 3; e (pode ser só leitura de código) confirmar que `executar_uma_vez` não chama retomada — se preferir, um teste que chama `despachante.executar_tick(est, db, log, ativo=False)` com um cenário de retomada e afirma que **nada** foi enviado/gravado (sombra não retoma).

### E. Rodar tudo e conferir

- `python -m unittest motor.testes.test_fase8_retomada -v` → `OK` (nº de testes ≥ 12).
- Laço de todos os módulos: `for f in motor/testes/test_*.py; do python -m unittest motor.testes.$(basename $f .py); done` → **todos OK** (antes 46; agora 46 + os novos). Colar o resumo por módulo (Ran N tests / OK) e o total.
- `python -m py_compile motor/retomada.py motor/despachante.py` exit 0.
- Prova de simulação (colar saída): um trecho de execução (pode ser o próprio `-v` dos testes 3/6/7) mostrando `pendente→enviada` com 1 chamada e `idem_key`, e o caso sem prova → `escalada` com 0 chamadas.

### F. Commit (sem push)

`cd "C:/MarlonScripts/2.1 - Industries Flow"` →
`bash C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh OPENCODE-WORKSPACE -m "feat(motor): retomada apos reinicio do PC (reconcilia, nota de retomada sem duplicar, ambiguidade escala)" -m "Ordem: IF-20261226-013" -- motor/retomada.py motor/despachante.py motor/ESPEC.md motor/testes/test_fase8_retomada.py`
(depois conferir `git show --stat HEAD` = 4 arquivos; `git status --short` sem alterações novas desses arquivos).

## Proibido

- Matar/reiniciar o daemon do motor (pid 9548), mexer em `motor/estado/heartbeat.json` real, `flow.db` real, ledger real, tarefas agendadas, tray, watchdog, ou reiniciar o PC.
- Chamar a API real do Hermes (`127.0.0.1:8642`) ou qualquer HTTP (testes usam FakeAPI; `ponte` não é chamada nos testes).
- Abrir janela/console visível; gravar em `C:/MarlonScripts/2.1 - Industries Flow/2-Gestor` (cópia aninhada); `git push` (bloqueado — o gestor registra falha_push; não forçar); `git add -A`/`.`/`commit -a`; amend/rebase/force; imprimir credenciais; inventar número/prazo; alterar `executar_uma_vez`, `executar_tick`, `reconciliar`, `liveness`, `claim` ou qualquer comportamento existente além do descrito em B.

## Critério de aceite (verificável)

1. `git show --stat HEAD` → commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-013`; 4 arquivos (`motor/retomada.py`, `motor/despachante.py`, `motor/ESPEC.md`, `motor/testes/test_fase8_retomada.py`).
2. `python -m unittest motor.testes.test_fase8_retomada -v` → OK; laço dos módulos → todos OK (46 + novos), colado.
3. Cenários 3, 6, 7 provados (1 chamada com `#retomada1`; DESPACHANDO com prova → PLANEJANDO; sem prova → ESCALADA/incidente/lane livre/0 chamadas).
4. `python -m py_compile ...` exit 0; `git status --short` limpo para os arquivos da ordem.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou; sem inventar número. Se precisar de decisão do gestor, linha final começando por `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-013
