# P-08 · Agendador por IA — Microsoft To Do

**Estado:** 2026-11-29 · F1 (pesquisa) despachada ao OpenCode; nada implementado.
**Perfil:** esta sessão atua como gestor do P-08 (definição do Marlon em 29/11); não há perfil Hermes dedicado.
**Repositório:** `C:\MarlonScripts\1-Mini-Projetos\Agendador por IA - Microsoft To Do` (pasta dentro do repo `1-Mini-Projetos`; sem repo próprio).
**Plano:** `DOCS/08-GERENTE/PLANO-AGENDADOR-IA-2026-11-29.md`.
**Escritor:** OpenCode, um por vez.

## Objetivo

MCP que liga o OpenCode ao Microsoft To Do do Marlon, com login feito por ele no navegador
local e UI simples. v1 somente leitura. Google Agenda é projeto separado, em pasta irmã.

## Decisões (29/11)

- Conta Microsoft **pessoal** (outlook/hotmail/live) — resposta do Marlon.
- **App próprio no Entra** (Client ID), sem MCP de terceiro — resposta do Marlon.
- v1 **somente leitura** (`Tasks.Read`, `User.Read`, `offline_access`).
- Pasta só do To Do; Google em pasta irmã, outro gestor.
- Pesquisa primeiro; implementação só depois da proposta aprovada.

## Sessões

### 2026-11-29 — abertura e F1

- Plano registrado e aprovado em chat (15:55).
- T-P08-001 aberta; brief `briefs/2026-11-29-p08-t001-pesquisa-mcp-todo.md`; despacho ao
  OpenCode às 15:55, exit 0.
- Entrega: `DOCS/PROPOSTA-MCP-TODO.md` — 614 linhas, 30 fontes (40 URLs únicas), commit
  `3d7031d` (EXECUTOR-P08). Nenhum código criado.
- **Medição independente (29/11 16:00):** arquivo **34.069 B / 614 linhas**; `git show --stat`
  mostra só a proposta; OpenCode **v2.4.2** e PyPI `mcp` **2.3.0** conferem com a proposta;
  config global usa `mcp.servers` (`repowise`, `browse`). **T-P08-001 aceita.**
- **Divergência do brief (erro meu):** eu pedi o campo `enabled`; no 2.4.2 o formato vigente é
  `mcp.servers` + `disabled` — o bloco plano com `enabled` está deprecated. O executor parou e
  documentou em vez de adaptar em silêncio; correto. Vale a seção 3.3 da proposta.
- **Correção de aceite:** a proposta sugere a porta **8765**, que é a do Terabox Auto-Backuper.
  F3 usa **8791** (ou a primeira livre) e registra `http://localhost:8791/callback`; a porta é
  ignorada no matching de loopback (RFC 8252), então não é bloqueio.
- **Recomendação aceita:** arquitetura **(A)** — pacote Python único (`app.py` + `mcp_server.py`
  + `todo_core.py`), token DPAPI em `%LOCALAPPDATA%\AgendadorToDo`, lock de arquivo,
  `Tasks.Read` delegado, `consumers` como authority.

## Aberto

- **F2 (Marlon):** aprovar a arquitetura (A) e criar o app no Entra (~10 min, §2.4), devolvendo
  o **Application (client) ID**. Sem ele, F3 não começa.
- F3 (login + UI), F4 (MCP + wiring), F5 (medição) — só depois do Client ID.

## Escalonamento

(nada)
