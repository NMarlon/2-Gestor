# IF-20261224-018 — regras do NMarlon de 2026-12-24 (relato)

## RESULTADO

CONCLUIDO — gap provado e fechado. Passo 0 (00:00–00:06 BRT): `em_execucao=[]` e `pausa=false` em 14 projetos testados; sem claim para esta ordem; nenhuma sessão viva de trabalho (só esta, `api_1798167077_4d5b4ec2`; nenhum `opencode run`; último tick do cron `skip sem-ordem-pendente` 23:45:39); registro+despacho na mesma chamada (seq 425/426) → `em_execucao [IF-20261224-018]`. **Gap por regra:** (1) Sessão única não existia e era contradita por `AGENTS.md` ("uma tarefa, uma sessão") e `07-GESTORES.md` ("Sessão por tarefa") → entrou em `DOCS/11-REGRAS-NMARLON-2026-12-24.md` §1, no resumo de 1 página, `AGENTS.md` (seção Sessão + regra 12a), `07-GESTORES.md`, `REGRAS.md` 25 e bloco nos 11 `SOUL.md`. (2) Planejar antes já havia em `REGRAS.md` 4, `AGENTS.md` 9 e 6 SOUL.md ("Planejar antes de executar") → faltava o específico (plano escrito aprovado pelo gestor; OpenCode planeja e o gestor aprova; bug/novidade = replanejar antes de tocar) → 11 §2, resumo, `AGENTS.md` 12b, `REGRAS.md` 25, 11 SOUL. (3) Perguntas já existiam em `10-PERGUNTAS-OPENCODE.md` (015), `pre-averiguar`/`PERGUNTA-OPENCODE` e certificação viva do canal (016) → faltavam "na hora", escalar só escopo/custo/irreversível e "sem resposta/ignorada/chutada = achado fiscal" → parágrafo novo em `10-PERGUNTAS-OPENCODE.md`, 11 §3, resumo, `AGENTS.md` 12c, `REGRAS.md` 25, SOUL. (4) `/goal` com coleira já completo em `09-GOAL-OPENCODE.md` (012; ponteiro e prova 015) → **não reescrito**; ponteiro no 11 §4, resumo, `AGENTS.md` 12d, `REGRAS.md` 25, SOUL. (5) Pré-averiguação existia só para perguntas → `avaliar_plano_ordem` em `fiscal.py` confere order_id, brief/plano antes do 1º commit (arquivo + literal `Ordem:`), sessão OpenCode, commits com trailer, relato/sha e prova de uso; `PLANO-NAO-REGISTRADO` leve (fora de `LEVE_CODES`; `excecao`/`precedente` eximem) e exit 2 no caso que falha; docs `CHECAGENS-F1-F14.md`/`FASE-0.md`. **Caso que deve falhar:** cópia do JSONL com o brief da IF-20261224-016 em 00:10Z (após o 1º commit 00:04:20Z `f908fe6`) → `pre-averiguar` exit 2 com exatamente 1 `PLANO-NAO-REGISTRADO` leve ("brief ... registrado em 2026-12-25T00:10:00Z depois do primeiro commit ... (f908fe6)"); 016 real exit 0; log real intacto (`sha256` `dbb673827fdf0a82…` antes=depois). Os 11 `SOUL.md` foram escritos pelo OpenCode delegado (bloco literal no brief; nunca pela ferramenta do Hermes); sem bloqueio.

## status

CONCLUIDO — escopo entregue e medido na fonte; commits `OPENCODE-WORKSPACE` + trailer; `2-Gestor` push 0/0; `2.1` e `2.3 - Fiscal` sem remoto (declarado); `estado/modelos-*` do vigia não commitado.

## arquivos_alterados

- `2-Gestor` (`19aac15`): `DOCS/11-REGRAS-NMARLON-2026-12-24.md` (novo), `DOCS/00-INDICE.md`, `DOCS/07-GESTORES.md`, `DOCS/10-PERGUNTAS-OPENCODE.md`, `AGENTS.md`; brief `8801b24`, relato e adendo (GESTOR-IF).
- `2.1 - Industries Flow` (`b9f4e72`): `RESUMO-1-PAGINA.md`, `REGRAS.md` (regra 25).
- `2.3 - Fiscal` (`e969739`): `scripts/fiscal.py` (+289), `scripts/test_fiscal.py` (+157), `DOCS/CHECAGENS-F1-F14.md`, `DOCS/FASE-0.md`; log/relatório do veredito em commit próprio.
- Fora de repo: 11 `SOUL.md` (bloco "Regras do NMarlon de 2026-12-24", 1x cada; bytes/sha256-12 na tabela do doc 11; completos em `scratch/if-20261224-018/soul-evidencias.txt`).

## comandos_executados

- Gestor/MegaMan: `despachante.py status` (14 projetos) + `fiscal.py teto --json`; `registrar-ordem`/`despachar` (425/426); `brief` (427); `commit-agent.sh GESTOR-IF`; `oc-brief.ps1 -Detach` (1 run); `test_fiscal.py` (`PlanoPreAveriguacaoTest`, `PerguntasOpenCodeTest`, suíte completa); `pre-averiguar` real e em cópia com defeito; `relato`/`fechar`; push.
- OpenCode (delegado, `ses_d54d58e9dffenyE27nEfpPCirq`, free `opencode/deepseek-v4.1-flash-free`, exit 0): docs/patches, 11 SOUL.md, `fiscal.py`/`test_fiscal.py`, commits `19aac15`/`b9f4e72`/`e969739`.

## evidencia

