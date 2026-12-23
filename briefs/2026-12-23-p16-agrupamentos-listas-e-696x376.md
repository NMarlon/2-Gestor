# Brief 2026-12-23 (4) — P-16: agrupamentos de listas no MacroHard Todo e explicacao 696 x 376

**Ordem:** IF-20261223-006 · fila aprovada (origem DEV via MegaMan; aprovacao NMarlon 2026-12-23 09:07, capturas + texto; fila posicao 19.5) · **projeto:** P-16 · **Gestor:** GESTOR-P16.
**Repos do despacho:** `C:\MarlonScripts\2-Gestor` (brief, relato, cadernos) e `C:\MarlonScripts\MacroHard-Todo` (caderno `docs/GESTOR.md`).
**Autoridades:** esta ordem; `C:\MarlonScripts\2-Gestor\AGENTS.md`; `C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md`; `docs/GESTOR.md` do P-16.

## CONTEXTO JA VERIFICADO (nao re-investigue)

- **Microsoft To Do (conta `marlonrviana@gmail.com`, com "r"), medido hoje por `/me/todo/lists/delta` paginado (2 paginas, `truncated=False`):** 65 listas, **696 abertas**, **301 concluidas** (997 tarefas).
- **Grupos no Microsoft: NAO existem na API.** O delta devolve so `@odata.etag, displayName, id, isOwner, isShared, wellknownListName` (zero campo de grupo/pasta); `/me/outlook/taskGroups` e `/me/outlook/taskFolders` respondem 400 "Resource not found". Os grupos vistos nas capturas vivem so no app Microsoft To Do; a ordem de agrupamento vem das capturas + nomes completos das listas.
- **MacroHard Todo oficial (HostGator `https://techfinder.dev.br/macrohard-dav/mht`, CLI oficial `todo` 0.4.2), medido hoje:** 67 listas, **685 abertas**, **128 concluidas** (813 tarefas), 0 grupos.
- **O MacroHard SUPORTA grupos de listas** no modelo (`TaskGroup` + `TaskList.groupId` em `packages/core/src/domain/model.ts`; `DB.groups`), e o CLI oficial tem `todo groups`, `todo group add <nome> --confirm` e `todo list add <nome> --group <id> --confirm`.
- **Lacuna medida no CLI oficial:** nao existe comando para (a) atribuir uma lista JA existente a um grupo (o `--group` so vale no `list add` de lista nova) nem (b) mover/renomear/apagar grupo. O MCP do mesmo pacote so expoe `todo_list_groups` e `todo_create_group`.
- **Pareamento (criterio lista + titulo normalizado, multiconjunto):** das 696 abertas do Microsoft, **678 existem abertas** no MacroHard, **18 existem CONCLUIDAS** (divergencia: 18 itens da lista `🎒 Coisas pra o CTM`), **0 faltantes**. As 685 abertas do MacroHard = 678 pareadas + **7 extras sem par no Microsoft** (6 em `👨‍🏫 Distrito 48B POR6` criadas pela IF-20261223-003 + `👞 Engraxar o sapato` em `📆 Planejamento Semanal`).
- **O "376" que o DEV viu:** o app deste PC (`%APPDATA%\com.macrohardtodo.app\todo-data.json`) tem exatamente **376 abertas / 128 concluidas / 40 listas** e `settings.webdavUrl` = `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht` (**WebDAV local**, nao HostGator), `lastSyncAt` de 02:17 de hoje. Ou seja: 376 e a foto do WebDAV local, anterior a correcao IF-20261223-005 (que elevou o HostGator para 685 abertas).

## ESCOPO UNICO

### Tarefa 1 — Agrupamentos

Recriar no MacroHard HostGator os agrupamentos do Microsoft To Do das capturas de 2026-12-23, com os nomes COMPLETOS das listas (as capturas truncam):

