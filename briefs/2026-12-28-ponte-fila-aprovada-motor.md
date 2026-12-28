# IF-20261228-003 — Ponte fila aprovada -> motor: item aprovado entra direto no registro; motor despacha a próxima sozinho

**order_id:** IF-20261228-003 · **Projeto:** IF · **Repos do despacho (seq 790):** `2-Gestor` (base `6ef14fc`), `2.1 - Industries Flow` (`22a5998`), `2.3 - Fiscal` (`e2cb885`).
**Origem:** fila do MegaMan posição 28 (`ponte-fila-aprovada-motor`), aprovada por NMarlon 2026-12-28 00:16 (joinha); enfileirada pelo vigia às 00:43 (`registrar-ordem`, seq 789). **Executor:** OpenCode (`OPENCODE-WORKSPACE`), trailer `Ordem: IF-20261228-003`, sem push.

## PALAVRAS DO NMARLON (letra por letra)
Aprovacao: NMarlon 2026-12-28 00:16 (joinha) na proposta do MegaMan de enfileirar depois do heartbeat (27) e do prompt visivel (27.5).
PALAVRAS DO NMARLON (literal, 2026-12-26 09:57): "cria um uma tarefa programada pra ti pra dar uma olhada de quinze em quinze minutos o que que está rolando lá e ver se está tendo algum progresso ou não. porque eu sempre olho aqui e descubro que não está indo como deveria. Então quero que você seja o vigia. desse procedimento." / "Não não é só pra avisar pra você consertar, é pra ser autônomo você eu vou colocar de volta você como sendo parte desse fluxo, ok?"
TEXTO DA TAREFA (aprovado, posição 28): "Ponte fila aprovada -> motor: hoje as ordens aprovadas moram na fila do MegaMan, fora do motor, e quem enfileira/empurra a proxima e o vigia de 15min. Correcao: tarefa aprovada entra direto no registro do motor com as palavras do NMarlon anexadas; motor despacha a proxima sozinho ao fechar a anterior, sem vigia empurrando; MegaMan fica so vigia de travamento, nao despachante. Prova viva: fechar uma ordem despacha a proxima aprovada sem intervencao do MegaMan, sem duplicar, sem janela visivel."

## Contexto já verificado (não re-investigue)

- **Hoje:** a fila aprovada mora em `2.1 - Industries Flow/fila-pendente.json` (schema em `DOCS/FILA-PENDENTE.md`: `posicao, id, titulo, projeto, order_id, aprovacao, descricao, gate`). Quem promove item -> `despachante.py registrar-ordem` é `2-Gestor/scripts/vigia_despacho.py` (tarefa Windows `IndustriesFlow-VigiaDespacho`, 5 min, `promover no maximo 1 item por tick`), ou o vigia de 15 min (esta sessão). Depois que a ordem está no ledger, o **motor já despacha sozinho** (o daemon observa o mtime do ledger e reivindica `fila:aprovada` — provado nas 28, 27.5 e 27; `motor/despachante.py::rodar_loop`).
- **Regra do promotor atual:** item promovível = `gate` vazio, `projeto`, `aprovacao`, `descricao` (ou `titulo`) preenchidos e `order_id` vazio; chamada `registrar-ordem --origem ... --descricao "[fila:<id>] <descricao>" --ator megaman`; idempotência pelo marcador `[fila:<id>]` procurado em eventos `ordem` do ledger.
- **Ledger:** `config.LOG_FISCAL`; `despachante.py` em `config.DESPACHANTE_PY` (`2.3 - Fiscal/scripts/despachante.py`); subcomando `registrar-ordem` aceita `--projeto --origem --decisao --descricao --gate --ator --order-id --log --relatorios-dir --stats --briefs-dir`. `motor/config.py` já tem `LOG_FISCAL`, `DESPACHANTE_PY`, `FISCAL_PY` e `flags_sem_janela()` (IF-20261228-002) — use nos subprocessos.
- **Fato do ledger (28/12 00:50):** único evento `ordem` sem `despacho` é `IF-20261226-016` com `gate` preenchido (pausa LinkedIn) — não é pendente despachável; único promovível de `fila-pendente.json` hoje (`20.9247 correcao-sessao-unica-cron`) já tem marcador `[fila:correcao-sessao-unica-cron]` no ledger (promovido antes; item ficou com `order_id` vazio no arquivo — a idempotência por marcador é que vale).
- **Flag do motor:** `2.1 - Industries Flow/motor/estado/ativado.flag` existe (motor ativo). `rodar_loop(..., ativo=True)`.
- **Regra 26 (oculto):** todo subprocesso de console (python via `sys.executable` sob pythonw, git...) com `creationflags=CREATE_NO_WINDOW` no Windows.

