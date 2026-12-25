# IF-20261224-016 — adendo: veredito do Fiscal (fechamento 00:21:43Z)

- **order_id:** IF-20261224-016
- **Fechamento:** seq 413, `2026-12-25T00:21:43Z` (21:21 BRT), ator megaman.
- **Veredito do Fiscal:** seq **415**, `2026-12-25T00:21:43Z`, gravidade **sem_achado**, pausa **false**, hash `28cee8503b1ef2eebbe5f9d5b45f5b9c6e5ef95a0d5572813aa788543480d65c`.
- **Achados:** nenhum; `nao_verificado`: F11 repo sem remoto (2.3 - Fiscal).
- **Exceções aplicadas:** 1 — `TETO` (excecao seq 356, escopo IF, aprovada por NMarlon em 2026-12-24 09:49, teto temporário de 110% até 2027-01-01T02:59:59Z; `percentual_atual=19.0 consumo_dia_pp=5.0 media_permitida_pp_dia=3.55 projecao_fim=119.0 dias_restantes=20 gatilho=true`).
- **Prova viva registrada no relato:** `pre-averiguar --order IF-20261224-016` → exit 0, `sessoes=3`, 2 perguntas `respondida`, `achados=0`; cópia do JSONL sem resposta → exit 2 com 2 `PERGUNTA-OPENCODE` leves; com `excecao`/`precedente` antes → exit 0, eximido.
- **Relatório do veredito:** `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-25T002143Z-IF-20261224-016.md`.
- **Fila livre:** evento `fila_livre` seq 416, `2026-12-25T00:21:48Z`, `proxima: null`, `pulados_gate: []` (sem outra pendente aprovada no IF no momento).
- **Consumo lido após o fechamento (`fiscal.py teto --json`):** `percentual_atual=19.0`, `projecao_fim=119.0` (teto temporário 110% via exceção seq 356; projeção acima do teto segue para decisão do NMarlon).

Ordem: IF-20261224-016
