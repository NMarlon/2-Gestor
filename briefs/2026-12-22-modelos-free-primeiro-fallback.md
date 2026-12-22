# Brief — Ordem IF-20261222-007 — Modelos free primeiro, fallback automático e teto pago absoluto

**Ordem:** `IF-20261222-007` · fila aprovada · origem DEV via MegaMan · projeto `IF-MODELOS` (o projeto `IF` está ocupado pela ordem bloqueada `IF-20261222-001` — regra do rio; não tocar nela) · aprovada pelo NMarlon em 2026-12-22 08:47–08:55 · **posição 13 da fila aprovada**.
**Executor:** OpenCode (`OPENCODE-WORKSPACE`) · **Gerente:** esta sessão (Gerente do Industries Flow, em exceção) · **Data:** 2026-12-22.
**Repos do despacho (bases gravadas no despacho seq 88):** `C:\MarlonScripts\2.3 - Fiscal` (sem remoto; base `b20b70cfaa803188bbc4815bba4c4e5b4439690c`) e `C:\MarlonScripts\2-Gestor` (remoto `origin/master`; base `04c2d4a904087201a4738c5743a4aede0e6de977`).
**Trailer em TODO commit desta ordem (linha própria do corpo):** `Ordem: IF-20261222-007`.

> **NÃO TOCAR em `C:\MarlonScripts\2.1 - Industries Flow`.** Ele está sujo com edições parciais sem commit da ordem bloqueada `IF-20261222-001` (MAPA.md, README.md, REGRAS.md modificados + RESUMO-1-PAGINA.md untracked). Qualquer commit lá cairia no intervalo `base..HEAD` da `IF-20261222-001` e viraria F2 grave. A fase 5 da central fica pendente e será relatada pelo Gerente.

---

## A REGRA (traduzida sem ambiguidade — é o que vale)

1. **Free infinito primeiro** — modelos gratuitos vigentes do `opencode-go` (hoje: `beam-contributor`, `iceman-contributor-free`, `subq-savant-1.4-free`; a lista muda toda semana e **não pode ser fixa no papel**: tem que ser detectada automaticamente).
2. **DeepSeek free depois** — `opencode/deepseek-v4.1-flash-free` (só funciona dentro do cliente OpenCode; em outro agente dá 403).
3. **Pago só no mais barato** — `opencode-go/deepseek-v4.1-flash` (DeepSeek V4.1 Flash 1214; US$ 0,15 entrada / US$ 0,60 saída por 1M tokens; allowance de US$ 100/mês no Go de US$ 10).
4. **Nunca** escalar automaticamente para modelo pago mais caro: nem Fast, nem Pro, nem outro.
5. Fallback automático nessa ordem, sempre. **Nunca parar**: cada modelo com seu respectivo fallback, em cadeia.

**Decisões fechadas do NMarlon (2026-12-22 08:52–08:55):**
- Gestor Hermes **também roda em free**: padrão = versão gratuita; fallback = lista de modelos gratuitos; por último, `opencode-go/deepseek-v4.1-flash`. Hermes aceita mais de um fallback — cadeia completa em cada perfil.
- Contributor que treina nos prompts (Beam/Iceman Contributor): **aprovado para todos os projetos atuais** (sem dado sensível). Se surgir projeto sensível: perfil à parte configurado sem modelos free.
- O fiscal vigia os modelos infinitos **a cada 24h, por script sem IA (zero token)**, junto dos parâmetros do fiscal; quando um sair do ar, vê quais estão no lugar / se chegaram outros, **informa os gestores e ele mesmo altera o fallback** respeitando a ordem da regra.
- Nomes: **Fluxo de Modelos Gratis Primeiro** (fallback free infinito → DeepSeek free → Flash pago) e **Fluxo de Modelos Pago Direto** (direto no pago).

---

## CONTEXTO JÁ VERIFICADO (não re-investigue — medido pelo Gerente em 2026-12-22 ~09:00–09:40)

