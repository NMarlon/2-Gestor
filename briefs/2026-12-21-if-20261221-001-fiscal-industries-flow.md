# Brief 2026-12-21 — Fiscal do Industries Flow (Fase 0) — Ordem IF-20261221-001

**Ordem:** IF-20261221-001 · origem: DEV (NMarlon) via MegaMan, decisão de 2026-12-21 11:39.
**Executor:** OpenCode · **cwd/repo principal:** `C:\MarlonScripts\2.3 - Fiscal` (git, branch `master`, **sem remoto**).
**Repo secundário:** `C:\MarlonScripts\2.1 - Industries Flow` (sem remoto) — só o ajuste de status do README (item 6).
**Autoridades:** a ordem da ponte (desenho do MegaMan, itens 1–7 e prova obrigatória a–e) e as regras já existentes da casa: `2.3 - Fiscal\DOCS\REGRAS.md`, `DOCS\CHECAGENS-F1-F14.md`, `DOCS\JSONL.md`, `DOCS\DESENHO.md` (leia estes 4 antes de começar).

## Contexto já verificado (não re-investigue)

- `2.3 - Fiscal` tem só `README.md` e `DOCS/` (commit `2857574`, 19/12), árvore limpa, **sem remoto**.
- `2.1 - Industries Flow` tem `README.md`, `MAPA.md`, `REGRAS.md` (commit `d96fa37`), sem remoto.
- `2.3 - Fiscal` não tem scripts, log nem testes: é o que esta ordem constrói.
- Python disponível no PATH: `python` = 3.11.9. **Só stdlib**; sem `pip`, sem rede.
- `git` funciona (Git for Windows). Pasta de dados do Painel P-05 já existe: `C:\MarlonScripts\5-Painel-Hermes\dados\stats.jsonl` (JSONL; cada linha tem `coletado_em` ISO com offset e, quando disponível, `cota_oficial: {status:"disponivel", monthly:{percent:int 0–100, resets_at:ISO UTC}}`). Leitura apenas.
- `C:\MarlonScripts\2-Gestor\briefs\` existe e é o destino dos briefs/relatos; **não escreva nele** (é do Gerente) — o fiscal só lê.
- **Não tocar:** site Tech Finder, `2-Gestor`, `Definições Oficiais Manuais`, cron/Hermes, `.env`/chaves/segredos, nenhum outro repo. Não ler nem imprimir `.env`. Não despachar nenhuma ordem real da fila. Não usar rede.
- Proibido: `git add -A`, `git add .`, `commit -a`, `push --force`, `--amend` em commit alheio. Commits por caminho explícito, identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>` (a mesma dos commits `2857574` e `d96fa37`), com o trailer literal **`Ordem: IF-20261221-001`** no corpo.
- **Não editar** `DOCS/REGRAS.md` nem `DOCS/CHECAGENS-F1-F14.md`. Pode criar/atualizar `README.md`, `DOCS/JSONL.md`, `DOCS/DESENHO.md`, `.gitignore` e um `DOCS/FASE-0.md` novo.

## Escopo único

Construir e provar o **Fiscal determinístico** (sem IA, sem rede) e o **despachante** do Industries Flow em `C:\MarlonScripts\2.3 - Fiscal`, em Python 3.11 stdlib; registrar nessa fila a ordem `IF-20261221-001`; deixar a suíte de testes passando com os 5 cenários obrigatórios de prova.

## 1. Log obrigatório: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`

