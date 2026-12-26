# IF-20261226-018 — Fiscal: "primeiro commit" da ordem só conta commits com trailer `Ordem: <oid>` (corrige o F3 falso positivo da 017)

**order_id:** IF-20261226-018 · **Projeto:** IF · **Repo do despacho/entrega:** `2.3 - Fiscal` (script + testes). `2-Gestor` só brief/relato; `2.1` intocado.
**Origem:** correção enfileirada pelo fluxo após o veredito 747 (grave/pausa) da IF-20261226-017 virar 752 sem_achado por exceção — o F3 era falso positivo. Seq 754 (ordem), 755 (despacho). Aprovada pela regra do fluxo (erro não pausa: enfileira correção) + precedente IF-20261223-012 (exceção seq 213) + ordem do vigia MegaMan 2026-12-26 16:43 ("corrigir na fonte (mecanismo, não só desta vez)").
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261226-018`, sem push.

## PALAVRAS DO NMARLON
Não registradas para esta ordem (correção interna do fluxo). Aprovação de origem: NMarlon 2026-12-26 09:57 ("é pra ser autônomo você eu vou colocar de volta você como sendo parte desse fluxo") via vigia.

## O bug (medido na IF-20261226-017)

- `2.3 - Fiscal/scripts/fiscal.py`: a auditoria (`fechar`) e o `pre-averiguar` calculam o "primeiro commit da ordem" pegando **todos** os commits do intervalo `base..HEAD` dos repos do despacho — inclusive commits de OUTRA ordem que caíram no intervalo (ex.: adendo `39c30b9` da IF-20261226-015, commitado às 20:14:28Z, 50 s depois do despacho da 017 que teve base às 20:13:38Z).
- Na 017: brief registrado 20:19:18Z; primeiro commit DA ordem `f1a1f5c` 21:02:59Z. O cálculo achou "primeiro commit = 39c30b9 (20:14:28Z)" → F3 "brief depois do primeiro commit" → por reincidência F3 virou grave → pausa (veredito 747). O próprio veredito lista 39c30b9 e 32e6c62 como `fora_de_escopo` (cobertos pelo veredito 738).
- Mesmo defeito no `pre-averiguar` (PLANO-NAO-REGISTRADO): `primeiro_dt` sobre `commits` sem filtrar por trailer da ordem (código perto de `primeiro_dt = None; for c in commits:` no bloco do plano, e `primeiro_commit_dt = None; for c in commits_da_ordem:` no bloco F3/F7 da auditoria; `commits_da_ordem` é montado perto de `# --- commits dos repos da ordem ---`; `fl.trailers_ordem(mensagem)` devolve a lista de valores `Ordem:`).

## Correção (só `scripts/fiscal.py` + `scripts/test_fiscal.py`)

1. **Auditoria (F3/F7):** ao calcular `primeiro_commit_dt`, considerar **somente** os commits `c` de `commits_da_ordem` cujo trailer `Ordem:` (via `fl.trailers_ordem(c["mensagem"])`) contenha o `oid` auditado. Commits do intervalo com trailer de outra ordem (ou sem trailer) **não** entram nesse cálculo. Se nenhum commit da ordem no intervalo → `primeiro_commit_dt = None` (o código já trata: não dispara F3 de brief-depois; nada novo). Manter `fora_de_escopo`/F2/CADEIA-TRAILER/F1/F11/F12/F5 exatamente como estão.
2. **`pre-averiguar` (PLANO-NAO-REGISTRADO):** idem no `primeiro_dt`/`primeiro_sha`: só commits do intervalo cujo `fl.trailers_ordem` contém `order_id`. `commits_com_trailer` continua como está. Se nenhum commit da ordem → `primeiro_dt is None` (o branch já existe: "sem commit no intervalo do despacho … nao verificado").
3. Não mudar a regra de reincidência, nem os códigos/gravidades, nem nenhum outro comportamento/doc.
4. **Teste de regressão em `scripts/test_fiscal.py`** (usar os helpers já existentes: `fazer_paths`, `init_repo_com_remote`, `registrar_ordem`, `chamar_despachante`, `commit_arquivo`, `conteudo_relato`, `run_cli` etc.):
   - Cenário 1 (caso da 017): ordem `X` registrada e despachada (base) → commit com trailer `Ordem: <outra ordem>` (ex.: `IF-20261222-102`) ANTES do brief (simula adendo da ordem anterior) → brief de `X` → commit com trailer `Ordem: X` → relato → `fechar` → veredito de `X` **sem** F3 (e sem outro achado novo). `pre-averiguar --order X --json` → `brief_antes_do_primeiro_commit: true` e sem PLANO-NAO-REGISTRADO.
   - Cenário 2 (controle): commit com trailer `Ordem: X` ANTES do brief → F3 leve presente (comportamento atual preservado).
   - Rodar: `cd "C:/MarlonScripts/2.3 - Fiscal" && python -m unittest scripts.test_fiscal -v` → tudo OK (colar `Ran N tests` / `OK`; antes da mudança, ver o baseline). Se a suíte toda demorar >4 min, rodar só as classes afetadas + as de escopo (`EscopoPorOrdemTest`, `PlanoPreAveriguacaoTest`, `FiscalFase0Test`) e dizer o que rodou.

## Verificação (colar no relato)

- `git -C "C:/MarlonScripts/2.3 - Fiscal" diff --stat` = só `scripts/fiscal.py` e `scripts/test_fiscal.py`.
- `python -m py_compile scripts/fiscal.py` exit 0.
- Saída dos testes (cenários 1 e 2).
- `git show --stat HEAD` = os 2 arquivos; `git log -1 --format='%h %an <%ae>%n%B'` com trailer.

## Commit (sem push)

```
cd "C:/MarlonScripts/2.3 - Fiscal"
bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "fix(fiscal): primeiro commit da ordem so conta commits com trailer Ordem: <oid> (corrige F3/plano falso positivo da 017)" -m "Ordem: IF-20261226-018" -- scripts/fiscal.py scripts/test_fiscal.py
```

## Proibido

- Tocar `motor/`, `despachante.py`, `fiscal_lib.py`, docs, `2-Gestor`/`2.1` (só relato/brief do gestor); rodar `fechar`/`pre-averiguar`/auditoria contra o log real (`--log` sempre apontando para tmp nos testes); push; `git add -A`/`.`; amend; janela/console visível; imprimir segredo; inventar regra.
- Se o texto citado não bater com o código (linhas diferentes), localize pelo nome (`primeiro_commit_dt`, `primeiro_dt`, `trailers_ordem`) e siga a intenção; se algo divergir muito, relate antes de mudar.

## Critério de aceite

1. `fiscal.py`: `primeiro_commit_dt` (F3/F7) e `primeiro_dt` (pre-averiguar) só consideram commits com trailer `Ordem:` da ordem auditada; resto intacto.
2. Testes cenários 1 e 2 passando; suíte verde (colada).
3. Commit em 2.3 `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-018`, 2 arquivos.
4. Sem mudança em mais nada.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; o que rodou e o que não rodou. Decisão: linha final `Decidir ...`/`Validar ...`.

Ordem: IF-20261226-018
