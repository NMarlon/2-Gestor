# T-P09-008 — Extensão: clicar em "Abrir o app" sobe o servidor local (Native Messaging)

**Data:** 2026-12-21 · **Projeto:** P-09 (Calendário CTM → ICS) · **Executor:** OpenCode (`OPENCODE-P09`)
**Dir/repo:** `C:\MarlonScripts\80 - CTM` · **Branch:** `master`
**Ordem:** DEV 21/12 via ponte, **sem `order_id`** (despachante inexistente, `Q-050`; registrar no trailer).

## RESULTADO ESPERADO

No popup da extensão, o controle **"Abrir o app"** deixa de ser um link que só abre `http://127.0.0.1:8790`:

- com o servidor **parado**, o clique sobe `app.py` e abre o app em `http://127.0.0.1:8790/` (a página carrega, sem erro de conexão);
- com o servidor **no ar**, o clique **não** sobe segunda instância: só abre/foca a aba do app;
- mecanismo **Native Messaging** (MV3) com host `com.ctm.abrir`, restrito à extensão deste projeto e só loopback;
- instalação/registro no Windows automatizados por script único e idempotente; desinstalação escrita;
- fluxo atual de baixar o calendário do Outlook em `.ics` (envio da semana pela extensão, `/api/ingest`, `/api/ics`, Google) **intocado**.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- Projeto/gestor confirmados na ficha `2-Gestor\DOCS\02-PROJETOS.md` §P-09 e no caderno `DOCS\GESTOR\GESTOR.md`: P-09 em `C:\MarlonScripts\80 - CTM`; gestor = sessão `manager-developer-hermes` (sem perfil dedicado); `app.py` com `HOST=127.0.0.1`, `PORT=8790` (default; `CTM_PORT` sobrescreve). Remoto: `https://github.com/NMarlon/ctm-calendario-ics` (privado, `master`).
- Estado no início desta tarefa: porta 8790 **não** escuta (`netstat -ano -p tcp | grep :8790` vazio); `.venv\Scripts\python.exe` existe, Python 3.11.9; suíte atual **110/110 OK** (`.venv\Scripts\python.exe -m unittest discover -s testes -v`).
- Extensão atual: `extensao/manifest.json` MV3 `1.0.0`, permissions `activeTab`, `scripting`, `storage`; hosts Outlook + `http://127.0.0.1:8790/*`; `content.js` (botão flutuante), `background.js` (POST `/api/ingest`), `popup.html/js/css`.
- O defeito: em `popup.html` há `<a id="abrirApp" class="link" href="http://127.0.0.1:8790" target="_blank" rel="noreferrer">Abrir o app</a>`. Só abre a URL; com o servidor parado o navegador mostra erro de conexão.
- A extensão está carregada **unpacked** no Dia, perfil `Profile 2` (`%LOCALAPPDATA%\Packages\TheBrowserCompany.Dia_ttt1ap7aakyb4\LocalCache\Local\Dia\User Data\Profile 2\Secure Preferences`), caminho `C:\MarlonScripts\80 - CTM\extensao`, **ID `njifcmkmbhligolaijbmnfjnfbnonafm`** (derivado do caminho; o manifest não tem `key`). **Não adicione `key` nem mova a pasta** — o ID tem de continuar esse.
- Dia: `ArcCore.dll` (1.11.1.2) busca host nativo em `SOFTWARE\Chromium\NativeMessagingHosts` e `SOFTWARE\Google\Chrome\NativeMessagingHosts` (strings UTF-16 verificadas no binário). Chrome/Chromium: `HKCU\Software\Google\Chrome\NativeMessagingHosts\<nome>` (valor default = caminho absoluto do JSON do host). Edge: `HKCU\Software\Microsoft\Edge\NativeMessagingHosts\<nome>`.
- Docs oficiais: host manifest `{name, description, path, type:"stdio", allowed_origins:["chrome-extension://<id>/"]}`; `allowed_origins` sem curinga; no Windows `path` pode ser relativo à pasta do manifest e pode apontar para `.bat` (Chromium executa via `cmd.exe` quando não é `.exe`; o `.bat` chama o Python e o stdio passa direto). Depois de responder, o Chromium fecha os pipes e encerra o host se ele não sair: o host deve responder e sair; o servidor filho não pode herdar os pipes.
- `app.py` já responde `GET /api/status` 200 em JSON com `semana`, `total`, `fuso`, `porta`, `tem_captura` (sem CORS aberto). `Abrir CTM.bat` (raiz) é o atalho manual existente; continua existindo e não precisa ser alterado.
- `logs/`, `dados/`, `.venv/`, `calendar46.txt` são gitignored. `dados/config.json` tem token — nunca imprimir.
- Repo local está **3 commits à frente** de `origin/master` (`d258d0e`, `8553034`, `e3cac3f`); não reescrever; o push desta entrega leva os 3 junto.

