# T-P09-001 · App local: calendário do Outlook Web → .ICS

**SUPERSEDIDO em 2026-11-29 16:35.** A amostra real (`calendar46.txt`) e a decisão do
Marlon de usar o navegador padrão mudaram a arquitetura. **A versão que vale é
`briefs/2026-11-29-p09-t001b-app-calendario-ics.md`.** Este arquivo fica como histórico.

**Status do brief: APROVADO — despachado em 2026-11-29 16:20.** Arquitetura com os
defaults declarados (Edge do sistema, `America/Sao_Paulo`, fixtures offline). Qualquer
ajuste é reversível e será registrado no caderno do P-09.

Projeto: **P-09 · Calendário CTM → ICS**
Repo (a criar): `C:\MarlonScripts\80 - CTM`
Executor: OpenCode. Gestor: sessão `manager-developer-hermes` (cadeira nomeada pelo Marlon
em 29/11/2026). Um escritor por vez.

---

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- `C:\MarlonScripts\80 - CTM` **existe e está vazia** (`ls -la`, 29/11/2026 16:06). É o
  repositório do projeto. Não crie subpasta de projeto; o próprio diretório é o repo.
- O pedido do Marlon, verbatim:

  > Um app local que funciona no navegador, semelhante aos outros que o OpenCode faz.
  > Pega um link colaborativo do Outlook, ele vai poder logar na conta dele no navegador
  > normalmente, extrai o HTML especificamente do pedaço onde está o calendário com a
  > semana corrente. Ele pode deixar selecionada já a semana que quer extrair. E converte
  > esse HTML num `.ICS`, para importar na agenda. É conta colaborativa: o download
  > direto no calendário está bloqueado.

- Pesquisa já feita pelo gestor (não repita):
  1. **O Outlook Web rotula cada evento com `aria-label`** contendo título, data, horário
     e, quando existe, local/organizador. Scripts públicos de extração usam exatamente
     isso (`document.querySelectorAll("[class^='root-']")` → `ariaLabel`). Fonte:
     `medium.datadriveninvestor.com/extract-calendar-entries-from-outlook-online-with-js-a0d0a7ab8785`
     (jun/2025) e a skill `organisciak/skills` → `outlook-web/SKILL.md` (Playwright com
     sessão persistente; URLs `/calendar/view/week`).
  2. **Playwright `launch_persistent_context(user_data_dir, channel="msedge")`** mantém o
     login entre execuções. **Não** usar o `User Data` padrão do Edge do usuário — dá
     conflito quando o Edge está aberto e o Playwright não o controla (issue
     `microsoft/playwright#21019`). Usar um diretório próprio do app.
  3. **ICS:** RFC 5545 exige `VTIMEZONE` para `TZID` (icalendar.org §3.6.5 e §3.2.19).
     A biblioteca `icalendar` gera o `VTIMEZONE` a partir de `zoneinfo.ZoneInfo` e tem
     `Calendar.add_missing_timezones()` (icalendar.readthedocs.io).
- Portas já ocupadas na máquina: **8787** (P-05 Painel Hermes) e **8788** (P-06 painel do
  vigia). Use **8790** para este app.
- `medir-cdp.py` é ferramenta de medição, **não** deve ser usada por este app.
- Ambiente: Windows. O shell do agente é bash/MSYS. Existe `python` 3.11/3.14; o P-06 usa
  3.11. **Nunca rode o projeto com `PYTHONPATH` herdado** — use
  `env -u PYTHONPATH -u PYTHONHOME .venv/Scripts/python.exe ...`.

## OBJETIVO (um resultado verificável)

Um app local em Python que, rodando em `http://127.0.0.1:8790`, permita:

1. colar/salvar o link colaborativo do Outlook Web;
2. abrir esse link num **Edge controlado, com perfil persistente** em `dados/navegador/`,
   para o Marlon logar e navegar até a semana que quer extrair;
