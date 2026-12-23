# Relato — Ordem IF-20261223-003 — P-16 MacroHard Todo: sync pelo app no WebDAV local/Tailscale e tarefas via CLI oficial `todo`

**Ordem:** IF-20261223-003 · fila aprovada (origem DEV via MegaMan; aprovação do NMarlon 2026-12-23 00:57 "Sim! Pode atualizar tudo!"; projeto P-16) · **Gestor:** GESTOR-P16 (perfil `macrohard-p16`) · **Executor:** OpenCode (`OPENCODE-WORKSPACE`, sessão `ses_d5eb07805ffeKNYuj8pey1tMg7`, log `logs/oc-20261223-p16-sync-webdav-e-tarefas-3.log`, exit 0; tentativas bloqueadas em `oc-20261223-p16-sync-webdav-e-tarefas.log` e `...-2.log`).
**Brief:** `briefs/2026-12-23-p16-sync-webdav-e-tarefas.md`.

## RESULTADO

**CONCLUÍDO.** O app MacroHard Todo está configurado no WebDAV local/Tailscale (`https://marlon-dell-pc.tail6ded59.ts.net:8445/mht`, usuário `marlon`, senha do `webdav.env` local gravada no Windows Credential Manager), e o **sync do próprio app** criou `mht/MacroHardTodo/data.json` no servidor local (`127.0.0.1:8789`). Com o remoto existente, o CLI oficial `todo` (macrohard-todo-mcp 0.4.2) criou a lista `📆 Planejamento Semanal` com `👞 Engraxar o sapato` e as 11 tarefas pedidas na lista `👨‍🏫 Distrito 48B POR6`; a leitura de volta pelo CLI confere os 12 títulos exatos.

## status

🟢 **CONCLUÍDO** (a parte do app foi delegada ao OpenCode; as tarefas e a medição final, pelo Gestor).

## arquivos_alterados

- **Fora de repo (máquina):**
  - `C:\Users\Marlon\AppData\Roaming\com.macrohardtodo.app\todo-data.json` — `settings.webdavUrl` trocado de `https://techfinder.dev.br/macrohard-dav/mht` para `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht` (pelo OpenCode; só esse campo), depois o próprio app atualizou `settings.lastSyncAt` (1798003073189 = 02:17:53; e 1798003343116 = 02:22:23 após o poll das tarefas novas). Backup pré-edição em `...\hermes\profiles\macrohard-p16\cache\scratch\todo-data-pre-sync-20261223.json` (371.566 B, SHA-256 `2BB623E286C03D721985FC5816FA73413208A712BB688F7D10232BFCC0404045`).
  - Credencial do Windows: target `webdav-password.MacroHardTodo`, user `webdav-password`, type 1, persist 3, blob UTF-16LE sem nulo (28 caracteres); leitura de volta `igual: True`.
  - `C:\Users\Marlon\AppData\Local\Programs\MacroHard-Todo-Local\sync-data\mht\MacroHardTodo\data.json` — criado pelo app (378.446 B às 02:17).
  - Servidor local: `pythonw.exe webdav_server.py --env webdav.env` reiniciado pelo Gestor (PID 37336) e `tailscale serve --bg --https=8445 http://127.0.0.1:8789` restaurado pelo Gestor (ambos estavam fora do ar no meio da execução; ver riscos).
- **Repo `C:\MarlonScripts\MacroHard-Todo`:** `docs/GESTOR.md` (seção da ordem IF-20261223-003, estado e pendência 4) — commit `GESTOR-P16`, trailer `Ordem: IF-20261223-003`, push em `origin`.
- **Workspace `C:\MarlonScripts\2-Gestor`:** `briefs/2026-12-23-p16-sync-webdav-e-tarefas.md`, este relato e `DOCS/04-TAREFAS.md` (T-P16-002) — commit `GESTOR-P16`, trailer `Ordem: IF-20261223-003`, push.
- **Não tocados:** HostGator/`techfinder.dev.br`, site Tech Finder, `webdav_server.py`/`webdav.env`, demais listas/tarefas, segredos em commit/log.

## comandos_executados

