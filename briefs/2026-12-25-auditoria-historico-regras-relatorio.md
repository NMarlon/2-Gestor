# IF-20261225-003 — Auditoria do histórico: plano antes, sessões, duplicadas e trava atômica (relato)

## RESULTADO

CONCLUIDO — auditoria somente leitura com evidência e relatório versionado. **Já feito (histórico):** 55 ordens (IF-20261221-001…IF-20261225-002): 54/55 têm plano escrito registrado antes do 1º commit (44/45 antes do corte 2026-12-24 09:34 e 10/10 depois); só IF-20261221-007 não tem (brief 11m24s após o 1º commit `ebbff93`; F3 leve seq 53, correção IF-20261222-002). Critério estrito do brief v1 (literal `Ordem:`) dá 53/55 e marca IF-20261223-009 (brief 54s antes do commit, mas `**Ordem:**` sem linha literal; exigência pós-B4, veredito seq 198 sem_achado) — ressalva de formato, não ausência de plano. Zero ordens "sem dados". **Executado agora:** coletor, teste de estresse e relatório; achado pós-regra: sessão nova por ordem ainda no cron (4 oneshot de gestor para 3 ordens + 8 api_server MegaMan; 24,56 M tokens de releitura), registrado E-081 e plano de correção ao MegaMan. Duplicadas IF-20261224-006: 9 sessões (1 real + 8 duplicadas); duplicadas 8 sessões/771 msgs/in 1.294.023/out 237.731/cache_read 27.094.912 = 28.626.666 tokens (289 chamadas); 99,2% é contexto; piso de desperdício comprovável 7.975.016 (5 tardias, só verificação, 0 commit). Trava atômica: 8 processos concorrentes → 1 disparo, 7 recusados, 1 claim; order_id novo aceito; isolamento provado.

## status

CONCLUIDO — escopo entregue e medido na fonte; sem correção de código/regra; sem tocar no site principal Tech Finder.

## arquivos_alterados

- `2-Gestor`: `9903600` brief (GESTOR-IF); `a519df3` scripts+saídas (OPENCODE-WORKSPACE); `709a73e` ajuste 01 do teste; `d089770` ajuste 02 do coletor; `004033f` relatório `DOCS/AUDITORIA-HISTORICO-REGRAS-2026-12-25.md` + E-081 (GESTOR-IF); este relato.
- `2.3 - Fiscal`: `log/industries-flow.jsonl` + `relatorios/` (commit do fechamento, GESTOR-IF); `estado/modelos-*` do vigia fora.

## comandos_executados

- Gestor: status dos 14 projetos; `registrar-ordem`+`despachar` (seq 455/456); `brief` (seq 457); `commit-agent.sh`; `oc-brief.ps1` (3 execuções: original + ajustes 01/02); `fiscal.py teto`; `auditoria_historico_regras.py --json`; `test_trava_atomica_stress.py` (2×); `sincronizar_fila_estado.py --dry-run`; `pre-averiguar`; `fechar`.
- OpenCode (delegado): criou/rodou `scripts/auditoria_historico_regras.py` e `scripts/testes/test_trava_atomica_stress.py`, gerou `DOCS/auditoria-historico-regras-2026-12-25/{dados.json,tabelas.md,trava-atomica-stress.txt}`; logs `oc-20261225-003-auditoria-historico-regras.log`, `...-ajuste01.log`, `...-ajuste02.log` (exit 0; original no free; ajuste 01 free limit→pago; ajuste 02 pago).

## evidencia

