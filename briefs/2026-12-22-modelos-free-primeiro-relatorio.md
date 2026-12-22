# Relato — Ordem IF-20261222-007 — Modelos free primeiro, fallback automático e teto pago absoluto

**Ordem:** `IF-20261222-007` · fila aprovada · origem DEV via MegaMan · projeto `IF-MODELOS` (o projeto `IF` está ocupado pela ordem bloqueada `IF-20261222-001`; regra do rio — não tocada) · aprovação NMarlon 2026-12-22 08:47–08:55 · posição 13 da fila aprovada.
**Despacho:** seq 88 — bases: `2.3 - Fiscal` `b20b70cfaa803188bbc4815bba4c4e5b4439690c`; `2-Gestor` `04c2d4a904087201a4738c5743a4aede0e6de977`. **Brief:** seq 89, sha256 `918a1f536479289b2500c7faa4fd511229a2a18d6ab5a8b0e6227908ac29e5c8` (inalterado).
**Executor:** OpenCode (`OPENCODE-WORKSPACE`), sessão `ses_d62413b9fffe5LQJ2qAQAAvhhO`, log `logs/oc-20261222-if-20261222-007-modelos-free.log` (385.907 B; exit **124** — o wrapper atingiu o timeout proporcional de 1691 s às 10:02:26, depois dos dois commits, antes da mensagem final do executor).
**Gerente (esta sessão):** registrou, despachou, escreveu e registrou o brief antes de qualquer commit, mediu na fonte (suíte completa, detector, resumo, fallback list, `oc-brief -Check`, cron), fecha e relata. **As sessões do Hermes cuidam dos gestores** — esta é a sessão do Gerente em exceção (ordem do próprio fluxo); nenhum gestor de projeto foi acionado.
**Veredito do Fiscal:** emitido no `fechar --order IF-20261222-007` e anexado em `briefs/2026-12-22-modelos-free-primeiro-veredito-fiscal.md`.

## RESULTADO

**CONCLUÍDO** — o plano aprovado (fases 1–4 + fase 5 em `2-Gestor`) está implementado e medido: (1) **detector** `2.3 - Fiscal\scripts\vigia_modelos.py` lê `models.dev/api.json`, classifica free vigentes (custo 0, `tool_call`, texto, não deprecated, ctx ≥ 200k) em tier1 `opencode-go` / tier2 `opencode` DeepSeek free / reserva, faz probe (HTTP 200 + tool_calls, com `x-opencode-session`), grava `estado\modelos-vigentes.json` com hash e só grava evento `modelos` no JSONL quando a lista muda (`validar_cadeia` OK); hoje tier1 saudável = só `subq-savant-1.4-free` (probe ok; `beam-contributor` e `iceman-contributor-free` ficam fora com motivo: o setting do console OpenCode "Allow paid endpoints that train on request data" ainda está desligado); `--aplicar` atualiza os 12 `config.yaml` (default + 11 perfis) e o `opencode.jsonc` com backup; aviso aos gestores em `estado\modelos-aviso.md`; launcher + cron diário 06:10 no perfil default (`no_agent`, zero token). (2) **OpenCode**: `oc-brief.ps1` escolhe a cadeia do detector, passa `--model` explícito e tenta o próximo em erro/exit≠0 registrando cada tentativa e a linha `resumo`; `-Check` mostra a cadeia; `opencode.jsonc` com `enabled_providers: ["opencode","opencode-go"]` e `model`/`small_model` = `opencode-go/subq-savant-1.4-free`; auditoria: nenhum agente/subagente com modelo fixo caro. (3) **Hermes**: os 12 configs com `model.provider: opencode-go`, `model.default`/`main_model: subq-savant-1.4-free`, `fallback_providers: [opencode-go/deepseek-v4.1-flash]` (nada além; `deepseek/deepseek-flash` removido), `auxiliary.compression/vision/title_generation` com `provider/model/fallback_chain` na cadeia e `delegation` na cadeia com `fallback_providers`; verificado pelo loader real em 3 perfis + teste vivo `OK` no free + `delegate_task` OK. (4) **Fiscal**: nova checagem **MODELO** (leve, em `LEVE_CODES`; reincidência escala; não pausa de primeira) — aponta pago ≠ `opencode-go/deepseek-v4.1-flash` e pago Flash havendo free saudável sem tentativa de free; grava evento `modelos` por ordem (modelo pedido, respostas com tier/tokens/custo, tentativas, modelo usado); `fiscal.py resumo-modelos` imprime a linha `modelos: free=36% deepseek_free=0% pago_flash=64% outros_pagos=0% | teto_go: mensal=11% projecao=77% gatilho=nao`. (5) **Docs** em `2-Gestor`: `DOCS/07-GESTORES.md` (seção "Modelos — Fluxo de Modelos Gratis Primeiro"), `DOCS/08-GERENTE/PARA-GESTORES.md` (M-031) e `DOCS/08-GERENTE/REGRAS.md` (§17). **Pendência declarada:** a central `2.1 - Industries Flow` **não foi tocada** (suja com edições parciais sem commit da `IF-20261222-001`; qualquer commit lá cairia no intervalo `base..HEAD` dela) — a fase 5 central fica para quando a `IF-20261222-001` fechar. **Obs. medida:** não existe gerador local do "relatório 21:30" (procurado em 2.3/2-Gestor/5-Painel) — a linha de resumo ficou exposta em `fiscal.py resumo-modelos` e no relatório do veredito para o relatório do MegaMan consumir.

