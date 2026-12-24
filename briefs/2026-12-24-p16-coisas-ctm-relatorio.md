# IF-20261224-008 — lista `🎒 Coisas pra o CTM` com as 18 tarefas abertas no WebDAV oficial (relato)

## RESULTADO

CONCLUÍDO. A lista oficial `🎒 Coisas pra o CTM` (`list_56c3f2b3-7316-47fe-809a-0bbc6c396c9e`, grupo `Idas e voltas` `group_16498964-51ec-4fee-9ad6-376a04d2db93`) no WebDAV HostGator `https://techfinder.dev.br/macrohard-dav/mht` está com **18 tarefas, 18 abertas (`completed=false`), 0 concluídas**, os 18 títulos esperados presentes, 0 divergências. O estado pedido (as 18 desmarcadas pelo NMarlon no app do PC em 23/12 23:20 BRT, `updatedAt` 2026-12-24T02:20:40Z–02:20:54Z, `updatedBy` `dev_846662bc-e625-4206-acee-49e6f50a2db0`) **já tinha subido ao HostGator no sync da IF-20261224-005** (06:30Z); esta ordem conferiu e garantiu o estado de forma idempotente, sem escrever nada (0 ações). OpenCode delegado (`opencode/deepseek-v4.1-flash-free`, exit 0) escreveu e rodou `verificar_coisas_ctm.py` pelo CLI oficial `todo` 0.4.2; o Gestor mediu de forma independente (GET HTTPS autenticado + CLI + espelho Microsoft To Do + app do PC). Contagens globais inalteradas: 69 listas / 816 tarefas / 4 grupos, sha256/ETag do documento idêntico antes e depois (`e309005284c414254bf2e24e512af6e1a03232f99589799b70613539b8e03c51`, 530.829 B).

## status

CONCLUIDO — lista oficial com 18/18 tarefas abertas, 0 divergências, 0 escritas; estado estável (sha256 do documento inalterado); prazo sábado 26/12 de manhã atendido.

## arquivos_alterados

