# 2026-12-02 · P-02 · BUILD: restaurar cabeçalho perdido em DOCS/ERRORS_LEARNINGS.md

MODO: BUILD. Correção pontual de documentação, um arquivo, um commit. Nada além disto.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

O commit `e505f44` (SAC/SQLAlchemy) removeu, por acidente de edição, o cabeçalho da
seção anterior em `DOCS/ERRORS_LEARNINGS.md`. O corpo dela (linhas 184–189 atuais,
sobre `position:fixed`/DPR 1.1) ficou órfão logo abaixo da seção nova do Smart App
Control, sem título. O texto do cabeçalho original está recuperável em
`git show HEAD~1:DOCS/ERRORS_LEARNINGS.md`.

## ESCOPO ÚNICO

1. Reinserir, entre o fim da seção "Smart App Control bloqueia `_result_cy.pyd` do
   SQLAlchemy" e a linha que começa com `- Com escala de tela 110%`, o cabeçalho
   exato que existia antes:
   `## Screenshot de elemento \`position:fixed\` no CDP com DPR 1.1`
   (mesmo texto do `HEAD~1`).
2. Commit com `git -c user.name="OPENCODE-P02" -c user.email="p02@2gestor.local" commit`,
   caminho explícito `DOCS/ERRORS_LEARNINGS.md`.

## PROIBIDO

- Qualquer outra alteração no arquivo ou no repo. `git add -A`, `--amend`, push.
- Tocar em `.scan_pass2_done`.

## CRITÉRIO DE ACEITE

- `git diff HEAD~1 -- DOCS/ERRORS_LEARNINGS.md` mostra: seção SAC **adicionada** e o
  cabeçalho antigo `## Screenshot de elemento ...` **preservado** (só o diff das
  linhas novas do SAC aparece como adição).
- `grep -n "Screenshot de elemento" DOCS/ERRORS_LEARNINGS.md` → 1 ocorrência.
- `git status --short` → só `?? .scan_pass2_done`; autor `OPENCODE-P02`.

## CONTRATO DE RETORNO

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo`,
com a saída real do `git diff` e do `grep`.