### Hermes (perfis e config)
- `HERMES_HOME` do default: `C:\Users\Marlon\AppData\Local\hermes` (`hermes config path` → `...\hermes\config.yaml`). Perfis em `...\hermes\profiles\<nome>\config.yaml`.
- **13 config.yaml com bloco `model:`**: o default + `ctm-p06`, `filefuse`, `jessica-p03`, `macrohard-p16`, `manager-developer-hermes`, `matematico`, `painel-p05`, `pdf-tts`, `plusplus-p17`, `researcher`, `techfinder-p04` (12 perfis). O perfil `fiscal` tem config sem bloco `model` (script, não tocar). `profiles\p05-painel\` é pasta órfã sem config.yaml (não é perfil; ignorar).
- Hoje em todos os 13: `model.provider: opencode-go`, `model.default` e `model.main_model`: `deepseek-v4.1-flash`, `model.base_url: https://opencode.ai/zen/go/v1`.
- `fallback_providers` atual: `[{provider: deepseek, model: deepseek-flash}]` em default, filefuse, jessica-p03, manager-developer-hermes, pdf-tts, researcher; `[]` em ctm-p06, macrohard-p16, matematico, painel-p05, plusplus-p17, techfinder-p04.
- `auxiliary`: todas as tarefas com `provider: auto`, `model: ''` (default do Hermes). `auxiliary.compression`, `auxiliary.vision`, `auxiliary.title_generation` existem no bloco.
- `delegation`: `provider: opencode-go`, `model: deepseek-v4.1-flash` em todos, **exceto o default** que está `provider: deepseek`, `model: deepseek-flash`. A rota de delegação aceita `fallback_providers` (código em `agent/delegation_provider.py` — route keys incluem `fallback_providers`, mesmo formato de `fallback_providers`).
- `hermes fallback list` lê o config e imprime `Primary: ...` + `Fallback chain (N entries)`. `hermes fallback check` valida estático. `hermes config set` é por chave simples (não serve para listas/blocos); o caminho é editar o YAML com cuidado (blocos) — **sem PyYAML/ruamel obrigatório: pode ser edição textual de bloco** com backup e verificação pelo próprio loader do Hermes (`hermes -p <perfil> fallback list` / `config check`).
- `hermes` CLI = v1.0.5, Python 3.14.9 (install em `C:\Program Files\WindowsApps\NousResearchInc.HermesAgent_2026.8388.516.0_x64__sznbd6dv1j3v4\app\resources\agent-payload\hermes-agent`). O `python` do PATH é 3.11.9 (stdlib + PyYAML 6.0.3; sem ruamel).
- Gateway único (PID 19520) serve todos os perfis; cron do Hermes roda no gateway. `hermes cron create ... --no-agent --script <nome>` exige **script relativo dentro de `<HERMES_HOME>/scripts/`** = `C:\Users\Marlon\AppData\Local\hermes\scripts\` (já tem `hermes_backup.sh`, `run_backup.bat`). `.sh/.bash` roda via bash; o resto via Python. Opções: `--name`, `--no-agent`, `--script`, `--deliver local`, `--interpreter`.

### OpenCode
- CLI: `C:\Users\Marlon\AppData\Roaming\ai.opencode.desktop\cli\2.4.2-x64\opencode-cli.exe` (o `oc-brief.ps1` resolve sozinho a versão mais nova em `%APPDATA%\ai.opencode.desktop\cli\`).
- Config global: `C:\Users\Marlon\.config\opencode\opencode.jsonc` (149 B) = `{"$schema":"https://opencode.ai/config.json","model":"opencode-go/deepseek-v4.1-flash","small_model":"opencode-go/deepseek-v4.1-flash"}`. `service.json` é senha do server local (não tocar, não imprimir).
- `opencode auth list` → `OpenCode Go stored`, `DeepSeek stored` (por isso o allowlist de providers importa: `enabled_providers` existe no schema de config, marcado deprecated mas aceito).
- **`opencode models --refresh --verbose` NÃO existe nesta versão** (exit 1, "Unrecognized flag: --refresh/--verbose"). Use `opencode models` (lista simples, 44 linhas; inclui `opencode-go/beam-contributor`, `opencode-go/iceman-contributor-free`, `opencode-go/subq-savant-1.4-free`, `opencode/deepseek-v4.1-flash-free`, `opencode/big-pickle`, etc.) + `https://models.dev/api.json` (7,4 MB; providers `opencode` e `opencode-go`; cada modelo tem `cost{input,output,cache_read,cache_write}`, `tool_call`, `limit.context`, `modalities{input,output}`, `status`).
- `opencode run --help`: `--model` (formato `provider/model#variant`), `--auto`, `--archived`, `--agent`, `--title`, `--format`.
- Projetos com `opencode.json`: `C:\MarlonScripts\Jessica Haguiwara\opencode.json` e `C:\MarlonScripts\Minha-Arvore-Genealogica-Com-IA\opencode.json` — **sem chave `model`/`provider`** (auditado). Não há `~/.config/opencode/agent/` nem chave `agent` no global → nenhum agente/subagente com modelo fixo caro hoje.