3. clicar em **"Capturar semana exibida"** e obter os eventos da semana visível;
4. revisar os eventos numa tabela (dia, hora, título, local) e ver quantos ficaram
   "não interpretados";
5. clicar em **"Baixar .ICS"** e receber um arquivo `.ics` válido, pronto para importar
   na agenda.

O app funciona **sem login** em modo `fixture` (para testes e aceite) e com o link real
quando o Marlon logar. A extração do DOM real é a única coisa que não pode ser provada
sem a conta dele; ela fica declarada como não testada e vira a T-P09-002.

## ARQUITETURA OBRIGATÓRIA (justifique qualquer desvio no relatório)

```
app.py            servidor HTTP stdlib (ThreadingHTTPServer) em 127.0.0.1:8790
navegador.py      thread dedicada + Playwright sync; UMA instância de navegador
extrator.py       função pura: html -> list[Evento]; sem I/O e sem navegador
ics.py            função pura: eventos -> bytes .ics (RFC 5545)
modelo.py         dataclass Evento
web/index.html    UI vanilla (sem CDN), CSS/JS embutidos ou em web/
testes/           unittest stdlib + fixtures HTML
dados/            gitignored: config.json, navegador/, capturas/
DOCS/             docs do projeto (abaixo)
README.md         como instalar, rodar e usar
```

- **Servidor:** `127.0.0.1` apenas. Rotas mínimas:
  - `GET /` → UI;
  - `GET /api/status` → JSON `{link_salvo, navegador_aberto, url_atual, logado,
    eventos_visiveis, modo}`;
  - `POST /api/link` → salva o link em `dados/config.json` (mascarado na UI e no log);
  - `POST /api/abrir` → abre o link no navegador persistente (no-op se já aberto);
  - `POST /api/capturar` → extrai o DOM da página ativa, salva
    `dados/capturas/<AAAAMMDD-HHMMSS>.html` e o JSON de eventos; devolve os eventos;
  - `GET /api/ics` → devolve o `.ics` da última captura com
    `Content-Type: text/calendar; charset=utf-8`.
- **Navegador:** `chromium.launch_persistent_context(str(dados/navegador), channel="msedge",
  headless=False)`. Uma janela só. Não matar nem fechar Edge do usuário. Se o perfil do
  app estiver em uso, devolver erro legível ("feche a janela do app antes de reabrir") em
  vez de tentar `taskkill`. `POST /api/abrir` deve esperar `load` e devolver o estado;
  não exija que o usuário já esteja logado.
- **A thread do navegador** recebe comandos por `queue.Queue` e devolve por `Future`/evento.
  O Playwright sync não é thread-safe: **toda** chamada ao Playwright acontece nessa
  thread. O servidor HTTP nunca toca no Playwright diretamente.
- **Modo fixture:** `CTM_MODO=fixture` faz o app ler `testes/fixtures/semana-ptbr.html`
  em vez do navegador. Sem Playwright, sem rede, sem janela. É o modo do aceite.

## EXTRAÇÃO — o núcleo

`extrair_eventos(html: str, tz: str = "America/Sao_Paulo") -> list[Evento]`

- Prefira o `aria-label` dos elementos de evento. Os rótulos reais seguem padrões como:
  - pt-BR: `Reunião, quarta-feira, 3 de dezembro de 2026, 11:00 - 14:00, Sala 2`
  - en-US: `Meeting, Wednesday, December 3, 2026, 11:00 AM to 2:00 PM, Room 2`
  - dia inteiro: variação com "dia inteiro"/"all day" **sem** faixa de horário.
- O parser deve ser **tolerante**: maiúsculas/minúsculas, `–`/`-`/`a`/`to`, segundos
  opcionais, local opcional, título com vírgulas (o título é o primeiro campo, mas pode
  conter vírgula — use a posição dos campos de data/hora para separar, não `split(",")` cego).
- **Nunca invente horário.** Se o rótulo não casar, o evento entra em
  `nao_interpretados` com o texto original e a UI mostra o aviso.
