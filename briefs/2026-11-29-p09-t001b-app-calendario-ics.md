# T-P09-001 · App local: calendário do Outlook Web → .ICS

**Versão b — reescrita em 2026-11-29 16:35** após a amostra real (`calendar46.txt`) e a
decisão do Marlon de usar o navegador padrão já aberto. **Substitui o brief
`2026-11-29-p09-t001-app-calendario-ics.md`.**

Projeto: **P-09 · Calendário CTM → ICS**
Repo (a criar): `C:\MarlonScripts\80 - CTM`
Executor: OpenCode. Gestor: sessão `manager-developer-hermes` (cadeira nomeada pelo Marlon
em 29/11/2026). Um escritor por vez.

---

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- `C:\MarlonScripts\80 - CTM` é o repositório do projeto (pasta raiz, sem subpasta).
- **Amostra real já existe:** `C:\MarlonScripts\80 - CTM\calendar46.txt` — **85.591 B**,
  UTF-8, CRLF, o `outerHTML` do container do calendário semanal do Outlook Web, copiado
  pelo Marlon em 29/11/2026 (semana **29/11 a 05/12/2026**). **Use-a como gabarito.**
- Estrutura medida na amostra (não invente outra):
  - O container tem `role="main"`, `data-app-section="Surface_Week"` e
    `aria-label="modo de exibição calendário, hora atual: Dom, 08:23"`.
  - O cabeçalho da semana tem
    `aria-label="29 de Novembro – 05 de Dezembro de 2026, vá para um intervalo de datas ou data específico."`.
  - Cada evento é: `<div data-calitemid="..." data-itemindex="1" data-tabid="..." data-conflict="0" class="..." style="inset: 42.7083% 0% 52.0833%; cursor: pointer;">` contendo
    `<div role="button" ... aria-label="TÍTULO, HH:MM para HH:MM, Dia-da-semana, DD de Mês de AAAA, [LOCAL], [Por ORGANIZADOR], [STATUS], [recorrência], [Categorizado como CATEGORIA]">`.
  - **22 eventos reais** na amostra: 4 na segunda (30/11), 6 na terça (01/12), 7 na sexta
    (04/12), 5 no sábado (05/12). Além deles: 1 cabeçalho de semana e 1 bloco
    `"08:30 a 09:00, Domingo, 29 de Novembro de 2026, Fora do horário de trabalho"` —
    **esse bloco não é evento e deve ser descartado** (conte como ignorado).
  - Prefixos de ícone aparecem no título: `"Ícone de meta, Treinamento Semanal , ..."`,
    `"Ícone de ônibus, Voltar do CTM, ..."`, `"Ícone de garfo e faca, Almoço, ..."`.
    Remova `^Ícone de [^,]+, ` e normalize espaços antes da vírgula.
  - Status vistos: `Busy`, `Free`, `Tentative`. Recorrência: `Exceção para evento
    recorrente`, `Evento recorrente`. Categoria: `Categorizado como ...`. Organizador:
    `Por RH Brasil`. Local é opcional e, quando existe, é o campo logo após a data
    (ex.: `Capela ao lado do Templo de São Paulo e transmissão via Zoom: https://...`).
- **Decisão do Marlon (29/11):** usar o **navegador padrão que já está aberto**, não um
  navegador controlado. Portanto: **sem Playwright**, sem perfil novo, sem automação de
  login. O app local recebe o HTML por um script que ele cola no console (F12) do
  navegador já logado — e oferece o mesmo script como bookmarklet, com o aviso de que
  CSP pode bloquear.
- **Fuso:** `America/Sao_Paulo` como padrão, mas **configurável na UI** (decisão dele).
- Portas ocupadas: 8787 (P-05) e 8788 (P-06). Use **8790**.
- Ambiente: Windows; shell do agente é bash/MSYS. Python 3.11. Rode sempre com
  `env -u PYTHONPATH -u PYTHONHOME .venv/Scripts/python.exe ...` (o `PYTHONPATH` do
  agente quebra imports do venv).

## OBJETIVO (um resultado verificável)

Um app local em `http://127.0.0.1:8790` que:

1. mostra o passo a passo e um botão **"Copiar script de captura"**;
2. recebe o HTML da semana por `POST /api/ingest` (texto puro, com token local);
3. parseia os eventos (título, dia, início, fim, local, status, organizador, categoria);
4. mostra a tabela da semana e quantos itens ficaram "não interpretados";
5. gera e entrega `ctm-AAAA-MM-DD.ics` (RFC 5545) para importar na agenda;
6. funciona **offline**, sem navegador controlado e sem enviar nada para fora.

