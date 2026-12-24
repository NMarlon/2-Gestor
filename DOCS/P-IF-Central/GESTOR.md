# P-IF · Central do Industries Flow

**Estado:** 2026-12-24 · Ordem IF-20261224-004 (Fase C) executada: instrumento de certificação de eficiência (`certificacao_eficiencia.py`, 4 metas + C2) e semana de medição aberta (2026-12-24T05:46:30Z → 2026-12-31T05:46:30Z, tarefa `IndustriesFlow-CertificacaoEficiencia`).

## Ordem IF-20261224-004 (2026-12-24) — Fase C: semana de medição com metas e certificação de eficiência

- Pedido (DEV via MegaMan; fila aprovada posição 20.95; decisão NMarlon 2026-12-23 12:31 — plano fluxo eficiente, Fase C): C1 semana de medição com metas (tempo morto < 5 min, 0 ordem parada sem aviso > 15 min, custo médio por ordem dentro do teto, painel nunca > 30 min velho em horário de fluxo); C2 certificação final com evidência (docs sem contradição, fiscal sem_achado nas ordens da semana, relatório de eficiência no diário).
- Execução: OpenCode (`OPENCODE-WORKSPACE`, sessão `ses_d59743aceffeG548Ic0KhqtFvi`, `opencode/deepseek-v4.1-flash-free`, 2 tentativas) no script, testes e docs; GESTOR-IF despachou (seq 313), registrou brief (314), abriu a semana, criou a tarefa, mediu, relata e fecha.
- Entregue:
  - `2-Gestor/scripts/certificacao_eficiencia.py` (novo, 1795 linhas, stdlib, sem IA/rede, somente leitura): `abrir-semana`, `amostrar` (amostra de 5 min; finaliza sozinha no 1º ciclo após `fim` → `relatorio-final-<AAAAMMDD>.md/.json`), `relatorio` (`--json`, `--saida`, `--desde/--ate`), `status`. Metas: `tempo_morto` (régua B1, par elegível = próxima registrada antes do fechamento anterior, exclui domingo local, meta < 300 s), `ordem_parada` (ordem aberta sem atividade > 900 s; atividade = JSONL + sessões `opencode.db` dos repos do despacho; emite aviso de 1 página em `avisos/`), `custo` (pp da cota oficial no `stats.jsonl` vs orçamento da janela pela média permitida; teto 90%), `painel` (idade pelo último `ok` do log local do sync; > 1800 s em dia não-domingo). C2: `fiscal_sem_achado` (último veredito por ordem fechada na janela), `docs_sem_contradicao` (4 marcadores), `relatorio_no_diario` (`null` — lado MegaMan/Muse). Estado em `2-Gestor/logs/certificacao-eficiencia/` (gitignored).
  - `2-Gestor/scripts/testes/test_certificacao_eficiencia.py` (novo, 856 linhas, 22 testes; fixtures em `tempfile` incluindo `opencode.db` mínimo).
  - Docs: `2.1/DOCS/CERTIFICACAO-EFICIENCIA.md` (novo), `2.1/DOCS/RELATORIO-EFICIENCIA-2026-12-24.md` (novo, linha de base gerada pelo script: avulsa, PARCIAL), `2.1/RESUMO-1-PAGINA.md`, `2-Gestor/DOCS/00-INDICE.md`.
  - Tarefa `IndustriesFlow-CertificacaoEficiencia` no Windows Task Scheduler (criada pelo gestor; `pythonw.exe ... certificacao_eficiencia.py amostrar --json`, 5 min, WD `C:\MarlonScripts\2-Gestor`, InteractiveToken): execução manual e tick automático com `LastTaskResult 0`.
