# IF-20261226-002 — Ordem de fumaça do cutover (brief)

- **order_id:** IF-20261226-002 · **Projeto:** IF
- **Origem:** DEV via MegaMan 2026-12-26 02:43 (retomada HAIFBE) — prova viva do cutover oculto: ordem despachada pelo motor pela sessão viva do gestor.
- **Repos do despacho (pelo motor):** `2-Gestor` (base `72caf6a…`), `2.1 - Industries Flow` (base `cc91c02…`), `2.3 - Fiscal` (base `f443038…`).
- **Executor:** nenhum código — ordem de fumaça; a sessão `Gestor` do perfil `default` recebeu o envelope, rodou `checar.py` e respondeu "recebida".

## PALAVRAS DO NMARLON (literal)
(nao registradas nesta ordem; ordem de fumaça do cutover HAIFBE 2026-12-26, sem comando do DEV).

## Contexto já verificado (NÃO re-investigue)

- Motor ativo (pid 2752; `loop iniciado ... ativo=True` às 13:00:47Z), heartbeat fresco, 8781 LISTENING.
- O motor despachou esta ordem às `13:01:06Z` (ledger seq 607, ator `megaman`): `flow.db` → `PLANEJANDO`, `tentativas=12`, `runs` = `run_c9f499276ba242388ba986b4450ac58c` / sessão `api_1798290050_df27f4fe` / perfil `default`; `despachante.log` `13:01:09Z resultado=despachou order_id=IF-20261226-002 motivo=despachou`.
- A sessão persistente `Gestor` do perfil `default` foi criada pelo resolvedor da ponte (`/p/default/api/sessions`): `api_1798290050_df27f4fe`, `source=api_server`, 11 mensagens; 1ª mensagem é o envelope (PRIMEIRO COMANDO: `python motor/checar.py --order IF-20261226-002`); a sessão executou o `checar.py` (saída: `estado PLANEJANDO`, `teto: 120% 23%`) e respondeu `recebida`.
- Painel do site (`https://techfinder.dev.br/painel/industries-flow/`): `Estado gerado em 26/12/2026 10:01`, `Rodando · IF-20261226-002 · IF · perfil default`, `Status em execucao`.
- `flow.db`: 003 e 004 (linhas APROVADA antigas) reconciliadas para `CONCLUIDA` pelo `reconciliar` novo (transições 23 e 24); lane = `IF-20261226-002`.

## Escopo único

1. Nada a alterar em código/arquivos. Esta ordem existe para a prova viva e é fechada pelo gestor com este brief e o relato da prova (fechamento → o motor reconcilia `002` para `CONCLUIDA` e libera a lane — verificação no adendo).
2. Conferir na fonte (já feito; repetir só leitura se quiser): ledger `despacho` seq 607; `flow.db` `PLANEJANDO`/run/sessão; sessão `Gestor` no `state.db` do default; painel.

## Proibido

Alterar qualquer arquivo de código ou documento do projeto; despachar de novo; mexer no ledger/flow.db; push.

## Critério de aceite (verificável)

- Evento `despacho` de `IF-20261226-002` no ledger (seq 607, ator `megaman`) — feito pelo motor, sem `despachar` manual.
- `flow.db` com `002` em `PLANEJANDO`, `runs.run_id=run_c9f49927…`, `session_id=api_1798290050_df27f4fe`; lane com `002`.
- Sessão `Gestor` (`api_1798290050_df27f4fe`) com o envelope e a resposta `recebida` (11 mensagens, 10:00:50–10:00:51).
- Painel público mostrando `Rodando · IF-20261226-002`.
- Após o fechamento: `reconciliar` marca `002` `CONCLUIDA` e a lane fica livre (sem despacho novo — não há outra ordem aprovada).

## Contrato de retorno
`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`.

Ordem: IF-20261226-002