### models.dev — free vigentes em 2026-12-22T12:09Z (filtro: custo total 0, `tool_call=true`, saída texto, não deprecated, contexto ≥ 200k)
- **tier 1 — `opencode-go` (free infinito; vale p/ Hermes e OpenCode):** `beam-contributor` (1M ctx), `iceman-contributor-free` (1M), `subq-savant-1.4-free` (4M ctx, status `beta`).
- **tier 2 — `opencode` DeepSeek free:** `deepseek-v4.1-flash-free` (200k ctx / 32k out).
- **reserva `opencode` (fora da cadeia ativa):** `big-pickle`, `flint-v1.1-free`, `hy4-flash-free`, `iceman-free`, `mimo-v2.6-flash-free`, `muse-ember-1.1-free`, `nemotron-3.5-lightning-free`, `nemotron-3.5-super-vl-free`, `subq-savant-1.4-free`.
- Pago confirmado no Go: `deepseek-v4.1-flash` (US$ 0,15 / 0,60; ctx 1M). Fast = 0,30/1,20 — proibido escalar.

### Probe real do Gerente no endpoint do Go (2026-12-22 ~09:35, `POST https://opencode.ai/zen/go/v1/chat/completions`, chave lida do `.env` do default sem imprimir)
- **Sem o header `x-opencode-session` → HTTP 400 `MissingSessionID`** ("Request is missing x-opencode-session..."). O probe precisa mandar `x-opencode-session: ses_probe_<uuid>` (e User-Agent tipo `opencode/2.4.2`; sem UA de browser o Cloudflare devolve 403 `error code: 1010`).
- `beam-contributor` e `iceman-contributor-free` → **HTTP 400** `"Every provider serving this model trains on request data. Turn on \"Allow paid endpoints that train on request data\" at https://opencode.ai/console/.../settings/privacy"` — o setting do console ainda não está ligado; o probe tem que **excluir** esses modelos da cadeia até o próximo ciclo (a aprovação do NMarlon de 08:54 é sobre o princípio; o console ainda não reflete).
- `subq-savant-1.4-free` → **HTTP 200**, `cost: 0`, `billing_source: go`, e **tool call OK** (`finish: tool_calls`, `ping{"x":"ok"}`, 427 tokens). É o free saudável de hoje.
- Modelos `opencode/*` (tier 2): não testar por HTTP — só funcionam dentro do cliente OpenCode (documentado); o probe marca `nao_testado_cliente_opencode`.

### opencode.db (para o fiscal medir modelo/custo)
- `C:\Users\Marlon\.local\share\opencode\opencode.db` (WAL; abrir **somente leitura**: `sqlite3.connect('file:...opencode.db?mode=ro', uri=True)`).
- `session_v2(id, directory, model, cost, tokens_input, tokens_output, time_created, time_updated)` — `model` às vezes NULL.
- `session_message(id, session_id, type, seq, time_created, data)` — mensagens `type='assistant'` têm `data` JSON com `model:{id,providerID}`, `cost`, `tokens:{input,output,reasoning,cache:{read,write}}`. É daqui que sai o "modelo que respondeu".
- Hermes `state.db`: `C:\Users\Marlon\AppData\Local\hermes\state.db` (+ `profiles\<p>\state.db`): tabela `sessions` com `model`, `billing_provider`, `estimated_cost_usd`, `started_at`, `ended_at`, `cwd`, `profile_name`.
- Teto do Go: `C:\MarlonScripts\5-Painel-Hermes\dados\stats.jsonl` (última linha: `cota_oficial.status=disponivel`, `monthly.percent=11`, `resets_at=2027-01-13T00:45:05.000Z`). `fiscal_lib.DEFAULT_STATS` já aponta para lá.

