# IF-20261225-004 — Por que o vigia não despacha? Corrigir o tempo morto (brief)

- **order_id:** IF-20261225-004
- **Projeto:** IF (fluxo) · **Origem:** DEV via MegaMan — fila aprovada, posição 20.9246 `correcao-vigia-tempo-morto`, aprovada por NMarlon em 2026-12-25 10:21 (frente da fila).
- **Repos do despacho (bases gravadas no despacho seq 464):**
  - `C:\MarlonScripts\2-Gestor` — base `3b04a51` (remoto `origin` master)
  - `C:\MarlonScripts\2.1 - Industries Flow` — base `494679b` (sem remoto)
  - `C:\MarlonScripts\2.3 - Fiscal` — base `2c9e8ba` (sem remoto)
  - `C:\MarlonScripts\Site TechFinder Servicos` — base `5ceb613` (remoto `origin` main; só `painel/industries-flow`, `scripts/sincronizar_fila_estado.py`, testes e `docs/PAINEL-INDUSTRIES-FLOW.md`; **nunca** o site principal)
- **Executor:** OpenCode (delegado via `oc-brief.ps1`; identidade `OPENCODE-WORKSPACE`; todo commit desta ordem leva, em linha própria, `Ordem: IF-20261225-004`). O gestor/MegaMan registra/despacha, confere na fonte, instala a tarefa Windows, faz push e fecha. **O OpenCode NÃO faz push.**
- **Teto (IF):** exceção `TETO` seq 356 (teto temporário dez/2026 = 110% mensal, escopo IF, até 2027-01-01T02:59:59Z). Leitura 2026-12-25 09:58 BRT (fechamento da IF-20261225-003): `percentual_atual=21.0`, `consumo_dia_pp=1.0`, `projecao_fim=40.0`, `gatilho=false`. Fluxo de Modelos Grátis Primeiro; se o fiscal bloquear por teto, parar e relatar.

## Plano escrito e reavaliado (aprovado antes de executar)

**Causa raiz medida (não re-investigue; o gestor já mediu em 2026-12-25 11:49–12:20 BRT):**
1. O cron do Hermes `39d8e987eb53` (`cron-disparar.py`, `*/15`, `no_agent`) **rodou sem lacuna** todo o dia 25/12: `cron/executions.db` tem 49 execuções de 00:00:36 a 12:15:40 BRT, todas `status=completed`, `error=None`; `cron/output/estado-disparo.jsonl` registra uma linha a cada ~15 min. Nos 4 intervalos mortos ele registrou **`skip: sem-ordem-pendente`**: 00:45–02:45, 03:45–06:00, 06:30–09:00 e 10:00–11:45 BRT.
2. O motivo é que **não havia ordem pendente aprovada registrada no despachante**: a fila aprovada oficial vive do lado do MegaMan; o `despachante.py` só conhece o que foi registrado via `registrar-ordem`, e cada ordem recente foi registrada **só na hora do próprio despacho** (ex.: `IF-20261225-001` seq 433 às 02:56 BRT, `IF-20261225-002` seq 442 às 06:05, `IF-20261225-003` seq 455 às 09:11). Nos fechamentos, o evento `fila_livre` saiu com `proxima=None` (seq 432, 441, 462) porque não havia pendente registrada. Contraste que prova o mecanismo: em 2026-12-24 03:03Z o MegaMan registrou 9 ordens de uma vez (seq 283–291) e o cron disparou **25 vezes** naquele dia (inclusive de madrugada e pela manhã); quando o lote esvaziou (fechamento da 009 às 17:56Z), o tempo morto voltou.
3. **Não foi**: `pausa` (todos os projetos `pausa=false`), `em_execucao` alheio (vazio entre ordens), **claim** (`cron-disparo-claims/` só tem 4 claims antigos de 24/12: 007/008/009/014; nenhuma linha `disparo-em-andamento` hoje), **janela/dia** (25/12/2026 é sexta; janela 24h seg–sáb; sem `skip: domingo`), **teto diário** (removido).
4. **Hipótese do jogo/PC dormindo (NMarlon 10:22): refutada para o cron.** O Windows está ligado desde 24/12 16:02 (sem reboot/sono: nenhum evento Kernel-Power 42/107/41/6008 no período), o gateway Hermes está de pé (pid 16884 desde 24/12 16:06) e o cron executou a cada ~15 min inclusive de madrugada (00:30→03:00 sem lacuna). A 4ª ocorrência (09:58→11:49) tem a mesma causa das três da madrugada; não é causa diferente.
5. **O vigia de 5 min nunca existiu no PC.** `hermes hooks list` = nenhum shell hook; `hermes cron` (default) só tem backup (pausado), vigia de modelos (06:10) e o disparo `*/15`; tarefas Windows `IndustriesFlow-*` = `AutoRecuperacao`, `CertificacaoEficiencia`, `SyncEstadoPainel` (5 min, `LastTaskResult=0`); nenhum arquivo/script `industries-flow-vigia` nos repos; `2.3 - Fiscal/scripts/vigia_sessao.py` é handover de falha repetida (não agenda nada, não despacha) e `vigia_modelos.py` é de modelos free. O "hook industries-flow-vigia" era só intenção (decisão de 21/12), não instalação.
6. A fila local `2.1 - Industries Flow/fila-pendente.json` (criada na IF-20261224-001) está parada em `atualizado_em=2026-12-24T03:05:00Z`, só com itens antigos; o cron não a lê. Nada no PC transforma fila aprovada em ordem registrada.

