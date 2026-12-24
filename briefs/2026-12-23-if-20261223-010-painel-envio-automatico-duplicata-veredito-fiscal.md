# Adendo — veredito fiscal da IF-20261223-010

**order_id:** IF-20261223-010
**Veredito:** seq `281` · gravidade `sem_achado` · pausa `false`
**hash:** `c9ef8563506b9c460e7a744af3c602e2eaad32d1f2b7263d66be6021b9e26c8e`
**ts:** `2026-12-24T02:24:50Z`
**Relatório:** `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-24T022450Z-IF-20261223-010.md`

## Resumo

- Auditoria do fechamento da `IF-20261223-010` rodou no `fechar` (exit 0): **sem_achado**, sem pausa, nenhum achado.
- Eventos da ordem no JSONL: seq 276 `despacho` (bases 2-Gestor `b4605eb…`, 2.3 - Fiscal `6a25942…`), seq 277 `brief` (sha256 `864e6ba2…`), seq 278 `relato` (`nao_delegada`), seq 279 `fechamento`, seq 280 `modelos`, seq 281 `veredito`, seq 282 `fila_livre` (`ts 2026-12-24T02:24:53Z`, `fechamento_seq 279`, `veredito.seq 281`, `proxima: null`, `pulados_gate: []`).
- `fora_de_escopo`: nenhum. `nao_verificado`: F11 registrou "repo sem remoto" para `C:\MarlonScripts\2.3 - Fiscal` (correto; o 2-Gestor foi pushado antes do `fechar`, `0 0`).
- Teto de consumo (do relatório): `percentual_atual 13.0`, `projecao_fim 53.0`, `gatilho TETO: False`.
- A `IF-20261223-010` era a última pendente do sistema; com o fechamento, a fila fica sem pendentes (`proxima: null` no `fila_livre`). O escopo dela já tinha sido entregue e verificado na `IF-20261223-011` (veredito seq 194 `sem_achado`); esta ordem verificou a entrega viva na fonte e fechou o registro duplicado.
