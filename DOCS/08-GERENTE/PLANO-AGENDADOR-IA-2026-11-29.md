# Plano — "Agendador por IA" · MCP do Microsoft To Do (P-08)

> **Nota (19/12/2026):** plano histórico (29/11), não executado. Pela reescrita `Dos GERENTES.md`
> (seções 0–1, 6 e 7), o Gerente não mede nem absolve; a medição independente da F5 é do fiscal, e
> o consumo do OpenCode Go é medido por script/MegaMan. O resto permanece como plano daquela data.

**Status:** AGUARDANDO APROVAÇÃO DO MARLON. Nada criado no `1-Mini-Projetos`, nenhum
brief despachado, nenhum perfil de gestor aberto.
**Data:** 2026-11-29 15:50 (America/Sao_Paulo).
**Papel desta sessão (definição do Marlon, 29/11 15:52):** **esta sessão atua como GESTOR
do P-08.** Não se cria perfil `agendador-p08`; aqui o gestor briefa o OpenCode, mede e
reporta, e o Gerente do conjunto continua sendo o mesmo perfil.
**Pedido:** pasta nova em `1-Mini-Projetos` para um plugin MCP que ligue o OpenCode à
conta Microsoft To Do do Marlon, com login feito por ele e um visual local simples.
O OpenCode pesquisa e apresenta as ideias antes de construir. O Google Agenda fica
para outra sessão/gestor. Nome do projeto: **Agendador por IA**.

## 1. O que foi verificado hoje (não re-investigar)

| Fato | Como foi medido |
|---|---|
| `C:\MarlonScripts\1-Mini-Projetos` existe, é repo git e tem `AGENTS.md` com a regra "um projeto por vez" | `ls`, leitura do `AGENTS.md` (28 linhas) |
| O padrão "navegador local" já existe no workspace | `Terabox Auto-Backuper`: `app.py`, `INICIAR.bat`, UI em `127.0.0.1:8765`; `PDF TTS` é one-click |
| OpenCode aceita MCP local e remoto | `Jessica Haguiwara/opencode.json`: chaves `mcp.wordpress` (`type/url/headers`) e `mcp.browser` (`type/enabled/command`) — lidas sem imprimir valores |
| Config global do OpenCode existe | `C:\Users\Marlon\.config\opencode\opencode.jsonc` |
| `opencode` não está no PATH deste shell | `which opencode` → vazio; disparo real é pelo `scripts/oc-brief.ps1` |
| Códigos de projeto ocupados: P-01…P-07 | `DOCS/02-PROJETOS.md` + `DOCS/P-*`; **P-08 está livre** |
| Perfis Hermes existentes: `ctm-p06`, `jessica-p03`, `manager-developer-hermes`, `matematico`, `p05-painel`, `painel-p05`, `pdf-tts` | `ls C:\Users\Marlon\AppData\Local\hermes\profiles` — não há perfil genérico de mini-projetos |
| Workspace tem 6 modificados + 2 untracked de outras sessões | `git status --short`; nada disso será tocado |

## 2. Arquitetura proposta (sujeita à pesquisa do OpenCode)

Duas peças, ambas locais, nenhuma porta pública:

**A. App de login e status (Windows, Python)**
- `INICIAR.bat` sobe o app e abre o navegador em `127.0.0.1:<porta>`.
- Botão **Conectar conta Microsoft** → OAuth2 Authorization Code + PKCE, callback em
  `localhost`, sem client secret (public client).
- Token guardado **fora do repo**, em `%LOCALAPPDATA%` do projeto, com ACL restrita
  (avaliar DPAPI na pesquisa).
- Tela: conta conectada, listas do To Do, prévia das tarefas, botão desconectar.
- Erro de autenticação aparece com instrução, nunca como tela branca.

**B. Servidor MCP (stdio) para o OpenCode**
- Ferramentas de leitura v1: `todo_list_lists`, `todo_list_tasks`, `todo_get_task`.
- Registrado no `opencode.json` do projeto/global (a pesquisa confirma o formato e o
  escopo: só este projeto ou global).
- Ponte entre A e B, decidida na pesquisa: (b1) MCP lê o token do disco e renova com
  lock, ou (b2) MCP chama o app local via loopback. Critério: menos peças móveis,
  "abrir, logar, funcionar", sem serviço público.

