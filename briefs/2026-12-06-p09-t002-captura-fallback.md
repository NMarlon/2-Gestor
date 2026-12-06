# T-P09-002 · Captura: PNA + fallback por HTML colado

**Status: APROVADO — despachar.** Corrige o erro que o Marlon viu no Outlook
(`CTM: falha ao enviar — Failed to fetch`) e cria o caminho que funciona sob CSP/PNA.

Projeto: **P-09 · Calendário CTM → ICS**
Repo: `C:\MarlonScripts\80 - CTM` (commit atual `aeca068`)
Executor: OpenCode. Gestor: sessão `manager-developer-hermes`.

---

## CONTEXTO JÁ MEDIDO (não re-investigue)

- O app atual funciona por `curl`: ingest com token 200, 30 eventos, ICS 30 `VEVENT`.
- O CORS do app **está correto**: `OPTIONS` 204 com `Access-Control-Allow-Origin: *`;
  `POST` 200 com `Access-Control-Allow-Origin: *`.
- Mesmo assim, o navegador bloqueia o `fetch` de uma página pública para
  `http://127.0.0.1:8790`. Reproduzido no navegador local: `https://example.com` →
  `fetch('http://127.0.0.1:8790/api/status')` → `TypeError: Failed to fetch`; a mesma
  máquina abre `http://127.0.0.1:8790` sem problema. Isso é **Private Network Access**
  (Chromium) e/ou o CSP do Outlook. **O console do DevTools não é garantia** — o texto
  “use o console” do app está errado e precisa ser corrigido.
- A amostra real (`calendar46.txt`) e o parser não mudam.

## ESCOPO ÚNICO

1. **PNA no servidor.** Nas respostas de `/api/ingest`:
   - `OPTIONS`: se a requisição trouxer `Access-Control-Request-Private-Network: true`,
     responder `Access-Control-Allow-Private-Network: true`. Manter
     `Access-Control-Allow-Origin: *`, `Allow-Methods`, `Allow-Headers`, `Max-Age`.
   - `POST`: incluir `Access-Control-Allow-Private-Network: true` (inofensivo; ajuda o
     navegador a aceitar a resposta).
   - **Não** abrir CORS em `/api/ics` nem em `/api/eventos`.
2. **Fallback na UI (obrigatório):** seção **“Se o envio automático falhar — colar HTML”**
   com um `<textarea id="htmlColado">` e o botão **“Converter HTML colado”**. O botão faz
   `fetch('/api/ingest?token=...', { method:'POST', headers:{'Content-Type':'text/plain'},
   body: texto })` **same-origin** (a própria `127.0.0.1:8790`) — sem PNA/CSP. Validar:
   texto não vazio e contém `data-calitemid` ou `data-app-section="Surface_Week"`; erro
   legível caso contrário. O resultado deve preencher a mesma tabela/estado do ingest
   normal, sem recarregar a página.
3. **Script de captura:** manter o envio por `fetch` (com o header PNA do item 1) e
   adicionar um segundo botão **“Copiar HTML da semana”**, que copia o `outerHTML` de
   `[data-app-section="Surface_Week"]` (ou `[role="main"]`) para o clipboard:
   `navigator.clipboard.writeText(html)` e, se falhar, textarea temporária +
   `document.execCommand('copy')`. A mensagem diz: “cole no campo do app”.
   No erro do envio, a mensagem deve citar o fallback com o nome exato do campo.
4. **README e DOCS:** documentar a limitação (navegador pode bloquear `fetch` para
   localhost; console não contorna CSP/PNA), o fallback e a frase: automação total exige
   extensão de navegador ou navegador controlado — **fora do escopo desta tarefa**.
5. **Testes** (unittest, stdlib):
   - `OPTIONS` com `Access-Control-Request-Private-Network: true` → header
     `Access-Control-Allow-Private-Network: true` e 204;
   - `POST` sem token 403, com token 200;
   - fallback: `POST` sem `Origin` (same-origin) com `calendar46.txt` → 200, 30 eventos;
   - `GET /` contém `htmlColado` e o botão “Converter HTML colado”;
   - os 57 testes atuais continuam verdes.
6. **Commit** `OPENCODE-P09`.

## PROIBIDO

- Playwright, Selenium, extensão de navegador, CDN, telemetria.
- Mudar o parser, o ICS, a UI existente ou o contrato do `/api/ingest`.
- `git add -A`, `push`, remote, `--amend`.
- Apagar `calendar46.txt` ou `dados/`.

## CRITÉRIO DE ACEITE (colar a saída)

```bash
cd "C:/MarlonScripts/80 - CTM"
env -u PYTHONPATH -u PYTHONHOME .venv/Scripts/python.exe -m unittest discover -s testes -v
# 57 + novos, todos OK

env -u PYTHONPATH .venv/Scripts/python.exe app.py &
sleep 2
TOKEN=$(env -u PYTHONPATH .venv/Scripts/python.exe -c "import json;print(json.load(open('dados/config.json'))['token'])")
curl -s -i -X OPTIONS -H "Origin: https://outlook.cloud.microsoft" \
  -H "Access-Control-Request-Method: POST" \
  -H "Access-Control-Request-Private-Network: true" \
  "http://127.0.0.1:8790/api/ingest?token=$TOKEN" | grep -i "access-control"
curl -s -o /dev/null -w "ingest=%{http_code}\n" -X POST --data-binary @calendar46.txt \
  "http://127.0.0.1:8790/api/ingest?token=$TOKEN"
curl -s http://127.0.0.1:8790/ | grep -c "htmlColado"
```

Aceite = todos os testes OK; `Access-Control-Allow-Private-Network: true` presente;
`ingest=200`; `htmlColado` no HTML; commit `OPENCODE-P09`; árvore limpa.

## CONTRATO DE RETORNO

```
RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo
```

Mais `Onde está registrado: <arquivo>:<seção>`. Diga o que não foi testado: o fetch real
no Outlook (só o PNA e o fallback podem ser provados offline).