- **OpenCode (delegado):** `tasklist`/`taskkill /PID 21460` (gracioso, depois `/F`); backup + SHA-256; `edit-webdav-url.ps1` (substituição textual do token `"webdavUrl":"..."`, UTF-8 sem BOM, sem reordenar chaves); `write-credential.ps1` (P/Invoke `CredWriteW`/`CredReadW`, senha lida de `MHT_WEBDAV_PASS` em runtime, nunca impressa); `Start-Process macrohard-todo.exe` (PID 20268); `poll-sync.ps1` (GET/PROPFIND com Basic auth); diagnóstico de rede (`Get-NetTCPConnection`, `tailscale serve status`).
- **Gestor:** `tasklist`/`netstat`/`tailscale serve status`; reinício do servidor (`pythonw.exe webdav_server.py --env webdav.env`); `tailscale serve --bg --https=8445 http://127.0.0.1:8789`; `curl` PROPFIND/GET autenticados em `http://127.0.0.1:8789/mht/` e `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht/`; `todo lists --json`; `todo list add "📆 Planejamento Semanal" --confirm --json`; `todo add "👞 Engraxar o sapato" --list list_c5c20e0e-00a1-45e5-a178-dc510ca53f7b --json`; `todo batch <11 creates> --dry-run --json` e `todo batch <11 creates> --json`; `todo tasks --list ... --json` (leitura de volta); conferência de duplicadas no `data.json` remoto (Python, medição); `git` (commit/push).

## evidencia

**Remoto local (Gestor, 2026-12-23 02:17-02:23 local):**
- `GET http://127.0.0.1:8789/mht/MacroHardTodo/data.json` (Basic auth) → `200`; JSON válido: `schemaVersion` 1, `deviceId` `dev_846662bc-e625-4206-acee-49e6f50a2db0`, `lists` 39→40, `tasks` 492→504, `settings.webdavUrl` `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht`.
- `PROPFIND Depth: 1 /mht/MacroHardTodo/` → `<D:href>/mht/MacroHardTodo/</D:href>`, `attachments/`, `data.json`.
- `todo-data.json` local: `webdavUrl` Tailscale, `webdavUser` `marlon`, `lastSyncAt` 1798003073189 (02:17:53) e depois 1798003343116 (02:22:23), 40 listas, 504 tarefas.
- `app.log`: últimos WARN/ERROR em 02:17:24 (antes de o `:8445` voltar); nenhum depois.

**Decisão da lista:** `📆 Planejamento Semanal` **não** é a mesma que `📆 Planejamento Semanal (AGENDAR)` (`list_4e6bf149-2c9d-4e91-8f38-0169f67d696f`, mantida intacta) — o nome exato pedido é diferente e a comparação do bridge é por nome exato (trim + case-insensitive). Criada a lista nova `📆 Planejamento Semanal` = `list_c5c20e0e-00a1-45e5-a178-dc510ca53f7b` (`todo list add ... --confirm`, `uploaded: true`).

**Leitura de volta — `todo tasks --list list_c5c20e0e-00a1-45e5-a178-dc510ca53f7b --json` (1 tarefa):**
- `task_32a254a3-cec6-4d86-a6e3-84a77ea5d051` — 👞 Engraxar o sapato

**Leitura de volta — `todo tasks --list list_3233e4c8-90ce-49d7-83e5-234864bf7344 --json` (29 tarefas ativas = 18 antigas + 11 novas; 1 nova por título, conferido contra os títulos pedidos):**
1. `task_af07185e-9816-48f4-b959-e8361a2920ff` — ⛪ Avisar o distrito sobre o Templo de amanhã cedo (cafeteria 07:00)
2. `task_bd94d0ca-c22d-4e9c-a00e-2d285bd9d031` — ⏰ Tempo de companheiro é pra modelos de Experiência, SOMENTE nisso
3. `task_6c69b182-df82-42cb-8073-964ccdff55bc` — 📵 Facebook está proibido, somente Experiencia e família
4. `task_c7de8574-1578-4812-8566-7f004fb162b9` — 🙏 Oração com tu, teu tua!!
5. `task_c0e26d5b-a861-4812-954b-86ac1bc6c62e` — 🙏 Oração é nós em grupo
6. `task_c8a5e0ee-4928-4e7d-a0bf-b469508519c4` — 📢 INFORMAR:
7. `task_6e122732-0e21-4a91-aed5-dc23d18ac7dc` — ✝️ em nome de Jesus Crsito, amém, tornar mais sagrado. não usar, à não ser se for oficial
8. `task_54261211-339b-49ee-a03a-f71f11caa724` — 💍 Não mais que um brinco
9. `task_5fc02d90-ebad-430a-91a1-955056ca7e82` — 🎯 Prática SOMENTE do respectivo necessário na hora
10. `task_1fddfdc5-2479-48d8-a4f7-3b8ba41d24dd` — ✏️ Corrija durante a prática
11. `task_4b776c45-06b5-48e9-8744-240ee827cc7d` — ⏱️ Defina começo e fim da prática

Antes de criar: a lista Distrito 48B tinha 19 tarefas ativas (1 concluída), nenhuma com os 11 títulos pedidos (comparação normalizada no `data.json` remoto); nenhuma duplicata criada.

## nao_testado

