# Brief · IF-20261224-003 · Fase B5: auto-recuperação de bloqueios conhecidos (AGENTS/SOUL, Hermes fora, sessão parada)

**order_id:** `IF-20261224-003`
**Projeto:** IF · **Origem:** DEV via MegaMan (fila aprovada posição 20.94; decisão NMarlon 2026-12-23 12:31, plano fluxo eficiente — Fase B5).
**Repos do despacho:**
- `C:\MarlonScripts\2-Gestor` (`origin` master) — `scripts\auto_recuperacao.py` (novo), `scripts\testes\test_auto_recuperacao.py` (novo), `DOCS\00-INDICE.md`
- `C:\MarlonScripts\2.1 - Industries Flow` (SEM remoto) — `DOCS\AUTO-RECUPERACAO.md` (novo), `RESUMO-1-PAGINA.md`
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; **todo commit desta ordem leva, em linha própria, o trailer `Ordem: IF-20261224-003`**.
**Push:** não faça push; o gestor faz o push do 2-Gestor antes de fechar.

## Contexto já verificado (não re-investigue)

- Fase B5 do plano (`plano-fluxo-eficiente-2026-12-23.md`, item B5): "bloqueio AGENTS/SOUL, Hermes inacessível e sessão parada viram playbook automático (escala ao MegaMan na hora, regra do rio, retomada em sessão nova com inventário) sem esperar ele voltar".
- Peças existentes que devem ser **reusadas** (não reimplemente, não edite):
  - `2-Gestor\scripts\ponte_api_perfil.py` (Fase B3). Flags globais ANTES do subcomando: `--base-url` (default `http://127.0.0.1:8642`), `--registro` (default `2-Gestor\logs\ponte-registro.jsonl`), `--hermes-home` (env `HERMES_HOME` ou `%LOCALAPPDATA%\hermes`), `--limite-min 20`, `--timeout 30`. `status --json` devolve só ordens abertas: `[{"order_id","perfil","run_id","status","idade_s","inatividade_s","travada":bool}]`; `travada=true` = run não-terminal com inatividade >= limite. `contingencia --order <id> --arquivo <nota> [--motivo <txt>] [--limite-min N] --json` para o run travado: para o run antigo, cria sessão nova no mesmo perfil e manda a nota (recusa texto igual ao já despachado; **teto 2 contingências por ordem** → exit 2 `skip: teto-contingencias ...`); exit 0 ok / 2 skip / 1 erro.
  - `2-Gestor\scripts\cron-disparar.py`: dispara a próxima ordem aprovada pendente via `hermes -p <perfil> -z "<ordem curta>"` destacado (DETACHED_PROCESS); travas: domingo nunca, trava de duplicação global (`em_execucao` em qualquer projeto → skip), pausa/rio, gate, mapa `PERFIS` (`IF→default`, `P-03→jessica-p03`, `P-04→techfinder-p04`, `P-05→painel-p05`, `P-06→ctm-p06`, `P-07→pdf-tts`, `P-11→matematico`, `P-12→filefuse`, `P-13→researcher`, `P-16→macrohard-p16`, `P-17→plusplus-p17`); exit 0 skip / 2 disparou / 1 erro. É o caminho alternativo por CLI local (não usa a API HTTP do gateway).
  - `2.3 - Fiscal\scripts\despachante.py status` (sem `--projeto`): imprime JSON com `em_execucao` (lista), `pausa` (bool), `pausa_motivo`, `proxima_aprovada`, `ordens[]` (`order_id`, `projeto`, `estado` pendente/em_execucao/concluida/bloqueada, `despachada`, `fechada`, `gate`). `ociosidade --json [--limite-min N]` devolve `pendentes`, `proxima {order_id, projeto}|null`, `em_execucao`, `pausa`; a `proxima` já aplica a regra do rio (pula projeto pausado e projeto com ordem em execução).
  - `2.3 - Fiscal\scripts\vigia_sessao.py` (Fase 3/007): padrão da casa para vigia determinístico — estado próprio em JSON, `--dry-run`, `--now ISO`, teto 2, sem loop, **não** altera o JSONL do Fiscal.
  - Gateway do Hermes: listener único `127.0.0.1:8642`; `GET http://127.0.0.1:8642/health` é anônimo e responde `200 {"status":"ok","platform":"hermes-agent","version":"1.0.5"}` (medido nesta ordem). Perfil `default` na raiz; perfis de projeto em `/p/<perfil>/...` com chave no `.env` do perfil (nunca imprimir chave; o `/health` não usa chave).
  - JSONL do Fiscal (`2.3 - Fiscal\log\industries-flow.jsonl`): append-only, só scripts escrevem; para estado das ordens use `despachante.py status` (subprocesso). Ele pode ser lido em somente leitura para o inventário (últimos eventos da ordem).
  - Windows Task Scheduler: existe `IndustriesFlow-SyncEstadoPainel` (Ready; `pythonw.exe`, repetição a cada 5 min, `WorkingDirectory`, `ExecutionTimeLimit PT10M`, `MultipleInstances IgnoreNew`), criada por PowerShell `Register-ScheduledTask` sem admin (`LogonType InteractiveToken`). É o padrão de agendador sem IA que roda mesmo com o Hermes/gateway fora.
  - `hermes` está no PATH (`hermes --version` → `Hermes Agent v1.0.5 · stable`); Python da máquina `C:\Users\Marlon\AppData\Local\Programs\Python\Python311\python.exe` (3.11), `pythonw.exe` ao lado.
  - `2-Gestor\logs\` é ignorado pelo git (`.gitignore`: `logs/`). `2-Gestor` tem remoto e está em dia; `2.1` e `2.3 - Fiscal` são SEM remoto.

## Escopo único

### 1. `2-Gestor\scripts\auto_recuperacao.py` (novo) — playbook determinístico dos 3 bloqueios conhecidos

Python 3.11 stdlib, sem IA, sem rede externa (só probe local do gateway e subprocessos dos scripts oficiais). Tem de rodar também com `pythonw.exe` (sem console): no `main`, se `sys.stdout`/`sys.stderr` forem `None`, redirecionar para `os.devnull`.

**CLI:**

```
python scripts\auto_recuperacao.py detectar   [--json] [--now ISO] [--order IF-...]
python scripts\auto_recuperacao.py sinalizar  --tipo agents_soul --order IF-... [--perfil <perfil>] [--detalhe "<texto>"]
python scripts\auto_recuperacao.py executar   [--dry-run] [--json] [--now ISO] [--order IF-...] [--limite-min 20]
```

Flags comuns (defaults): `--log-fiscal` (`C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`), `--despachante-script` (`C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py`), `--registro-ponte` (`C:\MarlonScripts\2-Gestor\logs\ponte-registro.jsonl`), `--ponte-script` (`C:\MarlonScripts\2-Gestor\scripts\ponte_api_perfil.py`), `--cron-script` (`C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py`), `--base-url` (`http://127.0.0.1:8642`), `--hermes-home`, `--hermes-cmd` (`hermes`; aceita linha de comando com espaços, ex.: `"C:/.../python.exe C:/.../fake.py"`, dividida por `shlex.split(..., posix=False)` com strip de aspas — para os testes usarem fake), `--saida-dir` (`C:\MarlonScripts\2-Gestor\logs\auto-recuperacao`), `--journal` (`C:\MarlonScripts\2-Gestor\logs\auto-recuperacao.jsonl`), `--estado` (`C:\MarlonScripts\2-Gestor\logs\auto-recuperacao-estado.json`), `--cooldown-min 15`, `--max-retomadas 2`, `--timeout 5` (probe HTTP).