## Escopo único (só isto)

1. **Novo `2.1 - Industries Flow/motor/ponte_fila.py`** (stdlib):
   - `FILA_PADRAO = Path(__file__).resolve().parents[1] / "fila-pendente.json"`; `MARCADOR = "[fila:{id}]"`.
   - `itens_promoviveis(fila: dict) -> list[dict]` — regra do promotor atual (acima), na ordem do arquivo.
   - `promover(*, fila_path=FILA_PADRAO, log_path=config.LOG_FISCAL, despachante_py=config.DESPACHANTE_PY, ator="megaman", dry_run=False) -> dict | None`:
     1) lê fila e ledger (tolera linhas vazias/inválidas no fim);
     2) `ja_registrados` = ids com evento `ordem` cujo `descricao` contenha `[fila:<id>]`; itens com `order_id` não-vazio também não são promovíveis;
     3) **guarda de pendência:** se existe evento `ordem` do MESMO projeto sem evento `despacho` correspondente E com `gate` vazio → não promove (retorna `{"promovido": None, "motivo": "pendente registrado sem despacho"}`-like ou None — escolha consistente e documente);
     4) pega o 1º promovível não-em-`ja_registrados`; chama `[sys.executable, despachante_py, "registrar-ordem", "--projeto", projeto, "--origem", "fila aprovada (ponte do motor)", "--decisao", aprovacao, "--descricao", f"[fila:{id}] {descricao_ou_titulo}", "--ator", ator, "--log", str(log_path)]` (+ `--relatorios-dir/--stats/--briefs-dir` só se necessário para rodar em tmp), `creationflags=CREATE_NO_WINDOW` no nt, captura output, extrai `order_id` por regex `IF-\d{8}-\d{3}`; `dry_run` só reporta sem chamar.
     5) retorna `{"order_id": oid, "item_id": id, "posicao": ...}`; None quando nada a fazer. Qualquer erro de subprocess/parse → levanta `PonteErro` (o chamador loga e nunca derruba o loop).
   - CLI: `python -m motor.ponte_fila [--fila PATH] [--log PATH] [--dry-run] [--json]` (exit 0 ok, 1 erro).
2. **`motor/despachante.py`**: `import` do módulo novo; em `rodar_loop` parâmetro `ponte_intervalo: float = 10.0`; bloco novo (só com `ativo=True`) a cada `ponte_intervalo`: `try: r = ponte_fila.promover(log_path=log, ...) ; if r: _append_log(est, f"ponte: registrou {r['order_id']} (fila {r['item_id']})") except Exception: _append_log(est, f"ponte erro: {exc}")` — mesmo estilo do bloco de liveness. Nada mais muda (tick/heartbeat/liveness/retomada intactos).
3. **`2-Gestor/scripts/vigia_despacho.py`**: nova opção `--motor-flag PATH` (default `C:/MarlonScripts/2.1 - Industries Flow/motor/estado/ativado.flag`); se o arquivo existe → **não promove** (loga `skip: promocao-motor-ativo`, exit normal), segue com contadores/ociosidade. Se não existe → comportamento antigo (promove).
4. **Docs:** `2.1 - Industries Flow/DOCS/FILA-PENDENTE.md` — substituir a seção "Itens promovíveis (vigia de 5 min, `vigia_despacho.py`)" por "Itens promovíveis (ponte do motor, `motor/ponte_fila.py`)": motor promove sozinho a cada ~10 s com `--decisao` = `aprovacao` do item (palavras do NMarlon anexadas), marcador `[fila:<id>]` idempotente; vigia de 5 min não promove com o motor ativo; MegaMan/gestor só acrescentam o item aprovado (`gate` vazio, `aprovacao` literal). `motor/ESPEC.md` §23 "Ponte fila aprovada -> motor (IF-20261228-003)" (5–8 linhas). Novo `2-Gestor/DOCS/16-PONTE-FILA-APROVADA-MOTOR.md` (curto, contrato para o MegaMan) + linha em `2-Gestor/DOCS/00-INDICE.md`.
5. **Testes `2.1/motor/testes/test_fase10_ponte_fila.py`** (novos; usar `tempfile`, nunca tocar ledger/fila reais):
   - `test_promove_primeiro_e_grava_decisao_literal`: fila tmp com 1 item promovível (aprovacao com aspas/palavras literais) → `promover` → evento `ordem` novo no ledger tmp com `[fila:<id>]` na descricao, `decisao`=aprovacao, ator megaman; order id do regex.
   - `test_idempotente_nao_duplica`: rodar `promover` 2x → só 1 evento `ordem` novo (2ª retorna None/"ja registrado").
   - `test_gate_e_com_order_id_nao_promovem`; `test_pendente_sem_despacho_bloqueia` (evento ordem sem despacho e sem gate → não promove); `test_fila_vazia_none`.
   - Rodar: `python -m unittest motor.testes.test_fase10_ponte_fila -v` + suíte do motor (12 módulos + o novo) → `Ran N tests ... OK`. `2-Gestor`: `python -m unittest scripts.testes.test_vigia_despacho scripts.testes.test_cron_disparar` OK (ajustar os testes do vigia para o `--motor-flag` em tmp quando precisarem do caminho "promove").
