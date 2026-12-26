# 13 — Toda espera tem prazo e escalada (2026-12-26)

**Ordem:** `IF-20261226-005` · **Status:** 🟢 entregue e testado em 2026-12-26
**Regra-mestra:** **toda espera tem prazo e escalada; nada de sessão dormindo sem dono.**

## Caso medido (causa raiz do travamento)

Em 2026-12-26, entre **03:04:40 e 09:37:28** (6 h 32 min), a sessão Hermes ficou presa
em um turno `api_server` esperando approval interno (`approvals.timeout: 999999`). O
lease continuava sendo renovado e a atividade da sessão continuava "viva", mas
mensagens e tokens ficaram estáticos; nenhum vigia viu (o `vigia_despacho` estava
desabilitado e o cron de 15 min pausado). O `approvals.timeout` já foi reduzido para
**300 s** pelo MegaMan.

Medição de referência do mesmo dia: entre 12:48:08Z e 13:00:37Z a ordem
`IF-20261226-002` teve 12 recusas seguidas antes do aceite (`API_SERVER_KEY ausente`)
sem backoff nem teto de tentativas (`orders.tentativas=12`).

## Regras

1. **`approvals.timeout` nunca acima de 600 s** (vigente: **300 s**). Approval não pode
   dormir horas; espera longa sem decisão é bloqueio a escalar, não a manter aberta.
2. **Em `api_server` não-streaming não se edita `AGENTS.md`/`SOUL.md` pela ferramenta
   do Hermes.** Edição desses arquivos de perfil só via **brief ao OpenCode** (texto
   literal, caminho do perfil fora de repo git, brief commitado no `2-Gestor` com
   trailer `Ordem: <order_id>`). Quando a edição for inevitável, **editar `AGENTS.md`
   por último**.
3. **Todo processo em background tem dono e coletor com prazo.** Quem lança é
   responsável por coletar o resultado; `process_manage wait` tem teto de **≤ 120 s**.
   Processo sem dono/coletor é tempo morto proibido.
4. **Vigia determinístico de sessão presa e `unknown_execution`.** O
   `2-Gestor/scripts/auto_recuperacao.py` ganhou os blocos `sessao_presa` (lease vivo
   com `pid` vivo, contadores `message_count`/`api_call_count` estáticos entre duas
   leituras e última mensagem mais velha que `--limite-preso-min`, default 10 min) e
   `unknown_execution` (`session_admissions.status='unknown'`, o 409 que bloqueia
   novos runs). O vigia **só lê** o `state.db` (`mode=ro`), **não mata processo, não
   reenvia ordem, não escreve no `state.db`**; grava escalação de 1 página ao MegaMan
   com cooldown de 60 min por sessão. Para `unknown_execution`, `/discard` na sessão é
   decisão do MegaMan — o playbook não executa sozinho.
5. **Motor com prazo em toda espera.** Despacho: máximo **3 tentativas** antes do
   aceite, com backoff de **60 s** após a 1ª falha e **120 s** após a 2ª; na 3ª falha a
   ordem vai para **ESCALADA** e a lane é liberada (não volta para APROVADA).
   Liveness: sem progresso por **10 min** gera incidente `liveness_aviso` (1 por
   episódio); por **20 min** a ordem vira **TRAVADA** mantendo a lane e guardando
   `orders.retomar_para`; em TRAVADA são no máximo **2 recuperações**, cada uma após
   **15 min** sem progresso; depois disso **ESCALADA** com lane liberada. Snapshot em
   `motor/estado/liveness.json` (escrita atômica).
6. **Domingo nada roda; escalação é 1 página ao MegaMan; registre o que foi medido.**
   O vigia não age no domingo local. Toda escalação é um arquivo markdown de 1 página
   ao MegaMan com evidência medida, ações/exit codes e a decisão pedida. O que foi
   medido (horários, contadores, evidência) entra no registro; nada de "parece que".

## Onde está implementado

- `2.1 - Industries Flow/motor/despachante.py` — constantes
  `MAX_TENTATIVAS_DESPACHO=3`, `BACKOFF_DESPACHO_SEG=(60, 120)`, backoff em
  `motivo_para_nao_despachar`, rollback com ESCALADA na 3ª falha, hooks de liveness
  em `executar_uma_vez` e `rodar_loop` (timer ~30 s).
- `2.1 - Industries Flow/motor/liveness.py` — `testemunha` e `avaliar`
  (`AVISO_MIN=10`, `TRAVADA_MIN=20`, `RECUPERACAO_COOLDOWN_MIN=15`,
  `MAX_RECUPERACOES=2`).
- `2.1 - Industries Flow/motor/estado.py` — `transitar(..., retomar_para=...)`.
- `2.1 - Industries Flow/motor/testes/test_fase7_prazos.py` — 7 testes novos.
- `2-Gestor/scripts/auto_recuperacao.py` — blocos `sessao_presa` e
  `unknown_execution`; `2-Gestor/scripts/testes/test_auto_recuperacao.py` — 5 testes
  novos (total 15).
- Ponteiros: `2-Gestor/DOCS/00-INDICE.md`, `2-Gestor/AGENTS.md`,
  `2.1 - Industries Flow/RESUMO-1-PAGINA.md`, `2.1 - Industries Flow/REGRAS.md`
  (regra 27), `2.1 - Industries Flow/motor/ESPEC.md`,
  `2.1 - Industries Flow/DOCS/AUTO-RECUPERACAO.md`.
