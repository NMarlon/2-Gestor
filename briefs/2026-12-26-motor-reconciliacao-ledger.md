# IF-20261226-004 — Motor: reconciliação do ciclo de vida pelo ledger (brief)

- **order_id:** IF-20261226-004 · **Projeto:** IF
- **Origem:** DEV via MegaMan 2026-12-26 02:43 (retomada HAIFBE; prova viva do cutover oculto). 001 (oculto/ativação) e 003 (chave default) fechadas sem achado.
- **Repos do despacho:** `2.1 - Industries Flow` e `2-Gestor`. **Executor:** OpenCode (`OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261226-004`); sem push; sem instalar/rodar o motor real.

## PALAVRAS DO NMARLON (literal)
"Vejo que suas mensagens são /queued, tem outras formas de mandar mensagem pro Hermes, você consegue?" (2026-12-26 02:43).

Ordem do MegaMan (derivada): "3) prova viva: logon sem janela, motor ativo, heartbeat fresco, ordem despachando pela sessão viva do gestor, painel mostrando".

## Contexto já verificado (NÃO re-investigue)

- `motor/ESPEC.md` (linhas 48–80) define: PLANEJANDO→EXECUTANDO com evento `brief` válido; EXECUTANDO→FECHANDO com evento `relato`; FECHANDO→CONCLUIDA com fechamento+veredito; estados ativos ocupam a vaga (lane).
- Implementado até a Fase 6: **só o despacho**. `motor/despachante.py::executar_uma_vez` faz `sincronizar` (cria ordens novas sem despacho), `motivo_para_nao_despachar`, claim→POST→PLANEJANDO→registra `despacho`. Não há avanço de estado após PLANEJANDO nem liberação de lane (`grep -n "CONCLUIDA" motor/*.py` só acha `estado.TERMINAIS` e `checar.py`).
- Consequência medida hoje: (i) depois do primeiro despacho real a lane fica ocupada para sempre — `_ordem_ativa_db` devolve a ordem e `motivo_para_nao_despachar` devolve `ordem em execucao: <id>` mesmo após `fechamento` no ledger; (ii) `flow.db` atual tem `IF-20261226-003` APROVADA (linha criada entre `registrar` e `despachar` manual; a 003 já tem despacho+fechamento no ledger) — ao liberar a lane, essa linha viraria candidata a despacho duplicado.
- Estado atual medido (10:00 BRT): `orders`: `IF-20261226-002` APROVADA (tentativas>0; a chave do default foi corrigida na 003, mas o processo antigo do motor ainda roda código carregado antes), `IF-20261226-003` APROVADA; `lane` vazia; ledger sem ordem aberta (004 é a ordem desta vez; a 002 ainda não tem `despacho`).

## Escopo único

1. **`motor/despachante.py`** — nova função `reconciliar(db_path, log_path, agora=None) -> list[str]` (stdlib, sem rede), chamada no início de `executar_uma_vez` **antes** de `motivo_para_nao_despachar` (após `sincronizar`), e também antes do retorno por motivo. Ela lê o ledger (`ledger.ler_eventos`) e avança o DB:
   - Para cada ordem do DB em estado ativo (`PLANEJANDO`, `EXECUTANDO`, `FECHANDO`): olhar os eventos da ordem no ledger (seq/ts). Regras (idempotentes, nunca voltam estado, nunca tocam terminais):
     - existe `fechamento` da ordem → `estado.transitar(..., "CONCLUIDA", "despachante", "ledger: fechamento seq <n>")` e `estado.liberar_lane(db, oid)`;
     - senão, existe `relato` da ordem posterior ao `despacho` → `FECHANDO` (se estado atual PLANEJANDO/EXECUTANDO), motivo `ledger: relato seq <n>`;
     - senão, existe `brief` da ordem posterior ao `despacho` → `EXECUTANDO` (se PLANEJANDO), motivo `ledger: brief seq <n>`.
   - Para ordem do DB em `APROVADA` que já tem `despacho` no ledger (despachada fora do motor): com `fechamento` → `CONCLUIDA` (motivo `ledger: despacho+fechamento fora do motor`); sem `fechamento` → `ESCALADA` (motivo `ledger: despacho fora do motor sem fechamento; nao re-despachar`) — não pode ser candidata de novo.
   - Devolver a lista de order_ids alterados; não lançar exceção por ordem já terminal; transições usam `estado.transitar` (que grava o journal). `--uma-vez`/`--simular`: reconciliar NÃO roda em `--simular`.
2. **`motor/testes/test_fase2c_reconciliacao.py`** (novo; dirs temporários, ledger fixture, sem gateway):
   - `test_brief_relato_fechamento_avancam_e_liberam_lane`: DB com ordem em PLANEJANDO + lane ocupada; ledger com despacho → sem mudança; + brief → EXECUTANDO; + relato → FECHANDO; + fechamento + veredito → CONCLUIDA e lane vazia (e `motivo_para_nao_despachar` deixa de citar a ordem).
   - `test_aprovada_com_despacho_fora_do_motor`: DB APROVADA + ledger com despacho+fechamento → CONCLUIDA; DB APROVADA + ledger só com despacho → ESCALADA (não aparece em `_candidatas`; `sincronizar` não recria).
   - `test_reconciliar_idempotente`: chamar 2x não cria transições novas/erro.
   - `test_simular_nao_reconcilia`: `executar_uma_vez(..., simular=True)` não altera o DB.
3. **`motor/ESPEC.md`** (nota de implementação na seção da Fase 2/3: reconciliação pelo ledger entregue na IF-20261226-004), `DOCS/MOTOR-CUTOVER.md` (na verificação pós-cutover: fechamento → próximo despacho ≤60 s, com a lane liberada por reconciliação). 1–3 linhas cada.
4. **Commit em 2.1** (`OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261226-004`, caminhos explícitos: `motor/despachante.py`, `motor/testes/test_fase2c_reconciliacao.py`, `motor/ESPEC.md`, `DOCS/MOTOR-CUTOVER.md`). Sem push.

## Proibido

Instalar/iniciar/parar o motor ou tarefas; tocar `motor/flow.db` e `motor/estado/` (runtime); chamar API/gateway; tocar 2.3; push; `git add -A`; alterar testes existentes; imprimir segredos; mudar regras de janela/teto/pausa/gate/domingo.

## Critério de aceite (verificável)

1. `python -m unittest discover -s motor/testes -p "test_*.py" -v` → `Ran >=39 tests ... OK` (colar a linha final; os 35 anteriores continuam passando).
2. `python -m motor.despachante --uma-vez --simular` (cwd 2.1) → exit 0, JSON com `resultado` (colar).
3. `git show --stat HEAD` = commit `OPENCODE-WORKSPACE` + trailer; `git status --short` sem sobras fora do escopo.
4. `motor/ESPEC.md` e `DOCS/MOTOR-CUTOVER.md` com as notas (colar trechos).

## Contrato de retorno
`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você.

Ordem: IF-20261226-004
