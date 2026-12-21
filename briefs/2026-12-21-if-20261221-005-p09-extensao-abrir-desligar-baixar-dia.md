# Ordem IF-20261221-005 · P-09 — Extensão: abrir o app ao clicar, desligar o servidor local e Baixar .ics no Dia (T-P09-011)

**Data:** 2026-12-21 · **Projeto:** P-09 (Calendário CTM → ICS) · **Executor:** OpenCode (`OPENCODE-P09 <p09@2gestor.local>`)
**Dir/repo:** `C:\MarlonScripts\80 - CTM` · **Branch:** `master` · **remoto:** `origin` = `https://github.com/NMarlon/ctm-calendario-ics.git`
**Ordem:** `IF-20261221-005` (fila aprovada, despachada). Todo commit desta entrega leva no trailer: `Ordem: IF-20261221-005`.

## RESULTADO ESPERADO

O DEV NMarlon testou a extensão 1.2.0 no perfil dele do Dia (2026-12-21): "a extensão ficou muito boa" e pediu três ajustes. Entregue os três, com testes e evidência medida no Dia (não só no Edge):

1. **Abrir o app ao clicar na extensão.** Ao clicar no ícone da extensão, abrir o app local automaticamente: subir o servidor se estiver parado (host nativo existente) **e** abrir ou focar a aba `http://127.0.0.1:8790/`, sem precisar clicar em "Abrir o app" depois. O popup continua funcional para "Enviar a semana desta aba" e "Baixar .ics" (e o botão "Abrir o app" continua como retry manual). Com o app já no ar, novo clique só foca a aba (não duplica processo nem aba).
2. **Botão para desligar o servidor local no popup**, junto dos outros botões. Desliga o processo do app local de verdade (porta 8790 sem listener, nenhum `app.py` órfão), funciona **qualquer que seja quem subiu o servidor** (host nativo, hub TrayProjects, `Abrir CTM.bat`) e **não mata processo que não seja o app CTM** (valida identidade antes; se a porta estiver com outro processo, informa e não mata). Sem janela de console. O popup, relendo o estado, mostra offline corretamente; clicar de novo na extensão sobe tudo outra vez (item 1). Atualize o texto de offline do popup para refletir o novo comportamento (hoje diz "clique em Abrir o app para iniciar").
3. **Corrigir o BUG: "Baixar .ics" do popup NÃO baixa no perfil Dia do DEV**, embora baixar dentro do app local (`http://127.0.0.1:8790`, botão `#btnBaixar`) funcione no mesmo perfil/máquina. A medição anterior (T-P09-010) foi feita **só no Edge**, com o popup aberto como aba; reproduza no **Dia**, ache a **causa raiz da diferença Dia vs Edge** com evidência medida e corrija. Aceitação: clique real em "Baixar .ics" no popup no Dia baixa o arquivo em `Downloads` como `ctm-AAAA-MM-DD.ics` com os VEVENTs conferindo com `/api/ics` (ex.: 24 `VEVENT` na semana 21–26/12/2026); o envio da semana pelo popup no Dia dispara o download automático (uma vez) e o arquivo aparece; o botão `#btnBaixar` do app local continua baixando; o Edge continua funcionando (regressão medida em Edge, perfil temporário serve).

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- **Repo `80 - CTM` limpo em `5bd5d31`** (`master` = `origin/master`; T-P09-010 aceita e commitada). Branch atual limpa.
- **Extensão atual 1.2.0** (`extensao/manifest.json`): `permissions` = `activeTab`, `scripting`, `storage`, `nativeMessaging`, `downloads`; `host_permissions` = 3 hosts do Outlook + `http://127.0.0.1:8790/*`; `action.default_popup` = `popup.html`; sem `key`, sem `tabs`, sem `cookies`, sem `<all_urls>`. ID **`njifcmkmbhligolaijbmnfjnfbnonafm`** derivado do caminho `C:\MarlonScripts\80 - CTM\extensao` — **não mover `extensao/` nem pôr `key`**, senão quebra `allowed_origins`.
- **Extensão carregada unpacked no Dia**, perfil em uso `%LOCALAPPDATA%\Packages\TheBrowserCompany.Dia_ttt1ap7aakyb4\LocalCache\Local\Dia\User Data\Profile 2`, caminho `C:\MarlonScripts\80 - CTM\extensao`. Exe do Dia usado nas medições anteriores (Dia 1.11.1.2, perfil temporário isolado via CDP): `C:\Users\Marlon\AppData\Local\Microsoft\WindowsApps\TheBrowserCompany.Dia_ttt1ap7aakyb4\Dia.exe` (o alias `WindowsApps\Dia.exe` redireciona para a instância aberta; para perfil isolado use o exe com `--user-data-dir` temporário e `--load-extension`, como nas medições anteriores; Edge 159 também está instalado para a regressão).
- **Host nativo `com.ctm.abrir`**: registro HKCU em `Software\Chromium\NativeMessagingHosts`, `Software\Google\Chrome\NativeMessagingHosts`, `Software\Microsoft\Edge\NativeMessagingHosts` apontando para `C:\MarlonScripts\80 - CTM\extensao\native_host\com.ctm.abrir.json`; `allowed_origins` = `chrome-extension://njifcmkmbhligolaijbmnfjnfbnonafm/`. Hoje `ctm_native_host.py` aceita **só** `{"acao":"abrir"}` (chave exata), com comando fixo, sem shell, log em `logs\native-host.log` (sem segredo), mutex `Local\CTM_AbrirApp`, sobe `app.py` com `.venv\Scripts\python.exe` via `CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP` (sem `DETACHED_PROCESS` — lição (m)), `CTM_PORT=8790`, stdin DEVNULL, stdout/stderr append em `logs\ctm-8790.log`. `consultar_status()` já classifica `no_ar` / `ocupada` / `fora` e `parece_app()` valida JSON com `porta` e `fuso`.
- **Processo do app hoje (medido):** o PID que escuta em `127.0.0.1:8790` é o Python real filho do launcher do `.venv`; `Win32_Process.CommandLine` do PID = `"C:\Users\Marlon\AppData\Local\Programs\Python\Python311\python.exe" -u "C:\MarlonScripts\80 - CTM\app.py"` e o pai = `"C:\MarlonScripts\80 - CTM\.venv\Scripts\python.exe" -u "C:\MarlonScripts\80 - CTM\app.py"` (o launcher do venv no Windows é um redirector que gera filho). O tray usa `processo_match` = `80 - CTM.*app\.py` e derruba a árvore. O hub (`%LOCALAPPDATA%\TrayProjects`) usa `pids.json` + health `/api/status`; **não toque em `tray/` nem em `%LOCALAPPDATA%\TrayProjects`**.
- **`background.js` hoje:** `lerStatus()`, `obterToken(status)` (lê `/capture.js` se `/api/status` não trouxer token — extensão tem outra origem), `enviar(html)`, `abrirApp()` → se `lerStatus()` ok só `abrirOuFocarAba()`, senão `chamarHostNativo({acao:"abrir"})` e abre/foca `http://127.0.0.1:8790/` (`chrome.tabs.query` por `APP + "/*"` → `tabs.update({active:true})` + `windows.update({focused:true})`, ou `tabs.create`); `baixarIcs()`: `lerStatus` → offline sobe pelo host nativo `{acao:"abrir"}` **sem** abrir aba e reconsulta status → checa `tem_captura` → `obterToken` → `fetch /api/ics?token=...` (timeout 8 s) → lê bytes → monta **data URL** `data:text/calendar;charset=utf-8;base64,...` → `chrome.downloads.download({url: dataUrl, filename, conflictAction:"overwrite", saveAs:false})`; messages `abrirApp`, `enviar`, `baixarIcs`, `status`.
- **`popup.js` hoje:** ao abrir só roda `carregarStatus()` (não abre o app, não baixa); `#btnEnviar` (`enviarDaAba`: pega aba ativa com `chrome.tabs.query({active:true,currentWindow:true})`, exige host do Outlook se houver URL, `capturar` no content script, `enviar`, depois `baixarIcs()` uma vez); `#btnBaixarIcs` (`baixarIcsPeloBotao` → background `baixarIcs` → mostra `Baixado: <arquivo> (<N> eventos).` ou `Falha: …`); `#abrirApp` (`abrirApp` → background `abrirApp` → `App iniciado e aberto.`/`App aberto.`); popup não faz `fetch` e não tem token; estado offline mostra `App offline: clique em Abrir o app para iniciar.`.
- **`app.py` (NÃO ALTERAR nesta tarefa):** `/api/status` devolve `semana`, `total`, `tem_captura`, `fuso`, `porta`, `quando` (token só same-origin/token); `/api/ics` exige token via query ou same-origin (403), 409 JSON sem captura, 200 com `Content-Disposition: attachment; filename="ctm-AAAA-MM-DD.ics"` e `X-CTM-Eventos`, sem CORS; reinício restaura a última captura de `dados\capturas\*.json`. **Não altere `app.py`** (se achar indispensável, pare e reporte — não invente rota nova).
- **BUG do item 3 — o que se sabe:** no Edge (perfil temporário, popup aberto como **aba** `chrome-extension://.../popup.html` e aba Outlook fixture ativa) `#btnBaixarIcs` e o auto-download pós-envio gravaram `ctm-2026-12-21.ics` (10.283 B, 24 `VEVENT`). No Dia real do DEV (perfil Profile 2, popup ancorado real), depois do Reload em `dia://extensions`, o clique em "Baixar .ics" **não baixou**. Baixar no site local (`#btnBaixar` em `127.0.0.1:8790`) funciona no mesmo perfil/máquina. **Causa raiz ainda não medida** — hipóteses a testar (não são conclusão): (a) `chrome.downloads` indisponível/erro no Dia (`lastError`, API ausente no service worker, callback com erro); (b) data URL rejeitada/tratada diferente pelo gerenciador de downloads do Dia; (c) diferença popup real × popup-como-aba (fecho/ciclo de vida do popup/service worker); (d) pasta de download do Dia difere de `C:\Users\Marlon\Downloads`; (e) `saveAs:false`/`conflictAction` ignorados. **Meça antes de corrigir** e registre a evidência exata (retorno de `chrome.downloads.download`, `chrome.runtime.lastError`, `chrome.downloads.search`, console do service worker/popup, existência do arquivo em Downloads, comparação Edge × Dia).
- **Suíte atual:** `146/146 OK` (`C:\MarlonScripts\80 - CTM\.venv\Scripts\python.exe -m unittest discover -s testes`). `node` v26.12.1 disponível (`node --check`). `dados/`, `logs/`, `.venv/`, `calendar46.txt`, `.env` são proibidos de imprimir/commitar. `dados\capturas\` tem a última captura real (24 eventos, semana 21–26/12/2026) — pode ser usada para os testes sem imprimir conteúdo; `calendar46.txt` é a amostra de 30 eventos.

## O QUE FAZER (escopo único — os três itens juntos)

### 1. Popup: abrir o app automaticamente ao clicar na extensão

- `extensao/popup.js`: ao abrir o popup (clique no ícone da extensão), disparar **automaticamente uma vez** o fluxo `abrirApp` do background (mensagem `{type:"abrirApp"}` ou equivalente), sem esperar clique em `#abrirApp`:
  - servidor parado → o host nativo `com.ctm.abrir` (`{acao:"abrir"}`, já existente) sobe o servidor sem janela e a extensão abre/foca `http://127.0.0.1:8790/` (fluxo atual de `abrirOuFocarAba`);
  - servidor no ar → só abre/foca a aba existente; **nunca** duplica processo nem aba (se já houver aba do app, reutiliza; se houver chamadas concorrentes auto+manual, não cria duas abas — proteja no background);
  - mostrar o retorno em `#resultadoAbrir` (`App iniciado e aberto.` / `App aberto.` / `Falha: …`) e recarregar o status (`carregarStatus`) para exibir `App online`; falha do host (não instalado) mostra a orientação atual (Instalar Extensao CTM.bat + Reload) sem quebrar o restante;
  - **não** disparar download ao abrir;
  - manter `#abrirApp` como ação manual/retry (idempotente) e o popup **funcional**: `#btnEnviar` e `#btnBaixarIcs` continuam funcionando depois do auto-open. Atenção: se o auto-open focar a aba do app, a aba ativa pode deixar de ser o Outlook — `enviarDaAba` deve continuar enviando a aba do Outlook que estava ativa quando o popup abriu (guarde o id/alvo no início do popup, ou equivalente), e `#btnBaixarIcs`/`#btnDesligar` devem funcionar normalmente. O botão/estado **Offline** do popup deve orientar o novo comportamento (ex.: "App offline: clique no ícone da extensão para abrir o app."; mantenha o texto claro).
