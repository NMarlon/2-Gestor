# Brief — P-08 · T-P08-003c · F4 fix + tutorial no app + Client ID/ReadWrite

**Projeto:** Agendador por IA (P-08)
**Executor:** OpenCode
**Data:** 2026-11-29
**Natureza:** correção da F4 + tutorial no app + configuração do Client ID e do escopo de escrita.
**Não implementar as tools de escrita nesta tarefa** (fica para a T-P08-004).

## Contexto já verificado (não re-investigue)

- O OpenCode voltou ao plano Go: config global `~/.config/opencode/opencode.jsonc` com
  `model = opencode-go/deepseek-v4.1-flash`; probe respondeu OK. **Não altere esse config.**
- F4: 23/25 testes. Falha única: `mcp_server.py:31` usa `core.LOGIN_MESSAGE`, que não existe
  em `todo_core.py`. `requirements.txt` não tem `mcp==2.3.0` (o venv já tem o pacote).
- Client ID correto: `780ad287-54c0-483b-884b-6855eee704a8`, app `Agendador To Do (local)`
  no **Diretório Padrão** da conta pessoal. O app registration ainda precisa da permissão
  delegada `Tasks.ReadWrite` (o Marlon está adicionando agora).
- A UI de setup já existe; o objetivo é o app pedir `Tasks.ReadWrite` e mostrar o tutorial.

## O que fazer

1. **Corrigir a F4**:
   - Definir `LOGIN_MESSAGE` em `todo_core.py` (fonte única), texto acionável
     `"Abra INICIAR.bat e faça login no Agendador To Do."`; manter
     `mcp_server.LOGIN_MESSAGE` apontando para ele (o teste importa esse nome).
   - Adicionar `mcp==2.3.0` ao `requirements.txt` e atualizar o comentário (F4 usa MCP).
2. **`config.json`**:
   - `client_id` = `780ad287-54c0-483b-884b-6855eee704a8`
   - `scopes` = `Tasks.ReadWrite offline_access openid profile`
   - manter `port` 8791, `authority` `consumers`.
3. **Tutorial no app** (setup/login e também acessível depois do login):
   - Bloco “Como conectar (uma vez)” com os passos numerados:
     1. `https://entra.microsoft.com` com a **conta pessoal**, no **Diretório Padrão**.
     2. **Registros de aplicativo → Novo registro**.
     3. Nome `Agendador To Do (local)`; **Somente contas pessoais da Microsoft**.
     4. Redirect: **Aplicativos móveis e de desktop** → `http://localhost:8791/callback`.
     5. **Registrar**; copiar **ID do aplicativo (cliente)**.
     6. **Autenticação → Permitir fluxos de cliente público: Sim** → Salvar.
     7. **Permissões de API → Microsoft Graph → Delegadas**: `Tasks.ReadWrite`,
        `offline_access`, `openid`, `profile`.
     8. Colar o Client ID na tela de setup.
   - Deixar claro que **este app já está configurado** com o Client ID; o tutorial serve para
     recriar em outra máquina ou conferir as permissões.
   - Um link “Como conectar” na tela de status, abrindo a mesma página/âncora.
4. **Verificar**:
   - `.venv/Scripts/python.exe -m unittest discover -s tests -v` → **25/25 OK**.
   - `INICIAR.bat` com `--no-browser` → `/health` 200 com `client_id_configured: true`
     e `/` 200 mostrando o tutorial e o botão de login.
   - `opencode mcp list` na pasta → `todo` (colar a saída).
   - Probe stdio cru → 3 tools; sem token → mensagem de login.
5. **Commit** só da pasta do projeto, identidade `EXECUTOR-P08 <p08@2gestor.local>`,
   `git add` explícito, sem push. Relatório de 8 campos + `DOCS/RELATORIO-F4.md`.

## Limites

- **Sem login real** (o Marlon fará; o app registration pode ainda não ter a permissão).
- **Sem tools de escrita/delete** nesta tarefa.
- Não tocar no config global do OpenCode; não instalar MCP de terceiro; não usar Graph real.
- Não quebrar os 8 testes da F3.
- Se algo do brief contradisser a realidade medida, pare e reporte.

## Aceite

- 25/25 testes; `/health` com `client_id_configured: true`; tutorial visível no app;
  `opencode mcp list` mostra `todo`; probe lista 3 tools; nenhum segredo no repo; commit.
