# IF-20261225-001 — chave única (chave-mestra) para todos os gestores Hermes (brief)

- **order_id:** IF-20261225-001
- **Projeto:** IF (fluxo)
- **Origem:** DEV via MegaMan — fila aprovada, posição 20.9235 "chave-unica-gestores"; aprovada por NMarlon em 2026-12-25 01:27 (urgente); NMarlon escolheu a chave única e aceitou a perda de isolamento entre perfis (rede privada Tailscale, PC dele).
- **Repos do despacho (bases gravadas no despacho seq 434):**
  - `C:\MarlonScripts\2-Gestor` — base `c9eaf314ea3fb3022210577d8e2e6c95f3fd53b2` (remoto `origin`)
  - `C:\MarlonScripts\2.1 - Industries Flow` — base `b9f4e7204dccfe3138cbc5a0f27bee96c309ff6e` (sem remoto)
- **Fora de repo (não commitável, NÃO tocar pelo OpenCode):** `C:\Users\Marlon\AppData\Local\hermes\.env` e `...\profiles\<perfil>\.env` (segredos; a aplicação real é do gestor).
- **Executor:** OpenCode (delegado via `oc-brief.ps1`, `OPENCODE-WORKSPACE`); o gestor registra, aplica a chave mestra nos perfis reais, verifica na fonte, relata e fecha. Push é do gestor (não pedir, não fazer).
- **Teto de consumo (IF):** teto temporário dez/2026 = 110% mensal (exceção `TETO` seq 356, escopo IF, válida até 2027-01-01T02:59:59Z). Leitura 2026-12-25 02:56 BRT (`fiscal.py teto --json`): `percentual_atual=20.0`, `consumo_dia_pp=0.0`, `projecao_fim=20.0`, `gatilho=false`; a exceção suprime o TETO. Respeitar o Fluxo de Modelos Grátis Primeiro; se o fiscal bloquear por teto, parar e relatar sem contornar.

## Plano escrito e reavaliado (aprovado antes de executar)

Regra do NMarlon (2026-12-24): planejar antes sempre — plano por escrito no brief, registrado antes de qualquer commit, reavaliado/aprovado pelo gestor. Este plano foi reavaliado e aprovado pelo gestor (MegaMan) antes de qualquer commit.

**Decisão técnica (menor intervenção, sem reiniciar o gateway):** a API do Hermes autentica `/p/<perfil>/...` com o `API_SERVER_KEY` do `.env` do próprio perfil (mecanismo oficial; `_expected_api_key`, `agent/secret_scope.py`; o `.env` é relido a quente por bytes — já medido em IF-20261223-017). A chave-mestra é a credencial **já existente do perfil `default`** (`C:\Users\Marlon\AppData\Local\hermes\.env`, `API_SERVER_KEY`, 64 hex; o MegaMan já a guarda). Em vez de alterar o código do gateway (exigiria restart e risco desnecessário), o gestor grava o **mesmo valor** do `API_SERVER_KEY` do default no `.env` de cada um dos 11 perfis de gestor (substitui a chave própria existente; nenhuma credencial nova é criada). Perfil de gestor novo criado pelo procedimento padrão (`hermes profile create <perfil> --clone-from painel-p05`) herda o `.env` (o clone copia `.env`; `strip_channel_settings` só remove chaves de canais de mensageria, não `API_SERVER_KEY`), logo aceita a chave-mestra sem passo manual; se o perfil for criado de outro jeito, o script determinístico documentado `chave_mestra_gestores.py aplicar --perfil <nome>` resolve, sem colagem manual. Sem restart do gateway. Para a aceitação 4 (uma sessão viva por gestor; a rota direta não força sessão nova por ordem), o dispatcher `ponte_api_perfil.py despachar` passa a resolver/criar por perfil uma sessão persistente titulada `Gestor` (GET `/api/sessions?title=Gestor`; se não existir, POST `/api/sessions` `{"title":"Gestor"}`) e envia `session_id` no `POST /v1/runs`; o título é determinístico e reutilizado em toda ordem seguinte do mesmo perfil.

