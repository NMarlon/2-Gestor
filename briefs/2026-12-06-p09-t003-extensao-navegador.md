# T-P09-003 · Extensão do Dia (Chromium): enviar a semana do Outlook ao app

**Status: APROVADO — decisão do Marlon em 06/12:** extensão para o **Dia** (o navegador
dele; Chromium, `TheBrowserCompany.Dia 1.9.0.292` instalado) para manter o navegador
padrão e eliminar o copiar/colar. Despachar **depois** do fechamento da T-P09-002 (um
escritor por vez).

Projeto: **P-09 · Calendário CTM → ICS**
Repo: `C:\MarlonScripts\80 - CTM`
Executor: OpenCode. Gestor: sessão `manager-developer-hermes`.

---

## CONTEXTO JÁ MEDIDO (não re-investigue)

- O app roda em `http://127.0.0.1:8790` e já tem `POST /api/ingest?token=...` com CORS
  e o parser/ICS funcionando (30 eventos na amostra, 57 testes).
- O navegador bloqueia `fetch` de uma página pública para `127.0.0.1` (PNA/CSP); o
  fallback por HTML colado da T-P09-002 cobre esse caso.
- **Por que a extensão resolve:** o service worker da extensão tem `host_permissions`
  para `outlook.cloud.microsoft` e `http://127.0.0.1:8790/*`; o fetch é feito pelo
  background da extensão, não pelo contexto da página, e o CSP/PNA da página não se
  aplica. O content script só lê o DOM.
- O token do app está em `/api/status` (a UI já o usa). A extensão pode lê-lo do app;
  não peça ao Marlon para colar token.
- Não há Node no projeto; a extensão é JS estático e o que dá para testar offline é a
  estrutura (manifest/arquivos) e o app. A validação real é no Edge do Marlon.

## ESCOPO ÚNICO

Criar a pasta **`extensao/`** no repo, com Manifest V3:

```
extensao/
  manifest.json
  background.js     service worker: lê /api/status, faz POST /api/ingest
  content.js        lê [data-app-section="Surface_Week"] e injeta o botão flutuante
  popup.html        estado do app + botão "Enviar a semana desta aba"
  popup.js
  popup.css         (se precisar)
  README.md         instalação no Dia e uso
```

### manifest.json

- `manifest_version: 3`, `name: "CTM — enviar semana ao app"`, `version: "1.0.0"`,
  `description` curta.
- `permissions`: `activeTab`, `scripting`, `storage`.
- `host_permissions`: `https://outlook.cloud.microsoft/*`,
  `https://outlook.office.com/*`, `https://outlook.office365.com/*`,
  `http://127.0.0.1:8790/*`. **Não** usar `<all_urls>`.
- `background.service_worker: "background.js"`, `action.default_popup: "popup.html"`.
- `content_scripts` para os três domínios do Outlook, `js: ["content.js"]`,
  `run_at: "document_idle"`.
- Ícones: se não houver arte, use um SVG simples em `extensao/icone.svg` ou omita
  `icons` (não invente imagem de cliente).

### content.js

- Função que localiza o container da semana:
  `document.querySelector('[data-app-section="Surface_Week"]')` ou
  `document.querySelector('[role="main"]')`.
- Se não achar, responde `{ok:false, erro:"Não achei o calendário semanal nesta aba."}`.
- Injeta um botão flutuante discreto, só nas páginas do Outlook:
  texto **“Enviar semana para o CTM”**, canto inferior direito, `z-index` alto,
  fonte legível, alvo ≥ 44 px; não cobre controles do Outlook de forma permanente
  (pode ficar semi-transparente até o hover).
- Ao clicar no botão: `chrome.runtime.sendMessage({type:"enviar", html: el.outerHTML})`
  e mostra um toast/estado ("Enviando…", "Enviado: 30 eventos", "Falha: <motivo>").
- Responde a mensagens `{type:"capturar"}` do popup com `{ok, html, titulo}`.
- Não faz `fetch`; não acessa cookies; não lê nada além do container da semana.

### background.js

- Recebe `{type:"enviar", html}`.
- `GET http://127.0.0.1:8790/api/status` para obter `token`; se o app estiver offline,
  devolve `{ok:false, erro:"Abra o app em http://127.0.0.1:8790."}`.
- `POST http://127.0.0.1:8790/api/ingest?token=...` com
  `Content-Type: text/plain;charset=UTF-8` e o HTML; devolve ao content script
  `{ok, mensagem}` com o `total`/`semana` da resposta do app.
