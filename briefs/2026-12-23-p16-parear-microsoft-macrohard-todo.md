# Brief 2026-12-23 (2) — P-16: parear todas as tarefas do Microsoft To Do com o MacroHard Todo

**Ordem:** IF-20261223-004 · fila aprovada (origem DEV via MegaMan; aprovação do NMarlon 2026-12-23 00:59, áudio; posição 18 da fila) · **projeto:** P-16 · **Gestor:** GESTOR-P16.
**Repos do despacho:** `C:\MarlonScripts\2-Gestor` (brief, relato, cadernos) e `C:\MarlonScripts\MacroHard-Todo` (caderno `docs/GESTOR.md`; nenhum código nesta ordem).
**Autoridades:** esta ordem; `C:\MarlonScripts\2-Gestor\AGENTS.md`; `C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md`; `docs/GESTOR.md` do P-16.

## Contexto já verificado (não re-investigue)

- **Microsoft To Do** (conta `marlonrviana@gmail.com`, com "r"): inventário completo lido pelo Graph em 2026-12-23: **38 listas** (`/me/todo/lists`, paginado, `truncated=False`; os caminhos legados `/me/outlook/taskFolders` e `taskGroups` respondem `400 Resource not found` nesta conta, então 38 é a leitura completa da API atual), **369 tarefas abertas** e **133 concluídas**. O acesso é o token DPAPI já existente do projeto Agendador To Do (P-08, `todo_core.py`).
- **MacroHard Todo oficial**: WebDAV HostGator `https://techfinder.dev.br/macrohard-dav/mht` (usuário `marlon`, senha em arquivo local fora do repo). Inventário pelo CLI oficial `todo` 0.4.2: **39 listas**, **376 tarefas**.
- Nomes das listas coincidem dos dois lados; 364 tarefas abertas do Microsoft já estão no MacroHard pelo critério lista + título normalizado.
- **5 faltantes** (todas em `👨‍🏫 Distrito 48B POR6`), sem vencimento, lembrete, notas, recorrência ou importância alta; as 11 tarefas que já existem no MacroHard com emoji prefixado (criadas na IF-20261223-003) aparecem como SO-MH porque o título normalizado difere do original. A lista exata das 5 está em `pair-plan.json` (scratch) e no relato.

## Escopo único

Parear as 5 tarefas faltantes na lista `👨‍🏫 Distrito 48B POR6` do MacroHard HostGator, usando o CLI oficial `todo`, sem duplicar as 364 já presentes; depois reler os dois lados e provar faltantes = 0 no critério lista + título normalizado.

## O que NÃO se faz (limites da ordem)

- Não apagar, não concluir e não alterar nada no Microsoft To Do (só leitura).
- Não apagar tarefas no MacroHard; não mesclar `📆 Planejamento Semanal` com `📆 Planejamento Semanal (AGENDAR)` (decisão do NMarlon).
- Não mexer no WebDAV local nem no autostart local (pendências do NMarlon).
- Nunca push no upstream oficial `lei-ctyh/MacroHardTodo`; push só em `origin` (`NMarlon/MacroHard-Todo`).
- Segredos nunca em brief, relato, log ou commit.

## Criterio de aceite

1. Dry-run com contagens por lista antes de aplicar (já medido: 5 faltantes, 1 lista afetada).
2. Após aplicar, releitura do MacroHard HostGator: faltantes = 0 pelo critério de identidade; nenhuma duplicada criada (contagem de títulos normalizados por lista igual antes/depois + criadas).
3. Microsoft To Do recontado: 369 abertas / 133 concluídas (nada alterado).
4. Divergências listadas no relato (11 hoje), sem resolução no chute.
5. Campos não preserváveis listados por tipo e quantidade (hoje: 0 para as 5 criadas).
6. Delegação certificada: quem fez o quê, logs, commits com trailer, push.

## Contrato de retorno (9 campos)

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo / Onde está registrado` + `Ordem: IF-20261223-004` no texto.
`Onde está registrado: briefs/2026-12-23-p16-parear-microsoft-macrohard-todo.md` (este brief) e `docs/GESTOR.md` no repo P-16.