- Manifest continua com `action.default_popup: "popup.html"` (o clique no ícone abre o popup e o popup auto-dispara o app). Não adicionar permissões novas para isso.

### 2. Botão "Desligar servidor" no popup + nova ação do host nativo

- `extensao/native_host/ctm_native_host.py`:
  - aceitar **somente** `{"acao":"abrir"}` e `{"acao":"desligar"}` (chaves exatas; qualquer chave extra/valor diferente → `{"ok": false, "erro": "acao nao permitida"}` sem executar nada). Revisar a segurança: comando fixo, sem shell, sem parâmetro vindo da mensagem, sem ler token/`dados\config.json`, log em `logs\native-host.log` (`acao=desligar resultado=...`), sem segredo.
  - `desligar`:
    - se o app não está no ar (status `fora` e porta sem listener) → resposta ok de "já parado" (ex.: `{"ok": true, "ja_parado": true}`), sem erro;
    - se a porta 8790 responde algo que **não** é o app CTM (`consultar_status()` → `ocupada` / `parece_app` falso) → `{"ok": false, "erro": "porta 8790 ocupada por outro processo"}` e **não** mata nada;
    - se o app está no ar: descobrir o PID que escuta em `127.0.0.1:8790`; **validar identidade** antes de encerrar — o processo precisa ser o app CTM desta pasta (command line/comando contém `C:\MarlonScripts\80 - CTM\app.py`/`80 - CTM.*app\.py` e/ou executável do Python/`.venv` do projeto + `/api/status` respondeu `parece_app`). Se o PID da porta não casar com o app CTM → `{"ok": false, "erro": ...}` com o motivo, **sem matar**. Se casar, encerrar o processo do app (e o launcher/árvore do `.venv`, se houver) **sem janela de console**, esperar até a porta 8790 ficar sem listener e `/api/status` falhar; responder `{"ok": true, "desligado": true, "pid": N}` (ou erro se não conseguiu). Garantir que não sobra `app.py` órfão (incluindo launcher do `.venv`), e que funciona quando o servidor foi subido pelo host nativo, pelo hub TrayProjects ou por `Abrir CTM.bat` (não depender de `pids.json` do hub). Não usar `shell=True`; subprocessos auxiliares (se houver, ex.: consulta CIM) com `CREATE_NO_WINDOW`.
  - `abrir` continua exatamente como hoje (mesmos retornos, mutex, espera).
