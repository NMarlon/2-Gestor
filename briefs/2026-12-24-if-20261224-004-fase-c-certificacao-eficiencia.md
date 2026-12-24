# Brief · IF-20261224-004 · Fase C: semana de medição com metas e certificação final com evidência

**order_id:** `IF-20261224-004`
**Projeto:** IF · **Origem:** DEV via MegaMan (fila aprovada posição 20.95; decisão NMarlon 2026-12-23 12:31 — plano fluxo eficiente, Fase C)
**Repos do despacho:**
- `C:\MarlonScripts\2-Gestor` (origin master) — `scripts\certificacao_eficiencia.py` (novo), `scripts\testes\test_certificacao_eficiencia.py` (novo), `DOCS\00-INDICE.md`
- `C:\MarlonScripts\2.1 - Industries Flow` (SEM remoto) — `DOCS\CERTIFICACAO-EFICIENCIA.md` (novo), `DOCS\RELATORIO-EFICIENCIA-2026-12-24.md` (novo, gerado pelo script), `RESUMO-1-PAGINA.md`
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE` nos commits; **todo commit desta ordem leva, em linha própria, o trailer `Ordem: IF-20261224-004`**.
**Push:** não faça push; o gestor faz o push do `2-Gestor` antes de fechar.

## Contexto já verificado (não re-investigue)

- **Fase C do plano** (`2.1 - Industries Flow\espelho-muse\pacote-continuidade-megaman-2026-12-23\pacote-continuidade-megaman\05-industries-flow\plano-fluxo-eficiente-2026-12-23.md`, seção Fase C): C1 "Uma semana de medição (B1) com metas: tempo morto < 5 min entre ordens, 0 ordem parada sem aviso > 15 min, custo médio por ordem dentro do teto, painel nunca > 30 min velho em horário de fluxo." C2 "Certificação final com evidência: docs sem contradição, fiscal sem_achado nas ordens da semana, relatório de eficiência no diário."
- **A semana não pode ser retroagida**: o fluxo só existe desde 2026-12-21 (log com 312 eventos; 44 ordens registradas, 38 concluídas). Esta ordem instrumenta e abre a semana de 7 dias; a certificação final é calculada automaticamente no primeiro ciclo após o fim da janela.
- **Estado agora (2026-12-24T05:31Z):** `python scripts\despachante.py status --projeto IF` → `pausa: false`, `em_execucao: []`; `IF-20261224-004` pendente (seq 286, `fila: aprovada`, sem gate). Nada rodando.
- **JSONL do Fiscal** (`C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`, append-only, só leitura): eventos `ordem` (`projeto`, `fila`, `descricao`, `ts`, `seq`), `despacho` (`repos: [{"caminho": "...", "base": "..."}]`, `ts`), `brief`, `relato`, `fechamento` (`ts`), `veredito` (`escopo`, `gravidade` = `sem_achado|leve|grave`, `pausa`, `seq`, `ts`), `modelos`, `fila_livre`, `retomada`, `excecao`. Ordem por `seq`; `ts` em UTC (`...Z`).
- **Medidor B1** (`2.3 - Fiscal\scripts\medidor_eficiencia.py`; `fiscal.py resumo-eficiencia --json`): tempo morto entre ordens = por projeto, ordens com despacho ordenadas por `ts_despacho`; para cada par consecutivo (anterior, próxima) em que a anterior tem fechamento: gap = `proxima.ts_despacho − anterior.ts_fechamento`. Esta ordem reimplementa a mesma régua lendo o JSONL direto; **não importe nem chame script do Fiscal**.
- **stats.jsonl** (`C:\MarlonScripts\5-Painel-Hermes\dados\stats.jsonl`, leitura): uma linha por coleta (~15 min); campos `coletado_em` (ISO `-03:00`), `cota_oficial.status`, `cota_oficial.monthly.percent` (número 0–100), `cota_oficial.monthly.resets_at` (ISO UTC). Última amostra vista: `2026-12-24T02:13:12-03:00`, `monthly.percent: 14`, `resets_at: 2027-01-13T00:45:05Z`.
- **Log do sync do painel** (`C:\MarlonScripts\Site TechFinder Servicos\logs\sincronizar-if.log`, leitura; rotaciona para `.1`): linha = `<ISO UTC> <nivel> <resumo>`, ex.: `2026-12-24T05:17:36Z ok bytes=21495 fila=11 exec=0 domingo=0 eficiencia=1`. Só `nivel == ok` conta como envio bem-sucedido (tarefa `IndustriesFlow-SyncEstadoPainel`, 5 min).
- **OpenCode DB** (`C:\Users\Marlon\.local\share\opencode\opencode.db`, SQLite ~577 MB, leitura com URI `file:...?mode=ro`, timeout curto): tabela `session_v2` com `id, directory, time_created, time_updated` (epoch em **milissegundos**); ex.: `('ses_d59950d84ffepK2iJvoBHZYmJV','C:/MarlonScripts/2-Gestor',1798088356489,1798088901606)`. `time_updated` = atividade do executor naquele diretório.
- **Tarefas agendadas existentes** (`Get-ScheduledTask`, sem admin): `IndustriesFlow-AutoRecuperacao` e `IndustriesFlow-SyncEstadoPainel` — padrão `Register-ScheduledTask` + `pythonw.exe`, `WorkingDirectory`, `LogonType InteractiveToken`, repetição 5 min, `LastTaskResult 0`. **A tarefa nova desta ordem (`IndustriesFlow-CertificacaoEficiencia`) é criada pelo gestor**, não pelo OpenCode.
- **Python**: `python` no PATH = `C:\Users\Marlon\AppData\Local\Programs\Python\Python311\python.exe` (3.11.9); `pythonw.exe` ao lado. `2-Gestor` tem remoto (`origin` master em dia); `2.1` e `2.3` são SEM remoto. `2-Gestor\.gitignore` ignora `logs/`, `*.log`, `.env`, `__pycache__/`.
- **Docs-alvo existem**: `2.1 - Industries Flow\README.md`, `MAPA.md`, `REGRAS.md`, `RESUMO-1-PAGINA.md`; `2-Gestor\AGENTS.md`, `DOCS\07-GESTORES.md`, `DOCS\08-GERENTE\REGRAS.md`; `2.3 - Fiscal\DOCS\REGRAS.md`, `DOCS\CHECAGENS-F1-F14.md`, `DOCS\FASE-0.md`. `REGRAS.md` tem as regras 18–24 e `RESUMO-1-PAGINA.md` cita `Fase B1`…`Fase B5`.
- **Modelo de script da casa**: `2-Gestor\scripts\auto_recuperacao.py` e `scripts\testes\test_auto_recuperacao.py` (subprocesso real, fixtures em `tempfile`, flags com defaults de caminho, `--now`, stdlib, sem IA, roda com `pythonw`). `logs\` é ignorado pelo git.

## Escopo único

### 1. `2-Gestor\scripts\certificacao_eficiencia.py` (novo) — instrumento da semana e certificação

Python 3.11 **stdlib**, sem IA e sem rede; **somente leitura** do JSONL do Fiscal, do `stats.jsonl`, do log do sync e do `opencode.db` (URI `mode=ro`; nunca altera); não pausa, não despacha, não audita. Roda também com `pythonw.exe` (se `sys.stdout`/`sys.stderr` forem `None`, não quebre: prints tolerantes / `os.devnull`).

**CLI:**

```
python scripts\certificacao_eficiencia.py abrir-semana [--now ISO] [--dias N]
python scripts\certificacao_eficiencia.py amostrar    [--now ISO] [--json]
python scripts\certificacao_eficiencia.py relatorio   [--now ISO] [--json] [--saida PATH] [--desde ISO --ate ISO]
python scripts\certificacao_eficiencia.py status      [--now ISO] [--json]
```

**Flags comuns (defaults):** `--log-fiscal` (`C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`), `--stats` (`C:\MarlonScripts\5-Painel-Hermes\dados\stats.jsonl`), `--sync-log` (`C:\MarlonScripts\Site TechFinder Servicos\logs\sincronizar-if.log`), `--opencode-db` (`C:\Users\Marlon\.local\share\opencode\opencode.db`), `--estado-dir` (`C:\MarlonScripts\2-Gestor\logs\certificacao-eficiencia`), `--docs-dir` (`C:\MarlonScripts`).

**Constantes:** `META_MORTO_S = 300`; `META_INATIVIDADE_S = 900`; `META_PAINEL_S = 1800`; `PASSO_AMOSTRA_S = 300`; `COBERTURA_MIN_PCT = 80`; `TETO_MENSAL_PCT = 90`. **Horário local = UTC-3 fixo** (America/Sao_Paulo sem DST desde 2019; não dependa de tzdata). **Horário de fluxo** = todo instante cujo dia local (UTC-3) **não é domingo** (madrugada liberada; domingo nada roda).

**Estado (em `--estado-dir`; `logs/` é gitignored):** `semana.json` = `{"schema":1,"inicio":ISO,"fim":ISO,"dias":N,"aberta_em":ISO,"finalizado_em":null|ISO}`; `amostras.jsonl` (append-only, 1 JSON compacto por linha); `avisos\aviso-<order_id>-<AAAAMMDDTHHMMSSZ>.md`; `avisos.jsonl` (1 linha por aviso: `{"ts","order_id","projeto","inativo_s","arquivo"}`); `relatorio-final-<AAAAMMDD>.md` e `.json` (AAAAMMDD = data UTC de `fim`).

**Comportamento:**

- **`abrir-semana`**: `inicio = now` (default agora UTC), `fim = inicio + dias*86400s` (`--dias` default 7, inteiro ≥ 1); cria `--estado-dir` e grava `semana.json`. **Idempotente**: se já existe `semana.json` válido, não regrava nada — imprime o estado e exit 0. `--json` imprime o objeto da semana.
- **`amostrar`** (é o comando da tarefa agendada, a cada 5 min):
  - sem `semana.json` legível → exit 0, nada gravado, `--json` `{"amostrado": false, "motivo": "sem semana aberta"}`;
  - `finalizado_em` não nulo → exit 0 no-op (`"motivo": "semana finalizada"`);
  - `now < inicio` → exit 0 no-op;
  - **`now >= fim` e ainda não finalizada → finaliza**: calcula o relatório final da janela `[inicio, fim]` (mesmas regras de `relatorio`), grava `relatorio-final-<AAAAMMDD>.md` e `.json`, atualiza `semana.json` com `"finalizado_em": now`, imprime o caminho; exit 0. Nas chamadas seguintes: no-op `semana finalizada`;
  - senão (`inicio <= now < fim`) → coleta **1 amostra** e faz append em `amostras.jsonl`:
    - `ts` (ISO UTC); `painel`: `ok_ts` (último `ok` do sync log com ts ≤ now; senão null), `idade_s` (round(now − ok_ts); null sem ok), `em_fluxo` (bool pelo dia local UTC-3), `velho` (bool `idade_s > 1800` **se** `em_fluxo` e `idade_s != null`; senão null);
    - `cota`: última linha válida do stats com `coletado_em <= now` (status `disponivel`, `monthly.percent` numérico): `percent`, `coletado_em`, `resets_at` (nulls se não houver);
    - `ordens`: ordens **em execução** no instante `now` (têm `despacho` com ts ≤ now e não têm `fechamento` com ts ≤ now). Por ordem: `order_id`, `projeto`, `ts_despacho`, `ultima_atividade_ts`, `inativo_s`, `parada`, `aviso`, `aviso_arquivo`.
      - `ultima_atividade_ts` = máximo entre (a) maior `ts` de evento da ordem no JSONL com ts ≤ now; (b) maior `time_updated` (ms → ISO UTC) das sessões do `opencode.db` cujo `directory` casa (casefold, `\`→`/`, sem barra final) com algum `caminho` do `repos` do `despacho` da ordem e `time_created >= ts_despacho` em ms. Sem nenhuma → null. `inativo_s = round(now − ultima_atividade_ts)` (null se sem atividade). `parada = inativo_s > 900` (null se inativo_s null).
      - **aviso = o alarme desta meta**: se `parada` é true e ainda não há aviso para a ordem, grava `avisos\aviso-<order_id>-<AAAAMMDDTHHMMSSZ>.md` (1 página para o MegaMan: título, order_id, projeto, ts_despacho, ultima_atividade_ts, inativo_s, evidência e pedido de decisão) e uma linha em `avisos.jsonl`; na amostra `aviso=true` e `aviso_arquivo=<caminho>`. Se já existe aviso da ordem, `aviso=true` (sem novo arquivo). Se não parada: `aviso=false`, `aviso_arquivo=null`.
  - `--json` imprime a amostra (ou o resultado); sem `--json`, 1 linha curta. Exit 0 nos caminhos normais; 1 só erro inesperado (mensagem curta, sem traceback). **Tolerante**: stats/sync/db ausentes ou linha inválida → campo null, sem crash; `semana.json`/`amostras.jsonl` corrompidos → trata como vazio/ignora a linha.
- **`relatorio`**:
  - Sem `--desde/--ate`: usa `semana.json` (sem ele → mensagem `sem semana aberta` e **exit 2**). Janela `[inicio, min(now, fim)]`; `estado = "final"` se `now >= fim` (ou `finalizado_em` presente), senão `"em_curso"`.
  - Com `--desde` e `--ate` (os dois juntos; um só = erro exit 2): janela avulsa `[desde, ate]`, `estado = "avulsa"`, não exige semana.
  - Sem efeitos colaterais (não grava estado). Saída: markdown por padrão; `--json` imprime o JSON; `--saida PATH` grava a saída escolhida em `PATH` (cria a pasta).
  - **Metas** (cada uma com `ok` true/false/null; null = sem dados, com `motivo`; nunca inventar 0):
    1. **`tempo_morto`** — régua B1 sobre o JSONL: por projeto, ordens com `despacho` ordenadas por `ts_despacho` (empate: ts_registro, order_id); pares consecutivos (anterior, próxima) com fechamento da anterior e `proxima.ts_despacho` **dentro da janela**. `gap_s = round(proxima.ts_despacho − anterior.ts_fechamento)`. `elegivel = proxima.ts_registro <= anterior.ts_fechamento` (próxima já registrada quando a anterior fechou). `atravessa_domingo` = existe domingo local (UTC-3) entre a data local de `anterior.ts_fechamento` e a de `proxima.ts_despacho` (inclusive). Classificação: `medido` = elegível e não atravessa domingo; `excluido_domingo`; `espera_nova_ordem` (não elegível). **Meta: todo par `medido` com `gap_s < 300`** (`ok=false` se algum ≥ 300; `ok=null` se nenhum par medido). Reportar `n`, `violacoes` (≥300), `mediana_s`, `media_s`, `max_s`, `pares` (cada: anterior, proxima, fechamento_anterior, despacho_proxima, gap_s, viola) e as listas `excluidos_domingo` / `espera_nova_ordem` (informativas).
    2. **`ordem_parada`** — das amostras com `ts` na janela: ordens (por `order_id`) com alguma amostra `parada=true`; `violacoes_sem_aviso` = nº de amostras com `parada=true` e `aviso=false`; **meta: `violacoes_sem_aviso == 0`** com cobertura de amostras ≥ 80% (ver abaixo). Reportar `ordens_paradas`: por ordem `{order_id, projeto, max_inativo_s, amostras_paradas, avisos_emitidos}`; se não há amostras → `ok=null` (`motivo`); cobertura < 80% → `ok=null` (`motivo: cobertura de amostras < 80%`).
    3. **`custo`** — do `stats.jsonl` (não das amostras): linhas válidas (`coletado_em` parseável, `cota_oficial.status=disponivel`, `monthly.percent` numérico, `resets_at` parseável) com `coletado_em` na janela. Com primeira e última: `pp_inicio`, `pp_fim`, `consumo_pp = pp_fim − pp_inicio`; se `resets_at` mudou no meio → `ok=null` (`motivo`). `dias_janela = (ate − inicio)/86400`; `dias_restantes_inicio = max(1, ceil((resets_at − inicio)/86400))`; `media_permitida_pp_dia = (90 − pp_inicio)/dias_restantes_inicio`; `orcamento_pp = dias_janela * media_permitida_pp_dia`; `ordens_concluidas` = ordens com `fechamento` na janela; `custo_medio_pp_por_ordem = consumo_pp / ordens_concluidas` (null se 0) e `teto_medio_pp_por_ordem = orcamento_pp / ordens_concluidas` (null se 0). **Meta: `consumo_pp <= orcamento_pp`**. Sem amostras válidas → `ok=null`.
    4. **`painel`** — das amostras com `ts` na janela e `em_fluxo=true`: `violacoes` = nº com `painel.velho=true`; `idade_max_s` = máximo de `painel.idade_s` (não nulo); `amostras_em_fluxo`. **Meta: `violacoes == 0`** com cobertura ≥ 80% (senão `ok=null`; sem amostra em fluxo → `ok=null`).
    - **Cobertura** (para as metas 2 e 4): na janela medida `[inicio, medido_ate]`, `esperado = int((medido_ate − inicio).total_seconds() // 300) + 1`, `cobertura_pct = round(100 * n_amostras_na_janela / esperado)`, `cobertura_ok = cobertura_pct >= 80`. Amostras fora da janela não contam.
  - **C2** (bloco `c2`):
    - `fiscal_sem_achado`: ordens com `fechamento` na janela; para cada, o **último** `veredito` com `escopo == order_id` (maior seq): contar `sem_achado`, `leve`, `grave`, `sem_veredito`; `ok = (total > 0 e leve == 0 e grave == 0 e sem_veredito == 0)`; listar detalhes (order_id, gravidade, seq).
    - `docs_sem_contradicao` — 4 checagens objetivas (base `--docs-dir`), cada `{id, ok, evidencia}`: (a) `regras_18_24`: `2.1 - Industries Flow\REGRAS.md` casa `(?m)^(18|19|20|21|22|23|24)\.\s` para cada número; (b) `resumo_fases`: `2.1 - Industries Flow\RESUMO-1-PAGINA.md` contém (casefold) `Fase B1`, `Fase B2`, `Fase B3`, `Fase B4` e `Fase B5`; (c) `agente_trailer`: `2-Gestor\AGENTS.md` contém `Ordem: <order_id>` e (casefold) `relato curto fixo v1`; (d) `docs_existem`: existem os 11 caminhos `2.1 - Industries Flow\{README.md, MAPA.md, REGRAS.md, RESUMO-1-PAGINA.md, DOCS\CERTIFICACAO-EFICIENCIA.md}`, `2-Gestor\{AGENTS.md, DOCS\07-GESTORES.md, DOCS\08-GERENTE\REGRAS.md}`, `2.3 - Fiscal\DOCS\{REGRAS.md, CHECAGENS-F1-F14.md, FASE-0.md}`. `ok = todas`.
    - `relatorio_no_diario`: `ok: null`, `nota`: "publicacao no diario e do lado MegaMan/Muse; usar o bloco pronto deste relatorio".
  - **`veredito`**: `final` → `APROVADO` se as 4 metas `ok==true` e `fiscal_sem_achado.ok` e `docs_sem_contradicao.ok`; `REPROVADO` se qualquer um for `false`; `INCONCLUSIVO` se nenhum false e algum null. Em `em_curso`/`avulsa` → `PARCIAL`.
  - **Markdown**: título `# Relatório de eficiência — <estado> — <inicio> → <ate>`; seções com as 4 metas (resultado OK/FALHOU/SEM DADOS, números e evidência), `## Certificação (C2)`, `## Bloco para o diário` (parágrafo curto com veredito e números, pronto para colar em `diario-industries-flow`), `## Não medido`. JSON com o esquema acima (chaves `schema`, `gerado_em`, `janela{inicio,fim,medido_ate,estado,dias}`, `amostras{n,esperado,cobertura_pct,primeira_ts,ultima_ts,cobertura_ok}`, `metas{tempo_morto,ordem_parada,custo,painel}`, `c2{fiscal_sem_achado,docs_sem_contradicao,relatorio_no_diario}`, `veredito`, `nao_medido[]`).
- **`status`**: semana (`inicio`, `fim`, `finalizado_em`), nº de amostras e última `ts`, último veredito se houver `relatorio-final-*.json`; `--json` devolve objeto; exit 0.

### 2. `2-Gestor\scripts\testes\test_certificacao_eficiencia.py` (novo)

`unittest`, subprocesso no script real, tudo em `tempfile` (nunca tocar estado/logs/stats/db reais), com as flags apontando para fixtures; criar `opencode.db` de fixture com `sqlite3` (tabela `session_v2` mínima: `id, directory, time_created, time_updated`). Casos mínimos (N ≥ 12):

1. `abrir-semana --now` grava `semana.json` (fim = +7d); 2ª chamada não altera.
2. `amostrar` sem semana → exit 0, nada gravado.
3. `amostrar` na janela → 1 linha em `amostras.jsonl` com `painel.ok_ts`/`idade_s`, `cota.percent`, `ordens`.
4. `tempo_morto`: par elegível 120 s → OK; par elegível 420 s → FALHOU; próxima registrada depois do fechamento → `espera_nova_ordem` (não conta); par que atravessa domingo local → `excluido_domingo` (não conta); sem pares → `ok=null`.
5. `ordem_parada`: ordem aberta com última atividade há 20 min → amostra `parada=true`, `aviso=true`, arquivo em `avisos\` e linha em `avisos.jsonl`; 2ª amostra não duplica aviso; sessão no `opencode.db` com `time_updated` há 2 min → `parada=false`.
6. cobertura < 80% → metas 2 e 4 saem `ok=null` com motivo.
7. `custo`: `consumo_pp`/`orcamento_pp`/`custo_medio_pp_por_ordem` corretos; caso dentro (ok=true) e fora (ok=false); sem cota → `ok=null`.
8. `painel`: amostra em fluxo com idade 2000 s → `velho=true`, violação, meta FALHOU; amostra de domingo (`em_fluxo=false`) com idade alta é ignorada; sem `ok` no log → `ok=null`.
9. finalização: janela vencida + `amostrar --now` ≥ fim → grava `relatorio-final-*.md/.json`, marca `finalizado_em`; 2ª chamada no-op; veredito coerente.
10. `relatorio --desde --ate` funciona sem semana (estado `avulsa`, veredito `PARCIAL`); sem semana e sem overrides → exit 2.
11. `semana.json`/linha de `amostras.jsonl` corrompidos → não derruba (trata como vazio/ignora).
12. `status --json` reflete semana/amostras; `--json` de `amostrar`/`relatorio` é JSON válido; `--saida` grava arquivo.

Rodar: `python scripts\testes\test_certificacao_eficiencia.py -v` → `Ran N tests ... OK`.

### 3. Docs e relatório de linha de base

- `2.1 - Industries Flow\DOCS\CERTIFICACAO-EFICIENCIA.md` (novo): contrato da Fase C — as 4 metas com estas definições exatas, fontes, CLI, arquivos de estado, a tarefa agendada `IndustriesFlow-CertificacaoEficiencia` (`Register-ScheduledTask`, `pythonw.exe "C:\MarlonScripts\2-Gestor\scripts\certificacao_eficiencia.py" amostrar --json`, repetição 5 min, `WorkingDirectory C:\MarlonScripts\2-Gestor`, criada pelo gestor), o ciclo (abrir → amostrar → finaliza sozinha no 1º ciclo após `fim` → `relatorio-final-<data>.md`), o bloco do diário, exit codes, e **limites honestos**: custo é pp da cota oficial (global, não por ordem; sem R$/créditos/tokens por ordem); "parada" usa só atividade observável (JSONL + sessões OpenCode nos repos do despacho) e amostragem de 5 min; painel medido pelo log local de envio (`ok`), não lê o servidor; `docs_sem_contradicao` é checagem de marcadores, não revisão editorial; domingo local fica fora; cobertura < 80% → meta `null`; o relatório não pausa, não despacha e não substitui o Fiscal; `relatorio_no_diario` fica a cargo do MegaMan/Muse.
- `2.1 - Industries Flow\RESUMO-1-PAGINA.md`: seção curta `## Certificação de eficiência (Fase C, IF-20261224-004)` com o script, as 4 metas, a tarefa e o ponteiro para o doc; atualizar a linha "Atualizado".
- `2-Gestor\DOCS\00-INDICE.md`: linha na rota rápida para `scripts\certificacao_eficiencia.py` e `CERTIFICACAO-EFICIENCIA.md`.
- `2.1 - Industries Flow\DOCS\RELATORIO-EFICIENCIA-2026-12-24.md` (novo): **gerado pelo próprio script** (não escrever à mão), depois dos docs prontos: `python scripts\certificacao_eficiencia.py relatorio --desde 2026-12-21T00:00:00Z --ate <AGORA UTC ISO> --saida "C:\MarlonScripts\2.1 - Industries Flow\DOCS\RELATORIO-EFICIENCIA-2026-12-24.md"` — é a **linha de base** dos ~3 dias de fluxo existentes (janela avulsa, veredito `PARCIAL`), não a certificação da semana.

## Proibido

- Tocar em `2.3 - Fiscal\*` (log, scripts, relatórios), `5-Painel-Hermes`, `Site TechFinder Servicos`, `2.1\espelho-muse\`, `fila-estado.json`, `.env` de qualquer perfil, `SOUL.md`/`AGENTS.md` de perfil.
- Editar `certificacao_eficiencia.py` depois de commitado sem necessidade; alterar `auto_recuperacao.py`, `cron-disparar.py`, `ponte_api_perfil.py`, `oc-brief.ps1` ou tarefas agendadas existentes; **criar** a tarefa agendada (é do gestor).
- Escrever no JSONL do Fiscal, no `stats.jsonl`, no log do sync ou no `opencode.db` (só leitura; sqlite com `mode=ro`).
- Rodar `abrir-semana`/`amostrar` no `--estado-dir` padrão (estado real): o executor só testa em `tempfile`; o gestor abre a semana depois da entrega.
- Rede externa, IA, `pip install`; `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push`, `push --force`; rodar `despachante.py`/Fiscal/registrar/despachar/brief/relato/fechar.
- Inventar número: campo sem fonte fica `null`/`—` e entra em `nao_medido`, nunca `0`.

## Critério de aceite (verificável)

1. `python scripts\testes\test_certificacao_eficiencia.py -v` → todos OK (N ≥ 12), saída crua no retorno.
2. Executor não criou nada em `2-Gestor\logs\certificacao-eficiencia\` (estado real intacto; conferir com `ls`).
3. `python scripts\certificacao_eficiencia.py relatorio --desde 2026-12-21T00:00:00Z --ate <AGORA> --json` → exit 0, JSON com as 4 metas + `c2` + `veredito`; `--saida` gerou `2.1\DOCS\RELATORIO-EFICIENCIA-2026-12-24.md` > 0 bytes, commitado.
4. `git log` dos 2 repos: commits `OPENCODE-WORKSPACE` com `Ordem: IF-20261224-004` em linha própria; `git status --short` limpo (fora ignorados/pré-existentes).
5. `grep` acha os ponteiros novos em `RESUMO-1-PAGINA.md`, `DOCS\00-INDICE.md` e o doc `CERTIFICACAO-EFICIENCIA.md`.

## Contrato de retorno

Responder no fim com, literalmente: `RESULTADO`, `status`, `arquivos_alterados` (por repo, com hashes), `comandos_executados`, `evidencia` (saídas cruas dos testes e comandos), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado` e a delegação. O relato oficial desta ordem (formato v1) é do gestor.

Ordem: IF-20261224-004