**Desenho da correção (mínimo, determinístico, sem IA):**
- (a) A fila aprovada no PC (`fila-pendente.json`) passa a poder carregar itens **promovíveis**: `gate==""`, `projeto`, `aprovacao`, `descricao` e `order_id==""`. O **vigia** (`vigia_despacho.py`, 5 min, tarefa Windows) promove o primeiro item promovível quando **não há pendente despachável registrada**, chamando `despachante.py registrar-ordem` com a descrição marcada `[fila:<id>] ...` (idempotência: se já existe evento `ordem` com esse marcador, não registra de novo; lock de processo evita corrida). Depois chama `cron-disparar.py` (lógica e claim atômicos intactos) para despachar. Assim, ao fechar uma ordem: o vigia (≤5 min) ou o cron (≤15 min) despacha a próxima já registrada; quando o pipeline esvazia, o vigia promove a próxima da fila local antes de alguém fechar.
- (b) **Alerta de ociosidade** (X=20 min): o vigia roda `despachante.py ociosidade --json --limite-min 20` a cada tick e grava `2.3 - Fiscal/estado/ociosidade.json`; o sync do painel publica `ociosidade` e a página mostra banner visível quando `alerta=true`. Custo de IA: zero.
- (c) O painel "rodando agora" continua lendo `state.db` (sessões vivas) + `em_execucao`; o despacho do vigia chama o mesmo `cron-disparar.py` (sessão Hermes nasce em `state.db`) — provar no teste/sonda.

## Contexto já verificado na fonte (NÃO re-investigue)