- `extensao/background.js`: handler `msg.type === "desligarServidor"` → chama `chamarHostNativo({acao:"desligar"})`, devolve `{ok, desligado, ja_parado, erro?}`; tratar host ausente com a orientação atual. Após desligar, `lerStatus()` deve falhar (offline).
- `extensao/popup.html/css/js`: novo botão (ex.: `#btnDesligar`, texto "Desligar servidor", junto dos outros botões, inclusive o de baixar) + área de resultado (`role="status"`). Clique → desabilita/"Desligando…" → manda `{type:"desligarServidor"}` → mostra `Servidor desligado.` / `App já estava desligado.` / `Falha: …`; em seguida **reler o status** (`carregarStatus`) e exibir **App offline** (não "online"). Clicar de novo no ícone da extensão deve subir tudo outra vez (item 1). Sem janela de console.

### 3. Corrigir "Baixar .ics" no Dia e medir a causa raiz Dia × Edge

- **Primeiro reproduzir e medir a causa raiz no Dia** (perfil temporário isolado do Dia, extensão unpacked do mesmo caminho; perfil do DEV `Profile 2` não deve ser usado/alterado):
  - app no ar com a última captura real (`dados\capturas`, sem imprimir conteúdo) ou captura fixture; abrir o popup (teste tanto como página/aba quanto no formato que reproduzir o sintoma) e clicar de verdade em `#btnBaixarIcs`; capturar o erro exato (console do service worker/popup, `chrome.runtime.lastError`, retorno/estado em `chrome.downloads.search`, existência do arquivo em `Downloads`, e o mesmo no Edge para comparação). Registrar a causa raiz medida com a evidência (o que falhou exatamente no Dia e por que no Edge funcionou).
