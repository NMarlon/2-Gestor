# P-09 · Calendário CTM → ICS — caderno do gestor

**Estado:** 2026-11-29 · projeto aberto pelo Marlon; plano registrado, brief escrito e **não despachado** (aguardando aprovação da arquitetura e da amostra HTML).

## Nomeação

- **Quem é o gestor:** esta sessão (`manager-developer-hermes`), nomeada pelo Marlon em
  29/11/2026 com a frase *"Ok, agora é o seguinte, Você é um GESTOR"*. Não há perfil
  Hermes dedicado ao projeto; a cadeira é desta sessão, como no P-08. Registro feito
  porque a regra do workspace é um projeto, um gestor e um escritor.
- **Escritor:** OpenCode, via `scripts/oc-brief.ps1`, um brief por vez.
- **Projeto:** P-09, pasta `C:\MarlonScripts\80 - CTM` (existia vazia, criada 29/11 16:06;
  medida com `ls -la`). Repo git próprio a ser iniciado pelo executor.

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

## Arquitetura proposta (para aprovação)

```
[1] UI local          http://127.0.0.1:8790 (só loopback; 8787/8788 já são P-05/P-06)
[2] Link             campo salvo em dados/config.json, mascarado na tela
[3] Navegador        Edge do sistema via Playwright, perfil persistente em dados/navegador/
                     (o Marlon loga UMA vez; cookies ficam no perfil local)
[4] Captura          botão "Capturar semana exibida" → outerHTML do grid semanal
                     salvo em dados/capturas/<timestamp>.html + eventos em .json
[5] Parser           função pura html → eventos; prefere aria-label, fallback geométrico
[6] Revisão          tabela na UI: dia, hora, título, local, e "não interpretados"
[7] ICS              RFC 5545: VTIMEZONE America/Sao_Paulo, UID determinístico,
                     escaping, dobra a 75 octetos, CRLF; dia inteiro = VALUE=DATE
[8] Download         arquivo ctm-AAAA-MM-DD.ics
```

- Servidor em `http.server` (stdlib) + thread dedicada ao Playwright (uma instância,
  sem headless no login). UI em HTML/CSS/JS vanilla, sem CDN.
- Sem API interna do Exchange, sem login automatizado, sem enviar dados para fora da
  máquina. O link é segredo: não vai para o git nem para log.
- Entregável do MVP: funciona com fixtures offline (modo de teste) e com o link real
  quando o Marlon logar. O DOM real do tenant dele é a única coisa que não dá para
  provar sem a conta — por isso a T-P09-002.

## Tarefas

| ID | O que é | Estado |
|---|---|---|
| T-P09-001 | MVP: servidor local, captura via Playwright/Edge, parser com fixtures, ICS, testes, docs e commit | ⚪ escrita, brief pronto, aguardando "pode" |
| T-P09-002 | Calibração do parser contra o HTML real da conta (depende de amostra ou do teste do Marlon) | ⚪ depende da 001 |

## Perguntas abertas

- **Q-047** — amostra do HTML real (Ctrl+S da página do calendário) para o OpenCode
  calibrar sem a senha. Default se não houver: entrega com fixtures e calibração depois.
- Navegador: Edge por padrão; Chrome só se ele pedir.
- Fuso: `America/Sao_Paulo` por padrão; se o calendário do CTM estiver em outro fuso,
  ajustar na T-P09-002 com a hora que o OWA mostra.

## Riscos conhecidos

1. **DOM do OWA muda por tenant, idioma e versão.** Mitigação: `aria-label` +
   fallback geométrico + amostra real + HTML de cada captura salvo para diagnóstico.
2. **SSO/MFA.** Perfil persistente resolve o login manual; se o Edge controlado não
   herdar o SSO do Windows, o login será digitado uma vez no perfil do app.
3. **Link "colaborativo" pode não ser OWA puro** (pode ser página de publicação de
   calendário). A amostra resolve antes de o parser ser fechado.
4. **Eventos que atravessam a semana ou se sobrepõem.** Recortar na semana visível e
   manter ambos; nunca inventar horário.
5. **Privacidade:** capturas contêm a agenda. Ficam em `dados/` (gitignored) e o app
   não sai do loopback.

## Decisões registradas

- **29/11:** porta 8790; Edge + Playwright; perfil em `dados/navegador/`; sem API
  interna do Exchange; `.ics` com TZID `America/Sao_Paulo`; uma semana por captura.
- **29/11:** o projeto é P-09, mas a pasta continua `80 - CTM` (decisão do Marlon sobre
  o caminho). Numeração de tarefa `T-P09-NNN`.

## Onde está o resto

- Brief: `briefs/2026-11-29-p09-t001-app-calendario-ics.md`.
- Fila: `DOCS/04-TAREFAS.md`, bloco do P-09.
- Painel: `DOCS/02-PROJETOS.md`, bloco P-09.
