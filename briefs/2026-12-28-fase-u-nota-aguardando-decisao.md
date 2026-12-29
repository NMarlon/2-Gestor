# IF-20261228-009 (Fase U) — nota de espera: ordem aguardando decisão do NMarlon; vaga travada no ledger

**order_id:** IF-20261228-009 · **Projeto:** IF · **Quando:** 2026-12-28 23:50-23:59 -03 (pedido da rede de segurança MegaMan) · **Nada foi movido/alterado da Fase U.**

## Estado medido (na fonte, 23:5x)

- **Ledger** (`2.3 - Fiscal/log/industries-flow.jsonl`): ordem 009 (seq 840) com **despacho (seq 850, 15:13:51Z) e sem fechamento** → continua "em execucao"; brief registrado (seq 858, 15:24:33Z; commit 2-Gestor `58660ca`, push 9927109..58660ca 0/0). Nenhum relato/fechamento da 009.
- **Ledger**: 010 (seq 853, `[fila:espelho-automatico-script]`) `fila=aprovada`, sem despacho. 011+ não existem; fila-pendente.json com 24 itens (próximos 45 teto-ciclos, 46 botao-ics).
- **flow.db** (`2.1 - Industries Flow/motor/flow.db`): orders `IF-20261228-009 estado=ESCALADA tentativas=1 retomar_para=EXECUTANDO`; `IF-20261228-010 estado=APROVADA`; **lane (id=1) vazia** (order_id NULL).
- **Motor vivo** (heartbeat.json fresco 23:54; pid 28628; porta 8781).
- **Bloqueio medido** (não é o DB — é o guard do ledger):
  - `despachante.motivo_para_nao_despachar(...)` → `"ordem em execucao: IF-20261228-009"`;
  - `ledger.ordem_aberta(eventos)` → `IF-20261228-009`;
  - `despachante.py despachar --order IF-20261228-010 --repo "2.1 - Industries Flow" --ator megaman` → **`erro: ja existe ordem em execucao no projeto IF: IF-20261228-009 (uma ordem por vez)`** (recusa antes de gravar; nada foi appended).
  - Código: `despachante.ordem_em_execucao` e `motor/ledger.ordem_aberta` consideram a ordem "aberta" enquanto houver `despacho` sem `fechamento` **posterior** — só o evento `fechamento` fecha essa conta. Não existe transição/evento de ledger para "aguardando decisão" nem leitura do estado `ESCALADA` do DB (o `ESPEC.md` diz "ESCALADA (DÚVIDA) libera a vaga", mas só o DB cumpre isso; o ledger não).

## O que foi feito e o que NÃO foi

- Feito: conferência acima + relato ao MegaMan. **Não** fechei, **não** cancelei, **não** mexi em pasta/caminho da Fase U, **não** editei o brief, **não** escrevi no flow.db, **não** desativei guarda nem fiz dispatch "por fora" (pedido explícito: sem improviso estrutural nesta rodada).
- **Não despachado**: IF-20261228-010 — bloqueada pelo guard do ledger (ver acima), apesar de vaga livre no DB e motor vivo.

## Proposta (ordem separada) — 2 alternativas, decisão do MegaMan/NMarlon

1. **Correção estrutural (preferida):** registrar no ledger o evento `escalada` (tipo DÚVIDA, com `order_id` e motivo), gravado por despachante/gerente; `ledger.ordem_aberta`/`despachante.ordem_em_execucao` deixam de considerar aberta a ordem cujo despacho tem `escalada` DÚVIDA posterior; `despachante.py status` passa a mostrar `aguardando_decisao`; a resposta do NMarlon (novo despacho ou fechamento) retoma/encerra. Mexe em `motor/ledger.py`, `motor/despachante.py`, `2.3 - Fiscal/scripts/despachante.py` + testes. Ordem própria (não esta).
2. **Paliativa (sem código):** autorizar `despachante.py fechar` da 009 como **suspensa** (relato de suspensão: plano entregue, aguardando ok; sem veredito de conclusão) e re-despachar 009 quando o NMarlon responder. Só com autorização explícita — hoje o pedido foi "NÃO fechar".

## O que fica esperando e por quê

- **IF-20261228-010** (espelho-automatico-script, aprovada): aguardando despacho — guard do ledger (009 aberta) impede `despachante.py despachar` e o motor (`motivo_para_nao_despachar`).
- **009 (Fase U)**: aguardando OK do NMarlon (plano no brief, seq 858/commit 58660ca). Nada movido.
- Fila: 45 `teto-ciclos-gestor-opencode`, 46 `botao-baixar-ics-extensao`; fora: mercado-7-itens, corta-o-bolo (gate).
