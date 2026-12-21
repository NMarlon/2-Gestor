# T-P09-010 — Baixar .ics funcionando no app + download direto pela extensão (automático pós-envio e botão)

**Data:** 2026-12-21 · **Projeto:** P-09 (Calendário CTM → ICS) · **Executor:** OpenCode (`OPENCODE-P09`)
**Dir/repo:** `C:\MarlonScripts\80 - CTM` · **Branch:** `master` · **remoto:** `origin` = `https://github.com/NMarlon/ctm-calendario-ics.git` (privado)
**Ordem:** DEV 21/12 via ponte, **prioridade máxima**, **sem `order_id`** (despachante inexistente, `Q-050`; pôr no trailer do commit: `Ordem: sem order_id (ordem direta DEV 2026-12-21; Q-050)`).

## RESULTADO ESPERADO

1. **App local — botão “Baixar .ICS” funciona de verdade:**
   - a página aberta se atualiza sozinha quando a extensão envia a semana (sem reload manual): o botão ativa e o clique baixa o `.ics`;
   - reiniciar o servidor (tray / “Abrir o app” / fechar e abrir) **não perde a última captura**: ao subir, o app restaura a captura mais recente de `dados\capturas\*.json` (`/api/status` com `tem_captura:true`, total e semana certos; `/api/eventos` com os eventos; `/api/ics` com os VEVENTs);
   - o clique real baixa `ctm-AAAA-MM-DD.ics` (ex.: `ctm-2026-12-21.ics`, 24 `VEVENT` para a semana 21–26/12/2026);
   - `/api/ics` continua protegido como hoje (token ou same-origin; sem CORS aberto) e **sem captura** responde erro claro em vez de arquivo vazio.
2. **Extensão — botão “Baixar .ics” no popup** baixa o `.ics` da última captura direto pelo popup, **sem abrir o app local**. Ao **enviar a semana com sucesso pelo popup**, o download acontece **automaticamente em seguida, uma vez**, com retorno visível no popup (**nome do arquivo e quantidade de eventos**). O botão continua no popup para baixar de novo quando quiser.
3. **App offline ao clicar em “Baixar .ics”:** o background sobe o servidor pelo mecanismo que já existe (Native Messaging `com.ctm.abrir`, `{acao:"abrir"}`), **sem abrir a aba do app**, espera o status e baixa. Se ainda **não houver captura nenhuma** (online ou recém-subido), o popup diz isso claramente e **não** baixa arquivo vazio nem falha em silêncio.
4. **Segurança preservada:** download protegido como hoje; token nunca em log, em erro ou na URL do download; sem abrir CORS desnecessário; sem mover `extensao/`; sem `key` no manifest; `allowed_origins` do host intocado. Permissão nova no manifest só se indispensável (`downloads` é aceita e deve ser justificada no relato e no README).
5. **Não implementar** o envio direto ao Google (tarefa futura). **Não mexer** no fluxo de captura/envio que já funciona além do necessário para o pós-envio/baixar.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- **Repo limpo em `15271b5`** (T-P09-009 commitado e `push` OK às 09:47:51, autor `OPENCODE-P09`). Não há mudanças não commitadas do TrayProjects para preservar — e **não toque** em `tray/`, `tray/icons/`, `extensao/native_host/`, `DOCS/GESTOR/GESTOR.md` nem no registro do hub.
- **Causa raiz medida pelo gestor (21/12 ~09:52–09:55, Edge real + curl):**
  1. **Página do app não se atualiza após o envio da extensão.** `web/index.html` só chama `refresh()` no load e depois de ações próprias (não há polling nem listener de `focus`/`visibilitychange`). Evidência: com o app no ar e a página aberta mostrando `total=0`, `0` linhas, `#btnBaixar href="#" aria-disabled="true"`, um `POST /api/ingest?token=...` com `dados\capturas\20261221T124518_671911.html` (24 eventos, semana 21–26/12/2026) respondeu 200 e `/api/status` passou a `total:24, tem_captura:true`; **a aba aberta continuou** `href="#"`, disabled, total 0. Após reload: `href="/api/ics?token=..."`, 24 linhas; clique → baixou `C:\Users\Marlon\Downloads\ctm-2026-12-21.ics` (10.283 B, 24 `VEVENT`, CRLF). Isso reproduz o print do Marlon de 09:45 (barra de status `127.0.0.1:8790/#`).
  2. **Reiniciar o servidor perde a última captura.** `_last` em `app.py` (~linhas 149–160) é só memória; no start fica `tem_captura:false`, `eventos:[]` mesmo existindo `dados\capturas\20261221T124518_671911.json` no disco (payload: `semana` 21–26/12/2026 derivada, `total:24`, `nao_interpretados:0`, `ignorados:6`, 24 dicts de eventos). Evidência: app recém-subido → `/api/status {total:0, tem_captura:false}`, `/api/eventos` 0; página `href="#"`. Já existe `captura_salva.py` que reconstrói `Evento[]` do último JSON (usado pelo Google), mas `app.py` nunca restaura `_last` no start. (Reinícios acontecem pelo tray/T-P09-009 e pelo host “Abrir o app”.)
  3. **`/api/ics` sem captura** hoje devolve 200 com ICS vazio (0 `VEVENT`) — precisa virar erro claro no servidor e a extensão checa `tem_captura` antes de baixar.