- Semana aberta pelo gestor: `2026-12-24T05:46:30Z → 2026-12-31T05:46:30Z`; 3 amostras até 05:47:55Z (painel idade 20 s; cota 14%; ordem 004 em execução com atividade OpenCode detectada).
- Prova: 22 testes OK (gestor: 22,268 s); linha de base: tempo morto 6 pares / 6 violações (mediana 1413,5 s), custo 10 pp vs orçamento 11,60 pp (38 ordens, 0,2632 pp/ordem vs teto 0,3053), fiscal 32 sem_achado / 4 leve / 2 grave (FALHOU), docs 4/4 OK, veredito PARCIAL.
- Limites declarados no doc: custo é pp global (não por ordem, sem R$); atividade só JSONL + OpenCode nos repos; painel pelo log local (não lê o servidor); docs por marcadores; cobertura < 80% → meta `null`; domingo local fora; `relatorio_no_diario` é do MegaMan/Muse; certificação final só depois de 7 dias.

## Ordem IF-20261224-003 (2026-12-24) — Fase B5: auto-recuperação de bloqueios conhecidos (AGENTS/SOUL, Hermes fora, sessão parada)

- Pedido (DEV via MegaMan, fila aprovada posição 20.94; decisão NMarlon 2026-12-23 12:31 — plano fluxo eficiente, item B5): transformar em playbook automático os 3 bloqueios conhecidos (bloqueio AGENTS/SOUL, Hermes inacessível, sessão parada) com escalação ao MegaMan na hora, regra do rio e retomada em sessão nova com inventário, sem esperar o MegaMan voltar.
- Execução: OpenCode (`OPENCODE-WORKSPACE`, sessão `ses_d59950d84ffepK2iJvoBHZYmJV`, `opencode/deepseek-v4.1-flash-free`) no script, testes e docs; GESTOR-IF despachou (seq 306), registrou o brief (seq 307), mediu, criou a tarefa agendada, faz push e fecha.
- Entregue:
  - `2-Gestor/scripts/auto_recuperacao.py` (novo): playbook determinístico (stdlib, sem IA) com `detectar`, `sinalizar --tipo agents_soul --order <id>` e `executar [--dry-run] [--json] [--order IF-...] [--limite-min 20]`. Detecta `sessao_parada` (`ponte_api_perfil.py status --json` com `travada: true` + ordem aberta), `hermes_fora` (`GET /health` falha + fila com trabalho) e `agents_soul` (sinal em `logs/auto-recuperacao/sinais/agents_soul-<order>.json`). Escreve escalação de 1 página para o MegaMan em `logs/auto-recuperacao/`; regra do rio = `cron-disparar.py` em `hermes_fora` e `despachante.py ociosidade --json --limite-min 0` nos demais (sem pausar projeto nem tocar o JSONL do Fiscal); retomada em sessão nova com inventário (teto 2 por ordem, cooldown 15 min; `contingencia` na ponte ou `hermes -p <perfil> -z <nota>` destacado). Estado e journal próprios em `logs/`; roda com `pythonw.exe`.
  - `2-Gestor/scripts/testes/test_auto_recuperacao.py` (novo): 10 testes por subprocesso com fakes e stub HTTP de `/health`.
  - Docs: `2.1/DOCS/AUTO-RECUPERACAO.md` (novo), `2.1/RESUMO-1-PAGINA.md`, `2-Gestor/DOCS/00-INDICE.md`.
  - Tarefa `IndustriesFlow-AutoRecuperacao` no Windows Task Scheduler (criada pelo gestor; padrão da `IndustriesFlow-SyncEstadoPainel`): `pythonw.exe "C:\MarlonScripts\2-Gestor\scripts\auto_recuperacao.py" executar --json`, a cada 5 min, `WorkingDirectory C:\MarlonScripts\2-Gestor`; execução manual de prova com `LastTaskResult 0`.
- Commits OpenCode: 2-Gestor `c6ccec9` (código+testes+índice), 2.1 `994f99d` (docs); brief `24f7386` e relato (GESTOR-IF).
- Prova: 10 testes OK (24,5 s, execução do gestor); `detectar --json` real → `{"bloqueios": []}` exit 0; `executar --dry-run --json` real → exit 0 sem arquivo novo; tarefa executada com `LastTaskResult 0`.
- Limites declarados no doc: `sessao_parada` cobre só ordem com run aberto no registro da ponte; `hermes_fora` prova o gateway local (`/health`), não o CLI nem perfis; o playbook não pausa projeto, não edita o JSONL do Fiscal e não despacha ordem de outro projeto.