## O QUE FAZER (escopo único)

### 1. Host nativo em `extensao/native_host/` (novo)

- `com.ctm.abrir.json` — manifest do host:
  - `"name": "com.ctm.abrir"`, `"type": "stdio"`, descrição curta em PT-BR;
  - `"path": "ctm_native_host.bat"` (relativo à pasta do manifest);
  - `"allowed_origins": ["chrome-extension://njifcmkmbhligolaijbmnfjnfbnonafm/"]` — **só** esse.
- `ctm_native_host.bat` — ASCII, `@echo off`, sem eco em stdout; chama `"%~dp0..\..\.venv\Scripts\python.exe" -u "%~dp0ctm_native_host.py" %*` (aspas: há espaços em `80 - CTM`); repassa `%*` (o Chromium passa origem e `--parent-window=...`); sai com o código do Python. Nada de `pause`.
- `ctm_native_host.py` — Python 3.11 stdlib, protocolo nativo:
  - lê **uma** mensagem de stdin (4 bytes little-endian de tamanho + JSON UTF-8; limite 64 KiB; rejeita tamanho inválido);
  - aceita **somente** `{"acao": "abrir"}`; qualquer outra ação/campo extra/formato → `{"ok": false, "erro": "acao nao permitida"}`, sem executar nada;
  - responde **uma** mensagem no mesmo formato em stdout e sai 0; nada mais em stdout; nenhum segredo em log;
  - estado do app: `GET http://127.0.0.1:8790/api/status` com timeout ≤2 s, **sem proxy** (`ProxyHandler({})`), só considera "no ar" HTTP 200 + JSON com cara do app (ex.: `porta` e `fuso` presentes). Porta 8790 respondendo algo que não é o app → erro "porta 8790 ocupada por outro processo", **não** inicia nada;
  - já no ar → `{"ok": true, "ja_rodando": true, "subiu": false, "url": "http://127.0.0.1:8790/"}`;
  - fora do ar e porta livre: inicia `app.py` com `.venv\Scripts\python.exe`, cwd na raiz do projeto, **sem janela**, processo **desacoplado** (`CREATE_NO_WINDOW` + `CREATE_NEW_PROCESS_GROUP` + `DETACHED_PROCESS`), stdin `DEVNULL`, stdout+stderr append em `logs\ctm-8790.log`, **sem herdar os pipes do host**; força `CTM_PORT=8790` no ambiente do filho; espera até ~20 s pelo `/api/status` 200 (poll ~0,3–0,5 s);
  - sucesso → `{"ok": true, "ja_rodando": false, "subiu": true, "url": "http://127.0.0.1:8790/"}`; falha/timeout → `{"ok": false, "erro": "<motivo legível + caminho do log>"}`;
  - **uma instância só:** dois cliques quase simultâneos não podem subir dois servidores — mutex nomeado do Windows (ex.: `Local\CTM_AbrirApp`) ou trava equivalente em volta de "confere → inicia";
  - **segurança:** comando fixo, sem `shell=True`, sem parâmetro vindo da mensagem, sem ler `dados/config.json`/token, sem rede além de `127.0.0.1:8790`; nada de abrir navegador (quem abre a aba é a extensão);
  - grava uma linha por invocação em `logs\native-host.log` (data/hora, ação, resultado; sem token).