## status

🟢 **CONCLUÍDO** no escopo das fases 1–4 e da fase 5 em `2-Gestor`; ⚪ a única pendência é a atualização da central `2.1` (bloqueada pela sujeira da `IF-20261222-001`). Executor morto por timeout do wrapper depois dos commits; a entrega foi medida na fonte pelo Gerente (suíte 38/38 OK).

## arquivos_alterados

**Repo `C:\MarlonScripts\2.3 - Fiscal` — commit `b696d03` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261222-007`; 6 arquivos, +2601/−3):**
- `scripts/vigia_modelos.py` (+959) — detector/probe/aplicador (novo).
- `scripts/fiscal.py` (+503/−3) — checagem `MODELO` (leve, `LEVE_CODES`), coleta em `opencode.db`/`state.db`, evento `modelos`, `resumo-modelos`, seção "Uso de modelos" no relatório.
- `scripts/test_fiscal.py` (+377) — 11 testes novos (detector, aplicador, MODELO, resumo).
- `estado/modelos-vigentes.json` (100 linhas; `criado_em` 2026-12-22T12:42:52Z, `atualizado_em` 12:55:39Z, `hash` `9369d22c…`).
- `estado/modelos-aplicados.json` (653) e `estado/modelos-aviso.md` (12).

**Repo `C:\MarlonScripts\2-Gestor` — commits com trailer `Ordem: IF-20261222-007`:**
- `0fe1933` — `GERENTE` — brief `briefs/2026-12-22-modelos-free-primeiro-fallback.md` (28.220 B; sha256 `918a1f53…`; registrado seq 89 antes de qualquer commit; não editado).
- `042ea72` — `OPENCODE-WORKSPACE` — 4 arquivos, +235/−99: `scripts/oc-brief.ps1` (cadeia de modelos, `-Model`, tentativas, `resumo`, `-Check` com cadeia), `DOCS/07-GESTORES.md` (+19), `DOCS/08-GERENTE/PARA-GESTORES.md` (+13, M-031), `DOCS/08-GERENTE/REGRAS.md` (+6, §17).
- Commit deste relato — `GERENTE` — `briefs/2026-12-22-modelos-free-primeiro-relatorio.md` (+ adendo do veredito em commit separado).

**Fora de repo git (config/estado):**
- 12 `config.yaml` do Hermes (default `C:\Users\Marlon\AppData\Local\hermes\config.yaml` + 11 perfis com bloco `model`: ctm-p06, filefuse, jessica-p03, macrohard-p16, manager-developer-hermes, matematico, painel-p05, pdf-tts, plusplus-p17, researcher, techfinder-p04), com backup `config.yaml.bak-20261222-124354` na mesma pasta; perfil `fiscal` (sem `model`) não tocado.
- `C:\Users\Marlon\.config\opencode\opencode.jsonc` (backup `.bak-20261222-124354`): `model` e `small_model` = `opencode-go/subq-savant-1.4-free`; `enabled_providers: ["opencode","opencode-go"]`.
- Launcher `C:\Users\Marlon\AppData\Local\hermes\scripts\vigia_modelos_free.py` (602 B) + cron job `529968741b95` no perfil default: `10 6 * * *`, `--no-agent`, script `vigia_modelos_free.py`, deliver `local`, ativo (próximo 2026-12-23 06:10).
- Log do executor: `2-Gestor\logs\oc-20261222-if-20261222-007-modelos-free.log` (385.907 B; `.exit` = 124).

**Não tocados:** `2.1 - Industries Flow` (dirty da `IF-20261222-001`), `IF-20261222-001` (não retomada), `.env`/segredos, SOUL/AGENTS, projetos P-XX.

## comandos_executados

**Gerente (esta sessão):**
- `cd "C:\MarlonScripts\2.3 - Fiscal" && python scripts/despachante.py registrar-ordem --projeto "IF-MODELOS" --origem "DEV via MegaMan" --decisao "2026-12-22 08:47-08:55 (...)" --descricao "..." --ator megaman` → `IF-20261222-007` (seq 87).
- `python scripts/despachante.py despachar --order IF-20261222-007 --repo "C:\MarlonScripts\2.3 - Fiscal" --repo "C:\MarlonScripts\2-Gestor" --gestor "GERENTE" --ator megaman` (seq 88).
- `python scripts/despachante.py brief --order IF-20261222-007 --arquivo "C:\MarlonScripts\2-Gestor\briefs\2026-12-22-modelos-free-primeiro-fallback.md" --ator megaman` (seq 89).
- `bash scripts/commit-agent.sh GERENTE -m "GERENTE: brief da ordem IF-20261222-007 ..." -m "Ordem: IF-20261222-007" -- "briefs/2026-12-22-modelos-free-primeiro-fallback.md"` → `0fe1933`; push `04c2d4a..0fe1933` (`origin/master` 0/0).
- `powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/oc-brief.ps1 -Dir "C:/MarlonScripts/2.3 - Fiscal" -Brief "...\2026-12-22-modelos-free-primeiro-fallback.md" -Check` → `check ok timeout=1691 chars=27818` (antes da mudança; depois: `... cadeia=opencode-go/subq-savant-1.4-free,opencode/deepseek-v4.1-flash-free,opencode-go/deepseek-v4.1-flash`).
- `powershell.exe ... -File scripts/oc-brief.ps1 -Dir "C:/MarlonScripts/2.3 - Fiscal" -Brief "..." -LogPath "C:/MarlonScripts/2-Gestor/logs/oc-20261222-if-20261222-007-modelos-free.log" -Detach` → pid 7744; exit 124 no `.exit` às 10:02:26 (timeout 1691 s).
- Verificação independente: `python scripts/test_fiscal.py` → `Ran 38 tests in 146.316s — OK` (exit 0); `python scripts/vigia_modelos.py --verificar` → `tier1_ok=1 ... mudou=nao evento=nao validar_cadeia=ok`; `python scripts/fiscal.py resumo-modelos`; `python "C:/Users/Marlon/AppData/Local/hermes/scripts/vigia_modelos_free.py"` → `aplicar: dry_run=false perfis=12 alterados=0` exit 0; `hermes -p manager-developer-hermes fallback list`; `hermes cron list`; `git log/show/status`, `git diff`.
- Commits/push do relato e do adendo (ver abaixo); `python scripts/despachante.py relato --order IF-20261222-007 --arquivo "..." --delegacao opencode --ator megaman`; `python scripts/despachante.py fechar --order IF-20261222-007`.

**OpenCode (delegado; log `logs/oc-20261222-if-20261222-007-modelos-free.log`, exit 124):**
- Criou `scripts/vigia_modelos.py`; rodou `--verificar`/`--probe` (probe real no endpoint do Go com `x-opencode-session`; `subq-savant-1.4-free` ok; beam/iceman 400 "trains on request data"); rodou `--aplicar` nos 12 configs + `opencode.jsonc`; verificou `hermes -p <perfil> fallback list` em 3 perfis; teste vivo `hermes -p manager-developer-hermes chat -q "Responda apenas: OK" -Q` (respondeu `OK` em `subq-savant-1.4-free`, custo 0); teste curto de `delegate_task` (funcionou); reescreveu `scripts/oc-brief.ps1` (cadeia/`-Model`/tentativas/`resumo`/`-Check`); teste real do wrapper com `opencode-go/modelo-inexistente-007` → tentativa 2 `opencode-go/subq-savant-1.4-free` exit 0 (linhas `[oc-brief] resumo ... tentativas=2 exit=0`); implementou checagem `MODELO` + `resumo-modelos` em `fiscal.py` e 11 testes em `test_fiscal.py`; atualizou docs em `2-Gestor`; criou launcher + cron; commitou `b696d03` (2.3) e `042ea72` (2-Gestor) com trailer.

## evidencia

- **Detector (estado atual):** `estado/modelos-vigentes.json` — `cadeia_opencode = [opencode-go/subq-savant-1.4-free, opencode/deepseek-v4.1-flash-free, opencode-go/deepseek-v4.1-flash]`; `cadeia_hermes = [opencode-go/subq-savant-1.4-free, opencode-go/deepseek-v4.1-flash]`; tier1: `subq-savant-1.4-free` probe `ok` (4M ctx, modalidades text/image/pdf), `beam-contributor` e `iceman-contributor-free` probe `falha` (HTTP 400, "Every provider serving this model trains on request data. Turn on \"Allow paid endpoints that train on request data\"...").
- **Idempotência:** `python scripts/vigia_modelos.py --verificar` → `vigia_modelos: ok tier1_ok=1 ... mudou=nao evento=nao validar_cadeia=ok` (exit 0); rodar 2× não grava evento.
- **Hermes:** `hermes -p manager-developer-hermes fallback list` → `Primary: subq-savant-1.4-free (via opencode-go)`; `Fallback chain (1 entry): 1. deepseek-v4.1-flash (via opencode-go)`. Config do perfil: `model.default`/`main_model: subq-savant-1.4-free`; `auxiliary.vision/compression/title_generation` com `provider: opencode-go`, `model: subq-savant-1.4-free`, `fallback_chain: [opencode-go/deepseek-v4.1-flash]`; `delegation` com `model: subq-savant-1.4-free`, `fallback_providers: [deepseek-v4.1-flash]`. Teste vivo (log): "The chat answered `OK` ... Live test on `subq-savant-1.4-free` (cost 0)" e "Delegation works".
- **OpenCode:** `opencode.jsonc` = `{"$schema":..., "model":"opencode-go/subq-savant-1.4-free","small_model":"opencode-go/subq-savant-1.4-free","enabled_providers":["opencode","opencode-go"]}`. `oc-brief.ps1 -Check` → `[oc-brief] check ok timeout=1691 chars=27818 cadeia=opencode-go/subq-savant-1.4-free,opencode/deepseek-v4.1-flash-free,opencode-go/deepseek-v4.1-flash`. Teste de cadeia no log (linhas 5394–5403): `modelo=opencode-go/modelo-inexistente-007 exit=1` → `modelo=opencode-go/subq-savant-1.4-free tentativa=2` → `modelo_usado=opencode-go/subq-savant-1.4-free exit=0` → `resumo cadeia=... tentativas=2 exit=0`.
- **Fiscal:** `python scripts/fiscal.py resumo-modelos` → `modelos: free=36% deepseek_free=0% pago_flash=64% outros_pagos=0% | teto_go: mensal=11% projecao=77% gatilho=nao` (exit 0). `LEVE_CODES` inclui `MODELO`; `grep MODELO scripts/fiscal.py` → linhas 34, 576, 584, 603, 1143, 1300.
- **Suíte:** `python scripts/test_fiscal.py` → `Ran 38 tests in 146.316s` / `OK` / `EXIT=0` (executada pelo Gerente às 10:12–10:15; 27 antigos + 11 novos; 5 testes `VigiaModelosTest` também OK isolados).
- **Cron:** `hermes cron list` → `529968741b95 [active] Vigia de Modelos Free (fiscal, sem IA) · 10 6 * * * · Next 2026-12-23T06:10:00-03:00 · Deliver local · Script vigia_modelos_free.py · Mode no-agent`. Launcher executado à mão: `vigia_modelos: ok tier1_ok=1 ...` + `aplicar: dry_run=false perfis=12 alterados=0`, exit 0.
- **Commits:** `b696d03` (2.3 Fiscal, OPENCODE-WORKSPACE, trailer `Ordem: IF-20261222-007`); `0fe1933` (GERENTE, brief) e `042ea72` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261222-007`); `git status --short` limpo nos dois (fora `log/industries-flow.jsonl` e untracked `cache/` pré-existentes).
- **Cadeia do JSONL:** `validar_cadeia=ok` (eventos seq 87 ordem, 88 despacho, 89 brief; sem evento `modelos` porque a lista não mudou desde a primeira gravação).

