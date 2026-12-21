# Proposta ao DEV — Opção 2A: registro no despachante antes do primeiro commit em repo compartilhado

**Ordem:** `IF-20261221-004` (Fase 2 do plano aprovado da `IF-20261221-003`).
**Autoria:** Gerente (`manager-developer-hermes`), a partir da decisão do plano do gestor P-13 em
`briefs/2026-12-21-p13-plano-correcao-f2.md` (seção 2, opção 2A).
**Status:** **PROPOSTA — nada foi aplicado.** `AGENTS.md` e `DOCS/07-GESTORES.md` estão
intocados; a regra vigente continua a mesma. Mudança em `AGENTS.md` exige aprovação prévia e
por escrito do DEV/Marlon sobre o texto exato (`DOCS/08-GERENTE/REGRAS.md` §15; precedente Q-053).
**Data:** 2026-12-21.

## O que se propõe

Em repo compartilhado (`2-Gestor`), só se commita com trailer `Ordem: <order_id>` de ordem
**registrada e despachada** no despachante **antes do primeiro commit**. Ordem direta do DEV via
MegaMan também passa por registro prévio: o Gerente registra (`registrar-ordem --origem "DEV via
MegaMan"`) e despacha com `--repo 2-Gestor --base <sha>` antes de o Gestor commitar; sem isso, o
Gestor não commita no `2-Gestor` (aguarda, ou o Gerente registra exceção prévia).

Os scripts `registrar-ordem`/`despachar` já existem — **não há mudança de script**.
Alternativas rejeitadas no plano: **2B** (exceção prévia de escopo `IF`/`*`, exime demais e
enfraquece o controle), **2C** (mudar `fiscal.py` para aceitar trailer textual, abre brecha
estrutural e exige brief de código), **2D** (subsumida por 2A).

## Texto proposto 1 — `AGENTS.md`, bloco de commit (após a linha 106, lista de regras de commit)

Texto exato a inserir como novo item da lista que hoje termina em
"push que falha é relatado na hora; `push --force` proibido.":

```text
- Em repo compartilhado (`2-Gestor`), só se commita com trailer `Ordem: <order_id>` de ordem
  **registrada e despachada** no despachante antes do primeiro commit. Ordem direta do DEV via
  MegaMan também passa por registro prévio (Gerente registra com `registrar-ordem --origem
  "DEV via MegaMan"` e despacha com `--repo 2-Gestor --base <sha>`); sem isso, o Gestor não
  commita no `2-Gestor` — aguarda, ou o Gerente registra exceção prévia. Nunca usar trailer
  `sem order_id` em repo compartilhado.
```

## Texto proposto 2 — `DOCS/07-GESTORES.md`, seção "A camada acima: Gerente"

Texto exato a acrescentar como novo item na lista "O que muda para o gestor, na prática",
logo após o item que hoje termina em "Ordem aprovada uma vez executa sem nova aprovação,
dentro das janelas e tetos.":

```text
- **Commit em repo compartilhado (`2-Gestor`) exige registro prévio:** só se commita com
  trailer `Ordem: <order_id>` de ordem registrada e despachada no despachante antes do
  primeiro commit. Ordem direta do DEV via MegaMan também é registrada antes
  (`registrar-ordem --origem "DEV via MegaMan"` + `despachar --repo 2-Gestor --base <sha>`);
  sem registro, o gestor não commita no `2-Gestor` (aguarda ou pede exceção prévia ao
  Gerente). Nunca usar trailer `sem order_id` em repo compartilhado.
```

## Texto proposto 3 — `DOCS/06-PERGUNTAS.md`, Q-055 (resolução na opção c)

A Q-055 (`P-13 · Ordem direta do DEV via MegaMan (21/12/2026) sem order_id no despachante`)
está aberta com default **(a)** (`sem order_id`), que conflita com o F2 do fiscal. Proposta de
resolução: **opção (c)** — "ordens diretas futuras sem `order_id` não são despachadas até haver
registro no despachante". Texto proposto para fechar a Q-055:

```text
**Resolução proposta (opção c):** ordens diretas futuras sem `order_id` não são despachadas
até haver registro no despachante (ordem registrada e despachada antes do primeiro commit).
Vale o mesmo para repo compartilhado: nunca usar trailer `sem order_id`; a `excecao` já
registrada cobre apenas os 3 commits históricos do P-13 (escopo IF-20261221-002). Pendente
de aprovação por escrito do DEV.
```

**Por que não foi resolvida nesta ordem:** a opção (c) é parte da mesma mudança de regra da
2A e altera o tratamento de ordens diretas futuras (hoje o default (a) registra a exceção).
Enquanto o DEV não aprovar por escrito, a Q-055 permanece aberta com o default (a) vigente e
apenas registra a proposta (feito pelo `GESTOR-P13` em `DOCS/06-PERGUNTAS.md`, sem mudar o
default).

## Aprovação pedida ao DEV

Aprovar ou recusar, por escrito, os três textos acima (itens 1, 2 e 3). Aprovados, o Gerente
aplica `AGENTS.md` e `DOCS/07-GESTORES.md` em commit próprio com trailer de ordem registrada e
o `GESTOR-P13` fecha a Q-055 na opção (c). Recusados, a regra vigente permanece e a Q-055
segue com o default (a), com a divergência F2 documentada em E-063.