**Detecção (critérios exatos):**

1. `sessao_parada` — rodar `[sys.executable, --ponte-script, <flags globais>, "status", "--json"]` e marcar cada item com `travada: true`, cruzado com o status do despachante (ordem despachada e não fechada). `--order` filtra.
2. `hermes_fora` — `GET <base-url>/health` (sem auth, timeout `--timeout`) falha (exceção/timeout/HTTP != 200) **e** há trabalho na fila: `em_execucao` não vazio OU `proxima_aprovada` não nulo em `despachante.py status`. `order_id` = `null` (global); evidência = erro sanitizado (sem chave).
3. `agents_soul` — arquivo de sinal em `--saida-dir\sinais\agents_soul-<order_id>.json` (escrito por `sinalizar`) de ordem aberta (despachada e não fechada no status). Conteúdo: `{"tipo":"agents_soul","order_id","perfil"|null,"detalhe","ts"}`.

**`sinalizar`**: exige `--tipo agents_soul` e `--order`; grava o JSON do sinal em `--saida-dir\sinais\agents_soul-<order>.json` (cria a pasta), imprime `sinal ok <caminho>`, exit 0. É o gatilho de 1 comando que a sessão bloqueada roda ao bater no bloqueio natural de AGENTS.md/SOUL.md da ferramenta do Hermes; o resto é o playbook.