- **Rota `/api/ics` atual (`app.py` ~439):** exige token via query **ou** same-origin; responde `Content-Type` ICS, `Content-Disposition: attachment; filename="ctm-AAAA-MM-DD.ics"`, header `X-CTM-Eventos`; **sem** `Access-Control-Allow-Origin`. Token inválido → 403. `_same_origin()` considera sem `Origin` + `Sec-Fetch-Site` same-origin/none.
- **Extensão atual (`1.1.0`):** manifest MV3 permissions `activeTab`, `scripting`, `storage`, `nativeMessaging`; hosts Outlook (3) + `http://127.0.0.1:8790/*`. `background.js` tem `lerStatus()`, `obterToken(status)` (lê `/capture.js` quando `/api/status` não traz token — extensão tem outra origem), `enviar(html)` (POST `/api/ingest?token=`), `abrirApp()`/`chamarHostNativo({acao:"abrir"})` (host `com.ctm.abrir`), `abrirOuFocarAba()`. `popup.js` tem `enviarDaAba()` (mostra “Enviado: N eventos. Semana …”) e `abrirApp()`. `content.js` só lê `[data-app-section="Surface_Week"]` e responde `{type:"capturar"}`.
- **ID da extensão:** `njifcmkmbhligolaijbmnfjnfbnonafm` (derivado do caminho `C:\MarlonScripts\80 - CTM\extensao`; **não mover a pasta, não pôr `key`**). Host nativo já registrado em HKCU (Chromium/Google Chrome/Edge) e funcionando no Edge; `logs\native-host.log` sem segredo.
- **Ambiente:** `.venv\Scripts\python.exe` 3.11.9; suíte atual **138/138 OK** (rodada T-P09-009); `node` v26.12.1 disponível para `node --check`. `dados/`, `logs/`, `.venv/`, `calendar46.txt` são gitignored; `dados\config.json` tem token — **nunca imprimir/commitar**. `calendar46.txt` é a amostra real de 30 eventos (gabarito).
- **Não inferir nada:** se algo do código atual divergir deste contexto, pare e reporte.

## O QUE FAZER (escopo único)

### 1. Servidor (`app.py`; `captura_salva.py` se preciso)

