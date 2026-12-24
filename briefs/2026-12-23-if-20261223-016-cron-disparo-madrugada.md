# Brief · IF-20261223-016 · Cron de disparo: liberar madrugada (24h seg–sáb, domingo nunca)

**order_id:** `IF-20261223-016`
**Origem:** DEV via MegaMan (decisão do NMarlon em 2026-12-23 21:15: "Quero sim, com certeza. Libera de madrugada também.")
**Executor:** OpenCode (`OPENCODE-WORKSPACE`)
**Gestor:** GESTOR-IF (workspace `2-Gestor`)
**Repos despachados (base já gravada no despacho):**
- `C:\MarlonScripts\2-Gestor` (script `scripts\cron-disparar.py`; `origin` GitHub — o gestor faz o push)
- `C:\MarlonScripts\2.1 - Industries Flow` (doc `DOCS\CRON-DISPARO.md`; repo SEM remoto)
- `C:\MarlonScripts\2.3 - Fiscal` (só o fechamento do gestor grava `log\industries-flow.jsonl`/`relatorios\`; o executor NÃO toca)

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- `C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py` (409 linhas) é o script do cron `no_agent` do Hermes (job `39d8e987eb53`, perfil `default`, `*/15`, script launcher `cron_disparo_industries.py`, atualmente PAUSADO). Travas atuais, nesta ordem: (1) janela/dia — domingo (`agora.weekday() == 6`) → `skip: domingo`; `agora.hour >= JANELA_FIM or agora.hour < JANELA_INICIO` (constantes `JANELA_INICIO = 6` / `JANELA_FIM = 23`, linhas 68-69; checagem nas linhas 307-308) → `skip: fora-da-janela`; (2) teto diário (`--max-por-dia`, default 8, conta `acao == "disparo"` do dia no JSONL do launcher); (3) trava de duplicação global (`em_execucao` de qualquer projeto → `skip: ordem-em-andamento <id>`); (4) pausa/rio (projeto pausado pulado, escolhe o próximo elegível); (5) escolha (`pendente` + `fila == aprovada` + perfil no mapa `PERFIS`); (6) disparo `hermes -p <perfil> -z "<ordem curta>"` destacado; (7) linha JSONL por execução (`disparo|skip`); exit 0 pulou, 2 disparou, 1 erro real. Em `--dry-run` não dispara nem grava log.
- Launcher versionado `C:\MarlonScripts\2-Gestor\scripts\cron_disparo_industries.py` e cópia instalada `C:\Users\Marlon\AppData\Local\hermes\scripts\cron_disparo_industries.py` são idênticos (diff vazio) e NÃO duplicam a lógica de janela: só chamam `python <repo>\scripts\cron-disparar.py` e traduzem exit 2→0. Não há outra cópia do `cron-disparar.py` no `HERMES_HOME`; a mudança de janela vive só no script do 2-Gestor. Confirme com `diff` e registre.
- Doc `C:\MarlonScripts\2.1 - Industries Flow\DOCS\CRON-DISPARO.md` (191 linhas) descreve a janela 06:00–23:00, o job PAUSADO e as decisões pendentes (itens 1 janela/cadência, 2 perfil IF→default, 3 teto).
- **Decisão do NMarlon (2026-12-23 21:15):** janela = **24h de segunda a sábado** (madrugada liberada), **domingo continua NUNCA**; **teto 8/dia permanece**; **cadência `*/15` permanece**; demais travas permanecem como estão (mapa `IF→default` como está). O job será LIGADO pelo gestor (`hermes cron resume 39d8e987eb53`) — o executor NÃO roda comando do Hermes cron.
- **Pitfall dos testes:** durante esta ordem o despacho da própria `IF-20261223-016` deixa `em_execucao` não vazio no log real, então `cron-disparar.py --dry-run` contra o `status` real vai parar em `skip: ordem-em-andamento IF-20261223-016` (trava de duplicação — é o comportamento correto). Para provar que 02:00 de seg–sáb NÃO cai em janela, use `--despachante-log <cópia do JSONL real truncada ANTES do despacho da IF-20261223-016>` (fixture fora do repo, ex.: `C:\MarlonScripts\2-Gestor\logs\copia-log-pre-016.jsonl`); `--despachante-log` é opção do próprio script. Não edite o JSONL real.
- `scripts\testes\` do 2-Gestor só tem `test_commit_agent.sh` e `test_guard_code.sh`; não existe suíte automática do `cron-disparar.py` — a prova é por `--dry-run --simular-agora` e `--log-arquivo`/`--despachante-log` com fixtures temporários.
- Git: commit de agente via `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "<assunto>" -m "Ordem: IF-20261223-016" -- <caminhos explícitos>` (rodar de dentro do repo respectivo; o script acha o toplevel). `2.1 - Industries Flow` não tem remoto (declare "sem remoto"); no `2-Gestor` o **gestor** faz o push (não faça push). Proibidos `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`.

## ESCOPO (um escritor)

### A. `C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py`

1. Remover a trava de janela horária: apagar as constantes `JANELA_INICIO`/`JANELA_FIM` e o `if agora.hour >= JANELA_FIM or agora.hour < JANELA_INICIO: ... skip fora-da-janela`. **Manter** o `if agora.weekday() == 6: skip domingo` como primeiro passo.
2. Atualizar o docstring/comentários do script para a regra nova: domingo nunca; 24h de segunda a sábado (decisão NMarlon 2026-12-23 21:15). Ajustar os exemplos de uso do docstring que citam `2026-12-23T03:00` como "fora da janela".
3. NÃO mudar mais nada: teto diário (8), trava de duplicação global (`em_execucao`), pausa/rio, mapa `PERFIS` (sem `manager-developer-hermes`), escolha, texto da ordem, disparo, JSONL, exit codes (0/2/1), `--dry-run`, `--simular-agora`, `--despachante-log`, etc.

### B. `C:\MarlonScripts\2.1 - Industries Flow\DOCS\CRON-DISPARO.md`

1. Atualizar cabeçalho/data e estado do job: **ATIVO** (ligado em 2026-12-23 por decisão do NMarlon às 21:15 — citar a decisão literal "Quero sim, com certeza. Libera de madrugada também."). Trocar as menções a "PAUSADO" / "job está pausado de propósito" / "continua PAUSADO" pelo estado ativo, dizendo que a janela agora é **24h de segunda a sábado, domingo nunca** (teto 8/dia e `*/15` mantidos).
2. Seção "Como funciona": item 1 (janela/dia) passa a ser só domingo → `skip: domingo`; nada de `fora-da-janela`; renumerar se necessário.
3. "Riscos e travas": atualizar a linha da janela para "Domingo nunca; 24h de segunda a sábado (decisão NMarlon 2026-12-23 21:15)".
4. "Decisões pendentes do NMarlon": marcar janela/cadência e teto como DECIDIDOS (24h seg–sáb, `*/15`, teto 8/dia); manter o perfil `IF→default` como está (nota provisória; "demais travas permanecem como estão"). Remover a frase "Enquanto essas decisões estiverem abertas, o job ... permanece pausado".
5. "Testes feitos em 2026-12-23 (evidência)": corrigir o cenário `2026-12-23T03:00` (não é mais `fora-da-janela`) e acrescentar a evidência nova desta ordem (madrugada seg–sáb não dá skip por janela; domingo continua `skip: domingo`; teto 8/dia continua `skip: teto-diario`; trava de duplicação com `em_execucao` continua skipando) — com as saídas reais que você rodar.
6. Seção "Relação com o despacho por evento (Fase B2, IF-20261223-015)": atualizar a menção "(job `39d8e987eb53`, **continua PAUSADO** — decisão pendente do NMarlon)" para o estado ATIVO por decisão de 2026-12-23 21:15; manter que o gatilho primário é o `fila_livre` e o cron é conferência/rede de segurança.

### C. Testes reais (colar saídas no relatório)

Rodar de `C:\MarlonScripts\2-Gestor` (Python do sistema; sem IA, sem rede):
1. `python -c "import ast;ast.parse(open(r'C:/MarlonScripts/2-Gestor/scripts/cron-disparar.py',encoding='utf-8').read())"` → sem erro.
2. Domingo: `python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-27T02:00` → `skip: domingo`.
3. Madrugada de dia útil/sábado (com fixture `--despachante-log <cópia truncada antes do despacho da IF-20261223-016>`): `python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-24T02:00 --despachante-log <copia>` → deve mostrar `dry-run: dispararia ...` (NÃO pode ser `fora-da-janela`). Repetir para segunda `2026-12-28T02:00` e sábado `2026-12-26T02:00`.
4. Status real (com a ordem em execução): `python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-24T02:00` → `skip: ordem-em-andamento IF-20261223-016` (prova que 02:00 não cai em janela e a trava de duplicação está intacta).
5. Teto diário: monte um JSONL temporário com 8 linhas `{"acao":"disparo","ts":"2026-12-24T..."}` do dia e rode `python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-24T12:00 --log-arquivo <tmp.jsonl> --despachante-log <copia>` → `skip: teto-diario`.
6. `diff "C:/MarlonScripts/2-Gestor/scripts/cron_disparo_industries.py" "C:/Users/Marlon/AppData/Local/hermes/scripts/cron_disparo_industries.py"` → vazio (launcher instalado igual ao versionado; não tem lógica de janela).
7. Confirmar por grep que não sobra `JANELA_INICIO`/`JANELA_FIM`/`fora-da-janela` no script.

### D. Commits (executor)

- `2-Gestor`: `bash scripts/commit-agent.sh OPENCODE-WORKSPACE -m "feat(cron): janela 24h seg-sab no disparo (domingo nunca)" -m "Ordem: IF-20261223-016" -- scripts/cron-disparar.py`
- `2.1 - Industries Flow`: `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "docs: cron de disparo com janela 24h seg-sab e job ativo" -m "Ordem: IF-20261223-016" -- "DOCS/CRON-DISPARO.md"` (sem remoto — não faça push; declare).
- Não commite brief/relato nem nada em `2.3 - Fiscal`; não faça push no 2-Gestor (o gestor faz).

## PROIBIDO

- Tocar em `2.3 - Fiscal\scripts`, `log\industries-flow.jsonl` real, `2.1\REGRAS.md`, `RESUMO-1-PAGINA.md` (só a doc `DOCS/CRON-DISPARO.md`), `fila-estado.json`, qualquer outro projeto, `SOUL.md`/`AGENTS.md` de perfil, `.env`/segredos, crons/jobs do Hermes (o gestor liga o job).
- Reescrever o script além do necessário; mudar teto/mapa/travas/exit codes/formato do JSONL.
- `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`; imprimir segredo.
- Editar este brief (F7).

## CRITÉRIO DE ACEITE (verificável)

- `ast.parse` do script OK; grep sem `JANELA_`/`fora-da-janela`; `weekday() == 6` (domingo) preservado.
- Saídas reais dos testes 2–5 no relatório (domingo skip; 02:00 seg–sáb com fixture = dry-run de disparo; status real = ordem-em-andamento; teto = teto-diario) e `diff` do launcher vazio.
- `DOCS/CRON-DISPARO.md` atualizado com a decisão de 2026-12-23 21:15 e job ATIVO, sem contradizer as demais travas.
- Commits com autor `OPENCODE-WORKSPACE` e trailer `Ordem: IF-20261223-016` em linha própria nos dois repos; `git status` limpo dos arquivos tocados (ignorados: logs/cache).
- Retorno no formato do contrato abaixo.

## CONTRATO DE RETORNO

Responder no fim com, literalmente, os campos: `RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (saídas reais), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, e dizer quem executou o quê (delegação).

Todo commit desta ordem leva em linha própria:

```
Ordem: IF-20261223-016
```