- `2-Gestor/scripts/cron-disparar.py` (566 linhas): travas na ordem dia(domingo skip)→`em_execucao`→pausa/rio/gate→claim atômico `<claims-dir>/<order_id>.json` (`O_CREAT|O_EXCL`, TTL 60 min ou pid vivo)→`hermes -p <perfil> -z` destacado→JSONL. Aceita `--dry-run --simular-agora --log-arquivo --despachante --despachante-log --claims-dir --claim-ttl-min --comando-disparo`. **Não alterar a lógica nem o claim.**
- `2.3 - Fiscal/scripts/despachante.py`: `status` (JSON com `em_execucao`, `pausa`, `ordens[]` com `estado`/`fila`/`gate`), `registrar-ordem --projeto --origem --decisao --descricao [--gate] [--ator megaman]` (imprime só o `order_id`; aceita `--log` global para fixture), `ociosidade --json --limite-min N [--now ISO]` (JSON com `ocioso`, `alerta`, `minutos_ocioso`, `pendentes`, `proxima`, `em_execucao`, `pausa`, `pausa_motivo`, `limite_min`, `atualizado_em`; `alerta = pendentes and not em_execucao and minutos > limite`; exit 4 se alerta). `TIPOS_ATIVIDADE = ordem, despacho, fechamento, veredito, retomada`. **Não alterar `despachante.py`/`fiscal.py`.**
- `2-Gestor/scripts/cron_disparo_industries.py` (launcher do cron, instalado em `<HERMES_HOME>/scripts/`): não mudar.
- `Site TechFinder Servicos/scripts/sincronizar_fila_estado.py` (1087 linhas): lê `despachante.py status`, JSONL, `fila-pendente.json` (CLI `--fila-pendente`, default `C:\MarlonScripts\2.1 - Industries Flow\fila-pendente.json`), `fiscal.py resumo-eficiencia`, `state.db` dos perfis (`sessoes_vivas`); monta `estado` com `atualizado_em, fresco, pausa, pausa_motivo, em_execucao, sessoes_vivas, fila, concluidas, [ultimo_veredito], [observacao], [eficiencia]`. `montar_estado(status, eventos, momento, eficiencia=None, fila_pendente=None, hermes_dir=None)`. Itens de `fila-pendente.json` sem `order_id` hoje viram `order_id = item.id`; itens com `order_id` existente no status mas não pendente são pulados.
- `Site .../painel/industries-flow/lib.php`: `if_normalizar($dados)` devolve array com chaves `atualizado_em, fresco, pausa, pausa_motivo, observacao, exemplo, em_execucao, sessoes_vivas, fila, concluidas, eficiencia...`; `index.php` renderiza topo (`if-estado-topo`), avisos `.if-aviso`/`.if-aviso-erro`, seções. Testes: `scripts/test_sincronizar_fila_estado.py` (40 OK hoje), `scripts/test_painel_industries_flow.php` (PASS=70 FAIL=0 hoje), `php -l`. `php` do PATH pode faltar: portátil em `C:\Users\Marlon\AppData\Local\Temp\opencode\php-portatil\php\php.exe` (o executor resolve; não precisa inventar).
- `Site .../scripts/deploy.py --upload --remote-dir / --somente painel/industries-flow` já foi usado com sucesso (IF-20261224-014/015/017); credenciais no `.env` local (nunca imprimir). **Nunca** `--somente` outro caminho nem deploy do site principal.
- `2-Gestor/scripts/testes/test_cron_disparar.py`: 8 testes existentes (`test_tick_duplo_segundo_pula`, `test_claim_*`, `test_gate_*`); usar fixtures em `tempfile`, `--comando-disparo "cmd /c echo"` (não abre sessão), `--claims-dir` e `--log-arquivo` em tmp.
- `2-Gestor/scripts/instalar_sync_estado.ps1` (em `Site .../scripts/`): modelo de `Register-ScheduledTask` sem admin, `pythonw.exe`, gatilho diário com `RepetitionInterval`, `MultipleInstances IgnoreNew`, `StartWhenAvailable`, `ExecutionTimeLimit`.
- Windows: host em `America/Sao_Paulo`; `2026-12-25` é sexta-feira. Git via `C:/Program Files/Git/cmd/git.exe`; `commit-agent.sh <NOME> -m "<assunto>" -m "Ordem: IF-20261225-004" -- <caminhos>` rodado do cwd do repo; Python 3.11 no PATH (`python`).

## Escopo único

### 1. `2-Gestor/scripts/vigia_despacho.py` (novo; stdlib; determinístico; sem IA; sem rede)

CLI:
```
python scripts/vigia_despacho.py executar [--fila PATH] [--despachante PATH]
    [--fiscal-log PATH] [--estado PATH] [--log-vigia PATH] [--limite-min 20]
    [--now ISO] [--dry-run] [--cron-script PATH] [--estado-disparo PATH]
    [--claims-dir PATH] [--comando-disparo CMD]
```
Defaults: `--fila "C:\MarlonScripts\2.1 - Industries Flow\fila-pendente.json"`, `--despachante "C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py"`, `--estado "C:\MarlonScripts\2.3 - Fiscal\estado\ociosidade.json"`, `--log-vigia "C:\MarlonScripts\2-Gestor\logs\vigia-despacho.jsonl"`, `--cron-script "C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py"`. `--fiscal-log` (quando dado) passa `--log <PATH>` a todo comando do despachante; `--estado-disparo` → `--log-arquivo` do cron; `--claims-dir` → `--claims-dir` do cron; `--comando-disparo` → `--comando-disparo` do cron; `--now` → `--now` no despachante e `--simular-agora` no cron. Sem overrides = produção.

