# Brief IF-20261229-002 — Botão "Baixar .ics" da extensão CTM (P-09) não funciona no Dia do DEV

## Contexto já verificado (não re-investigue)

- Ordem `IF-20261229-002` (`[fila:botao-baixar-ics-extensao]`). NMarlon (2026-12-28 00:15, literal): "Não sei porque está na fila de espera o botão baixar ponto Ass da extensão." (STT: "baixar .ics"). "o resto funciona, inclusive enviar a semana da aba". Escopo: investigar a causa raiz, corrigir na fonte, prova viva do download, sem janela visível, commit+push sempre.
- Repo: `C:\MarlonScripts\80 - CTM` (master = origin/master em `9cce9d4`, remoto `https://github.com/NMarlon/ctm-calendario-ics.git`), extensão unpacked em `extensao\` (manifest 1.3.0: permissions `activeTab, scripting, storage, nativeMessaging, downloads`; service_worker `background.js`; popup `popup.html/js`). ID da extensão `njifcmkmbhligolaijbmnfjnfbnonafm`. NÃO mover `extensao/` nem pôr `key`.
- O fix anterior (IF-20261221-005, v1.3.0) trocou o download por `background` → bytes → base64 → popup cria blob URL → `chrome.downloads.download({conflictAction:"overwrite", saveAs:false})` e fallback `<a download>` quando `chrome.downloads` não existe.
- **Medido agora pelo gestor (2026-12-29 ~02:05):**
  - App NO AR em 127.0.0.1:8790 (pid 22572): `GET /api/status` 200; `GET /capture.js` 200 com token (32 hex, regex `\/api\/ingest\?token=([0-9a-fA-F]{16,128})` casa); `GET /api/ics?token=...` → 200, `Content-Type: text/calendar; charset=utf-8`, `Content-Disposition: attachment; filename="ctm-2026-12-28.ics"`, `X-CTM-Eventos: 29`, 12.088 bytes, começa `BEGIN:VCALENDAR`. **O servidor está bom** — /api/ics responde.
  - Perfil Dia do NMarlon (`...\Packages\TheBrowserCompany.Dia_ttt1ap7aakyb4\LocalCache\Local\Dia\User Data\Profile 2\Secure Preferences`), extensão `njifcmkmbhligolaijbmnfjnfbnonafm`: `path` = `C:\MarlonScripts\80 - CTM\extensao`; `active_permissions.api` = `["activeTab","downloads","nativeMessaging","storage","scripting"]`; **`granted_permissions.api` = `["activeTab","nativeMessaging","storage","scripting"]` (SEM `downloads`)**; `service_worker_registration_info.version` = `"1.1.0"`.
  - Hipótese principal a confirmar por medição: no perfil dele o `chrome.downloads` fica indisponível (permissão `downloads` declarada mas não concedida) → popup cai no fallback `<a download>` com blob URL — que no Dia NÃO baixa (ou baixa vazio). Confirmar em Dia isolado (perfil temporário + manifest sem `downloads` para simular o estado dele) e corrigir a fonte para funcionar TAMBÉM nesse estado.
- Ferramental das medições anteriores (use, está tudo documentado): `DOCS\02-ARQUITETURA.md`, `DOCS\03-ERROS-E-APRENDIZADOS.md`, `DOCS\04-TAREFAS.md`, `logs\oc-20261221-p09-t011.log` e `C:\MarlonScripts\2-Gestor\briefs\2026-12-21-if-20261221-005-relatorio.md`: Dia 1.11.1.2 isolado via CDP (`C:\Users\Marlon\AppData\Local\Microsoft\WindowsApps\TheBrowserCompany.Dia_ttt1ap7aakyb4\Dia.exe` com `--user-data-dir` temporário, `--load-extension="C:\MarlonScripts\80 - CTM\extensao"`, `--remote-debugging-port` livre), popup ancorado aberto por `chrome.action.openPopup()` a partir de página da extensão + cliques reais de mouse; Edge 159 para regressão. Captura já existe no app (semana 28/12/2026–02/01/2027, 29 eventos).
- Bases do despacho: 2-Gestor `41a99c5`, 2.1 `5680a4f`, 2.3 `1e7e99c` + despacho complementar p/ `C:\MarlonScripts\80 - CTM` registrado pelo gestor antes deste brief. O OpenCode escreve em `C:\MarlonScripts\80 - CTM` (código/testes/docs do projeto). Commit `OPENCODE-P09` via `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-P09 -m "<assunto>" -m "Ordem: IF-20261229-002" -- <caminhos>`, cwd `C:\MarlonScripts\80 - CTM`; sem push (push é do gestor).

## Escopo único

1. **Reproduzir e medir a causa raiz no Dia** (perfil temporário isolado, extensão unpacked do mesmo caminho; NÃO usar/alterar o `Profile 2` do NMarlon): (a) com o manifest ATUAL (com `downloads`, perfil novo concedido) — verificar se o botão baixa; (b) simulando o estado do perfil dele (permissão `downloads` não concedida — p.ex. copiar a extensão para pasta temp com manifest sem `downloads`, ou o equivalente que reproduza `chrome.downloads === undefined`) → confirmar que o clique em `#btnBaixarIcs` mostra erro/silêncio e NÃO gera arquivo; registrar a mensagem exata e o caminho do fallback que rodou.
2. **Corrigir na fonte** (`extensao\popup.js` / `background.js` / … conforme a causa medida) para o "Baixar .ics" funcionar no Dia **também** quando `chrome.downloads` está indisponível: o fallback tem de completar o download (ex.: data URL em `<a download>`, ou abrir a URL de download do app em aba/`chrome.tabs.create` sem expor token fora do necessário, ou outra via permitida). Manter: token nunca em nome de arquivo/log/mensagem de erro; sem permissões novas além das já declaradas (nada de `<all_urls>`, `tabs`, `cookies`, `key`); não enfraquecer `/api/ics` (token ou same-origin); o caminho normal com `chrome.downloads` (quando disponível) continua funcionando; o botão continua mostrando "Baixado: ctm-AAAAMM-DD.ics (N eventos)".
3. Atualizar/aumentar `testes\test_extensao.py` (unitários do JS/estrutura como os existentes) para cobrir o novo caminho de fallback; rodar `python -m unittest discover -s testes` (ou `.venv`) inteiro sem regressão; `node --check` nos JS.
4. Docs do projeto (lições): `DOCS\03-ERROS-E-APRENDIZADOS.md` (causa raiz Dia + `downloads` não concedida), `DOCS\02-ARQUITETURA.md` (fluxo novo do botão) — e a ficha/caderno do projeto se houver onde esta tarefa entra.
5. **Prova viva no Dia** (isolado, popup ancorado, clique real de mouse): no cenário (b) — `downloads` indisponível — o clique baixa `ctm-AAAAMM-DD.ics` em `Downloads` (verificar arquivo no disco, tamanho/totalBytes e comparação com `/api/ics` deste momento: hoje 29 VEVENTs / 12.088 bytes para `ctm-2026-12-28.ics`); repetir no cenário (a) normal; regressão rápida no Edge (perfil temporário). Nada de janela aparecendo para o NMarlon: janela do Dia isolado fora da tela/minimizada, e ao fim feche a árvore do Dia isolado; se subir/parar o app para medir, deixe a porta 8790 como achou (estava no ar com pid 22572 — não mate o app que já estava; se subiu copia, encerre só a sua).