**`detectar`**: só lê; imprime um bloco por bloqueio (`tipo`, `order_id`, `projeto`, `evidencia`) ou `sem bloqueios`; `--json` devolve `{"bloqueios":[{tipo, order_id, projeto, evidencia}]}`; exit 0 sempre (nunca grava).

**`executar`** (o playbook; por bloqueio detectado, nesta ordem):

a) **Escalação ao MegaMan na hora** — escreve `--saida-dir\escalacao-<tipo>-<alvo>-<AAAAMMDDTHHMMSSZ>.md` (alvo = order_id ou `global`), 1 página markdown: título, order_id/projeto, tipo do bloqueio, evidência medida (status/inatividade/erro/timeout), o que o playbook fez (ações e exit codes), o que se pede ao MegaMan (decisão), e para `agents_soul` a solução conhecida (regras 14/15: edição de AGENTS.md/SOUL.md de perfil só via OpenCode delegado — brief com o texto literal, arquivo no caminho do perfil fora de repo git, brief commitado no 2-Gestor com trailer; nunca pela ferramenta do Hermes). Pula a escrita se já houver escalação para (tipo, alvo) dentro do cooldown (`--cooldown-min`, pelo estado).

b) **Regra do rio (não segurar a fila; sem pausar projeto e sem mexer no JSONL do Fiscal)**:
   - `hermes_fora`: roda `[sys.executable, --cron-script]` (caminho alternativo por CLI local, com todas as travas do cron; exit 0 skip / 2 disparou / 1 erro) e grava a linha/exit na escalação e no journal. Cooldown por (tipo=`hermes_fora`).
   - `sessao_parada`/`agents_soul`: roda `[sys.executable, --despachante-script, "ociosidade", "--json", "--limite-min", "0"]` e grava `proxima`/`em_execucao`/`pausa` na escalação (a `proxima` já aplica a regra do rio). Não despacha outra ordem e não pausa o projeto.

c) **Retomada em sessão nova com inventário** (teto `--max-retomadas`, default 2, por `order_id`, contado no estado; no teto NÃO retoma: escalação diz `teto de retomadas atingido — decisão do MegaMan`):
   - Nota de retomada de 1 página em `--saida-dir\retomada-<order>-<n>.md` com inventário determinístico: order_id, projeto, perfil, tipo do bloqueio, run_id/sessão quando houver, estado no despachante (`estado`, `em_execucao`), últimos 10 eventos da ordem no log do Fiscal (`seq tipo resultado ts`), repos+bases do evento `despacho` da ordem (quando achável no log), o que já existe (`brief`/`relato`/`fechamento` presentes ou não). Inclui: (i) `sessao_parada`: "não reenvie a ordem; continue do inventário"; (ii) `agents_soul`: a solução conhecida (regra 14/15 — delegar a edição de AGENTS/SOUL ao OpenCode via brief com o texto literal; não usar a ferramenta do Hermes nesses arquivos). A nota NUNCA é igual ao texto da ordem original (`sha256` diferente).
   - `sessao_parada`: roda `[sys.executable, --ponte-script, <flags globais>, "contingencia", "--order", <id>, "--arquivo", <nota>, "--motivo", "auto-recuperacao: sessao parada (inatividade >= <N> min)", "--limite-min", <N>, "--json"]` — o ponte para o run antigo, cria sessão nova no mesmo perfil e envia a nota. Exit 0 = retomada ok; exit 2 (ex.: teto de contingências) ou 1 = registra na escalação e NÃO insiste.
   - `agents_soul`: se a ordem tem run aberto no registro da ponte (item de `ponte_api_perfil.py status --json`), usa o mesmo caminho `contingencia` acima; senão dispara sessão nova por CLI: `[hermes-cmd..., "-p", <perfil>, "-z", <conteúdo da nota>]` destacado (`DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP`, stdin/stdout/stderr DEVNULL, como o `disparar` do cron-disparar.py) e grava o `pid`. Perfil: `--perfil` do sinal; senão o mapa `PERFIS` igual ao do `cron-disparar.py`; projeto vem do status do despachante.

