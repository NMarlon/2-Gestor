# IF-20261228-001 — adendo do veredito (sem_achado) e estado do restart/daemon

- **order_id:** IF-20261228-001 · **Projeto:** IF · repos: `2.1` (código/testes), `2-Gestor` (E-085/brief/relato), `2.3` (ledger).
- **Veredito:** seq 778 · `sem_achado` · `pausa=false` · hash `8c260dea6102c962426d85aa7bb11d94d69353d35c73de4688108ee937182a1b` · `nao_verificado`: F11 (2.3 sem remoto) · relatório `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-28T032215Z-IF-20261228-001.md`.
- **pre-averiguar:** `ordem=true brief=true brief_antes_do_primeiro_commit=true sessao_opencode=1 commits_com_trailer=4 relato=true prova_de_uso=2` · `perguntas=0 achados=0` exit 0.

## O que foi entregue

- `2.1` `db2414e` (OPENCODE-WORKSPACE, trailer): `motor/despachante.py` (`gravar_heartbeat` com até 5 tentativas/esperas 0,05–0,4 s; `PermissionError` persistente → limpa tmp, `_append_log "heartbeat erro: ..."`, devolve `dados` sem levantar), `motor/testes/test_fase9_heartbeat.py` (novo, 2 testes), `motor/ESPEC.md` §19 (+1 linha).
- `2-Gestor` `46d4e6f` (OPENCODE-WORKSPACE): `DOCS/03-ERROS-E-APRENDIZADOS.md` E-085; `b631a89` brief (seq 772); `411fd2d` relato (seq 773).
- Testes: executor `Ran 20 tests ... OK` + `Ran 63 tests in 10.415s OK` (suíte do motor); gestor `Ran 5 tests in 0.426s OK` (`test_fase9_heartbeat` + `test_fase2b_loop`).
- Prova de lock real (Windows, leitor sem share-delete em `heartbeat.json`): código novo → retorna e loga `heartbeat erro: [WinError 5] ...`, grava após liberar; código antigo (`git show 4ab7121`) → levanta `PermissionError` (harness `scratch/prova_lock_heartbeat.py`).
- `falha_push` seq 774 (2.1, 19 à frente) e 775 (2-Gestor, 2 à frente).

## Restart do daemon (prova viva) — pendente por regra

O `fila_livre` (seq 779, 03:22:21Z) apontou `IF-20261228-002` e o **motor despachou a 002 às 03:22:26Z (seq 780)** — a lane está ocupada por ela (heartbeat `ultima_ordem=IF-20261228-002`, `ultimo_motivo=despachou`, pid 10580). A regra (skill/013) proíbe reiniciar o daemon com ordem ativa (o código de retomada mandaria nota de retomada para a própria sessão e contaria no teto). Portanto o restart para carregar `db2414e` fica para quando a lane estiver livre (fim da 002): ler pid em `heartbeat.json`, `Stop-Process -Id <pid> -Force`, aguardar `IF-Motor-Watchdog` (≤~85 s), provar `loop iniciado pid=<novo>` + heartbeat fresco + 0 janelas visíveis. Até lá o daemon roda o código antigo (pid 10580), sem prejuízo funcional (a 002 não depende do fix).

Ordem: IF-20261228-001