Comportamento de `executar` (nesta ordem):
1. **Lock**: `Path(log_vigia).parent / "vigia-despacho.lock"` criado com `os.open(O_CREAT|O_EXCL|O_WRONLY)` (conteúdo `pid` e `ts`). Se existir e mtime < 120 s → imprime `skip: lock` e sai 0 (sem logar). Se stale (>120 s) → remove e tenta criar. Sempre remove o lock no `finally` do próprio processo.
2. **Dia local** (America/Sao_Paulo, `--now` opcional): se domingo → **não** promove nem chama o cron; gera o estado de ociosidade com `domingo=true` e `alerta=false`; loga `{"evento":"domingo"}`; sai 0.
3. **Status** (`despachante.py status`): `em_execucao`; `pendentes_despachaveis` = ordens com `estado=="pendente"` e `fila=="aprovada"` e `gate` vazio/None.
4. **Promoção** (máx. 1 por tick): se `pendentes_despachaveis` estiver vazio, ler `--fila` (JSON `{"itens":[...]}`); candidato = primeiro item (ordem do array) com `gate` vazio, `order_id` vazio, `projeto`, `aprovacao` e (`descricao` ou `titulo`) preenchidos. Antes de registrar, ler o log fiscal (JSONL; `--fiscal-log` ou default `2.3 - Fiscal/log/industries-flow.jsonl`) e procurar evento `ordem` cuja `descricao` contenha `[fila:<item.id>]`; se achar, **não** registra (já promovido). Senão: `registrar-ordem --projeto <item.projeto> --origem "DEV via MegaMan (fila automatica)" --decisao <item.aprovacao> --descricao "[fila:<item.id>] <item.descricao ou item.titulo>" --ator megaman` (+ `--log <fiscal_log>` se passado); captura o `order_id` impresso. Em `--dry-run`: só imprime `dry-run: promoveria [fila:<id>] ...`. Falha ao registrar: registra no log-vigia `{"evento":"promocao_erro",...}` e segue (exit 1 ao final).
5. **Disparo**: rodar `cron-disparar.py` (subprocesso, com os overrides acima). `rc==2` = disparou; `0` = pulou; `1` = erro. Registrar no log-vigia `{"evento":"despacho","exit":rc,"saida":"<1ª linha stdout, <=300 chars>"}`. Em `--dry-run` não chama (imprime).
6. **Ociosidade**: rodar `despachante.py ociosidade --json --limite-min <L>` (+ `--now`/`--log` se passados), parsear JSON e **gravar estado** atômico (`tmp` no mesmo dir + `os.replace`) em `--estado` (`--dry-run`: não grava):
```json
{"schema":1,"atualizado_em":"<UTC Z>","limite_min":20,"ocioso":false,"alerta":false,
 "minutos_ocioso":0.0,"pendentes":[],"proxima":null,"em_execucao":[],"pausa":false,
 "pausa_motivo":null,"domingo":false,"fonte":"vigia_despacho.py"}
```
(`alerta` do `despachante.py ociosidade`; se domingo, forçar `alerta=false`, `ocioso=false`.) Registrar no log-vigia uma linha por tick: `{"ts":"<ISO -03:00>","evento":"tick","domingo":bool,"promovido":<id|null>,"promovido_order_id":<id|null>,"despacho_exit":<int|null>,"despacho_saida":"...","alerta":bool,"minutos_ocioso":...,"pendentes":N}`. Quando `alerta==true`, a linha do tick já é o registro visível no histórico (nada de spam extra).
7. **Exit**: 0 em operação normal (mesmo com alerta ou skips); 1 só em erro real (exceção não tratada ou falha de registro/estado). Sem traceback; stdout em texto legível e `--json` opcional com o resumo do tick.

Requisitos: nunca escrever no `fila-pendente.json` (a fila é input; o vínculo fica no marcador `[fila:<id>]` do evento `ordem`); nunca escrever no JSONL do Fiscal; nunca chamar Hermes/OpenCode de verdade (só o `cron-disparar.py` com os overrides; em produção ele chama `hermes -p ... -z` como já faz hoje).

### 2. `2-Gestor/scripts/instalar_vigia_despacho.ps1` (novo)

Modelo `instalar_sync_estado.ps1` (sem admin, idempotente, `-Remover` opcional): tarefa **`IndustriesFlow-VigiaDespacho`**, gatilho diário + repetição a cada **5 min**, ação `pythonw.exe "<script>" executar` com WorkingDirectory `C:\MarlonScripts\2-Gestor`, `MultipleInstances IgnoreNew`, `StartWhenAvailable`, `ExecutionTimeLimit 5 min`, `AllowStartIfOnBatteries`, `DontStopIfGoingOnBatteries`, descrição citando "vigia de despacho e ociosidade (sem IA)". Não executar a instalação aqui (o gestor roda depois).

