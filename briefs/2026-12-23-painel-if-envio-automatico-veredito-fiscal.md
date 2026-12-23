# Adendo do veredito fiscal — IF-20261223-011

**order_id:** `IF-20261223-011`
**Relato:** `briefs/2026-12-23-painel-if-envio-automatico-relatorio.md` (não editado; este adendo é arquivo separado para não violar F5).

## Veredito

- **Fechamento:** veredito seq **190**, gravidade **grave**, `pausa: true`, achado **F2** (grave) — relatório `2.3 - Fiscal\relatorios\2026-12-23T213521Z-IF-20261223-011.md`.
- **Achado (estrutural, não desta ordem):** commit `ebf9242b6aa18ace8bb0ba7f7f0b121296330526` "IF-20261223-009: cron sem IA que dispara a proxima ordem aprovada" (2-Gestor, `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261223-009`) caiu no intervalo `base..HEAD` do despacho desta ordem por sobreposição de repos; a IF-20261223-009 está aberta (ordem seq 180, brief seq 182, despacho seq 183, sem evento `fechamento`).
- **Tratamento:** `excecao --regra F2 --escopo IF-20261223-011` registrada (base: ordem aprovada pelo NMarlon; quebra apontada não pausa) + `retomar --projeto P-04` (status: `pausa false`, `em_execucao []`).
- **Veredito final:** reauditado com `fiscal.py auditar --order IF-20261223-011` → seq **194**, gravidade **sem_achado**, `pausa: false`, `excecoes_aplicadas: 1` — relatório `2.3 - Fiscal\relatorios\2026-12-23T213612Z-IF-20261223-011.md`.

## Plano de correção ao MegaMan

- A IF-20261223-009 (outra sessão, em execução no projeto `IF`) precisa ser concluída com `fechar --order IF-20261223-009` quando o executor e o gestor dela terminarem; até lá, qualquer ordem cujo despacho inclua o repo `2-Gestor` pode receber o mesmo F2 estrutural (E-069 já descreve o padrão; o escopo por ordem do Fiscal cobre só cadeia completa).
- A `IF-20261223-010` (registro duplicado desta mesma entrega, sob `IF`, sem despacho/brief) deve ser cancelada ou ignorada pelo MegaMan.
