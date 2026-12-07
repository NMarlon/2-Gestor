# P-09 · Calendário CTM → ICS — caderno do gestor

**Estado:** 2026-12-06 · T-P09-005 aceita no código (92 testes; `75ea433`, no GitHub). **T-P09-006 despachada:** o passo a passo do Google Cloud vai para dentro do app, com upload do `client_secret.json` (o Marlon não achou no README). Falta o OAuth real (JSON + autorização). T-P09-004 (nome da faixa + histórico + seletor) fica para depois.

## Nomeação

- **Quem é o gestor:** esta sessão (`manager-developer-hermes`), nomeada pelo Marlon em
  29/11/2026 com a frase *"Ok, agora é o seguinte, Você é um GESTOR"*. Não há perfil
  Hermes dedicado ao projeto; a cadeira é desta sessão, como no P-08. Registro feito
  porque a regra do workspace é um projeto, um gestor e um escritor.
- **Escritor:** OpenCode, via `scripts/oc-brief.ps1`, um brief por vez.
- **Projeto:** P-09, pasta `C:\MarlonScripts\80 - CTM` (existia vazia, criada 29/11 16:06;
  medida com `ls -la`). Repo git iniciado pelo executor (`aeca068`) e publicado em
  **https://github.com/NMarlon/ctm-calendario-ics** (privado, 29/11).

## Pedido do Marlon (29/11/2026, verbatim resumido)

> Um app local que funciona no navegador, semelhante aos outros que o OpenCode faz.
> Pega um link colaborativo do Outlook, ele loga na conta no navegador normalmente,
> extrai o HTML do pedaço onde está o calendário com a semana corrente — ele pode deixar
> selecionada a semana que quer extrair — e converte esse HTML em `.ICS` para importar
> na agenda. É conta colaborativa: o download direto do calendário está bloqueado.

## Problema técnico

O Outlook Web renderiza a semana em um grid; cada evento carrega um `aria-label` com
título, data, horário e local. O `.ics` publicado pelo Outlook não está disponível
(bloqueio da conta colaborativa), então o caminho é ler o DOM renderizado da semana
visível e reconstruir os eventos.

## Arquitetura aprovada (v2, 29/11 16:35)

Decisão do Marlon: **usar o navegador dele, que já está aberto** — nada de navegador
controlado. O app recebe o HTML por um script de console; não automatiza login.

```
[1] UI local          http://127.0.0.1:8790 (só loopback; 8787/8788 são P-05/P-06)
[2] Link             campo salvo em dados/config.json, mascarado na tela
[3] Marlon           abre o calendário no navegador padrão, já logado, na semana desejada
[4] Script           console (F12) → outerHTML de [data-app-section="Surface_Week"]
                     → POST /api/ingest?token=... (text/plain, CORS liberado no ingest)
[5] Parser           função pura html → eventos; aria-label + fallback geométrico (inset)
[6] Revisão          tabela na UI: dia, hora, título, local, status, categoria
[7] ICS              RFC 5545: VTIMEZONE (fuso configurável, padrão America/Sao_Paulo),
                     UID determinístico, escaping, dobra a 75 octetos, CRLF
[8] Download         arquivo ctm-AAAA-MM-DD.ics
```

- Servidor stdlib `ThreadingHTTPServer`; UI vanilla, sem CDN. Token local de 32 hex
  protege o ingest e o download; `/api/ics` não tem CORS aberto.
- Sem Playwright, sem API interna do Exchange, sem login automatizado, sem enviar dados
  para fora da máquina. O link é segredo: não vai para o git nem para log.
- Gabarito do parser: `calendar46.txt` (amostra real, 85.591 B, **30 eventos, todos com
  `aria-label` completo** — medido pelo parser: 30/30, 0 por geometria). O que falta
  provar é a captura ao vivo no navegador e a importação do `.ics` — T-P09-002.

## Tarefas

| ID | O que é | Estado |
|---|---|---|
| T-P09-001 | MVP: servidor local, captura por script no console do navegador do Marlon, parser com a amostra real + fixtures, ICS, testes, docs e commit | ✅ aceita 29/11 17:10 |
| T-P09-002 | Captura: header `Access-Control-Allow-Private-Network` + fallback por HTML colado na UI + script de clipboard | ✅ aceita 06/12 (63/63; `37be79a`) |
| T-P09-003 | Extensão MV3 para o **Dia**: botão flutuante "Enviar semana para o CTM", service worker → `/api/ingest` | ✅ aceita 06/12 (75 testes; `e451aa0`) |
| T-P09-004 | Refinamento local: `.ics` salvo com nome da faixa, histórico em `dados/ics/` e seletor de semana no popup | ⚪ próxima |
| T-P09-005 | Google Agenda: OAuth, escolha da conta/calendário e inserção dos eventos | 🟢 código aceito 06/12 (92 testes; `75ea433`); falta o OAuth do Marlon |
| T-P09-006 | UI: tutorial do Google Cloud dentro do app + upload do `client_secret.json` | 🟡 despachada 06/12 |

