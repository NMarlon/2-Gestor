# IF-20261224-013 — Tarefa no Tech Finder (MacroHard Todo): investigar bugs da função básica (brief)

- **order_id:** IF-20261224-013
- **Projeto:** P-16 (MacroHard Todo)
- **Origem:** DEV via MegaMan (posição 20.9218 da fila, aprovada por NMarlon em 2026-12-24 11:36)
- **Repos do despacho:** `C:\MarlonScripts\2-Gestor`, `C:\MarlonScripts\2.3 - Fiscal`
- **Executor:** OpenCode (delegado) para ler/criar/reler a tarefa no WebDAV; gestor/MegaMan confere na fonte, relata e fecha.

## Plano escrito (curto, antes de executar)

1. OpenCode carrega as credenciais em runtime do arquivo local `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\p16-hostgator-secrets.txt` (chaves `MHT_WEBDAV_URL`, `MHT_WEBDAV_USER`, `MHT_WEBDAV_PASS`; remover `\r`; mapear para `TODO_WEBDAV_URL`, `TODO_WEBDAV_USER`, `TODO_WEBDAV_PASSWORD`; usar `TODO_AGENT_ID=agent:opencode`). **Nunca imprimir nem gravar o segredo.**
2. Lista alvo: **Tech Finder** do MacroHard Todo oficial no HostGator — `list_10223478-4cda-4383-8447-9fc7d68c5700` (nome literal `💹 🧑🏻‍💻 Tech Finder`), lida com `todo tasks --list <id> --json`. **Somente o WebDAV oficial `https://techfinder.dev.br/macrohard-dav/mht`; nunca o WebDAV local encerrado, nunca Microsoft To Do.**
3. Antes de criar, conferir se já existe tarefa **aberta** equivalente (investigar com o MegaMan / minimizar bugs da função básica / painel ao vivo). Se existir equivalente, **não criar** e reportar id + título literal da existente.
4. Se não existir, criar UMA tarefa com o título literal (regra do NMarlon: tarefa adicionada pelo MegaMan começa com emoji que simboliza a tarefa):
   `🐛 Investigar com o MegaMan como minimizar bugs da função básica (painel ao vivo)`
   via `todo add "<titulo>" --list <id> --json --agent agent:opencode` (título entre aspas; é só criar, não executar a investigação).
5. Reler a lista do servidor (`todo tasks --list <id> --json` e/ou `GET` do `data.json`) e reportar: id, título literal, nome/id da lista, `completed=false`, e contagem de tarefas antes/depois (45 → 46).
6. Sem alteração em repo do projeto: se não houver mudança em repo, o executor não commita nada e diz isso; este brief e o relato ficam no 2-Gestor (GESTOR-IF).

## Contexto já verificado (não re-investigue)

- Lista Tech Finder existe no servidor com id `list_10223478-4cda-4383-8447-9fc7d68c5700`; 45 tarefas abertas lidas em 2026-12-24 15:0x (CLI oficial `todo`).
- Não há tarefa aberta equivalente; existe uma tarefa próxima (`task_fc2df008-c7fc-4016-a437-63d422b222a9`, "Painel: Quero saber quais os erros que estão acontecendo"), que é pedido de painel de erros e **não** é a investigação pedida; não confundir.
- O CLI oficial `todo` está em `C:\Users\Marlon\AppData\Local\hermes\tools\node-26.12.1-win32-x64\todo` e no PATH; `todo add` aceita `--list`, `--json`, `--agent`.
- Endpoint oficial do MacroHard Todo: `https://techfinder.dev.br/macrohard-dav/mht` (usuário `marlon`; segredo lido do arquivo local, nunca em brief/relato/commit).

## Escopo único

Garantir que exista **uma** tarefa aberta na lista Tech Finder com o título acima (criando se faltar) e provar pela releitura do servidor. Não executar a investigação, não criar lista, não alterar outras tarefas.

## Proibido

- Usar WebDAV local ou Microsoft To Do; tocar em qualquer outra lista/tarefa; concluir, apagar ou editar tarefas existentes.
- Imprimir senha/credencial em log, brief, relato ou commit; gravar segredo em repo.
- Escrever código ou alterar arquivos de repo (a entrega é só o dado no WebDAV).
- Editar este brief depois de registrado.

## Critério de aceite (verificável)

- Releitura do servidor mostra exatamente 1 tarefa com o título literal na lista `list_10223478-4cda-4383-8447-9fc7d68c5700`, `completed=false`, com `id` `task_...`; total de tarefas da lista 46 (era 45); nenhuma outra tarefa alterada.
- Idempotência: segunda checagem encontra a tarefa e 0 a criar.
- Evidência: saída do `todo add` (`ok=true`, `uploaded=true`, `data.id`), releitura do CLI e do `data.json`, contagens antes/depois.

## Contrato de retorno

Resposta curta: id e título literal criado (ou existente), lista, contagens antes/depois, comando usado e confirmação de releitura; sem segredo. Bloqueio: parar e relatar, não improvisar.

Ordem: IF-20261224-013