- `instalar.ps1` — instalação/registro único, **por usuário (HKCU, sem admin)**, PowerShell 5.1, idempotente:
  - valida: manifest do host JSON válido, `ctm_native_host.bat/.py` existem, `.venv\Scripts\python.exe` e `app.py` existem, `extensao\manifest.json` tem `nativeMessaging` e `allowed_origins` = ID esperado;
  - grava o valor default (REG_SZ) de `HKCU:\Software\Chromium\NativeMessagingHosts\com.ctm.abrir`, `HKCU:\Software\Google\Chrome\NativeMessagingHosts\com.ctm.abrir` e `HKCU:\Software\Microsoft\Edge\NativeMessagingHosts\com.ctm.abrir` = caminho **absoluto** de `extensao\native_host\com.ctm.abrir.json`;
  - imprime resumo e confere lendo de volta; `-Desinstalar` remove **só** essas três chaves; nada em HKLM; não mexe em outros hosts nativos.
- `Instalar Extensao CTM.bat` (raiz, ASCII) — duplo clique chama o `instalar.ps1` (`-NoProfile -ExecutionPolicy Bypass`), mostra o resultado e dá `pause`; o `.ps1` chamado direto (teste automatizado) **não** pode parar em `Read-Host`/`pause`.
- Desinstalação documentada com comando exato; rollback escrito.

### 2. Extensão (edições mínimas)

- `extensao/manifest.json`: acrescentar `"nativeMessaging"` em `permissions`; versão `1.1.0`; **nada de `tabs`/`cookies`/`<all_urls>`**; sem `key`; hosts atuais intactos.
- `extensao/background.js`:
  - constante do host `com.ctm.abrir`; handler novo `msg.type === "abrirApp"` (resposta assíncrona):
    1. `lerStatus()` já ok → **não** chama host; abre/foca a aba do app;
    2. offline → `chrome.runtime.sendNativeMessage("com.ctm.abrir", {acao:"abrir"})`; tratar `chrome.runtime.lastError` e resposta; se o host não existir, erro claro mandando rodar `Instalar Extensao CTM.bat` e recarregar a extensão;
    3. `ok:true` do host → abre/foca a aba `http://127.0.0.1:8790/`;
  - **abrir/focar**: `chrome.tabs.query({url:"http://127.0.0.1:8790/*"})` (host_permission cobre); se existir, `chrome.tabs.update(id,{active:true})` + `chrome.windows.update(windowId,{focused:true})`; senão `chrome.tabs.create({url:"http://127.0.0.1:8790/"})`. Em erro não abre aba;
  - manter `enviar`/`status` atuais intactos (botão flutuante e "Enviar a semana" não mudam).
- `extensao/popup.html` + `popup.js` (+ `popup.css` se preciso): trocar o `<a id="abrirApp">` por `<button id="abrirApp" type="button">Abrir o app</button>` (visual de link/botão, alvo ≥44 px); clique manda `{type:"abrirApp"}` ao background, desabilita enquanto "Abrindo o app…", mostra "App iniciado e aberto." / "App aberto." / `Falha: ...`; o estado "App offline" orienta ("clique em Abrir o app para iniciar"). Sem `fetch` no popup (o background fala com o app).
- `extensao/README.md`: seção nova — instalar o host uma vez (script), **recarregar a extensão uma vez no Dia** (`dia://extensions` → Reload; o manifest ganhou `nativeMessaging`), usar; erros comuns; desinstalação; chaves de registro; limites de segurança; `Abrir CTM.bat` continua alternativa.
- `web/index.html` (só texto da seção da extensão) e `README.md` (raiz): mencionar o botão "Abrir o app" e o instalador, curto.

### 3. Testes e docs do projeto