- **Corrigir** mantendo as regras: **token nunca** em URL de download, nome de arquivo, log ou mensagem de erro; `/api/ics` continua protegido (token ou same-origin; **sem CORS novo**); sem `key`, sem `<all_urls>`, sem `tabs`/`cookies`; sem novas `host_permissions`; sem alterar `app.py`. Opções permitidas conforme a medição (escolha a que funcionar no Dia e no Edge, documentando): manter `chrome.downloads.download` com URL/forma suportada pelo Dia; gerar blob URL em contexto de página da extensão (popup) e baixar por `chrome.downloads.download`/`<a download>`; se o problema for o service worker/popup fechando, executar o download no contexto adequado; se precisar de nova permissão do manifest, só se estritamente necessário e justificada (evite).
- Subir `manifest.json` para `version` **1.3.0** (mudou manifest/popup/background). O passo único do NMarlon será **Reload em `dia://extensions`**.

### 4. Testes e documentação do projeto

- `testes/test_native_host.py`: allowlist com `desligar` (aceita só `{"acao":"abrir"}`/`{"acao":"desligar"}`, rejeita chaves extras/outras ações sem executar), caminho `desligar` (já parado, porta ocupada por não-app não mata, valida identidade, encerra e confirma porta livre, erro quando não consegue), log sem token, sem porta/processo real (mocks).
- `testes/test_extensao.py`: manifest `1.3.0` (sem `key`/`tabs`/`cookies`/`<all_urls>`); popup com auto-open no load (chama `abrirApp` uma vez, mantém `#abrirApp`, botões enviar/baixar/desligar presentes e funcionais, textos de offline atualizados); background com `desligarServidor`/chamada `{acao:"desligar"}`; `baixarIcs` conforme a correção; token fora de URL de download/nome/erros; preservar testes existentes.
- `node --check` em `background.js`, `popup.js` e `content.js`.
- Rodar `.venv\Scripts\python.exe -m unittest discover -s testes -v` → **todos OK** (informar o número).
- Docs do projeto: `DOCS/00-INDICE.md`, `DOCS/02-ARQUITETURA.md`, `DOCS/03-ERROS-E-APRENDIZADOS.md` (lições novas: auto-open do popup; desligar com validação de identidade e sem console; **causa raiz Dia × Edge do download** com a evidência), `DOCS/04-TAREFAS.md` (bloco **T-P09-011** + linha no Histórico), `README.md`, `extensao/README.md` (novo comportamento, botão Desligar, auto-open, versão 1.3.0, Reload `dia://extensions`). **Não editar `DOCS/GESTOR/GESTOR.md`.** Pode atualizar `testes/test_app.py`/outros apenas se indispensável (não alterar `app.py`).
- Deixar a porta 8790 **parada** (0 listener) e a árvore limpa no fim. Não apagar arquivos de `dados/`/`logs/` do usuário.

