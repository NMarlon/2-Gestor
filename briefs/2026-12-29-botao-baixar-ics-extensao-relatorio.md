# Relato IF-20261229-002 — Botão "Baixar .ics" da extensão CTM (P-09) no Dia

## RESULTADO

COMPLETO. Causa raiz medida e correção na fonte: no perfil Dia do NMarlon o **service worker da extensão ainda é o 1.1.0** (sem handler para `{type:"baixarIcs"}` — o manifest/SW ficou velho apesar do popup já ler o JS novo do disco) e a permissão `downloads` não está concedida (`granted_permissions` sem `downloads`; `chrome.downloads` undefined). O popup (JS 1.3.0) mandava a mensagem ao SW, que não respondia → "Baixar .ics" falhava; o resto (enviar semana) funcionava porque usa outro caminho. O app está ok (`/api/ics` 200, `ctm-2026-12-28.ics`, 29 VEVENTs, 12.088 B). Correção: `extensao/ics_direto.js` — fallback no popup que lê `/capture.js` (token) e `/api/ics` direto do app loopback (host_permissions já declaradas) e salva o arquivo; `popup.js` chama `pedirIcs()` (tenta o background; se não responder/ok, usa o direto). Sem permissão nova; token só no fetch ao loopback, nunca na URL de download/nome/log.

## status

CONCLUIDO — entrega verificada, pronta para fechamento.

## arquivos_alterados

80 - CTM (commit 130ccb9, OPENCODE-P09, Ordem: IF-20261229-002):
- extensao/ics_direto.js (novo, 111 linhas) — fallback direto do popup
- extensao/popup.js (+16: pedirIcs com fallback) / extensao/popup.html (+1 script) / extensao/README.md (+5)
- testes/test_extensao.py (+32: cobre o fallback; 164 → 170 testes)
- DOCS/03-ERROS-E-APRENDIZADOS.md (+36: item (w) "Service worker 1.1.0 não responde baixarIcs: fallback direto no popup") / DOCS/04-TAREFAS.md (+62: T-P09-013)
2-Gestor GESTOR-IF: briefs/2026-12-29-botao-baixar-ics-extensao.md (1119e58) e este relato.

## comandos_executados

$ cd "C:/MarlonScripts/80 - CTM" && .venv/Scripts/python.exe -m unittest discover -s testes → Ran 170 tests in 14.076s / OK
$ node --check extensao/background.js && node --check extensao/popup.js && node --check extensao/ics_direto.js → OK (NODE_OK)
$ Gestor: GET http://127.0.0.1:8790/api/status (200), /capture.js (200, token casou a regex), /api/ics?token=... → 200, filename="ctm-2026-12-28.ics", X-CTM-Eventos: 29, 12.088 B
$ Leitura de Profile 2\Secure Preferences: active_permissions=[activeTab, downloads, nativeMessaging, storage, scripting]; granted_permissions=[activeTab, nativeMessaging, storage, scripting]; sw_version=1.1.0
$ Prova viva CDP (Dia isolado + popup ancorado, clique real de mouse): 4 cenários Dia + 1 Edge, todos "Baixado: ctm-2026-12-28.ics (29 eventos)."

## evidencia

- Causa raiz (medida pelo OpenCode em Dia isolado + leitura do perfil pelo gestor): cenário "manifest 1.1.0 / downloads undefined" reproduz o estado do NMarlon; antes do fix o clique em `#btnBaixarIcs` não baixava (popup `res: ""`); depois do fix: `{"res": "Baixado: ctm-2026-12-28.ics (29 eventos).", "cls": "resultado ok"}`.
- Prova viva (labels do medidor): dia-fix-a-normal, dia-fix-b1-sem-downloads, dia-fix-b2, dia-fix-c-old-sw-com-downloads, edge-normal → todas com "Baixado: ctm-2026-12-28.ics (29 eventos)."; arquivo baixado confere com `/api/ics` (12.088 B, 29 VEVENTs) — sha256 conferido no log do OpenCode.
- Testes: `.venv` → `Ran 170 tests in 14.076s` / `OK` (170; antes 164); `node --check` OK nos 3 JS.
- App lado servidor provado pelo gestor: `/api/ics` 200 com `Content-Disposition: attachment; filename="ctm-2026-12-28.ics"`, `X-CTM-Eventos: 29`, 12.088 bytes, `BEGIN:VCALENDAR`.
- Commits: `130ccb9` OPENCODE-P09 (trailer `Ordem: IF-20261229-002`); `git status` limpo; 1 commit à frente de origin/master, push feito pelo gestor. (O 1º commit saiu como OPENCODE-WORKSPACE pelo wrapper e foi refeito com `reset --mixed` para OPENCODE-P09 pela convenção do repo, antes de qualquer push.)
- Despacho complementar do repo `C:\MarlonScripts\80 - CTM` registrado antes do 1º commit (seq 885); brief seq 886.

## nao_testado

- Clique físico no ícone da barra do Dia (não automatizado): popup ancorado aberto por `chrome.action.openPopup()` e clique real de mouse dentro do popup.
- O perfil real `Profile 2` do NMarlon não foi usado nas medições (só leitura de Secure Preferences); a medição foi em perfil isolado do Dia reproduzindo o estado (worker 1.1.0 + sem downloads).
- No Edge a regressão usou popup como aba (não ancorado).

## riscos

- Enquanto o NMarlon não fizer `dia://extensions` → **Reload** da extensão, o SW continua 1.1.0; no estado dele o botão agora usa o fallback direto do popup (funciona). Recomendado o Reload para carregar o SW novo (manifest 1.3.0).
- O fallback do popup fala com 127.0.0.1:8790 (host_permissions já declaradas) — mesmo limite de rede local do resto da extensão; token só circula no fetch ao loopback.
- Se o app estiver offline, o fallback devolve a mensagem de erro original do app (comportamento igual ao background).

## proximo_passo

- NMarlon testar o botão "Baixar .ics" no Dia (deve baixar `ctm-AAAA-MM-DD.ics` em Downloads; hoje `ctm-2026-12-28.ics`, 29 eventos). Se quiser o worker novo: `dia://extensions` → Reload na "CTM — enviar semana ao app".
- Se algo ainda falhar no aparelho dele, abrir o popup com o app online e reportar o texto exibido.

## Delegacao

OpenCode (OPENCODE-P09, commit 130ccb9; log 2-Gestor\logs\oc-botao-ics.log, exit=0): probe CDP do Dia isolado, causa raiz, fix (ics_direto.js + popup.js + testes + docs) e provas vivas (4 cenários Dia + Edge). Gestor: leitura independente do Profile 2 e do servidor (/api/ics etc.), despacho complementar do repo 80 - CTM (seq 885), brief (seq 886), verificação (unittest .venv 170 OK, node --check, leitura do diff), relato, push, fechamento.

## Onde está registrado

- Ledger 2.3 - Fiscal\log\industries-flow.jsonl: ordem seq 869, despacho seq 879, complementar seq 885, brief seq 886, relato/veredito no adendo.
- Brief: 2-Gestor\briefs\2026-12-29-botao-baixar-ics-extensao.md; doc do projeto: 80 - CTM\DOCS\03-ERROS-E-APRENDIZADOS.md item (w).
- Log do executor: 2-Gestor\logs\oc-botao-ics.log; medição: %TEMP%\opencode\P09-IF-20261229-002 (out_fix_*.json).

Ordem: IF-20261229-002