- Atualizar `testes/test_extensao.py`: `nativeMessaging` presente e ainda sem `tabs`/`cookies`/`<all_urls>`; versão nova; popup com `id="abrirApp"`/texto; `background.js` com `sendNativeMessage`, `com.ctm.abrir`, `abrirApp`; manifest do host (nome, tipo, `allowed_origins` exato, `path` existente); `.bat`, `.py`, `.ps1`, `Instalar Extensao CTM.bat` existem.
- Criar `testes/test_native_host.py`: testes offline do host — enquadramento (encode/decode, limite), allowlist (ação desconhecida → erro e **não** chama launch), caminho "já rodando" (mock → `ja_rodando:true`, sem Popen), caminho "sobe" (mocks → `subiu:true`), porta ocupada por não-app → erro; sem abrir porta/processo real nos unitários.
- `node --check` nos JS alterados (se houver node).
- `DOCS/00-INDICE.md`, `DOCS/02-ARQUITETURA.md` (fluxo, segurança, por que Native Messaging em vez de protocolo customizado, chaves de registro, ID da extensão), `DOCS/03-ERROS-E-APRENDIZADOS.md` (lição: link de extensão não executa comando local; host `.bat` + stdio; Dia lê as chaves Chromium/Chrome; ID derivado do caminho), `DOCS/04-TAREFAS.md` (bloco T-P09-008 + linha no Histórico). **Não editar `DOCS/GESTOR/GESTOR.md`** (caderno é do gestor).

### 4. Verificação obrigatória do OpenCode

- `.venv\Scripts\python.exe -m unittest discover -s testes -v` → **todos OK** (informar total).
- Rodar `instalar.ps1` (conferir as 3 chaves com `reg query`/`Get-ItemProperty`); rodar 2× (idempotente); testar `-Desinstalar` (some) e reinstalar (volta). Deixar **instalado** ao final.
- Teste direto do host (harness temporário fora do repo): com **8790 parada** (confirmar `netstat` e `curl`), enviar o frame `{"acao":"abrir"}` ao `ctm_native_host.bat` pelo protocolo nativo; colar a resposta; provar `GET /` 200 e **1** listener/PID; invocar de novo com o app no ar → `ja_rodando:true`, mesmo PID, **1** listener; ação desconhecida → erro e **não** sobe; **por fim, matar o servidor que subiu e confirmar 0 listeners** (o gestor fará o clique real com o app parado).
- Reportar o que **não** testou (clique real no navegador fica para o gestor).

## PROIBIDO

- Tocar em `app.py`, `extrator.py`, `ics.py`, `google_agenda*`, rotas, JS/comportamento de `web/`, `content.js`, fluxo `/api/ingest`/`/api/ics`; mudar porta/host padrão.
- Dependência nova, PyInstaller/`.exe`, serviço, tarefa agendada, firewall, admin/HKLM, Playwright/Selenium.
- Mexer em outro projeto; imprimir/commitar `dados/`, `logs/`, `.venv/`, `calendar46.txt`, token ou segredo.
- `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`.
- Abrir navegador real/instalar extensão em perfil de usuário (o gestor mede o clique).

## COMMIT + PUSH

- Identidade `OPENCODE-P09 <p09@2gestor.local>` (nunca a global do Marlon).
- `git add` explícito dos caminhos alterados/novos; mensagem começando `P-09:`; no corpo, trailer:
  `Ordem: sem order_id (ordem direta DEV 2026-12-21; Q-050)`.
- `push` para `origin master` (leva também os 3 commits locais antigos). Se o helper global reclamar de caminho inexistente, usar `'C:/Program Files/Git/cmd/git.exe' -c credential.helper=wincred push origin master`; **se falhar, colar o erro exato**.
- Árvore limpa no fim (ignorados não contam); reportar hash do commit e se o push entrou.

## CONTRATO DE RETORNO (obrigatório)

```
RESULTADO:
status:
arquivos_alterados:
comandos_executados:
evidencia:
nao_testado:
riscos:
proximo_passo:
commit:
push:
```