## Contexto já verificado na fonte (NÃO re-investigue)

- **Gateway:** v1.0.5, PID 16884, ouvindo `127.0.0.1:8642`; `gateway.multiplex_profiles: true`; `served_profiles` inclui `default` + 13 perfis (entre eles os 11 de gestor); `api_server.py::_expected_api_key` (linhas ~1359-1377) para `/p/<perfil>/` lê `get_secret("API_SERVER_KEY","")` no escopo do perfil via `_profile_scope`/`build_profile_secret_scope`; `secrets_match` é timing-safe; sem chave/errada → `401 gateway_auth_failed`; perfil sem chave → 401 fail closed. `API_SERVER_KEY` do default existe (64 hex, hash sha256-12 `33f883b0efe6`, len 64 — valor NUNCA em arquivo/log/brief/relato).
- **Perfis de gestor (11):** `jessica-p03`, `techfinder-p04`, `painel-p05`, `ctm-p06`, `pdf-tts`, `matematico`, `filefuse`, `researcher`, `macrohard-p16`, `plusplus-p17`, `curriculos-p18`. Estado medido hoje (somente hash): os 10 primeiros têm `API_SERVER_KEY` própria (cada um um valor diferente; hash-12 ex.: ctm-p06 `a0d0751a9fe2`, painel-p05 `125e918aa387`, filefuse `48b325fc7f2d`); **`curriculos-p18` está SEM `API_SERVER_KEY`** (hoje responde 401). `fiscal` e `manager-developer-hermes` sem chave por desenho; `default` com a chave mestra; `p05-painel` (resto) não tocar.
- **`.env` dos perfis:** `C:\Users\Marlon\AppData\Local\hermes\profiles\<perfil>\.env`; linha `API_SERVER_KEY=<64 hex>` presente nos 10; demais linhas (canais, opções) preservar exatamente. Nunca imprimir o valor; nos logs/testes usar apenas `sha256-12` e `len`.
- **Ponte API por perfil:** `2-Gestor\scripts\ponte_api_perfil.py` (stdlib; `ler_chave_perfil` lê `profiles\<perfil>\.env`); `despachar` hoje faz `POST /p/<perfil>/v1/runs` com corpo `{"input": texto}` **sem `session_id`** (cada ordem vira sessão nova — viola a regra 25a "uma sessão viva por gestor"). O gateway tem `GET /p/<perfil>/api/sessions` (resposta `{"object":"list","data":[{... "id" ...}]}`, aceita `title=` e `limit=`) e `POST /p/<perfil>/api/sessions` (corpo `{"title":...}` → `201 {"object":"hermes.session","session":{"id":...}}`); `POST /p/<perfil>/v1/runs` aceita `session_id` no corpo e devolve `run_id`/`session_id` (`api_server_runs.py` linhas ~843-880). `contingencia` cria sessão nova por desenho — manter como está.
- **Testes existentes:** `2-Gestor\scripts\testes\test_ponte_api_perfil.py` (stub HTTP local; não tem GET `/api/sessions`; `POST /api/sessions` devolve `{"session":{"id":...}}` 200). `test_chave_mestra_gestores.py` ainda não existe. Python de teste: `python` (3.11) do sistema; rodar do `C:\MarlonScripts\2-Gestor`.
- **Git:** `2-Gestor` HEAD `c9eaf31`, remoto `origin` (`origin/master` = HEAD), sujo só `cache/` não rastreado (não commitar); `2.1 - Industries Flow` HEAD `b9f4e72` limpo, sem remoto. `2.3 - Fiscal` tem `estado/modelos-*` modificados pelo vigia — NÃO tocar/commitar.
- **Regra de escrita:** commits de agente via `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "<assunto>" -m "Ordem: IF-20261225-001" -- <caminhos explícitos>` rodado do cwd do repo (o script usa o repo do cwd). Proibidos `git add -A`/`git add .`/`commit -a`/`--amend`/`rebase`/`push --force`. **Não fazer push** (é do gestor).