## Perguntas abertas

- **Q-047** — **respondida em 29/11 16:30:** o Marlon salvou a amostra real em
  `C:\MarlonScripts\80 - CTM\calendar46.txt` (85.591 B, **30 eventos, 30/30 com
  `aria-label` completo**; 0 por geometria). O parser é calibrado contra ela; não há mais
  dependência de fixture sintética para o caminho principal.
- Navegador: **decidido em 29/11** — o navegador padrão do Marlon, já aberto, com script
  no console; sem Playwright e sem perfil novo.
- Fuso: `America/Sao_Paulo` por padrão, configurável na UI (decisão do Marlon).

## Riscos conhecidos

1. **DOM do OWA muda por tenant, idioma e versão.** Mitigação: `aria-label` + fallback
   geométrico (`inset`) + amostra real + HTML de cada captura salvo para diagnóstico.
   A amostra é de 29/11/2026; uma mudança do OWA pode exigir recalibrar.
2. **CSP pode bloquear bookmarklet no Outlook.** O caminho garantido é colar o script no
   console (F12); o bookmarklet é oferta secundária. O app documenta os dois.
3. **Token local:** o ingest aceita CORS aberto (o Outlook é outra origem), por isso
   exige token. Sem ele, 403. `/api/ics` não expõe CORS aberto.
4. **Eventos que atravessam a semana ou se sobrepõem.** Recortar na semana visível e
   manter ambos; nunca inventar horário. A amostra não tem nenhum dos dois casos.
5. **Privacidade:** capturas contêm a agenda. Ficam em `dados/` (gitignored) e o app
   não sai do loopback. `calendar46.txt` não vai para o git.

## Decisões registradas

- **29/11 16:20:** porta 8790; `.ics` com TZID `America/Sao_Paulo`; uma semana por
  captura; sem API interna do Exchange.
- **29/11 16:30:** amostra real `calendar46.txt` recebida; **30 eventos, 30/30 com
  `aria-label`**; parser calibrado contra ela. Minha contagem de 22 foi grep incompleto —
  corrigida pelo executor na T-P09-001.
- **29/11 16:35:** decisão do Marlon — navegador padrão já aberto; **sem Playwright**.
  Captura por script de console (`POST /api/ingest` com token). Fuso configurável na UI.
- **29/11:** o projeto é P-09, mas a pasta continua `80 - CTM` (decisão do Marlon sobre
  o caminho). Numeração de tarefa `T-P09-NNN`.

## Entrave de captura (06/12 18:40)

O Marlon tentou o bookmarklet no Outlook e recebeu **`CTM: falha ao enviar — Failed to
fetch`**. Medição: o CORS do app está correto (OPTIONS 204 + `Access-Control-Allow-Origin: *`;
POST 200 por `curl`), mas um navegador local não consegue `fetch` de `https://example.com`
para `http://127.0.0.1:8790` — **Private Network Access** e/ou CSP do Outlook. O console
(F12) não é garantia; o texto do app que dizia isso estava errado. A correção é o header
PNA **e** o fallback por HTML colado (same-origin), que não depende de `fetch` cross-origin.
Coberto na T-P09-002: header PNA + fallback por HTML colado (63/63, commit `37be79a`).
Automação total (sem copiar/colar): o Marlon escolheu a **extensão para o Dia** em 06/12;
T-P09-003 despachada. O navegador dele é o **Dia** (`TheBrowserCompany.Dia 1.9.0.292`),
Chromium com extensões MV3 (`dia://extensions`).

## Entrave de canal (29/11 17:05)

O `scripts/oc-brief.ps1` **não repassa `--model`**; o default do CLI é
`opencode/seaglass-alpha-free`, cuja cota free estourou (*"Free usage limit reached"*), e
o wrapper sai **exit 1 sem log** (o stderr também fica vazio). O canal foi restabelecido
chamando o CLI direto com `--model opencode-go/deepseek-v4.1-flash` (plano Go do Marlon),
no mesmo diretório e com o brief por stdin. Enquanto o wrapper não tiver `-Model`, o
despacho do P-09 usa esse caminho; registrar no relatório. **Não é falha do código do
app.**

## Onde está o resto

- Brief: `briefs/2026-11-29-p09-t001b-app-calendario-ics.md` (versão que vale; o
  `t001` original está supersedido e fica como histórico).
- Fila: `DOCS/04-TAREFAS.md`, bloco do P-09.
- Painel: `DOCS/02-PROJETOS.md`, bloco P-09.