- `C:\MarlonScripts\MacroHard-Todo`: `docs/GESTOR.md` (Estado + seção "Ordem IF-20261224-008"), commit `e26ce52014cb470cf5f91d75e51ecfb2e4f9f01c` (`GESTOR-P16 <p16@2gestor.local>`, trailer `Ordem: IF-20261224-008`), push `origin master` ok.
- `C:\MarlonScripts\2-Gestor`: `briefs/2026-12-24-p16-coisas-ctm.md` (novo, sha256 `0e321569d2394a7d96038acb17996c59315eb0f5174d1d1844c029821bc57d4a`), `briefs/2026-12-24-p16-coisas-ctm-relatorio.md` (este), `DOCS/04-TAREFAS.md` (T-P16-005), commit `GESTOR-P16` com trailer `Ordem: IF-20261224-008`, push `origin master` ok.
- Evidência (fora de repo): `C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\cache\scratch\p16-ev-coisas-ctm-20261224\` — `verificar_coisas_ctm.py` (29.409 B, OpenCode), `check.json` (25.619 B, OpenCode), `gestor-medicao.json` (Gestor).
- Log OpenCode: `C:\MarlonScripts\2-Gestor\logs\oc-20261224-p16-coisas-ctm.log` (exit 0).
- Não tocado: HostGator `data.json` (sem escrita; sha256 igual), outras listas/tarefas, Microsoft To Do (só leitura), `todo-data.json`, WebDAV local, app instalado, autostart, código do `MacroHard-Todo`, `2.3 - Fiscal`/JSONL, credenciais; nenhum segredo impresso.

## comandos_executados

- GESTOR-P16: `python scripts/despachante.py brief --order IF-20261224-008 --arquivo "C:\MarlonScripts\2-Gestor\briefs\2026-12-24-p16-coisas-ctm.md" --ator gestor` (exit 0, seq 353, 10:41:57Z); `oc-brief.ps1 -Dir C:\MarlonScripts\MacroHard-Todo -Brief ... -LogPath logs\oc-20261224-p16-coisas-ctm.log -Detach` (exit 0; `opencode/deepseek-v4.1-flash-free`, exit 0); GET HTTPS autenticado `MacroHardTodo/data.json` (urllib + Basic, senha lida em runtime, User-Agent navegador); `todo tasks --list list_56c3f2b3-... --json` (CLI 0.4.2); leitura ao vivo do Microsoft To Do via `todo_core` (P-08, somente leitura); diff JSON app × HostGator; `commit-agent.sh`/`git -c user.name=GESTOR-P16`; `git push origin master` (2-Gestor e MacroHard-Todo).
- OpenCode: `python -m py_compile verificar_coisas_ctm.py` (OK); `python verificar_coisas_ctm.py --dry-run` (exit 0); `python verificar_coisas_ctm.py` (exit 0, 0 ações) e 2ª execução (exit 0, 0 ações, idempotente).

## evidencia

- Brief registrado antes de qualquer commit: evento `brief` seq 353, 2026-12-24T10:41:57Z, sha256 `0e321569…` (`despachante.py brief`).
- HostGator (GET autenticado, 2026-12-24 ~10:52Z): HTTP 200, 530.829 B, sha256 = ETag `e309005284c414254bf2e24e512af6e1a03232f99589799b70613539b8e03c51`; 69 listas / 816 tarefas / 4 grupos; lista `list_56c3f2b3-…` com 18 tarefas, 18 abertas, 0 concluídas; `updatedAt` 1798078840164–1798078854292 (02:20:40–54Z), `updatedBy` `dev_846662bc-e625-4206-acee-49e6f50a2db0`; `settings.webdavUrl` = HostGator, `lastSyncAt` 1798106425268 (10:00:25Z); diff contra snapshot do gestor de 10:30Z = 0 tarefas (816 IDs iguais, `lastSyncAt` igual); documento idêntico ao do início (sha256 `e3090052…` antes e depois).
- CLI oficial `todo` 0.4.2 (`TODO_AGENT_ID=hermes-gestor-p16`): `todo tasks --list list_56c3f2b3-… --json` → 18 tarefas, 18 abertas, 0 concluídas (`ok:true`, `uploaded:false`); `check.json` (OpenCode): `status OK`, `exit_code 0`, `acoes []`, `antes`/`depois` 18/18/0, `divergencias []`, `contagens_globais` 69/816/4 `inalteradas:true`, `sha256_igual:true`; `dry_run` e normal exit 0, 2ª execução 0 ações.
- Espelho Microsoft To Do (Graph ao vivo, `/me/todo/lists/delta` + tasks): lista `🎒 Coisas pra o CTM` com 18 tarefas, 18 `notStarted`, 0 concluídas, mesmos títulos e `sourceId` por tarefa; 0 divergência de estado.
- App do PC (`%APPDATA%\com.macrohardtodo.app\todo-data.json`): 69/816/4, `webdavUrl` HostGator, `lastSyncAt` 10:18:27Z; diff 0 contra o HostGator em 816 tarefas e 69 listas.
- Commits: `MacroHard-Todo` `e26ce52014cb470cf5f91d75e51ecfb2e4f9f01c`; `2-Gestor` commit deste relato (hash no `git log`); ambos de `GESTOR-P16 <p16@2gestor.local>` com trailer `Ordem: IF-20261224-008`; push `origin master` ok.

## nao_testado

- O ramo de escrita do script (`todo uncomplete <id>`) não foi executado contra o HostGator porque nenhuma das 18 tarefas estava concluída (por desenho: 0 escritas); o fallback de leitura por GET dentro do script não foi acionado por falha do CLI.
- Sincronização do app do celular depois da alteração: não há acesso ao aparelho; verificado apenas o estado do HostGator, que é a fonte do celular.
- Não houve clique na UI do app do PC; a conferência foi por arquivo do app e pelo servidor.

## riscos

- Nenhuma escrita remota foi feita nesta ordem; o estado final é idêntico ao inicial (mesmo sha256). Se o NMarlon ou o app alterarem a lista, o script acusa divergência na próxima execução.
- A fila do projeto IF está pausada por TETO (veredito fiscal seq 352, grave, pausa `IF`); P-16 não está pausado (`status --projeto P-16`: `pausa=false`, `proxima_aprovada=IF-20261224-008`) e a ordem foi despachada pelo MegaMan — o TETO é do Go/quota global e cabe ao MegaMan/DEV acompanhar.

## proximo_passo

- MegaMan: registrar `despacho`/`fechamento` e o Fiscal emitir o veredito da ordem. NMarlon: usar a lista `🎒 Coisas pra o CTM` (18 tarefas abertas) no CTM de sábado 26/12 pela manhã; se quiser, marcar os itens no app durante o preparo. Nenhuma pendência de execução do P-16 nesta ordem.

## Onde está registrado

- Caderno: `C:\MarlonScripts\MacroHard-Todo\docs\GESTOR.md` (Estado + seção "Ordem IF-20261224-008"), commit `e26ce52`, push `origin master` ok (`NMarlon/MacroHard-Todo`).
- `C:\MarlonScripts\2-Gestor`: brief `briefs/2026-12-24-p16-coisas-ctm.md` (sha256 `0e321569…`, evento `brief` seq 353), este relato (`briefs/2026-12-24-p16-coisas-ctm-relatorio.md`), `DOCS/04-TAREFAS.md` (T-P16-005); ordem seq 290 no JSONL `2.3 - Fiscal`.
- Evidência: `...\profiles\macrohard-p16\cache\scratch\p16-ev-coisas-ctm-20261224\` (`verificar_coisas_ctm.py`, `check.json`, `gestor-medicao.json`); log `2-Gestor\logs\oc-20261224-p16-coisas-ctm.log`.

## Delegacao

- Delegado ao OpenCode (`oc-brief.ps1 -Detach`, `opencode/deepseek-v4.1-flash-free`, exit 0): escrever e rodar `verificar_coisas_ctm.py` (CLI oficial `todo`), gravar `check.json`. Não delegado (GESTOR-P16): brief e registro no despachante, medição independente (GET HTTPS/CLI/Microsoft/app), atualização do caderno e de `DOCS/04-TAREFAS.md`, commits/push, relato.

Ordem: IF-20261224-008