## Escopo único

### A. `2-Gestor\scripts\chave_mestra_gestores.py` (novo, stdlib, Python 3.11)

Script determinístico para garantir a chave-mestra nos perfis de gestor, **sem nunca imprimir o valor**:

- `--hermes-home <dir>` (default: `%LOCALAPPDATA%\hermes`, ou env `HERMES_HOME`); `--perfil <nome>` repetível; `--json` opcional.
- Subcomandos:
  - `verificar [--perfil ...]`: somente leitura. Para os perfis selecionados (default: os 11 de gestor), imprime por perfil: `nome`, `status` (`ok` se `API_SERVER_KEY` do perfil igual à mestra; `diferente`; `ausente`; `arquivo_ausente`/`perfil_ausente`), `sha256_12` (12 primeiros hex de sha256 do valor) e `len`. Exit `0` se todos `ok`; exit `2` se algum divergir/faltar; exit `1` em erro de uso/ambiente (mestra ausente ou <16 chars).
  - `aplicar [--perfil ...]`: lê a mestra do `.env` do default (`<hermes-home>\.env`), valida `len >= 16` (senão exit 1, fail closed, sem escrever), e para cada perfil selecionado (default: os 11 de gestor) grava `API_SERVER_KEY=<mestra>` no `.env` do perfil: substitui a linha existente (`^(\s*(?:export\s+)?)API_SERVER_KEY\s*=.*$`, mantendo prefixo `export ` se houver) ou acrescenta ao final se ausente; preserva todas as outras linhas, o fim de linha dominante (CRLF/LF) e o encoding UTF-8 (sem BOM novo); escrita atômica (arquivo temporário no mesmo diretório + `os.replace`, preservando permissão). **Nunca** toca `default`, `fiscal`, `manager-developer-hermes`, `p05-painel`. Perfil listado que não existe: reportar `perfil_ausente` e exit 2 sem criar diretório. Idempotente (rodar 2x não muda bytes). Saída: por perfil `nome`, `antes`/`depois` como `sha256_12`/`len` (nunca valor). `--perfil` aponta para um perfil existente fora da lista (ex.: perfil novo de teste) — permitido para aplicar/verificar.
- Constante `PERFIS_GESTOR` com os 11 nomes na ordem acima. `TITULO_SESSAO_PADRAO` fica no `ponte_api_perfil.py` (item B).
- Mensagens de erro nunca incluem o valor da chave nem trecho dela.

### B. `2-Gestor\scripts\ponte_api_perfil.py` — sessão persistente por perfil (aceite 4)

- Constante `TITULO_SESSAO = "Gestor"`. Nova função `resolver_sessao_persistente(base_url, perfil, chave, timeout)`:
  1. `GET <base>/p/<perfil>/api/sessions?title=Gestor&limit=10` (Bearer do perfil). Resposta esperada `{"data":[{"id":..., "title":...}]}` (aceitar também lista simples/`sessions` como fallback defensivo); escolher a primeira com `title == "Gestor"`; se a resposta HTTP não for 200 → `Erro` (fail closed, não despacha).
  2. Se não houver, `POST <base>/p/<perfil>/api/sessions` com `{"title":"Gestor"}`; aceitar `200/201`; extrair `session.id` (aceitar `session_id`/`id` no topo ou em `session`); se não vier id → `Erro`.
  3. Devolver o `session_id`.
- `despachar`: após validar `GET /v1/models` e antes do `POST /v1/runs`, chamar `resolver_sessao_persistente`; enviar no corpo `{"input": texto, "session_id": sessao_id}`; manter `Idempotency-Key: <order_id>`. O evento `despacho` continua com `session_id` (agora o persistente); `status`/`sincronizar`/`contingencia` inalterados (contingência segue criando sessão nova própria).
- Falha ao resolver sessão = `Erro` (exit 1), sem POST em `/v1/runs` e sem gravar evento. `--simular` pode pular a resolução de sessão (como hoje não faz POST); manter comportamento atual de `--simular` (valida alvo e sai).
- Atualizar o docstring do script (mencionar a sessão persistente `Gestor` e a chave única).