- **Restaurar a última captura do disco no start** (`dados\capturas\*.json` mais recente por nome/timestamp), de forma testável (ex.: função `restaurar_ultima_captura()` chamada no start do servidor/`make_server`):
  - preencher `_last`: `semana` (objeto `Semana` com `inicio`, `fim`, `detectada`, `aviso` do payload), `total`, `nao_interpretados`, `ignorados`, `eventos` (lista de dicts do payload, para `/api/eventos`), `_eventos` (`Evento[]` reconstruído — pode estender `captura_salva.py`, mantendo `carregar()` intacto para `google_agenda`), `tem_captura=True`, `quando`, `avisos`, `captura_arquivo` se couber;
  - arquivo ausente/corrompido/inválido → mantém estado vazio, sem derrubar o servidor;
  - não quebrar testes existentes que usam `DADOS_DIR`/`CAPTURAS_DIR` temporários (restaurar do diretório corrente no momento da chamada).
- **`GET /api/ics` sem captura:** responder **409** JSON `{"ok": false, "erro": "Nenhuma captura ainda: envie a semana do Outlook antes de baixar o .ics."}` (sem `Content-Disposition`/anexo). Manter 403 para token/same-origin inválido e o 200/headers atuais quando há captura. **Sem CORS novo.**
- Não alterar mais nada de rotas, parser, `ics.py`, Google, `extrator.py`, `modelo.py`.

### 2. UI do app (`web/index.html`)

- **Atualização automática do estado** quando a captura chega pela extensão: polling de `/api/status` (ex.: a cada 2 s) só com a aba visível + `refresh()` em `visibilitychange`/`focus`; atualizar contadores, tabela, botão e manter `maybeAutoAdd` funcionando pela detecção de mudança de `quando`. Se `quando`/estado não mudou, não reconstruir a tabela (evitar piscar/trabalho).
- **`#btnBaixar`:** com eventos e token → `href="/api/ics?token=..."` (como hoje), `aria-disabled="false"`, `download` com o nome da semana (`ctm-AAAA-MM-DD.ics` de `s.semana.inicio`, fallback `ctm.ics`); sem eventos → `href="#"`, `aria-disabled="true"` e estado claro (manter textos/IDs existentes). Nada de token em lugar novo (só no href, como hoje).
- Não redesenhar UI; preservar fallback de HTML colado e Google.

### 3. Extensão (`extensao/`)

- **`manifest.json`:** acrescentar `"downloads"` em `permissions`; subir `version` para `1.2.0`; manter hosts e demais permissões; **sem** `key`, `tabs`, `cookies`, `<all_urls>`.
- **`background.js`:** novo handler `msg.type === "baixarIcs"` respondendo `{ok, arquivo, total, erro?}`:
  1. `lerStatus()`; se offline → `chamarHostNativo({acao:"abrir"})` (**sem** abrir/focar aba), tratar host ausente com a orientação atual (`Instalar Extensao CTM.bat` + Reload) e reconsultar o status (pequenas retentativas);
  2. `!status.tem_captura` → `{ok:false, erro:"Nenhuma captura ainda — envie a semana do Outlook primeiro (pela extensão)."}` **sem** baixar;
  3. token via `obterToken(status)`; `fetch(APP + "/api/ics?token=" + encodeURIComponent(token), {cache:"no-store", credentials:"omit"})` com timeout; tratar 403/409/413/outros com mensagem legível; ler `Content-Disposition` (extrair `filename="..."`; fallback `ctm-<inicio>.ics`) e `X-CTM-Eventos` (nº de eventos); converter os bytes em data URL base64 (`data:text/calendar;charset=utf-8;base64,...`) e chamar `chrome.downloads.download({url, filename, conflictAction:"overwrite", saveAs:false})`; devolver `{ok:true, arquivo, total}`. **Token nunca** na URL do download, em log ou em mensagem de erro.
  - `enviar`, `status`, `abrirApp` atuais intactos (botão flutuante continua sem auto-download; o automático é só no fluxo do popup).
