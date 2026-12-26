# IF-20261226-015 — Tempo morto após a 014: causa medida e conserto na fonte (relato)

## RESULTADO
CONCLUIDO. Causa do tempo morto (16:17→17:07, 26+ min) diagnosticada com evidência e consertada na fonte; a fila foi atualizada e as duas ordens reais restantes foram registradas (016 LinkedIn **pausada por gate**, 017 backup APROVADA).

Causa (medida antes de editar):
1. `2.1 - Industries Flow/fila-pendente.json` (fonte local do vigia determinístico de 5 min e do sync do painel) parada em `atualizado_em 2026-12-25T15:40:00Z` — 15 itens, sem as posições 37–40 do MegaMan. Os itens restantes (31 linkedin, 40 backup, 34/35 GATE, 29 FUTURO, 25.5) não têm `projeto`/`aprovacao`/`descricao` e/ou têm `gate` → `item_promovivel()` falso para todos → `promover()` devolvia False em silêncio (nada no log-vigia nem no estado).
2. `despachante.py ociosidade` só enxerga ordem registrada: `pendentes=[]` → `ocioso=false`, `alerta=false` com `minutos_ocioso=25.57` (estado/ociosidade.json 19:41:24Z) — o monitor local ficou mudo; quem viu foi o vigia de 15 min do MegaMan.
3. Nenhuma ordem 31/40 registrada no motor/ledger depois da 014 → motor em `resultado=nada motivo=sem ordem aprovada` (despachante.log).

Correção na fonte (OpenCode, 1 rodada, exit 0):
- `2-Gestor/scripts/vigia_despacho.py` (+71/−2): `contar_fila()` + em cada tick não-domingo grava no log-vigia e no `estado/ociosidade.json` `fila_itens, fila_sem_ordem, fila_com_gate, fila_sem_campos, fila_promoviveis` e `sem_candidato` (true quando há item sem ordem e nenhum promovível); linha do `finalizar()` idem; erro de leitura da fila → `aviso` (não derruba o tick). Promoção/disparo/locks/domingo/`--dry-run` intactos.
- `2-Gestor/scripts/testes/test_vigia_despacho.py` (+74): 3 testes novos — `test_fila_sem_candidato_aparece_no_log_e_no_estado`, `test_fila_com_promovivel_nao_marca_sem_candidato`, `test_fila_com_todos_registrados`; 8 antigos sem ajuste.
- `2.1 - Industries Flow/fila-pendente.json`: `atualizado_em 2026-12-26T20:08:00Z`; pos 31 `linkedin-atualizar-perfil` → `projeto IF, order_id IF-20261226-016`, `aprovacao`, `descricao`, gate `PAUSADO 2026-12-26 17:07 — ... login só no perfil pessoal do Edge do NMarlon ...`; pos 25.5→**40** `backup-hermes-terabox` → `projeto IF, order_id IF-20261226-017`, `aprovacao`, `descricao`, gate vazio; os outros 13 itens e a ordem intocados (JSON válido, 15 itens).
- `2.1 - Industries Flow/DOCS/FILA-PENDENTE.md` (+4): seção de visibilidade (`sem_candidato` etc.) com o incidente de 26/12 e a manutenção obrigatória a cada fechamento (item seguinte registrado ou promovível; gate liberado com a decisão; gate pausado com o motivo).
- Registros no ledger: `IF-20261226-015` (esta), `IF-20261226-016` (linkedin, `--gate` → motor `BLOQUEADA`), `IF-20261226-017` (backup, `APROVADA`, aguardando a lane).

## status
CONCLUIDO — mech corrigido e testado; 016 pausada; 017 enfileirada.