### C. Testes

- `2-Gestor\scripts\testes\test_chave_mestra_gestores.py` (novo; roda o script por subprocesso com `HERMES_HOME`/`--hermes-home` temporário; nunca valores reais). Casos mínimos: (a) `verificar` com todos iguais → exit 0 e saída sem o valor da chave; (b) `aplicar` em perfis com chave própria/diferente, sem linha e com `export`, preserva outras linhas e fim de linha, deixa todos `ok`, idempotente (sha256 do arquivo antes=depois na 2ª vez); (c) mestra ausente/<16 → exit 1 e nenhum `.env` alterado; (d) `default`/`fiscal`/`manager-developer-hermes`/`p05-painel` não são alterados no `aplicar` default; (e) `--perfil` novo aplica; (f) a chave nunca aparece em stdout/stderr (assert com `not in`).
- `2-Gestor\scripts\testes\test_ponte_api_perfil.py`: estender o stub com `GET /api/sessions` (filtrar por `title` da query; devolver `{"object":"list","data":[...]}`) e `POST /api/sessions` retornando `201 {"object":"hermes.session","session":{"id":...}}`; ajustar o que for necessário. Novos testes: (1) dois despachos no MESMO perfil reutilizam o mesmo `session_id` (a segunda ordem só é despachada após a primeira ficar terminal) e `GET /api/sessions` continua com 1 sessão `Gestor`; (2) dois perfis → sessões `Gestor` distintas; (3) corpo do `POST /v1/runs` contém `session_id`; (4) falha no GET `/api/sessions` (stub responde 500) → exit 1, nenhum POST `/v1/runs`, nenhum evento `despacho`; (5) manter todos os testes existentes passando. Rodar `python scripts\testes\test_ponte_api_perfil.py -v` e `python scripts\testes\test_chave_mestra_gestores.py -v`.
- Rodar também `python scripts\testes\test_chave_mestra_gestores.py` e a suíte dos dois arquivos; não rodar a suíte inteira do projeto (economia).

### D. `2.1 - Industries Flow\DOCS\PONTE-API-PERFIL.md` — documentar

- Nova seção `## Chave única para todos os gestores (IF-20261225-001)` (logo após "Estado das chaves" ou antes de "Contingência mantida"): decisão do NMarlon de 2026-12-25 01:27; chave-mestra = `API_SERVER_KEY` do perfil `default` (a mesma que o MegaMan já guarda), sem credencial nova; os 11 perfis de gestor têm o mesmo valor no `.env`; script `2-Gestor\scripts\chave_mestra_gestores.py` (`verificar`/`aplicar [--perfil]`) é o passo determinístico documentado; gestor novo pelo procedimento padrão (`hermes profile create <perfil> --clone-from painel-p05`) herda o `.env` com a chave mestra sem passo manual (o clone só remove chaves de canais); se criado de outro modo, rodar o script; **segurança:** uma chave abre todos os `/p/<perfil>/` (perda de isolamento entre perfis aceita pelo NMarlon em 2026-12-25; rede privada Tailscale; 443 é OpenCode web, nunca Funnel; sem exposição pública); sem restart do gateway (hot reload do `.env` por bytes). Não escrever o valor da chave.
- Atualizar `### Estado das chaves`: refletir a chave única nos 11 perfis (incluindo `curriculos-p18` que antes não tinha), `default` intocado, `fiscal`/`manager-developer-hermes` sem chave por desenho, `p05-painel` não tocado; manter o histórico curto do que era antes.
- Em `### Como endereçar (API direta por perfil)`, no bullet **Despachar ordem**: registrar que `ponte_api_perfil.py despachar` resolve/cria a sessão persistente `Gestor` do perfil (`GET/POST /p/<perfil>/api/sessions`) e envia `session_id` no `POST /v1/runs` — uma sessão viva por gestor (regra 25a), sem sessão nova por ordem; mencionar `--simular` e que contingência segue criando sessão nova.
- Ajustar a frase do item 11/12 que disser que "cada gestor tem chave própria" apenas onde contradizer a chave única, sem apagar o histórico da Fase B3.

