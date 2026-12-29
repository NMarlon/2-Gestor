# Correção curta (IF-20261228-009, rede de segurança 23:59) — estado de ledger "aguardando decisão" (ESCALADA DÚVIDA libera a vaga também no ledger)

**Contexto (não re-investigue):** o NMarlon decidiu que ordem aguardando decisão dele libera a vaga (regra do "sem tempo morto"). O `motor/flow.db` já tem a 009 em `ESCALADA` com lane livre (`retomar_para=EXECUTANDO`), mas o **ledger** não sabe: `ledger.ordem_aberta` / `despachante.ordem_em_execucao` só olham `despacho` sem `fechamento`, então o motor responde `"ordem em execucao: IF-20261228-009"` e `despachante.py despachar --order IF-20261228-010` recusa (`ja existe ordem em execucao no projeto IF ... uma ordem por vez`). Precisa de um evento de ledger para "aguardando decisão" e da transição de volta. **Não** mexa em fiscal, não reescreva o ledger, não mexa nos eventos já gravados, não mexa no flow.db.

**Repos/arquivos (use caminhos absolutos; 2 repos distintos, 2 commits):**
- `C:/MarlonScripts/2.1 - Industries Flow/` — `motor/ledger.py`, `motor/ESPEC.md`, novo teste `motor/testes/test_fase11_aguardando_decisao.py`
- `C:/MarlonScripts/2.3 - Fiscal/` — `scripts/despachante.py`, novo teste `scripts/test_despachante_aguardando_decisao.py`

## 1. `motor/ledger.py`
- Constante/helper novo:
  ```python
  EVENTOS_ESTADO_DECISAO = ("aguardando_decisao", "decisao", "fechamento")

  def em_aguardando_decisao(eventos, order_id) -> bool:
      """True se o ultimo evento de estado da ordem e 'aguardando_decisao'
      (sem 'decisao' nem 'fechamento' posterior)."""
  ```
  (varra os eventos da ordem com `seq`; compare o tipo do maior seq; sem eventos de estado → False).
- `ordem_aberta(eventos)`: na varredura final, `if fechamentos.get(oid, 0) <= dseq and not em_aguardando_decisao(eventos, oid): return oid`.
- Atualize o docstring do módulo citando os dois eventos novos.

## 2. `2.3 - Fiscal/scripts/despachante.py`
- Novo helper (mesma semântica, sobre a lista de eventos):
  ```python
  def ordens_aguardando_decisao(eventos) -> set[str]
  ```
- `ordem_em_execucao(eventos, projeto)`: ignorar (`skip`) oids em `ordens_aguardando_decisao(eventos)`.
- `ordem_em_execucao_global(eventos)`: idem.
- `montar_status_dict`: depois de `if fechada: estado = "concluida"`, acrescentar `elif oid in aguardando: estado = "aguardando_decisao"` (antes do `elif pausado and despachada`); manter o campo por ordem e acrescentar no topo do dict `"aguardando_decisao": [oids com estado aguardando_decisao]`. `em_execucao` continua só com `estado == "em_execucao"`. `proxima_aprovada` não muda.
- Dois subcomandos novos no parser (padrão dos existentes, `add_override_args(p, suppress=True)`):
  - `aguardando-decisao --order <id> --motivo <texto> --ref <texto> [--ator gestor|megaman|gerente]` → `fl.append_event` tipo **`aguardando_decisao`**, resultado `"registrada"`, projeto do `achar_ordem`, extra `{"motivo": ..., "ref": ...}`. Recusar motivo vazio.
  - `decisao --order <id> --texto <texto> --autorizado-por <texto> [--ator gestor|megaman|gerente]` → `fl.append_event` tipo **`decisao`**, resultado `"registrada"`, projeto do `achar_ordem`, extra `{"texto": ..., "autorizado_por": ...}`. Recusar texto vazio.
  - `--ator` default `"gestor"`; escolhas iguais às de `brief` (`gerente`, `gestor`, `megaman`).
- Não alterar mais nada (não toque em `despachar`, `fechar`, exceção, fiscal).

## 3. Testes (obrigatório rodar e colar a saída)