- **Clique na UI do app** (Settings → WebDAV Sync → Test connection → Save & Sync): o sync foi exercitado pelo próprio app via configuração de `settings.webdavUrl`/`webdavUser` + credencial no Windows Credential Manager e o scheduler automático (não houve clique na tela; `computer_use` não está disponível nesta sessão).
- **Celular Android físico** (APK + Tailscale): não testado nesta ordem.
- **Endpoint HostGator:** não tocado; existe lá um `data.json` (492 tarefas, `deviceId` `dev_mxyr1bke-rdfv88vj`, `lastSyncAt` 1798001115136 = 01:45:15) que não faz parte desta ordem.
- Anexos (o `sync-data/mht/MacroHardTodo/attachments/` segue vazio).

## riscos

- **Servidor local e `tailscale serve :8445` estavam fora do ar durante a execução:** o `pythonw` do `webdav_server.py` (PID 23472) não estava mais rodando e o mapeamento `:8445` sumiu do `tailscale serve`; o app ficou com `error sending request` de 01:52 a 02:17. O Gestor reiniciou o servidor (PID 37336) e restaurou o `tailscale serve --bg --https=8445 http://127.0.0.1:8789`; depois disso o sync funcionou (02:17:53). **A causa não foi determinada** — o `webdav.env` não configura `MHT_WEBDAV_LOG`, então não há log do servidor; se o servidor/mapeamento cair de novo, o sync para. Recomendo investigar (log do servidor, startup no logon) e decidir se o app do PC deve usar `http://127.0.0.1:8789/mht` (não depende do Tailscale).
- **App configurado na URL Tailscale no próprio PC:** se o Tailscale/tailscaled estiver parado, o app não sincroniza (o servidor local continua de pé).
- **HostGator:** o app chegou a sincronizar com `https://techfinder.dev.br/macrohard-dav/mht` às 01:45 (por configuração de origem não registrada) e existe um `data.json` lá; agora o app aponta para o local. Os dois remotos podem divergir; a pendência do caderno (migrar dados reais para a HostGator exige aprovação nova) continua.
- **`deviceId` remoto no local** = `dev_846662bc-…` (o local, pois o app criou o arquivo); o da HostGator é `dev_mxyr1bke-rdfv88vj`.

## proximo_passo

1. NMarlon usar o app normalmente (o sync automático já está ativo; o app local puxou as tarefas novas em 02:22:23).
2. Decidir a URL definitiva do PC (Tailscale × `127.0.0.1:8789`) e verificar por que o `pythonw` do servidor e o `tailscale serve :8445` estavam fora do ar (subir o servidor no logon; hoje há o atalho `Iniciar MacroHard Todo.cmd`/`Iniciar sincronizacao.cmd`).
3. Teste no Android físico (APK + Tailscale).
4. Decidir o que fazer com o `data.json` da HostGator (não tocado nesta ordem).

## Quem executou o quê

- **OpenCode (delegado, brief acima):** fechar/backup/editar `todo-data.json`, gravar e validar a credencial, reabrir o app, diagnosticar o poll e medir o sync. Sessão `ses_d5eb07805ffeKNYuj8pey1tMg7` (exit 0). As duas primeiras tentativas falharam por bloqueio de ambiente do OpenCode (spawn de `bash.exe`/`rg.exe` negado pelo pacote em WindowsApps) e nada alteraram; a terceira rodou com `-Standalone` e PATH com o Git for Windows.
- **Gestor (não delegado):** restauração do servidor local e do `tailscale serve :8445` (comandos únicos de infraestrutura para destravar o sync), criação da lista e das 12 tarefas pelo CLI oficial `todo` (operação pedida na ordem e medição na fonte), leitura de volta, medição independente do `data.json` remoto, docs, commits e este relato. Motivo de não delegar: é a execução/medição na fonte do pedido e operação de comando único, não escrita de código.

## Onde está registrado

- Brief: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-sync-webdav-e-tarefas.md`.
- Relato: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-sync-webdav-e-tarefas-relatorio.md` (este arquivo).
- Caderno do projeto: `C:\MarlonScripts\MacroHard-Todo\docs\GESTOR.md` (seção "Ordem IF-20261223-003").
- Tarefa: `C:\MarlonScripts\2-Gestor\DOCS\04-TAREFAS.md` (T-P16-002).
- Execução OpenCode: `C:\MarlonScripts\2-Gestor\logs\oc-20261223-p16-sync-webdav-e-tarefas-3.log` (exit 0); tentativas bloqueadas: `oc-20261223-p16-sync-webdav-e-tarefas.log`, `...-2.log`.
- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` — ordem/despacho/brief/relato da IF-20261223-003.
