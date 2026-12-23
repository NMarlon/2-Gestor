# Brief · IF-20261223-001 · Escopo por ordem no Fiscal (correção estrutural do F2)

**order_id:** `IF-20261223-001`
**Origem:** DEV via MegaMan (plano aprovado em 2026-12-23, veredito seq 106 da IF-20261222-001)
**Executor:** OpenCode
**Repos despachados:** `C:\MarlonScripts\2.3 - Fiscal` (código + testes), `C:\MarlonScripts\2-Gestor` (docs de aprendizado)

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- A ordem IF-20261222-001 ficou aberta ~20 h; IF-20261222-002..008 commitaram nos mesmos repos no
  intervalo `base..HEAD` do despacho dela, cada uma com trailer `Ordem:` próprio e veredito próprio
  (seq 62..102, sem pausa). No fechamento, o Fiscal apontou 41× F2 grave ("trailer Ordem: divergente")
  para a IF-20261222-001 → veredito seq 106 grave, pausa=true. É falso positivo estrutural.
- O F2 é gerado em `2.3 - Fiscal/scripts/fiscal.py`, função `auditar()`, laço `for oid in ordens_em_escopo`
  → `commits_da_ordem` → `elif oid not in vals_nao_vazios:` (trailer divergente).
- Suíte: `python scripts/test_fiscal.py` (38 testes, ~5-6 min).
- Aprendizado existente: `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md` E-069 (já descreve o mecanismo e
  propõe a correção). Este trabalho COMPLEMENTA o E-069, não duplica.

## ESCOPO (único)

Implementar **escopo por ordem** na auditoria do Fiscal: ao auditar/fechar uma ordem, um commit de
OUTRA ordem que já está fechada, tem trailer `Ordem: <outro order_id>` próprio e tem veredito
registrado no log NÃO conta como F2 da ordem auditada. Ele deve ser registrado como **fora de
escopo / coberto** com evidência (order_id de origem, seq do veredito), em lista separada
(ex.: `fora_de_escopo` no evento `veredito` e no relatório `.md`).

### Não enfraquecer F2 (obrigatório continuar apontando)

- Commit sem trailer `Ordem:` → `CADEIA-TRAILER` (leve), como hoje. NÃO mudar.
- Commit com `Ordem:` vazio → igual a hoje.
- Commit com trailer de ordem que NÃO está fechada (sem evento `fechamento`/sem veredito) → F2 grave.
- Commit com trailer de uma ordem fechada MAS sem veredito registrado no log para essa ordem → F2 grave.
- Commit com trailer de ordem desconhecida no log (não registrada) → F2 grave.
- Commit sem trailer nenhum → continua não sendo F2 (é CADEIA-TRAILER) e continua no escopo da ordem.

### Regra exata sugerida (implemente de forma equivalente, determinística)

Para cada commit de `commits_da_ordem` da ordem auditada `oid`, com `vals_nao_vazios` de trailers:

1. Se `oid in vals_nao_vazios` → nada (como hoje).
2. Sem trailer → CADEIA-TRAILER (como hoje).
3. Se todos os trailers não vazios são de OUTRA ordem (nenhum é `oid`), para cada `outro`:
   - `outro` tem evento `ordem` no log? senão → F2.
   - `outro` tem evento `fechamento`? senão → F2.
   - `outro` tem evento `veredito` com `order_id == outro`? senão → F2.
   - `outro` está fechada (`mapa` do despachante/`fechamento`) e tem veredito → NÃO é F2: registrar
     em `fora_de_escopo` com `{sha, repo, assunto, order_id_origem, veredito_seq, veredito_ts, veredito_gravidade}`.
   - Se um commit tem vários trailers de ordens diferentes: basta um deles sem cobertura para F2; os
     cobertos vão para `fora_de_escopo`.
4. A ordem auditada em si nunca entra em `fora_de_escopo`.

Não filtrar por data/intervalo: o critério é a cadeia (trailer + fechamento + veredito), que é
determinística e auditável. Não ignore commit de ordem aberta nem de ordem sem veredito.

### Também

- O relatório `.md` (função `escrever_relatorio`/`imprimir_resultado`) deve listar a seção
  "Fora de escopo (cobertos por veredito próprio)" quando houver itens, com sha curto, order_id de
  origem e seq/gravidade do veredito.
- Manter `--json` com a chave nova `fora_de_escopo`.
- Não tocar em outras checagens (F1, F3, F5, F7, F9, F11, TETO, MODELO, PAPEL-*).

## TESTES (em `2.3 - Fiscal/scripts/test_fiscal.py`)

Adicione testes no padrão do arquivo (`unittest`, `setUp` com `tempfile`, helpers
`fazer_paths`/`chamar_despachante`/`chamar_fiscal`/`commit_arquivo`):

1. **Ordem longeva + commits de ordens fechadas com veredito:** criar ordem A, despachar, brief,
   commit; criar ordem B (outro order_id), despachar no mesmo repo, brief, commit com trailer de B,
   relato e `fechar --order B` (gera veredito de B); depois commit de A e fechar A → o veredito de A
   NÃO tem F2 pelo commit de B e o evento traz `fora_de_escopo` com a origem B e o seq do veredito de B.
2. **Commit sem trailer continua apontando:** commit sem `Ordem:` na ordem A → `CADEIA-TRAILER` presente.
3. **Commit com trailer de ordem sem veredito continua F2:** ordem C registrada/despachada e com
   commit, mas SEM fechar/veredito, dentro do intervalo de A → F2 grave presente para A.
4. (se simples) **Trailer de ordem desconhecida → F2.**

Não altere testes existentes. A suíte inteira tem de passar verde (38 existentes + novos).

## PROIBIDO

- Tocar no site principal Tech Finder ou em outro projeto.
- Reabrir/reauditar a IF-20261222-001, duplicar order_id, criar ordem nova dentro desta.
- Reescrever histórico git, `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`.
- Editar o JSONL real (`log/industries-flow.jsonl`) à mão.
- Editar este brief depois de registrado (F7).
- Commitar como autor Marlon/DEV: use identidade de executor (`OPENCODE-*`).

## CRITÉRIO DE ACEITE

- `python scripts/test_fiscal.py` verde (todos os testes, antigos e novos).
- Cenário 1 sem F2; cenários 2-3 com o achado esperado.
- Commit em `2.3 - Fiscal` com trailer `Ordem: IF-20261223-001`.
- `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`: complementar o E-069 (ex.: seção
  "Correção aplicada (IF-20261223-001)") dizendo que o escopo por ordem foi implementado no Fiscal,
  com o critério (trailer + fechamento + veredito) e o que continua apontando. NÃO criar E-070
  duplicando o mesmo mecanismo. Commit em `2-Gestor` com trailer.

## CONTRATO DE RETORNO

Responda no fim com: RESULTADO, status, arquivos_alterados, comandos_executados, evidencia
(números da suíte: quantos testes, ok), nao_testado, riscos, proximo_passo, Onde está registrado.
Diga explicitamente quantos F2 o cenário 1 deixou de gerar e o seq do veredito de B.

Todo commit desta ordem leva em linha própria:

```
Ordem: IF-20261223-001
```