**a) `2.1 - Industries Flow/motor/testes/test_fase11_aguardando_decisao.py`** (padrão de `test_fase7_prazos.py`: sem rede/subprocesso, ledger JSONL e db temporários):
1. `test_ordem_aberta_normal_continua_bloqueando` — ordem 009 com `despacho` sem `fechamento` → `ledger.ordem_aberta` devolve 009; `despachante.motivo_para_nao_despachar(...)` devolve `"ordem em execucao: IF-...-009"`. (CASO QUE TEM QUE FALHAR/BLOQUEAR.)
2. `test_ordem_aguardando_decisao_libera_vaga` — acrescente evento `aguardando_decisao` (order 009) → `ledger.ordem_aberta` None; com DB temp tendo a 010 em `APROVADA` (use `motor.estado` para criar/inserir/transitar), `agora` não-domingo e `teto_fn` OK, `motivo_para_nao_despachar` None. (CASO QUE TEM QUE PASSAR.)
3. `test_decisao_devolve_bloqueio` — acrescente evento `decisao` (009) → `ledger.ordem_aberta` volta a 009.
4. `test_fechamento_encerra_ordem` — `fechamento` (009) → None.
5. `test_aguardando_com_outra_despachada_aberta` — 009 aguardando + 010 despachada sem fechamento → `ordem_aberta` devolve 010.

**b) `2.3 - Fiscal/scripts/test_despachante_aguardando_decisao.py`** (unittest; monte o ledger com `fiscal_lib.append_event` para a cadeia de hash ficar válida; 009 aprovada→despachada, 010 aprovada; chame o despachante por `subprocess` como em `test_fiscal.py` — veja `chamar_despachante`/helpers de lá; use `--log`/`--relatorios-dir`/`--briefs-dir`/`--stats` para os temporários):
1. `test_status_antes_mostra_em_execucao_e_bloqueia` — status: `em_execucao == ["IF-...-009"]`, `proxima_aprovada == "IF-...-010"`; `despachante.py despachar --order ...010 --repo <repo temp ou . --base HEAD>` **falha** com `ja existe ordem em execucao no projeto IF`. (CASO QUE TEM QUE FALHAR.)
2. `test_aguardando_decisao_libera_e_despacha_proxima` — grave `aguardando_decisao` da 009 pelo subcomando novo → status: `em_execucao == []`, `aguardando_decisao == ["IF-...-009"]`, estado da 009 = `aguardando_decisao`, `proxima_aprovada == "IF-...-010"`; `despachar --order ...010` **passa** e grava o `despacho`; status passa a ter `em_execucao == ["IF-...-010"]`. (CASO QUE TEM QUE PASSAR.)
3. `test_decisao_volta_a_ocupar` — grave `decisao` da 009 → `ordem_em_execucao(evs,"IF")` devolve `IF-...-009` (e status não lista mais 009 em `aguardando_decisao`).

**c) Regressão (rodar e colar os totais):**
- motor (módulo a módulo, `cd "C:/MarlonScripts/2.1 - Industries Flow"`): `python -m unittest motor.testes.test_fase11_aguardando_decisao motor.testes.test_fase7_prazos motor.testes.test_fase10_ponte_fila motor.testes.test_fase2b_loop -v` (se algum dos existentes depender de ambiente e já falhar antes, registre; rode também os demais `motor.testes.test_*` em loop e diga o total).
- `cd "C:/MarlonScripts/2.3 - Fiscal/scripts" && python test_despachante_aguardando_decisao.py -v` e `python test_fiscal.py 2>&1 | tail -3`.

## 4. `motor/ESPEC.md`
- Na seção 3 (máquina de estados), perto de "ESCALADA (DÚVIDA) libera a vaga": acrescentar 3-4 linhas dizendo que **no ledger** isso é o evento `aguardando_decisao` (com `motivo`/`ref`): `ledger.ordem_aberta`, `despachante.ordem_em_execucao` e o guard do despacho pulam a ordem; `despachante.py status` mostra `aguardando_decisao`; o evento `decisao` devolve a ordem a "em execução" (volta a ocupar a vaga), sem novo order_id e sem perder despacho/brief.

## 5. Commits (identidade via commit-agent; sem push)
- 2.1 (`cd "C:/MarlonScripts/2.1 - Industries Flow"`):
  `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "feat(motor): ledger entende 'aguardando_decisao' (ESCALADA duvida libera a vaga) + testes" -m "Ordem: IF-20261228-009" -- "motor/ledger.py" "motor/ESPEC.md" "motor/testes/test_fase11_aguardando_decisao.py"`
- 2.3 (`cd "C:/MarlonScripts/2.3 - Fiscal"`):
  `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "feat(despachante): status/dispatch entendem 'aguardando_decisao' e 'decisao' + testes" -m "Ordem: IF-20261228-009" -- "scripts/despachante.py" "scripts/test_despachante_aguardando_decisao.py"`

## PROIBIDO
push; `git add -A`/`.`; tocar em `2.3 - Fiscal/log/industries-flow.jsonl`; editar eventos existentes; mexer no flow.db; tocar em outros arquivos; criar ordem/despacho no ledger real.

## RETORNO
`RESULTADO`, arquivos, comandos+saídas (totais de teste), commits (sha), `nao_testado`, `riscos`, e UMA linha `Decidir GESTOR-IF:` se precisar.
