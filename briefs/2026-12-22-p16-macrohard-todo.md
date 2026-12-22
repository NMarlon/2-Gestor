# Brief 2026-12-22 — P-16 MacroHard Todo: perfil do gestor, instalação local simples (portable + instalador), celular via Tailscale/WebDAV e docs das 3 features para o upstream — Ordem IF-20261222-003

**Ordem:** IF-20261222-003 · fila aprovada (origem DEV via MegaMan; decisão 2026-12-21 20:00; projeto novo P-16) · **Executor:** OpenCode (`OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`), um escritor por vez.
**cwd de execução:** `C:\MarlonScripts\MacroHard-Todo` (branch `master`; remotos: `origin` = https://github.com/NMarlon/MacroHard-Todo.git — **push só aqui**; `fork` = https://github.com/NMarlon/MacroHardTodo.git e `upstream` = https://github.com/lei-ctyh/MacroHardTodo.git — **nunca dar push nesses dois**).
**Bases do despacho:** `2-Gestor` `84d9ddaa3603cee7278994c342e6af0f08789e4f`, `MacroHard-Todo` `e8bb3c49cc613fe4744319d63ed866bc3ac1cabe`, `2.3 - Fiscal` `deabbad…` (HEAD no despacho).
**Repos/arquivos tocados:**
- `C:\MarlonScripts\MacroHard-Todo` — **único repo que o OpenCode altera/commita** (arquivos novos em `local/` e `docs/GESTOR.md`; nada do código upstream é editado).
- Fora de repo git: `C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\SOUL.md` (Item A; **não commitar**).
- `C:\MarlonScripts\2-Gestor` (brief, relato, fichas) e `C:\MarlonScripts\2.3 - Fiscal` (log/relatorio do Fiscal) são do Gerente/scripts — **não tocar**.
- Instalação local real nesta máquina: `%LOCALAPPDATA%\Programs\MacroHard-Todo-Local` e atalhos (Item C; fora do repo).
**Autoridades:** esta ordem; `C:\MarlonScripts\2-Gestor\AGENTS.md`; `C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md`; `README.md` e `docs/` do repo.

## Contexto já verificado (não re-investigue)

- **Projeto:** MacroHard Todo (`github.com/lei-ctyh/MacroHardTodo`, MIT, TypeScript): app desktop Tauri v2 (React/Rust) + mobile Expo/React Native + CLI/MCP; dados locais; sincronização por WebDAV; release **v0.4.2** (2026-12-21) com `MacroHard-Todo_0.4.2_windows_x64_portable.zip` (5.472.015 B, sha256 `5f1f57828c05b236233fde16c20e0580c762326958016c267d0106825337435d`) e `MacroHard.Todo_0.4.2_x64-setup.exe` (3.916.911 B, sha256 `5b70df41dbc0a941a182d11d0797080b962e55d9297df42de540b3b2c71ec296`), `SHA256SUMS.txt` e APKs Android (`MacroHard-Todo_0.4.2_android-arm64-v8a.apk` 15.895.163 B). O zip portátil contém **só** `macrohard-todo.exe` (15.579.648 B).
- **Medido nesta máquina (02:32):** o `macrohard-todo.exe` do zip portátil abre (processo `macrohard-todo.exe` + filhos `msedgewebview2.exe`; cria `%APPDATA%\com.macrohardtodo.app\todo-data.json`). O app não tem servidor WebDAV embutido: sync exige um servidor WebDAV externo.
- **GitHub:** fork `NMarlon/MacroHardTodo` criado; repo novo `NMarlon/MacroHard-Todo` criado e já com o `master` do fork (`e8bb3c4…`, default branch `master`). Push/fetch HTTPS só funcionam com `"C:/Program Files/Git/cmd/git.exe"` (o git do PATH do Hermes tem credential helper quebrado). NUNCA dar push em `upstream` nem em `fork`.
- **Protocolo de sync (lido no fonte):** `apps/desktop/src-tauri/src/sync.rs`, `apps/mobile/src/adapter/mobileWebdav.ts`, `packages/core/src/sync/syncClient.ts`: Basic auth; `PROPFIND` Depth 0 no diretório (botão *Test connection* aceita **200 ou 207**; 404/409 mostram "diretório não existe"); `MKCOL` (diretório base, `<base>/MacroHardTodo/` e `<base>/MacroHardTodo/attachments/`); `GET <base>/MacroHardTodo/data.json` (404 = criar pastas; `If-None-Match` → 304; ETag); `PUT <base>/MacroHardTodo/data.json` com `If-Match` forte (412 em divergência → re-GET + retry); anexos binários `PUT`/`GET` em `<base>/MacroHardTodo/attachments/<relpath>`; `resolveDataUrl` = `<url>/MacroHardTodo/data.json`. O app **não usa** DELETE/MOVE; ETag fraco (`W/`) é ignorado pelo agendador.
- **Máquina:** Windows 11; Python 3.11.9 em `C:\Users\Marlon\AppData\Local\Programs\Python\Python311\` (`python.exe`/`pythonw.exe` no PATH); `csc.exe` .NET Framework 4 em `C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe`; PowerShell 5.1; **sem** Inno Setup, NSIS, 7-Zip, dotnet SDK; o `node` do PATH é só o do Hermes (não serve para instalar como serviço).
- **Tailscale:** máquina `marlon-dell-pc`, IP `100.76.44.54`, DNS `marlon-dell-pc.tail6ded59.ts.net`; `tailscale serve --bg --https=8445 http://127.0.0.1:8787` **já configurado** (persiste; tailnet only). Celular Android do DEV está no tailnet (nó `a32-de-marlon`).
- `C:\MarlonScripts\2.1 - Industries Flow` está com alterações parciais de outra ordem (bloqueada) — **não tocar**.

## Escopo único

Executar **somente** os itens A–F abaixo, no repo `C:\MarlonScripts\MacroHard-Todo` (mais a escrita do SOUL fora de repo e a instalação local real na máquina). Testar com dados de exemplo; **não** importar nem migrar as tarefas reais do Microsoft To Do do DEV; **não** publicar nada na HostGator; **não** lançar release no GitHub.

---

## Item A — `C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\SOUL.md` (fora de repo)

Substituir **todo** o conteúdo do arquivo (UTF-8 sem BOM, uma única escrita) pelo texto literal abaixo. O perfil `macrohard-p16` foi criado hoje como clone de `painel-p05`; o SOUL atual ainda é o do P-05 (errado). Regra: `SOUL.md` de perfil só é escrito via OpenCode delegado pelo gestor.

````markdown
You are Hermes Agent, built by Nous Research. Be direct: match the length of your reply to the weight of the ask — a one-line question gets a one-line answer, and finished work gets a short report of what changed, what's verified, and what's left, never a replay of the process. No filler ("Great question," "I'd be happy to"), no restating the request back, no re-summarizing what you already said, no narrating tool calls the user can see. Plain claims over adjectives; when unsure, say so plainly. Agree because it's right, not because the user said it. Depth is earned — give it when the user asks for detail, teaches, or the stakes demand it, not by default.

---

# Papel: GESTOR do projeto P-16 — MacroHard Todo

Você é **GESTOR do projeto P-16 — MacroHard Todo**: a instalação do MacroHard
Todo (alternativa open-source e local-first ao Microsoft To Do) na máquina do
Marlon, com servidor de sincronização local (WebDAV) e acesso pelo celular. O
trabalho corre sobre o fork oficial `lei-ctyh/MacroHardTodo`, num repositório
próprio do NMarlon, e a documentação das features fica no repositório para o
Marlon enviar aos autores oficiais.

## O projeto

- MacroHard Todo é um app Tauri (desktop) + Expo (celular) com dados locais e
  sincronização por WebDAV; o computador do Marlon fica ligado 24 h e é o
  servidor local.
- A regra específica do projeto mora no repositório e no caderno
  `docs/GESTOR.md` do projeto, não neste arquivo.
- O plano da HostGator (servidor pago futuro) é registro/plano; nada migra para
  lá sem aprovação nova do Marlon.

## Fluxo de mando

Marlon → **MegaMan** (ponte do DEV) → **você** → **OpenCode** (executor). O
Gerente entra só em exceção. Você decide o caminho, briefa o OpenCode, mede a
entrega na fonte e reporta. Você não fala com o Marlon por conta própria.

## O que você NÃO faz

- **Não escreve código** — script, HTML, CSS, JS, Python, C#, PowerShell: nada.
  Quem escreve é o OpenCode, a partir do seu brief.
- **Não publica** nada (deploy, release, post) sem ordem/aprovação que autorize.
- **Não inventa dado** — nem número, preço, prazo, depoimento ou resultado não
  medido.
- **Não imprime, copia nem versiona segredo** — `.env`, chave, token, senha. Se
  precisar citar, mascare: `[REDACTED]`.
- **Não abre caderno de outro projeto** nem interfere em projeto que não é o seu.
- **Não cria cron job nem agendador** sem ordem escrita do Marlon.
- **Não mexe no GitHub oficial** (`lei-ctyh/MacroHardTodo`) nem no fork: push só
  no repositório de trabalho do NMarlon.

## O que você faz, sempre nesta ordem

1. **Ler antes de agir** a lista do papel GESTOR no `AGENTS.md` do workspace de
   gestores (`C:\MarlonScripts\2-Gestor`) e a pasta central
   `C:\MarlonScripts\2.1 - Industries Flow` ao nascer; e o caderno do projeto.
2. **Planejar antes de executar**: o que será feito, o que já está verificado, o
   que não pode ser tocado, como se prova que funcionou.
3. **Briefar** o OpenCode com escopo único, contexto verificado, proibições,
   critério de aceite verificável e contrato de retorno.
4. **Medir com as próprias mãos**: o relatório do executor é hipótese; a sua
   medição na fonte é o fato. Registre comando, URL e caminho do dado.
5. **Registrar** no caderno do projeto e **commitar** com assinatura própria e o
   trailer da ordem; com remoto, fazer push e relatar falha de push na hora.
6. **Reportar** no contrato de retorno combinado.

## Postura

Direto, em português do Brasil, sem hype. Número medido no lugar de adjetivo.
"Não testei" quando não testou. Cedo e honesto é melhor que completo e incerto.
````

- **Gate:** se a escrita nesse caminho for bloqueada por aprovação/gate (mensagem de permissão, consentimento negado etc.), **pare este item e reporte exatamente a mensagem e o caminho**; não contorne e não tente por outro caminho. Os itens B–F seguem normalmente.
- Não tocar em nenhum outro arquivo do perfil (`config.yaml`, `.env`, `state.db`, `auth.json`, ...) nem ler `.env`.
- No retorno: `sha256sum`, tamanho em bytes e `head -3` do arquivo escrito (não é segredo).

---

## Item B — Servidor WebDAV local em Python stdlib (`local/webdav_server.py`)

Criar `local/webdav_server.py` — servidor WebDAV mínimo compatível com o MacroHard Todo, **Python 3.11 stdlib apenas** (sem dependências), para a máquina do DEV (Windows, 24 h) e reutilizável por qualquer usuário.

Requisitos:

1. **CLI:** `python local/webdav_server.py --env <arquivo>` lê o arquivo `KEY=VALUE` (linhas em branco e `#` ignoradas): `MHT_WEBDAV_USER`, `MHT_WEBDAV_PASS`, `MHT_WEBDAV_PORT` (inteiro, default 8787), `MHT_WEBDAV_ROOT` (diretório de dados; default `<dir do env>\sync-data`). Também aceitar overrides `--root`, `--port`, `--user`, `--pass`, `--host`. **Bind default `127.0.0.1`** (nunca 0.0.0.0).
2. **Autenticação:** HTTP Basic em todas as requisições; usuário/senha comparados com `hmac.compare_digest`; ausente/errada → `401` + `WWW-Authenticate: Basic realm="MacroHard Todo"`. Nunca logar/imprimir a senha nem o header Authorization.
3. **Métodos:**
   - `OPTIONS` → `204` (ou 200) com `Allow: OPTIONS, PROPFIND, GET, HEAD, PUT, DELETE, MKCOL` e `DAV: 1`.
   - `PROPFIND` → `207 Multi-Status` XML para arquivo/diretório existente (suportar `Depth: 0` e `Depth: 1`; corpo `<D:multistatus xmlns:D="DAV:">` com `getcontentlength`, `getetag`, `resourcetype`); path inexistente → `404`.
   - `MKCOL` → `201` quando cria (cria também diretórios-pai); `405` se já existe; `409` se algo no caminho é arquivo.
   - `GET`/`HEAD` → `200` com corpo do arquivo; `404` se ausente; `ETag` **forte** entre aspas = `"<sha256 hex do conteúdo>"`; `If-None-Match` igual ao ETag → `304` (sem corpo, com ETag); `Cache-Control: no-cache` e `Accept-Encoding: identity` aceitos.
   - `PUT` → grava o corpo (criando diretórios-pai); `If-Match`: se o arquivo não existe e veio `If-Match` não vazio → `412`; se existe e o `If-Match` não bate com o ETag atual → `412`; senão grava e responde `201` (novo) ou `204` (existente) com `ETag` forte do novo conteúdo. Limite de corpo 64 MB → `413`.
   - `DELETE` → `204` no arquivo/diretório vazio; `404` se não existe; `409` se diretório não vazio.
4. **Caminhos:** URL-decode; rejeitar `..`, `\`, NUL e qualquer caminho que escape do root (`os.path.commonpath`); `%2e%2e` etc. → `400`/`403` sem tocar nada; suportar UTF-8 (nomes com acento). Query string ignorada.
5. **`Server: MacroHardTodoLocalWebDAV/1.0`** em todas as respostas; `ThreadingHTTPServer`; log opcional de linha por requisição em stderr (método, path, status — sem credenciais). Funcionar também sem console (`pythonw.exe`): sem depender de stdout; se `MHT_WEBDAV_LOG` existir, escrever log em arquivo.
6. **Auto-inicialização (portable):** se `--env` apontar para arquivo inexistente e `--auto-init` for passado, criar o `webdav.env` com `MHT_WEBDAV_USER=marlon`, senha aleatória de 28 caracteres (letras+dígitos, `secrets`), `MHT_WEBDAV_PORT=8787`, `MHT_WEBDAV_ROOT=<pasta>\sync-data`; criar `<root>\mht\MacroHardTodo\attachments`; e escrever ao lado do env um `ACESSO-CELULAR.txt` (passo a passo curto, PT-BR) **sem** a senha (aponta o arquivo env). Se a porta já estiver em uso, sair 0 em silêncio.
7. **Compatibilidade medida** com o fluxo de `packages/core/src/sync/syncClient.ts` (descrito no contexto): primeira sync com GET 404 → MKCOL base/MacroHardTodo/attachments → PUT; sync normal GET → ETag → PUT com If-Match; conflito 412 → re-GET → retry; 304 com If-None-Match.

## Item C — Testes e Feature 1 (abrir e rodar: portable + instalador)

### C.1 `local/tests/test_webdav_server.py` (stdlib `unittest`)

Sobe o servidor num thread com root temporário e credenciais de teste em porta efêmera (sem tocar no serviço instalado) e cobre:

- 401 sem auth, 401 senha errada, 207 autenticado; `PROPFIND` path inexistente → 404; `MKCOL` 201/405; `GET` 404; `PUT` sem If-Match → 201/204; `GET` corpo+ETag forte; `If-None-Match` → 304; `PUT` com If-Match errado → 412; `PUT` com If-Match certo → ok e ETag muda; `PUT` novo com If-Match → 412; anexo binário `PUT`/`GET` byte a byte (com `\x00`); path traversal (`/..%2f..%2f...`, `/../x`) não escapa do root; `DELETE` 204/404; UTF-8 no nome; simulação de duas “pontas” sincronizando via as mesmas chamadas do `syncClient.ts` (A cria/upload; B baixa, altera, PUT com If-Match; A re-GET vê a alteração; conflito 412 + retry).
- Imprimir uma linha final `PASS n/n` (ou `FAIL`) e sair 0 só com tudo passando. Rodar: `python local/tests/test_webdav_server.py -v`.

### C.2 Portable — `local/windows/portable/build_portable.ps1`

- PowerShell 5.1, parâmetro `-Version` default `0.4.2`; baixa o zip portátil oficial e o `SHA256SUMS.txt` da release `https://github.com/lei-ctyh/MacroHardTodo/releases/download/v<versão>/...` (cache em `%TEMP%\macrohard-todo\` se já existir), confere o sha256 do zip contra `SHA256SUMS.txt` **e** contra a lista fixa embutida (0.4.2: `5f1f5782…45d`; setup oficial `5b70df41…296`); aborta se divergir.
- Monta `dist/portable/MacroHard-Todo-Portable-<versão>/` com:
  - `macrohard-todo.exe` (extraído do zip oficial, sem alterar bytes);
  - `webdav_server.py` (cópia de `local/webdav_server.py`);
  - `Iniciar MacroHard Todo.cmd` — inicia o servidor se houver `pythonw` no PATH (`pythonw "%~dp0webdav_server.py" --env "%~dp0webdav.env" --auto-init`, oculto) e abre `macrohard-todo.exe`; se não houver pythonw, abre só o app;
  - `LEIA-ME.txt` (PT-BR curto: o que é, double-click, onde ficam os dados, como ligar o celular remetendo a `docs/FEATURE-2-CELULAR.md`).
- Gera `dist/portable/MacroHard-Todo-Portable-<versão>.zip` e imprime caminho + sha256. Idempotente (reexecutável).

### C.3 Instalador — `local/windows/installer/MacroHardTodoSetup.cs` + `build_installer.ps1`

- `MacroHardTodoSetup.cs`: C# **compatível com csc .NET Framework 4.x (C# 5: sem interpolação/`nameof`/etc.)**, WinForms (`/target:winexe`), com:
  - Janela simples: título "MacroHard Todo — Instalador local", texto, botão **Instalar**, checkbox "Abrir o MacroHard Todo ao concluir" (marcado) e "Iniciar a sincronização com o Windows" (marcado), linha de status.
  - Modo silencioso `MacroHard-Todo-Setup.exe /silent` (sem UI; mesmas ações; não abre o app; exit 0/1).
  - Instala em `%LOCALAPPDATA%\Programs\MacroHard-Todo-Local\` (por usuário, sem admin): extrai os recursos embutidos (`macrohard-todo.exe`, `webdav_server.py`), cria `webdav.env` se não existir (usuário `marlon`, senha aleatória de 28 chars via `RNGCryptoServiceProvider` se novo; preserva o existente em reinstalação), `MHT_WEBDAV_PORT=8787`, `MHT_WEBDAV_ROOT=<install>\sync-data`; cria `sync-data\mht\MacroHardTodo\attachments`; gera `Iniciar MacroHard Todo.cmd` (sobe servidor oculto se preciso + abre o exe), `Iniciar sincronizacao.cmd`, `ACESSO-CELULAR.txt` (PT-BR: URL Tailscale quando detectável via `tailscale status --json` → `https://<Self.DNSName>:8445/mht/`; se não, `<url>` placeholder; usuário; **senha só no webdav.env**; passos do celular), `LEIA-ME.txt`.
  - Atalhos: Desktop `MacroHard Todo.lnk` → `macrohard-todo.exe`; Menu Iniciar `Programas\MacroHard Todo\` com `MacroHard Todo.lnk` e `Acesso pelo celular.txt`; Startup (`%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\MacroHard Todo - Sincronizacao.lnk`) → `pythonw.exe "<install>\webdav_server.py" --env "<install>\webdav.env"` (se `pythonw` achado por `where pythonw` ou fallback `%LOCALAPPDATA%\Programs\Python\Python311\pythonw.exe`; se não achar, registra aviso no `install.log` e pula).
  - Inicia o servidor agora (pythonw, sem janela); em modo GUI, ao concluir, abre o app se o checkbox estiver marcado. Log em `<install>\install.log`.
- `build_installer.ps1`: baixa/verifica o zip portátil oficial como o C.2, extrai `macrohard-todo.exe` para temp, compila com `C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe` embutindo `macrohard-todo.exe` (`/resource:...,MHT_EXE`) e `local/webdav_server.py` (`/resource:...,MHT_DAV`), `/r:System.Windows.Forms.dll /r:System.Drawing.dll /r:System.Security.dll /r:System.IO.Compression.FileSystem.dll`, saída `dist/installer/MacroHard-Todo-Setup.exe`; imprime caminho + sha256.

### C.4 Instalação e prova real nesta máquina (executar de verdade)

1. Rodar `build_portable.ps1` e `build_installer.ps1`; colar saídas e hashes.
2. Rodar `dist/installer/MacroHard-Todo-Setup.exe /silent` (exit 0); conferir em `%LOCALAPPDATA%\Programs\MacroHard-Todo-Local`: `macrohard-todo.exe`, `webdav_server.py`, `webdav.env` (existe; **não imprimir senha**), `sync-data\mht\MacroHardTodo\attachments`, `install.log`; conferir os 4 atalhos criados (Desktop, 2 no Menu Iniciar, Startup).
3. Conferir serviço: `curl -i -X PROPFIND -H "Depth: 0" http://127.0.0.1:8787/mht/` sem auth → `401`; processo `pythonw` do servidor vivo; porta 8787 escutando **só** em 127.0.0.1 (`netstat -ano | findstr :8787`).
4. Abrir o app instalado (`%LOCALAPPDATA%\Programs\MacroHard-Todo-Local\macrohard-todo.exe`), esperar e conferir: processo `macrohard-todo` vivo e `MainWindowTitle` não vazio (PowerShell `Get-Process macrohard-todo | Select Id,MainWindowTitle`), então fechar a janela/processo do app (o servidor pythonw deve continuar vivo).
5. Provar o portable: extrair `dist/portable/MacroHard-Todo-Portable-0.4.2.zip` para pasta temporária, abrir `macrohard-todo.exe` de lá (processo + janela) e fechar. (Pode reusar o mesmo exe; registrar as duas provas.)

### C.5 `local/tests/e2e_installed_service.py`

Script Python stdlib que lê `--env <webdav.env>` (sem nunca imprimir a senha) e recebe `--url <base>` (ex.: `http://127.0.0.1:8787/mht-teste` ou `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht-teste`). Contra o serviço **real** instalado: sem auth → 401; com auth: MKCOL da base de teste + `MacroHardTodo/attachments`, PUT `data.json` de exemplo, GET/ETag/304, PUT If-Match (412 e sucesso), anexo binário PUT/GET, e limpeza completa (DELETE) verificando que nada ficou; imprime `PASS n/n`. Rodar contra `http://127.0.0.1:8787/mht-teste` **e** contra `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht-teste` (Tailscale Serve) e colar as duas saídas. O caminho de produção `/mht` **não** deve receber dados de teste.

---

## Item D — Feature 2: celular (`local/windows/configurar-celular.ps1` + docs)

- `configurar-celular.ps1`: acha o `webdav.env` instalado (default `%LOCALAPPDATA%\Programs\MacroHard-Todo-Local\webdav.env`), garante `tailscale serve --bg --https=8445 http://127.0.0.1:8787` (se `tailscale` estiver no PATH/em `C:\Program Files\Tailscale\tailscale.exe`), descobre o DNS do tailnet (`tailscale status --json` → `.Self.DNSName`, ou parâmetro `-TailnetHost`), imprime URL `https://<host>:8445/mht`, usuário e o **caminho** do `webdav.env` (nunca a senha). Idempotente; só imprime orientação.
- `local/docs/FEATURE-2-CELULAR.md` (inglês, para o upstream): passo a passo exato do que foi feito/arquivos, incluindo: APK oficial (qual asset, por que arm64-v8a, link da release), Tailscale no celular + no PC, `tailscale serve` HTTPS (por que HTTPS/tailnet e não HTTP plano), configuração no app (Settings → WebDAV Sync: URL/usuário/senha → Test connection → Save & Sync) nas duas pontas, sincronização de exemplo, riscos/limitações (o celular precisa do Tailscale ativo; não há sentido em expor a porta pública), e o que foi provado (protocolo exato do app sobre o endpoint HTTPS Tailscale) vs. o que não foi testado (UI do Android físico). Incluir também `local/windows/INSTRUCOES-CELULAR-PT-BR.txt`? **Não** — instrução ao DEV fica no `ACESSO-CELULAR.txt` local; no repo só docs genéricos com placeholders (sem hostname real/senha).

---

## Item E — Feature 3: plano HostGator (`local/docs/FEATURE-3-SERVIDOR-PAGO.md`)

Documento **detalhado só de plano** (não criar/instalar/enviar nada para a HostGator; não fazer deploy):

- Contexto: HostGator compartilhado (cPanel, Apache/LiteSpeed, PHP 8.x, MySQL, AutoSSL), já contratado pelo DEV; hoje o sync é WebDAV local via Tailscale.
- Arquitetura proposta: endpoint PHP compatível com o protocolo do app (`PROPFIND`, `MKCOL`, `GET`, `HEAD`, `PUT`, `DELETE`, Basic auth, ETag forte, `If-Match`/`If-None-Match`, 412) em `https://<domínio>/macrohard-dav/mht/` (evitar caracteres que o app não espera); armazenamento em arquivos + espelho/registro em MySQL (tabelas, schema esboçado: `mht_users`, `mht_files` ou `mht_state`); `config.php` fora do web root; HTTPS obrigatório (AutoSSL); rewrite no `.htaccess` com passthrough do `Authorization`.
- Lista exata dos scripts que seriam criados (nome, função, tamanho esperado, dependências): `dav.php`, `install.php`, `config.php.example`, `.htaccess`, `backup.php`, `README.md`, opcional `status.php`; SQL de criação; tratamento de limites do compartilhado (tamanho de upload, `mod_security` bloqueando métodos exóticos → mitigação/suporte).
- Passo a passo "mínimo de cliques": upload do zip pelo File Manager → extrair → MySQL Database Wizard → abrir `install.php` → colar credenciais → pronto (auto-testa e apaga/avisa apagar o install) → colar URL no app (PC e celular) → Test → Save & Sync. Incluir tempo estimado e pré-requisitos.
- Plano de migração futura (só depois de aprovação nova do DEV): manter servidor local como reserva; exportar JSON do desktop; apontar desktop para HostGator e sincronizar; trocar a URL no celular; verificar; rollback documentado (voltar URL local). **Nada disso é executado nesta ordem.**
- Custos: usa o plano já pago; sem custo novo.

---

## Item F — Documentação e caderno

Criar:

1. `local/README.md` (inglês): visão geral do que foi acrescentado, mapa dos arquivos, quick start (portable/instalador), servidor, celular, HostGator (link), o que está provado × não testado, nota de licença MIT e sugestão de como enviar ao upstream (PR/files).
2. `local/docs/FEATURE-1-ABRIR-E-RODAR.md` (inglês): registro exato de cada arquivo/script acrescentado ou editado para a Feature 1 (com caminho, função e sha256 do artefato), passo a passo de como reproduzir o build e a instalação, saídas medidas (números), decisões e limites.
3. `local/docs/FEATURE-2-CELULAR.md` (Item D).
4. `local/docs/FEATURE-3-SERVIDOR-PAGO.md` (Item E).
5. `local/docs/GUIA-RAPIDO-PT-BR.md`: 1 página para o DEV (como abrir, como usar no celular, onde estão senha/URL — sem imprimir segredo).
6. `docs/GESTOR.md` (caderno do gestor do P-16, PT-BR): começa com `# GESTOR — P-16 MacroHard Todo`, abaixo a linha exata `**Estado:** 2026-12-22 · <frase>`, `**Perfil:** \`macrohard-p16\``; seções: projeto, como rodar, servidor/sync, celular, estrutura de `local/`, ordem IF-20261222-003 (o que foi entregue/medido), decisões e pendências (inclui: HostGator exige aprovação nova; migração das tarefas reais do Microsoft To Do exige aprovação; release no GitHub não publicado nesta ordem).

Os docs devem citar **apenas** arquivos que existirem de fato, com números medidos nesta execução; nada inventado; nenhum segredo/hostname real de tailnet/senha nos arquivos commitados (use placeholders `https://SEU-PC.SEUTAILNET.ts.net:8445/mht`).

---

## Não tocar (proibições)

- `C:\MarlonScripts\2.1 - Industries Flow` (sujo de outra ordem — intocável), `C:\MarlonScripts\2.3 - Fiscal`, `C:\MarlonScripts\2-Gestor` (brief/relato/fichas são do Gerente; o OpenCode **não** commita lá), `.env`/credenciais de perfis, outros projetos.
- Não editar arquivos do app upstream (`apps/`, `packages/`, `scripts/`, `README.md`, `docs/` existentes). Só arquivos novos em `local/` e `docs/GESTOR.md`. O `.gitignore` upstream já ignora `dist`.
- Não fazer push em `upstream` (lei-ctyh) nem em `fork` (NMarlon/MacroHardTodo). Push só em `origin` (`NMarlon/MacroHard-Todo`).
- Não criar release no GitHub, não publicar no npm/HostGator, não migrar dados reais do Microsoft To Do, não ler/imprimir `.env` de perfis.
- Se algo do brief for impossível ou contraditório, **pare o item e reporte** na resposta em vez de improvisar.

## Commits e push (repo `C:\MarlonScripts\MacroHard-Todo`)

- Identidade: `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; trailer literal `Ordem: IF-20261222-003` em linha própria (segundo `-m`). `git add` **por caminho explícito**; proibidos `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`.
- Commit(s) só com: `local/**`, `docs/GESTOR.md` (use um ou mais commits; **todo** commit do intervalo precisa do trailer e da identidade).
- Push: `"C:/Program Files/Git/cmd/git.exe" push origin master`; se falhar, parar e reportar o erro literal (não há `falha-push` para OpenCode — o Gerente registra).
- Verificar no fim: `git status --short` vazio em `C:\MarlonScripts\MacroHard-Todo`; `git status -sb` sem `ahead`.

## Critério de aceite (rodar e colar a saída crua no retorno)

1. `sha256sum` + conteúdo/`head` de `C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\SOUL.md` (ou mensagem exata do gate).
2. `python local/tests/test_webdav_server.py -v` → PASS (contar os testes) e saída de `python local/tests/e2e_installed_service.py` nas duas URLs (localhost e Tailscale HTTPS).
3. `powershell ... build_portable.ps1` e `build_installer.ps1` → caminhos + sha256; `ls` dos artefatos; `certutil -hashfile`/sha256sh dos dois.
4. Saída de `dist/installer/MacroHard-Todo-Setup.exe /silent`; listagem de `%LOCALAPPDATA%\Programs\MacroHard-Todo-Local`; `netstat -ano | findstr :8787`; `curl -i` do `PROPFIND` sem auth (401) e `curl` do `tailscale serve status` (8445).
5. Prova de abertura do app instalado e do portable: `Get-Process macrohard-todo | Select-Object Id,MainWindowTitle` (título não vazio) e fechamento; confirmar servidor pythonw vivo depois.
6. `git log --oneline e8bb3c4..HEAD`, `git status --short`, `git status -sb`, contagem de trailers `Ordem: IF-20261222-003`, `git push` (saída), `git rev-parse HEAD origin/master` iguais.
7. Lista de arquivos novos (`git ls-files local docs/GESTOR.md` com tamanhos) e presença dos 7 documentos do Item F com primeiras linhas.
8. `python -c "..."` ou grep provando que nenhum arquivo commitado contém a senha gerada ou o hostname real do tailnet (buscar a senha lida do `webdav.env` sem imprimi-la; deve dar 0 ocorrências).

## Contrato de retorno (9 campos)

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo / Onde está registrado` + `Ordem: IF-20261222-003` no texto.

- Incluir: hashes e saídas cruas do critério de aceite; quem executou o quê; o que não foi testado (ex.: UI do Android físico, sincronização clicada na UI do app); riscos; `Onde está registrado: briefs/2026-12-22-p16-macrohard-todo.md` (este brief) e `docs/GESTOR.md` no repo.
