# Adendo — veredito fiscal da IF-20261228-010 (espelho automático)

- Veredito 1 (fechamento): seq **868**, 2026-12-29T04:43:04Z — **grave**, pausa=true — achados: F9 (grave) + F2 ×3 (graves).
  - F9: despacho da IF-20261228-010 (03:53:24Z, seq 860) com a IF-20261228-009 ainda aberta — mas a 009 estava `aguardando_decisao` do NMarlon (seq 859, 03:53:04Z; regra do NMarlon 2026-12-28 23:59: ordem aguardando decisão dele libera a vaga; ESPEC §3 "ESCALADA DÚVIDA libera a vaga"). O F9 do Fiscal só libera a vaga em `fechamento` — defeito irmão do E-087.
  - F2 ×3: commits d94f87a (docs E-087), 50f1e28 e 409e5a7 (ledger) são da ordem IF-20261228-009 (trailer Ordem: IF-20261228-009), em espera de decisão e sem fechamento; caíram no `base..HEAD` da 010 pela base do despacho (seq 860).
- Conserto: `excecao --regra F9` (seq 870) e `excecao --regra F2` (seq 871), escopo IF-20261228-010 → `retomar --projeto IF` (seq 872) → `fiscal.py auditar --order IF-20261228-010` → **veredito seq 874, 04:43:58Z — sem_achado, pausa=false, excecoes_aplicadas=4** (relatório `2.3 - Fiscal\relatorios\2026-12-29T044358Z-IF-20261228-010.md`).
- Correção do Fiscal: proposta pelo `flow propor` → **PROP-20261229-001** (f9_global ler `aguardando_decisao`/`decisao`; escopo por ordem tratar commit de ordem aguardando decisão como fora de escopo). Registrado em `2-Gestor\DOCS\03-ERROS-E-APRENDIZADOS.md` E-088.
- Estado ao fim: IF-20261228-010 concluída; `status --projeto IF`: pausa=false; a fila seguiu (IF-20261229-001 despachada na sequência pelo motor; IF-20261229-002 pendente).

Ordem: IF-20261228-010