**Estado e journal** (só fora do JSONL do Fiscal):
- `--estado` (JSON): `{"schema":1,"atualizado_em":ISO,"ordens":{"<order>":{"retomadas":n,"ultima_retomada":ISO}},"bloqueios":{"<tipo>|<alvo>":{"ultima_acao":ISO,"escalacao":path,"resultado":str}}}`. Ausente/corrompido = vazio (nunca derruba).
- `--journal` (JSONL append-only, 1 linha por ação): `{"ts","evento":"recuperacao","tipo","order_id","projeto","acao":"escalacao|retomada|rio|skip","resultado","exit","arquivo","detalhe"}`. Sem bloqueio: NÃO grava nada, sai 0, silencioso.
- `--dry-run`: imprime o que faria (`--json` incluso), não escreve arquivo/estado/journal e não executa subprocesso de ação (detecção pode rodar os subprocessos de leitura: status da ponte/despachante e probe).
- Exit codes: `detectar` 0 sempre; `executar` 0 = nada a fazer, 2 = agiu (ou agiria, no `--dry-run`), 1 = erro real (sem traceback); `sinalizar` 0 ok / 1 erro.
- `--order` filtra detecção/ação a uma ordem. Cooldown afeta só a repetição de escalação/ação do mesmo (tipo, alvo) dentro de `--cooldown-min`.
- Nunca imprimir/gravar segredo; o script nem lê chaves (quem lê é o `ponte_api_perfil.py`); o probe de `/health` é anônimo.

### 2. `2-Gestor\scripts\testes\test_auto_recuperacao.py` (novo)

`unittest`, subprocesso no script real (como `test_ponte_api_perfil.py`/`test_cron_disparar.py`), tudo em `tempfile` (nunca tocar log real, registro real, gateway real, hermes real): fakes via `--despachante-script`, `--ponte-script`, `--cron-script`, `--hermes-cmd`, log do Fiscal fixture, `--base-url` apontando para stub HTTP local (health ok/falha). Casos mínimos:

1. `detectar` sem bloqueio (health ok, sem sinal, sem travada) → `{"bloqueios":[]}`, exit 0, nada gravado.
2. `hermes_fora`: health falha + status com pendente → `detectar` acha `hermes_fora`; `executar --dry-run` exit 2 sem escrever nada; `executar` grava escalação + chama fake cron-disparar + journal, exit 2.
3. `sessao_parada`: fake `ponte_api_perfil.py status --json` devolve `travada: true` para ordem aberta → `executar` gera `retomada-<order>-1.md` com inventário (order, projeto, eventos, falta de relato/fechamento) e chama fake ponte `contingencia ... --arquivo <nota> ...` (argv gravado), journal `acao=retomada`, exit 2.
4. `sessao_parada` com `contingencia` fake exit 2 (teto) → sem retry infinito; escalação diz teto; journal registra exit 2.
5. Teto `--max-retomadas 2`: estado com 2 retomadas → não chama contingencia; escalação com `teto de retomadas`.
6. `agents_soul`: `sinalizar` grava o sinal; `executar` gera escalação (com a solução conhecida) + nota de retomada (com a instrução do OpenCode) e dispara fake `hermes -p <perfil> -z <nota>` (argv gravado), journal; segunda execução dentro do cooldown não repete escalação; após 2 retomadas não dispara mais.
7. `agents_soul` com ordem presente no fake status da ponte → usa `contingencia` (não o CLI).
8. `--dry-run` não escreve arquivo/estado/journal nem chama fake.
9. Estado corrompido não derruba (trata como vazio).
10. Exit/JSON: `detectar --json` no formato; `executar` sem bloqueio exit 0 e silencioso.