| Grupo | Listas (nome completo medido) |
|---|---|
| Idas e voltas | 🎒 Coisas pra o CTM (18), 🏠Volta do CTM (9) |
| Tarefas Horários determinados | 🌄 Horário Matinal |
| Projetos | 🌌Inteligence, life ans beauty (study) (3), 🖼 VisionBoard (18), 🧠 3D Brain - Blog |
| Informativos | Convidar pra o Casamento (2), ❓️ Perguntas De Sabedoria (13), 📲Projeto (Portifolio) - Diário min by min, 🔬 Engenharia da Inteligência (e MegaIA) (48), 🖥 Scriptures Link (4), 🧠 Neurologia (3), 🚯 Mentality personal (2), 🎖 Mind personal (3), 🖌🎨🎹🎮🧰 Hobbies (4), 🎹  🎶 Músicas praticar piano (2), 📺Filmes à assistir (60), 📺Filmes com Mãzinhas e família (15), 💹Ideias para Ganhar Pão (1), 🎯 Metas (todas) (2), 🎢Lista de Projetos à Fazer (portifólio) (5), 💸 Devendo (6), 🆘 Planos (1), 📔 Livro das intelectualidades, 🧧🎑 Poesias e Histórias soltas, 🔍 💭 Estudo e Pesquisas (2), 🛂 Feedbacks (12), 🏭Ideias pra ganhar money (1), 📓Pro Diário (3), Projetos (1), 🛠️ RUN AI (Secundários) (1) |

Caminho aprovado: criar os 4 grupos (`todo group add "<nome>" --confirm`) e, como o CLI oficial nao tem comando de atribuir lista existente a grupo, aplicar o `groupId` nas listas existentes via `data.json` do HostGator SO com leitura/escrita ETag condicional (If-Match), backup antes, mudando APENAS `groupId` das listas do plano (nada apagado, nada concluido, nenhuma tarefa tocada), e reler para provar. Se a escrita condicional falhar, parar e relatar o bloqueio exato com evidencia.

### Tarefa 2 — Diferenca 696 x 376 (explicacao, sem escrita nova)

Medido hoje: Microsoft 696 abertas; MacroHard HostGator 685 abertas; app do PC 376 abertas (WebDAV local). Explicar numero a numero no relato (678 pareadas + 18 divergentes concluidas no MH + 0 faltantes; 685 = 678 + 7 extras; 696 = 678 + 18; 376 e o app local de antes da correcao) e dizer o que o DEV precisa fazer para ver igual no aparelho (reabrir/sincronizar o app; o app do PC aponta para o local — decisao dele, nao mudar sem ordem).

## O que NAO se faz (limites)

- Nao apagar, concluir ou alterar nada no Microsoft To Do (so leitura).
- Nao apagar listas/tarefas/grupos no MacroHard; so criar grupos e atribuir listas.
- Nao tocar no WebDAV local (`127.0.0.1:8789`, Tailscale `:8445`, autostart) nem no `todo-data.json` do app.
- Nao editar `data.json` cru para nada alem de `groupId` das listas do plano.
- Nao criar as 186 concluidas restantes nem resolver divergencias sem ordem.
- Segredo nunca em brief, relato, log ou commit (a senha fica so no arquivo local de scratch).

## Criterio de aceite

1. `todo groups --json` no HostGator mostra os 4 grupos com os nomes aprovados.
2. Releitura do `data.json` mostra cada lista do plano com o `groupId` do seu grupo; listas fora do plano sem `groupId` inalterado; 0 tarefas alteradas (contagens 685 abertas / 128 concluidas iguais antes e depois).
3. O plano lista cada uma das 29 listas com o nome completo e o grupo, e nenhuma lista foi criada/apagada.
4. O relato traz as contagens dos tres lados (Microsoft, HostGator, app local) e a conta fechada do 696 x 376.
5. Commit com trailer `Ordem: IF-20261223-006` em cada repo tocado e push onde houver remoto.

## Contrato de retorno

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo / Onde esta registrado` + `Ordem: IF-20261223-006`.