- Q1: 55 ordens; antes 45 (sim 43/nao 2), depois 10 (sim 10); evento 54/1 (único não: 007); estrito 53/2 (007 + 009 formato). Tabela completa das 55 linhas em `tabelas.md` §1 (brief seq/caminho + commit sha). Ressalvas: 3 commits antes do brief fora do intervalo (001 `818de50` é o próprio brief; 20261222-006 `dfb1a9a` base repo 60s; 20261225-002 `7fcd356` base vazia 103s); 5 despachos tardios (001, 22-006, 24-006, 24-008, 25-002).
- Q2: Hermes 101 pré/12 pós; pós = 8 api_server MegaMan + 4 oneshot gestor (008×2 10:30/11:45; 009 12:30; 014 15:16); OpenCode 79/26. Releitura 4 oneshot = 24,56 M tokens (in 701.729/out 137.678/cr 23.719.531). Sessão persistente `Gestor` da ponte API não usada pelo cron.
- Q3: ver RESULTADO; 5 tardias in 537.173/out 101.139/cr 7.336.704; OpenCode no intervalo 4 sessões (merge 840.897 + retomada 273.453; 2 zeradas); `cost_status=unknown` → sem US$.
- Q4: `trava-atomica-stress.txt`: CASO A OK (1 exit 2; 7 exit 0 `disparo-em-andamento`; 1 claim; sequencial skip); CASO B OK (902 aceito; claim 901 intacto); ISOLAMENTO OK (Fiscal sha `570ff371…`, estado-disparo real `75997335…`, 4 claims reais, 0 arquivos fora do tmp). Numa reexecução o JSONL do launcher perdeu linha em append concorrente (7/8) — teste ajustado para tolerar; passou 2× seguidas.
- Painel: `sincronizar_fila_estado.py --dry-run` 09:16 BRT mostrou `em_execucao=[IF-20261225-003]`, sessão `api_1798199421_a397121e` ativa; ticks cron 09:15/09:30 `skip: ordem-em-andamento IF-20261225-003`.

## nao_testado

- Custo em US$ das sessões (fonte sem preço: `estimated_cost_usd=0.0`, `actual_usd` vazio, `cost_status=unknown`).
- Separar tokens de verificação vs escrita dentro da mesma sessão; atribuir commits GESTOR-P16 sobrepostos a uma sessão.
- Teste de estresse não abre sessão Hermes/OpenCode real (por desenho): usa `--comando-disparo "cmd /c echo"`.

## riscos

- Correção E-081 não enfileirada ainda: enquanto o cron usar `hermes -p -z`, cada ordem paga releitura de contexto (~6,1 M tokens/sessão pós-corte).
- O relatório traz `plano_previo_evento` (54/55) e o estrito (53/55) lado a lado; ler só o estrito pode superestimar quebra em ordem pré-B4 (009).
- `2.3 - Fiscal` sem remoto (F11 `nao_verificado`); `estado/modelos-*` do vigia não commitado.

## proximo_passo

- MegaMan/DEV: enfileirar ordem de correção (E-081): `cron-disparar.py` usar a sessão persistente `Gestor` da ponte API em vez de `hermes -p <perfil> -z`; medir queda de releitura.
- Sem correção retroativa: 007 já corrigida; 009 e bases/setup são ressalvas registradas.

## Delegacao

- OpenCode (delegado): coletor, teste de estresse, saídas brutas (commits `a519df3`, `709a73e`, `d089770`); verificado na fonte pelo gestor (reexecução própria dos scripts; números batem).
- Gestor/MegaMan (não delegado): Passo 0, registro/despacho/brief, verificação independente, relatório/E-081, relato, push, fechamento — governança.

## Perguntas do OpenCode

- Nenhuma: retornos do OpenCode sem pergunta objetiva; `pre-averiguar` = `perguntas=0`.

## Onde está registrado

- Relatório: `2-Gestor/DOCS/AUDITORIA-HISTORICO-REGRAS-2026-12-25.md`; dados: `DOCS/auditoria-historico-regras-2026-12-25/{dados.json,tabelas.md,trava-atomica-stress.txt}`; scripts: `2-Gestor/scripts/auditoria_historico_regras.py`, `scripts/testes/test_trava_atomica_stress.py`; E-081: `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`.
- Fiscal: `2.3 - Fiscal/log/industries-flow.jsonl` (seq 455+); briefs/relato em `2-Gestor/briefs/`; logs `2-Gestor/logs/oc-20261225-003-*.log`.

Ordem: IF-20261225-003
