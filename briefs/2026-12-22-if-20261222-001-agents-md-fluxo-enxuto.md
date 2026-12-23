# Brief · IF-20261222-001 · AGENTS.md do 2-Gestor com o fluxo enxuto

**Data:** 2026-12-22 · **Ordem:** `IF-20261222-001` (retomada) · **Projeto:** IF
**Escopo único:** editar **somente** `C:\MarlonScripts\2-Gestor\AGENTS.md`.
**Trailer obrigatório no commit:** linha própria `Ordem: IF-20261222-001`.
**Identidade do commit:** `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

A norma nova foi aprovada pelo DEV (2026-12-21 23:49–23:50) e já está vigente em
`C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md`/`MAPA.md`/`RESUMO-1-PAGINA.md` (commits `5cd2933`,
`1c10f8f`). Não releia esses arquivos nem os questione; aplique o texto literal abaixo.

Canal normal: `DEV ↔ MegaMan → Gestor do projeto → OpenCode`. O MegaMan despacha direto ao gestor
do projeto; projeto sem gestor: criar gestor ou mandar direto ao OpenCode via sessão do projeto.
O Gerente fica fora do caminho normal e só entra em exceção (gestor travado, quebra de regra,
conflito entre projetos). Toda sessão lê primeiro o `RESUMO-1-PAGINA.md` da pasta central.

## EDIÇÃO 1 — bloco de abertura (após o título)

Troque exatamente:

```text
Canal real (`Definições Oficiais Manuais/Dos GERENTES.md`, seção 1):
`DEV ↔ MegaMan ↔ Gerente → Gestores → OpenCode`. O **MegaMan** repassa as ordens do
DEV e certifica; não cuida dos Gestores. Quem cuida dos Gestores são **as sessões do
Hermes** (o Gerente). O Gerente distribui as ordens aprovadas pelo despachante; o
Gestor briefa o OpenCode (Executor). O **fiscal** é script determinístico, fora da
hierarquia; mede e aponta, não absolve nem corrige Gestor.
```

por:

```text
Canal normal (`Definições Oficiais Manuais/Dos GERENTES.md`, seção 1, com emenda
operacional de 2026-12-22): `DEV ↔ MegaMan → Gestor do projeto → OpenCode`. O
**MegaMan** despacha direto ao gestor do projeto; projeto sem gestor: criar gestor
ou mandar direto ao OpenCode via sessão do projeto. Quem cuida dos Gestores são as
**sessões do Hermes**; o gestor delega ao OpenCode (Executor) tudo que for
delegável. O **Gerente** fica **fora do caminho normal** e só entra em **exceção**
(gestor travado, quebra de regra, conflito entre projetos). O **fiscal** é script
determinístico, fora da hierarquia; mede e aponta, não absolve nem corrige Gestor.
Toda sessão lê primeiro `C:\MarlonScripts\2.1 - Industries Flow\RESUMO-1-PAGINA.md`;
as docs completas só sob demanda.
```

## EDIÇÃO 2 — bullet do papel Gerente

Troque exatamente:

```text
- **Gerente:** é **roteador, cobrador e escalador** — distribui aos Gestores as
  ordens aprovadas pelo despachante, cobra por exceção, **cobra e corrige o Gestor
  quando ele faz algo de errado (inclusive violação leve apontada pelo fiscal)** e
  escala ao DEV via MegaMan.
```

por:

```text
- **Gerente:** só em **exceção** (gestor travado, quebra de regra, conflito entre
  projetos): **cobra e corrige o Gestor** quando ele faz algo de errado (inclusive
  violação leve apontada pelo fiscal) e **escala ao DEV via MegaMan**.
```

## EDIÇÃO 3 — bullet do papel Gestor (acrescentar ao fim do bullet existente)

No bullet `- **Gestor (Hermes, um por projeto):** ...`, acrescente ao final, antes do
ponto final da última frase:

```text
 Recebe a ordem direto do MegaMan, registra o `order_id` no Fiscal por script e executa o
 brief (a ordem é o brief), sem reescrever a ordem.
```

(Se preferir, reescreva o bullet inteiro preservando o texto atual e anexando essa frase.)

## PROIBIDO

- Tocar em qualquer outro arquivo (nada de DOCS/, briefs/, scripts/, definições).
- `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push`.
- Registrar/alterar eventos no despachante ou no log do Fiscal.
- Editar este brief.

## CRITÉRIO DE ACEITE

1. `git -C "C:/MarlonScripts/2-Gestor" diff --stat` mostra **só** `AGENTS.md`.
2. Um commit `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261222-001` em linha própria.
3. `git status --short` limpo no repo (fora ignorados).
4. `grep -n "MegaMan ↔ Gerente" AGENTS.md` não acha nada; `grep -n "MegaMan → Gestor" AGENTS.md` acha.

## CONTRATO DE RETORNO

```text
RESULTADO:
status:
arquivos_alterados:
comandos_executados:
evidencia:            (git diff --stat, git log -1 --format, git status)
nao_testado:
riscos:
proximo_passo:
commits:              (hash + autor + trailer)
```