Rodar: `python scripts\testes\test_auto_recuperacao.py -v` → `Ran N tests ... OK`.

### 3. Docs

- `2.1 - Industries Flow\DOCS\AUTO-RECUPERACAO.md` (novo): contrato da Fase B5 — os 3 bloqueios conhecidos com o critério exato de detecção, o playbook (escalação ao MegaMan na hora, regra do rio, retomada em sessão nova com inventário), tetos (2 retomadas por ordem, cooldown), exit codes, CLI, caminhos (`saida-dir`, journal, estado), como agendar (tarefa `IndustriesFlow-AutoRecuperacao` no Windows Task Scheduler: `pythonw.exe "C:\MarlonScripts\2-Gestor\scripts\auto_recuperacao.py" executar --json`, repetição a cada 5 min, `WorkingDirectory C:\MarlonScripts\2-Gestor`, padrão da `IndustriesFlow-SyncEstadoPainel`; a tarefa é criada pelo gestor), testes, e limites honestos: (i) `sessao_parada` cobre ordens com run aberto no registro da ponte (B3) — ordem disparada por `hermes -p -z` (cron) não tem run registrado; (ii) `hermes_fora` prova o gateway local (`/health`), não o CLI nem perfis individualmente; (iii) o playbook não pausa projeto, não edita o JSONL do Fiscal e não despacha ordem de outro projeto por conta própria (mostra `ociosidade`).
- `2.1 - Industries Flow\RESUMO-1-PAGINA.md`: seção curta "Auto-recuperação de bloqueios conhecidos (Fase B5, IF-20261224-003)" com os 3 bloqueios, o script, a tarefa agendada e o ponteiro para o doc.
- `2-Gestor\DOCS\00-INDICE.md`: linha para `scripts\auto_recuperacao.py` e o doc novo.

## Proibido

- Tocar em `2.3 - Fiscal\log\industries-flow.jsonl`, `2.3 - Fiscal\relatorios\`, `2.3 - Fiscal\scripts\` (esta ordem não muda o Fiscal; só lê/chama os scripts de lá), `2.1 - Industries Flow\espelho-muse\`, `fila-estado.json`, `.env` de qualquer perfil, `SOUL.md`/`AGENTS.md` de perfil.
- Editar `scripts\cron-disparar.py`, `scripts\ponte_api_perfil.py`, `scripts\vigia_sessao.py`, launchers do cron ou as tarefas agendadas existentes; criar tarefa no Task Scheduler (a `IndustriesFlow-AutoRecuperacao` é criada pelo gestor).
- Gravar direto no registro da ponte (`2-Gestor\logs\ponte-registro.jsonl`) ou no JSONL do Fiscal (quem grava é `ponte_api_perfil.py`/despachante); despachar ordem; `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push`, `push --force`.
- Imprimir/gravar segredo; rede externa; IA; `pip install`.

## Critério de aceite (verificável)

1. `python scripts\testes\test_auto_recuperacao.py -v` verde com os casos 1–10 acima (saída crua colada no retorno).
2. `python scripts\auto_recuperacao.py detectar --json` no estado real devolve `{"bloqueios":[]}` (hoje: sem run travado, health 200, sem sinal) e exit 0.
3. `python scripts\auto_recuperacao.py executar --dry-run --json` no estado real: exit 0, nada gravado (conferir `logs\` sem arquivo novo).
4. Commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261224-003` nos 2 repos; `git status --short` limpo (fora ignorados); `grep -n "auto_recuperacao"` e `AUTO-RECUPERACAO` nos docs acham o texto.

## Contrato de retorno

Responder no fim com, literalmente: `RESULTADO`, `status`, `arquivos_alterados` (por repo, com hashes), `comandos_executados`, `evidencia` (saídas cruas dos testes), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado` e a delegação. O relato oficial desta ordem (formato v1) é do gestor.

Ordem: IF-20261224-003