- **Fallback geométrico obrigatório:** se não houver `aria-label` utilizável, localizar o
  grid semanal, as colunas com data no cabeçalho e o eixo de horas; derivar dia e faixa
  do topo/altura do bloco. Documente os seletores testados em `DOCS/02-ARQUITETURA.md`.
  Se o fallback não for viável no HTML disponível, **pare e reporte** — não entregue só
  o caminho feliz.
- Salve sempre o HTML **completo** da página ativa junto da captura (o grid pode ter
  iframes ou containers que só existem no tenant real). O JSON de eventos deve guardar
  `origem` (aria/geometria), para diagnóstico.
- Recorte na semana exibida: evento que começa antes ou termina depois tem as bordas
  limitadas à semana; evento de dia inteiro com vários dias vira um `VEVENT` por dia ou
  um `VEVENT` com `DTEND` exclusivo — escolha uma regra, documente e teste.
- Sobreposição de eventos: mantenha os dois. Nunca deduplique por título/hora sem
  registrar a decisão.

## ICS — RFC 5545

- `BEGIN:VCALENDAR`, `VERSION:2.0`, `PRODID:-//P-09 CTM//Calendario semanal//PT-BR`,
  `CALSCALE:GREGORIAN`, `METHOD:PUBLISH`, `X-WR-CALNAME:CTM — semana de DD/MM/AAAA`.
- `VTIMEZONE` com `TZID:America/Sao_Paulo` presente antes dos `VEVENT`. Use
  `icalendar` (instalada no `.venv`) **ou** gere à mão; em qualquer caso, o resultado
  tem de passar o round-trip com `icalendar`.
- Cada evento:
  - `UID`: determinístico, `sha1(inicio|fim|titulo|local)[:32]@ctm-local` (reexportar a
    mesma semana não duplica ao importar);
  - `DTSTAMP` em UTC, `DTSTART;TZID=America/Sao_Paulo`, `DTEND;TZID=...`;
  - dia inteiro: `DTSTART;VALUE=DATE` e `DTEND;VALUE=DATE` (fim exclusivo);
  - `SUMMARY`, `LOCATION` (se houver), `DESCRIPTION` (se houver), `STATUS:CONFIRMED`;
  - escaping correto de `,`, `;`, `\` e quebra de linha; linhas CRLF e dobra a 75 octetos.
- Ordenar por início. Nome do arquivo: `ctm-<AAAA-MM-DD>.ics` (segunda-feira da semana).

## UI — mínima e clara

- Cabeçalho com o nome e o estado: link salvo (mascarado), navegador aberto/fechado,
  "logado: sim/não/não sei", contagem de eventos visíveis.
- Campos/botões: colar link → Salvar; **Abrir no navegador**; **Capturar semana exibida**;
  **Baixar .ICS**.
- Tabela de eventos com dia, início, fim, título, local e origem; linha separada com os
  não interpretados (texto cru).
- Mensagem de erro legível em cada falha (sem stack trace na tela).
- Acessível: labels nos campos, botões com texto, alvos de toque ≥ 44 px, sem overflow em
  390 px. Sem cor inventada; use a paleta neutra do app.
- **Não** incluir campo de senha, "lembrar senha", telemetria, CDN ou fonte externa.

## RESTRIÇÕES (violação = entrega rejeitada)

1. **Nunca pedir, capturar ou armazenar a senha do Marlon.** O login é digitado por ele na
   janela do Edge controlado.
2. **Nunca usar o perfil padrão do Edge/Chrome do usuário**; só `dados/navegador/`.
3. **Nunca enviar o link, cookies, capturas ou eventos para fora da máquina.** Sem
   analytics, sem CDN, sem fonte remota.
4. **Nunca usar a API interna do Exchange/OWA** (`service.svc` e afins). O escopo é o DOM
   renderizado.
5. **Não versionar** `dados/`, `.venv/`, `logs/`, `__pycache__/`, `.env`. `.gitignore`
   obrigatório.
6. **Não tocar** em outros repositórios (`2-Gestor`, `81 - Alerta...`, `Jessica...` etc.).
   `git init` só em `C:\MarlonScripts\80 - CTM`.
7. **Sem `push`.** Sem remote. Commit local ao final.
8. **Sem inventar** eventos, horários, locais ou "sem alterações": falha de extração é
   falha declarada.
9. Se o HTML real ou o link contradizerem este brief (por exemplo, não é OWA puro),
   **pare e reporte** antes de adaptar o escopo.

## ENTREGÁVEIS

- Código e UI conforme acima, funcionando em modo fixture.
- `DOCS/00-INDICE.md`, `01-ESCOPO.md`, `02-ARQUITETURA.md`,
  `03-ERROS-E-APRENDIZADOS.md`, `04-TAREFAS.md`, `05-BACKLOG.md`, `06-PERGUNTAS.md`
  (padrão da "Instrução Básicas de Novo Projeto") e `AGENTS.md` citando os docs.
- `README.md`: instalar (`py -3.11 -m venv .venv`, `pip install -r requirements.txt`,
  `playwright` usa o Edge do sistema), rodar (`python app.py`), logar, capturar, baixar.
- `requirements.txt` com versões fixadas (`playwright`, `icalendar`).
- Fixtures em `testes/fixtures/`: `semana-ptbr.html`, `semana-enus.html`,
  `semana-dia-inteiro.html` e `semana-sobreposta.html`, sintéticas, com `aria-label`
  no formato documentado. **Declare em `DOCS/03-ERROS-E-APRENDIZADOS.md` que fixture
  sintética não é DOM real** — ela prova o parser, não o tenant.
- Testes `unittest` cobrindo: pt-BR, en-US, dia inteiro, título com vírgula/acento,
  sobreposição, escaping do ICS, round-trip com `icalendar`, `UID` estável em duas
  gerações.

## CRITÉRIO DE ACEITE (rodar e colar a saída)

```bash
cd "C:/MarlonScripts/80 - CTM"

