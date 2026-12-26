# IF-20261226-005 — Motor e vigia: prazo e escalada para toda espera; prova viva com /goal (relato)

## RESULTADO
CONCLUIDO. O motor ganhou prazo e escalada em toda espera e o vigia determinístico de sessão viva; tudo entregue e verificado na fonte.
- Despacho: máx. 3 tentativas com backoff (60 s/120 s) → ESCALADA com lane livre na 3ª falha antes do aceite (`motor/despachante.py`).
- Liveness (`motor/liveness.py`): 10 min sem progresso → incidente `liveness_aviso`; 20 min → TRAVADA (guarda `orders.retomar_para`, mantém lane); TRAVADA → 2 recuperações (cooldown 15 min) → ESCALADA + lane livre; testemunha no `state.db` ro (message_count/api_call_count/última mensagem), runs e ledger.
- Vigia (`2-Gestor/scripts/auto_recuperacao.py`): blocos `sessao_presa` (lease vivo + pid vivo + contadores estáticos > `--limite-preso-min` 10 min) e `unknown_execution` (`session_admissions.status='unknown'`); só escalação de 1 página ao MegaMan, cooldown 60 min, sem matar/reenviar/escrever no state.db.
- Docs: `DOCS/13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md` + ponteiros (00-INDICE, AGENTS.md, RESUMO-1-PAGINA, REGRAS.md regra 27, ESPEC §22, AUTO-RECUPERACAO).
- Prova viva: execução por `/goal` (sessão OpenCode `ses_d4d771800ffeL8JiLiGjgx3GzJ`, goal `4af803e0-…`, status complete) e motor reiniciado (pid 14836) rodando o código novo: `motor/estado/liveness.json` já acompanha a IF-20261226-005 (message_count 272, api_call_count 126).

## status
CONCLUIDO — aceite integral; sem pendência de código. Push dos 2 repos pendente (falha_push do gestor).

## arquivos_alterados
- 2.1: commit `650e2f9` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-005`): `motor/despachante.py`, `motor/estado.py`, `motor/liveness.py` (novo, 400 linhas), `motor/testes/test_fase7_prazos.py` (novo, 7 testes), `motor/ESPEC.md` (§22), `RESUMO-1-PAGINA.md`, `REGRAS.md` (regra 27), `DOCS/AUTO-RECUPERACAO.md` (8 arquivos, +958/−18).
- 2-Gestor: commit `736b59d` (OPENCODE-WORKSPACE, trailer): `scripts/auto_recuperacao.py`, `scripts/testes/test_auto_recuperacao.py` (+5 testes), `DOCS/13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md` (novo, 70 linhas), `DOCS/00-INDICE.md`, `AGENTS.md` (5 arquivos, +750/−16). Brief: `briefs/2026-12-26-motor-prazos-liveness-vigia.md`, commit `b43e89b` (GESTOR-IF).

## comandos_executados
- `python -m unittest discover -s motor/testes -p "test_*.py"` (cwd 2.1); `python scripts/testes/test_auto_recuperacao.py` (cwd 2-Gestor); `python -m motor.despachante --uma-vez --simular`; `python scripts/auto_recuperacao.py detectar --json`.
- `python scripts/despachante.py brief --order IF-20261226-005 --arquivo ... --ator gestor` (seq 619); `bash scripts/commit-agent.sh GESTOR-IF ...` (brief).
- Sessão `/goal` via API do OpenCode: `POST /api/session` (location 2.1) → `POST /api/session/<sid>/command {"name":"goal",...}`; leitura de `opencode.db` (kv/session_message/session_part).
- Reinício do motor: `Stop-Process` no pid 21396 (heartbeat) → watchdog iniciou pid 14836; `git show/status/log` nos repos; leitura `flow.db`/`liveness.json`/`heartbeat.json`.

## evidencia
- Suítes: `Ran 46 tests ... OK` (2.1; 39+7) e `Ran 15 tests ... OK` (2-Gestor; 10+5).
- `--simular`: exit 0, `{"resultado":"nada","motivo":"ordem em execucao: IF-20261226-005","simulado":true}`.
- Commits: `650e2f9` e `736b59d` com autor OPENCODE-WORKSPACE <opencode-workspace@2gestor.local> e trailer `Ordem: IF-20261226-005`; `git status` sem sobras novas fora do escopo.
- `/goal`: `kv` do `opencode.db` = objetivo de 1452 chars (o do brief, com aceite/teto), `status=complete`, `reason` com os resultados (46 e 15 testes, simular 0, commits); sessão `ses_d4d771800ffeL8JiLiGjgx3GzJ` com 73 mensagens e 230.873 tokens in / 45.860 out.
- Motor vivo com código novo: `despachante.log` 13:52:01Z `loop iniciado pid=14836 ativo=True`; `heartbeat.json` pid 14836; `liveness.json` = order IF-20261226-005, digest message_count 272/api_call_count 126/ledger_seq 619, `ultimo_progresso_em` 13:52:03Z.
- `auto_recuperacao.py detectar --json` → `{"bloqueios": []}`.

## nao_testado
- Integração real do liveness no loop ao longo de 10–20 min (testes unitários com tempo injetado; o motor real foi reiniciado e apenas iniciou o snapshot).
- `detectar` com state.db em condição real de sessão presa (os testes usam state.db sintético em tempfile).
- Nenhum push (guarda de sessão unattended).

## riscos
- Push pendente de 2.1 (13 commits à frente de origin/master) e 2-Gestor (45 à frente) — falha_push registrada; NMarlon/MegaMan empurram (guarda unattended).
- Efeito colateral menor: testes antigos (`test_fase2_despacho`) chamam `executar_uma_vez` sem `estado_dir` e agora gravam `motor/estado/liveness.json` de teste (snapshot é descartado quando a ordem real é avaliada; não afeta o motor).
- Aviso de liveness é incidente local (`incidentes.jsonl`), não manda mensagem; quem observa é o painel/relatório.

## proximo_passo
- Acompanhar o primeiro ciclo real do motor novo (heartbeat/liveness/incidentes); MegaMan confere e fecha a cadeia.

## Perguntas do OpenCode
nenhuma

## Delegacao
- Executor OpenCode (sessão `ses_d4d771800ffeL8JiLiGjgx3GzJ`, sob `/goal` com coleira): código, testes, docs, commits nos dois repos (650e2f9, 736b59d).
- Gestor: brief (b43e89b), registro (brief seq 619), disparo do `/goal`, verificação na fonte (suítes, diffs, git), reinício do motor (pid 14836) e snapshot do liveness, relato/fechamento.

## Onde está registrado
`2-Gestor/briefs/2026-12-26-motor-prazos-liveness-vigia.md`; `2-Gestor/DOCS/13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md`; `2.1 - Industries Flow/motor/liveness.py`; `motor/testes/test_fase7_prazos.py`; `2-Gestor/scripts/auto_recuperacao.py`; commits 650e2f9 (2.1) e 736b59d (2-Gestor); sessão/goal no `opencode.db`; `motor/estado/liveness.json`.

Ordem: IF-20261226-005
