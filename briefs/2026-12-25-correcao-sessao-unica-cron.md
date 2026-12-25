# IF-20261225-005 — Correção E-081: o cron dispara pela sessão persistente `Gestor` por perfil (ponte) (brief)

- **order_id:** IF-20261225-005
- **Projeto:** IF (fluxo) · **Origem:** DEV via MegaMan — fila aprovada, posição 20.9247 `correcao-sessao-unica-cron` (enfileirada pelo MegaMan 2026-12-25; erro E-081 da auditoria IF-20261225-003).
- **Repos do despacho (bases gravadas no despacho seq 472):**
  - `C:\MarlonScripts\2-Gestor` — base `cb75a32` (remoto `origin` master)
  - `C:\MarlonScripts\2.1 - Industries Flow` — base `ddcbc5e` (sem remoto)
- **Executor:** OpenCode (delegado via `oc-brief.ps1`; identidade `OPENCODE-WORKSPACE`; todo commit desta ordem leva, em linha própria, `Ordem: IF-20261225-005`). O gestor registra/despacha, confere na fonte, faz push e fecha. **O OpenCode NÃO faz push.**
- **Teto (IF):** exceção `TETO` seq 356 (teto temporário dez/2026 = 110% mensal, escopo IF, até 2027-01-01T02:59:59Z). Leitura 2026-12-25 12:50 BRT: `percentual_atual=21.0`, `consumo_dia_pp=1.0`, `projecao_fim=40.0`, `gatilho=false`. Fluxo de Modelos Grátis Primeiro; se o fiscal bloquear por teto, parar e relatar.

## Contexto já verificado (não re-investigue)