Critério de ouro: rodar o parser contra a amostra real `calendar46.txt` e obter **22
eventos**, 0 não interpretados, semana `29/11–05/12/2026`, e um `.ics` com 22 `VEVENT` e
`VTIMEZONE` `America/Sao_Paulo`.

## ARQUITETURA OBRIGATÓRIA (justifique qualquer desvio)

```
app.py            servidor HTTP stdlib (ThreadingHTTPServer) em 127.0.0.1:8790
extrator.py       função pura: html -> (semana, eventos, nao_interpretados)
ics.py            função pura: eventos -> bytes .ics (RFC 5545)
modelo.py         dataclass Evento (e Semana)
web/index.html    UI vanilla (sem CDN)
web/capture.js    script de captura servido/gerado pelo app (console + bookmarklet)
testes/           unittest stdlib; fixture real + fixtures sintéticas
dados/            gitignored: config.json, capturas/
DOCS/             docs do projeto
README.md         como instalar, rodar e usar
```

### Rotas

- `GET /` → UI (same-origin).
- `GET /api/status` → `{semana, total, nao_interpretados, fuso, link_salvo_mascarado,
  tem_captura, token}` (o token só para a própria UI same-origin; não exponha em CORS
  aberto).
- `POST /api/link` → salva o link em `dados/config.json` (mascarado na tela e no log;
  nunca imprimir a URL inteira).
- `POST /api/fuso` → troca o fuso (validar com `zoneinfo.ZoneInfo`).
- `POST /api/ingest?token=...` → corpo `text/plain` com o HTML; **CORS liberado** para o
  navegador do Outlook (`Access-Control-Allow-Origin: *`), mas **sem token → 403** com
  motivo. Limite de corpo: 10 MB. Salva `dados/capturas/<timestamp>.html` e o JSON.
- `GET /api/eventos` → últimos eventos em JSON.
- `GET /api/ics` → `.ics` da última captura, `Content-Type: text/calendar; charset=utf-8`.
  Exige token via query (`?token=...`) **ou** same-origin; **não** mande CORS aberto
  neste endpoint (um site qualquer não pode ler a agenda).
- `GET /capture.js` → devolve o script de captura já preenchido com porta e token.
- `OPTIONS` nos endpoints de ingestão → responde CORS e 204.

### Script de captura (o coração do fluxo)

O app gera um texto pronto para o Marlon colar no console do navegador **já logado**:

```js
(async () => {
  const el = document.querySelector('[data-app-section="Surface_Week"]')
          || document.querySelector('[role="main"]')
          || document.body;
  const r = await fetch('http://127.0.0.1:8790/api/ingest?token=SEU_TOKEN', {
    method: 'POST',
    headers: {'Content-Type': 'text/plain;charset=UTF-8'},
    body: el.outerHTML
  });
  alert(await r.text());
})();
```

- O `text/plain` evita preflight; a query leva o token.
- O app deve mostrar: (1) copiar o script; (2) abrir o calendário na semana desejada;
  (3) colar no console e Enter; (4) voltar ao app. E oferecer o bookmarklet equivalente,
  avisando que **CSP do Outlook pode bloquear** — o console é o caminho garantido.
- O token é gerado uma vez em `dados/config.json` (32 hex), exibido na UI e exigido no
  ingest. Sem token, o endpoint recusa.

## EXTRAÇÃO — requisitos

`extrair_eventos(html: str, fuso: str = "America/Sao_Paulo") -> Resultado`

- Achar os eventos por `[data-calitemid]` + `div[role="button"][aria-label]` (o
  `data-calitemid` identifica a instância; use-o no UID). Não dependa de classes
  `root-*`, que mudam.
- Separar o `aria-label` **pela posição da faixa de horário**, não por `split(",")` cego:
  o título é tudo antes de `, HH:MM para HH:MM`; o resto é data, local, organizador,
  status e categoria.
- Aceitar `HH:MM para HH:MM` (formato real), `HH:MM a HH:MM`, `HH:MM - HH:MM` e
  `HH:MM to HH:MM`; segundos opcionais; `–`/`-`.
- Remover prefixo de ícone (`^Ícone de [^,]+, `) e `strip()` no título.
- Mapear status: `Busy` → `TRANSP:OPAQUE`; `Free` → `TRANSP:TRANSPARENT`;
  `Tentative` → `STATUS:TENTATIVE` + `TRANSP:OPAQUE`. `Busy`/`Free`/`Tentative` **não**
  são local.
- Local: campo após a data **somente se** não for status, nem `Por ...`, nem
  `Exceção para evento recorrente`, nem `Evento recorrente`, nem `Categorizado como ...`.
  Local pode conter vírgulas? No gabarito, não. Se contiver, mantenha inteiro até o
  próximo campo reconhecido.
