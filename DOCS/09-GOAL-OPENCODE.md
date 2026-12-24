# 09 — `/goal` do OpenCode (autorização e uso pelos gestores)

> Documento canônico (ordem `IF-20261224-012`). Onde houver dúvida sobre `/goal`,
> vale este arquivo; os demais documentos só apontam para cá, sem duplicar a regra.

## Autorização

O gestor pode usar o `/goal` do OpenCode **durante a execução de uma ordem**,
**depois** de o plano escrito estar aprovado. O `/goal` é ferramenta de execução,
não de decisão.

## Sintaxe real verificada (OpenCode v2.4.2, 2026-12-24)

Conferido no binário instalado `C:\Users\Marlon\AppData\Local\Programs\ai.opencode.desktop\resources\opencode-cli.exe`
(`opencode-cli.exe --version` → `opencode v2.4.2`; strings do próprio binário):

- Comando embutido: `/goal <objective>` · `/goal pause` · `/goal resume` · `/goal clear`
  (`Usage: /goal <objective> | pause | resume | clear`; descrição: "keep working until an objective is met [pause|resume|clear]").
- É digitado no prompt da sessão do OpenCode (TUI). O objetivo é um texto único,
  limitado a **4.000 caracteres**; o padrão interno é **50 rodadas** (`maxRounds`).
- **Não existe flag nativa** de tempo ou de tokens: o teto e a condição de parada
  vão escritos no próprio texto do objetivo.
- Não confundir com o tool `ProposeGoal` (goal proposto pelo modelo): o `/goal`
  digitado pelo usuário não depende da configuração `modelProposedGoals`.

## Regras de um `/goal` bem-formado

1. **Meta escrita em inglês** — o texto do objetivo/goal é em inglês; este documento
   e o relato continuam em português.
2. **Condições de aceitação explícitas e verificáveis**, extraídas do plano escrito
   aprovado; não inventadas no goal.
3. **Teto explícito de tempo e/ou de tokens** (escrito no texto do objetivo).
4. **Condição de parada explícita**: parar ao cumprir o aceite, ao atingir o teto,
   ou ao encontrar bug/novidade — parar e replanejar.

## Limites de autoridade

- O `/goal` **não substitui** o plano escrito aprovado antes da execução
  (decisão do NMarlon em 2026-12-24 09:34: planejar antes sempre; bug ou novidade =
  parar e replanejar).
- O `/goal` **não amplia escopo**, **não autoriza mudar regra** e **não substitui a
  auditoria do Fiscal**.
- As condições de aceitação **vêm do plano aprovado**; se o plano não as define, o
  gestor não as inventa no goal — devolve ao plano.

## Exemplo bem-formado (aceito)

```text
/goal Objective: implement the approved change in repo X per approved plan IF-YYYYMMDD-NNN.
Acceptance criteria: (1) file A contains section B; (2) command C exits 0; (3) commit has trailer Ordem: IF-YYYYMMDD-NNN.
Cap: stop after at most 30 minutes of work or 120k tokens, whichever comes first.
Stop condition: stop and report for replanning when the acceptance criteria are met, the cap is reached, or any bug/unexpected blocker appears. Do not expand scope beyond the approved plan.
```

## Exemplo malformado (recusar e reformular)

```text
/goal Fix the deploy bug
```

Recusado/reformulado antes de rodar: falta a meta em inglês, faltam **condições de
aceitação** verificáveis extraídas do plano aprovado, falta **teto** de tempo/tokens e
falta **condição de parada**. Um goal sem aceite **ou** sem teto não se aceita.

## Onde mora

Este arquivo é o lugar canônico. `00-INDICE.md` (rota rápida) e
`C:\MarlonScripts\2.1 - Industries Flow\RESUMO-1-PAGINA.md` apenas apontam para cá.

## Nota de fronteira

`SOUL.md` e `AGENTS.md` de perfil continuam podendo ser editados **só via OpenCode
delegado pelo gestor**, nunca pela ferramenta do Hermes Agent. Esta regra não muda
com o `/goal`.
