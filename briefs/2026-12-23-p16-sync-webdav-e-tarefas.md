# Brief 2026-12-23 — P-16 MacroHard Todo: configurar o app no WebDAV local/Tailscale e rodar o sync que cria o `data.json` remoto

**Ordem:** IF-20261223-003 · fila aprovada (origem DEV via MegaMan; aprovacao do NMarlon 2026-12-23 00:57 "Sim! Pode atualizar tudo!"; projeto P-16) · **Executor:** OpenCode (`OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`).
**cwd de execucao:** `C:\MarlonScripts\MacroHard-Todo` (branch `master`; `origin` = https://github.com/NMarlon/MacroHard-Todo.git).
**Repos do despacho:** `C:\MarlonScripts\MacroHard-Todo` (base `1f03dbcfb9e9685e90a1c335480db58ddcbecde5`) e `C:\MarlonScripts\2-Gestor` (base `30e4b2cc418583073e1b634419ca2d94f94c56cf`).
**Autoridades:** esta ordem; `C:\MarlonScripts\2-Gestor\AGENTS.md`; `docs/GESTOR.md` do P-16.

## Contexto ja verificado (nao re-investigue)

- App instalado: `C:\Users\Marlon\AppData\Local\Programs\MacroHard-Todo-Local\macrohard-todo.exe` (Tauri v2/React; versao 0.4.2). Dados do app: `C:\Users\Marlon\AppData\Roaming\com.macrohardtodo.app\todo-data.json` (492 tarefas, 39 listas, `deviceId` = `dev_846662bc-e625-4206-acee-49e6f50a2db0`). Log do app: `C:\Users\Marlon\AppData\Roaming\com.macrohardtodo.app\logs\app.log`.
- **Estado atual do app (medido pelo Gestor em 2026-12-23 ~01:55-02:00 local):** `todo-data.json` esta com `settings.webdavUrl` = `https://techfinder.dev.br/macrohard-dav/mht`, `webdavUser` = `marlon`, `webdavAutoSyncOnChange` = true, `lastSyncAt` = 1798001154713 (01:45:54 local). Ha uma credencial no Windows Credential Manager com target `webdav-password.MacroHardTodo`. O `app.log` desde 01:52 mostra `webdav_download failed for https://techfinder.dev.br/macrohard-dav/mht/MacroHardTodo/data.json: error sending request` a cada ~60 s. **Isso nao e o alvo desta ordem**: a URL HostGator foi configurada por outro caminho e esta falhando; a ordem pede o WebDAV LOCAL/Tailscale. Nao investigue a HostGator, nao toque nela.
- Servidor WebDAV local (Python stdlib): `pythonw.exe` rodando `webdav_server.py --env C:\Users\Marlon\AppData\Local\Programs\MacroHard-Todo-Local\webdav.env`, escutando `127.0.0.1:8789`, raiz `C:\Users\Marlon\AppData\Local\Programs\MacroHard-Todo-Local\sync-data`; `tailscale serve` publica `:8445 -> http://127.0.0.1:8789`. Medido pelo Gestor: `PROPFIND` sem auth = 401; com auth = 207 em `http://127.0.0.1:8789/mht/` e em `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht/`. No servidor local **nao existe** `mht/MacroHardTodo/data.json` (so a pasta `attachments/`).
- Credencial do WebDAV local: usuario `marlon`; senha na linha `MHT_WEBDAV_PASS=` de `C:\Users\Marlon\AppData\Local\Programs\MacroHard-Todo-Local\webdav.env`. **NUNCA imprimir, logar, commitar ou passar em chat.**
- Como o app guarda a senha: comando Tauri `secret_set/secret_get` (`apps/desktop/src-tauri/src/secret.rs`), crate `keyring` 2.3.3, service `MacroHardTodo`, chave `webdav-password`. No Windows o keyring-rs usa `CredWriteW`/`CredReadW` com **TargetName = `<user>.<service>` = `webdav-password.MacroHardTodo`**, **UserName = `webdav-password`**, `Type` = `CRED_TYPE_GENERIC` (1), `Persist` = `CRED_PERSIST_ENTERPRISE` (3), `Comment` = `keyring-rs v2.3.3 for service 'MacroHardTodo', user 'webdav-password'`, e `CredentialBlob` = a senha em **UTF-16LE, sem byte nulo terminador** (ver `keyring-2.3.3/src/windows.rs`). A leitura compara o blob como UTF-16LE; blob com nulo no fim quebra a senha.
- Como o app sincroniza (`packages/core/src/sync/syncClient.ts` + `packages/core/src/store/store.ts`): o scheduler (`apps/desktop/src/App.tsx` → `createSyncScheduler`) chama `checkRemote()` 6 s apos abrir (modo ativo) ou a cada ~60 s (janela em segundo plano), e so age se `settings.webdavUrl` e `settings.webdavUser` existirem; `syncNow("poll")` → `doSyncWith`: `GET <url>/MacroHardTodo/data.json`; se 404 → `MKCOL` da base, de `MacroHardTodo/` e de `MacroHardTodo/attachments/` → `PUT data.json` com o DB local inteiro (o `deviceId` enviado e o local). `webdavUrl` pode ser a pasta (`https://.../mht`); o app completa `MacroHardTodo/data.json`. A senha e lida via `secretGet("webdav-password")`.
- O CLI oficial `todo` (macrohard-todo-mcp@0.4.2) **nao cria** o `data.json` remoto (retorna `REMOTE_NOT_FOUND`); quem cria e o app. O Gestor roda o CLI depois, nao e voce.

## Escopo unico

Deixar o app MacroHard Todo configurado no WebDAV **local via Tailscale** e provocar o **sync do proprio app** que cria `mht/MacroHardTodo/data.json` no servidor local. Sem editar codigo do repo.

### Passos (executar de verdade, na maquina)

1. **Fechar o app** `macrohard-todo.exe` (PID atual 21460, confirmar com `tasklist`): primeiro gracioso (`taskkill.exe /PID <pid>` sem `/F`), esperar ate 15 s; se continuar, `taskkill.exe /PID <pid> /F`. Confirmar que nao ha mais `macrohard-todo.exe` rodando. (O app pode salvar o `todo-data.json` ao fechar; por isso o backup vem depois de fechar.)
2. **Backup** do `todo-data.json` (depois do app fechado) para `C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\cache\scratch\todo-data-pre-sync-20261223.json` (fora de qualquer repo). Registrar tamanho e SHA-256.
3. **Editar `todo-data.json`** (UTF-8 sem BOM; manter o formato JSON compacto do arquivo, sem reordenar chaves): mudar **somente** `settings.webdavUrl` para `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht` e confirmar `settings.webdavUser` = `marlon`. Manter todo o resto identico (`webdavAutoSyncOnChange` continua true; `webdavEncrypt` false; `lastSyncAt` nao precisa mudar). Conferir apos gravar: `lists` = 39, `tasks` = 492, `deviceId` = `dev_846662bc-e625-4206-acee-49e6f50a2db0`, `settings.webdavUrl` = URL nova. Nao mudar mais nada no arquivo.
4. **Gravar a credencial** no Windows Credential Manager exatamente no formato que o keyring-rs le (item acima): target `webdav-password.MacroHardTodo`, user `webdav-password`, blob UTF-16LE **sem nulo final** da senha lida de `MHT_WEBDAV_PASS` do `webdav.env` local. Pode ser via `CredWriteW` (PowerShell `Add-Type`/P/Invoke ou C# inline) — `cmdkey` so serve se o blob sair sem nulo; **valide lendo de volta com `CredReadW`** e comparando com o valor do arquivo (reporte apenas `igual: true/false`, nunca os valores). Se a leitura de volta nao bater, corrija ate bater.
5. **Reabrir o app**: `C:\Users\Marlon\AppData\Local\Programs\MacroHard-Todo-Local\macrohard-todo.exe` (processo desanexado, sem bloquear o terminal). Registrar o novo PID.
6. **Aguardar e medir** (ate ~120 s, checando a cada 10-15 s):
   - `GET` autenticado (usuario `marlon`, senha do `webdav.env` local, lida do arquivo em runtime) `http://127.0.0.1:8789/mht/MacroHardTodo/data.json` → esperado `200`; JSON valido com `schemaVersion`, `lists` (39), `tasks` (492), `settings.webdavUrl` = `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht`, `deviceId` = `dev_846662bc-e625-4206-acee-49e6f50a2db0`.
   - `PROPFIND Depth: 1` autenticado em `http://127.0.0.1:8789/mht/MacroHardTodo/` → `data.json` presente.
   - `todo-data.json` local: `settings.lastSyncAt` maior que `1798001154713` e `settings.webdavUrl` = URL Tailscale.
   - `logs/app.log`: sem erro novo de sync depois da reabertura (se houver erro, copiar as linhas).
7. **Se o sync nao acontecer sozinho em ~120 s**: diagnosticar pelo `app.log` e pelo `todo-data.json` (o `lastSyncAt` mudou?); **nao criar o `data.json` na mao, nao inventar JSON, nao usar `todo` CLI**. Relatar exatamente o que mediu e onde travou.

## Nao tocar / proibicoes

- **Nao imprimir, logar nem commitar a senha** (nem em variavel de saida, nem em echo/`Write-Host`, nem no relato). So ler do `webdav.env` em runtime.
- **Nao tocar no site Tech Finder, na HostGator nem no endpoint `techfinder.dev.br/macrohard-dav`**; nao apagar nem alterar o `data.json` de la.
- **Nao alterar** o `todo-data.json` alem de `settings.webdavUrl` (e a confirmacao de `webdavUser`).
- **Nao alterar** o servidor local (`webdav_server.py`, `webdav.env`, `sync-data`), nem `tailscale serve`, nem o `todo-data.json` por outros meios.
- **Nao criar, apagar, renomear nem completar listas/tarefas** (o Gestor faz isso depois pelo CLI oficial `todo`).
- **Nao escrever codigo no repo** `MacroHard-Todo` nem no `2-Gestor`; nao commitar (se nao houver mudanca de repo, nao ha commit seu nesta ordem; o Gestor registra e commita o relato).
- Nada de `git add -A`, `--amend`, `rebase`, `push --force`.

## Criterio de aceite (colar saida crua no retorno)

1. `tasklist` mostrando o app fechado antes da edicao e o novo PID depois de reabrir.
2. `GET` autenticado em `http://127.0.0.1:8789/mht/MacroHardTodo/data.json` → `200` e os campos medidos (lists/tasks/webdavUrl/deviceId/lastSyncAt).
3. `PROPFIND Depth: 1` de `/mht/MacroHardTodo/` com `data.json` listado.
4. `settings.lastSyncAt` local antes (1798001154713) e depois; `settings.webdavUrl` local = URL Tailscale.
5. Ultimas linhas do `app.log` depois da reabertura (sem erro, ou o erro exato).
6. Leitura de volta da credencial: `igual: true`.

## Contrato de retorno (9 campos)

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo / Onde está registrado` + `Ordem: IF-20261223-003` no texto.
`Onde está registrado: briefs/2026-12-23-p16-sync-webdav-e-tarefas.md` (este brief) e `docs/GESTOR.md` no repo.