- Passo 0: 14 projetos `em_execucao=[]`, `pausa=false`; claims antigos sem este id; nenhum `hermes -z`/`opencode run` ativo.
- Docs: `11-REGRAS-NMARLON-2026-12-24.md` 4.605 B; ponteiro em `00-INDICE.md:24`, `AGENTS.md:102/161`, `07-GESTORES.md:256`, `10-PERGUNTAS-OPENCODE.md:12`, `RESUMO-1-PAGINA.md:6`, `REGRAS.md:41`; `AGENTS.md` sem "Uma tarefa, uma sessão" (0) e `07-GESTORES.md` sem "**Sessão por tarefa.**" (0).
- SOULs: `grep -c '## Regras do NMarlon de 2026-12-24'` = 1 nos 11; ex.: jessica-p03 `92733ffa6aa9`→`60b2d4c85b5c`, curriculos-p18 `4bd9a5efe79d`→`0966909bf9be`; nenhum outro arquivo de perfil alterado.
- Testes: `PlanoPreAveriguacaoTest` Ran 5 tests OK; `PerguntasOpenCodeTest` Ran 8 tests OK; suíte completa `Ran 88 tests in 762.171s OK`; JSONL real `sha256` antes=depois.
- `pre-averiguar --order IF-20261224-016` real: exit 0 (plano ok: brief antes do commit, 3 sessões, 5 commits com trailer, relato, prova); cópia com brief depois do commit: exit 2, 1 `PLANO-NAO-REGISTRADO` leve; `IF-20261221-999` sem registro: exit 0, `nao_verificado`, sem crash.
- Commits com trailer `Ordem: IF-20261224-018`: `8801b24`, `19aac15`, `b9f4e72`, `e969739`, relato/adendo; `2-Gestor origin/master...HEAD = 0 0` após push; 2.1/Fiscal sem remoto.
- Teto (00:10 BRT): `percentual_atual=20.0`, `consumo_dia_pp=6.0`, `media_permitida_pp_dia=3.6842`, `projecao_fim=134.0`, `dias_restantes=19`, `gatilho=true`, exceção `TETO` seq 356 (IF, até 2027-01-01T02:59:59Z); antes do fechamento: `percentual_atual=20.0`, `consumo_dia_pp=0.0`, `projecao_fim=20.0`, `gatilho=false`.

## nao_testado

- 2.1/Fiscal sem remoto.
- Projeção 134% às 00:10 acima do teto temporário 110% (decisão do NMarlon; exceção vigente, fiscal não bloqueou).
- Suíte completa OK (88 tests, 762 s) rodada em background; sem timeout.

## riscos

- Consumo: leitura 00:10 com projeção 134% > 110% (exceção seq 356 ativa; decisão do NMarlon pendente); 1 execução OpenCode no modelo free; antes do fechamento a leitura voltou a `projecao_fim=20.0` (dia novo, `consumo_dia_pp=0.0`); sem gasto extra.
- 11 SOUL.md ~1,28 KB mais longos por perfil (tokens); é onde o gestor lê.
- Scratch efêmero (~24 h): números também no relato, doc 11 e JSONL.

## proximo_passo

- MegaMan/DEV: ver o veredito no adendo `briefs/2026-12-24-if-20261224-018-regras-sessao-unica-planejar-antes-veredito-fiscal.md`; decidir consumo (exceção vigente).
- Próximas ordens: rodar `fiscal.py pre-averiguar --order <id>` antes de fechar (novo `plano`); registrar a sessão que carrega a ordem no relato/caderno.

## Delegacao

- OpenCode (delegado): doc 11, patches de docs (2-Gestor/2.1), 11 SOUL.md (fora de repo), `fiscal.py` + `test_fiscal.py` + docs do Fiscal, commits `OPENCODE-WORKSPACE` — provado por `19aac15`, `b9f4e72`, `e969739` e log `oc-20261224-if-20261224-018-regras.log` exit 0.
- Gestor/MegaMan (não delegado): Passo 0, registro/despacho/brief, verificação (testes, `pre-averiguar`, cópia com defeito, greps, hashes), relato, push, fechamento e adendo — atos de contrato.

## Perguntas do OpenCode

- Nenhuma: `pre-averiguar --order IF-20261224-018` deu `perguntas=0`; o texto final do OpenCode não traz pergunta objetiva ao gestor.

## Onde está registrado

- Brief: `2-Gestor/briefs/2026-12-24-if-20261224-018-regras-sessao-unica-planejar-antes.md` (brief seq 427).
- Docs: `2-Gestor/DOCS/11-REGRAS-NMARLON-2026-12-24.md`, `2-Gestor/AGENTS.md`, `2-Gestor/DOCS/07-GESTORES.md`, `2-Gestor/DOCS/10-PERGUNTAS-OPENCODE.md`, `2.1 - Industries Flow/RESUMO-1-PAGINA.md`, `2.1 - Industries Flow/REGRAS.md`.
- Scripts/testes: `2.3 - Fiscal/scripts/fiscal.py` (`avaliar_plano_ordem`/`PLANO-NAO-REGISTRADO`), `scripts/test_fiscal.py` (`PlanoPreAveriguacaoTest`), `DOCS/CHECAGENS-F1-F14.md`, `DOCS/FASE-0.md`.
- Evidências: `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\if-20261224-018\` (`soul-evidencias.txt`, `log-copy-falha-016.jsonl`, `test_full.log`); `2-Gestor/logs/oc-20261224-if-20261224-018-regras.log`; `2.3 - Fiscal/log/industries-flow.jsonl` (seq 425–…).

Ordem: IF-20261224-018
