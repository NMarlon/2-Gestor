# T-P09-006 · UI: tutorial do Google dentro do app + upload do client JSON

**Status: APROVADO — pedido do Marlon em 06/12:** “quero que coloque também essas
informações de passo a passo lá no aplicativo; eu não achei essas informações lá, só aqui.”
O tutorial tem de estar **no app**, não só no README/chat.

Projeto: **P-09 · Calendário CTM → ICS**
Repo: `C:\MarlonScripts\80 - CTM` (commit atual `75ea433`)
Executor: OpenCode. Gestor: sessão `manager-developer-hermes`.

---

## CONTEXTO JÁ MEDIDO (não re-investigue)

- A T-P09-005 está aceita: **92 testes**, `google_agenda.py`, `/api/google/status`,
  “Conectar Google” e “Adicionar esta semana ao Google” na UI, commit `75ea433`.
- **O problema:** o tutorial do Google Cloud está no `README.md` e no chat, mas **não na
  tela**. O Marlon abriu o app e não achou. Além disso, ele teria de mover o JSON baixado
  para `dados/google_client.json` na mão.
- O app roda em `http://127.0.0.1:8790`; `dados/` é gitignored; `dados/google_client.json`
  ainda **não existe** (o Marlon está criando no Google Cloud).
- O Google Desktop aceita `client_secret` embutido (não é confidencial), mas ele não pode
  ir para git/log/chat. O arquivo fica em `dados/`.

## ESCOPO ÚNICO

### 1. Tutorial completo dentro da seção “Google Agenda”

Na própria UI, antes do botão “Conectar Google”, um bloco **“Como configurar o Google
(uma vez)”** com os 5 passos e **links clicáveis** (abrir em nova aba,
`target="_blank" rel="noopener"`):

1. **Criar o projeto**
   `https://console.cloud.google.com/projectcreate`
   — o botão “Novo projeto” fica no seletor de projeto no topo do console; este link abre
   a página direto. Nome sugerido: `CTM Calendario`.
2. **Ativar a Google Calendar API**
   `https://console.cloud.google.com/apis/library/calendar-json.googleapis.com`
   → **Ativar**.
3. **Tela de consentimento OAuth**
   `https://console.cloud.google.com/apis/credentials/consent`
   → **Externo** → **Testing** → adicionar o **seu e-mail** em “Usuários de teste” →
   escopos:
   - `https://www.googleapis.com/auth/calendar.events`
   - `https://www.googleapis.com/auth/calendar.calendarlist.readonly`
   - `https://www.googleapis.com/auth/userinfo.email`
4. **Criar o cliente OAuth**
   `https://console.cloud.google.com/apis/credentials`
   → **Criar credenciais** → **ID do cliente OAuth** → **App para computador (Desktop
   app)** → nome `CTM local` → **Criar** → **Baixar JSON**.
5. **Carregar o JSON aqui no app** (substitui o “mova para a pasta”):
   `<input type="file" id="googleClientFile" accept=".json,application/json">` →
   o app valida e salva em `dados/google_client.json`.

Incluir o aviso: “Em **Testing**, o Google expira o token em ~7 dias; o app pede
‘Conectar novamente’. Publicar remove o limite, mas o escopo de calendário pode exigir
verificação do Google.”

O texto deve ser legível, copiável e não depender do README. O README continua como
referência.

### 2. Upload do client JSON (rota nova)

- `POST /api/google/client` (same-origin):
  - corpo JSON com o conteúdo do `client_secret.json` (a UI lê o arquivo e envia; não use
    multipart se não precisar);
  - limite de 100 KB;
  - validar: objeto com `installed` (ou `web`), `client_id` string, `client_secret`
    string; rejeitar com 400 e mensagem legível;
  - salvar em `dados/google_client.json` com escrita atômica (`os.replace`), permissão
    restrita quando possível; **nunca** logar o conteúdo;
  - se já existir um token de outro client, apagar o token e pedir “Conectar novamente”;
  - responder `{ok, configurado: true}`.
- A UI deve mostrar “JSON carregado” e habilitar o botão “Conectar Google”.
- O arquivo **não** pode ser servido por HTTP (`GET /dados/google_client.json` → 404).
- O caminho manual (salvar em `dados/google_client.json`) continua documentado como
  alternativa, mas o upload é o caminho principal.

### 3. Detalhes de UI

- O bloco do tutorial pode ser um `<details>` aberto por padrão quando
  `configurado: false`, e recolhido quando já configurado.
- Mostrar o caminho `dados/google_client.json` e um botão **“Copiar caminho”** (fallback).
- O botão “Conectar Google” só fica habilitado quando `configurado: true`.
- Sem quebrar o restante da tela; 390 px sem overflow; labels; alvos ≥ 44 px.

### 4. Testes (offline)

- `POST /api/google/client` com um JSON sintético
  `{"installed":{"client_id":"x","client_secret":"y","redirect_uris":["http://localhost"]}}`
  → 200 e `dados/google_client.json` criado; **restaure/remova ao final** para não deixar
  um client falso na máquina do Marlon.
- JSON inválido → 400; arquivo não criado.
- `GET /dados/google_client.json` → 404.
- A UI contém “Novo projeto”, “Desktop app”, “calendar-json.googleapis.com”,
  “google_client.json” e o aviso do Testing.
- Os 92 testes atuais continuam verdes.

### 5. Commit

`git -c user.name="OPENCODE-P09" -c user.email="p09@2gestor.local" commit -m "P-09: tutorial do Google no app e upload do client JSON (T-P09-006)"`.
Conferir `git log -1 --format="%an <%ae>"`.

## PROIBIDO

- Pedir/logar o `client_secret`; versionar `dados/`; servir o JSON por HTTP.
- Mudar o OAuth, o parser, o ICS ou a extensão.
- Playwright, Selenium, CDN, telemetria.
- `push`, `--amend`, `git add -A`.
- Deixar `dados/google_client.json` falso ao final dos testes.

## CRITÉRIO DE ACEITE (colar a saída)

```bash
cd "C:/MarlonScripts/80 - CTM"
env -u PYTHONPATH -u PYTHONHOME .venv/Scripts/python.exe -m unittest discover -s testes -v
# 92 + novos, todos OK
env -u PYTHONPATH .venv/Scripts/python.exe app.py &
sleep 2
curl -s http://127.0.0.1:8790/ | grep -o "Novo projeto\|Desktop app\|calendar-json.googleapis.com\|googleClientFile" | sort -u
curl -s -o /dev/null -w "client_json_http=%{http_code}\n" http://127.0.0.1:8790/dados/google_client.json
git log -1 --format="%an <%ae> %s"
git status --short
```

Aceite = testes OK; os textos/links na UI; `client_json_http=404`; commit
`OPENCODE-P09`; árvore limpa; nenhum `dados/google_client.json` falso.

## CONTRATO DE RETORNO

```
RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo
```

Mais `Onde está registrado`. Diga o que não foi testado: o fluxo real do Google (o Marlon
cria o JSON e autoriza).
