# Adendo — veredito fiscal da IF-20261229-001 (teto de ciclos Gestor↔OpenCode)

- Veredito 1 (fechamento): seq **880**, 2026-12-29T04:59:31Z — **grave**, pausa=true — F9 (grave): "despacho de IF-20261229-001 em 04:43:09Z antes do fechamento de IF-20261228-009 (despacho em 2026-12-28T15:13:51Z)". Mesmo defeito do veredito 868 da IF-20261228-010 (E-088): o `f9_global` (fiscal.py:772-800) só libera a vaga em `fechamento` e não lê o evento `aguardando_decisao` (seq 859) da IF-20261228-009 — a vaga foi liberada pela regra do NMarlon de 2026-12-28 23:59 (ordem aguardando decisão dele libera a vaga; ESPEC §3 "ESCALADA DÚVIDA libera a vaga").
- Conserto: `excecao --regra F9` (seq 881) → `retomar --projeto IF` (seq 882) → `fiscal.py auditar --order IF-20261229-001` → **veredito seq 884, 04:59:56Z — sem_achado, pausa=false, excecoes_aplicadas=1** (relatório `2.3 - Fiscal\relatorios\2026-12-29T045956Z-IF-20261229-001.md`); fora_de_escopo 2 (commits 139c597 e 1e7e99c, da IF-20261228-010 já coberta pelo veredito 874).
- Correção definitiva: já proposta no `flow propor` — **PROP-20261229-001** (f9_global ler `aguardando_decisao`/`decisao`; escopo por ordem tratar ordem em espera como fora de escopo). Repetição registrada em `2-Gestor\DOCS\03-ERROS-E-APRENDIZADOS.md` E-088.
- Estado ao fim: `status --projeto IF`: pausa=false; o motor despachou a seguir a IF-20261229-002 (botão .ics; em execução, seq 879).

Ordem: IF-20261229-001
