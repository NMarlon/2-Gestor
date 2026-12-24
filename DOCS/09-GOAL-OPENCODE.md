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

## Acionamento com coleira (IF-20261224-015)

### Como acionar de verdade (OpenCode v2.4.2)

O `/goal` é comando da sessão do OpenCode. Pela API do servidor
(`opencode-cli.exe api ...`, servidor de fundo em `http://127.0.0.1:28894`):

- Disparar/atualizar: `opencode-cli.exe api POST /api/session/<session_id>/command`
  com corpo `{"name":"goal","text":"<objective>"}`.
- `pause` / `resume` / `clear`: o mesmo comando com `text` igual a `pause` /
  `resume` / `clear`.
- Sessão nova: `opencode-cli.exe api POST /api/session` com
  `{"title":"...","location":{"directory":"<dir>"}}`.

O goal fica gravado no `opencode.db`, tabela `kv`, chave
`plugin:...opencode.goal:session:<session_id>`, com `objective`, `status`
(`active`/`paused`/`complete`) e `maxRounds` (padrão 50). Conferir sempre em
somente leitura (`mode=ro`). O objetivo é limitado a **4.000 caracteres**; texto
vazio devolve `Usage: /goal <objective> | pause | resume | clear` e nada é criado.

### Coleira obrigatória (texto do goal em inglês)

Todo goal disparado por gestor leva, escritos no próprio texto do objetivo:

1. **Objetivo** claro, em inglês.
2. **Condições de aceitação verificáveis**, extraídas do plano aprovado.
3. **Teto explícito** de tempo e/ou tokens que **respeite o teto de consumo vigente**:
   hoje o teto temporário é **110% mensal** (`excecao` TETO seq 356, escopo IF,
   aprovada por NMarlon em 2026-12-24 09:49, válida até 2027-01-01T02:59:59Z).
   O gestor lê o consumo antes de disparar com `python scripts/fiscal.py teto --json`
   (`percentual_atual`, `projecao_fim`, `excecoes_teto`); o cap não pode exceder a
   margem até o teto.
4. **Condição de parada explícita**: aceite cumprido, teto atingido, ou bug/novidade
   → parar e replanejar.

**Goal sem aceite ou sem teto não se dispara.**

### Conferência com evidência

O gestor confere o resultado **na fonte** — commits com trailer `Ordem: <order_id>`,
saídas de testes, arquivos, logs e a chave do goal no `kv` do `opencode.db`
(somente leitura) — e registra no relato. A palavra do OpenCode (texto final) é
hipótese, nunca prova; critério de aceite do goal só vale com evidência medida pelo
gestor. O `/goal` não substitui o plano aprovado nem a auditoria do Fiscal.

### Exemplos com coleira

Bem-formado (inglês; objetivo + acceptance criteria + cap citando o teto vigente +
stop condition):

```text
/goal Create the file goal-proof.txt in the session directory containing exactly OK.
Acceptance criteria: the file exists and its content is OK.
Cap: stop after at most 1 minute of work or 3000 tokens, whichever comes first; this cap respects the current monthly consumption ceiling of 110% (temporary exception, fiscal seq 356).
Stop condition: stop and report when the acceptance criteria are met, the cap is reached, or any bug/blocker appears.
```

Malformado (recusar e reformular — falta acceptance criteria e falta cap/teto):

```text
/goal Fix the deploy bug
```

Também se recusa goal só com aceite (sem teto) ou só com teto (sem aceite). Nenhum
dos casos pode deixar goal ativo no `kv`.

## Onde mora

Este arquivo é o lugar canônico. `00-INDICE.md` (rota rápida) e
`C:\MarlonScripts\2.1 - Industries Flow\RESUMO-1-PAGINA.md` apenas apontam para cá.

## Nota de fronteira

`SOUL.md` e `AGENTS.md` de perfil continuam podendo ser editados **só via OpenCode
delegado pelo gestor**, nunca pela ferramenta do Hermes Agent. Esta regra não muda
com o `/goal`.
