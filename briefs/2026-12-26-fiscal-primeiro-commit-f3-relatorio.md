# IF-20261226-018 — Fiscal: primeiro commit da ordem só conta commits com trailer `Ordem: <oid>` (relato)

## RESULTADO
CONCLUIDO. Corrigido o falso positivo que pausou a fila na IF-20261226-017: `2.3 - Fiscal/scripts/fiscal.py` agora só considera, para "primeiro commit da ordem", os commits do intervalo `base..HEAD` que têm trailer `Ordem: <oid>` da ordem auditada.

- `fiscal.py` (+4 linhas, 2 filtros):
  - `avaliar_plano_ordem` (pre-averiguar/PLANO-NAO-REGISTRADO): no laço de `primeiro_dt`/`primeiro_sha`, `if order_id not in fl.trailers_ordem(str(c.get("mensagem") or "")): continue`.
  - `auditar` (F3/F7): no laço de `primeiro_commit_dt`, `if oid not in fl.trailers_ordem(str(c.get("mensagem") or "")): continue`.
  - Commit de outra ordem no intervalo (ex.: adendo `39c30b9` da 015 no intervalo da 017) não conta mais como "primeiro commit desta ordem"; sem commit da ordem → `primeiro_commit_dt=None` (F3 de brief-depois não dispara; pre-averiguar cai no ramo "sem commit no intervalo"). Nada mais mudou (F1/F2/F5/F7/F11/F12/reincidência/fora_de_escopo intactos).
- `scripts/test_fiscal.py` (+127): `PrimeiroCommitComTrailerDaOrdemTest` com 2 testes — `test_commit_de_outra_ordem_antes_do_brief_nao_dispara_f3_nem_plano` (caso da 017) e `test_commit_da_propria_ordem_antes_do_brief_ainda_dispara_f3_leve` (controle).

## status
CONCLUIDO — bug corrigido e testado; commit em 2.3. (Rodada OpenCode estourou o timeout depois de commitar; sem relato do executor — este relato é do gestor.)

## arquivos_alterados
- `2.3 - Fiscal` commit `15c462c` (OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>, trailer `Ordem: IF-20261226-018`): `scripts/fiscal.py` (+4), `scripts/test_fiscal.py` (+127).
- `2-Gestor`: brief `a994fc1` (GESTOR-IF) + este relato; 2.3: ledger/veredito.

## comandos_executados
- Gestor: `despachante.py registrar-ordem`/brief (seq 756), `oc-brief.ps1 -Dir "C:/MarlonScripts/2.3 - Fiscal" -Brief briefs/2026-12-26-fiscal-primeiro-commit-f3.md -LogPath logs/oc-fiscal-primeiro-commit-f3.log -Check` (ok) e a rodada (exit 124 no timeout, após o commit `15c462c`); `python -m unittest scripts.test_fiscal.PrimeiroCommitComTrailerDaOrdemTest -v`; `python -m unittest scripts.test_fiscal.PlanoPreAveriguacaoTest scripts.test_fiscal.EscopoPorOrdemTest`.
- OpenCode (rodada única; modelo free esgotou limite → fallback `opencode-go/deepseek-v4.1-flash`): editou `fiscal.py` e `test_fiscal.py`, rodou os 2 testes novos (`Ran 2 tests ... OK`), commitou `15c462c`; o timeout de 900 s chegou durante o restante da verificação (sem relato do executor).

## evidencia
- `git show --stat 15c462c`: `scripts/fiscal.py | 4 ++`, `scripts/test_fiscal.py | 127 +++++`; autor OPENCODE-WORKSPACE; trailer `Ordem: IF-20261226-018`; commit 18:39:52 -0300.
- Testes (gestor): `PrimeiroCommitComTrailerDaOrdemTest` → `Ran 2 tests in 32.895s / OK`; `PlanoPreAveriguacaoTest + EscopoPorOrdemTest` → `Ran 9 tests in 113.198s / OK`.
- Diff de `fiscal.py` = exatamente os 2 `continue` (linhas ~486 e ~1714).
- `brief` seq 756 (21:23:37Z) antes do commit (21:39:52Z).

## nao_testado
- Suíte inteira `scripts/test_fiscal.py` (é longa; a rodada do executor não a concluiu no timeout). Rodei só as 3 classes afetadas (11 testes) — verdes.
- Nenhum teste contra o log real (por regra).

## riscos
- Commit de ordem SEM trailer `Ordem: <oid>` no intervalo deixa de contar como "primeiro commit" para o F3 de brief-depois — mas esse caso já é apontado por `CADEIA-TRAILER` (leve), então não há buraco.
- A rodada OpenCode não deixou relato (timeout); este relato registra a delegação e a verificação do gestor.
- Push pendente: 2-Gestor 87 à frente, 2.1 18, Site 4; 2.3 sem remoto.

## proximo_passo
- Nada pendente do escopo. `IF-20261226-016` (LinkedIn) segue `BLOQUEADA` aguardando decisão do NMarlon (login só no Edge dele). Fila: sem próxima aprovada registrada; 34/35 são GATE (planejar com o NMarlon).

## Perguntas do OpenCode
nenhuma (rodada sem mensagem final por timeout; sem pergunta)

## Delegacao
- OpenCode (1 rodada, timeout 900 s após editar/testar/commitar; fallback pago `opencode-go/deepseek-v4.1-flash`): edits em `fiscal.py`/`test_fiscal.py`, 2 testes novos rodados OK, commit `15c462c`.
- Gestor: diagnosticou o falso positivo na 017 (exceção/retomada/reauditoria), registrou a ordem 018 e o brief `a994fc1`, rodou os testes de verificação (2 + 9 OK) e faz o fechamento.

## Onde está registrado
`2.3 - Fiscal`: `scripts/fiscal.py`, `scripts/test_fiscal.py`, commit `15c462c`, log/relatório do veredito; `2-Gestor`: brief `a994fc1`, este relato, `logs/oc-fiscal-primeiro-commit-f3.log`.

Ordem: IF-20261226-018