- **`popup.html`/`popup.css`/`popup.js`:**
  - botão `#btnBaixarIcs` “Baixar .ics” + área `#resultadoBaixar` (`role="status"`, `aria-live="polite"`), sempre visíveis; clique → `baixarIcs()`: desabilita/“Baixando…”, manda `{type:"baixarIcs"}` ao background, mostra `Baixado: <arquivo> (<N> eventos).` ou `Falha: <erro>`, depois recarrega o status. Funciona com app online ou offline (offline sobe o servidor pelo host), **sem abrir aba do app**;
  - em `enviarDaAba()`: após envio ok, mostrar o resultado como hoje **e chamar `baixarIcs()` automaticamente uma única vez**, exibindo o retorno do download (ou `Falha ao baixar: …` claro sem esconder o sucesso do envio). Não baixar ao abrir o popup nem em erro de envio. O botão permanece disponível para baixar de novo;
  - sem `fetch` no popup (continua tudo pelo background); sem token no popup.
- **`extensao/README.md` e `README.md` (raiz):** documentar botão + auto-download, app offline sobe o servidor, sem captura (mensagem), permissão `downloads` (justificada: salvar no Downloads o `.ics` obtido de 127.0.0.1 a partir do popup/service worker, sem usar histórico de downloads), versão 1.2.0 e **Reload** em `dia://extensions`.

### 4. Testes e docs do projeto

- `testes/test_app.py`: restaurar captura do disco via fixture/JSON temporário (sem depender de `dados/` real): após o restore/novo servidor, `/api/status` `tem_captura:true` e total, `/api/eventos` N, `/api/ics` 200 com N `VEVENT`; `/api/ics` sem captura → **409** JSON, sem `Content-Disposition`; manter PNA/ingest/log.
- `testes/test_extensao.py`: manifest `1.2.0` com `downloads`, ainda sem `tabs`/`cookies`/`<all_urls>`; popup com `btnBaixarIcs`, textos e chamada `baixarIcs` após envio; background com `baixarIcs`, `downloads.download`, `data:`, checagem `tem_captura`, caminho offline via `chamarHostNativo`, e token fora de filename/URL de download; manter testes do T-P09-008.
- `node --check` nos JS alterados.
- `DOCS/00-INDICE.md`, `DOCS/02-ARQUITETURA.md`, `DOCS/03-ERROS-E-APRENDIZADOS.md` (lições: UI não vê ingest externo → poll/visibility; estado em memória se perde no restart → restaurar do disco; download pela extensão via `downloads` + data URL sem token na URL), `DOCS/04-TAREFAS.md` (bloco T-P09-010 + linha no Histórico). **Não editar `DOCS/GESTOR/GESTOR.md`.**
- Rodar `.venv\Scripts\python.exe -m unittest discover -s testes -v` → **todos OK** (informar total).
- Verificação do OpenCode: provar restore reiniciando o servidor com captura de fixture (ou a real em `dados/capturas` sem imprimir conteúdo); não precisa abrir navegador real (o gestor mede clique/popup). Deixar **8790 parado** e árvore limpa no fim.

## PROIBIDO

- Tocar `tray/`, `tray/icons/`, `extensao/native_host/`, `DOCS/GESTOR/GESTOR.md` ou qualquer coisa do T-P09-009.
- Implementar envio direto ao Google/OAuth; mudar `extrator.py`, `ics.py`, `google_*`; mudar porta/host padrão; abrir CORS em `/api/ics`; mover `extensao/`; pôr `key` no manifest.
- Imprimir/commitar token, `dados/`, `logs/`, `.venv/`, `calendar46.txt` ou HTML de captura.
- `git add -A`/`git add .`/`commit -a`/`--amend`/`rebase`/`push --force`; outra identidade; mexer em outro projeto.

## COMMIT + PUSH

- Identidade `OPENCODE-P09 <p09@2gestor.local>`; `git add` explícito **só** dos arquivos desta tarefa; mensagem começando `P-09:`; trailer `Ordem: sem order_id (ordem direta DEV 2026-12-21; Q-050)`.
- `push origin master`; se o helper reclamar de caminho, usar `'C:/Program Files/Git/cmd/git.exe' -c credential.helper=wincred push origin master`; **se falhar, colar o erro exato**. Árvore limpa no fim (ignorados não contam); reportar hash e status do push.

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