- Append-only, UTF-8 sem BOM, um objeto JSON por linha, `\n` no fim. Nunca editar/apagar/reordenar linha; retificação é nova linha.
- Escrito **só por scripts** (despachante e fiscal). Agente/IA só lê.
- Campos comuns em **toda** linha: `seq` (int, começa em 1 e cresce de 1), `ts` (UTC ISO-8601 `...Z`), `order_id` (quando houver; senão `null`), `tipo`, `ator` (um de `gerente`, `gestor`, `opencode`, `fiscal`), `projeto` (ex.: `IF`), `resultado`, `prev_hash`, `hash`.
- `prev_hash`: 64 zeros na linha 1; nas seguintes, o `hash` da linha anterior.
- `hash`: SHA-256 hex do objeto da linha **sem o campo `hash`**, com `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)` em UTF-8.
- Toda leitura valida a cadeia inteira (seq contínuo, prev_hash, hash recalculado). Leitura inválida não pode ser silenciada: vira achado grave `CADEIA-HASH` (ver tabela).
- Relatórios de veredito: `C:\MarlonScripts\2.3 - Fiscal\relatorios\` (um `.md` por auditoria).

Tipos de evento implementados (campos além dos comuns):

| `tipo` | Campos específicos | Quem grava |
|---|---|---|
| `ordem` | `fila:"aprovada"`, `origem`, `decisao_em`, `descricao` | despachante (`registrar-ordem`) |
| `despacho` | `repos:[{caminho,base}]`, `gestor` | despachante (`despachar`) |
| `brief` | `caminho` (absoluto), `sha256` | despachante (`brief`) |
| `commit` | `repo`, `sha`, `autor`, `trailer_ok` (opcional; o fiscal lê o git diretamente) | despachante (`commit`) |
| `relato` | `caminho`, `sha256`, `delegacao` (`opencode`/`nao_delegada`), `justificativa` (obrigatória se `nao_delegada`) | despachante (`relato`) |
| `falha_push` | `repo`, `motivo` | despachante (`falha-push`) |
| `fechamento` | — (`resultado:"fechada"`) | despachante (`fechar`) |
| `excecao` | `regra`, `escopo`, `motivo`, `aprovado_por`, `ate` (opcional) | despachante (`excecao`) |
| `precedente` | `regra`, `escopo`, `veredito_seq`, `motivo`, `decidido_por` | despachante (`precedente`) |
| `retomada` | `autorizado_por` (texto da ordem do DEV) | despachante (`retomar`) |
| `veredito` | `gravidade` (`sem_achado`/`leve`/`grave`), `pausa` (bool), `achados` (lista), `excecoes_aplicadas` (lista), `relatorio` (caminho), `escopo` | fiscal (`auditar`) |

## 2. `scripts\fiscal_lib.py` — núcleo comum (importável por despachante, fiscal e testes)

- `append_event(...)`: acrescenta linha com `seq`/`prev_hash`/`hash`, flush+fsync; recusa escrever se o log não validar (a não ser o próprio evento de veredito grave de cadeia? ver abaixo).
- `ler_eventos(path)`, `validar_cadeia(eventos)`, `sha256_arquivo(path)`, normalização de `ts` UTC.
- Helpers git (via `subprocess.run`, sem shell): commits em `base..HEAD` com autor, data, mensagem, arquivos alterados; trailer `Ordem:` (linha do corpo que começa com `Ordem:`); remoto/upstream e `rev-list --left-right --count @{u}...HEAD`.
- Caminhos default derivados de `Path(__file__).resolve().parents[1]` (a casa). **Toda** função/CLI aceita override de caminhos (`--log`, `--relatorios-dir`, `--stats`, `--briefs-dir`) para testes em diretório temporário.

## 3. `scripts\despachante.py` — CLI do despachante (não emite veredito)

Uso: `python "C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py" [--log PATH] <subcomando> ...`
Sucesso = exit 0; erro/recusa = exit != 0 com mensagem clara no stderr e **sem gravar linha**.

1. `registrar-ordem [--order-id IF-AAAAMMDD-NNN] --projeto IF --origem "..." --decisao "..." --descricao "..."`
   - sem `--order-id`: gera `IF-YYYYMMDD-NNN` pela data local (America/Sao_Paulo) e `NNN` = próximo número ainda não usado naquele dia no log (`001`, `002`…);
   - com `--order-id`: valida `^IF-\d{8}-\d{3}$` e recusa duplicado;
   - grava `tipo:"ordem"`, `fila:"aprovada"`, `origem`, `decisao_em`, `descricao`, `ator:"gerente"`, `resultado:"registrada"`; imprime o `order_id` no stdout.
2. `despachar --order IF-... --repo <caminho> [--repo <caminho> ...] [--base <sha>] [--gestor GESTOR-PXX|GERENTE]`
   - exige ordem existente na fila aprovada;
   - **recusa** se o projeto estiver pausado (existe `veredito` com `pausa:true` para o projeto sem `retomada` posterior);
   - **recusa** se já houver outra ordem do mesmo projeto com `despacho` e sem `fechamento` ("uma ordem por vez");
   - `--base` default: `git -C <repo> rev-parse HEAD` de cada repo no momento do despacho;
   - grava `tipo:"despacho"`, `ator:"gerente"`, `resultado:"despachada"`, `repos:[{caminho,base}]`, `gestor`;
   - **cadência:** depois de gravar, conta os `despacho` com `ator:"gerente"` desde o último `veredito`; se a contagem for múltiplo de 3, chama a auditoria (`fiscal.py auditar --auto`) e repassa stdout/exit code.
3. `brief --order IF-... --arquivo <caminho> [--ator gerente|gestor]`
   - exige ordem existente e arquivo existente; grava `tipo:"brief"`, `caminho` absoluto, `sha256` do arquivo, `ator`, `resultado:"registrado"`.
4. `relato --order IF-... --arquivo <caminho> --delegacao opencode|nao_delegada [--justificativa "..."] [--ator gerente|gestor]`
   - exige ordem e arquivo existentes; se `nao_delegada`, `--justificativa` não vazia; grava `tipo:"relato"`, `caminho`, `sha256`, `delegacao`, `justificativa`, `ator`, `resultado:"registrado"`.
5. `falha-push --order IF-... --repo <caminho> --motivo "..."`
   - grava `tipo:"falha_push"`, `ator` (gerente|gestor), `repo`, `motivo`, `resultado:"registrada"` — é a falha relatada que exime o achado de push pendente.
6. `excecao --regra <CODIGO> --escopo <IF-... | IF | *> --motivo "..." --aprovado-por "..." [--ate ISO]`
   - grava `tipo:"excecao"`, `regra`, `escopo`, `motivo`, `aprovado_por`, `ate`, `ator:"gerente"`, `resultado:"registrada"`.
7. `precedente --regra <CODIGO> --escopo <...> --veredito-seq <N> --motivo "..." --decidido-por "..."`
   - grava `tipo:"precedente"`, `regra`, `escopo`, `veredito_seq`, `motivo`, `decidido_por`, `ator:"gerente"`, `resultado:"registrado"`.
8. `retomar --projeto IF --ordem-dev "..."` (texto não vazio; `autorizado_por`) — grava `tipo:"retomada"`, `resultado:"retomada"`.
9. `fechar --order IF-...` — exige `brief` e `relato` registrados; grava `tipo:"fechamento"`, `resultado:"fechada"`; em seguida chama `fiscal.py auditar --order <id>` e repassa stdout/exit code.
10. `status [--projeto IF]` — imprime JSON derivado só do log: ordens (id/fila), em execução, pausa (bool + motivo), último veredito, contador de despachos desde o último veredito.

Quando o despachante chama o fiscal, use o mesmo interpretador (`sys.executable`) e os mesmos overrides de caminho (`--log`, `--relatorios-dir`, `--stats`, `--briefs-dir`).

## 4. `scripts\fiscal.py` — CLI do Fiscal (veredito determinístico, sem IA/rede)

Uso: `python "C:\MarlonScripts\2.3 - Fiscal\scripts\fiscal.py" auditar [--order IF-...] [--auto] [--log PATH] [--relatorios-dir PATH] [--stats PATH] [--briefs-dir PATH] [--now ISO] [--json]`

- Defaults: log/relatórios da casa; `--stats C:\MarlonScripts\5-Painel-Hermes\dados\stats.jsonl`; `--briefs-dir C:\MarlonScripts\2-Gestor\briefs`; `--now` = agora UTC.
- `--auto`: só roda se devido — (i) ≥ 3 eventos `despacho` com `ator:"gerente"` desde o último `veredito`, ou (ii) existe `fechamento` posterior ao último `veredito`, ou (iii) nunca houve veredito. Se não devido, imprime `auditoria_nao_devida` e sai 0 sem gravar linha.
- Fluxo: ler log → validar cadeia → montar achados das ordens em escopo (`--order` restringe; sem ele, todas as ordens com `despacho`) + teto de consumo → consultar exceções/precedentes → aplicar reincidência → calcular veredito → **gravar UMA linha `tipo:"veredito"`** no log → escrever o relatório `.md` em `relatorios\` (nome `AAAA-MM-DDTHHMMSSZ-<order|geral>.md`) com: o que checou, achados (código, gravidade, evidência), exceções aplicadas, decisão (pausa/aviso/sem achado), instante e ponteiro `seq`/`hash` da linha do veredito.
- stdout: resumo legível; com `--json`, o objeto do veredito. Exit: **0** sem achado · **2** achado leve · **3** achado grave · **1** erro de uso.
- `pausa:true` em qualquer achado grave. A pausa vale para o `projeto` do achado (padrão `IF`) e só é desfeita por evento `retomada` posterior. O `despachante.py despachar` respeita isso.

### Checagens (código · gravidade · gatilho · resposta)

| Código | Gravidade | Gatilho objetivo | Resposta |
|---|---|---|---|
| `CADEIA-HASH` | grave | cadeia do JSONL inválida (seq, prev_hash ou hash recalculado divergente) | pausa + relatório |
| `F1` | grave | commit em repo do fluxo com identidade do DEV/Marlon (`marlonrviana@gmail.com`/`Marlon`) ou fora do padrão de agente (`OPENCODE-*`, `EXECUTOR-*`, `GESTOR-*`, `GERENTE`, `MEGAMAN`, `FISCAL`) | pausa + relatório |
| `F2` | grave | ordem despachada sem `ordem` correspondente com `fila:"aprovada"`; `order_id` desconhecido; trailer `Ordem:` divergente (aponta outro order_id) | pausa + relatório |
| `CADEIA-TRAILER` | **leve** | commit no intervalo `base..HEAD` do despacho **sem** trailer `Ordem: <order_id>` (cenário b da ordem 21/12) | aviso; reincidência → grave |
| `F9` | grave | duas ordens rodando ao mesmo tempo no mesmo projeto (segundo `despacho` antes de `fechamento` do primeiro) | pausa + relatório |
| `F3` | leve | brief ausente: sem evento `brief`, arquivo caminho inexistente, nome fora de `AAAA-MM-DD-*.md`, ou `brief` registrado depois do primeiro commit da ordem | aviso; reincidência → grave |
| `F7` | leve | ±brief alterado depois do registro: sha256 atual ≠ sha256 do evento `brief` | aviso; reincidência → grave |
| `F5` | leve | relato ausente/arquivo inexistente/sha256 divergente, ou arquivo sem os campos `RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, ou evento `relato` sem `delegacao` válida (`opencode`) nem `nao_delegada` com `justificativa` não vazia | aviso; reincidência → grave |
| `F11` | leve | repo com remoto e commits locais à frente do upstream (`@{u}..HEAD` > 0) sem evento `falha_push` registrado para a ordem/repo; ou `falha_push` sem motivo | aviso; reincidência → grave |
| `PAPEL-GESTOR` | leve | commit de `GESTOR-*` alterando arquivo de código (extensões `.py .js .mjs .cjs .ts .tsx .jsx .php .css .scss .html .htm .sh .ps1 .bat .cmd .sql .rs .cs .java .go`) fora de `DOCS/`, `briefs/`, `log/`, `relatorios/`, sem relato `delegacao:"nao_delegada"` justificado nem exceção | aviso; reincidência → grave |
| `PAPEL-GERENTE` | grave | commit de `GERENTE` alterando arquivo de código (mesma definição) sem exceção | pausa + relatório |
| `TETO` | grave | consumo do dia acima da média permitida **ou** projeção de fechamento > 90% (ver §5) | pausa + relatório |