- **E-081 (auditoria IF-20261225-003):** no período pós-regra 25a o `cron-disparar.py` abriu 4 sessões oneshot (`hermes -p <perfil> -z`) para 3 ordens (`macrohard-p16` ×2, `techfinder-p04` ×1, `default` ×1), 24,56 M tokens (96,6% cache_read); a sessão persistente `Gestor` da ponte API (IF-20261225-001) não é usada pelo cron. Texto em `2-Gestor\DOCS\03-ERROS-E-APRENDIZADOS.md` (~linha 1524).
- **`2-Gestor/scripts/cron-disparar.py` (566 linhas)** — hoje: `executar()` faz dia → `em_execucao` → pausa/rio/gate → claim atômico (`<claims-dir>/<order_id>.json`, `O_CREAT|O_EXCL`, TTL 60 min ou pid vivo) → `base = shlex.split(args.comando_disparo) if args.comando_disparo else ["hermes"]`; `argv = base + ["-p", perfil, "-z", texto]`; `disparar(argv, args.base, args.aguardar)` (Popen com `DETACHED_PROCESS`; com `--aguardar` espera até 3600 s) → `claim["pid"]=pid` → `emitir(..., "disparo", pid=pid, exit_code=exit_code, codigo=2)`. `emitir()` (linhas 354–386) monta o registro JSONL (`ts, acao, motivo, order_id, projeto, perfil, pid, exit`) e imprime `disparo: <id> projeto=<P> perfil=<perfil> pid=<pid>` (só acrescenta ` exit=<n>` se `exit_code is not None`). Flags: `--dry-run --simular-agora --log-arquivo --despachante --despachante-log --claims-dir --claim-ttl-min --base --json --comando-disparo --aguardar`. `texto_da_ordem(order_id, projeto)` é fixo (`Voce e o gestor do projeto <P>. Execute a ordem <id> ja aprovada e registrada no despachante (status em 2.3 - Fiscal). Fluxo normal; relato curto ao final. Nao repasse a ordem a outro perfil.`, sem acentos). Mapa `PERFIS`: IF→default, P-03→jessica-p03, P-04→techfinder-p04, P-05→painel-p05, P-06→ctm-p06, P-07→pdf-tts, P-11→matematico, P-12→filefuse, P-13→researcher, P-16→macrohard-p16, P-17→plusplus-p17 — **não alterar o mapa** (P-18 fora do mapa é assunto separado).
- **`2-Gestor/scripts/ponte_api_perfil.py`** (983 linhas; **NÃO alterar**) — `despachar --order <id> --perfil <perfil> --projeto <P> (--mensagem <txt>|--arquivo <path>) [--simular] [--json]`: lê o `API_SERVER_KEY` de `<hermes-home>\profiles\<perfil>\.env` (nunca imprime), valida `GET /p/<perfil>/v1/models`, resolve/cria a **sessão persistente titulada `Gestor`** do perfil (`GET /p/<perfil>/api/sessions?title=Gestor&limit=10`; `POST /p/<perfil>/api/sessions` com `{"title":"Gestor"}` se não existir), faz `POST /p/<perfil>/v1/runs` com `Idempotency-Key: <order_id>` e corpo `{"input": texto, "session_id": <sessão Gestor>}`, consulta o run e grava evento `despacho` em `2-Gestor\logs\ponte-registro.jsonl`. Com `--json` imprime UMA linha JSON (objeto com `evento`, `ts`, `order_id`, `projeto`, `perfil`, `run_id`, `session_id`, `idempotency_key`, `input_sha256`, `inicio`). Exit: `0` ok; `2` skip/recusa (nada enviado, nada gravado; imprime uma linha `skip: <motivo>` — ex.: `skip: ordem-ja-registrada <id>`; `skip: ordem-em-andamento <id> status=<s>`; o registro da ponte tem 2 ordens de teste B3, ambas com `fim`, então hoje não há ordem aberta); `1` erro (imprime `erro: ...`). A chamada é síncrona e rápida: o `POST /v1/runs` é assíncrono no gateway (devolve `run_id`/status `started` e o agente roda no gateway); cada chamada HTTP tem timeout 30 s.
- **Contrato completo da ponte:** `2.1 - Industries Flow\DOCS\PONTE-API-PERFIL.md` (seções "Caminho implantado e contrato para o MegaMan", "Registro da ordem e sessão"). Gateway único em `127.0.0.1:8642`, `multiplex_profiles: true`; desde IF-20261225-001 os 11 perfis de gestor têm a mesma chave-mestra no `.env` do perfil (o `despachar` lê sozinho).
- **`2-Gestor/scripts/cron_disparo_industries.py`** (launcher do cron; cópia instalada em `<HERMES_HOME>\scripts\`): roda o `cron-disparar.py` sem argumentos; traduz exit 2→0, 1→1, 0→0. **Não alterar.**
- **`2-Gestor/scripts/vigia_despacho.py`**: chama o `cron-disparar.py` com `--despachante/--despachante-log/--log-arquivo/--claims-dir/--comando-disparo/--simular-agora`; trata exit 2="disparou", 0=skip, 1=erro. O docstring (linhas ~18–19) diz "que em producao chama hermes como ja faz hoje" — atualizar só essa frase (sem tocar lógica).
- **Testes atuais:** `2-Gestor/scripts/testes/test_cron_disparar.py` (297 linhas): 8 testes (`CronGateTest` 3, `CronClaimTest` 5), fixtures em `tempfile`, `--comando-disparo "cmd /c echo"` (não abre sessão Hermes), `--claims-dir`/`--log-arquivo` em tmp; regex do stdout do disparo: `^disparo: (IF-\d{8}-\d{3}) projeto=IF perfil=default pid=(\d+)$`; `rodar_cron_raw(...)` não passa `--aguardar`. `2-Gestor/scripts/testes/test_vigia_despacho.py` (8 testes) também usa `--comando-disparo "cmd /c echo"`.
- **Docs:** `2.1 - Industries Flow\DOCS\CRON-DISPARO.md` (461 linhas; "Como funciona" passo 6 descreve `hermes -p <perfil> -z`; "Custo de tokens"; "Riscos"; diagrama do vigia com `hermes -p <perfil> -z ... (sessão do gestor nasce em state.db)`; seções de evidência por ordem).
- **Ambiente:** Windows, bash; Python 3.11 no PATH como `python`; `git` em `C:/Program Files/Git/cmd/git.exe`; commit por `bash scripts/commit-agent.sh OPENCODE-WORKSPACE -m "<assunto>" -m "Ordem: IF-20261225-005" -- <caminhos>` rodado do cwd do repo; 2026-12-25 é sexta-feira.

## Escopo único

### 1. `2-Gestor/scripts/cron-disparar.py` — trocar o caminho de disparo por `ponte_api_perfil.py despachar`

- Nova constante `PONTE_REL = Path("2-Gestor") / "scripts" / "ponte_api_perfil.py"` e novos argumentos:
  - `--ponte PATH` (default `BASE_PADRAO / PONTE_REL` = `C:\MarlonScripts\2-Gestor\scripts\ponte_api_perfil.py`; testes passam um fake em tmp);
  - `--timeout-disparo SEG` (float, default `180`): tempo máximo da chamada síncrona da ponte.
- Retirar `--aguardar` e a função `disparar()` antiga (não há mais disparo destacado do `hermes`). Atualizar o docstring do módulo (passo 5: disparo por `ponte_api_perfil.py despachar` na sessão persistente `Gestor`).
- No passo 5, depois de o claim atômico ser criado (as travas anteriores — domingo, `em_execucao`, pausa/rio/gate, claim, TTL, `--dry-run` — ficam **intactas**):
  ```
  argv = [sys.executable, str(args.ponte), "despachar", "--order", order_id,
          "--perfil", perfil, "--projeto", projeto, "--mensagem", texto, "--json"]
  ```
  Com `--comando-disparo CMD`: `argv = shlex.split(CMD) + ["despachar", "--order", order_id, "--perfil", perfil, "--projeto", projeto, "--mensagem", texto, "--json"]` (o override continua sendo o executável/base; `cmd /c echo` imprime os args e sai 0).
  Chamada **síncrona**: `Popen(argv, cwd=str(args.base), stdout=PIPE, stderr=PIPE, text=True, encoding="utf-8", errors="replace")` + `communicate(timeout=args.timeout_disparo)`. Em `TimeoutExpired`: `kill()` + `communicate()`, apagar o claim recém-criado e `raise Erro(...)` (exit 1). `FileNotFoundError` no Popen → apagar o claim e `Erro`.
- Resultado da ponte:
  - `returncode == 0` → sucesso. Tentar `json.loads` da última linha não vazia do stdout para obter `run_id` e `session_id` (se o stdout não for JSON — caso do `cmd /c echo` — seguir sem esses campos, sem erro). Atualizar o claim com `pid=proc.pid` e (quando houver) `run_id`, `session_id`. Emitir `disparo` com o **mesmo texto de hoje**: `disparo: <order_id> projeto=<P> perfil=<perfil> pid=<pid>` — passar `exit_code=None` para a linha não ganhar ` exit=` (regex dos testes atuais); o evento JSONL pode ganhar `run_id`/`session_id` (aditivo). Exit do script = 2.
  - `returncode == 2` (skip/recusa da ponte: nada foi enviado nem gravado) → **remover o claim** criado e emitir `skip` (exit 0) com `motivo = "ponte: " + <primeira linha não vazia do stdout>` (ex.: `skip: ponte: skip: ordem-em-andamento IF-... status=running`; manter a mensagem da ponte no motivo; pode normalizar o prefixo duplicado se quiser, desde que o motivo contenha o texto da ponte).
  - `returncode == 1` (ou qualquer outro ≠ 0/2) → remover o claim e `raise Erro("ponte_api_perfil.py despachar falhou (exit <rc>): " + <última linha não vazia de stderr ou stdout>)` → `main` imprime `erro: ...` e sai 1.
- Claim: mesmos campos (`order_id, projeto, perfil, pid, ts, ts_epoch`) + `run_id`/`session_id` quando conhecidos; atualização atômica como hoje.
- Manter inalterados: `texto_da_ordem(...)` (texto literal), mapa `PERFIS`, flags existentes (`--dry-run`, `--simular-agora`, `--log-arquivo`, `--despachante`, `--despachante-log`, `--claims-dir`, `--claim-ttl-min`, `--base`, `--comando-disparo`, `--json`) e exit codes (0 skip, 2 disparou, 1 erro). `--dry-run` continua sem chamar a ponte nem criar/remover claim.

### 2. `2-Gestor/scripts/testes/test_cron_disparar.py` — manter os 8 e cobrir o caminho novo

Manter os 8 testes existentes passando (com `--comando-disparo "cmd /c echo"`; eles não podem depender de gateway). Adicionar, no mínimo:
1. `test_disparo_usa_ponte_e_sessao_persistente`: um fake `fake_ponte.py` em tmp (grava `sys.argv` num JSON de captura; imprime uma linha JSON `{"evento":"despacho","order_id":"...","perfil":"...","run_id":"run_teste_1","session_id":"ses_teste_1"}`; exit 0). Rodar o cron com `--ponte <fake>` contra fixture de 1 ordem em tmp → exit 2; stdout casa a regex de sempre (`disparo: <id> projeto=IF perfil=default pid=<n>`); o argv capturado contém `despachar --order <id> --perfil default --projeto IF --mensagem <texto_da_ordem literal> --json` e **não** contém `-z`; o claim JSON tem `run_id=run_teste_1` e `session_id=ses_teste_1`; a linha JSONL `acao=disparo` tem `order_id` e `run_id`/`session_id`.
2. `test_ponte_skip_vira_skip_e_remove_claim`: fake imprime `skip: ordem-em-andamento IF-20261224-999 status=running` e sai 2 → cron exit 0; stdout contém `skip: ponte:` e `ordem-em-andamento IF-20261224-999`; linha JSONL `acao=skip` com esse motivo; o arquivo de claim **não existe** depois.
3. `test_ponte_erro_sai_1_e_remove_claim`: fake imprime `erro: falha de rede` e sai 1 → cron exit 1; saída contém `erro:` e `ponte_api_perfil.py despachar falhou`; claim removido; nenhuma linha `acao=disparo` no JSONL.
4. `test_disparo_duplo_ponte_uma_vez`: 2 ticks seguidos com o fake ponte (fixture de 1 ordem, `em_execucao` vazio) → 1 linha `acao=disparo` + ≥1 `skip: disparo-em-andamento`, fake chamado **1 vez** (contador no arquivo de captura) e 1 claim.
Rodar `python scripts/testes/test_cron_disparar.py` → `Ran N tests ... OK` com N ≥ 12.

### 3. Docs

- `2.1 - Industries Flow\DOCS\CRON-DISPARO.md`:
  - cabeçalho: linha nova `Atualizado em 2026-12-25 · Ordem: IF-20261225-005 (disparo por ponte_api_perfil.py — sessão persistente Gestor)`;
  - tabela "Peças": linha da ponte (`2-Gestor\scripts\ponte_api_perfil.py`, `despachar --order --perfil --projeto --mensagem`);
  - "Como funciona" passo 6: `ponte_api_perfil.py despachar` (sessão persistente `Gestor` por perfil, `POST /p/<perfil>/v1/runs` com `session_id` e `Idempotency-Key: <order_id>`), chamada síncrona com `--timeout-disparo` (default 180 s), mapeamento exit 0 → `disparo` (claim com `pid`, `run_id`, `session_id`; JSONL aditivo) / exit 2 → `skip: ponte: ...` com claim removido / exit 1 → erro do cron (exit 1); `--ponte`, `--timeout-disparo`; remoção do `--aguardar`/disparo destacado;
  - "Custo de tokens" e "Riscos": a sessão do gestor é a **persistente `Gestor`** do perfil (reutilizada a cada ordem; regra 25a) em vez de `hermes -p <perfil> -z`; gateway precisa estar de pé (ponte fala `127.0.0.1:8642`); `hermes cron` só vê o exit do script;
  - diagrama do vigia: trocar `hermes -p <perfil> -z ... (sessão do gestor nasce em state.db)` por `ponte_api_perfil.py despachar → POST /p/<perfil>/v1/runs na sessão persistente Gestor (state.db do perfil)`;
  - nova seção `### Evidência nova — IF-20261225-005 (disparo pela ponte; sessão persistente Gestor)` com as saídas literais dos testes e do fake (colar as linhas finais).
  - Manter intactas as decisões já documentadas (domingo nunca, 24h seg–sáb, sem teto, claim atômico, trava de gate, pausa/rio).
- `2.1 - Industries Flow\DOCS\PONTE-API-PERFIL.md`: registrar (1 parágrafo curto, com ponteiro para `DOCS/CRON-DISPARO.md`) que o cron `cron-disparar.py` passou a ser consumidor do `despachar` em IF-20261225-005 (E-081) — sessão persistente `Gestor` por perfil; atualizar a linha "Atualizado em … Ordens: …".
- `2-Gestor\DOCS\03-ERROS-E-APRENDIZADOS.md`: no fim do E-081, acrescentar `**Correção aplicada na IF-20261225-005:** ...` (o que mudou no cron, testes, docs).
- `2-Gestor\scripts\vigia_despacho.py`: só o docstring (linha 18–19) — "em producao usa ponte_api_perfil.py despachar (sessao persistente Gestor)".

## Proibido

- Alterar `ponte_api_perfil.py`, `despachante.py`, `fiscal.py`, `cron_disparo_industries.py`, `auto_recuperacao.py`, a lógica do `vigia_despacho.py`, o mapa `PERFIS` ou `texto_da_ordem`; mexer nas travas (domingo, `em_execucao`, pausa/rio, gate, claim/TTL) ou nos exit codes (0/2/1).
- Editar `log/industries-flow.jsonl`; rodar `hermes cron`, `hermes -p ... -z`, `oc-brief.ps1` real ou `ponte_api_perfil.py despachar` real (sem gateway nos testes); abrir sessão Hermes; criar/alterar tarefa Windows; tocar em `SOUL.md`/`AGENTS.md`; imprimir/commitar `.env` ou segredo; fazer push; `git add -A`/`git add .`/`commit -a`/`--amend`/`rebase`/`push --force`; alterar o brief registrado; tocar em qualquer arquivo de `2.3 - Fiscal` ou do Site TechFinder.
- Se algo falhar (permissão, suíte vermelha, divergência), parar o item e relatar com a saída — não improvisar nem mascarar.

## Critério de aceite (verificável)

1. `python scripts/testes/test_cron_disparar.py` → `Ran N tests` (N ≥ 12) `OK`; `python scripts/testes/test_vigia_despacho.py` → `Ran 8 tests ... OK` (não quebrou).
2. `grep -n '"-z"' scripts/cron-disparar.py` e `grep -n '"-p"' scripts/cron-disparar.py` → vazios; nenhuma invocação `hermes` no código (só o nome em docstring/texto, se houver): `grep -n 'hermes' scripts/cron-disparar.py` não mostra chamada.
3. Teste do fake ponte: argv capturado = `despachar --order <id> --perfil <perfil> --projeto <P> --mensagem <texto_da_ordem> --json`; claim com `run_id`/`session_id`; JSONL com eles; 2 ticks → 1 chamada à ponte e 1 `disparo`.
4. Travas preservadas: `cron-disparar.py --dry-run --simular-agora 2026-12-27T10:00` → `skip: domingo`; com fixture de 1 ordem pendente (log tmp montado via `despachante.py --log <tmp> registrar-ordem`) e `--simular-agora 2026-12-28T02:00` → `dry-run: dispararia <id> projeto=IF perfil=default`; claim ativo → `skip: disparo-em-andamento <id> pid=...` (testes existentes).
5. `python -m py_compile scripts/cron-disparar.py` OK; `python scripts/cron-disparar.py --help` lista `--ponte` e `--timeout-disparo` e não lista `--aguardar`.
6. Docs atualizados (CRON-DISPARO.md com a seção de evidência IF-20261225-005; PONTE-API-PERFIL.md; E-081; docstring do vigia).
7. Commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261225-005` em cada repo tocado (2-Gestor: `scripts/cron-disparar.py`, `scripts/testes/test_cron_disparar.py`, `scripts/vigia_despacho.py`, `DOCS/03-ERROS-E-APRENDIZADOS.md`; 2.1: `DOCS/CRON-DISPARO.md`, `DOCS/PONTE-API-PERFIL.md`). Listar repo, sha e arquivos; nenhum arquivo de estado/log commitado.

## Contrato de retorno

Responder em texto curto e objetivo: (a) arquivos alterados por repo e sha dos commits; (b) saídas literais (linhas finais) das suítes e dos testes de aceite 1–5 (números: testes OK, argv capturado, claim); (c) o que não foi testado/riscos; (d) confirmação de que nenhum arquivo proibido foi tocado (log real, claims reais, 2.3 Fiscal, gateway). Não resumir saída de teste: colar as linhas finais.

Ordem: IF-20261225-005
