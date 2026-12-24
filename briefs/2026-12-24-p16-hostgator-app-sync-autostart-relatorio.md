# IF-20261224-005 — app do PC no HostGator + sync + remover autostart local (relato)

## RESULTADO

CONCLUÍDO. O app MacroHard Todo deste PC (0.4.2, PID 37292) aponta para o WebDAV oficial HostGator `https://techfinder.dev.br/macrohard-dav/mht` (usuário `marlon`) e **sincronizou** às 06:30:23Z de 24/12: `settings.lastSyncAt` = 1798093823408; app e HostGator com **69 listas / 816 tarefas / 4 grupos**; `app.log` sem linha nova de falha após o restart. O PUT do documento (merge por ID, LWW) levou ao HostGator as **18 tarefas de 🎒 Coisas pra o CTM desmarcadas no PC** (`completed` true→false) e 4 listas com `updatedAt`/`updatedBy` novos — mesmos 816 IDs (0 criadas, 0 removidas), 4 grupos, 0 título duplicado novo; ETag/sha256 `9ce3f78d…` = 530.812 B (antes `ef4a0d42…` = 530.583 B). Credencial do app regravada com a senha do HostGator. O autostart local **`MacroHard Todo - Sincronizacao.lnk`** saiu da pasta Startup; `HKCU\Run\MacroHard Todo` (app) preservado; 8789/8445 sem LISTEN; `tailscale serve` sem `:8445`. A cópia local duplicada de 12 tarefas + 1 lista saiu do DB do app antes do sync (backup) e **não foi enviada** ao HostGator; as 12 cópias oficiais seguem lá (decisão do DEV). A falha histórica `error sending request` (23/12 01:52–01:54) **não se reproduziu**; causa raiz não identificada.

## status

CONCLUIDO — app no HostGator com sync real medido (local e remoto iguais), credencial trocada e autostart local removido.

## arquivos_alterados

