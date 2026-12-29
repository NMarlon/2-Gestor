# Adendo — veredito fiscal da IF-20261229-002 (botão "Baixar .ics" da extensão CTM)

- Veredito 1 (fechamento): seq **890**, 2026-12-29T05:33:53Z — **grave**, pausa=true — F9 ×2 (despachos seq 879 e 885 do IF-20261229-002 em 04:59:36Z e 05:05:56Z "antes do fechamento de IF-20261228-009"): mesmo defeito do E-088 — o `f9_global` só libera a vaga em `fechamento` e não lê o `aguardando_decisao` (seq 859) da IF-20261228-009; a vaga está livre pela regra do NMarlon (2026-12-28 23:59) e pelo ESPEC §3.
- Conserto: `excecao --regra F9` (seq 891) → `retomar --projeto IF` (seq 892) → `fiscal.py auditar --order IF-20261229-002` → **veredito seq 894, 05:34:13Z — sem_achado, pausa=false, excecoes_aplicadas=2** (relatório `2.3 - Fiscal\relatorios\2026-12-29T053413Z-IF-20261229-002.md`); fora_de_escopo 2 (commits da IF-20261229-001, veredito 884).
- Correção definitiva segue proposta: **PROP-20261229-001** (f9_global ler `aguardando_decisao`/`decisao`). Registro no E-088 (repetição 002).
- Estado ao fim: `status --projeto IF`: pausa=false, em_execucao=[]; IF-20261228-009 aguarda decisão do NMarlon (Fase U); sem próxima aprovada.

Ordem: IF-20261229-002
