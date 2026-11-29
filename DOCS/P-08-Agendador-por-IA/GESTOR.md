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
- T-P08-001 aberta; brief `briefs/2026-11-29-p08-t001-pesquisa-mcp-todo.md`; despacho ao OpenCode.
- Entregável: `DOCS/PROPOSTA-MCP-TODO.md` no projeto, sem código.

## Aberto

- Retorno da F1: proposta com arquitetura recomendada, passos do Entra e formato MCP do OpenCode.
- Depois: F2 (decisão do Marlon) → F3 (login + UI) → F4 (MCP + wiring) → F5 (medição).

## Escalonamento

(nada)