### 3. `2-Gestor/scripts/testes/test_vigia_despacho.py` (novo; unittest; fixtures em tempfile; nunca toca log/claims reais; nunca abre sessão Hermes)

Casos obrigatórios (todos com `--fila/--fiscal-log/--estado/--log-vigia/--claims-dir/--estado-disparo` em tmp; `--comando-disparo "cmd /c echo"`):
1. `test_promove_primeiro_item_e_e_idempotente`: fila com 1 item promovível (order_id vazio) + 1 item com gate; rodar 2× → exatamente 1 evento `ordem` no log tmp, descrição contendo `[fila:<id>]`, `--ator` megaman, e o item de gate nunca vira ordem; 2ª execução não cria nova ordem.
2. `test_nao_promove_se_ja_existe_pendente`: fila promovível + log com ordem pendente registrada → nenhuma promoção.
3. `test_nao_duplica_promocao_com_marcador`: log já tem `ordem` com `[fila:<id>]` e fila ainda sem order_id → nenhuma nova ordem.
4. `test_push_concorrente_promove_uma_vez`: 2 processos `vigia_despacho.py executar` simultâneos (mesma fila/log tmp, `--now`, sem dry-run, comando echo) → exatamente 1 evento `ordem` para o item; nenhum erro fatal.
5. `test_disparo_duplo_recusado`: log tmp com ordem pendente aprovada (sem em_execucao); 2 processos simultâneos do vigia (e/ou vigia + `cron-disparar.py` direto) com `--comando-disparo "cmd /c echo"` → exatamente 1 linha `acao=="disparo"` no `--estado-disparo`, ≥1 linha `skip: disparo-em-andamento`, exatamente 1 arquivo em `--claims-dir`, exit 0/2 coerentes.
6. `test_domingo_nao_promove_nem_dispara`: `--now 2026-12-27T10:00` (domingo) com fila promovível e pendente → nenhum evento novo no log, nenhuma linha `disparo`, estado com `domingo=true, alerta=false`.
7. `test_alerta_ociosidade_acima_do_limite`: log tmp com ordem aprovada pendente + fechamento/veredito antigos (>20 min de `--now`, sem em_execucao) → estado `alerta=true`, `minutos_ocioso > 20`, `limite_min=20`, `pendentes` com a ordem; com atividade recente (`--now` perto) → `alerta=false`.
8. `test_estado_e_log_json_validos`: estado e cada linha do log-vigia são JSON válidos com os campos do contrato; `--dry-run` não cria/reescreve estado nem log nem registra ordem.
Rodar: `python scripts/testes/test_vigia_despacho.py` (exit 0, `OK`).

### 4. `2.1 - Industries Flow/fila-pendente.json` + `DOCS/FILA-PENDENTE.md`

No `fila-pendente.json`, **inserir no início do array `itens`** (antes do item da posição 20.93), mantendo os existentes intactos, e atualizar `atualizado_em` para `"2026-12-25T15:40:00Z"`:
```json
{
  "posicao": 20.9246,
  "id": "correcao-vigia-tempo-morto",
  "titulo": "Por que o vigia nao despacha? Corrigir o tempo morto",
  "projeto": "IF",
  "order_id": "IF-20261225-004",
  "aprovacao": "NMarlon 2026-12-25 10:21 (frente da fila)",
  "descricao": "Diagnostico e correcao do vigia/cron: tempo morto entre ordens, vigia 5 min sem IA, alerta de ociosidade",
  "gate": ""
},
{
  "posicao": 20.9247,
  "id": "correcao-sessao-unica-cron",
  "titulo": "Correcao E-081: cron usa sessao persistente Gestor por perfil em vez de hermes -p -z (sessao nova por ordem)",
  "projeto": "IF",
  "order_id": "",
  "aprovacao": "Padrao NMarlon 2026-12-21 18:34 (quebra de regra apontada nao pausa; correcao enfileirada) + E-081 da auditoria IF-20261225-003; enfileirada pelo MegaMan 2026-12-25",
  "descricao": "Correcao E-081: o caminho de disparo do cron passa a usar a sessao persistente Gestor por perfil (ponte_api_perfil.py despachar / API /p/<perfil>/api/sessions, session_id vivo) em vez de hermes -p <perfil> -z (sessao nova por ordem, custo de releitura); manter domingo nada, janela 24h seg-sab, sem teto, claim atomico por order_id, teste de disparo duplo; docs",
  "gate": ""
}
```
Em `DOCS/FILA-PENDENTE.md`, atualizar a seção de schema/regra: itens com `gate` vazio, `projeto`, `aprovacao` e `descricao` e sem `order_id` são **promovíveis** pelo vigia (`vigia_despacho.py` promove no máximo 1 por tick quando não há pendente despachável registrada; chama `registrar-ordem` com descrição `[fila:<id>] ...`); itens com `gate` ou sem `aprovacao` continuam marcos GATE/FUTURO/FINAL e nunca são promovidos; o `order_id` resultante aparece no painel pelo marcador lido do log fiscal; o arquivo continua sendo mantido por MegaMan/gestor (o vigia não reescreve o arquivo).

