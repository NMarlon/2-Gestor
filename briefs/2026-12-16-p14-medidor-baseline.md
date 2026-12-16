# BRIEF · P-14 · T-P14-001 · Medidor de baseline do Hermes Agent (multi-sessão)

**Data:** 2026-12-16
**Dir:** `C:/MarlonScripts/1-Mini-Projetos/Hermes Agent/Fix/Double sessions fix`
**Projeto:** P-14 · Hermes Agent — Fix — Double sessions fix
**Autorizado por:** Marlon, 16/12 — "Faça um plano, então depois resolva".

## PAPEL

Você é o executor (OpenCode) do P-14. Este brief é o contrato: faça o que está aqui e nada além.
Se algo não casar, **pare e reporte** — não adapte.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- O projeto mora em `C:/MarlonScripts/1-Mini-Projetos/Hermes Agent/Fix/Double sessions fix`
  (o caderno é `GESTOR.md`; `evidencias/` já existe). A pasta-mãe é um repo git com outros
  projetos intocados (`Pathway/MKT 120/`, `Reconhecedor de Rostos de  Imagens/`, `Vision Board/`
  untracked — **não encoste** neles).
- Hermes Agent v0.23.5 (MSIX Store) roda nesta máquina: web server `hermes serve` em
  `http://127.0.0.1:80` (PID 22084 em 16/12) e UM gateway multiplexado (`gateway.multiplex_profiles: true`)
  em `%LOCALAPPDATA%\hermes\gateway_state.json` (campo `pid`; em 16/12 = 18912, 9 perfis).
- Endpoints públicos (sem auth, medidos agora): `GET /api/health` → 200 (~11 ms),
  `GET /api/status` → 200 (1,1–2,2 s com 2 agentes ativos), `GET /api/model/info` → 200 (~0,2 s).
  `GET /api/sessions?...` protegido → 401 (não usar).
- `%LOCALAPPDATA%\hermes` tem `state.db` (422 MB) e `profiles\*\state.db` (maior: 365 MB do
  manager-developer-hermes + WAL 67 MB). Perfis: ctm-p06, filefuse, jessica-p03,
  manager-developer-hermes, matematico, painel-p05, pdf-tts, researcher (e `p05-painel` vazio).
- Problema em investigação: com 2+ sessões ativas o Desktop dá `request timed out after 30s:
  session.resume` / `GET /api/sessions/*/messages` timeout 30 s / `/api/model/info` timeout 5 s.
  Precisamos de um medidor repetível de baseline e de depois.

## ESCOPO (único)

Criar **um** script de medição somente-leitura e rodar o baseline.

### Arquivo 1 — `scripts/medir.py` (Python 3.11, **só stdlib**, roda com `python scripts/medir.py`)

Mede a prontidão do Hermes Agent sem escrever nada em `%LOCALAPPDATA%\hermes` (somente leitura).

Argumentos:
- `--samples N` (padrão 12), `--interval S` (padrão 5.0 s entre amostras),
- `--out <arquivo.jsonl>` (padrão `evidencias/medicao-<AAAAMMDD-HHMMSS>.jsonl`).

Cada amostra (uma linha JSON) contém:
- `ts` (ISO local com segundos);
- `http`: para `/api/health`, `/api/status`, `/api/model/info` em `http://127.0.0.1:80`:
  `{codigo, ms}` (timeout de 35 s; sem seguir redirect; sem query string). Para `/api/status`,
  extrair do JSON (quando 200): `active_agents`, `gateway_running`, `gateway_state`,
  `active_sessions` (campo numérico ou lista — gravar o tipo/valor bruto do JSON);
- `gateway`: `pid`, `rss_mb`, `threads`, `cpu_s` (CPU acumulada em segundos; delta vs. amostra
  anterior em `cpu_delta_s`);
- `serve`: o mesmo para o processo que escuta `127.0.0.1:80` (descobrir o PID via
  `powershell -NoProfile -Command "Get-NetTCPConnection -LocalPort 80 -State Listen | ..."`;
  se falhar, `pid: null` e seguir);
- `db`: lista `{arquivo, bytes}` para `state.db*` da raiz e `profiles\*\state.db*`;
- `erros_5min`: contagem de linhas `approvals.timeout=` nos últimos 5 minutos em
  `profiles\*\logs\agent.log` + `logs\agent.log` (ler só o final do arquivo — não carregar arquivo
  inteiro; se não der, `null`).

Ao final, imprimir (stdout) e gravar `<out sem .jsonl>.summary.json`:
- por endpoint: `n`, `ok`, `min_ms`, `mediana_ms`, `max_ms`;
- gateway e serve: `rss_mb`, `threads`, `cpu_delta_s_total`, `cpu_pct_amostra` (cpu_delta ÷ tempo
  de parede × 100), `pico_threads`;
- `active_agents` (min/max das amostras);
- caminho do `.jsonl`.
- Código de saída 0 quando gravou as amostras; 2 quando o `/api/health` nunca respondeu.

### Arquivo 2 — `AGENTS.md` na raiz do projeto (5–10 linhas)

Regras do projeto: só este folder é deste projeto; código aqui é escrito pelo OpenCode; nunca
escrever em `C:\Users\Marlon\AppData\Local\hermes` (só ler); commits com
`git -c user.name="OPENCODE-P14" -c user.email="p14@2gestor.local" commit --only -m "..." -- <caminhos>`;
sem push; registro de estado no `GESTOR.md` só pelo gestor.

## PROIBIDO

- Tocar em `C:\Users\Marlon\AppData\Local\hermes` (config, DB, logs) — somente leitura.
- Alterar/parar processos do Hermes (`gateway`, `serve`, `Hermes Agent.exe`).
- `git add -A`, `git commit -a`, `--amend`, push, ou qualquer arquivo fora do folder do projeto.
- Instalar pacote (regex, requests, psutil — nada; só stdlib).

## RODAR E PROVAR

1. `python scripts/medir.py --samples 3 --interval 1` → exit 0, 3 linhas no `.jsonl` + summary.
2. Baseline real: `python scripts/medir.py --samples 12 --interval 5 --out evidencias/medicao-baseline-20261216.jsonl`
   → exit 0; cole o summary impresso no relatório.
3. `git status --short` no repo mostrando só os arquivos do projeto; commit:
   `git -C "C:/MarlonScripts/1-Mini-Projetos" -c user.name="OPENCODE-P14" -c user.email="p14@2gestor.local" commit --only -m "P-14: medidor de baseline e AGENTS do projeto" -- "Hermes Agent/Fix/Double sessions fix/scripts/medir.py" "Hermes Agent/Fix/Double sessions fix/AGENTS.md" "Hermes Agent/Fix/Double sessions fix/evidencias/medicao-baseline-20261216.jsonl" "Hermes Agent/Fix/Double sessions fix/evidencias/medicao-baseline-20261216.summary.json"`
   (antes, `git add` só desses caminhos). Sem push.
4. `git log -1 --format="%an <%ae> | %s"` = `OPENCODE-P14 <p14@2gestor.local> | ...`.

## RETORNO (contrato de 8 campos)

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo`

Em `nao_testado`, diga explicitamente o que não foi medido (ex.: latência sob sessão de 400 mil
tokens). Não invente número.
