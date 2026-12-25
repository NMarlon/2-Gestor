# Auditoria do histórico de regras — IF-20261225-003

- **Data:** 2026-12-25 (execução 09:11–10:0x BRT) · **order_id:** IF-20261225-003 · **Projeto:** IF
- **Origem:** fila aprovada, posição 20.9245 `auditoria-historico-regras`, aprovada por NMarlon em 2026-12-24 09:48 ("quanto antes").
- **Natureza:** auditoria somente leitura + relato (não corrigiu código/regras; não tocou no site principal Tech Finder).
- **Período auditado:** 2026-12-21 00:00 → 2026-12-25 08:49 BRT (`-03:00`). **Corte da regra "planejar antes sempre":** 2026-12-24 09:34 BRT (`09-GOAL-OPENCODE.md`; o pacote canônico `11-REGRAS-NMARLON-2026-12-24.md` traz 09:48).
- **Fontes:** `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` (JSONL do Fiscal, base 454 eventos; ordem desta auditoria excluída do universo), briefs em `2-Gestor\briefs\`, `git log` dos repos dos despachos, `state.db` dos perfis Hermes (`C:\Users\Marlon\AppData\Local\hermes`), `opencode.db` (`session_v2`).
- **Artefatos brutos versionados:** `DOCS/auditoria-historico-regras-2026-12-25/dados.json`, `tabelas.md` (tabela completa das 55 ordens, seções 1–6) e `trava-atomica-stress.txt`. Coletor: `scripts/auditoria_historico_regras.py`; teste: `scripts/testes/test_trava_atomica_stress.py`.

## Resumo das respostas

1. **Plano antes da execução:** 55 ordens auditáveis (IF-20261221-001 … IF-20261225-002). **54/55** têm plano escrito (brief) registrado antes do primeiro commit do intervalo base..HEAD do despacho (44/45 antes do corte e 10/10 depois). **1 sem plano prévio comprovável:** `IF-20261221-007` — brief registrado 11m24s **depois** do 1º commit (`ebbff93`, 2026-12-22T03:00:53Z; brief 03:12:17Z); F3 leve no veredito seq 53, correção enfileirada na época (`IF-20261222-002`). Pelo critério estrito do brief v1 (exigir a linha literal `Ordem: <order_id>`, regra da Fase B4 a partir de 2026-12-24T04:00Z) o placar é 53/55: `IF-20261223-009` tem brief 54s **antes** do 1º commit (`863c3f1`, 21:03:58Z), arquivo existe, mas com `**Ordem:**` em vez da linha literal; era pré-B4 e o veredito da época (seq 198) foi `sem_achado` — é ressalva de formato, não ausência de plano. **Nenhuma ordem ficou "sem dados"**: 007 é ausência comprovada de plano antes do commit; 009 é formato. Ressalvas de sequência: 3 commits com trailer antes do brief fora do intervalo (001 é o próprio brief; `IF-20261222-006` base do repo `dfb1a9a` 60s antes; `IF-20261225-002` base vazia AutoTech `7fcd356` 103s antes) e 5 ordens com despacho tardio (o 1º commit do intervalo não é o 1º commit real; em todas o brief continua antes do 1º commit real).
2. **Sessões por projeto/gestor:** pré-corte **101** sessões Hermes (default 54 = 46 api_server + 8 oneshot; macrohard-p16 22; manager-developer-hermes 16; researcher 4; techfinder-p04 2; curriculos-p18 1; plusplus-p17 1; matematico 1); pós-corte **12** (default 9 = 8 api_server MegaMan + 1 oneshot; macrohard-p16 2; techfinder-p04 1). Pós-corte, **4 sessões oneshot de gestor para 3 ordens** (macrohard-p16: 2 para `IF-20261224-008`, 10:30 e 11:45; techfinder-p04: 1 para `IF-20261224-009`, 12:30; default: 1 para `IF-20261224-014`, 15:16): a sessão nova por ordem **ainda acontece no caminho do cron** (`hermes -p <perfil> -z`); a sessão persistente `Gestor` da ponte API (IF-20261225-001) não é usada pelo cron; o default abre 1 sessão api_server por rodada da rede de segurança MegaMan. OpenCode: 79 pré / 26 pós (2-Gestor 17, Site-TechFinder 8, scratch 1). **Custo de releitura** das 4 oneshot pós-corte: **24,56 M tokens** (in 701.729 + out 137.678 + cache_read 23.719.531; 96,6% é cache_read); as 8 api_server pós-corte somam 181,41 M tokens (in 1.993.741 + out 841.067 + cache_read 178.577.024).
3. **As 8 sessões duplicadas de 2026-12-24 (`IF-20261224-006`, perfil macrohard-p16):** 9 sessões oneshot entre 04:00:52 e 06:00:48 BRT (1 trabalho real + 8 duplicadas). **Duplicadas: 8 sessões, 771 mensagens, input 1.294.023, output 237.731, cache_read 27.094.912, total 28.626.666 tokens, 289 chamadas de API.** Sessão real: 208 msgs, in 186.381, out 66.610, cr 10.410.240 (77 chamadas). **Por mecanismo:** volume = 8× sessões e 3,7× chamadas; contexto carregado por sessão = 28,39 M tokens (in+cache_read) = **99,2%** do gasto duplicado, média 3,55 M/sessão; trabalho repetido = 3 primeiras duplicadas (04:15/04:30/04:46) 20,65 M tokens (rodaram testes/verificação; a de 04:15 registrou o relato seq 330), 5 tardias (05:00–06:00) **7.975.016 tokens** (in 537.173 + out 101.139 + cr 7.336.704) só verificaram, 0 commit/evento novo (4 tentaram fechar). OpenCode no intervalo: 4 sessões (2 com token: merge 840.897; "Retomada ... após timeout" 273.453; total 1.114.350; 2 zeradas). **Aproveitado comprovável:** sessão 1 (merge `7d25f1f` 07:14:39Z, briefs seq 328/329) + sessão 2 (relato seq 330); commits GESTOR-P16 do caderno/T-P16 (07:59–08:10Z) não são atribuíveis a uma sessão (identidade compartilhada). **Desperdício comprovável (piso): 7.975.016 tokens** = 27,9% das duplicadas; o restante (20.651.650) é parcialmente útil/não atribuível. **Limites:** a fonte registra tokens por sessão, não por ação (não separa verificação vs escrita de artefato); custo em US$ não é confiável (`cost_status=unknown`, `estimated_cost_usd=0.0` em 113/113 sessões).
4. **Trava atômica por `order_id`:** teste de estresse isolado (`scripts/testes/test_trava_atomica_stress.py`, saída em `trava-atomica-stress.txt`): 8 processos concorrentes do `cron-disparar.py` contra fixture `IF-20261224-901`, com `--comando-disparo "cmd /c echo"` (nenhuma sessão Hermes/OpenCode): **1 exit 2 (`disparo`) e 7 exit 0 (`skip: disparo-em-andamento IF-20261224-901`), 1 claim, sequencial recusado; order_id novo `IF-20261224-902` aceito (exit 2, claim próprio, claim 901 intacto); isolamento provado** (sha256 do log do Fiscal `570ff371…`, do `estado-disparo.jsonl` real `75997335…` e lista de 4 claims reais inalterados; 0 arquivos novos fora do tmp). Mecanismo: claim em `<claims-dir>/<order_id>.json` criado com `os.open(O_CREAT|O_EXCL|O_WRONLY)` antes do `Popen`, `pid` atualizado por `os.replace`; claim ativo (TTL 60 min ou pid vivo) → skip. Observação medida: em append concorrente no Windows o JSONL do launcher pode perder linha (numa reexecução deu 7 linhas em vez de 8); a prova da trava é o claim atômico + exit/stdout — o teste foi ajustado para tolerar essa perda de log e passou em duas execuções seguidas.

## 1. Plano antes da execução (detalhe)

Método: para cada ordem, 1º commit = menor `data` entre commits `base..HEAD` dos repos do despacho com trailer `Ordem: <order_id>` (mesma régua do F3/Fiscal); plano prévio = evento `brief` com ts ≤ 1º commit e arquivo do brief existente. Tabela completa (55 linhas, com fonte: caminho do brief + seq e repo + sha do commit) em `DOCS/auditoria-historico-regras-2026-12-25/tabelas.md` seção 1.

| fase | ordens | plano prévio sim | não |
|---|---|---|---|
| antes de 2026-12-24 09:34 | 45 | 43 | 2 |
| depois de 2026-12-24 09:34 | 10 | 10 | 0 |
| **total** | **55** | **53 (estrito) / 54 (evento)** | **2 (estrito) / 1 (evento)** |

- `IF-20261221-007` — **sem plano prévio**: brief seq 50 em 2026-12-22T03:12:17Z; 1º commit `ebbff93` em 03:00:53Z (2-Gestor) — 11m24s depois. Veredito seq 53 leve F3; correção `IF-20261222-002`.
- `IF-20261223-009` — **ressalva de formato**: brief seq 182 em 21:03:04Z (54s antes do 1º commit `863c3f1`, 21:03:58Z), arquivo existe com `**Ordem:** IF-20261223-009` (sem a linha literal `Ordem: IF-...`). A literal é exigência da Fase B4 (2026-12-24T04:00Z); veredito seq 198 `sem_achado`. Pelo enunciado "plano escrito antes do commit", conta como plano prévio (evento).
- **Ressalvas (b) commits antes do brief fora do intervalo:** `IF-20261221-001` (`818de50` é o commit do próprio brief, 35 min antes do evento brief e 14 min antes do registro da ordem — plano, não execução); `IF-20261222-006` (`dfb1a9a`, base do repo Plus-Plus-3D com `.gitignore`, 60s antes do brief); `IF-20261225-002` (`7fcd356`, base vazia do AutoTech, 103s antes do brief). Nenhum é execução do escopo; ficam fora do intervalo base..HEAD.
- **Ressalvas (c) despacho tardio (5 ordens):** 001, 20261222-006, 20261224-006 (`7d25f1f` 07:14:39Z real vs `11bd1b0` 09:10:40Z no intervalo), 20261224-008 (`e26ce52` 10:50:15Z vs `620dcbc` 15:12:45Z) e 20261225-002 — em todas o brief antecede o 1º commit real (em 006 por 53s; em 008 por 8m18s).

## 2. Sessões por projeto/gestor (detalhe)

`state.db` dos perfis Hermes, período 2026-12-21 00:00 → 2026-12-25 08:49 BRT, corte 2026-12-24 09:34 BRT:

| perfil | antes (sessões) | depois (sessões) | tokens depois (in/out/cache_read) |
|---|---|---|---|
| default (MegaMan + GESTOR-IF) | 54 (46 api_server + 8 oneshot) | 9 (8 api_server + 1 oneshot) | 2.147.429 / 868.953 / 182.454.656 |
| macrohard-p16 | 22 | 2 | 308.484 / 40.510 / 4.023.147 |
| techfinder-p04 | 2 | 1 | 239.557 / 69.282 / 15.818.752 |
| manager-developer-hermes (aposentado 23/12) | 16 | 0 | — |
| researcher | 4 | 0 | — |
| curriculos-p18 | 1 | 0 | — |
| plusplus-p17 | 1 | 0 | — |
| matematico | 1 | 0 | — |
| **total** | **101** | **12** | **2.695.470 / 978.745 / 202.296.555** |

- Pós-corte: 12 sessões = 8 api_server (rede de segurança MegaMan, 1 por rodada) + 4 oneshot de gestor para 3 ordens (`IF-20261224-008` ×2, `IF-20261224-009`, `IF-20261224-014`). Sessões one-shot pós-corte custam 24,56 M tokens (96,6% cache_read) — é o custo de recarregar contexto por sessão; as 8 api_server somam 181,41 M.
- **Onde a sessão única ainda não vale:** o `cron-disparar.py` continua chamando `hermes -p <perfil> -z` (sessão oneshot nova a cada disparo; todas terminam em `ws_orphan_reap`); a sessão persistente `Gestor` da ponte API por perfil (IF-20261225-001) não é usada pelo cron. O perfil default (GESTOR-IF) e a rede de segurança MegaMan abrem sessão api_server por rodada (não é sessão viva única).
- OpenCode (`session_v2`): 79 sessões antes / 26 depois (2-Gestor 17; Site-TechFinder 8; scratch 1). Tokens depois: in 1.542.192, out 227.972, reasoning 222.896, cache_read 33.073.792.

## 3. Custo das 8 duplicadas de 2026-12-24 (detalhe)

`IF-20261224-006` (`macrohard-p16`), 9 sessões em 04:00:52–06:00:48 BRT (todas `ws_orphan_reap`):

| # | início BRT | msgs | input | output | cache_read | total | papel |
|---|---|---|---|---|---|---|---|
| 1 | 04:00:52 | 208 | 186.381 | 66.610 | 10.410.240 | 10.663.231 | trabalho real (merge `7d25f1f`, briefs 328/329) |
| 2 | 04:15:57 | 160 | 462.315 | 46.555 | 6.850.432 | 7.359.302 | duplicada (registrou relato seq 330) |
| 3 | 04:30:58 | 120 | 121.693 | 28.862 | 3.234.304 | 3.384.859 | duplicada (verificação/testes) |
| 4 | 04:46:03 | 182 | 172.842 | 61.175 | 9.673.472 | 9.907.489 | duplicada (verificação/testes) |
| 5 | 05:00:59 | 55 | 153.250 | 16.959 | 834.816 | 1.005.025 | duplicada (só verificação) |
| 6 | 05:15:53 | 64 | 68.515 | 17.410 | 1.179.392 | 1.265.317 | duplicada (só verificação) |
| 7 | 05:30:52 | 58 | 121.750 | 21.586 | 1.466.880 | 1.610.216 | duplicada (só verificação) |
| 8 | 05:45:51 | 91 | 141.095 | 37.306 | 3.486.976 | 3.665.377 | duplicada (só verificação) |
| 9 | 06:00:48 | 41 | 52.563 | 7.878 | 368.640 | 429.081 | duplicada (só verificação; encerrada pelo MegaMan) |
| **dup 2–9** | | **771** | **1.294.023** | **237.731** | **27.094.912** | **28.626.666** | 289 chamadas de API |

- **Volume:** 8 sessões extras (9× o necessário), 771 mensagens, 289 chamadas (vs 77 da real).
- **Contexto carregado por sessão:** in + cache_read = 28.388.935 (99,2% do total duplicado), média 3.548.617/sessão.
- **Trabalho repetido:** 3 primeiras duplicadas = 20.651.650 tokens (releram repo, rodaram testes/verificação; uma registrou o relato); 5 tardias = 7.975.016 tokens, só verificação, sem commit/evento novo.
- **Aproveitado vs desperdício:** aproveitado comprovável = sessão 1 (merge `7d25f1f` 07:14:39Z, briefs seq 328/329) + sessão 2 (relato seq 330 em 08:02:15Z); caderno/T-P16 commits `f369779`, `1b949a0`, `84c3e80`, `38fb1aa` (07:59–08:10Z) têm identidade GESTOR-P16 compartilhada e não são atribuíveis. Desperdício comprovável (piso) = **7.975.016** tokens das 5 tardias (27,9% das duplicadas); 20.651.650 restantes = parcialmente útil/não atribuível. OpenCode no intervalo: 4 sessões (merge 840.897 + retomada 273.453 = 1.114.350 tokens; 2 zeradas).
- **Não recuperável dos registros:** custo em US$ (`cost_status=unknown`; `estimated_cost_usd=0.0` em todas as 113 sessões Hermes do período); separar tokens de verificação vs escrita dentro da mesma sessão; atribuir os commits GESTOR-P16 sobrepostos a uma sessão.

## 4. Teste de estresse da trava atômica (saída)

Comando: `python scripts/testes/test_trava_atomica_stress.py` (isolado em tmp; `--comando-disparo "cmd /c echo"`; fixture via `despachante.py --log <tmp>`). Saída completa em `trava-atomica-stress.txt`; resumo:

- CASO A (8 processos concorrentes, mesmo `IF-20261224-901`): 1 exit 2 `disparo: IF-20261224-901 projeto=IF perfil=default pid=<n>`; 7 exit 0 `skip: disparo-em-andamento IF-20261224-901 pid=<n|None>` (5 leram o claim antes do `os.replace` do pid); 1 claim; execução sequencial seguinte = skip; 1 disparo no total.
- CASO B (order_id novo `IF-20261224-902`, mesmo claims-dir): exit 2 `disparo: IF-20261224-902 ...`; claim `IF-20261224-902.json` criado; claim 901 intacto.
- ISOLAMENTO: sha256 do JSONL do Fiscal `570ff371885aa6b3…` e do `estado-disparo.jsonl` real `759973355bc93bd1…` iguais antes/depois; 4 claims reais inalterados; 0 arquivos novos/alterados fora do tmp.
- Nota medida: o JSONL do launcher em append concorrente no Windows pode perder/intercalar linha (numa reexecução 7 em vez de 8 linhas); o teste tolera isso (a trava é o claim atômico + exit/stdout) e passou em duas execuções seguidas. O teste antigo `test_tick_duplo_segundo_pula` cobre o caso sequencial.

## 5. Achados e encaminhamento

- **Achado (quebra de regra pós-2026-12-24 09:34) — sessão nova por ordem ainda no caminho do cron:** 4 sessões oneshot de gestor para 3 ordens (008 ×2, 009, 014) e 8 sessões api_server MegaMan no período pós-regra; 24,56 M tokens de releitura nas 4 oneshot. **Correção a enfileirar pelo MegaMan (plano + ordem):** fazer o `cron-disparar.py` usar a sessão persistente `Gestor` por perfil (ponte API `/p/<perfil>/api/sessions`) em vez de `hermes -p <perfil> -z`; enquanto não corrigido, a sessão nova por ordem continua. Registrado como **E-081** em `DOCS/03-ERROS-E-APRENDIZADOS.md`.
- **Histórico:** `IF-20261221-007` já teve F3 leve (seq 53) e correção (`IF-20261222-002`); `IF-20261223-009` é ressalva de formato pré-B4 (sem ação retroativa); commits de base/setup antes do brief em 20261222-006 e 20261225-002 são scaffolding (fora do intervalo base..HEAD), registrados como ressalva.
- **Não corrigido nesta ordem** (auditoria é leitura + relato): nenhum código/regra foi alterado; nenhuma ordem fechada foi reaberta.

## 6. Limites / não medido

- Tokens por sessão, não por ação: não separa verificação vs escrita de artefato.
- Sem custo em US$ confiável na fonte (`estimated_cost_usd=0.0`, `actual_cost_usd` vazio, `cost_status=unknown`).
- Commits GESTOR-P16 sobrepostos (07:59–08:10Z) não atribuíveis a uma sessão.
- O critério estrito do brief v1 (literal `Ordem:`) é pós-B4; por isso o resultado usa também o critério por evento (brief com arquivo antes do 1º commit).
- Commits de base/setup (001, 22-006, 25-002) não são execução do escopo e ficam fora do intervalo base..HEAD.
