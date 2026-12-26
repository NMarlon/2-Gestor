# IF-20261226-003 — Ponte: chave do perfil default em hermes_home/.env (relato)

## RESULTADO
CONCLUIDO. `ler_chave_perfil` agora usa `<hermes_home>/.env` quando o perfil é `default` (os demais seguem `profiles/<perfil>/.env`), mesma fonte que `chave_mestra_gestores.py` lê como chave-mestra. Causa medida: o motor (ativo, pid 8752) tentou despachar a ordem de fumaça `IF-20261226-002` e voltou antes do aceite 4 vezes com `perfil default: API_SERVER_KEY ausente (.env nao encontrado em ...\profiles\default\.env)`; com a chave do `.env` da raiz, `GET /p/default/api/sessions?title=Gestor` responde 200 (lista vazia) e `/p/default/health` 200. Commit da correção `ec66e6d` (OPENCODE-WORKSPACE, trailer).

## status
CONCLUIDO — correção na fonte com testes; o despacho da 002 pelo motor é a prova viva seguinte.

## arquivos_alterados
- 2-Gestor `ec66e6d` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-003`): `scripts/ponte_api_perfil.py` (+5/-2, `ler_chave_perfil` default → `<hermes_home>/.env`, docstring), `scripts/testes/test_ponte_api_perfil.py` (+33, 3 testes novos).
- 2-Gestor `dc9df6a` (GESTOR-IF): brief da ordem; este relato.

## comandos_executados
`python scripts/testes/test_ponte_api_perfil.py` (17 testes, OK em 35,9 s); `git show --stat HEAD`; `oc-brief.ps1` (rodada única, `opencode/deepseek-v4.1-flash-free`, exit 0); sonda HTTP `GET /p/default/api/sessions?title=Gestor` e `/p/default/health` com a chave lida do `.env` (status apenas, nada impresso).

## evidencia
- `python scripts/testes/test_ponte_api_perfil.py` → `Ran 17 tests in 35.976s` / `OK` (antes 14; +3: default lê `<home>/.env`; perfil nomeado segue `profiles/<nome>/.env`; default sem `.env` → `Erro` citando o caminho).
- `git show ec66e6d`: `if perfil == "default": env_path = os.path.join(hermes_home, ".env")`; autor OPENCODE-WORKSPACE; trailer `Ordem: IF-20261226-003`.
- Sonda 12:49Z: `/p/default/api/sessions?title=Gestor&limit=10` → HTTP 200 `{"object":"list","data":[],"limit":10,"offset":0,"has_more":false}`; `/p/default/health` → 200.
- Motor (12:49:37Z): `resultado=recusado order_id=IF-20261226-002 motivo=falha antes do aceite: perfil default: API_SERVER_KEY ausente (...)` — 4 tentativas registradas em `flow.db.transicoes`.

## nao_testado
Despacho real da 002 pelo motor depois desta correção (próximo passo; ordem 003 aberta bloqueia até fechar); painel do site após o despacho.

## riscos
`IF-20261226-002` está `APROVADA` com `tentativas=4` no `flow.db` (o claim não tem teto; a próxima tentativa deve ser a que aceita); push pendente do 2-Gestor (falha_push).

## proximo_passo
Fechar a 003 e conferir o motor despachando a `IF-20261226-002` (evento `despacho`, `flow.db` PLANEJANDO, sessão `Gestor` do default, heartbeat, painel); depois fechar a 002.

## Onde está registrado
`2-Gestor/scripts/ponte_api_perfil.py`, `2-Gestor/scripts/testes/test_ponte_api_perfil.py`, `2-Gestor/briefs/2026-12-26-ponte-chave-perfil-default.md`, log `2-Gestor/logs/oc-ponte-default.log`.

Ordem: IF-20261226-003
