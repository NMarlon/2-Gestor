# Brief 2026-12-23 (5) — P-16: script de agrupamento de listas e reconciliacao 696x376

**Ordem:** IF-20261223-006 · fila aprovada (origem DEV via MegaMan; aprovacao NMarlon 2026-12-23 09:07) · **projeto:** P-16 · **Gestor:** GESTOR-P16.
**Repo do despacho para este brief:** nenhum commit seu; voce escreve SO em scratch (`C:\Users\Marlon\AppData\Local\hermes\cache\scratch`), que nao e repo git.
**Autoridades:** a ordem IF-20261223-006; este brief.

## ESCOPO UNICO

Escrever UM script Python em `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\apply_groups.py` que:

1. **Le o plano de agrupamento** de `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\groups-plan.json` (formato abaixo) e o `data.json` vivo do HostGator via WebDAV (mesmo mecanismo do `apply_pairing_full.py` ja existente em scratch: URL/usuario/senha de `p16-hostgator-secrets.txt`, nunca impressos).
2. **Dry-run por padrao:** imprime por lista o grupo atual -> grupo novo, o total de listas do plano, quantas ja estao certas, quantas mudam e quais nomes do plano NAO existem no destino; grava `groups-dry-run.json`. NAO escreve no servidor.
3. **`--apply` (so com o flag):** faz GET do `data.json` com o ETag, backup do corpo em `groups-backup-<timestamp>.json`, altera SOMENTE o campo `groupId` das listas do plano (e `updatedAt`/`updatedBy` como o app faz: `updatedBy` = `agent:hermes-p16`), e faz PUT condicional `If-Match: <etag>`. Em `412` re-get e refaz o plano uma vez (rebase so do `groupId`); em segunda falha, aborta com erro claro. Grava `groups-apply.json` com cada acao (lista, id, grupo antigo, grupo novo, ok/erro) e relê o `data.json` para conferir (groupId por lista, contagem de tarefas antes/depois, abertas/concluidas antes/depois).
4. **Grupos:** os grupos sao criados pelo Gestor com o CLI oficial (`todo group add "<nome>" --confirm`) e os ids chegam ao script por `groups-plan.json` (campo opcional `id` de cada grupo) ou por `--groups-from-cli` (o script chama `todo groups --json` e casa por nome). Se um grupo do plano nao existir nem no `data.json` nem no CLI, o script para com erro claro (nao inventa id nem cria objeto cru). NAO apaga nem renomeia grupo existente.
5. **Idempotente:** segunda rodada deve dizer 0 mudancas.
6. **Nunca:** apagar lista/tarefa/grupo, concluir tarefa, mexer em tarefa, mudar nome de lista, tocar no WebDAV local.

## Formato de `groups-plan.json` (o Gestor grava antes)

```json
{"grupos": [
  {"nome": "Idas e voltas", "listas": ["🎒 Coisas pra o CTM", "🏠Volta do CTM"]},
  {"nome": "Tarefas Horários determinados", "listas": ["🌄 Horário Matinal"]}
]}
```
Os nomes das listas sao exatos (inclusive emoji); casar por nome normalizado (NFC, casefold, espacos) e reportar ambiguidade (mais de uma lista com o mesmo nome) como erro, sem escolher.

## Requisitos tecnicos

- Python 3 stdlib apenas (mesmo estilo do `apply_pairing_full.py`); sem dependencias novas.
- O PUT precisa mandar o documento INTEIRO como veio (so o groupId muda), preservando `settings`, `deviceId`, anexos e demais campos.
- Modo de teste: aceitar `--data-file <caminho>` para rodar contra uma COPIA local (ex.: `hostgator-data-snapshot-20261223b.json`) sem rede; prove o dry-run e o apply nessa copia antes de qualquer coisa real.
- `python -m py_compile` limpo.
- Nada de segredo em codigo, log ou saida.

## Criterio de aceite

1. `python apply_groups.py --data-file <copia>` roda dry-run e apply na copia: antes/depois com o `groupId` so nas listas do plano, contagens de tarefas inalteradas, segunda rodada 0 mudancas.
2. `--dry-run` contra o HostGator (sem escrita) imprime o plano e o arquivo `groups-dry-run.json`.
3. `py_compile` ok.
4. Devolva: caminho do script, resumo do dry-run e do apply na copia, e os limites.

## Contrato de retorno

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo / Onde esta registrado` + `Ordem: IF-20261223-006`.