### Casa Fiscal (2.3 - Fiscal)
- `scripts/fiscal_lib.py`: `append_event(path, tipo, ator, projeto, resultado, order_id=None, ts=None, extra=None)` — valida a cadeia, calcula hash; `ATORES = ("gerente","gestor","opencode","fiscal","megaman")`. O JSONL é append-only e **só scripts escrevem**; nunca editar à mão.
- `scripts/fiscal.py`: `auditar --order <id>` / `--auto` (escopo geral), `LEVE_CODES = {"CADEIA-TRAILER","F3","F5","F7","F11","PAPEL-GESTOR"}`; exit 0/2/3. `escrever_relatorio()` monta o `.md` do veredito. `auditar` lê `git_commits_interval(repo, base, "HEAD")` — todos os commits desde a base do despacho.
- `scripts/despachante.py`: status/ociosidade/registrar/despachar/brief/relato/fechar — **não alterar** o comportamento existente.
- **Estado atual do repo:** `log/industries-flow.jsonl` está modificado no working tree (eventos seq 87 ordem e 88 despacho desta ordem, escritos pelos scripts). **O executor NÃO commita o JSONL** — o Gerente commita. `scripts/test_fiscal.py` = suíte unittest (roda com `python scripts/test_fiscal.py`; hoje 27 testes; demora ~4 min).
- `2-Gestor`: `scripts/oc-brief.ps1` (lê o brief por stdin, `--auto --archived`, timeout proporcional 900–7200 s, `-Detach`, `-Check`, resolve o exe em `%APPDATA%\ai.opencode.desktop\cli\`); `scripts/commit-agent.sh <NOME> -m "..." -m "Ordem: <id>" -- <caminhos>` (índice temporário; usar em todo commit); `briefs/AAAA-MM-DD-*.md`; `logs/` ignorado pelo git.
- `2.1 - Industries Flow`: **proibido tocar** (ver aviso no topo).

---

## O QUE ENTREGAR

### 1) Fase 1 — Detector de modelos free vigentes (em `C:\MarlonScripts\2.3 - Fiscal`)

**Arquivo:** `scripts/vigia_modelos.py` (novo; Python 3.11, só stdlib para a parte fiscal; sem IA). Testes novos em `scripts/test_fiscal.py` (ou `scripts/test_vigia_modelos.py` rodado junto).

**Comportamento padrão (`python scripts/vigia_modelos.py` = `--verificar`):**
1. Baixa `https://models.dev/api.json` (urllib, timeout 60 s, 2 tentativas, User-Agent identificável). Se a rede falhar: mantém o último estado válido, imprime `sem_rede`, exit 0 (não quebra a cadeia).
2. Classifica os providers `opencode-go` e `opencode`: filtro **custo total zero** (`input+output+cache_read+cache_write == 0`), `tool_call == true`, saída inclui `text`, `status != "deprecated"`, `limit.context >= 200000`.
   - **tier 1** = free do `opencode-go`; **tier 2** = `opencode/deepseek-v4.1-flash-free`; **reserva** = demais free do `opencode` (só informativo, fora da cadeia ativa).
3. Ordena o tier 1 de forma determinística: **probe ok primeiro**, depois alfabético; modelo que falhou no probe fica **fora** da cadeia até o próximo ciclo (motivo gravado). Sem probe ainda = `nao_testado` (entra só se `--probe` não foi pedido? não: entra como nao_testado apenas quando o probe está desligado; com `--probe`, só entra o que passar).
4. Monta:
   - `cadeia_opencode` = tier1 (ok) + tier2 + `opencode-go/deepseek-v4.1-flash` (sempre com prefixo `provider/modelo`).
   - `cadeia_hermes` = tier1 (ok) + `opencode-go/deepseek-v4.1-flash` (**sem tier 2** — opencode/* só roda no cliente OpenCode).
5. Grava `C:\MarlonScripts\2.3 - Fiscal\estado\modelos-vigentes.json` (UTF-8, sem BOM; criar `estado/` se faltar):
   ```json
   {
     "atualizado_em": "2026-12-22T12:50:00Z",
     "fonte": "https://models.dev/api.json",
     "hash": "<sha256 do json canônico sem o campo hash>",
     "cadeia_opencode": ["opencode-go/subq-savant-1.4-free", "opencode/deepseek-v4.1-flash-free", "opencode-go/deepseek-v4.1-flash"],
     "cadeia_hermes": ["opencode-go/subq-savant-1.4-free", "opencode-go/deepseek-v4.1-flash"],
     "tier1_go": [{"id":"subq-savant-1.4-free","nome":"SubQ Savant 1.4 Free","contexto":4194304,"status":"beta","probe":"ok","modalidades_entrada":["text","image","pdf"]}],
     "tier2_deepseek_free": [{"id":"deepseek-v4.1-flash-free","contexto":200000}],
     "reserva_opencode": ["..."],
     "probe": {"quando":"...","resultados":{"beam-contributor":{"ok":false,"http":400,"motivo":"trains on request data (console setting)"}}},
     "mudancas": {"adicionados":[], "removidos":[], "cadeia_anterior":["..."]}
   }
   ```
6. **Mudança gera evento no JSONL do fiscal:** se `cadeia_opencode`/`cadeia_hermes`/tier1 mudou em relação ao estado anterior (ou é a primeira gravação), chama `fiscal_lib.append_event(log, "modelos", "fiscal", "IF", "mudou"|"vigentes", extra={"hash":..., "arquivo":..., "cadeia_opencode":[...], "cadeia_hermes":[...], "adicionados":[...], "removidos":[...]})`. Rodar 2× sem mudança → **não** grava evento. Nunca editar o JSONL à mão.
7. **Probe (`--probe`, e automático para modelo tier1 novo/sem resultado do dia):** 1 requisição mínima por modelo tier1 em `https://opencode.ai/zen/go/v1/chat/completions` com `Authorization: Bearer $OPENCODE_GO_API_KEY` (ler do ambiente ou de `C:\Users\Marlon\AppData\Local\hermes\.env` — **nunca imprimir**), `User-Agent: opencode/2.4.2`, header **`x-opencode-session: ses_probe_<uuid>`**, body `{model:<id sem prefixo>, messages:[{role:user, content:"ping"}], tools:[{type:function, function:{name:"ping",...}}], max_tokens:200}`. Passa se HTTP 200 **e** `tool_calls` presente. Falha → fora da cadeia + motivo (código HTTP + mensagem truncada). **Nunca** probe modelo pago (gastaria).
8. **`--aplicar`** (fase 3 — ver abaixo): depois de verificar, aplica nos perfis Hermes e no config global do OpenCode; `--dry-run` mostra o que mudaria sem escrever.

**Agendamento 24h (sem IA, zero token):** criar launcher `C:\Users\Marlon\AppData\Local\hermes\scripts\vigia_modelos_free.py` (roda `[sys.executable, r"C:\MarlonScripts\2.3 - Fiscal\scripts\vigia_modelos.py", "--aplicar"]`, repassa stdout e exit code) e registrar no perfil default:
`hermes cron create "10 6 * * *" --name "Vigia de Modelos Free (fiscal, sem IA)" --no-agent --script vigia_modelos_free.py --deliver local`
Conferir com `hermes cron list` (job ativo, no_agent, script, diário) e rodar o launcher 1× manualmente (exit 0).

### 2) Fase 2 — OpenCode (executor)

**`C:\MarlonScripts\2-Gestor\scripts\oc-brief.ps1`** (alterar; manter `-Check`, `-Detach`, `-TimeoutSec`, stdin do brief e o resto):
- Novo parâmetro `[string]$Model` (opcional). Sem `-Model`: lê `C:\MarlonScripts\2.3 - Fiscal\estado\modelos-vigentes.json` → `cadeia_opencode`; se o arquivo faltar ou estiver velho (> 26 h), roda o detector sincronamente (`python "C:\MarlonScripts\2.3 - Fiscal\scripts\vigia_modelos.py"`) e relê; se ainda faltar, usa `@('opencode-go/subq-savant-1.4-free','opencode/deepseek-v4.1-flash-free','opencode-go/deepseek-v4.1-flash')` e registra aviso no log.
- Para cada modelo da cadeia, em ordem: grava no log `[oc-brief] modelo=<provider/modelo> tentativa=<n>`; roda `opencode run --auto --archived --model <provider/modelo> ...` (brief por stdin, como hoje); se exit 0 → grava `[oc-brief] modelo_usado=<modelo> exit=0` e encerra; se exit != 0 (erro, 429, 403, timeout 124) → grava `[oc-brief] modelo=<modelo> exit=<código>` e tenta o próximo **na mesma ordem**. Esgotou a cadeia → `[oc-brief] cadeia_esgotada` e sai com o último código (escalar; nunca subir de preço).
- Linha final legível por máquina: `[oc-brief] resumo cadeia=<a|b|c> modelo_usado=<m> tentativas=<n> exit=<código>`.
- `-Check` continua sem chamar o OpenCode e imprime `[oc-brief] check ok timeout=<s> chars=<n> cadeia=<...>`.
- `-Detach` continua igual (processo filho faz o loop e grava `<LogPath>.exit`).

**Config global do OpenCode (`C:\Users\Marlon\.config\opencode\opencode.jsonc`)** — feito pelo `--aplicar` do detector (fase 3): `enabled_providers: ["opencode","opencode-go"]`, `model` e `small_model` = `opencode-go/<free tier1 escolhido>` (hoje `opencode-go/subq-savant-1.4-free`), preservando `$schema`. Backup antes (`.bak-YYYYMMDD-HHMMSS`).

**Auditoria de agentes/subagentes:** conferir `opencode.jsonc` (chave `agent`), `~/.config/opencode/agent/` e os `opencode.json` de projeto — registrar no relato que não há modelo fixo caro (ou corrigir se houver).

### 3) Fase 3 — Hermes / gestores (cérebro)

No `--aplicar` do `vigia_modelos.py`, para **cada um dos 13 config.yaml** (default + 12 perfis com bloco `model:`; pular `fiscal` e a pasta órfã `p05-painel`):
- **Backup** `config.yaml.bak-YYYYMMDD-HHMMSS` na mesma pasta antes de escrever (só se houver mudança). Escrever UTF-8 sem BOM, preservando o resto do arquivo (edições de bloco pontuais; **não** reformatar o arquivo inteiro).
- `model.provider: opencode-go`; `model.default` e `model.main_model` = 1º da `cadeia_hermes` (id **sem** prefixo de provider, ex. `subq-savant-1.4-free`).
- `fallback_providers` = restante da `cadeia_hermes`, cada item `{provider: opencode-go, model: <id>}` (tier1 free primeiro, `deepseek-v4.1-flash` por último). **Nada além disso na lista** (remover `deepseek/deepseek-flash`).
- `delegation`: `provider: opencode-go`, `model` = 1º da cadeia, e `fallback_providers` = mesma lista de fallback (se o Hermes honrar — confirmar no código/teste; se não honrar, manter `delegation.model/provider` em `opencode-go`/`deepseek-v4.1-flash` e registrar o motivo).
- `auxiliary.compression` e `auxiliary.title_generation`: `provider: opencode-go`, `model` = 1º da cadeia, `fallback_chain` = restante da `cadeia_hermes` em `[{provider, model}]`.
- `auxiliary.vision`: `provider: opencode-go`, `model` = 1º tier1 free com `image` em `modalidades_entrada` (hoje `subq-savant-1.4-free`; senão `deepseek-v4.1-flash`), `fallback_chain` = demais tier1 com imagem + `deepseek-v4.1-flash`.
- **Nunca** tocar `personalities`, `toolsets`, `SOUL.md`, `AGENTS.md` nem qualquer outra chave.
- Gravar `estado\modelos-aplicados.json` (data/hora, por arquivo: sha256 antes/depois, default e fallback aplicados, nº de perfis) e `estado\modelos-aviso.md` (aviso curto: cadeia atual, o que mudou — é o "informa os gestores").
- **Verificar pelo loader real:** `hermes -p <perfil> fallback list` em pelo menos 3 perfis (default, manager-developer-hermes, um gestor) e `hermes -p manager-developer-hermes fallback check` (estático) OK. Teste vivo mínimo: `hermes -p manager-developer-hermes chat -q "Responda apenas: OK" -Q` (modelo free) e um teste de `delegate_task` curto em 1 perfil (prova que a delegação funciona na cadeia).

### 4) Fase 4 — Fiscal audita modelo (nova checagem em `C:\MarlonScripts\2.3 - Fiscal`)

Em `scripts/fiscal.py` (e testes em `test_fiscal.py`):
- **Novo código `MODELO`**, gravidade **leve** (incluir em `LEVE_CODES`; reincidência escala para grave pelo mecanismo existente; **não pausa de primeira** — "não pausa o fluxo inteiro; enfileira correção + aviso; pausa só se repetir"). Achados:
  1. uso de modelo **pago diferente de `opencode-go/deepseek-v4.1-flash`** nas respostas das sessões da ordem;
  2. uso de `deepseek-v4.1-flash` pago **havendo free saudável no detector** (`modelos-vigentes.json` com tier1 probe-ok) **sem tentativa de free registrada** para a ordem (se o log do wrapper mostra tentativa de free e depois o pago, é fallback legítimo: registra, **não** aponta).
- **Coleta por ordem (em `auditar --order <id>`):**
  - `opencode.db` somente leitura: sessões de `session_v2` com `directory` nos repos do despacho e `time_created`/`time_updated` dentro de [ts do despacho, agora]; lê `session_message` `type='assistant'` (`data.model.id/providerID`, `data.tokens`, `data.cost`).
  - `state.db` do Hermes (default e perfis) somente leitura: `sessions` com `cwd` nos repos do despacho e janela sobreposta; `model`, `billing_provider`, `estimated_cost_usd`.
  - `modelo_pedido` = 1º da `cadeia_opencode` do `modelos-vigentes.json` vigente; `modelo_usado`/tentativas do log do `oc-brief` da janela (linha `[oc-brief] resumo ...`), quando houver.
- **Registrar no JSONL** um evento `modelos` (ator `fiscal`, `order_id`, `projeto`, `resultado`) **antes** do `veredito`, com `modelo_pedido`, `modelos_resposta` (lista `{provider, model, tier, tokens_in, tokens_out, custo}`), `tier` (`free`/`deepseek_free`/`pago_flash`/`pago_outro`/`misto`), `custo_total`. Tier pelo estado do detector (`tier1_go`/`tier2_deepseek_free`/`pago_flash`/outro).
- **Escopo temporal:** aplicar a checagem só a ordens cujo despacho seja ≥ `atualizado_em` (ou `criado_em`) do primeiro `modelos-vigentes.json` — ordens antigas não são retroativamente apontadas (registrar em `nao_verificado` quando for o caso).
- **Linha de resumo de modelos** (`python scripts/fiscal.py resumo-modelos [--dias N] [--json]`, default N=1): calcula % de tokens em free (tier1), % em DeepSeek free (tier2), % em pago Flash, % em outros pagos (últimos N dias, de `opencode.db` + `state.db`) e a projeção do teto de 90% do Go (mesma conta do TETO com `stats.jsonl`). Imprime **uma linha**:
  `modelos: free=XX% deepseek_free=YY% pago_flash=ZZ% outros_pagos=WW% | teto_go: mensal=11% projecao=77% gatilho=nao`
  e inclui a seção `## Uso de modelos` no relatório `.md` do veredito (`escrever_relatorio`). **Obs.:** não existe gerador local do "relatório 21:30" (procurado em 2.3/2-Gestor/5-Painel em 22/12) — a linha fica exposta no comando + nos relatórios do fiscal para o relatório do MegaMan consumir; registrar isso no relato.
- **Testes:** casos sintéticos (opencode.db/state.db em temp, `modelos-vigentes.json` em temp) provando: pago outro → leve `MODELO`; pago Flash com free saudável sem tentativa → leve; free tentado e depois Flash → sem achado; free usado → sem achado; resumo-modelos imprime a linha. Rodar `python scripts/test_fiscal.py` completo (OK).

### 5) Fase 5 — Docs dos gestores (só `2-Gestor`; 2.1 fica intocada)

- `DOCS/07-GESTORES.md`: seção nova "Modelos — Fluxo de Modelos Gratis Primeiro" com: ordem da cadeia (free infinito → DeepSeek free → `opencode-go/deepseek-v4.1-flash`), teto pago absoluto (nunca outro pago), detector `modelos-vigentes.json` como fonte da lista (verificado a cada 24h pelo fiscal, sem IA), proibição de pinar modelo pago caro em agente/config, cuidado com Contributor que treina nos prompts (aprovado nos projetos atuais; projeto sensível = perfil sem free), nomes dos dois fluxos.
- `DOCS/08-GERENTE/PARA-GESTORES.md`: mensagem curta `M-031` com a mesma regra e o ponteiro para o detector/estado.
- `DOCS/08-GERENTE/REGRAS.md` (opcional, 1 parágrafo) e `DOCS/03-ERROS-E-APRENDIZADOS.md` só se houver aprendizado novo.
- **Não** editar `AGENTS.md` (exige aprovação escrita do DEV) nem `2.1 - Industries Flow`.

---

## PROIBIDO

- Tocar, escrever ou commitar em `C:\MarlonScripts\2.1 - Industries Flow` (dirty da `IF-20261222-001`).
- Editar `SOUL.md`/`AGENTS.md` de perfil ou de projeto.
- Imprimir segredo (`OPENCODE_GO_API_KEY`, `.env`, `service.json`) — ler só em variável; nunca no log/brief/commit.
- Usar modelo pago diferente de `opencode-go/deepseek-v4.1-flash`; probe pago; gasto além do mínimo (probes free + 1 teste vivo curto).
- Editar o JSONL à mão; commitar `log/industries-flow.jsonl` (o Gerente commita); `git add -A`/`git add .`/`commit -a`/`--amend`/`rebase`/`push --force`; push (o Gerente faz).
- Alterar o comportamento existente de `despachante.py`, das checagens F1–F14 e dos testes existentes (só adicionar `MODELO`, `resumo-modelos` e o detector).
- Criar cron com IA (`--no-agent` obrigatório); rodar `hermes gateway restart` (o gateway serve esta sessão).

## CRITÉRIO DE ACEITE (medível — o relato traz a saída crua)

1. `python scripts/vigia_modelos.py` exit 0; `estado/modelos-vigentes.json` com `atualizado_em`, `hash` conferindo com sha256 do conteúdo, `cadeia_opencode`/`cadeia_hermes`, tier1 com probe (hoje só `subq-savant-1.4-free` ok; `beam-contributor`/`iceman-contributor-free` fora com motivo); rodar 2× sem mudança não gera evento novo; `validar_cadeia` OK.
2. `--aplicar` altera os 13 config.yaml com backup `.bak-*`; `fallback_providers` sem `deepseek/deepseek-flash`; `auxiliary.compression/vision/title_generation` e `delegation` na cadeia; `hermes -p manager-developer-hermes fallback list` mostra a cadeia nova; `fallback check` ok; `hermes -p manager-developer-hermes chat -q "Responda apenas: OK" -Q` responde com o free; `delegate_task` curto funciona (ou motivo medido).
3. `opencode.jsonc` com `enabled_providers` e `small_model` free; `oc-brief.ps1 -Check` ok; teste real curto com `-Model opencode-go/subq-savant-1.4-free` (dir temporário fora de repo) grava `[oc-brief] resumo ... modelo_usado=...`; teste com 1º modelo inválido na cadeia prova a tentativa do próximo no log.
4. `fiscal.py` tem `MODELO` leve + evento `modelos` + `resumo-modelos`; `python scripts/test_fiscal.py` OK (suíte antiga + novos); `fiscal.py resumo-modelos` imprime a linha.
5. Cron "Vigia de Modelos Free (fiscal, sem IA)" ativo em `hermes cron list` (no_agent, script `vigia_modelos_free.py`, diário); launcher rodado 1× exit 0.
6. Docs em `2-Gestor` (07-GESTORES + PARA-GESTORES M-031) commitadas; `git status --short` limpo em `2.3 - Fiscal` (fora o `log/industries-flow.jsonl` que o Gerente commita) e em `2-Gestor` (fora untracked pré-existentes `cache/`); commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261222-007` (usar `commit-agent.sh`).

## CONTRATO DE RETORNO (o relato do executor)

`RESULTADO` (1 frase) · `status` · `arquivos_alterados` (com `git log -1 --stat` e hashes) · `comandos_executados` (literais) · `evidencia` (saídas cruas: JSON do estado, `fallback list`, logs do wrapper, testes, cron list) · `nao_testado` · `riscos` · `proximo_passo` · **quem executou o quê** (OpenCode × Gerente) · **Onde está registrado** · `order_id`.

**Ordem: IF-20261222-007**
