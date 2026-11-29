# Brief — P-08 · T-P08-002 · F3: login, UI e persistência do token

**Projeto:** Agendador por IA (P-08)
**Executor:** OpenCode
**Data:** 2026-11-29
**Natureza:** implementação da fase 1. **O MCP ainda NÃO entra (F4).**

## Contexto já verificado (não re-investigue)

- Proposta aprovada: `DOCS/PROPOSTA-MCP-TODO.md` (commit `3d7031d`). Arquitetura **(A)**: pacote
  Python único; `app.py` + `todo_core.py`; UI em `127.0.0.1`; token DPAPI; `Tasks.Read`;
  authority `consumers`; **sem client secret**.
- Conta Microsoft **pessoal**. O app registration é do Marlon e o **Client ID ainda não existe**;
  a UI precisa funcionar sem ele (tela de setup).
- OpenCode 2.4.2 usa `mcp.servers` + `disabled` — isso é F4; **não configurar MCP agora**.
- Porta 8765 é a do Terabox Auto-Backuper. Usar **8791**; se ocupada, 8792. Path `/callback`.
- Python local 3.11.9. Instalação de `.venv` e dependências **autorizada pelo Marlon** (29/11 16:05).
- **Requisito novo do Marlon:** manter a conexão viva o máximo possível; não quer logar sempre.
- **Fato medido** (`https://learn.microsoft.com/en-us/entra/identity-platform/refresh-tokens`):
  refresh token padrão de **90 dias** para app nativo; **se substitui por um novo a cada uso**.
  Renovando ao menos 1× a cada 90 dias, a sessão se mantém, sujeita a revogação do serviço.

## Objetivo único

Entregar o app local de login e a persistência do token, com o **Client ID configurável pela
UI**. **Sem MCP nesta tarefa.**

## Entregáveis

1. `.venv` (Python 3.11) + `requirements.txt` com versões pinadas. Use `msal` **ou** OAuth raw
   com `requests`/`httpx`; DPAPI via `pywin32` **ou** `ctypes`; UI com Flask **ou** stdlib.
2. `config.json` (não secreto): `client_id` vazio, `port` 8791, `scopes`
   (`Tasks.Read offline_access openid profile`), `authority` (`consumers`).
3. `todo_core.py`:
   - PKCE (`code_verifier`/`code_challenge` S256) e `state` aleatório;
   - authorization code flow em `https://login.microsoftonline.com/consumers/oauth2/v2.0/authorize`
     e token em `.../token`, **sem secret**;
   - store DPAPI (`CryptProtectData`, escopo usuário) em
     `%LOCALAPPDATA%\AgendadorToDo\token.bin`; ACL via `icacls`; escrita atômica; lock
     (`msvcrt.locking` ou lockfile `O_EXCL` + re-leitura);
   - `get_access_token()`: renova **5 min antes** de expirar; grava o novo refresh token e apaga
     o antigo; `invalid_grant` → limpa o token e levanta erro acionável ("entre de novo");
   - status: e-mail da conta, `last_refresh`, `refresh_expires_at` (calculado +90 dias,
     informativo).
4. `app.py`, UI em `127.0.0.1:8791`:
   - primeira execução sem Client ID → tela "Cole o Application (client) ID", com validação de
     GUID e o redirect exato a registrar: `http://localhost:8791/callback`;
   - botão **Entrar com Microsoft** → abre o navegador; callback em `/callback`; erro claro;
   - logado: e-mail, listas do To Do com contagem de tarefas, "renovação automática: ativa/inativa",
     botão **Sair** (apaga o token);
   - `GET /health` → 200 JSON.
5. `keepalive.py`:
   - `--check`: não renova; exit 0 se logado, 2 se sem token, 1 em erro;
   - `--refresh`: força renovação; exit 0/2/1 com motivo;
   - grava `status.json` em `%LOCALAPPDATA%\AgendadorToDo` com `last_refresh`, `account`, `ok`.
6. `INICIAR.bat` (sobe o app e abre o navegador) e `PARAR.bat`.
7. `instalar-tarefa.ps1` + `remover-tarefa.ps1`: tarefa semanal `AgendadorToDo-KeepAlive`,
   usuário atual, `-LogonType Interactive`, `StartWhenAvailable`, executando
   `keepalive.py --refresh`. Prove com `-WhatIf` e com uma tarefa de teste
   `AgendadorToDo-KeepAlive-TESTE` (criar, `Get-ScheduledTaskInfo`, rodar, remover). **Sem admin.**
8. `.gitignore`: `.venv/`, `data/`, `*.bin`, `token*`, `.env`, `__pycache__/`, `config.local.json`,
   `status.json`.
9. `DOCS/RELATORIO-F3.md` com o que foi feito, comandos e o que não foi testado.

## Regras de persistência (pedido do Marlon)

- Renovação **proativa**, nunca só no 401.
- Cada refresh grava o novo refresh token imediatamente; o antigo é apagado.
- A tarefa semanal existe para o token não ficar 90 dias sem uso; sem token, ela sai 2 com
  mensagem clara.
- Limite honesto: >90 dias sem renovação (máquina desligada e tarefa sem rodar) = login de novo.
- **Nunca** guardar token em `.env`, `config.json`, variável de ambiente ou log.

## Limites

- Não criar `mcp_server.py` nem tocar `opencode.json` — é F4.
- Não fazer login real sem Client ID; sem ele, a UI mostra o setup e o relatório diz
  "login não testado".
- Não instalar a tarefa real sem token; instalar a de teste e removê-la.
- Não tocar em outros projetos; sem push; commit só da pasta do projeto, identidade
  `EXECUTOR-P08 <p08@2gestor.local>`, `git add` explícito (nunca `-A`).
- Se a porta 8791 estiver ocupada, usar 8792 e registrar; se o Entra rejeitar a porta no login
  real, reportar (a porta é ignorada no matching de loopback, mas não teste isso sem Client ID).
- Se algo do brief contradisser a realidade medida, **pare e reporte**.

## Critério de aceite (F3)

1. `INICIAR.bat` sobe `127.0.0.1:8791`; `GET /health` 200; sem Client ID, a tela de setup aparece.
2. Round-trip DPAPI provado: gravar, ler, conferir; o arquivo **não** contém `refresh_token` em texto.
3. Refresh com token expirado simulado renova e **substitui** o token (fake endpoint local ou
   mock; não usar a conta real).
4. `keepalive.py --check` sem token → exit 2 e mensagem clara; com token → exit 0.
5. Tarefa de teste instalada, `Get-ScheduledTaskInfo` coerente (`LastTaskResult` 0/2) e removida;
   scripts de instalar/remover existem.
6. `git status` do repo pai: só a pasta do projeto; nenhum token/segredo.
7. Relatório de 8 campos + `DOCS/RELATORIO-F3.md`; login real explicitamente "não testado —
   falta Client ID".

## Retorno

8 campos: `RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo`. Mais o relatório em `DOCS/RELATORIO-F3.md`.
