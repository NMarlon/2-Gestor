# IF-20261224-016 — certificar-perguntas-opencode-hermes (relato)

## RESULTADO

CONCLUIDO — canal de perguntas OpenCode -> gestor certificado de ponta a ponta com prova real. (1) Pergunta objetiva real: a 1a execucao OpenCode (`ses_d557c0581ffeFQ1XjhvcMka7Au`, 00:05:05Z-00:07:32Z) perguntou se o registro E-077 do "chutou" da IF-20261224-006 entra agora nesta ordem ou fica pendencia nomeada, e qual a evidencia da resposta. (2) O gestor ponderou e respondeu com evidencia: registrar o E-077 agora (ordem aprovada 18:07, pos. 20.9206; relatos 011/015 pedem a decisao; E-076 e o ultimo), mantendo a correcao/revalidacao do `f369779` como pendencia nomeada do NMarlon; a 2a execucao aplicou a resposta no commit `6a0b3da`. (3) Pre-averiguacao: no log real as 2 perguntas detectadas ficam com disposicao `respondida` e `achados=0` (exit 0); em copia do JSONL com relato sem a resposta -> exit 2 com 2 achados `PERGUNTA-OPENCODE` leves do `order_id` IF-20261224-016; na copia com `excecao` (regra `PERGUNTA-OPENCODE`, escopo IF-20261224-016) ou `precedente` (veredito 407) antes -> exit 0, `achados=0`, eximido (sem legalismo). Baseline reconferida: 006 exit 2 com exatamente 1 achado leve; 005/007/011/015 exit 0; `PerguntasOpenCodeTest` 8 testes OK; JSONL real intocado (`sha256` 51e23107...). E-077 e a secao `## Certificacao viva (2026-12-24, IF-20261224-016)` estao no commit `6a0b3da`.

## status

CONCLUIDO — escopo unico entregue e medido na fonte; 2-Gestor com 1 commit OpenCode + commits do gestor; 2.3 - Fiscal sem codigo alterado; push 2-Gestor 0/0; Fiscal sem remoto.

## arquivos_alterados

- `2-Gestor`: `DOCS/03-ERROS-E-APRENDIZADOS.md` (+8 linhas, E-077) e `DOCS/10-PERGUNTAS-OPENCODE.md` (+7 linhas, secao Certificacao viva) no commit `6a0b3da0d8406aba1d2010f0ac7e12ae596a28d1` (`OPENCODE-WORKSPACE`); brief `f908fe6`, este relato e o adendo de veredito (commits `GESTOR-IF`).
- `2.3 - Fiscal`: `log/industries-flow.jsonl` e relatorios do veredito (commits do proprio fluxo, `GESTOR-IF`); nenhum codigo alterado.
- Fora de repo (scratch): `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\if-cert-perguntas-20261224\` — baselines, `testes-perguntas.txt`, `docs-check.txt`, `e077-rascunho.md`, `ajuste-1.md`, copias do JSONL e JSONs.

## comandos_executados

- Gestor (esta sessao): `despachante.py status` global + `fiscal.py teto --json`; `registrar-ordem`/`despachar` na mesma chamada (seq 409/410); `commit-agent.sh GESTOR-IF` + push; `oc-brief.ps1 -Detach` 2x (1a: `ses_d557c0581ffeFQ1XjhvcMka7Au`, exit 0, `opencode-go/deepseek-v4.1-flash` apos free esgotado; 2a: `ses_d5574aa20ffekVyj7ePIF5oN1u`, exit 0, `opencode/deepseek-v4.1-flash-free`); pre-averiguar real; copia do JSONL; `relato`/`fechar`.
- OpenCode (delegado): 1a — baseline (5 `pre-averiguar` + `python -m unittest test_fiscal.PerguntasOpenCodeTest`, `Ran 8 tests in 83.534s OK`), rascunho `e077-rascunho.md`, pergunta objetiva; 2a — E-077 + secao de certificacao e commit `6a0b3da`.

## evidencia

- Passo 0 (20:52-20:55 BRT / 23:52-23:55Z): `pausa=false` e `em_execucao=[]` em IF, P-01..P-06, P-09..P-18 e IF-MODELOS; sem claim; ultimo tick `skip sem-ordem-pendente` (21:00:24); nenhum `opencode run` vivo; registro+despacho na mesma chamada (seq 409/410), `em_execucao: [IF-20261224-016]`.
- Teto (`fiscal.py teto --json`, 21:00): `percentual_atual=19.0`, `consumo_dia_pp=5.0`, `media_permitida_pp_dia=3.55`, `projecao_fim=119.0`, `dias_restantes=20`, `gatilho=true`, `excecoes_teto=[seq 356 TETO IF ate 2027-01-01T02:59:59Z]`. Sem bloqueio do fiscal; projecao acima do teto temporario de 110% fica para decisao do NMarlon.
- Baseline (21:05 BRT): 006 exit 2, exatamente 1 achado `PERGUNTA-OPENCODE` leve (sessao `ses_d58eff770ffeKPEs0ryuHG7ID3`); 005/007/011/015 exit 0; `sha256` do JSONL `51e23107e2f9cfc111db22b3d036b83d74b6e7c8432b41132b1bdb681c8528b5` antes = depois; doc canonico com 54 linhas, ponteiros em `00-INDICE.md:23` e `RESUMO-1-PAGINA.md:93`.
- Prova viva: 1a execucao (00:05:05Z-00:07:32Z) fez a pergunta; o gestor respondeu (`## Perguntas do OpenCode` abaixo); a 2a execucao (00:13:08Z-00:14:03Z) aplicou a resposta no commit `6a0b3da` (+15 linhas em 2 arquivos).
- `pre-averiguar --order IF-20261224-016` no log real, depois do relato registrado: `sessoes=3`, 2 perguntas (ambas `respondida`), `achados=0`, exit 0.
- Copia do JSONL no scratch (base `51e23107...`): com relato sem resposta -> exit 2, 2 achados `PERGUNTA-OPENCODE` leves (`order_id` IF-20261224-016, `sem_resposta`); com `excecao` registrada antes -> exit 0, `achados=0`, 2 `excecoes_aplicadas`; com `precedente` (veredito seq 407) -> exit 0, `achados=0`, 2 `excecoes_aplicadas`. JSONL real com `sha256` inalterado por todas as consultas.
- Commits com trailer `Ordem: IF-20261224-016` em `2-Gestor`: `f908fe6` (GESTOR-IF brief), `6a0b3da` (OPENCODE-WORKSPACE docs), relato e adendo (GESTOR-IF); `origin/master...HEAD = 0 0`.

