# IF-20261228-001 — relato: gravar_heartbeat blindado (try/except + retry), teste que falha antes, prova de lock real

## RESULTADO
CONCLUIDO — `gravar_heartbeat` (`motor/despachante.py`) agora sobrevive a `PermissionError` de leitor concorrente: laço com até 5 tentativas (esperas 0,05/0,1/0,2/0,4 s) em volta de `mkdir`/escrita do tmp/`os.replace`; se persistir, limpa o tmp, grava uma linha `heartbeat erro: <exc>` via `_append_log` e devolve `dados` sem levantar exceção (o loop não morre). Contrato e formato do heartbeat inalterados.

## status
CONCLUIDO — fix + 2 testes de regressão + ESPEC + E-085 commitados; suíte do motor 63 OK. Prova viva no daemon real (restart) fica para depois deste fechamento (regra: não reiniciar o daemon com ordem ativa; seria o gestor a fazer) — fica no adendo do veredito.

## arquivos_alterados
- `2.1 - Industries Flow` commit `db2414e` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261228-001`): `motor/despachante.py` (+34/−4; `HEARTBEAT_TENTATIVAS=5`, `HEARTBEAT_ESPERA_SEG=(0.05,0.1,0.2,0.4)`, laço try/except `OSError` no lugar do `write_text`+`os.replace` soltos), `motor/testes/test_fase9_heartbeat.py` (novo, 87 linhas, `TestHeartbeat` com 2 testes), `motor/ESPEC.md` (+1 linha no §19).
- `2-Gestor` commit `46d4e6f` (OPENCODE-WORKSPACE, trailer): `DOCS/03-ERROS-E-APRENDIZADOS.md` — `## E-085 — daemon do motor morria quando heartbeat.json estava aberto por leitor concorrente (2026-12-26)`.
- `2-Gestor` commit `b631a89` (GESTOR-IF): `briefs/2026-12-28-correcao-heartbeat-motor.md` (brief, seq 772).

## comandos_executados
- OpenCode (rodada única, `oc-brief.ps1 -Dir "2.1 - Industries Flow" -LogPath logs/oc-heartbeat-motor.log`, modelo `opencode/deepseek-v4.1-flash-free`, exit 0): editou/commitou `db2414e` e `46d4e6f`; log: `Ran 20 tests in 3.396s` OK e `Ran 63 tests in 10.415s` OK (suíte do motor, 61 antigos + 2 novos).
- Gestor: `python -m unittest motor.testes.test_fase9_heartbeat motor.testes.test_fase2b_loop -v` → `Ran 5 tests in 0.426s OK`; harness `scratch/prova_lock_heartbeat.py` (lock real do Windows); `git show`/`diff` dos dois commits.

## evidencia
- `git show db2414e --stat`: `motor/ESPEC.md | 2 +-`, `motor/despachante.py | 34 ++++++--`, `motor/testes/test_fase9_heartbeat.py | 87 +++`; autor `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; trailer `Ordem: IF-20261228-001`.
- Testes (gestor): 5/5 OK (inclui `test_fase2b_loop.test_heartbeat_grava` antigo e os 2 novos de `test_fase9_heartbeat`: `test_permission_error_transitorio_retenta_e_grava`, `test_permission_error_persistente_nao_derruba`).
- Prova de lock real (`prova_lock_heartbeat.py`, executada agora): com `heartbeat.json` aberto por leitor sem share-delete, o código NOVO devolve `dados` e loga `heartbeat erro: [WinError 5] Acesso negado: '...heartbeat.json.<pid>.tmp' -> '...heartbeat.json'`, e grava normal após liberar o lock; o código ANTIGO (`git show 4ab7121:motor/despachante.py`, importado de cópia) levanta `PermissionError [WinError 5]` — o teste morde.
- `git -C 2-Gestor log --oneline -2`: `46d4e6f docs(erros): E-085 ...`, `b631a89 brief: IF-20261228-001 ...`; `E-085` presente em `DOCS/03-ERROS-E-APRENDIZADOS.md` (84 → 85).

## nao_testado
- Restart do daemon real (`pythonw -m motor.despachante --loop --ativo`) para carregar `db2414e` — agendado pós-fechamento (skill: não reiniciar com ordem ativa; evitaria nota de retomada na própria sessão).
- Push (guardado; `falha_push` registrado para 2-Gestor e 2.1).
- Estresse com leitor real do watchdog (`Get-Content`) — o lock real foi provado com leitor Python (mesma classe de bloqueio de delete).

## riscos
- Em lock breve, o heartbeat pode ficar até ~0,75 s (soma das esperas) sem atualizar; em falha persistente, o arquivo fica com o último ts até o próximo ciclo (10 s) — é o comportamento desejado (loop vivo > heartbeat fresco).
- Se o tmp não puder ser removido (`tmp` em uso por outro reader), o `unlink` é ignorado; o nome é por pid e será sobrescrito na próxima tentativa.
- `db2414e` só passa a valer no daemon depois do restart (processo antigo mantém o módulo antigo em memória).

## proximo_passo
- Gestor, imediatamente após o `fechar`: ler pid em `motor/estado/heartbeat.json`, conferir cmdline `motor.despachante --loop --ativo`, `Stop-Process -Id <pid> -Force` (não taskkill), aguardar `IF-Motor-Watchdog` (≤~85 s), provar `loop iniciado pid=<novo> ... ativo=True`, heartbeat novo, 0 janelas visíveis — registrar no adendo.
- Depois: `IF-20261228-002` (pos 27.5, certificar-sem-prompt-visivel) é a próxima aprovada da fila.

## Delegacao
- OpenCode (`oc-brief.ps1`, exit 0, free): fix/`test_fase9`/ESPEC/E-085 + commits `db2414e` (2.1) e `46d4e6f` (2-Gestor); log `2-Gestor/logs/oc-heartbeat-motor.log`.
- Gestor: brief `b631a89` (seq 772), verificação na fonte (diff/testes/commits), harness de lock real, relato, `falha_push`, `fechar`, adendo e restart pós-fechamento.

## Perguntas do OpenCode
nenhuma

## Onde está registrado
`2.1`: `motor/despachante.py`, `motor/testes/test_fase9_heartbeat.py`, `motor/ESPEC.md`, commit `db2414e`; `2-Gestor`: `DOCS/03-ERROS-E-APRENDIZADOS.md` (E-085), `briefs/2026-12-28-correcao-heartbeat-motor.md`, commit `46d4e6f`, log `logs/oc-heartbeat-motor.log`; `2.3 - Fiscal`: ledger seq 769 (ordem), 771 (despacho), 772 (brief), este relato; harness `scratch/prova_lock_heartbeat.py`.

Ordem: IF-20261228-001