# 1. testes (stdlib; sem rede)
env -u PYTHONPATH -u PYTHONHOME .venv/Scripts/python.exe -m unittest discover -s testes -v

# 2. servidor em modo fixture
CTM_MODO=fixture env -u PYTHONPATH -u PYTHONHOME .venv/Scripts/python.exe app.py &
sleep 2
curl -s -o /dev/null -w "home=%{http_code}\n" http://127.0.0.1:8790/
curl -s http://127.0.0.1:8790/api/eventos | head -c 800
curl -s -D - http://127.0.0.1:8790/api/ics -o /tmp/ctm.ics | grep -i "content-type"

# 3. ICS válido e republicável
env -u PYTHONPATH .venv/Scripts/python.exe - <<'PY'
from icalendar import Calendar
b = open("/tmp/ctm.ics","rb").read()
c = Calendar.from_ical(b)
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

Aceite = todos os testes passam; `home=200`; `VEVENT` ≥ 4 e `VTIMEZONE=True`;
`content-type: text/calendar`; `127.0.0.1:8790` (não `0.0.0.0`); árvore limpa; commit
`OPENCODE-P09 <p09@2gestor.local>`.

## O QUE NÃO ESTÁ NO ESCOPO

- Sincronização automática, agendador, notificação, múltiplas semanas, edição de eventos.
- Login programático, OAuth, Graph API, API interna do Exchange.
- Deploy ou publicação em qualquer lugar.
- Calibrar contra o tenant real do CTM (vira T-P09-002, com a amostra do Marlon).
- Push, GitHub, release.

## CONTRATO DE RETORNO

Responda com os 8 campos:

```
RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo
```

Mais `Onde está registrado: <arquivo>:<seção>` (no repo do projeto). Diga
explicitamente: quantos testes passaram, quantos eventos a fixture produziu, e o que
não foi testado (DOM real do OWA, importação real na agenda).
