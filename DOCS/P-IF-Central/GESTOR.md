# P-IF · Central do Industries Flow

**Estado:** 2026-12-23 · Ordem IF-20261223-007 entregue pelo OpenCode (fases 1–3 do plano de aperfeiçoamento: regras de 1 página, prova de uso no fiscal, handover no vigia); suíte do Fiscal verde (48 testes, OK), aguardando veredito do Fiscal.

## Ordem IF-20261223-007 (2026-12-23)

- Pedido (DEV via MegaMan, aprovado 11:50): fases 1–3 do plano de aperfeiçoamento do Industries Flow.
- Fase 1: regras de 1 página com core loop primeiro, prompt translator com glossário, prova de uso no relato, handover ao travar 2x, branch de experimento, mostrar no brief.
- Fase 2: fiscal exige prova de uso (conteúdo, não só o campo) no relato de ordens de produto; ausência = leve enfileirado, nunca pausa; exceção vale.
- Fase 3: vigia sem IA (`vigia_sessao.py`) detecta a mesma falha 2x numa ordem em execução, dispara handover com nota de 1 página, teto 2 por ordem, depois escala ao MegaMan; sem loop.
- Fora do escopo: paralelismo de ordens (não aprovado), site Tech Finder, credenciais/gateway, SOUL/AGENTS de perfil.
- Plano: `briefs/2026-12-23-if-20261223-007-aperfeicoamento-industries-flow.md`.
- Plano do DEV (`plano-aperfeicoamento-industries-flow-2026-12-23.md`) não existe nesta máquina; base é o conteúdo essencial da ordem.

## Execução IF-20261223-007 (2026-12-23)

- **Fase 1 (regras de 1 página)** — `2.1 - Industries Flow`: `REGRAS.md` 18–23 (core loop primeiro, prompt translator com glossário, prova de uso no relato, handover ao travar 2x, branch de experimento, mostrar no brief); `RESUMO-1-PAGINA.md` com seção curta apontando para elas e linha "Atualizado" com a ordem. Commit `8e957aa`.
- **Fase 2 (prova de uso no F5)** — `2.3 - Fiscal/scripts/fiscal.py`: ordem de produto = despacho com `repos` + commit de código (só `.md/.txt/.rst` não é produto); a `evidencia` do relato precisa de prova verificável (URL, caminho existente, `$ comando`, `exit N`, `Ran N tests`, `N tests`, test+resultado, PASS/PASSED). Ausência = F5 leve, `pausa=false`, nunca pausa; exceção/precedente de F5 continua suprimindo. Docs em `DOCS/FASE-0.md` e `DOCS/CHECAGENS-F1-F14.md`.
- **Fase 3 (handover no vigia)** — `2.3 - Fiscal/scripts/vigia_sessao.py`, sem IA: lê o JSONL (não escreve nele) e `estado/vigia-sessao.json`; mesma falha 2x em ordem em execução → nota `handover-<order>-<n>.md` + comando configurável; teto 2 por ordem, depois `escalamento-<order>.md` ao MegaMan; ocorrências consumidas evitam loop. Doc em `DOCS/VIGIA-SESSAO.md`.
- **Prova:** `python scripts/test_fiscal.py` → **48 testes, OK** (450,9 s), incluindo os 6 novos: 3 de F5 (evidência válida sem achado; `evidencia: ok` → F5 leve sem pausa; exceção F5 suprime) e 3 do vigia (handover com executor falso exit 2; teto/escalonamento exit 2; sem loop exit 0).
- Commit do Fiscal: `a446013` (repo sem remoto). Este caderno: commit e push em `2-Gestor`.
- Execução (2026-12-23, OpenCode): Fase 1 em `2.1 - Industries Flow` (`REGRAS.md` 18–23 + seção no `RESUMO-1-PAGINA.md`); Fase 2 no `fiscal.py` (F5 com prova de uso) e Fase 3 em `scripts/vigia_sessao.py` + `DOCS/VIGIA-SESSAO.md`, no `2.3 - Fiscal`; 6 testes novos, suíte completa 48 testes OK.