- Categoria (`Categorizado como X`) → `CATEGORIES:X`. Organizador (`Por X`) →
  `DESCRIPTION` como `Organizador: X` (não invente e-mail nem `ORGANIZER` sem endereço).
- Semana: ler o `aria-label` do cabeçalho `DD de Mês – DD de Mês de AAAA`. Se não
  existir, derivar da menor/maior data dos eventos e avisar.
- Descartar explicitamente: `Fora do horário de trabalho`, `Meu plano de trabalho: ...`,
  qualquer aria-label sem faixa de horário. Contar como ignorados, nunca como eventos.
- **Nunca inventar horário.** Se um evento não casar, vai para `nao_interpretados` com o
  texto original; a UI mostra a contagem e a lista.
- **Fallback geométrico:** a amostra tem `style="inset: T% 0% B%"` no ancestral
  `[data-calitemid]`; T/B são porcentagens do dia e batem com o horário (10:15 →
  42.7083%). Implemente o fallback usando `inset` quando o `aria-label` não tiver hora,
  e documente em `DOCS/02-ARQUITETURA.md`. Se não for viável no HTML recebido, reporte.
- A amostra **não tem** evento de dia inteiro nem evento atravessando a semana. O parser
  deve suportar `VALUE=DATE` quando não houver faixa de horário (ex.: "dia inteiro"),
  com teste sintético, e declarar isso como não provado no gabarito real.

## ICS — RFC 5545

- `BEGIN:VCALENDAR`, `VERSION:2.0`, `PRODID:-//P-09 CTM//Calendario semanal//PT-BR`,
  `CALSCALE:GREGORIAN`, `METHOD:PUBLISH`,
  `X-WR-CALNAME:CTM — semana de DD/MM/AAAA`.
- `VTIMEZONE` com `TZID` do fuso escolhido (padrão `America/Sao_Paulo`), antes dos
  `VEVENT`. Use `icalendar` no `.venv` para gerar/validar o `VTIMEZONE`, ou gere à mão;
  em qualquer caso, o resultado tem de passar o round-trip com `icalendar`.
- Cada evento: `UID` determinístico
  (`sha1(calitemid|inicio.isoformat()|titulo)[:32]@ctm-local`), `DTSTAMP` UTC,
  `DTSTART;TZID=...`, `DTEND;TZID=...`, `SUMMARY`, `LOCATION` (se houver),
  `DESCRIPTION` (organizador, categoria, recorrência — sem inventar), `STATUS:CONFIRMED`,
  `TRANSP` conforme o status, `CATEGORIES` quando houver.
- Dia inteiro: `DTSTART;VALUE=DATE` e `DTEND;VALUE=DATE` (fim exclusivo).
- Escaping de `,`, `;`, `\` e quebra de linha; CRLF; dobra a 75 octetos.
- Ordenar por início. Nome: `ctm-AAAA-MM-DD.ics` (primeiro dia da semana).

## UI — mínima e clara

- Cabeçalho com nome, fuso (select configurável com pelo menos `America/Sao_Paulo`,
  `America/New_York`, `America/Mexico_City`, `Europe/London`, `UTC`), link salvo
  mascarado, semana detectada, contagem de eventos e de não interpretados.
- Passo a passo numerado (1 copiar script, 2 abrir o calendário na semana, 3 colar no
  console, 4 voltar e baixar).
- Botões: **Copiar script**, **Copiar link do calendário**, **Baixar .ICS**.
- Tabela: dia, início, fim, título, local, status, categoria, origem (aria/geometria).
- Lista separada de não interpretados (texto cru), se houver.
- Mensagens de erro legíveis, sem stack trace. Sem senha, sem telemetria, sem CDN.
- 390 px sem overflow; alvos de toque ≥ 44 px; labels nos campos.

## RESTRIÇÕES (violação = entrega rejeitada)

1. **Nada de Playwright, Selenium, navegador controlado ou perfil de navegador.** O
   navegador é o do Marlon, já aberto, e o script roda no console dele.
2. **Não enviar link, HTML, cookies ou eventos para fora da máquina.** Sem CDN, sem
   analytics, sem fonte remota.
3. **Não ler nem armazenar a senha dele.** O script só lê o DOM da página atual.
4. **Não versionar** `dados/`, `calendar46.txt`, `.venv/`, `logs/`, `__pycache__/`,
   `.env`. `.gitignore` obrigatório.
5. **Não tocar** em outros repositórios. `git init` só em `C:\MarlonScripts\80 - CTM`.
6. **Sem `push`,** sem remote.
7. **Nada inventado:** falha de extração é falha declarada; `Fora do horário de trabalho`
   não é evento; não complete campo ausente com suposição.
8. Se a amostra contradizer este brief, **pare e reporte** antes de adaptar o escopo.

## ENTREGÁVEIS

- Código e UI conforme acima, rodando em modo offline com a amostra real.
- `requirements.txt` com `icalendar` (versão fixada). Sem Playwright.
- `README.md`: instalar, rodar, capturar no console, baixar o `.ics`, trocar o fuso.
- `DOCS/00-INDICE.md`, `01-ESCOPO.md`, `02-ARQUITETURA.md`,
  `03-ERROS-E-APRENDIZADOS.md`, `04-TAREFAS.md`, `05-BACKLOG.md`, `06-PERGUNTAS.md`
  e `AGENTS.md` citando os docs.
- Testes `unittest`:
  - **gabarito real**: `calendar46.txt` (raiz) → 22 eventos, 0 não interpretados,
    semana 29/11–05/12/2026; `Fora do horário` ausente; títulos sem `"Ícone de"`;
    conferir os horários de amostra (ex.: `Ir pro CTM` 30/11 10:15–11:30);
  - sintéticos: dia inteiro, título com vírgula/acento, sobreposição;
  - ICS: round-trip `icalendar`, 22 `VEVENT`, `VTIMEZONE`, `UID` estável em duas gerações;
  - servidor: `GET /` 200; `POST /api/ingest` sem token 403; com token 200; `/api/ics`
    `text/calendar`.
- Se o teste do gabarito real falhar por ausência de `calendar46.txt`, o teste deve
  **falhar**, não pular: a amostra faz parte do aceite desta tarefa.

## CRITÉRIO DE ACEITE (rodar e colar a saída)

```bash
cd "C:/MarlonScripts/80 - CTM"

