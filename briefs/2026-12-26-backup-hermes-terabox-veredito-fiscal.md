# IF-20261226-017 — adendo do veredito (grave F3 falso positivo → exceção → reauditoria sem_achado) e correção enfileirada (018)

- **order_id:** IF-20261226-017 · **Projeto:** IF · repos `2-Gestor` (entrega), `2.3 - Fiscal` (ledger/fiscal)
- **Veredito final:** seq 752 · `sem_achado` · `pausa=false` · hash `127460bd750525df30b63637e6c7da20b5151eeac0e945b5a5df30fff42affaa` · `nao_verificado`: F11 (2.3 sem remoto) · `fora_de_escopo: 2` · `excecoes_aplicadas: 1`
- **Relatório:** `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-26T212017Z-IF-20261226-017.md`

## O que houve (medido)

1. `despachante.py fechar` (21:17:23Z) gerou **veredito seq 747 `grave`, `pausa=true`** (hash a4cecdfd30d713fae886bfa7a2c0bb0780cc1f66e7c3290af50a65f2202f3a49) por **F3 reincidência**: "brief de IF-20261226-017 registrado em 20:19:18Z depois do primeiro commit (20:14:28Z)". **Falso positivo**: o "primeiro commit" apontado é `39c30b9` (GESTOR-IF, adendo da IF-20261226-015, 20:14:28Z, trailer `Ordem: IF-20261226-015`), que o próprio veredito 747 lista como `fora_de_escopo` (coberto pelo veredito 738). O primeiro commit DESTA ordem é `f1a1f5c` (21:02:59Z); o brief (20:19:18Z) é anterior. Causa: `primeiro_commit_dt` da auditoria usa todos os commits do intervalo `base..HEAD` do despacho, inclusive os de outra ordem.
2. Exceção + reauditoria (**precedente IF-20261223-012, seq 208–215, mesmo falso positivo**): `despachante.py excecao --regra F3 --escopo IF-20261226-017` (seq 749; a 1ª tentativa falhou por `--ator` inválido, nada gravado) → `retomar --projeto IF` (seq 748, ator megaman) → `fechar --order IF-20261226-017` de novo → **veredito seq 752 `sem_achado`, `pausa=false`**, `excecoes_aplicadas: 1`; `fila_livre` seq 753.
3. Correção na fonte enfileirada: **IF-20261226-018** (seq 754, despacho 755, lane `IF-20261226-018` `PLANEJANDO`) — fiscal.py: `primeiro_commit_dt`/commits da ordem consideram só commits com trailer `Ordem: <oid>` (ignorar de outra ordem/fora de escopo, inclusive no pre-averiguar PLANO-NAO-REGISTRADO), com teste de regressão do caso da 017.

## Fechamento

- Estado agora: `em_execucao=[]`, `pausa=false`, último veredito 752 sem_achado; 016 `BLOQUEADA` (gate LinkedIn), 017 `CONCLUIDA`, 018 `PLANEJANDO`.
- Commits da 017 listados no relato (`f1a1f5c`, `f05d8bb`, `82dfd68`, `b4a8c13`, `d23262e` + este adendo; 2.3: log + relatórios).

Ordem: IF-20261226-017
