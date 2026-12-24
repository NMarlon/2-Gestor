# IF-20261224-015 — plano-pacote-regras-painel-goal-perguntas (relato)

## RESULTADO

CONCLUÍDO — plano reavaliado do pacote executado por peça, só no gap comprovado. (1) Painel em tempo real: verificado no ar e honesto; divergência provada no batimento de sessão longeva corrigida (`906558f`) e provada ao vivo — topo `Rodando · IF-20261224-015 · IF · perfil default · última atividade há 1 min`, sessão `api_1798145497_355bc6d6 · ativa`. (2) Perguntas do OpenCode: doc canônico `10-PERGUNTAS-OPENCODE.md` + ponteiros; `fiscal.py pre-averiguar` e achado leve `PERGUNTA-OPENCODE` no `auditar` (só com `--order`); IF-20261224-006 exit 2 com exatamente 1 achado (a pergunta do `f369779`, o "chutou"); 005/007/011 exit 0; 8 testes novos e suíte 83 OK; JSONL intacto. (3) `/goal` com coleira: `09-GOAL-OPENCODE.md` ganhou "Acionamento com coleira" (API `POST /api/session/<id>/command`, teto 110% via `fiscal.py teto`, parada, conferência com evidência); prova real no scratch: goal `complete` rounds=1, `goal-proof.txt` = `OK` (2 B, sha256 `565339bc…`), `clear` removeu a chave; 3 casos ruins sem goal ativo; consumo 19,0% antes/depois. Veredito do fiscal no adendo próprio (fora deste arquivo).

## status

CONCLUIDO — escopo único entregue, testado e medido na fonte; 4 repos tocados (3 commits OpenCode + 1 ajuste), push 2-Gestor/Site 0/0, 2.1/Fiscal sem remoto.

## arquivos_alterados