### 5. `Site TechFinder Servicos`

- `scripts/sincronizar_fila_estado.py`:
  - `ler_ociosidade(fiscal_dir)` lê `<fiscal_dir>/estado/ociosidade.json` (JSON dict; ausente/inválido → `None`, loga aviso e não derruba); `montar_estado(..., ociosidade=None)` inclui `estado["ociosidade"] = ociosidade` só quando não-None (payload antigo continua válido); `main` passa a ler e imprime `ociosidade=1/0` no resumo do log (mantém compatibilidade).
  - No merge de `fila-pendente`: para item **sem** `order_id`, antes de cair em `order_id=item.id`, procurar nos `eventos` um evento `ordem` cuja `descricao` contenha `[fila:<item.id>]`; se achar, usar o `order_id` real desse evento (e o `projeto`/`titulo` do status se existir; se o order_id existir em `ids_status` e não for pendente, pular como nos demais).
  - Testes novos em `scripts/test_sincronizar_fila_estado.py` (payload com `ociosidade` quando o arquivo existe; ausência tolerada; mapeamento `[fila:<id>]` no item sem order_id).
- `painel/industries-flow/lib.php` + `index.php`:
  - `if_ociosidade_normalizar($valor)` → `null` ou `['alerta'=>bool,'ocioso'=>bool,'minutos'=>float|null,'limite_min'=>int|null,'pendentes'=>lista de order_id (strings),'proxima'=>string|null,'atualizado_em'=>string,'domingo'=>bool]`; `if_normalizar` devolve `'ociosidade' => $ocio` (null quando ausente).
  - `index.php`: quando `$estado['ociosidade']['alerta'] === true`, renderizar banner visível (classe `if-aviso if-aviso-ociosidade`, texto ex. **"Fila ociosa"** — ordem pendente há N min sem nada rodando (limite X min); com escape `if_e`; nada de HTML vindo do JSON). Quando `alerta=false`/ausente, nada muda.
  - Testes em `scripts/test_painel_industries_flow.php`: banner presente com alerta=true (texto e números escapados), ausente com alerta=false e sem o campo; payload antigo segue OK.
  - `docs/PAINEL-INDUSTRIES-FLOW.md`: documentar `ociosidade` (origem, campos, banner, limite 20 min).
  - Rodar suítes: `python scripts/test_sincronizar_fila_estado.py`, `php scripts/test_painel_industries_flow.php`, `php -l` em `lib.php`/`index.php`.
  - **Deploy só do painel** (como nas ordens 014/015/017): `python scripts/deploy.py --upload --remote-dir / --somente painel/industries-flow`; conferir no ar `401` sem auth, `200` com auth (credenciais do `.env` local, nunca imprimir), site principal `/` `200`; registrar saídas.

### 6. `2.3 - Fiscal/.gitignore`

Adicionar `estado/ociosidade.json` (estado de runtime do vigia; não versionar). Nenhuma outra mudança no repo fiscal.

### 7. Docs

- `2.1 - Industries Flow/DOCS/CRON-DISPARO.md`: nova seção "Vigia de despacho (5 min, sem IA), fila promovível e alerta de ociosidade": causa raiz medida nos 4 intervalos de 25/12 (cron vivo, sem pendente registrada; vigia nunca instalado), o fluxo novo (fila-pendente → vigia promove `[fila:<id>]` → cron-disparar com claim atômico → painel), tarefa `IndustriesFlow-VigiaDespacho`, `estado/ociosidade.json` + banner, X=20 min, comandos de teste e como provar (dry-run com cópia do log). Manter intactas as decisões já documentadas (domingo nunca, 24h seg–sáb, sem teto diário).
- `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`: **E-082** com o que aconteceu/por que dói/regra (raiz: fila aprovada fora do PC e sem promoção automática; cron 100% vivo mas sem pendente; vigia 5 min nunca instalado; 4 intervalos: 00:35→02:50, 03:37→05:49, 06:26→08:49, 09:58→11:49; hipótese de jogo/PC dormindo refutada com evidência; regra: fila aprovada no PC precisa de item promovível + vigia 5 min + alerta de ociosidade; fechar sem próximo registrado é tempo morto garantido).