## nao_testado

- O achado historico da 006 segue `sem_resposta` no log (anterior a regra; nao reaberto). A correcao/revalidacao do `f369779` nao foi decidida (pendencia nomeada).
- A heuristica apontou 2 trechos na 1a execucao (a pergunta real e a citacao da pergunta historica da 006 na linha do baseline-006); so o primeiro e pergunta nova; o segundo foi tratado como citacao e tambem registrado.
- As copias do JSONL sao fixtures em scratch (nao valem como decisao real); o log real nao recebeu `excecao`/`precedente`.

## riscos

- Consumo: `projecao_fim=119.0%` acima do teto temporario de 110% (excecao seq 356) — decisao do NMarlon; gasto minimo (2 execucoes curtas).
- `opencode/deepseek-v4.1-flash-free` esgotou na 1a execucao e funcionou na 2a; a 1a caiu para `opencode-go/deepseek-v4.1-flash` (tier vigente).
- Scratch efemero (~24h); numeros e caminhos ficam neste relato e no log do Fiscal.

## proximo_passo

- NMarlon: decidir a correcao/revalidacao do `f369779` da IF-20261224-006 (pendencia nomeada; nada foi assumido nesta ordem).
- Publicar o veredito no adendo `briefs/2026-12-24-if-20261224-016-certificar-perguntas-opencode-veredito-fiscal.md` e commitar log/relatorio no Fiscal (GESTOR-IF).

## Delegacao

- OpenCode (delegado): 1a — baseline, suite `PerguntasOpenCodeTest` (8 OK), rascunho E-077 e pergunta objetiva real (`ses_d557c0581ffeFQ1XjhvcMka7Au`); 2a — E-077, secao de certificacao e commit `6a0b3da` (`ses_d5574aa20ffekVyj7ePIF5oN1u`).
- Gestor (nao delegado): Passo 0, registro/despacho/brief, resposta a pergunta, testes em copia do JSONL, pre-averiguacao real, relato/fechamento, push e adendo — atos de contrato e conferencia.

## Perguntas do OpenCode

- Sessao `ses_d557c0581ffeFQ1XjhvcMka7Au` (1a execucao): pergunta sobre o registro E-077 do "chutou" da IF-20261224-006 (entra agora nesta ordem ou fica como pendencia nomeada) e qual a evidencia da resposta. respondida com evidencia: registrar o E-077 agora nesta ordem; a correcao/revalidacao do `f369779` fica pendencia nomeada do NMarlon. Evidencia: ordem aprovada (posicao 20.9206, 2026-12-24 18:07), relato IF-20261224-011 (`proximo_passo`), relato IF-20261224-015 (`proximo_passo`), `03-ERROS-E-APRENDIZADOS.md` com E-076 como ultimo, E-077 no commit `6a0b3da`.
- Mesma sessao, trecho de citacao na linha de evidencia do baseline-006 (pergunta historica da IF-20261224-006: se `f369779` e o HEAD aceito ou se o criterio e reescrito): respondida com evidencia: consta do E-077 (fatos); a correcao/revalidacao fica pendencia nomeada do NMarlon; nada foi assumido nesta ordem.

## Onde está registrado

- Brief: `2-Gestor/briefs/2026-12-24-if-20261224-016-certificar-perguntas-opencode.md` (evento brief seq 411, `sha256` 12aa03a8...).
- Docs: `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md` (E-077) e `DOCS/10-PERGUNTAS-OPENCODE.md` (Certificacao viva), commit `6a0b3da`.
- Evidencias: scratch `if-cert-perguntas-20261224` (fora de repo); logs `2-Gestor/logs/oc-20261224-if-20261224-016-cert.log` e `oc-20261224-if-20261224-016-aplicar.log`; `2.3 - Fiscal/log/industries-flow.jsonl`.

Ordem: IF-20261224-016