# 1. testes (stdlib + icalendar no venv)
env -u PYTHONPATH -u PYTHONHOME .venv/Scripts/python.exe -m unittest discover -s testes -v

# 2. servidor
env -u PYTHONPATH -u PYTHONHOME .venv/Scripts/python.exe app.py &
sleep 2
curl -s -o /dev/null -w "home=%{http_code}\n" http://127.0.0.1:8790/
TOKEN=$(env -u PYTHONPATH .venv/Scripts/python.exe -c "import json;print(json.load(open('dados/config.json'))['token'])")
curl -s -o /dev/null -w "ingest_sem_token=%{http_code}\n" -X POST --data-binary @calendar46.txt http://127.0.0.1:8790/api/ingest
curl -s -o /dev/null -w "ingest_com_token=%{http_code}\n" -X POST --data-binary @calendar46.txt "http://127.0.0.1:8790/api/ingest?token=$TOKEN"
curl -s "http://127.0.0.1:8790/api/eventos?token=$TOKEN" | head -c 500
curl -s -D - "http://127.0.0.1:8790/api/ics?token=$TOKEN" -o /tmp/ctm.ics | grep -i "content-type"

# 3. ICS válido
env -u PYTHONPATH .venv/Scripts/python.exe - <<'PY'
from icalendar import Calendar
c = Calendar.from_ical(open("/tmp/ctm.ics","rb").read())
evs = [x for x in c.walk() if x.name=="VEVENT"]
print("VEVENT=", len(evs))
print("VTIMEZONE=", any(x.name=="VTIMEZONE" for x in c.walk()))
print("primeiro=", evs[0].get("DTSTART").dt, evs[0].get("SUMMARY"))
PY

# 4. bind só no loopback
netstat -ano | grep ":8790" | head

# 5. commit assinado
git -C "C:/MarlonScripts/80 - CTM" log -1 --format="%an <%ae> %s"
git -C "C:/MarlonScripts/80 - CTM" status --short
```

Aceite = testes passam; `home=200`; `ingest_sem_token=403`; `ingest_com_token=200`;
`VEVENT=22`; `VTIMEZONE=True`; `content-type: text/calendar`; `127.0.0.1:8790` (não
`0.0.0.0`); árvore limpa; commit `OPENCODE-P09 <p09@2gestor.local>`.

## O QUE NÃO ESTÁ NO ESCOPO

- Sincronização automática, agendador, notificação, múltiplas semanas no mesmo `.ics`.
- Playwright/Selenium/login programático/Graph API/API interna do Exchange.
- Deploy, publicação, push, GitHub.
- Testar no tenant real (o Marlon faz com o script; se algo falhar, vira T-P09-002).
- Importar o `.ics` no Google/Outlook: o aceite prova o formato e o round-trip; a
  importação real é do Marlon.

## CONTRATO DE RETORNO

Responda com os 8 campos:

```
RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo
```

Mais `Onde está registrado: <arquivo>:<seção>` (no repo do projeto). Diga quantos testes
passaram, quantos eventos a amostra real produziu e o que não foi testado (tenant real,
importação na agenda).