**Pré-requisito real:** o Microsoft Graph exige um **app registration no Entra ID**
(Client ID, public client, PKCE). É ação manual do Marlon, uma vez, gratuita.
Sem isso, nenhum fluxo de login legítimo existe.

**Escopo de dados v1: somente leitura** (`Tasks.Read`, `User.Read`, `offline_access`).
Escrita (criar/concluir tarefa) fica para uma fase posterior, se ele pedir.

## 3. O que só o Marlon pode fazer

1. Dizer se a conta do To Do é **pessoal** ou **corporativa** (muda o caminho de consentimento).
2. Criar o app no Entra/Azure e colar o **Client ID** (passo a passo preparado; ~5 min; grátis).
   Alternativa: usar um MCP de terceiro com Client ID pronto — mais rápido, mas um terceiro
   passa a intermediar o acesso às tarefas dele. Default: app próprio.
3. Fazer o **login Microsoft** no app local — é a prova final do "funciona".
4. (Projeto irmão) consentir o Google Agenda na sessão do outro gestor.

## 4. Fases e custo

| Fase | O quê | Quem | Custo |
|---|---|---|---|
| F0 | Este plano + perguntas | Gerente | feito |
| F1 | Pesquisa e proposta: API Graph To Do, OAuth PKCE, SDK MCP, config do OpenCode, 2–3 arquiteturas comparadas, passos manuais exatos | esta sessão (gestor P-08) briefing o OpenCode (1 run) | 1 run |
| F2 | Marlon lê a proposta e decide | Marlon | — |
| F3 | App de login + token + UI, termina em "logou e listou" | OpenCode (2–3 runs) | 2–3 runs |
| F4 | Servidor MCP + wiring no OpenCode + probe, termina em leitura real | OpenCode (1–2 runs) | 1–2 runs |
| F5 | Medição independente do Gerente | Gerente | — |
| F6 | Docs, commits, digest | gestor | — |

Sem deploy, sem push, sem UI pública. Total estimado: 1 sessão de gestor + 4–5 runs.
Nada roda antes do "pode".

## 5. Critério de aceite — o que prova "pronto"

1. `INICIAR.bat` abre a UI em `127.0.0.1:<porta>`; o login Microsoft conclui; a tela
   mostra a conta e as **listas reais** do To Do.
2. O probe MCP stdio lista as ferramentas; autenticado, devolve as mesmas listas que a UI.
3. Uma sessão do OpenCode, com o MCP configurado, responde com tarefas reais.
4. `git grep` não acha token/segredo no repo; a porta escuta só em `127.0.0.1`.
5. Commits no repo do projeto e no caderno, com relatório de 8 campos.

Os itens 1 e 3 dependem do login dele. Enquanto ele não logar, o aceite para em:
"servidor sobe, expõe as ferramentas e responde 'não autenticado' com instrução clara".

## 6. Fora de escopo

- Google Agenda (outra sessão/gestor, pasta irmã).
- Lógica de agendamento ("organizar a agenda") — vem depois dos dois conectores.
- Escrita no To Do, autostart, UI pública, deploy, push.

## 7. Defaults (valem se ele não disser o contrário)

- Nome da pasta: `C:\MarlonScripts\1-Mini-Projetos\Agendador por IA - Microsoft To Do`.
- Código do projeto: **P-08**; gestor: **esta sessão** (definição do Marlon em 29/11).
- Este projeto = só Microsoft To Do; Google em pasta irmã, outro gestor.
- Conta pessoal no desenho; app próprio; v1 somente leitura.

## 8. Riscos

- **App registration é o atrito real.** "Só logar e funcionar" vale depois do setup único;
  a primeira vez tem esse passo manual.
- Conta corporativa pode exigir consentimento do admin do tenant.
- Token de refresh em disco é o ativo mais sensível: fora do repo, ACL restrita, nunca
  impresso — e rotação se aparecer em log.
- Formato/config do MCP no OpenCode muda entre versões: a pesquisa fixa a versão medida.
- API do Graph evolui; a proposta deve citar a versão da API usada.

## 9. Próximo passo

Aguardar o "pode" do Marlon. Ao aprovar: abrir o caderno `DOCS/P-08-Agendador-por-IA/GESTOR.md`
nesta sessão (papel de gestor), emitir o brief de pesquisa e despachar pelo
`scripts/oc-brief.ps1`. Nenhum perfil Hermes novo.