## arquivos_alterados
- 2-Gestor `4c16e41` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-015`): `scripts/vigia_despacho.py`, `scripts/testes/test_vigia_despacho.py` (+143/−2).
- 2.1 `4ab7121` idem: `fila-pendente.json`, `DOCS/FILA-PENDENTE.md` (+17/−7).
- 2-Gestor: brief `890c2cd` (GESTOR-IF) + este relato; 2.3: ledger/veredito.

## comandos_executados
- Gestor: `despachante.py registrar-ordem` ×3 (015/016 com `--gate`/017); `despachante.py brief` (015); commit do brief; `oc-brief.ps1 -Dir 2-Gestor -Brief briefs/2026-12-26-tempo-morto-fila-vigia-mecanismo.md -LogPath logs/oc-tempo-morto-fila.log -Check` (ok) e a rodada (exit 0).
- OpenCode: edits, `python -m unittest scripts.testes.test_vigia_despacho -v` (2×), `py_compile`, validação JSON, commits pelos 2 `commit-agent.sh`.
- Gestor (reconferência): `git show` dos 2 commits; `fila-pendente.json` via python; `python -m unittest scripts.testes.test_vigia_despacho` → `Ran 11 tests ... OK`.

## evidencia
- `4c16e41` OPENCODE-WORKSPACE 2 arquivos (+143/−2); `4ab7121` idem 2 arquivos (+17/−7); `git show --stat` bats com a lista do escopo.
- Testes gestor: `Ran 11 tests in 45.261s / OK` (8 antigos + 3 novos).
- `fila-pendente.json`: `2026-12-26T20:08:00Z`, 15 itens; `31 linkedin-atualizar-perfil IF-20261226-016 gate 'PAUSADO 2026-12-26 17:07 — ...'`; `40 backup-hermes-terabox IF-20261226-017 gate ''`; demais linhas iguais ao diff.
- Motor: lane `IF-20261226-015` (20:03:50Z `resultado=despachou order_id=IF-20261226-015`); `016 BLOQUEADA` (gate), `017 APROVADA` no flow.db.
- Ledger: 728 ordem 015; 729 ordem 016 (gate); 730 ordem 017; 731 despacho 015; brief/relato/falha_push/fechamento/veredito a seguir.

## nao_testado
- Tique real do vigia contra caminhos reais (proibido; coberto por testes em tmp). O próximo tick da tarefa `IndustriesFlow-VigiaDespacho` (5 min) já vai gravar os contadores no `estado/ociosidade.json` real (esperado: `fila_sem_campos=0`, `fila_com_gate`>0 incl. 31, `fila_promoviveis=0`, `sem_candidato=true` se 016/017 não avançarem).
- Caso de erro de leitura da fila não tem teste dedicado (só inspeção de código — declarado pelo executor).

## riscos
- `sem_candidato=true` vai aparecer sempre que a fila tiver só itens com gate/registrados (situação normal de fim de fila) — é sinal para o gestor/MegaMan, não erro; o alerta de ociosidade (`ocioso/alerta`) continua como antes (exige pendente registrada).
- Itens 34/35 (GATE) e 29 (FUTURO) seguem intocados; 31 continua pausada por decisão do NMarlon.
- Push pendente (2-Gestor 75→77, 2.1 17→19, Site 4; 2.3 sem remoto).

## proximo_passo
- Motor despacha IF-20261226-017 (backup-hermes-terabox) ao fim desta; 016 fica bloqueada até decisão do NMarlon (login LinkedIn só no Edge dele). Brief da 017 no próximo passo do fluxo.

## Perguntas do OpenCode
nenhuma

## Delegacao
- OpenCode (1 rodada oc-brief, exit 0, deepseek-v4.1-flash-free): edições das 4 files, testes, commits `4c16e41` e `4ab7121`.
- Gestor: diagnóstico (fila parada/gate/campos), registros 015/016(gate)/017, brief `890c2cd`, revisão dos diffs e reconferência dos testes.

## Onde está registrado
`2-Gestor`: brief/relato, `scripts/vigia_despacho.py`, `scripts/testes/test_vigia_despacho.py`, commit `4c16e41`; `2.1`: `fila-pendente.json`, `DOCS/FILA-PENDENTE.md`, commit `4ab7121`; `2.3 - Fiscal`: ledger (720–) e relatório do veredito; logs `2-Gestor/logs/oc-tempo-morto-fila.log`.

Ordem: IF-20261226-015