## Ordem IF-20261224-002 (2026-12-24) — Fase B4: brief mínimo por referência + relato curto fixo

- Pedido (DEV via MegaMan, fila aprovada posição 20.93; decisão NMarlon 2026-12-23 12:31 — plano fluxo eficiente): brief mínimo padrão (ordem por referência) + relato curto fixo, com o Fiscal reprovando relato fora do formato.
- Execução: OpenCode (`OPENCODE-WORKSPACE`, sessão `ses_d59cb3200ffeXCR7QDCH19IwJb`, `opencode/deepseek-v4.1-flash-free`) no código/docs; GESTOR-IF registrou/despachou, escreveu o brief e o relato, mediu e fecha.
- Entregue:
  - `2.3 - Fiscal/scripts/fiscal.py`: `RELATO_MAX_CHARS=8000`, `FORMATO_B4_DESDE="2026-12-24T04:00:00Z"`, `RELATO_NAME_RE`, `problemas_formato_relato()`; F5 pós-corte valida o relato v1 (título `# `, 9 seções `## ` na ordem canônica, conteúdo não vazio, última linha `Ordem: <order_id>`, ≤ 8000 chars, nome `*-relatorio.md`); F3 pós-corte exige `Ordem: <order_id>` no brief; F7 pós-corte acusa arquivo da ordem alterado no brief por referência. Corte por `ts` do evento: histórico anterior não muda (`--auto` seguro).
  - `2.3 - Fiscal/scripts/test_fiscal.py`: fixture `conteudo_relato` no formato v1 + classe `FormatoRelatoV1Test` (12 testes); suíte 75 testes OK.
  - Docs: `2.1/DOCS/BRIEF-E-RELATO-PADRAO.md` (norma v1 + templates), `RESUMO-1-PAGINA.md`, `REGRAS.md` (regra 24), `README.md`; `2.3 - Fiscal/DOCS/FASE-0.md`, `CHECAGENS-F1-F14.md`; `2-Gestor/AGENTS.md`, `DOCS/TEMPLATE-BRIEF-MINIMO.md`, `DOCS/TEMPLATE-RELATO-CURTO.md`, `DOCS/00-INDICE.md`.
- Commits OpenCode: Fiscal `d927cfe` (sem remoto), 2.1 `22d993c` (sem remoto), 2-Gestor `e45c98b` (push do gestor antes de fechar). Brief `93b5381` (GESTOR-IF).
- Decisão de vigência: corte `2026-12-24T04:00:00Z` porque o `fiscal.py auditar --auto` audita todo o histórico; F5 já é reincidente no projeto IF (seq 122 e 274) — aplicar o formato ao passado viraria grave/pausa.
- Prova: `FormatoRelatoV1Test` 12 testes OK (124,8 s) e suíte Fiscal inteira 75 testes OK (640,4 s), executada pelo gestor; relato desta ordem já no formato v1.

## Ordem IF-20261223-008 (2026-12-23) — aposentar os Gerentes

- Pedido (DEV via MegaMan, aprovado 11:50, posição 22.5 da fila): aposentar os Gerentes; ficam os gestores trabalhando normal e o MegaMan gerencia o Industries Flow. Motivo: consumo de tokens. Não apagar; arquivar com caminho de retorno.
- Plano registrado antes da execução (este bloco), brief em `briefs/2026-12-23-if-20261223-008-aposentar-gerentes.md`, evento `brief` no despachante antes de qualquer commit.
- Execução: OpenCode (um escritor); o gestor só leu regras, mediu fatos e coordena a verificação.
- Decisões que o plano fixa:
  1. As regras vigentes deixam de chamar o Gerente: exceção (gestor travado, quebra de regra, conflito) passa a escalar ao **MegaMan**; correção continua gestor → OpenCode; falha de gestor escala ao MegaMan/NMarlon.
  2. O perfil `manager-developer-hermes` fica **aposentado, não apagado**: marcado em `MAPA.md` e `07-GESTORES.md`, com caminho de retorno documentado; o `SOUL.md` dele fica intocado (é a identidade do perfil arquivado; não há cron/despacho que o acorde).
  3. O JSONL do fiscal, os relatórios antigos e os briefs antigos **não são reescritos** (histórico). O vocabulário do despachante (`gerente` como ator legado, `--ator`, campo `gestor`) fica aceito por compatibilidade, com a regra nova dizendo que quem despacha é o MegaMan; nada chama o Gerente.
  4. O cron `Digest 6h30` do perfil aposentado roda script puro (`digest-manha.py`: lê `PENDENTES.md` e roda 3 auditorias) e não acorda IA nenhuma; o agendamento é do Hermes, não do perfil. Fica como está, registrado como pendência para o DEV decidir onde ele deve morar.