### E. Commits (por repo, trailer `Ordem: IF-20261225-001`, autor `OPENCODE-WORKSPACE`)

- `2-Gestor`: `scripts/chave_mestra_gestores.py`, `scripts/ponte_api_perfil.py`, `scripts/testes/test_chave_mestra_gestores.py`, `scripts/testes/test_ponte_api_perfil.py`.
- `2.1 - Industries Flow`: `DOCS/PONTE-API-PERFIL.md`.
- **Não** commitar brief/relato (o gestor commita), `cache/`, `2.3 - Fiscal`, nem qualquer `.env`/perfil real. **Não** fazer push.

## Proibido

- Ler/gravar/imprimir qualquer `.env` real ou perfil real do Hermes (a aplicação nos perfis reais é do gestor, depois); imprimir a chave ou trecho dela em stdout/stderr/log/commit/brief/teste; criar credencial nova.
- Tocar em `C:\MarlonScripts\2.3 - Fiscal`, no site principal Tech Finder, em repos de projeto, em `2-Gestor\briefs\`, ou em perfis `default`/`fiscal`/`manager-developer-hermes`/`p05-painel`.
- Reiniciar/derrubar o gateway (`hermes gateway restart`, matar PID 16884); rodar `hermes profile create/delete`; rodar o script contra o `%LOCALAPPDATA%\hermes` real; rodar a suíte inteira do projeto; `git add -A`/`git add .`/`commit -a`/`--amend`/`rebase`/`push --force`; push; heredoc em sessão unattended (grave scripts em arquivo).
- Editar o brief registrado; inventar saída/medição; se algo falhar (teste, permissão), parar o item e relatar honestamente.

## Critério de aceite (verificável)

1. **A1 (script):** `python scripts\chave_mestra_gestores.py --hermes-home <tmp> verificar` e `aplicar` cumprem os casos dos testes de C; testes `test_chave_mestra_gestores.py` e `test_ponte_api_perfil.py` saem OK (`Ran N tests ... OK`), com os novos casos de sessão persistente; nenhum valor de chave em stdout/stderr.
2. **A2 (sessão):** `despachar` envia `session_id` no `POST /v1/runs`; segundo despacho no mesmo perfil reusa a mesma sessão `Gestor` (teste); falha de resolução fail-closed (teste).
3. **A3 (docs):** `PONTE-API-PERFIL.md` tem a seção da chave única (11 perfis, script, clone herda, segurança/Tailscale, sem restart), o estado das chaves atualizado e o bullet de despacho com a sessão `Gestor`; nenhum valor de chave no doc.
4. **A4 (commits):** em cada repo, `git log -1` mostra `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261225-001`; `git diff --name-only <base>..HEAD` só os arquivos do Escopo; `git status --short` limpo nos caminhos da ordem em `2.1`; em `2-Gestor` só `cache/` não rastreado.
5. **A5 (retorno):** texto final curto com `RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, quem executou o quê e o trailer; nenhum segredo.

## Contrato de retorno

Responder curto, em português: `RESULTADO`, `status`, `arquivos_alterados` (por repo, com hash do commit), `comandos_executados`, `evidencia` (saiu OK/FAIL, `Ran N tests`, trechos de saída sem segredo), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, o que foi delegado e qualquer bloqueio (parar e relatar em vez de improvisar). Não emitir pergunta ao gestor se puder decidir dentro deste escopo; se algo for de escopo/custo/irreversível, escrever uma linha começando por `Decidir ...` citando `GESTOR-IF`.

Ordem: IF-20261225-001