## PROIBIDO

- Tocar em `tray/`, `tray/icons/`, `%LOCALAPPDATA%\TrayProjects`, `DOCS/GESTOR/GESTOR.md`, `Instalar Extensao CTM.bat`, `instalar.ps1` e `com.ctm.abrir.json` (o registro HKCU já está certo; `allowed_origins` inalterado). Não mover `extensao/` nem pôr `key` no manifest.
- Alterar `app.py`, `captura_salva.py`, `extrator.py`, `ics.py`, `modelo.py`, `google_*`, `rotas_google.py`, `oauth_local.py`, `web/`, porta/host padrão, parser. Se a correção do item 3 exigir mudança no app, **pare e reporte** sem alterar.
- Implementar envio direto ao Google/OAuth; abrir CORS em `/api/ics`; pôr token em URL de download/log/erro/nome de arquivo; imprimir/commitar `dados/`, `logs/`, `.venv/`, `calendar46.txt`, `.env`, token ou captura.
- `git add -A`/`git add .`/`commit -a`/`--amend`/`rebase`/`push --force`; outra identidade; mexer em outro projeto; rodar `despachante.py relato`/`fechar`.
- Usar o perfil `Profile 2` do Dia do Marlon (pode ter sessão aberta); use perfil temporário isolado do Dia (e do Edge na regressão).

## COMMIT + PUSH

- Identidade **`OPENCODE-P09 <p09@2gestor.local>`**; `git add` explícito só dos arquivos desta tarefa; mensagem começando `P-09:`; trailer **`Ordem: IF-20261221-005`**.
- `push origin master` (se o helper reclamar, `'C:/Program Files/Git/cmd/git.exe' -c credential.helper=wincred push origin master`); se falhar, cole o erro exato. Árvore limpa no fim (ignorados não contam); reporte hash, status do push e o `ses_...` da sessão se disponível.

## CONTRATO DE RETORNO (obrigatório)

```
RESULTADO:
status:
causa_raiz_item3: (o que falhou no Dia exatamente, como mediu, e por que o Edge funcionava)
arquivos_alterados:
comandos_executados:
evidencia: (testes, medições Dia e Edge, porta parada, log sem token)
nao_testado:
riscos:
proximo_passo:
commit:
push:
```
