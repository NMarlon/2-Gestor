# Brief IF-20261229-001 — Teto de ciclos Gestor↔OpenCode (3 idas e voltas) com chave única on/off

## Contexto já verificado (não re-investigue)

- Ordem `IF-20261229-001` (`[fila:teto-ciclos-gestor-opencode]`), aprovada pelo NMarlon em 2026-12-28 10:04 (literal: "Parece bom, Mas eu quero que deixe de forma simples. Já pra se eu quiser cancelar essa regra, eu consiga com um true ou falso, uma chave ou uma... Coisa simples, cancelar essa regra? Tem como?").
- Escopo (resumo derivado da fila): "Teto de ciclos Gestor<->OpenCode: quem conta e o script/motor; 3 idas e voltas sem teste passar = escala pro NMarlon, grava resumo, libera a vaga. SIMPLES e cancelável por ele com um true/false numa chave de config única, documentada onde ele acha fácil. Sem janela visível, commit+push sempre, prova do contador e da chave desligando."
- Um "ciclo" = uma ida e volta Gestor→OpenCode = uma execução do `C:\MarlonScripts\2-Gestor\scripts\oc-brief.ps1` (um `opencode run`) para uma ordem. O contador tem de ser determinístico (script), sem IA.
- Estado atual: `2-Gestor\scripts\oc-brief.ps1` existe (params `-Dir`, `-Brief`, `-LogPath`, `-TimeoutSec`, `-Detach`, `-Check`; resolve a cadeia de modelos e chama o `opencode run`); não tem contagem nenhuma. Não existe `2-Gestor\config\`. `2-Gestor\logs\` é gitignored (pasta de logs). `2-Gestor\scripts\testes\` tem testes unittest (ex.: `test_espelho_automatico.py`).
- Estado do fluxo: `despachante.py` tem o estado `aguardando_decisao` (evento de ledger que **libera a vaga**; comando `python scripts\despachante.py aguardando-decisao --order <id> --motivo "..." --ref "..." --ator gestor`, com `--log <arquivo>` opcional para cópia em teste). É por aí que "escala pro NMarlon, libera a vaga". O ledger vive em `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` (NUNCA editar à mão; em teste use cópia).
- Bases do despacho (seq 866): 2-Gestor `c94e99d`, 2.1 `10e339a`, 2.3 `409e5a7`. O OpenCode só escreve em `C:\MarlonScripts\2-Gestor` (mais a linha do ponteiro em 2.1 citada abaixo). Commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261229-001`; o push é do gestor.

## Escopo único

Entregar o teto de ciclos em `C:\MarlonScripts\2-Gestor`:

1. `config\teto-ciclos.json` — **a chave única**: `{"ativo": true}` (só isso). Trocar `true`→`false` desliga a regra na hora, sem restart. + `config\LEIA-teto-ciclos.txt` com 4–6 linhas dizendo isso ao NMarlon (abrir o JSON, trocar true/false e salvar; vale na hora; não precisa reiniciar nada).
2. `scripts\ciclos.py` (stdlib) com subcomandos:
   - `contar --order <IF-...> --brief <arquivo> [--log-oc <caminho do log do oc-brief>] [--limite N=3] [--config <json>] [--estado-dir <dir>] [--ledger <arquivo>] [--despachante <arquivo>]`:
     - lê a config (default: `C:\MarlonScripts\2-Gestor\config\teto-ciclos.json`). `ativo=false` → imprime `teto-ciclos DESLIGADO (ativo=false)` e **exit 0, sem contar nem gravar estado**.
     - `ativo=true` (ou chave ausente → default true): conta o ciclo (`ts`, brief, log-oc) no estado `logs\ciclos\estado.json` (por ordem) e acrescenta 1 linha ao `logs\ciclos\ciclos.jsonl`. Se o total ≤ limite → imprime `ciclos: N/3` exit 0.
     - total > limite (ou seja, a 4ª chamada) → **não roda nada e não conta como ciclo**: imprime e regista `teto de ciclos esgotado (3 idas e voltas sem teste passar)`, grava o **resumo** `logs\ciclos\resumo-<order>.md` (ordem, limite, as datas/briefs dos 3 ciclos, o motivo, o que o NMarlon decide: continuar/zerar contagem/encerrar), registra a escalação no ledger pelo despachante: `python <despachante> aguardando-decisao --order <order> --motivo "Teto de ciclos Gestor<->OpenCode: 3 idas e voltas sem teste passar (IF-20261229-001)" --ref "2-Gestor/logs/ciclos/resumo-<order>.md; DOCS/18-TETO-CICLOS-GESTOR-OPENCODE.md" --ator gestor` (+ `--log <ledger>` quando `--ledger` for passado) — se isso falhar, devolve o erro no log local mas **mantém o bloqueio (fail-closed: exit 3)**. Idempotente: se já estiver `escalado_em` para a ordem, não grava de novo o evento nem o resumo. → **exit 3**.
   - `status --order <IF-...>` — imprime em JSON `{order_id, ativo, limite, ciclos, restantes, escalado_em}` (sem rede).
   - `zerar --order <IF-...> [--motivo "..."]` — zera a contagem daquela ordem (para quando o DEV decidir e a ordem voltar); grava o evento no jsonl.
   - Caminhos configuráveis por flag (para teste) com defaults absolutos: estado-dir `C:\MarlonScripts\2-Gestor\logs\ciclos`, config `C:\MarlonScripts\2-Gestor\config\teto-ciclos.json`, despachante `C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py`.