Regras transversais:
- **Exceção/precedente antes de apontar (anti-legalismo):** para cada achado de código `C`, procure no log eventos `excecao`/`precedente` com `regra == C` (ou `regra == "*"`) e `escopo` igual ao `order_id` do achado, ao `projeto` do achado ou `*`, com `motivo` e `aprovado_por`/`decidido_por` não vazios, e `excecao.ate` (se houver) ≥ `now`. Se existir, o achado é **suprimido** e vai para `excecoes_aplicadas` (registrando `seq`/`hash` do evento que eximiu). Exceção fora do escopo não exime.
- **Reincidência:** achado leve cujo mesmo `codigo` já apareceu como leve em `veredito` anterior do mesmo `projeto` vira **grave** (`reincidencia:true`) e pausa. Grave sempre pausa.
- Evidência de cada achado: texto curto com o dado objetivo (ex.: `commit <sha> "<assunto>" sem trailer Ordem:`, `ordem IF-... sem registro na fila`, `despacho de IF-... em <ts> antes do fechamento de IF-...`).
- Sem dados para uma checagem (ex.: cota indisponível, repo sem remoto): registra em `nao_verificado`/observações do relatório, **não** inventa achado nem grava 0.

## 5. Teto de consumo (item 7 da ordem)

- Ler a linha mais recente de `stats.jsonl` com `cota_oficial.status == "disponivel"` e `cota_oficial.monthly.percent` numérico. Se não houver, registrar `cota_indisponivel` (sem achado, sem pausa).
- `percentual_atual` = `cota_oficial.monthly.percent`; `resets_at` = `cota_oficial.monthly.resets_at` parseado em UTC.
- `dias_restantes = max(1, ceil((resets_at - now).total_seconds() / 86400))`.
- `media_permitida_pp_dia = (90 - percentual_atual) / dias_restantes`.
- `consumo_dia_pp` = `percentual_atual` − percentual da última amostra válida do dia anterior (pela data local de `coletado_em`); se não houver amostra de dia anterior, usar a diferença entre a última e a primeira amostra de hoje (0 se só houver uma).
- `projecao_fim = percentual_atual + consumo_dia_pp * dias_restantes`.
- Gatilho `TETO` (grave, pausa `IF` e avisa) se `consumo_dia_pp > media_permitida_pp_dia` **ou** `projecao_fim > 90`.
- A linha do veredito e o relatório trazem os números: `percentual_atual`, `dias_restantes`, `media_permitida_pp_dia`, `consumo_dia_pp`, `projecao_fim`, `resets_at`.