- Trata 403 (token inválido), 200 e erro de rede com mensagens legíveis.
- **Nenhum** envio para fora da máquina; nada de analytics.

### popup.html / popup.js

- Ao abrir, consulta `/api/status` e mostra: app online/offline, semana e total da
  última captura, fuso.
- Botão **“Enviar a semana desta aba”**: consulta a aba ativa; se não for Outlook,
  mensagem clara; se for, pede `{type:"capturar"}` ao content script e envia ao
  background, mostrando o resultado.
- Link **“Abrir o app”** para `http://127.0.0.1:8790`.
- Instrução curta: “Se o botão flutuante não aparecer, recarregue a aba do Outlook.”

### App e docs

- Na UI do app, adicionar uma seção **“Extensão do navegador (Dia) — recomendado”** com
  o passo a passo de instalação e a frase de que o fallback por HTML colado continua
  disponível. Não remover o fallback da T-P09-002.
- `README.md` do projeto: seção “Extensão (Dia)” com:
  1. Abra `dia://extensions` (ou `chrome://extensions`; também em Settings → Extensions);
  2. Ative **Developer mode**;
  3. **Load unpacked**;
  4. Selecione `C:\MarlonScripts\80 - CTM\extensao`;
  5. Abra o Outlook na semana desejada;
  6. Clique em **“Enviar semana para o CTM”** (ou no ícone da extensão).
  O Dia é Chromium e suporta extensões MV3; o mesmo código serve para Edge/Chrome se ele
  trocar de navegador.
- `DOCS/02-ARQUITETURA.md`: explicar por que a extensão contorna PNA/CSP (fetch no
  service worker com host permission) e por que o content script não faz fetch.
- `DOCS/03-ERROS-E-APRENDIZADOS.md`: registrar a lição do PNA/CSP (o console não é
  bypass) e a decisão pela extensão.

6. **Commit com a identidade do executor**, nunca a do Marlon:
   `git -c user.name="OPENCODE-P09" -c user.email="p09@2gestor.local" commit -m "P-09: extensao Dia envia semana ao app (T-P09-003)"`.
   Confira `git log -1 --format="%an <%ae>"` = `OPENCODE-P09 <p09@2gestor.local>`.

## TESTES OFFLINE (o que dá para provar sem o Outlook)

- `manifest.json` é JSON válido; `manifest_version == 3`; os três domínios do Outlook
  e `http://127.0.0.1:8790/*` estão em `host_permissions`; `background.service_worker`
  e `action.default_popup` existem; **não** há `<all_urls>`.
- Os arquivos `background.js`, `content.js`, `popup.html`, `popup.js`, `README.md`
  existem; `content.js` contém `Surface_Week` e `role="main"`; `background.js` contém
  `/api/ingest` e `/api/status`; o popup contém “Enviar a semana desta aba”.
- Os testes do app continuam verdes (57 + os da T-P09-002).
- Teste Python (unittest) que lê o manifest e valida os campos acima; não precisa de
  Node nem de navegador.

## PROIBIDO

- Playwright, Selenium, `--load-extension` automatizado, CDN, telemetria.
- Permissões amplas (`<all_urls>`, `tabs` sem necessidade, `cookies`).
- Alterar o parser, o ICS ou o fallback da T-P09-002.
- `git add -A`, `push`, remote, `--amend`.
- Apagar `calendar46.txt` ou `dados/`.

## CRITÉRIO DE ACEITE (colar a saída)

```bash
cd "C:/MarlonScripts/80 - CTM"
env -u PYTHONPATH -u PYTHONHOME .venv/Scripts/python.exe -m unittest discover -s testes -v
# todos OK (inclui o teste do manifest)
env -u PYTHONPATH .venv/Scripts/python.exe -c "import json;m=json.load(open('extensao/manifest.json'));print(m['manifest_version'],m['background']['service_worker'],m['action']['default_popup']);print(m['host_permissions'])"
ls extensao
git log -1 --format="%an <%ae> %s"
# deve ser: OPENCODE-P09 <p09@2gestor.local> P-09: extensao Dia...
git status --short
```

Aceite = testes OK; manifest válido com os hosts; arquivos presentes; commit
`OPENCODE-P09`; árvore limpa.

## CONTRATO DE RETORNO

```
RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo
```

Mais `Onde está registrado: <arquivo>:<seção>`. Diga explicitamente o que **não** foi
testado: carregar a extensão no Dia e clicar no Outlook real (o Marlon faz; o roteiro
está no README).