6. **`2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`**: não mexer (não é erro novo).

## Proibido

- Tocar `motor/flow.db`, `motor/estado/*` reais, `fila-pendente.json` real, ledger real (testes sempre em tmp); rodar `despachante.py registrar-ordem` de verdade; iniciar/parar/reiniciar o daemon; mexer em tarefa agendada; push; `git add -A`/`.`/`--amend`; janela/console visível; imprimir segredo; inventar regra; mexer em `2.3 - Fiscal` (só gestor).
- Rodar `test_fiscal.py` inteiro.

## Critério de aceite (verificável)

1. `git diff --stat`: 2.1 — `motor/ponte_fila.py` (novo), `motor/despachante.py` (~+20), `motor/ESPEC.md` (+§23), `motor/testes/test_fase10_ponte_fila.py` (novo), `DOCS/FILA-PENDENTE.md`; 2-Gestor — `scripts/vigia_despacho.py`, `scripts/testes/test_vigia_despacho.py`, `DOCS/16-PONTE-FILA-APROVADA-MOTOR.md` (novo), `DOCS/00-INDICE.md`.
2. Testes colados: `test_fase10_ponte_fila` OK; suíte do motor (13 módulos) OK; `test_vigia_despacho`/`test_cron_disparar` OK.
3. `python -m motor.ponte_fila --dry-run --json` rodado no estado real (só leitura) → mostra `promovido: null` e motivo (nada promovível: item 20.9247 já registrado / 016 com gate) — colar saída.
4. Commits `OPENCODE-WORKSPACE` + trailer em cada repo tocado.

## Commits (sem push)

```
cd "C:/MarlonScripts/2.1 - Industries Flow" && bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "feat(motor): ponte fila aprovada -> motor (promove item aprovado com palavras literais; idempotente por [fila:id])" -m "Ordem: IF-20261228-003" -- motor/ponte_fila.py motor/despachante.py motor/ESPEC.md motor/testes/test_fase10_ponte_fila.py DOCS/FILA-PENDENTE.md
cd "C:/MarlonScripts/2-Gestor" && bash scripts/commit-agent.sh OPENCODE-WORKSPACE -m "feat(vigia): vigia_despacho nao promove com motor ativo (--motor-flag) + doc 16 ponte fila->motor" -m "Ordem: IF-20261228-003" -- scripts/vigia_despacho.py scripts/testes/test_vigia_despacho.py DOCS/16-PONTE-FILA-APROVADA-MOTOR.md DOCS/00-INDICE.md
```

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (testes/saída dry-run), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`. Sem pergunta aberta; se faltar decisão, UMA linha `Decidir GESTOR-IF: ...`.

Ordem: IF-20261228-003