- Fora do escopo: site Tech Finder, credenciais/gateway, histórico.

## Ordem IF-20261223-007 (2026-12-23)

- Pedido (DEV via MegaMan, aprovado 11:50): fases 1–3 do plano de aperfeiçoamento do Industries Flow.
- Fase 1: regras de 1 página com core loop primeiro, prompt translator com glossário, prova de uso no relato, handover ao travar 2x, branch de experimento, mostrar no brief.
- Fase 2: fiscal exige prova de uso (conteúdo, não só o campo) no relato de ordens de produto; ausência = leve enfileirado, nunca pausa; exceção vale.
- Fase 3: vigia sem IA (`vigia_sessao.py`) detecta a mesma falha 2x numa ordem em execução, dispara handover com nota de 1 página, teto 2 por ordem, depois escala ao MegaMan; sem loop.
- Fora do escopo: paralelismo de ordens (não aprovado), site Tech Finder, credenciais/gateway, SOUL/AGENTS de perfil.
- Plano: `briefs/2026-12-23-if-20261223-007-aperfeicoamento-industries-flow.md`.
- Plano do DEV (`plano-aperfeicoamento-industries-flow-2026-12-23.md`) não existe nesta máquina; base é o conteúdo essencial da ordem.

## Execução IF-20261223-007 (2026-12-23)

- **Fase 1 (regras de 1 página)** — `2.1 - Industries Flow`: `REGRAS.md` 18–23 (core loop primeiro, prompt translator com glossário, prova de uso no relato, handover ao travar 2x, branch de experimento, mostrar no brief); `RESUMO-1-PAGINA.md` com seção curta apontando para elas e linha "Atualizado" com a ordem. Commit `8e957aa`.
- **Fase 2 (prova de uso no F5)** — `2.3 - Fiscal/scripts/fiscal.py`: ordem de produto = despacho com `repos` + commit de código (só `.md/.txt/.rst` não é produto); a `evidencia` do relato precisa de prova verificável (URL, caminho existente, `$ comando`, `exit N`, `Ran N tests`, `N tests`, test+resultado, PASS/PASSED). Ausência = F5 leve, `pausa=false`, nunca pausa; exceção/precedente de F5 continua suprimindo. Docs em `DOCS/FASE-0.md` e `DOCS/CHECAGENS-F1-F14.md`.
- **Fase 3 (handover no vigia)** — `2.3 - Fiscal/scripts/vigia_sessao.py`, sem IA: lê o JSONL (não escreve nele) e `estado/vigia-sessao.json`; mesma falha 2x em ordem em execução → nota `handover-<order>-<n>.md` + comando configurável; teto 2 por ordem, depois `escalamento-<order>.md` ao MegaMan; ocorrências consumidas evitam loop. Doc em `DOCS/VIGIA-SESSAO.md`.
- **Prova:** `python scripts/test_fiscal.py` → **48 testes, OK** (450,9 s), incluindo os 6 novos: 3 de F5 (evidência válida sem achado; `evidencia: ok` → F5 leve sem pausa; exceção F5 suprime) e 3 do vigia (handover com executor falso exit 2; teto/escalonamento exit 2; sem loop exit 0).
- Commit do Fiscal: `a446013` (repo sem remoto). Este caderno: commit e push em `2-Gestor`.