- `2-Gestor` (`5c6d9d5`): `DOCS/10-PERGUNTAS-OPENCODE.md` (novo), `DOCS/00-INDICE.md`, `DOCS/09-GOAL-OPENCODE.md`; brief `b1b5a81`, este relato e adendo (commits GESTOR-IF).
- `2.1 - Industries Flow` (`c34158a`): `RESUMO-1-PAGINA.md` (ponteiro).
- `2.3 - Fiscal` (`3acb6ed`): `scripts/fiscal.py` (`pre-averiguar`, `PERGUNTA-OPENCODE`, `teto`), `scripts/test_fiscal.py` (8 testes novos); log/relatório do veredito em commit próprio.
- `Site TechFinder Servicos` (`906558f`): `scripts/sincronizar_fila_estado.py` (sessão longeva que sobrepõe a janela), `scripts/test_sincronizar_fila_estado.py` (+2 testes).
- Fora de repo: `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\goal-proof-20261224\` (evidências da prova do goal).

## comandos_executados

- MegaMan: `despachante.py status` global + 9 projetos; `registrar-ordem`/`despachar` (seq 401/402), `brief` (seq 403), `commit-agent.sh GESTOR-IF`, push; `oc-brief.ps1 -Detach` 2× (brief 015; ajuste do batimento), logs `oc-20261224-if-20261224-015-pacote.log` e `oc-20261224-if-20261224-015-ajuste-batimento.log` (`exit=0`, `modelo_usado=opencode-go/deepseek-v4.1-flash`, `tentativas=2`; free esgotado).
- OpenCode (delegado): docs, `fiscal.py`, testes e prova real do `/goal` (run 1, `ses_d560e1a8effeQZsGyCCYa0yceY`); ajuste do batimento no Site (run 2, commit `906558f`).
- Gestor/MegaMan (verificação): `test_sincronizar_fila_estado.py` (29 OK), `test_painel_industries_flow.php` (`PASS=*** FAIL=0`), `test_hook_painel.py` (9 OK); 8 testes novos por `-k` (8× `Ran 1 test ... OK`); `pre-averiguar` 006/005/007/011; `teto --json`; sonda ao vivo do painel (401/200/200).

## evidencia

- Passo 0 (17:53 BRT): `pausa: false` e `em_execucao: []` em IF, P-04, P-16, P-13, P-03, P-05, P-06, P-17, P-18.
- P1: suítes 29 OK / `PASS=*** FAIL=0` (inclui 11 min avisa e 9 min não avisa) / 9 OK; log do sync `21:57:35Z ok bytes=23073 fila=5 exec=1`; no ar 18:57 BRT: 401/200/200, topo `Rodando · IF-20261224-015 · IF · perfil default · última atividade há 1 min`, `Sessão api_1798145497_355bc6d6 · ativa`, `Estado gerado em 18:57`, sem "possivelmente desatualizados". Antes do ajuste (18:47): `última atividade não informada no estado` porque a sessão (`started_at` 20:51:37Z) começou antes do despacho (21:18:35Z) — divergência provada e corrigida.
- P2: `pre-averiguar --order IF-20261224-006` → exit 2, 1 achado `PERGUNTA-OPENCODE` leve: "Validar com GESTOR/NMarlon se `f369779` ... HEAD aceito..." (sessão `ses_d58eff770ffeKPEs0ryuHG7ID3`); 005/007/011 → exit 0, 0 achados; `sha256` do JSONL antes = depois `db3de434…`; suíte completa `Ran 83 tests in 650.589s` OK (`test_fiscal_full.txt`).
- P3: `teto --json`: `percentual_atual=19.0`, `consumo_dia_pp=5.0`, `projecao_fim=119.0`, `dias_restantes=20`, `excecoes_teto=[seq 356, TETO, IF, ate 2027-01-01T02:59:59Z]`. Prova: sessão `ses_d56063b01ffewN9MZiHZCUU6EN`; goal `d3e54092…` `active` → `paused` (free: "Free usage limit reached") → `resume` no `opencode-go/deepseek-v4.1-flash` → `complete` `rounds=1`/`maxRounds=50`; `goal-proof.txt` 2 B `OK` sha256 `565339bc4d33d72817b583024112eb7f5cdf3e5eef0252d6ec1b9c9a94e12bb3`; `clear` rc 0 e chave removida do `kv`; tokens da prova 10.093 in / 595 out / 170 reasoning; casos que falham: vazio → `Usage: /goal <objective> | pause | resume | clear`; 4001 chars → `limited to 4000 characters`; `Fix the deploy bug` recusado pela checklist — nenhum criou goal.
- Commits com trailer `Ordem: IF-20261224-015`: `5c6d9d5`, `c34158a`, `3acb6ed`, `906558f` (todos `OPENCODE-WORKSPACE`); `2-Gestor` `origin/master...master = 0 0`; `Site` `origin/main...HEAD = 0 0`; 2.1 e Fiscal sem remoto.

## nao_testado

- `auditar` real da 015 só no `fechar` (a cobertura de `PERGUNTA-OPENCODE` foi por fixtures + `pre-averiguar` nos dados reais).
- O cap do goal (1 min/3000 tokens) é instrução textual (o plugin não tem enforcement nativo); a sessão da prova gastou ~10,9k tokens no total e o consumo mensal medido segue 19,0% (`stats.jsonl` não recoletado após a prova).
- `excecao`/`precedente` para `PERGUNTA-OPENCODE` só em fixture, não em log real.

## riscos

- Projeção do teto no ritmo de hoje: 119,0% > teto temporário 110% (exceção seq 356) — decisão de consumo é do DEV/MegaMan; o cap de goals deve seguir mínimo.
- O serviço de fundo do OpenCode caiu com `SQLiteError: disk I/O error` às 21:08Z (após sonda); o `serve --service` preso foi encerrado e `service start` com PATH limpo (sem git do WindowsApps) recuperou — se repetir, mesmo procedimento.
- O modelo free `opencode/deepseek-v4.1-flash-free` está esgotado; os runs caíram para `opencode-go/deepseek-v4.1-flash` (pago).
- A pré-averiguação é heurística: aponta para revisão humana; não absolve nem pune.

## proximo_passo

- MegaMan/Fiscal: auditar e fechar; veredito no adendo `briefs/2026-12-24-if-20261224-015-pacote-regras-painel-goal-perguntas-veredito-fiscal.md` e log/relatório no commit do Fiscal.
- Revisão humana do achado `PERGUNTA-OPENCODE` da IF-20261224-006 (o "chutou"): decidir E-xxx/correção enfileirada; a regra nova já vale para as próximas ordens.
- `fila-pendente.json` (2.1) segue de 03:05Z sem as posições novas; atualizar quando o MegaMan tiver a fila vigente.

## Delegacao

- **OpenCode (delegado):** docs `10-PERGUNTAS-OPENCODE.md`/`09-GOAL-OPENCODE.md`/ponteiros, `fiscal.py` (`pre-averiguar`/`PERGUNTA-OPENCODE`/`teto`), 8 testes, prova real do `/goal` no scratch, ajuste do batimento no Site — provado pelos commits `5c6d9d5`, `c34158a`, `3acb6ed`, `906558f` (`OPENCODE-WORKSPACE` + trailer) e logs `exit=0`.
- **Gestor/MegaMan (não delegado):** Passo 0, registro/despacho/brief/relato/fechamento, verificação independente (suítes, `pre-averiguar`, `teto`, sonda ao vivo), push — atos de contrato e conferência do papel.

## Perguntas do OpenCode

- Nenhuma: o texto final do OpenCode (runs 1 e 2) não traz pergunta objetiva ao gestor; `pre-averiguar --order IF-20261224-015` deu 0 perguntas e 0 achados.

## Onde está registrado

- Brief: `2-Gestor/briefs/2026-12-24-if-20261224-015-pacote-regras-painel-goal-perguntas.md` (evento brief seq 403).
- Docs: `2-Gestor/DOCS/10-PERGUNTAS-OPENCODE.md`, `2-Gestor/DOCS/09-GOAL-OPENCODE.md`, `2.1 - Industries Flow/RESUMO-1-PAGINA.md`.
- Scripts: `2.3 - Fiscal/scripts/fiscal.py` (`pre-averiguar`/`teto`), `Site TechFinder Servicos/scripts/sincronizar_fila_estado.py`.
- Evidências: `…\hermes\cache\scratch\goal-proof-20261224\`; logs `2-Gestor/logs/oc-20261224-if-20261224-015-*.log`; Fiscal `log/industries-flow.jsonl`.

Ordem: IF-20261224-015
