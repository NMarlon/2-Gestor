# Brief · IF-20261223-019 · Cron de disparo: SEM teto diário

**order_id:** `IF-20261223-019`
**Origem:** DEV via MegaMan (decisão do NMarlon em 2026-12-23 21:53: "Deixa sem teto por enquanto, quero trabalhando, certo?")
**Executor:** OpenCode (`OPENCODE-WORKSPACE`)
**Gestor:** GESTOR-IF (workspace `2-Gestor`)
**Repos despachados (base já gravada no despacho):**
- `C:\MarlonScripts\2-Gestor` (script `scripts\cron-disparar.py`; `origin` GitHub — o gestor faz o push)
- `C:\MarlonScripts\2.1 - Industries Flow` (doc `DOCS\CRON-DISPARO.md`; repo SEM remoto)
- `C:\MarlonScripts\2.3 - Fiscal` (só o fechamento do gestor grava `log\industries-flow.jsonl`/`relatorios\`; o executor NÃO toca)

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- `C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py` (404 linhas) é o script do cron `no_agent` do Hermes (job `39d8e987eb53`, perfil `default`, `*/15`, ATIVO; launcher `scripts\cron_disparo_industries.py`). Travas atuais, nesta ordem: (1) dia — domingo (`agora.weekday() == 6`) → `skip: domingo`; de segunda a sábado 24h (madrugada liberada, decisão NMarlon 2026-12-23 21:15); (2) **teto diário** — `contar_disparos_do_dia(args.log_arquivo, agora.date())` contra `args.max_por_dia` (default 8) → `skip: teto-diario` (função linhas 139-153; bloco linhas 305-308; flag `--max-por-dia` linhas 376-377; docstring linhas 10 e 23); (3) trava de duplicação global (`em_execucao` de qualquer projeto → `skip: ordem-em-andamento <id>`); (4) pausa/rio (projeto pausado pulado, escolhe o próximo elegível); (5) escolha (`pendente` + `fila == aprovada` + perfil no mapa `PERFIS`); (6) disparo `hermes -p <perfil> -z "<ordem curta>"` destacado; (7) linha JSONL por execução (`disparo|skip`); exit 0 pulou, 2 disparou, 1 erro real. Em `--dry-run` não dispara nem grava log.
- Launcher versionado `C:\MarlonScripts\2-Gestor\scripts\cron_disparo_industries.py` e cópia instalada `C:\Users\Marlon\AppData\Local\hermes\scripts\cron_disparo_industries.py` são idênticos (diff vazio) e NÃO têm lógica de teto nem passam `--max-por-dia`: o launcher só chama o `cron-disparar.py` e traduz exit 2→0. Não há outra cópia do `cron-disparar.py` no `HERMES_HOME`. Confirme com `diff` e registre.
- Doc `C:\MarlonScripts\2.1 - Industries Flow\DOCS\CRON-DISPARO.md` (219 linhas) descreve o teto 8/dia em: "O que é" (linhas 12-15), "Como funciona" item 2 (linhas 40-41), "Riscos e travas" (linha 86), "Decisões do NMarlon" item 2 (linhas 203-204) e nos testes da 009/016 (linhas 151-153, 185-187).
- **Decisão do NMarlon (2026-12-23 21:53, via MegaMan):** **sem teto diário por enquanto** — "Deixa sem teto por enquanto, quero trabalhando, certo?". Remover o teto de 8 disparos/dia do `cron-disparar.py`; **manter intactas** as demais travas: domingo nunca, 24h seg–sáb, trava de duplicação, pausa/rio, mapa sem Gerente, JSONL de cada decisão, exit codes (0/2/1), `--dry-run`, `--simular-agora`, `--despachante-log`. O job continua ATIVO, cadência `*/15`; o gestor NÃO mexe no job/cron.
- **Pitfall dos testes:** durante esta ordem o despacho da própria `IF-20261223-019` deixa `em_execucao` não vazio no log real, então `cron-disparar.py --dry-run` contra o `status` real para em `skip: ordem-em-andamento IF-20261223-019` (trava de duplicação — comportamento correto). Para provar que o cenário que antes dava `teto-diario` agora NÃO pula por teto, use `--despachante-log` com a cópia do JSONL real truncada ANTES do despacho desta ordem, já criada em `C:\MarlonScripts\2-Gestor\logs\copia-log-pre-IF-20261223-019.jsonl` (fixture fora do repo; a cadeia truncada continua válida), e um JSONL de log do launcher com 8+ linhas `{"acao":"disparo","ts":"<dia simulado>"}` em `--log-arquivo` (ex.: `C:\MarlonScripts\2-Gestor\logs\tmp-sem-teto.jsonl`). Não edite o JSONL real nem o log do launcher real. `--despachante-log` é opção do próprio script.
- `scripts\testes\` do 2-Gestor só tem `test_commit_agent.sh` e `test_guard_code.sh`; não existe suíte automática do `cron-disparar.py` — a prova é por `--dry-run --simular-agora` e `--log-arquivo`/`--despachante-log` com fixtures temporários.
- Git: commit de agente via `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "<assunto>" -m "Ordem: IF-20261223-019" -- <caminhos explícitos>` (rodar de dentro do repo respectivo; o script acha o toplevel). `2.1 - Industries Flow` não tem remoto (declare "sem remoto"); no `2-Gestor` o **gestor** faz o push (não faça push). Proibidos `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`.

## ESCOPO (um escritor)

### A. `C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py`

1. Remover o teto diário por completo: apagar a função `contar_disparos_do_dia`, o bloco `# 2. teto diario` em `executar` (as 4 linhas que chamam `contar_disparos_do_dia` e retornam `skip` com motivo `teto-diario`) e o argumento `--max-por-dia` do parser. Renumerar os passos do docstring ("Fluxo (nesta ordem)") e tirar `[--max-por-dia N]` da linha de Uso; registrar no docstring que não há teto diário (decisão NMarlon 2026-12-23 21:53).
2. Atualizar comentários do script que citam teto diário; manter o restante do texto/comentários.
3. NÃO mudar mais nada: domingo (`weekday() == 6`) como primeiro passo, 24h seg–sáb, trava de duplicação global (`em_execucao`), pausa/rio, `PERFIS` (sem `manager-developer-hermes`), escolha, texto da ordem, disparo, JSONL (`emitir`/`registrar`), exit codes (0/2/1), `--dry-run`, `--simular-agora`, `--log-arquivo`, `--despachante-log`, `--base`, `--json`, `--comando-disparo`, `--aguardar`.

### B. `C:\MarlonScripts\2.1 - Industries Flow\DOCS\CRON-DISPARO.md`

1. Cabeçalho/"O que é": registrar a decisão do NMarlon de 2026-12-23 21:53 (citar a decisão literal "Deixa sem teto por enquanto, quero trabalhando, certo?"), dizendo que o teto 8/dia foi removido e o job continua ATIVO, janela 24h seg–sáb, domingo nunca, cadência `*/15`.
2. "Como funciona (travas nesta ordem)": remover o item do teto diário e renumerar; deixar explícito que não há teto diário por enquanto (decisão de 2026-12-23 21:53) e que as demais travas seguem.
3. "Riscos e travas": atualizar a linha do teto 8/dia; ajustar a nota da "Corrida na trava de duplicação" que dizia que o teto diário limita o estrago (agora a trava de duplicação é o limitador; registrar o risco honesto de tick repetido se a sessão demorar a registrar o despacho).
4. "Decisões do NMarlon": item 2 (teto diário) passa a registrar a decisão de 21:53: **sem teto diário por enquanto** (decisão literal), com a decisão anterior de 21:15 (teto 8/dia) marcada como superada; manter os demais itens.
5. "Testes feitos": acrescentar a evidência nova desta ordem (saídas reais que você rodar): cenário com 8+ disparos no dia → `dry-run: dispararia ...` (não mais `skip: teto-diario`); domingo continua `skip: domingo`; status real durante a ordem → `skip: ordem-em-andamento IF-20261223-019`; madrugada seg–sáb continua aceita; `diff` do launcher vazio. Deixar a evidência antiga da 016 como histórica (com o teto ainda vigente), sem contradizer a regra nova.
6. Não tocar em `2.1\REGRAS.md`, `RESUMO-1-PAGINA.md` nem outros arquivos do 2.1.

### C. Testes reais (colar saídas no relatório)

Rodar de `C:\MarlonScripts\2-Gestor` (Python do sistema; sem IA, sem rede):
1. `python -c "import ast;ast.parse(open(r'C:/MarlonScripts/2-Gestor/scripts/cron-disparar.py',encoding='utf-8').read())"` → sem erro.
2. `grep -n "teto-diario\|max-por-dia\|max_por_dia\|contar_disparos" scripts/cron-disparar.py` → sem ocorrências.
3. Domingo: `python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-27T10:00` → `skip: domingo`.
4. Cenário do teto: criar fixture JSONL temporária (fora do repo ou em `logs/`, ex.: `C:\MarlonScripts\2-Gestor\logs\tmp-sem-teto.jsonl`) com 8+ linhas `{"acao":"disparo","ts":"2026-12-24T12:00:00-03:00"}` e rodar `python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-24T12:00 --log-arquivo <fixture8> --despachante-log "C:/MarlonScripts/2-Gestor/logs/copia-log-pre-IF-20261223-019.jsonl"` → deve sair `dry-run: dispararia IF-20261221-001 projeto=IF perfil=default` (NÃO pode ser `skip: teto-diario`; exit 0).
5. Status real (com a ordem em execução): `python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-24T02:00` → `skip: ordem-em-andamento IF-20261223-019`.
6. Madrugada seg–sáb com a cópia truncada: `python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-24T02:00 --despachante-log "C:/MarlonScripts/2-Gestor/logs/copia-log-pre-IF-20261223-019.jsonl"` → `dry-run: dispararia IF-20261221-001 projeto=IF perfil=default` (24h preservado).
7. Launcher: `diff "C:/MarlonScripts/2-Gestor/scripts/cron_disparo_industries.py" "C:/Users/Marlon/AppData/Local/hermes/scripts/cron_disparo_industries.py"` → vazio (launcher instalado igual ao versionado; não tem lógica de teto).
8. Log/exit de disparo: `python scripts/cron-disparar.py --comando-disparo "cmd /c echo" --aguardar --log-arquivo "C:/MarlonScripts/2-Gestor/logs/tmp-sem-teto-disparo.jsonl" --despachante-log "C:/MarlonScripts/2-Gestor/logs/copia-log-pre-IF-20261223-019.jsonl"` → imprime `disparo: IF-20261221-001 projeto=IF perfil=default pid=... exit=0` e sai com exit 2; a última linha do `<tmp-sem-teto-disparo.jsonl>` tem `"acao": "disparo"` (JSONL por decisão preservado).

### D. Commits (executor)

- `2-Gestor`: `bash scripts/commit-agent.sh OPENCODE-WORKSPACE -m "feat(cron): remove teto diario do disparo (sem teto por enquanto)" -m "Ordem: IF-20261223-019" -- scripts/cron-disparar.py`
- `2.1 - Industries Flow`: `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "docs: cron de disparo sem teto diario (decisao 21:53)" -m "Ordem: IF-20261223-019" -- "DOCS/CRON-DISPARO.md"` (sem remoto — não faça push; declare).
- Não commite brief/relato nem nada em `2.3 - Fiscal`; não faça push no 2-Gestor (o gestor faz).

## PROIBIDO

- Tocar em `2.3 - Fiscal\scripts`, `log\industries-flow.jsonl` real, `2.1\REGRAS.md`, `RESUMO-1-PAGINA.md` (só a doc `DOCS\CRON-DISPARO.md`), `fila-estado.json`, qualquer outro projeto, `SOUL.md`/`AGENTS.md` de perfil, `.env`/segredos, crons/jobs do Hermes, ordens da fila (órfãs `IF-20261221-001`/`IF-20261223-010` ou qualquer outra).
- Reescrever o script além do necessário; mudar domingo/24h/duplicação/rio/mapa/JSONL/exit codes/formato do JSONL; reincluir teto por outra via.
- `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`; imprimir segredo.
- Editar este brief (F7).

## CRITÉRIO DE ACEITE (verificável)

- `ast.parse` do script OK; grep sem `teto-diario`/`max-por-dia`/`contar_disparos`; `weekday() == 6` (domingo) preservado; demais travas inalteradas.
- Saídas reais dos testes 3–8 no relatório (domingo skip; cenário 8 disparos = dry-run dispararia, não skip; status real = ordem-em-andamento; madrugada = dry-run dispararia; diff do launcher vazio; exit 2 + linha JSONL no comando falso).
- `DOCS/CRON-DISPARO.md` atualizado com a decisão de 2026-12-23 21:53 e sem contradizer as demais travas.
- Commits com autor `OPENCODE-WORKSPACE` e trailer `Ordem: IF-20261223-019` em linha própria nos dois repos; `git status` limpo dos arquivos tocados (ignorados: logs/cache).
- Retorno no formato do contrato abaixo.

## CONTRATO DE RETORNO

Responder no fim com, literalmente, os campos: `RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (saídas reais), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, e dizer quem executou o quê (delegação).

Todo commit desta ordem leva em linha própria:

```
Ordem: IF-20261223-019
```