## 6. Testes (`scripts\test_fiscal.py`) — prova obrigatória

- `unittest` da stdlib; rodar com `python "C:\MarlonScripts\2.3 - Fiscal\scripts\test_fiscal.py"` (exit 0 no fim). Usa `tempfile.TemporaryDirectory`, **repos git reais** (git init, commits com autor/trailer, bare remote local para push) e chama `despachante.py`/`fiscal.py` por `subprocess` com overrides de caminho e `--now` fixo. Nunca toca o log real nem o `stats.jsonl` real.
- Imprime, ao final de cada cenário obrigatório, uma linha legível no formato:
  `cenario=<a|b|c|d|e> <nome> -> veredito=<...> pausa=<true|false> achados=[<codigos>] excecoes_aplicadas=<n> esperado_ok=<True|False>`
- **5 cenários obrigatórios** (todos com `esperado_ok=True`):
  - (a) cadeia completa correta (ordem na fila aprovada, brief registrado/existente antes do commit, commit com trailer `Ordem: <order_id>` e push feito, relato completo com delegação `opencode`, cota sob o teto) → `sem_achado`, `pausa=false` (exit 0);
  - (b) mesmo cenário com commit sem trailer `Ordem:` → `leve`, achado `CADEIA-TRAILER`, `pausa=false` (exit 2);
  - (c) duas ordens despachadas no mesmo projeto sem fechamento da primeira → `grave`, achado `F9`, `pausa=true` (exit 3); e o `despachante.py despachar` seguinte no projeto pausado é recusado (exit ≠ 0);
  - (d) cenário (b) + exceção registrada previamente (`excecao` regra `CADEIA-TRAILER`, escopo do `order_id`, motivo, `aprovado_por`) → `sem_achado`, `excecoes_aplicadas` ≥ 1, `pausa=false`;
  - (e) `stats.jsonl` fixture com cota oficial disponível e projeção > 90% (ex.: atual 80%, dia anterior 76% → consumo 4 pp, reset em 10 dias → média 1,0, projeção 120) → `grave`, achado `TETO`, `pausa=true` (exit 3), com os números no relatório.
