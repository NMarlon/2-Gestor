# IF-20261225-003 — Auditoria do histórico: plano antes da execução, sessões por gestor, custo das 8 duplicadas e estresse da trava atômica (brief)

- **order_id:** IF-20261225-003
- **Projeto:** IF (fluxo) · **Origem:** DEV via MegaMan — fila aprovada, posição 20.9245 `auditoria-historico-regras`, aprovada por NMarlon em 2026-12-24 09:48 ("quanto antes").
- **Repos do despacho (bases gravadas no despacho seq 456):**
  - `C:\MarlonScripts\2-Gestor` — base `024f60d` (remoto `origin` https://github.com/NMarlon/2-Gestor.git, público)
  - `C:\MarlonScripts\2.3 - Fiscal` — base `47c5940` (sem remoto; `estado/modelos-*` do vigia não entra)
- **Executor:** OpenCode (delegado via `oc-brief.ps1`, identidade `OPENCODE-WORKSPACE`; todo commit desta ordem leva, em linha própria, `Ordem: IF-20261225-003`). O gestor/MegaMan registra/despacha, confere na fonte, escreve o relatório e o relato, faz push (só `2-Gestor`), fecha. **O OpenCode NÃO faz push.**
- **Teto (IF):** exceção `TETO` seq 356 (teto temporário dez/2026 = 110% mensal, escopo IF, até 2027-01-01T02:59:59Z). Leitura 2026-12-25 09:11 BRT (`fiscal.py teto --json`): `percentual_atual=21.0`, `consumo_dia_pp=1.0`, `projecao_fim=40.0`, `gatilho=false`. Respeitar Fluxo de Modelos Grátis Primeiro; se o fiscal bloquear por teto, parar e relatar.

## Plano escrito e reavaliado (aprovado antes de executar)

Auditoria é **somente leitura + relato**: não corrigir código/regras, não reabrir ordem fechada, não tocar em `2.1 - Industries Flow` nem no site principal Tech Finder. O entregável versionado é: (a) coletor determinístico da auditoria (perguntas 1–3) com saídas brutas; (b) teste de estresse isolado da trava atômica por `order_id` do `cron-disparar.py` (pergunta 4); (c) relatório final no relato + doc do gestor. O gestor confere os números na fonte antes de relatar. Nada de número estimado como fato: o que não for recuperável dos registros sai como `nao_medido`/limite declarado.

## Contexto já verificado na fonte (NÃO re-investigue)

O gestor já mediu (2026-12-25 ~09:10 BRT) e usa como **controle** para validar o coletor — os scripts devem **calcular** tudo da fonte, não usar constantes:

- **Fiscal:** `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` tem 454 eventos na base (55 `ordem`, 55 `fechamento`, 56 `despacho`, 57 `brief`, 59 `relato`, 68 `veredito`). Ordens `IF-20261221-001` … `IF-20261225-002`. Corte da regra "planejar antes sempre": 2026-12-24 09:34 BRT (`-03:00`), citado em `2-Gestor\DOCS\09-GOAL-OPENCODE.md` (o pacote canônico em `11-REGRAS-NMARLON-2026-12-24.md` traz 09:48).
- **Pergunta 1 (controle):** 55 ordens; 45 antes do corte e 10 depois. Plano prévio comprovável (brief com ts ≤ 1º commit da própria ordem, arquivo existente e com a literal `Ordem: <order_id>`) em 43/45 antes e 10/10 depois = 53. Sem plano prévio comprovável: `IF-20261221-007` (brief 2026-12-22T03:12:17Z registrado **11m24s depois** do 1º commit `ebbff93` em 2026-12-22T03:00:53Z, `2-Gestor`) e `IF-20261223-009` (brief 2026-12-23T21:03:04Z **54s antes** do 1º commit `863c3f1` em 21:03:58Z, mas o arquivo NÃO contém a literal `Ordem: IF-20261223-009` — F3). Zero ordens "sem nenhum dado": no caso 007 os registros provam ausência de plano antes do 1º commit; no 009 o plano escrito existe antes, mas o registro não o vincula à ordem.
- **Pergunta 2 (controle):** período auditado 2026-12-21 00:00 → 2026-12-25 08:49 BRT. `state.db` dos perfis Hermes (somente leitura): pré-corte 101 sessões (default 54 = 46 api_server + 8 oneshot; macrohard-p16 22; manager-developer-hermes 16; researcher 4; techfinder-p04 2; curriculos-p18 1; plusplus-p17 1; matematico 1). Pós-corte 12 sessões: default 9 (8 api_server MegaMan + 1 oneshot `IF-20261224-014`), macrohard-p16 2 (mesma ordem `IF-20261224-008`, 10:30 e 11:45 BRT), techfinder-p04 1 (`IF-20261224-009`). Sessões pós-corte por perfil/gestor = 4 oneshot de gestor para 3 ordens (008 duas vezes) — a sessão nova por ordem ainda acontece no caminho do cron (`hermes -p <perfil> -z`) e o perfil default (GESTOR-IF) abre sessão api_server por rodada da rede de segurança. A sessão persistente `Gestor` da ponte API (IF-20261225-001) não é usada pelo cron. OpenCode (`opencode.db`, `session_v2`): pré 79, pós 26 sessões (2-Gestor 17; Site-TechFinder 8; scratch 1).
- **Pergunta 3 (controle):** `IF-20261224-006`, perfil `macrohard-p16`: 9 sessões oneshot em 2026-12-24 04:00–06:00 BRT (1 trabalho real + 8 duplicadas). Duplicadas (8) somam `input=1.294.023`, `output=237.731`, `cache_read=27.094.912` (total 28.626.666 tokens; 771 mensagens); a 1ª (07:00:52Z) somou `in=186.381 out=66.610 cr=10.410.240`. Sessão 2 (`07:15Z`) registrou o relato seq 330; as 5 tardias (`08:00Z`–`09:00Z`, só verificação) somam `in=537.173 out=101.139 cr=7.336.704` (total 7.975.016). No OpenCode houve sessão extra "Retomada da IF-20261224-006 após timeout" (`ses_d58eff770ffeKPEs0ryuHG7ID3`, 07:59Z, 273.453 tokens, sem commit; gerou a pergunta E-077). O commit real é `7d25f1f` (OPENCODE-WORKSPACE, 07:14:39Z); commits GESTOR-P16 do caderno/T-P16 em 07:59–08:10Z têm identidade compartilhada e não são atribuíveis a uma sessão.
- **Pergunta 4 (controle):** `cron-disparar.py` cria claim atômico em `<claims-dir>/<order_id>.json` com `os.open(O_CREAT|O_EXCL|O_WRONLY)` antes do `Popen`, atualiza `pid` via `os.replace`; claim ativo (TTL 60 min ou pid vivo) → `skip: disparo-em-andamento <order_id> pid=<pid>` (exit 0); ordem nova tem claim próprio. Teste existente `scripts/testes/test_cron_disparar.py::test_tick_duplo_segundo_pula` cobre o caso sequencial. `--comando-disparo "cmd /c echo"` troca o executável do disparo (não abre sessão Hermes), `--despachante-log <fixture>` usa JSONL temporário, `--claims-dir` e `--log-arquivo` isolam o teste.
- **Git/identidade:** usar `C:/Program Files/Git/cmd/git.exe` (o `git` do PATH falha em subprocesso Python: `WinError 5`); `commit-agent.sh` com caminhos explícitos rodando do cwd do repo; proibidos `git add -A`/`git add .`/`commit -a`/`--amend`/`rebase`/`push --force`. Python 3.11/3.14, stdlib, sem dependências; nada de heredoc em sessão unattended (grave scripts em arquivo).

## Escopo único

Criar em `2-Gestor` dois scripts (stdlib, somente leitura) e rodá-los:

### A. `2-Gestor/scripts/auditoria_historico_regras.py`

CLI: `python scripts/auditoria_historico_regras.py` (imprime tabelas markdown legíveis) e `--json` (imprime JSON com as seções abaixo). Deve rodar em < 120 s. Fontes: JSONL do Fiscal; arquivos de brief; git dos repos dos despachos (cache por `(repo, base)`, `git log --reverse --format=%H%x1f%aI%x1f%B%x1e <base>..HEAD`, trailer por `fiscal_lib.trailers_ordem`); `state.db` dos perfis Hermes (`file:...?mode=ro`, `uri=True`); `opencode.db` (`mode=ro`).

Saídas obrigatórias:
1. `ordens`: uma linha por ordem (55): `order_id`, `projeto`, `ordem_ts`, `fase` (`antes`/`depois` do corte 2026-12-24T09:34:00-03:00), `brief_ts`, `brief_arquivo_existe`, `brief_com_order_id`, `primeiro_commit_ts`, `primeiro_commit_sha`, `fonte` (caminho do brief + seq do evento brief; repo + sha do 1º commit), `plano_previo` (`sim`/`nao`), `motivo` (`brief_depois_do_primeiro_commit`, `brief_sem_order_id`, `sem_brief`, `sem_commit`, `ok`). Totais por fase e classificação; lista explícita das ordens `nao` com motivo.
2. `sessoes_hermes`: por perfil, pré/pós-corte: `sessoes`, `mensagens`, `input`, `output`, `cache_read`; e lista das sessões pós-corte com `inicio_local`, `source`, `titulo`, `order_id` (primeiro `IF-\d{8}-\d{3}` da 1ª mensagem do usuário), tokens. Incluir todos os perfis com sessão no período 2026-12-21 00:00 → 2026-12-25 08:49 BRT.
3. `sessoes_opencode`: por bucket de diretório (`2-Gestor`, `2.3-Fiscal`, `2.1-IndustriesFlow`, `MacroHard-Todo(P-16)`, `Site-TechFinder(P-04)`, `Plus-Plus-3D(P-17)`, `Curriculos(P-18)`, `scratch/temp`, outros), pré/pós: `sessoes`, `input`, `output`, `reasoning`, `cache_read`.
4. `duplicadas_006`: as 9 sessões do `macrohard-p16` cuja 1ª mensagem cita `IF-20261224-006` e `started_at` em 2026-12-24 03:55–06:15 BRT, ordenadas: `id`, `inicio_local`, `fim_local`, `msgs`, `input`, `output`, `cache_read`, `end_reason`, `tipo` (`trabalho_real` = 1ª; `duplicada` = 8); totais das 8 duplicadas; subtotal das 5 tardias (`inicio >= 08:00:00Z`); contagem de sessões OpenCode no mesmo intervalo em `MacroHard-Todo` com tokens (inclui as de token 0).
5. `nao_medido`: lista explícita do que a fonte não permite medir (ex.: separar tokens de verificação vs escrita de artefato dentro da mesma sessão; atribuir os commits GESTOR-P16 07:59–08:10Z a uma das sessões sobrepostas; custo em US$).

Todos os números calculados da fonte — nada de constante copiada do controle; o controle serve para o executor conferir a saída antes de commitar.

### B. `2-Gestor/scripts/testes/test_trava_atomica_stress.py`

Executável por `python scripts/testes/test_trava_atomica_stress.py` (exit 0 se tudo passar; imprime cada passo e o resumo). Ambiente 100% isolado em `tempfile.TemporaryDirectory()`; **nunca** despacha ordem real, **nunca** abre sessão Hermes e **nunca** chama `hermes`/`opencode` (o disparo usa `--comando-disparo "cmd /c echo"`). Passos:
1. Fixture: `despachante.py --log <tmp>/fiscal.jsonl registrar-ordem --order-id IF-20261224-901 --projeto IF --origem teste --decisao teste --descricao teste --ator megaman`.
2. **Caso A (deve falhar o 2º claim):** lançar **8 processos concorrentes** de `cron-disparar.py --simular-agora 2026-12-24T12:00 --despachante <real> --despachante-log <fixture> --log-arquivo <tmp>/estado-disparo.jsonl --claims-dir <tmp>/claims` (sem `--dry-run`, com `--comando-disparo "cmd /c echo"`). Exigir: exatamente 1 processo com exit 2 e stdout `disparo: IF-20261224-901 projeto=IF perfil=default pid=<n>`; exatamente 7 com exit 0 e stdout `skip: disparo-em-andamento IF-20261224-901 pid=<n>`; 1 arquivo em `claims/` (`IF-20261224-901.json`) com `order_id`, `projeto`, `perfil`, `pid` inteiro, `ts`, `ts_epoch`; no JSONL do launcher 1 linha `acao=disparo` e 7 `acao=skip`. Rodar mais uma vez em sequência: exit 0 skip, total continua 1 disparo.
3. **Caso B (deve passar):** segunda fixture `IF-20261224-902` no mesmo `claims-dir` (claim 901 continua lá); rodar 1 processo: exit 2 `disparo: IF-20261224-902 ...`, `IF-20261225-902.json` criado e claim 901 intacto.
4. **Isolamento:** sha256 de `2.3 - Fiscal\log\industries-flow.jsonl`, da lista de `cron/output/estado-disparo.jsonl` real e do diretório real `cron/output/cron-disparo-claims/` antes = depois; nenhum arquivo novo fora do tmp; mensagem final com `CASO A: OK`, `CASO B: OK`, `ISOLAMENTO: OK` e os números.

### C. Rodar e versionar saídas

- `python scripts/auditoria_historico_regras.py > <tmp>/tabelas.md` e `--json > <tmp>/dados.json`; `python scripts/testes/test_trava_atomica_stress.py > <tmp>/trava-stress.txt` (exit 0).
- Commitar em `2-Gestor` (OPENCODE-WORKSPACE + trailer): os dois scripts, o teste e as três saídas em `DOCS/auditoria-historico-regras-2026-12-25/` (`dados.json`, `tabelas.md`, `trava-atomica-stress.txt`). Nenhum outro arquivo.

## Proibido

- Tocar em `2.1 - Industries Flow`, no site principal Tech Finder, em `.env`/segredos/perfis, em `briefs/`, `relato`, `docs/GESTOR.md` ou qualquer arquivo de outra ordem; rodar `hermes`, `opencode run` ou `oc-brief.ps1` real; despachar/registrar ordem real; escrever no JSONL do Fiscal, no `estado-disparo.jsonl` real ou em `cron-disparo-claims/` real; fazer push; `git add -A`/`commit -a`/`--amend`/`rebase`; heredoc em sessão unattended; inventar número ou transformar estimativa em fato; editar o brief registrado.
- Se algo falhar (teste, permissão, divergência do controle), parar o item e relatar honestamente com a saída — não improvisar nem mascarar.

## Critério de aceite (verificável)

1. `auditoria_historico_regras.py --json` calcula da fonte: 55 ordens, 45 antes/10 depois, 53 `plano_previo=sim`, `nao` = `IF-20261221-007` (`brief_depois_do_primeiro_commit`) e `IF-20261223-009` (`brief_sem_order_id`); sessões Hermes 101 pré/12 pós com a tabela por perfil; OpenCode 79 pré/26 pós; `duplicadas_006` = 9 sessões, 8 duplicadas com `input=1294023`, `output=237731`, `cache_read=27094912`, 5 tardias com `total=7975016`; bloco `nao_medido` não vazio. (Controle do gestor; o script deve reproduzir, não ler estas constantes.)
2. `test_trava_atomica_stress.py` sai exit 0 com `CASO A: OK` (1 disparo, 7 recusados com `disparo-em-andamento`), `CASO B: OK` (order_id novo aceito), `ISOLAMENTO: OK` (hashes/listas reais inalterados); nenhum processo `hermes`/`opencode` iniciado.
3. `git log -1` de cada commit novo em `2-Gestor` mostra `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261225-003`; `git status --short` limpo; `git diff --name-only 024f60d..HEAD` no `2-Gestor` contém apenas: `scripts/auditoria_historico_regras.py`, `scripts/testes/test_trava_atomica_stress.py` e os 3 arquivos em `DOCS/auditoria-historico-regras-2026-12-25/`. Nada em `2.3 - Fiscal`.
4. Retorno curto com `RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (incluindo as linhas de resumo do CASO A/B e os totais impressos pelo auditor), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, delegação e trailer.

## Contrato de retorno

Responder curto, em português, com os campos acima e os hashes dos commits. Não emitir pergunta ao gestor se puder decidir dentro deste escopo; se for de escopo/custo/irreversível, escrever uma linha começando por `Decidir ...` citando `GESTOR-IF`.

Ordem: IF-20261225-003