## Proibido

- Usar/alterar o `Profile 2` do NMarlon; mexer em `tray\`/`%LOCALAPPDATA%\TrayProjects`; apagar arquivos de `dados\`/`logs\` do usuário; alterar `app.py`/`ics.py`/parser do app sem necessidade comprovada (se a correção exigir mudar o app, PARE e relate o motivo em vez de improvisar); janela visível; `git add -A`; push; `--amend`; `taskkill /F`.
- Imprimir token em log/resumo/arquivo (o resumo não pode conter o valor do token nem URL com token; mascare).

## Critério de aceite (verificável)

- Causa raiz medida e escrita (o que exatamente falha no estado da permissão do perfil dele).
- Diff pequeno e coerente em `extensao\` + `testes\test_extensao.py`; `python -m unittest discover -s testes` → `Ran N tests` OK; `node --check extensao\background.js && node --check extensao\popup.js` OK.
- Prova viva (capturar saída): no Dia isolado com `downloads` indisponível, clique real em `#btnBaixarIcs` → texto "Baixado: ctm-2026-12-28.ics (29 eventos)." e arquivo em Downloads com o tamanho esperado; idem cenário normal; Edge OK. Registrar caminhos/valores (sem token).
- `git log --oneline -2` em 80-CTM: commit(s) `OPENCODE-P09` com trailer `Ordem: IF-20261229-002`; `git status` limpo (ou só arquivos permitidos).

## Contrato de retorno

- Commits feitos (hash, autor, assunto), arquivos alterados, resultado do `unittest`/`node --check`, saídas das provas vivas (texto do popup, tamanho do arquivo, total de VEVENTs), causa raiz em 3-5 linhas, e o que ficou pendente (se algo).
- Sem linha de pergunta ao final: se precisar de decisão, escreva a disposição aqui mesmo em texto (ou exponha a dúvida no resumo que o gestor lê).

Ordem: IF-20261229-002