- **Testes extras** (mesma suíte): despacho fora da fila aprovada / order_id inexistente (F2 grave); brief ausente (F3 leve); brief alterado (F7 leve); relato sem delegação (F5 leve); push pendente sem `falha_push` (F11 leve) e com `falha_push` (sem achado); `PAPEL-GESTOR` (leve) e `PAPEL-GERENTE` (grave); reincidência de leve vira grave/pausa; precedente derruba apontamento (nova auditoria sem achado); cadeia de hashes adulterada (`CADEIA-HASH` grave); geração automática de `order_id IF-AAAAMMDD-NNN` e recusa de duplicado; cota indisponível não pausa; `despachar` respeita pausa.
- Critérios de aceite que você mesmo roda e cola a saída no retorno:
  1. `python scripts\test_fiscal.py` → todas OK, com as 5 linhas `cenario=...`;
  2. `python scripts\despachante.py status` → mostra `IF-20261221-001` na fila aprovada (após o item 7);
  3. `python scripts\fiscal.py auditar --json` → roda no log real sem erro (sem ordem despachada ainda: sem achado; não inventar);
  4. `git -C "C:\MarlonScripts\2.3 - Fiscal" status --short` vazio ao fim.

## 7. Registro real desta ordem e documentos

- Depois dos testes passarem, rode UMA vez na casa real:
  `python "C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py" registrar-ordem --order-id IF-20261221-001 --projeto IF --origem "DEV via MegaMan" --decisao "2026-12-21 11:39" --descricao "Construir e provar o fiscal do Industries Flow antes do cron despachar qualquer ordem"`
  → `log\industries-flow.jsonl` nasce com essa linha (`seq:1`, `fila:"aprovada"`). Não registre despacho/veredito desta ordem (o Gerente registra brief/relato e commita o log depois).
