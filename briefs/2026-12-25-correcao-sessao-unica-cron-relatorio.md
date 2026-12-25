# IF-20261225-005 — Correção E-081: cron dispara pela sessão persistente Gestor (relato)

## RESULTADO

CONCLUÍDO — o `cron-disparar.py` deixou de abrir sessão nova por ordem (`hermes -p <perfil> -z`) e passou a disparar por `ponte_api_perfil.py despachar` (sessão persistente `Gestor` por perfil; `POST /p/<perfil>/v1/runs` com `session_id` e `Idempotency-Key: <order_id>`). Chamada síncrona com `--timeout-disparo` (default 180 s); exit 0 → `disparo` (claim recebe `pid`, `run_id`, `session_id`; JSONL ganha `run_id`/`session_id`); exit 2 → `skip: ponte: ...` e claim removido; exit 1/timeout → erro do cron (exit 1) e claim removido; `--ponte` novo; `--aguardar` e a função `disparar()` antigos removidos. Travas intactas: domingo nunca, 24h seg–sáb, sem teto, `em_execucao`, pausa/rio, gate, claim atômico por `order_id` e TTL; `texto_da_ordem` e mapa `PERFIS` inalterados. Testes: 12 OK (8 antigos + 4 novos: ponte/sessão persistente, skip, erro, tick duplo) e `test_vigia_despacho.py` 8 OK. Docs atualizados nos dois repos.

## status

CONCLUÍDO — código, testes e docs; chamada real à ponte contra o gateway não foi feita (fora do escopo; provado com fake ponte em tmp).

## arquivos_alterados

- `2-Gestor` — `96557b6` (OPENCODE-WORKSPACE): `scripts/cron-disparar.py`, `scripts/testes/test_cron_disparar.py`, `scripts/vigia_despacho.py` (só docstring), `DOCS/03-ERROS-E-APRENDIZADOS.md` (E-081); `62da0c2` (GESTOR-IF): brief; este relato.
- `2.1 - Industries Flow` — `8631854` (OPENCODE-WORKSPACE): `DOCS/CRON-DISPARO.md`, `DOCS/PONTE-API-PERFIL.md`.

## comandos_executados

- `despachante.py despachar --order IF-20261225-005 --repo "C:\MarlonScripts\2-Gestor" --repo "C:\MarlonScripts\2.1 - Industries Flow" --gestor GESTOR-IF --ator megaman` (seq 472); `despachante.py brief` (seq 473); `despachante.py relato`; `despachante.py fechar`; `fiscal.py pre-averiguar --order IF-20261225-005`.
- `oc-brief.ps1 -Dir C:/MarlonScripts/2-Gestor -Brief C:/MarlonScripts/2-Gestor/briefs/2026-12-25-correcao-sessao-unica-cron.md -LogPath C:/MarlonScripts/2-Gestor/logs/oc-sessao-unica-cron.log -Check` e `-Detach` (modelo `opencode/deepseek-v4.1-flash-free`, exit 0).
- `python scripts/testes/test_cron_disparar.py`; `python scripts/testes/test_vigia_despacho.py`; `python -m py_compile scripts/cron-disparar.py`; `python scripts/cron-disparar.py --help`; greps de `"-z"`, `"-p"` e `hermes`; dry-runs `--simular-agora 2026-12-27T10:00`, fixture `2026-12-28T02:00` e status real.

## evidencia

- `python scripts/testes/test_cron_disparar.py` → `Ran 12 tests in 18.201s` **OK** (reexecutado pelo gestor; lista inclui `test_disparo_usa_ponte_e_sessao_persistente`, `test_ponte_skip_vira_skip_e_remove_claim`, `test_ponte_erro_sai_1_e_remove_claim`, `test_disparo_duplo_ponte_uma_vez`). `python scripts/testes/test_vigia_despacho.py` → `Ran 8 tests in 24.409s` **OK**.
- Teste do fake ponte: argv capturado = `despachar --order <id> --perfil default --projeto IF --mensagem <texto da ordem> --json`, sem `-z`; claim com `run_id=run_teste_1`, `session_id=ses_teste_1`; JSONL com eles; 2 ticks → 1 chamada à ponte e 1 `disparo`; skip/erro removem o claim.
- Travas: `--dry-run --simular-agora 2026-12-27T10:00` → `skip: domingo`; fixture de ordem pendente em `2026-12-28T02:00` → `dry-run: dispararia IF-20261225-901 projeto=IF perfil=default`; status real com esta ordem → `skip: ordem-em-andamento IF-20261225-005`.
- `--help`: `--ponte` default `C:\MarlonScripts\2-Gestor\scripts\ponte_api_perfil.py`; `--timeout-disparo` default 180; `--aguardar` ausente. `grep '"-z"'` e `grep '"-p"'` em `scripts/cron-disparar.py`: vazios; `grep hermes`: só `hermes_home()` (paths do cron), sem invocação.
- `py_compile` OK. Commits `96557b6` (2-Gestor) e `8631854` (2.1) com trailer `Ordem: IF-20261225-005` (conferido em `git log`).

## nao_testado

- Chamada real da ponte contra o gateway `127.0.0.1:8642` (`POST /p/<perfil>/v1/runs` na sessão `Gestor` real): nenhum `despachar` real foi executado nesta ordem (não abrir sessão nem disparar ordem); prova com fake ponte em tmp e `--comando-disparo "cmd /c echo"`.
- O próximo tick real do cron no caminho novo (prova viva fica no adendo do veredito).

## riscos

- O disparo agora depende do gateway de pé (`127.0.0.1:8642`, prefixo `/p/<perfil>/`): gateway fora → ponte exit 1 → cron exit 1 (sem disparo). Ponte exit 2 (ex.: `ordem-ja-registrada` num retry, ou `ordem-em-andamento` pelo `ponte-registro.jsonl`) → `skip: ponte: ...` e o tick seguinte tenta de novo.
- `run_id`/`session_id` só aparecem no claim/JSONL quando a ponte devolve o JSON (no caminho real devolve; no `cmd /c echo` não).
- Mapa `PERFIS` continua sem `P-18` (fora do escopo desta ordem).

## proximo_passo

- No adendo: veredito fiscal e a primeira prova viva do cron no caminho novo (tick de 15 min com o gateway de pé deve registrar `disparo` com `run_id`/`session_id` e usar a sessão `Gestor` do perfil); se algum projeto precisar, P-18 no mapa entra em ordem própria.

## Delegacao

- OpenCode (`OPENCODE-WORKSPACE`, `ses_d5214e80cffe6oBDTOBTYRYwLW`, `opencode/deepseek-v4.1-flash-free`, exit 0): edição de código, testes e docs pelo brief. GESTOR-IF: despacho, brief, verificação independente (suítes reexecutadas, dry-runs, greps, leitura dos diffs), commit do brief/relato, push, fechamento.

## Perguntas do OpenCode

nenhuma.

## Onde está registrado

- `2.3 - Fiscal/log/industries-flow.jsonl` (seq 466 ordem, 472 despacho, 473 brief, relato/fechamento/veredito adiante) e `2.3 - Fiscal/relatorios/`; `2-Gestor/briefs/2026-12-25-correcao-sessao-unica-cron.md` (brief), `...-relatorio.md` (este), `...-veredito-fiscal.md` (adendo); E-081 em `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`; `2.1 - Industries Flow/DOCS/CRON-DISPARO.md` e `DOCS/PONTE-API-PERFIL.md`.

Ordem: IF-20261225-005
