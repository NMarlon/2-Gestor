# T-P09-005 · Google Agenda: conectar a conta e adicionar a semana

**Status: APROVADO — decisão do Marlon em 06/12**, depois de validar a captura da extensão
e o `.ics` no Dia. O Marlon cria o OAuth client (Desktop) no Google Cloud; o app faz o
consentimento e insere os eventos.

Projeto: **P-09 · Calendário CTM → ICS**
Repo: `C:\MarlonScripts\80 - CTM` (commit atual `e451aa0`)
Executor: OpenCode. Gestor: sessão `manager-developer-hermes`.

---

## CONTEXTO JÁ MEDIDO (não re-investigue)

- A captura funciona: extensão do Dia envia a semana; o app gera o `.ics` (30 eventos na
  amostra). 75 testes verdes; commit `e451aa0`.
- O app roda em `http://127.0.0.1:8790`, só loopback; `dados/` é gitignored e contém
  `config.json`, `capturas/`.
- **O que falta para o Google:** um **OAuth client Desktop** criado pelo Marlon no Google
  Cloud, salvo em `dados/google_client.json`. O executor implementa o código e testa com
  mock; a autorização real é feita pelo Marlon no navegador.
- O Marlon quer escolher/confirmar a conta (`userinfo.email`) e o calendário de destino
  (`primary` por padrão). Ele **não** quer digitar senha no app; o OAuth é o caminho.

## ESCOPO ÚNICO

### 1. Dependências

Adicionar ao `requirements.txt` e instalar no `.venv` (versões fixadas):
`google-api-python-client`, `google-auth-oauthlib`, `google-auth-httplib2`.
Não usar CDN nem serviço externo além da API do Google.

### 2. `google_agenda.py` (novo módulo)

- `SCOPES = ["https://www.googleapis.com/auth/calendar.events",
  "https://www.googleapis.com/auth/calendar.calendarlist.readonly",
  "https://www.googleapis.com/auth/userinfo.email"]`.
- `CLIENT_PATH = dados/google_client.json`, `TOKEN_PATH = dados/google_token.json`.
- `status()` → `{configurado, conectado, conta, calendarios, erro}`:
  - `configurado` = o `client_secret` existe;
  - `conectado` = token existe e renova;
  - `conta` = e-mail via `oauth2('v2').userinfo().get()`;
  - `calendarios` = `calendarList().list()` com `id`, `summary`, `primary`, `accessRole`.
- `conectar()`:
  - `InstalledAppFlow.from_client_secrets_file(CLIENT_PATH, SCOPES).run_local_server(port=0, open_browser=True)`;
  - salvar o token em `dados/google_token.json` (modo 600 quando possível);
  - devolver conta e calendários.
- `desconectar()` → apagar o token.
- `adicionar(eventos, calendar_id)`:
  - para cada `Evento` do app, montar o body:
    - `summary`, `location` (se houver), `description` (se houver);
    - `start`/`end`: `{dateTime: ISO, timeZone: fuso}`; dia inteiro `{date: 'YYYY-MM-DD'}`;
    - `iCalUID` = UID do ICS (o mesmo do `ics.py`), `sequence: 0`, `status: 'confirmed'`,
      `transparency` conforme `TRANSP`, `extendedProperties.private.ctm = "1"`;
  - usar `service.events().import_(calendarId=calendar_id, body=body).execute()` para
    importar sem notificar; se o `import_` não existir na versão instalada, usar
    `insert` com checagem prévia por `iCalUID` (`events().list(iCalUID=...)`) e tratar
    duplicata como "já existia";
  - tratar `HttpError` 409 como “já existia”; 401/403 como “reautorize” (token expirado);
  - devolver `{adicionados, ja_existiam, erros: [{uid, motivo}]}`.
- `carregar_ultima_captura()`: se a memória estiver vazia, ler o JSON mais recente de
  `dados/capturas/` (o app precisa funcionar após reiniciar).
- **Nunca** logar `client_secret`, token, refresh token ou o HTML; só contagens e e-mail.

### 3. Rotas do app

- `GET /api/google/status` → o `status()` (sem token na resposta).
- `POST /api/google/conectar` → inicia o fluxo; a chamada pode demorar (o navegador abre).
  Responder com a conta/calendários ou erro legível. Timeout de 180 s.
- `POST /api/google/desconectar` → apaga o token.
- `POST /api/google/adicionar` → body JSON `{calendar_id}`; usa a última captura
  (`carregar_ultima_captura`); devolve as contagens.