- `C:\Users\Marlon\AppData\Roaming\com.macrohardtodo.app\todo-data.json`: antes 383.017 B sha256 `41157750…`; depois 530.812 B sha256 `731c9269…` (`settings.webdavUrl` → HostGator; 12 tarefas + 1 lista duplicadas locais removidas; após o sync: 69/816/4).
- Windows Credential Manager: `webdav-password.MacroHardTodo` (user `webdav-password`, blob UTF-16LE 56 B, tipo 1, persist 3) com a senha do HostGator (nunca impressa).
- `...\Startup\MacroHard Todo - Sincronizacao.lnk` (1.798 B, sha256 `13070cc2…`) retirado da pasta Startup; cópia na evidência.
- HostGator `data.json`: 530.583 → 530.812 B, sha256/ETag `ef4a0d42…` → `9ce3f78d…`; 18 `completed` true→false; 4 listas com `updatedAt`/`updatedBy`; `deviceId` `dev_mxyr1bke-rdfv88vj` → `dev_846662bc…`; nada criado/removido.
- `C:\MarlonScripts\MacroHard-Todo`: `docs/GESTOR.md`, commit `05eb650` (GESTOR-P16), push ok `b6a0419..05eb650`.
- `C:\MarlonScripts\2-Gestor`: brief `briefs/2026-12-24-p16-hostgator-app-sync-autostart.md` (sha256 `6889153901f2…`), este relato, `DOCS/04-TAREFAS.md` (T-P16-003).
- Evidência (fora de repo): `...\profiles\macrohard-p16\cache\scratch\p16-ev-hostgator-sync-20261224\` (`todo-data-antes.json`, `removidos-duplicados-locais.json`, `hostgator-antes.json`, `hostgator-depois.json`, `check-de-aceite.json`, `app.log-antes/depois.txt`, `startup-lnk.sha256.txt`, `.lnk`) e `...\scratch\p16-hostgator-data-20261224-antes.json` / `...-depois-gestor.json`.

## comandos_executados

- GESTOR-P16 (antes): `app.log` (1068+ linhas `error sending request` para a URL Tailscale morta), `curl.exe`/Python TLS 1.3 e GET autenticado HostGator (`urllib`) → 200/530.583 B/`ef4a0d42…`; comparação JSON app × HostGator.
- GESTOR-P16: `python scripts/despachante.py brief --order IF-20261224-005 --arquivo ... --ator gestor` (exit 0); `oc-brief.ps1 -Check` e `-Detach` (log `logs/oc-20261224-p16-hostgator-app-sync-autostart.log`, exit 0, `opencode/deepseek-v4.1-flash-free`; tentativa 1 `subq-savant-1.4-free` indisponível).
- OpenCode: `taskkill /PID 20268` (+ `/F` após ~11 s); backup e edição de `todo-data.json`; credencial via `CredWriteW/CredReadW`; `Start-Process macrohard-todo.exe` (PID 37292, 03:29:18); leitura de `app.log`; GET HostGator; `mv` do `.lnk`; `cmdkey`/`Get-NetTCPConnection`/`tailscale serve status`.
- GESTOR-P16 (medição independente, 03:42): GET HTTPS próprio → 200, 530.812 B, sha256 = ETag `9ce3f78d631e1529ed720b1d207dead727739e6fa6024cc6a7d5518cad80a9a7`; comparações de IDs/flips; local × remoto; Startup; `reg query HKCU\...\Run`; `netstat -ano`; `tailscale serve status`; `cmdkey /list`; 0 ocorrências da senha (UTF-8/UTF-16LE) na evidência, no log do OpenCode e no brief; commit/push do caderno.

## evidencia

- Antes: app em `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht` (servidor morto), 40 listas/504 tarefas; HostGator 69/816/4; 12 tarefas + 1 lista só no local; 18 tarefas de `🎒 Coisas pra o CTM` no HostGator `completed=true` e no app `completed=false` (updatedAt 2026-12-24 02:20 UTC).
- Depois (GET do gestor): HTTP 200; 69 listas (1 tombstone `Tarefas`), 816 tarefas (688 abertas, 128 concluídas), 4 grupos; 816 IDs idênticos ao snapshot anterior (0 criadas, 0 removidas); 18 flips `true→false` só em `🎒 Coisas pra o CTM`; 4 listas só com `updatedAt`/`updatedBy`; 0 título duplicado novo; `deviceId` `dev_846662bc-e625-4206-acee-49e6f50a2db0`; `settings.lastSyncAt` remoto = 1798003343116 (PUT antes do novo lastSyncAt local).
- App: `webdavUrl` HostGator, `webdavUser` `marlon`, `webdavAutoSyncOnChange` true, `lastSyncAt` 1798093823408; 69/816/4; difere do remoto só em `settings.lastSyncAt`.
- `app.log`: 742 linhas, última 03:27:12 (pré-restart); 0 novas após 03:29:18.
- Autostart: `.lnk` fora da pasta Startup (cópia na evidência, sha256 `13070cc2…`); `HKCU\...\Run\MacroHard Todo` = `macrohard-todo.exe` intacto; schtasks sem tarefa; `pythonw` ativos (23088/23024) são de P-05 (`painel.py`/`vigia.py`), 0 `webdav_server.py`; 8789/8445 sem LISTEN; `tailscale serve` sem `:8445`.
- Senha: 0 ocorrências (UTF-8/UTF-16LE) na evidência, log do OpenCode e brief; `cmdkey` lista `webdav-password.MacroHardTodo` (user `webdav-password`).

## nao_testado

- Causa raiz da falha histórica `error sending request` (23/12 01:52–01:54) não identificada: com a URL HostGator o sync funcionou no 1º ciclo; sem diagnóstico Rust/reqwest/pktmon porque o erro não se reproduziu.
- Sem teste de reinício/logoff (autostart do app via `Run`); sem sync disparado por edição na UI (só o automático pós-restart); sem clique em Test connection/Save & Sync; celular fora do escopo.

## riscos

- Se a falha intermitente para o HostGator (`error sending request`) voltar, o sync para; sem causa raiz conhecida nem mitigação. `app.log` limpo desde 03:29.
- O PUT do documento trocou o `deviceId` remoto para o do PC (`dev_846662bc…`) e o `settings` remoto passou a ser o do PC (comportamento normal do app); 0 tarefas alteradas além das 18 intencionais.
- Cópia local duplicada (12 tarefas + 1 lista) só no backup (`todo-data-antes.json` + `removidos-duplicados-locais.json`); as 12 oficiais seguem no HostGator (decisão do DEV). `👞 Engraxar o sapato` em `(AGENDAR)` e apagar `list_4b98f475…` exigem ordem própria.
- `Iniciar sincronizacao.cmd`/`webdav_server.py`/`webdav.env`/`sync-data\` seguem na pasta do programa (só o autostart saiu); rodar o instalador de novo recria o autostart local.

## proximo_passo

- Nada técnico pendente. Decisão do DEV: as 12 cópias duplicadas oficiais no HostGator (lista `list_4b98f475…` + 11 tarefas no Distrito 48B). Veredito do fiscal e fechamento pelo MegaMan.

## Onde está registrado

- Caderno: `C:\MarlonScripts\MacroHard-Todo\docs\GESTOR.md` (seção "Ordem IF-20261224-005" + Estado), commit `05eb650`, push `b6a0419..05eb650` (origin `NMarlon/MacroHard-Todo`, master).
- `C:\MarlonScripts\2-Gestor`: brief (sha256 `6889153901f2…`), este relato, `DOCS/04-TAREFAS.md` (T-P16-003); eventos no despachante e veredito fiscal no `2.3 - Fiscal`.
- Evidência: `C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\cache\scratch\p16-ev-hostgator-sync-20261224\`; log do executor `C:\MarlonScripts\2-Gestor\logs\oc-20261224-p16-hostgator-app-sync-autostart.log`.

## Delegacao

- Delegado ao OpenCode (`oc-brief.ps1 -Detach`, exit 0): fechar o app, backup, edição do `todo-data.json`, credencial, reabrir o app, remover o `.lnk` do Startup, medições/evidências. Não delegado (GESTOR-P16): brief/registro, medição independente, caderno, commits/push, relato.

Ordem: IF-20261224-005
