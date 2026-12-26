# IF-20261226-003 — Ponte chave do perfil default: veredito do Fiscal (adendo)

- **order_id:** IF-20261226-003 · **Projeto:** IF · **Fechamento:** seq 593, `2026-12-26T12:53:18Z` (09:53 BRT)
- **Relato:** seq 591, `2026-12-26T12:53:17Z` — `CONCLUIDO`; commit `ec66e6d` (OPENCODE-WORKSPACE, trailer).
- **Veredito do Fiscal:** seq 595, `2026-12-26T12:53:19Z`, `gravidade=sem_achado`, `pausa=false`, `achados=[]`; relatório `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-26T125319Z-IF-20261226-003.md`.
- **falha_push:** seq 592 (`2-Gestor`) — guarda de sessão unattended; pendente do NMarlon.
- **fila_livre:** seq 596, `2026-12-26T12:53:28Z`.
- **Teste reexecutado pelo gestor antes de fechar:** `python scripts/testes/test_ponte_api_perfil.py` → `Ran 17 tests in 35.976s` / `OK`.

## Efeito

`ler_chave_perfil(hermes_home, "default")` passou a ler `hermes_home/.env` (mesma fonte da chave-mestra em `chave_mestra_gestores.py`); os demais perfis seguem `profiles/<perfil>/.env`. O motor ainda rodava o processo antigo (pid 8752, iniciado 12:40Z) com o módulo em cache; a próxima ordem (`IF-20261226-004`, reconciliação) e o reinício do motor após fechá-la destravam o despacho da 002.

Ordem: IF-20261226-003
