# IF-20261225-014 — Fase 6: intake de aprovação, consulta do MegaMan e runbook de cutover (relato)

## RESULTADO
Fase 6 pronta para cutover manual. `motor/intake.py`: lê aprovações JSON em `2-Gestor/aprovacoes` (id, palavras_literais, resumo_derivado, aprovado_por, quando, sessao, projeto, gate?), valida (literal obrigatório, projeto no registro), deduplica por id em `estado/aprovacoes-processadas.json` e registra ordem via `despachante.py registrar-ordem` com `decisao = "PALAVRAS DO NMARLON (literal): ..."`; CLI `--uma-vez`. `motor/consulta.py`: consulta do MegaMan — se há ordem aberta no ledger, enfileira em `estado/consultas.jsonl` (`resultado: enfileirada`); se a vaga está livre, resolve a sessão `Gestor` e envia run com prefixo `CONSULTA (nao e ordem; nao altere estado, nao commite; verifique e responda):`; `--listar`. `motor/ativar.ps1 -Check` valida e lista os passos do cutover sem ativar; `DOCS/MOTOR-CUTOVER.md` com pré-requisitos, aviso de validação sombra ≥15 min, passos (ativar, desligar cron 15 min e promoção do vigia, manter watchdog, tray), verificação, rollback e pendências conhecidas. 4 testes novos.

## status
CONCLUIDO — 29 testes OK; intake com dir default (vazio) devolve `{"processadas": [], "duplicadas": 0, "invalidas": []}`; `consulta --listar` vazio; `ativar.ps1 -Check` exit 0 sem ativar; nada instalado/rodando; sem push.

## arquivos_alterados
- 2.1: `85e6098` (OPENCODE-WORKSPACE, trailer) — `motor/intake.py`, `motor/consulta.py`, `motor/ativar.ps1`, `motor/testes/test_fase6_intake_consulta.py`, `DOCS/MOTOR-CUTOVER.md`, README/ESPEC; `9d1a884` (GESTOR-IF brief); relato (este commit).

## comandos_executados
`despachante.py despachar` (014, 2.1 base `3deb1a6`), `brief`, `oc-brief.ps1` (exit 0, pago), `unittest` (29), `python -m motor.intake --uma-vez --json`, `python -m motor.consulta --listar`, `python motor/ativar.ps1 -Check`, `despachante.py falha-push`.

## evidencia
- `Ran 29 tests in 1.856s / OK`.
- `intake`: `{"processadas": [], "duplicadas": 0, "invalidas": []}` (exit 0).
- `consulta --listar`: vazio (exit 0).
- `ativar.ps1 -Check`: lista 6 passos e `Modo Check: caminhos validos; nada foi ativado nem instalado (use -Aplicar no cutover).` exit 0.
- `DOCS/MOTOR-CUTOVER.md` criado (cabeçalho e bloco de validação sombra conferidos).

## nao_testado
Nada de cutover real: `ativar.ps1 -Aplicar`, `instalar_tarefas.ps1 -Aplicar`, `--loop --ativo`, tray, desligamento do cron/vigia, publicação do `estado.json` no painel do site. Intake não rodou com aprovação real (dir default vazio). Consulta não falou com o gateway (só teste com api fake).

## riscos
Antes de ativar: (1) push pendente dos dois repos; (2) validação sombra obrigatória de ≥15 min — o `--loop` sem `--ativo` precisa ser olhado para confirmar que a sincronização não pega ordem já fechada (risco de despacho de ordem velha); (3) calibrar o lastro (prefixos `2.1/`, runtime) antes de usá-lo como gatilho; (4) `instalar_tarefas.ps1` não foi executado além do `-Check`. Free tier esgotado; tudo rodou no pago com teto 120% ativo.

## proximo_passo
Cutover manual do NMarlon pelo `DOCS/MOTOR-CUTOVER.md` (push, sombra, ativar, desligar cron/vigia, tray) e depois as pendências nomeadas (lastro, painel, notificação Windows de "fila terminou"). Fases 1–6 entregues.

## Onde está registrado
`2.1/motor/{intake.py,consulta.py,ativar.ps1,testes/test_fase6_intake_consulta.py}`, `2.1/DOCS/MOTOR-CUTOVER.md`; `2-Gestor/briefs/2026-12-25-fase6-cutover.md`; log `2-Gestor/logs/oc-fase6-cutover.log`.

Ordem: IF-20261225-014