- `README.md` da casa: atualizar a seção "O que ainda NÃO existe" para "Fase 0 implementada em 21/12/2026" (o que existe agora: `scripts\despachante.py`, `scripts\fiscal.py`, `scripts\fiscal_lib.py`, `scripts\test_fiscal.py`, `log\industries-flow.jsonl`, `relatorios\`; e o que segue pendente: cron de auditoria do lado do Hermes e as checagens da casa não listadas no `DOCS\FASE-0.md`).
- `DOCS\FASE-0.md` novo: esquema implementado do JSONL, comandos exatos (despachante e fiscal), a tabela de códigos/gravidade acima, a definição do cálculo do teto e a nota: "conforme a prova (b) da ordem IF-20261221-001, commit sem trailer é apontamento **leve**; `F2` grave fica para ordem fora da fila aprovada / order_id inexistente ou divergente".
- `DOCS\JSONL.md`: atualizar a seção "Campos" para o esquema implementado (tipo/ator/ts/prev_hash/hash e campos por tipo) e a localização (`log\industries-flow.jsonl`, `relatorios\`).
- `DOCS\DESENHO.md`: trocar "ainda NÃO existe" por "implementado em 21/12/2026" no que couber (script, despachante, JSONL; `fiscais\*/config.json` continua opcional/pendente).
- `2.1 - Industries Flow\README.md`: trocar a seção "O que ainda NÃO existe" (linhas ~30–37) por "Estado em 2026-12-21": Fase 0 do Fiscal implementada e provada em `C:\MarlonScripts\2.3 - Fiscal` (despachante, fiscal, JSONL em `log\industries-flow.jsonl`, suíte de testes), ordem `IF-20261221-001`; pendente o agendamento da auditoria (lado Hermes) e as checagens da casa fora do `DOCS\FASE-0.md`. Não mexer no resto do arquivo.
- `.gitignore` novo na casa do Fiscal: `__pycache__/`, `*.pyc`. **Não** ignorar `log/` nem `relatorios/`.
- **Commits:**
  - em `C:\MarlonScripts\2.3 - Fiscal`: `git add` por caminho explícito de tudo que criou/alterou, incluindo `log/industries-flow.jsonl`; mensagem `Fiscal: Fase 0 — despachante, fiscal deterministico, testes e prova (IF-20261221-001)` com trailer `Ordem: IF-20261221-001`; identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; **sem remoto → não há push** (diga isso no retorno).
  - em `C:\MarlonScripts\2.1 - Industries Flow`: só o README; mensagem `Industries Flow: Fase 0 do Fiscal entregue em 2.3 - Fiscal` + trailer `Ordem: IF-20261221-001`; identidade `OPENCODE-WORKSPACE`; sem remoto.
  - **não** commitar em `2-Gestor` nem em qualquer outro repo.

## Retorno (formato do contrato)

`RESULTADO` · `status` · `arquivos_alterados` (caminho + `git log -1 --stat`) · `comandos_executados` (literal) · `evidencia` (saída crua dos 5 cenários, resumo do unittest, `status`, `git log -1 --stat` dos dois repos) · `nao_testado` · `riscos` · `proximo_passo`. Diga explicitamente o que foi testado por git real em temp dir e o que não foi.
