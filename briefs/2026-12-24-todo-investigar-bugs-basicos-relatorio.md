# IF-20261224-013 — Tarefa no Tech Finder: investigar bugs da função básica (relato)

## RESULTADO

CONCLUÍDO — criada UMA tarefa na lista Tech Finder (`list_10223478-4cda-4383-8447-9fc7d68c5700`, nome `💹 🧑🏻‍💻 Tech Finder`) do MacroHard Todo oficial no HostGator (`https://techfinder.dev.br/macrohard-dav/mht`): id `task_4efd3b2c-f748-4473-95c3-8394407192f4`, título literal `🐛 Investigar com o MegaMan como minimizar bugs da função básica (painel ao vivo)`, `completed=false`, `updatedBy=agent:opencode`, `createdAt=1798135861846`. Antes não havia tarefa aberta equivalente (a próxima, `task_fc2df008…` "Painel: Quero saber quais os erros que estão acontecendo", é pedido de painel de erros, não a investigação). Releitura do servidor (`data.json`, 817 tarefas) confirma 1 ocorrência exata do título, lista com 46 tarefas abertas (eram 45), 0 tarefas antigas alteradas ou removidas. A investigação em si não foi executada (fora do escopo). Nenhum repo de código mudou.

## status

CONCLUIDO — escopo único entregue e provado pela releitura do WebDAV oficial; nada fora do escopo tocado.

## arquivos_alterados

- Dado externo (WebDAV HostGator, `MacroHardTodo/data.json`): +1 tarefa na lista Tech Finder (`task_4efd3b2c-f748-4473-95c3-8394407192f4`); nenhuma outra tarefa ou lista alterada.
- `2-Gestor/briefs/2026-12-24-todo-investigar-bugs-basicos.md` (brief, commit `7bd7d34`, GESTOR-IF).
- `2-Gestor/briefs/2026-12-24-todo-investigar-bugs-basicos-relatorio.md` (este relato, commit GESTOR-IF próprio).
- `2.3 - Fiscal`: log e relatório desta ordem (commit próprio).
- `MacroHard-Todo`: sem alteração em repo (entrega só no WebDAV).

## comandos_executados

- `python scripts/despachante.py registrar-ordem --projeto P-16 --origem "DEV via MegaMan" --decisao "NMarlon 2026-12-24 11:36 (posicao 20.9218)" --descricao "todo-investigar-bugs-basicos: ..." --ator megaman` → `IF-20261224-013`.
- `python scripts/despachante.py despachar --order IF-20261224-013 --repo "C:/MarlonScripts/2-Gestor" --repo "C:/MarlonScripts/2.3 - Fiscal" --gestor GESTOR-P16 --ator megaman`.
- `python scripts/despachante.py brief --order IF-20261224-013 --arquivo ".../briefs/2026-12-24-todo-investigar-bugs-basicos.md" --ator gestor`.
- `bash scripts/commit-agent.sh GESTOR-IF -m "brief: IF-20261224-013 ..." -m "Ordem: IF-20261224-013" -- briefs/2026-12-24-todo-investigar-bugs-basicos.md` → `7bd7d34`; push `a50a2a3..7bd7d34`.
- `scripts/oc-brief.ps1 -Dir "C:/MarlonScripts/2-Gestor" -Brief ".../briefs/2026-12-24-todo-investigar-bugs-basicos.md" -LogPath ".../logs/oc-20261224-if-20261224-013-todo-bugs.log" -Detach -TimeoutSec 900` → pid 16780; log `exit=0` (tentativas=2).
- OpenCode (delegado): carregou credenciais do arquivo local em runtime (sem imprimir), leu `todo tasks --list list_10223478-… --json`, conferiu ausência de equivalente, rodou `todo add "🐛 Investigar com o MegaMan como minimizar bugs da função básica (painel ao vivo)" --list list_10223478-… --json --agent agent:opencode`, releu CLI e `GET` do `data.json`.
- Gestor/MegaMan: releitura independente por `GET` autenticado do `data.json` (script scratch `if013_verify.py`) e comparação por id com o snapshot anterior (`if013-tasks-antes.json`).

## evidencia

- Servidor (GET `https://techfinder.dev.br/macrohard-dav/mht/MacroHardTodo/data.json`, HTTP 200, 531.218 bytes): lista `list_10223478-4cda-4383-8447-9fc7d68c5700` = `💹 🧑🏻‍💻 Tech Finder`; tarefas na lista = 46 (todas abertas; 45 antes); correspondências exatas do título na lista = 1 e no arquivo inteiro (817 tarefas) = 1; título com 86 bytes UTF-8, sha256-12 `a71e54997f77`.
- Tarefa nova: `task_4efd3b2c-f748-4473-95c3-8394407192f4`, `completed=false`, `listId=list_10223478-4cda-4383-8447-9fc7d68c5700`, `updatedBy=agent:opencode`, `createdAt=1798135861846`.
- Comparação por id antes(45)→depois(46): `missing=[]`, `changed=[]`, `added=['task_4efd3b2c-f748-4473-95c3-8394407192f4']`.
- Log do executor `2-Gestor/logs/oc-20261224-if-20261224-013-todo-bugs.log`: `[oc-brief] modelo_usado=opencode-go/deepseek-v4.1-flash exit=0`; saída do OpenCode mostra `data.json exact matches: 1` e `second CLI read: 46 exact matches: 1`.
- Segredo: 0 ocorrências do valor da senha (lido em runtime) no brief e no log do OpenCode.
- `git status` do `MacroHard-Todo` vazio; nenhum commit de código nesta ordem.

## nao_testado

- Não abri o app desktop MacroHard Todo para conferir a renderização da lista; a prova é o `data.json` e o CLI oficiais no servidor HostGator (o WebDAV local encerrado e o Microsoft To Do não foram usados, por regra).
- Não executei a investigação pedida na tarefa (a ordem só manda criá-la).

## riscos

- O modelo free `opencode/deepseek-v4.1-flash-free` respondeu "Free usage limit reached" na 1ª tentativa; o `oc-brief` caiu para `opencode-go/deepseek-v4.1-flash` (tentativas=2, exit 0), consumo pago mínimo.
- Tarefa próxima existente (`task_fc2df008…`, "Painel: Quero saber quais os erros que estão acontecendo") foi mantida intacta; não é duplicata, mas o tema é vizinho.

## proximo_passo

- MegaMan/Fiscal: auditar esta ordem e fechar; a tarefa fica aberta na lista Tech Finder para a investigação com o MegaMan quando for ordenada.

## Delegacao

- **OpenCode (delegado):** leitura da lista, checagem de duplicata, criação via `todo add` e releitura (CLI + `data.json`) — provado pelo log `exit=0`, pelo `updatedBy=agent:opencode` e pela saída da releitura.
- **Gestor/MegaMan (não delegado):** registro/despacho/brief no despachante, releitura independente do servidor, relato e fechamento — atos de contrato e verificação do gestor.

## Onde está registrado

- Brief: `2-Gestor/briefs/2026-12-24-todo-investigar-bugs-basicos.md` (evento brief no despachante).
- Log do executor: `2-Gestor/logs/oc-20261224-if-20261224-013-todo-bugs.log` (exit 0).
- Servidor: `https://techfinder.dev.br/macrohard-dav/mht/MacroHardTodo/data.json` — lista `list_10223478-4cda-4383-8447-9fc7d68c5700`, tarefa `task_4efd3b2c-f748-4473-95c3-8394407192f4`.

Ordem: IF-20261224-013
