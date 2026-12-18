# Revisão somente-leitura — regras vigentes do Gerente e dos Gestores

## Contexto já verificado (não re-investigue)

- Workspace: `C:\MarlonScripts\2-Gestor` (repo git). Todos os caminhos abaixo são relativos a ele.
- A ordem do Marlon (via MegaMan, 17/12 madrugada) é **REVISÃO SOMENTE DE LEITURA**:
  não altere regras, não crie cron job, não crie projeto, não mexa no site.
- **Nesta execução é PROIBIDO**: editar/criar/apagar qualquer arquivo do repo (código, doc ou brief),
  rodar `git add`/`commit`/`push`, rodar deploy, criar cron job. Só ler e resumir.

## Tarefa (escopo único)

Ler os arquivos listados e devolver um resumo fiel, em português, com referência `arquivo:linha`,
do que as regras vigentes mandam hoje. É insumo para um relato do Gerente ao Marlon — não é para
você propor regras novas nem alterar nada.

Arquivos a ler (relativos a `C:\MarlonScripts\2-Gestor`):
1. `Definições Oficiais Manuais/Dos GERENTES.md`
2. `Definições Oficiais Manuais/Principais Regras e Princípios.md`
3. `DOCS/08-GERENTE/REGRAS.md`
4. `DOCS/07-GESTORES.md`
5. `DOCS/08-GERENTE/PARA-O-MARLON.md`
6. `DOCS/08-GERENTE/LISTA-DE-PEDIDOS.md`
7. `DOCS/08-GERENTE/PAINEL-DE-GESTORES.md`
8. `DOCS/08-GERENTE/PARA-GESTORES.md` (só o bloco mais recente / as ~50 linhas finais)
9. `DOCS/06-PERGUNTAS.md` (só o que está em aberto — liste as pendentes, sem copiar texto longo)

## O que devolver (máximo 70 linhas, texto simples)

A) Regras do GERENTE: bullets curtos, cada um com `arquivo:linha`.
B) Regras do GESTOR: bullets curtos, cada um com `arquivo:linha`.
C) Delegação ao OpenCode: como se briefa, Plan mode, o que não é delegável.
D) Evidência/medição: o que conta como prova; o que não vale.
E) Limites de gasto e de publicação; o que exige aprovação do Marlon; proibições.
F) Existe menção a: cron/repetição, orçamento/teto de tokens/custo, kill switch/pausar,
   kanban/fila entre perfis, registro de decisões, matar projeto que não vende? Responda
   sim/não com `arquivo:linha` para cada um.
G) Contradições ou repetições entre os arquivos.

## Contrato de retorno (além do resumo)

RESULTADO / status / arquivos_alterados (deve dizer "nenhum") / comandos_executados /
evidencia / nao_testado / riscos / proximo_passo