3. `scripts\oc-brief.ps1` — **integração**: depois de validar os arquivos e ANTES de lançar o `opencode run`:
   - extrair a ordem do brief (regex `(?m)^\s*Ordem:\s*(IF-\d{8}-\d{3})\s*$`). Se não houver ordem no brief → imprimir aviso e seguir como hoje (não conta).
   - se houver: rodar `python <...>\scripts\ciclos.py contar --order <orden> --brief $Brief --log-oc $LogPath`; se `$LASTEXITCODE -eq 3` → gravar no log `[oc-brief] TETO DE CICLOS: escalado ao NMarlon, sem nova rodada` e `exit 3` (não chama o OpenCode).
   - no `-Check` (que não executa) NÃO contar: apenas mostrar `[oc-brief] ciclos: <N>/3 ativo=<true|false>` (via `ciclos.py status`).
   - manter tudo o que existe hoje (cadeia de modelos, timeout, Detach, log) sem regressão; nada de janela nova (o python é chamado como o script já chama outros; se usar `Start-Process`/subprocesso, sem console visível).
4. `scripts\testes\test_ciclos.py` — unittest stdlib, tudo em diretórios temporários (nunca tocar no ledger/estado/logs reais); cópia do ledger real para um tmp quando precisar do despachante de verdade. Cobrir: 1.2.3 → exit 0 com `ciclos: N/3`; 4ª → exit 3 + resumo existe + evento `aguardando_decisao` na cópia do ledger para a ordem; 4ª de novo (idempotente) → não duplica o evento; `ativo:false` → 6 chamadas exit 0 e arquivo de estado não cresce; `status`; `zerar` → volta a permitir; ordem A não afeta ordem B; chave ausente → default ligado. ~12–16 testes, < 30 s.
5. `DOCS\18-TETO-CICLOS-GESTOR-OPENCODE.md` — canônico: o que é, a chave única e onde fica (`C:\MarlonScripts\2-Gestor\config\teto-ciclos.json`: `"ativo": true/false` vale na hora), como conta/prazo, o que acontece no limite (resumo + `aguardando_decisao` no ledger libera a vaga + escala ao NMarlon), `status`/`zerar`, limites honestos (não julga "teste passar" sozinho: conta as rodadas do oc-brief; quem define o fim é o fechamento da ordem). Ponteiros de 1 linha em `DOCS\00-INDICE.md` e em `C:\MarlonScripts\2.1 - Industries Flow\RESUMO-1-PAGINA.md` (pode editar pelo caminho absoluto; só essa edição fora do 2-Gestor).

## Proibido

- IA/LLM em qualquer ponto; libs fora da stdlib; alterar o ledger real (só cópia em teste); `git add -A`; push; `--amend`; `taskkill`; janela/console visível; quebrar o `oc-brief.ps1` atual (`-Check` continua funcionando sem contar).
- Contar mais de uma vez por execução; registrar evento duplicado no ledger em chamadas repetidas do bloqueio.

## Critério de aceite (verificável)

- `python scripts\testes\test_ciclos.py` verde (`Ran N tests ... OK`, exit 0).
- Prova viva em estado/ledger cópia (tmp): `contar` 1→`ciclos: 1/3`, 2→2/3, 3→3/3 (exit 0), 4→ exit 3 com `teto de ciclos esgotado`, `resumo-<order>.md` criado (mostre por caminho) e a cópia do ledger com UM evento `aguardando_decisao` da ordem; repetir o 4º → exit 3 e ainda UM só evento.
- Prova da chave desligando: cópia da config com `{"ativo": false}` → 4 chamadas seguidas exit 0, nada bloqueado, estado inalterado.
- `powershell -File scripts\oc-brief.ps1 -Dir C:\MarlonScripts\2-Gestor -Brief <um brief existente com Ordem:> -LogPath <tmp> -Check` → imprime `[oc-brief] ciclos: N/3 ativo=...` e sai 0 sem rodar OpenCode (prove também com -Check que o -Check não incrementa: N igual antes/depois).
- `git log --oneline -2` mostra `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261229-001`; `git status` sem alteração fora do permitido.

## Contrato de retorno

- Commits via `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "<assunto>" -m "Ordem: IF-20261229-001" -- <caminhos>`, cwd `C:\MarlonScripts\2-Gestor`; sem push.
- No resumo final: arquivos criados/alterados, `Ran N tests`/OK, saídas da prova viva (contagens/exits, sem segredos), o que o `-Check` imprime e o `git log` dos commits.

Ordem: IF-20261229-001