## nao_testado

- Execução real do `oc-brief.ps1` numa ordem completa de ponta a ponta com a cadeia nova (testado: `-Check`, teste real curto com modelo inválido → subq OK, e a suíte).
- `beam-contributor`/`iceman-contributor-free` continuam fora da cadeia até o NMarlon ligar no console OpenCode o setting "Allow paid endpoints that train on request data" (o probe diário reavalia).
- Visão com imagem em modelo free (`subq-savant-1.4-free` declara `image` nas modalidades; não houve teste real de visão).
- Gateway do Hermes não foi reiniciado (config nova vale para sessões novas; sessão antiga do gateway segue com a config carregada).
- O "relatório 21:30" não existe nesta máquina (procurado em 2.3/2-Gestor/5-Painel) — a linha de resumo só existe no comando/relatórios do fiscal.
- Central `2.1 - Industries Flow` não atualizada (dirty da `IF-20261222-001`).
- Custo do período após a mudança (a linha de hoje ainda é majoritariamente paga: free=36% no dia, porque a maior parte do dia foi antes do detector).

## riscos

- **Executor morto por timeout** (exit 124) depois dos commits e antes da mensagem final; a entrega foi medida na fonte pelo Gerente (suíte 38/38, estado, configs, cron, `-Check`) — não há relato do executor, só o transcript do log.
- **`subq-savant-1.4-free` é beta** (status `beta` no models.dev): pode sumir/mudar sem aviso; o detector diário reavalia e o fallback é `deepseek-v4.1-flash` (cadeia Hermes/OpenCode), com probe fora do ar → sai da cadeia.
- **Setting do console**: enquanto não for ligado, os Contributor (que treinam nos prompts) não entram; a aprovação do NMarlon é sobre o princípio, o console é ação dele.
- **Config em memória**: sessões Hermes abertas antes da mudança seguem com a config antiga até nova sessão/gateway restart (não reiniciado de propósito).
- **Cron no perfil default**: o ticker roda no gateway (PID 19520); com o app fechado, o job só roda no próximo tick com catch-up.
- **`IF-20261222-001` continua bloqueada**; não tocamos em `2.1` para não cair no intervalo `base..HEAD` dela.