- Manter o app funcionando se o `client_secret` não existir (`/api/google/status` com
  `configurado: false`, sem erro 500).

### 4. UI

Seção **“Google Agenda”**, depois da captura:

- **Sem `client_secret`:** mensagem “Configure o Google: salve o JSON do OAuth client em
  `dados/google_client.json`” + link para o README.
- **Configurado, não conectado:** botão **“Conectar Google”**; ao clicar, mostra
  “Aguardando autorização no navegador…”; o app abre o navegador padrão. Se o navegador
  não abrir, mostrar a URL de consentimento para copiar.
- **Conectado:** e-mail da conta, `<select>` de calendário (primary padrão), botão
  **“Adicionar esta semana ao Google”**, botão **“Desconectar”**, checkbox
  **“Adicionar automaticamente após capturar”** (padrão desmarcado) e o resultado
  (adicionados / já existiam / erros).
- Aviso: em modo **Testing**, o Google expira o refresh token em ~7 dias; o app deve
  detectar `invalid_grant`/401 e pedir “Conectar novamente”.
- A11y: labels, alvos ≥ 44 px, 390 px sem overflow, sem cor inventada.

### 5. Docs

- `README.md`: passo a passo do Google Cloud (criar projeto, ativar Calendar API,
  consent screen Testing com o e-mail do Marlon, criar OAuth client **Desktop**, baixar o
  JSON e salvar em `dados/google_client.json`), como conectar e como adicionar.
- `DOCS/02-ARQUITETURA.md`: fluxo OAuth, escopos, por que `import_`/iCalUID, por que o
  token fica em `dados/` e o app nunca vê a senha.
- `DOCS/03-ERROS-E-APRENDIZADOS.md`: Testing × verificação, refresh token de 7 dias,
  duplicatas por iCalUID.
- `.gitignore`: confirmar `dados/` (o token e o client não podem ser versionados).

### 6. Testes (sem chamar o Google de verdade)

- `evento_para_body` com evento com hora e dia inteiro: `start/end`, `timeZone`,
  `iCalUID`, `summary`, `location`, `transparency`.
- `adicionar` com um serviço mockado: sucesso, 409 (já existia), 401 (reautorize);
  contagens corretas.
- `status` sem client e sem token → `configurado: false`, `conectado: false`, sem exceção.
- UI contém “Conectar Google”, “Adicionar esta semana ao Google” e o aviso do Testing.
- Os 75 testes atuais continuam verdes.

### 7. Commit

Com a identidade do executor, nunca a do Marlon:
`git -c user.name="OPENCODE-P09" -c user.email="p09@2gestor.local" commit -m "P-09: Google Agenda via OAuth (T-P09-005)"`.
Conferir `git log -1 --format="%an <%ae>"`.

## PROIBIDO

- Pedir, ler ou armazenar a senha do Google; usar `password`/`client_secret` no chat ou em
  log; versionar `dados/`.
- Enviar o HTML, o link ou os cookies do Outlook ao Google; só os eventos.
- Playwright, Selenium, CDN, telemetria.
- Alterar o parser/ICS/captura; `push`; `--amend`.
- Criar um `client_secret` falso no repo; sem o JSON, a UI mostra a instrução.

## CRITÉRIO DE ACEITE (offline; o OAuth real é do Marlon)

```bash
cd "C:/MarlonScripts/80 - CTM"
env -u PYTHONPATH -u PYTHONHOME .venv/Scripts/python.exe -m unittest discover -s testes -v
# 75 + novos, todos OK
env -u PYTHONPATH .venv/Scripts/python.exe -c "import google_agenda; print('ok')"
env -u PYTHONPATH .venv/Scripts/python.exe app.py &
sleep 2
curl -s http://127.0.0.1:8790/api/google/status
curl -s http://127.0.0.1:8790/ | grep -o "Conectar Google\|Adicionar esta semana ao Google" | sort -u
git log -1 --format="%an <%ae> %s"
git status --short
```

Aceite = testes OK; `google_agenda` importa; `status` responde `configurado:false` sem
quebrar (enquanto o Marlon não puser o JSON); UI com os botões; commit `OPENCODE-P09`.

## CONTRATO DE RETORNO

```
RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo
```

Mais `Onde está registrado`. Diga o que **não** foi testado: o consentimento real no
navegador e a inserção na conta do Marlon (dependem do `client_secret.json` dele).