## Proibido

- Alterar `cron-disparar.py` (lógica/travas/claim), `despachante.py`, `fiscal.py`, `cron_disparo_industries.py`, `auto_recuperacao.py`; editar `log/industries-flow.jsonl`; registrar/despachar ordem real nos testes; rodar `hermes cron run`, `hermes -p ... -z` real ou `oc-brief.ps1` real; abrir sessão Hermes real; criar/alterar tarefas Windows (o gestor instala); tocar em `SOUL.md`/`AGENTS.md`; tocar no site principal Tech Finder (só `painel/industries-flow` + scripts/testes/docs do painel; deploy só `--somente painel/industries-flow`); imprimir ou commitar segredo/`.env`; fazer push; `git add -A`/`git add .`/`commit -a`/`--amend`/`rebase`/`push --force`; alterar o brief registrado; implementar a correção da 20.9247 (sessão persistente do cron) — escopo separado.
- Se algo falhar (permissão, suíte vermelha, divergência), parar o item e relatar com a saída — não improvisar nem mascarar.

## Critério de aceite (verificável)

1. **Diagnóstico reproduzível:** com cópia do log real truncada em seq 462 (`<tmp>/fiscal-ate-462.jsonl`), `python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-25T10:05 --despachante-log <cópia>` → `skip: sem-ordem-pendente`; com cópia até seq 432 em `2026-12-25T01:00` → idem; com cópia até seq 432 em `2026-12-25T02:56` (já com a ordem 001 registrada? não: até 433) → `dry-run: dispararia IF-20261225-001` (mostra que o cron funciona quando existe pendente). Registrar a saída no relatório e no doc.
2. **Promoção idempotente/concorrente:** `python scripts/testes/test_vigia_despacho.py` OK (8 casos, incluindo 2 processos simultâneos → 1 `ordem`).
3. **Disparo duplo recusado:** no mesmo teste, 2 disparos simultâneos com `--comando-disparo "cmd /c echo"` → exatamente 1 `disparo` no JSONL e 1 claim; `python scripts/testes/test_cron_disparar.py` (8 testes existentes) continua OK.
4. **Domingo/24h:** teste do vigia com domingo não promove/dispara; `cron-disparar.py --dry-run --simular-agora 2026-12-27T10:00` → `skip: domingo`; nenhuma trava de janela para 24h seg–sáb foi adicionada.
5. **Ociosidade:** estado JSON gravado com `alerta=true` no cenário >20 min e `alerta=false` no recente; sync inclui `ociosidade` no payload; PHP renderiza o banner só com `alerta=true`; suítes do sync/PHP OK (`Ran ... OK`; `PASS=... FAIL=0`); `php -l` limpo.
6. **Painel:** deploy só de `painel/industries-flow`; sondas `401` sem auth, `200` com auth, `/` `200`; `docs/PAINEL-INDUSTRIES-FLOW.md` atualizado com o campo e o banner.
7. **Commits:** em cada repo tocado, commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261225-004` (2-Gestor: vigia, instalador, testes, E-082, docs de CRON-DISPARO em 2.1... atenção: CRON-DISPARO.md mora em 2.1; 2.1 commita fila + FILA-PENDENTE.md + CRON-DISPARO.md; 2.3 commita `.gitignore`; Site commita sync/PHP/testes/docs). Nenhum arquivo de estado/log commitado. Listar todos os commits (repo, sha, arquivos).

## Contrato de retorno

Responder em texto curto e objetivo: (a) arquivos alterados por repo e sha dos commits; (b) saídas literais das suítes e dos testes de aceite 1–6 (números: testes OK, PASS/FAIL, HTTP 401/200/200, arquivos do deploy); (c) comandos de deploy; (d) o que não foi testado/riscos; (e) confirmação de que nenhum arquivo proibido foi tocado (log real, claims reais, site principal, .env). Não resumir saída de teste: colar as linhas finais.

Ordem: IF-20261225-004