## proximo_passo

1. **MegaMan/NMarlon:** (a) ligar no console OpenCode o setting "Allow paid endpoints that train on request data" (para `beam-contributor`/`iceman-contributor-free` passarem no probe diário — aprovação de princípio já dada em 08:54); (b) decidir a atualização da central `2.1` (`REGRAS.md`/`RESUMO-1-PAGINA.md`) quando a `IF-20261222-001` for fechada; (c) o relatório das 21:30, se existir do lado do MegaMan, pode consumir `python "C:\MarlonScripts\2.3 - Fiscal\scripts\fiscal.py" resumo-modelos`.
2. **Fiscal:** execução diária às 06:10 (cron default, `no_agent`) roda `vigia_modelos.py --aplicar`; mudança de lista grava evento `modelos` e atualiza os configs.
3. **Gerente:** nada pendente; push em dia.

## Onde está registrado

- Brief: `C:\MarlonScripts\2-Gestor\briefs\2026-12-22-modelos-free-primeiro-fallback.md` (sha256 `918a1f53…`).
- Relato: `C:\MarlonScripts\2-Gestor\briefs\2026-12-22-modelos-free-primeiro-relatorio.md` (este arquivo).
- Veredito do Fiscal: `C:\MarlonScripts\2-Gestor\briefs\2026-12-22-modelos-free-primeiro-veredito-fiscal.md`.
- Estado/detector: `C:\MarlonScripts\2.3 - Fiscal\estado\modelos-vigentes.json`, `modelos-aplicados.json`, `modelos-aviso.md`; scripts `vigia_modelos.py`, `fiscal.py` (commit `b696d03`).
- Docs dos gestores: `2-Gestor\DOCS\07-GESTORES.md` (seção "Modelos — Fluxo de Modelos Gratis Primeiro"); `2-Gestor\DOCS\08-GERENTE\PARA-GESTORES.md` (M-031); `2-Gestor\DOCS\08-GERENTE\REGRAS.md` (§17) — commit `042ea72`.
- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` — seq 87 ordem, 88 despacho, 89 brief; relato/fechamento/veredito nas seqs seguintes.

**Ordem: IF-20261222-007**
