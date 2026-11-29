# Brief — P-08 · T-P08-001 · Pesquisa e proposta do MCP Microsoft To Do

**Projeto:** Agendador por IA (P-08)
**Executor:** OpenCode
**Data:** 2026-11-29
**Natureza:** PESQUISA E PROPOSTA. Não implementar, não instalar, não alterar config do OpenCode.

## Contexto já verificado (não re-investigue)

- O Marlon quer um MCP que ligue o OpenCode ao Microsoft To Do dele; login feito por ele no
  navegador local; visual simples; "abrir, logar, funcionar".
- Conta Microsoft: **pessoal** (outlook/hotmail/live). Confirmado por ele em 29/11.
- Caminho escolhido: **app próprio no Entra** (nada de MCP de terceiro). O app registration é
  ação dele, uma vez, ~5 min.
- v1: **somente leitura** do To Do (listas + tarefas). Escrita fora de escopo.
- Google Agenda é outro projeto; não tratar aqui.
- Pasta do projeto: `C:\MarlonScripts\1-Mini-Projetos\Agendador por IA - Microsoft To Do`
  (dentro do repo `1-Mini-Projetos`; não criar repo próprio).
- OpenCode aceita MCP local; config global em `C:\Users\Marlon\.config\opencode\opencode.jsonc`
  e config por projeto em `opencode.json`. Exemplo real no workspace:
  `C:\MarlonScripts\Jessica Haguiwara\opencode.json` — leia só as chaves, nunca imprima valores.
- O padrão de UI local do workspace é `Terabox Auto-Backuper` (`app.py`, `INICIAR.bat`,
  `127.0.0.1:8765`) — referência de forma, não copiar código.
- Fontes-semente (confirme e cite): `https://learn.microsoft.com/en-us/graph/todo-concept-overview`,
  `https://learn.microsoft.com/en-us/graph/api/todotasklist-list-tasks?view=graph-rest-1.0`,
  `https://learn.microsoft.com/en-us/entra/identity-platform/scenario-desktop-app-configuration`,
  `https://opencode.ai/docs/mcp-servers/`, `https://py.sdk.modelcontextprotocol.io/v1/server/`.

## Objetivo (único)

Produzir `DOCS/PROPOSTA-MCP-TODO.md` na pasta do projeto, com a pesquisa e a recomendação.
**Nenhum código de implementação nesta tarefa.**

## O que a proposta deve conter

1. **API**: endpoints do Microsoft Graph To Do v1.0 (listar listas, listar tarefas, detalhe),
   campos úteis (`title`, `status`, `importance`, `dueDateTime`, `completedDateTime`,
   `checklistItems`), paginação, throttling, o que exige `Tasks.Read` × `Tasks.ReadWrite`.
   Citar a doc oficial com URL.
2. **Login**: Authorization Code + PKCE para public client, redirect em loopback, sem client
   secret; authority para conta pessoal; refresh token e expiração; o passo a passo **exato**
   de criar o app no Entra (portal, tipo de plataforma, redirect URI, "Allow public client
   flows", permissões delegadas, consentimento) em lista numerada que o Marlon consiga seguir
   sem adivinhar. Se conta pessoal exigir directory/tenant, diga como fica.
3. **MCP**: versão atual do protocolo e do SDK (Python/FastMCP ou TypeScript); transporte
   stdio; formato **exato** de configuração local no OpenCode (`type`, `command`,
   `environment`, `enabled`) na versão instalada; onde a config deve morar (global × projeto)
   e por quê; como testar o servidor por stdio sem o OpenCode (probe JSON-RPC).
4. **3 arquiteturas comparadas**:
   (A) um pacote Python com UI web + servidor MCP stdio lendo o token do disco;
   (B) UI web + serviço HTTP local guardando o token, e MCP fino chamando o serviço;
   (C) servidor MCP open-source existente + UI local só para o login.
   Tabela: peças móveis, corrida de refresh token, UX "abrir e logar", segurança do token,
   esforço, risco de manutenção.
5. **Recomendação única**, com o porquê e o que fica de fora.
6. **Segurança**: onde guardar o refresh token no Windows (DPAPI × ACL de arquivo), o que nunca
   vai para o repo, como provar que não vazou, rotação se vazar.
7. **Plano de implementação em 2 fases** (login+UI; MCP+wiring), cada uma com critério de
   aceite verificável.
8. **Riscos e unknowns**, incluindo o que você **não** conseguiu confirmar.
9. **Passos manuais do Marlon**, numerados, com tempo estimado.

## Limites

- NÃO criar código, script, `requirements.txt`, `package.json`, config do OpenCode, nem instalar nada.
- NÃO abrir o `opencode.json` da Jessica além de ler nomes de chaves; nunca imprimir valores.
- NÃO tocar em outros projetos do `1-Mini-Projetos`.
- NÃO fazer chamada autenticada ao Graph; a pesquisa é documental.
- Se o seu CLI não tiver acesso web, diga isso no topo da proposta e trabalhe com as fontes
  citadas; não invente endpoint nem fluxo.

## Entregável e retorno

- `C:\MarlonScripts\1-Mini-Projetos\Agendador por IA - Microsoft To Do\DOCS\PROPOSTA-MCP-TODO.md`
  (UTF-8, markdown).
- Commit apenas dessa pasta, identidade `EXECUTOR-P08 <p08@2gestor.local>`, `git add` por
  caminho explícito (nunca `-A`), sem push. Outros untracked do repo pai ficam intocados.
- Retorno de 8 campos: `RESULTADO / status / arquivos_alterados / comandos_executados /
  evidencia / nao_testado / riscos / proximo_passo`.
- Se algo do brief contradisser a realidade medida, **pare e reporte**; não adapte em silêncio.

## Critério de aceite

- Arquivo existe, com as 9 seções acima e pelo menos 6 URLs de fonte.
- Lista numerada de criação do app no Entra, suficiente para o Marlon executar sem adivinhar.
- Formato de config do OpenCode citado com a versão em que foi verificado.
- Nenhum arquivo de código criado; `git status` do repo pai mostra só a pasta nova.
