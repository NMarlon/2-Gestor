# IF-20261225-007 — Fase 1: motor em sombra (estado + claim) e teto 120 configurável (relato)

## RESULTADO
Fase 1 entregue. (a) Motor em sombra: `motor/estado.py` (SQLite WAL; `inicializar`, `criar_ordem`, `snapshot` com exatamente as 8 chaves do contrato e `nao_medido`), `motor/claim.py` (`reivindicar` atômico com `BEGIN IMMEDIATE`: APROVADA → DESPACHANDO, vaga única na `lane`, tentativa+1, journal em `transicoes`; segunda chamada recusa com motivo), `motor/__init__.py`. (b) Testes: `test_fase1_vermelhos.py` renomeado para `test_fase1_contrato.py`, decoradores `expectedFailure` removidos, asserts intactas, + `test_teto_vigente_expira` → 4 testes OK. (c) Teto configurável: `fiscal_lib.calcular_teto(..., teto_pct=90)` + `ler_teto_vigente`; `fiscal.py` passa o vigente de `2.3 - Fiscal/estado/teto-vigente.json` (120% até 2027-01-01T02:59:59Z, depois 90) e inclui `teto_pct`; `teto-vigente.json` criado; `certificacao_eficiencia.py` lê o mesmo arquivo (override de teste `IF_TETO_VIGENTE_JSON`) e teste legado ficou independente de data com novo `test_07d_custo_com_teto_120`. (d) Docs: `ESPEC.md` §14 e `CERTIFICACAO-EFICIENCIA.md` atualizados com a regra da Fase 1.

## status
CONCLUIDO — 4 testes do motor OK; 23 testes da certificação OK; `fiscal.py teto` mostra 120% agora e 90% em 2027-01-02; push bloqueado pela guarda do ambiente (falha_push 493/494), commits locais prontos.

## arquivos_alterados
- 2.1 - Industries Flow: `2672314` (motor/estado.py, motor/claim.py, motor/__init__.py, motor/testes/test_fase1_contrato.py; remoção de test_fase1_vermelhos.py), `0799441` (motor/ESPEC.md §14).
- 2.3 - Fiscal: `c17afda` (scripts/fiscal_lib.py, scripts/fiscal.py, estado/teto-vigente.json).
- 2-Gestor: `8371c5a` (scripts/certificacao_eficiencia.py), `6399427` (scripts/certificacao_eficiencia.py + scripts/testes/test_certificacao_eficiencia.py), `168acda` (brief, GESTOR-IF), relato (este commit).
- Todos os commits de código com `OPENCODE-WORKSPACE` e trailer `Ordem: IF-20261225-007`.

## comandos_executados
`despachante.py registrar-ordem` (seq 490), `despachar` (491; bases 2-Gestor `d8f0b37`, 2.1 `5f19db4`, 2.3 `5a536fe`), `brief` (492), `oc-brief.ps1` (OpenCode, exit 0; free), `oc-brief.ps1` complemento (2ª rodada; o wrapper estourou 600 s mas os commits saíram: 6399427/0799441), `python -m unittest discover -s motor/testes -p "test_*.py" -v`, `python scripts/testes/test_certificacao_eficiencia.py`, `fiscal.py teto --json` (agora e `--now 2027-01-02T03:00:00Z`), `python scripts/certificacao_eficiencia.py --help`, `despachante.py falha-push` (493, 494).

## evidencia
- Motor: `test_claim_unico_sem_duplicata ... ok`, `test_snapshot_tem_nao_medido_e_heartbeat ... ok`, `test_teto_120_por_parametro ... ok`, `test_teto_vigente_expira ... ok` — `Ran 4 tests in 0.233s / OK`.
- Claim no smoke: `{'resultado': 'aceita', 'tentativa': 1}`; 2ª: `{'resultado': 'recusada', 'motivo': 'ordem em estado DESPACHANDO (exige APROVADA)'}`.
- Certificação: `Ran 23 tests in 22.428s / OK` (22 legados + test_07d teto 120).
- Teto agora: `teto_pct=120.0, percentual_atual=22.0, media_permitida_pp_dia=5.1579, gatilho=False`; em `2027-01-02T03:00:00Z`: `teto_pct=90.0, media_permitida_pp_dia=6.1818, dias_restantes=11`.
- Commits: 2.1 `2672314`, `0799441`; 2.3 `c17afda`; 2-Gestor `8371c5a`, `6399427`; `git show --stat` confere só os arquivos do escopo.

## nao_testado
`2.3 - Fiscal/scripts/test_fiscal.py` não terminou em 120 s (relatado pelo executor; não sei se é lento ou travou). Concorrência real de dois processos no claim não foi exercitada (lógica é `BEGIN IMMEDIATE` + `busy_timeout` + UPDATE condicional); só a segunda chamada sequencial foi testada. Relatório completo de certificação com teto expirado não foi gerado; só a função e os testes unitários.

## riscos
Push pendente: `falha_push` 493 (2-Gestor) e 494 (2.1); antes do relato, 2-Gestor com 9 commits à frente e 2.1 com 3 (inclui os commits da Fase 0 ainda não enviados); 2.3 não tem remoto (F11 não verificado). O teste legado de custo ficou dependendo do config via env — o default do script continua lendo o arquivo real; se o config expirar em 2027-01-01 o comportamento volta a 90 conforme decidido. O timeout do wrapper do complemento não afetou os commits, mas o log ficou sem o resumo final do `oc-brief`.

## proximo_passo
Fase 2 (daemon no comando, sessão viva por projeto, envelope com palavras literais, tray/pythonw, watchdog) como ordem própria depois da aceitação desta. Push pendente do NMarlon (2-Gestor e 2.1).

## Onde está registrado
`2.1 - Industries Flow/motor/{estado.py,claim.py,__init__.py,ESPEC.md,testes/test_fase1_contrato.py}`; `2.3 - Fiscal/estado/teto-vigente.json`; `2-Gestor/briefs/2026-12-25-fase1-motor-sombra-teto.md` + complemento; ledger seq 490–494; log `2-Gestor/logs/oc-fase1-motor.log`.

Ordem: IF-20261225-007
