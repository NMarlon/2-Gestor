# IF-20261228-003 — relato: ponte fila aprovada -> motor (promoção automática pelo daemon; vigia não empurra mais)

## RESULTADO
CONCLUIDO — implementada a ponte: novo `motor/ponte_fila.py` promove o 1º item promovível de `fila-pendente.json` ao registro do motor (`despachante.py registrar-ordem`) com `--decisao` = `aprovacao` do item (palavras do NMarlon anexadas), `--descricao "[fila:<id>] ..."` (idempotente pelo marcador) e `--ator megaman`; `motor/despachante.py::rodar_loop` chama `ponte_fila.promover()` a cada ~10 s (só `ativo=True`), então o próprio motor registra e despacha a próxima sozinho ao fechar a anterior. `vigia_despacho.py` não promove mais com o motor ativo (`--motor-flag` default `motor/estado/ativado.flag` → `skip: promocao-motor-ativo`). Docs: `motor/ESPEC.md` §23, `DOCS/FILA-PENDENTE.md`, `2-Gestor/DOCS/16-PONTE-FILA-APROVADA-MOTOR.md` (+ índice).

## status
CONCLUIDO — com uma nota honesta: prova viva positiva (item novo aprovado fluindo até despacho) não é possível agora porque não há item aprovado na fila (único promovível, `20.9247`, já registrado; 016/34/35/29 têm gate). O fluxo foi provado em teste com fila/ledger temporários; o despacho automático do motor após registro já é vivo (003 despachada em 5 s do registro às 03:46:46Z).

## arquivos_alterados
- `2.1 - Industries Flow` `6de6003` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261228-003`): `motor/ponte_fila.py` (novo, 337 linhas), `motor/despachante.py` (+19: import, `ponte_intervalo=10.0`, bloco com try/except após liveness), `motor/ESPEC.md` (§23, +8), `motor/testes/test_fase10_ponte_fila.py` (novo, 222), `DOCS/FILA-PENDENTE.md` (36).
- `2-Gestor` `91cf95f` (OPENCODE-WORKSPACE): `scripts/vigia_despacho.py` (+16: `--motor-flag`, skip), `scripts/testes/test_vigia_despacho.py` (+25), `DOCS/16-PONTE-FILA-APROVADA-MOTOR.md` (novo, 41), `DOCS/00-INDICE.md` (+1).
- `2-Gestor` `fdf345c` (GESTOR-IF): brief (seq 791).

## comandos_executados
- OpenCode (1 rodada, `oc-brief -Dir "2.1"`, exit 0, free, `logs/oc-ponte-fila-motor.log`): edits + commits acima.
- Gestor: `python -m unittest motor.testes.test_fase10_ponte_fila -v`; suíte do motor 13 módulos; `python -m unittest scripts.testes.test_vigia_despacho scripts.testes.test_cron_disparar`; `python -m motor.ponte_fila --dry-run --json`.

## evidencia
- `test_fase10_ponte_fila`: `Ran 6 tests in 1.472s OK` — `test_promove_primeiro_e_grava_decisao_literal`, `test_idempotente_nao_duplica`, `test_gate_e_com_order_id_nao_promovem`, `test_pendente_sem_despacho_bloqueia`, `test_fila_vazia_none`, `test_dry_run_nao_registra`.
- Suíte do motor (13 módulos): `Ran 69 tests in 11.543s OK`. 2-Gestor: `Ran 24 tests in 54.677s OK`.
- `python -m motor.ponte_fila --dry-run --json` (estado real, só leitura): `{"promovido": null, "motivo": "nada promovivel: ja registrados no ledger (correcao-sessao-unica-cron)"}`.
- Commits: `6de6003` (2.1), `91cf95f` (2-Gestor), ambos `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>` com trailer; diff 2.1: `5 files changed, 607 insertions(+), 15 deletions(-)`.
- `git show HEAD -- scripts/vigia_despacho.py`: `if Path(args.motor_flag).exists(): ... "skip: promocao-motor-ativo"`.

## nao_testado
- Prova viva positiva em produção com item aprovado novo (não há item aprovado disponível agora; coberto por teste com fila+ledger temporários e pelo despacho automático já vivo).
- Daemon carregando `6de6003` (restart pós-fechamento, no adendo).
- `vigia_despacho` em execução agendada real com o flag (teste unitário cobre; próxima execução 5 min confere).

## riscos
- `ativado.flag` significa "motor ativado" (cutover), não "motor vivo": com o motor ativo mas daemon parado (watchdog deve subir), a promoção fica só pelo motor; é o desenho pedido (vigia não empurra).
- O contrato é o arquivo `2.1 - Industries Flow/fila-pendente.json`: quem aprova (MegaMan/gestor) precisa acrescentar o item lá (`gate` vazio, `aprovacao` literal, `descricao`) — documentado em `DOCS/16-PONTE-FILA-APROVADA-MOTOR.md` e `DOCS/FILA-PENDENTE.md`.
- A ponte chama `registrar-ordem` por subprocesso a cada item promovível; se `despachante.py` falhar, o loop loga `ponte erro` e tenta de novo em 10 s (não derruba o daemon).

## proximo_passo
- Restart do daemon (pós-fechamento) para carregar `6de6003`; conferir `loop iniciado pid=<novo>` e ausência de `ponte erro` no log.
- Próxima aprovação do NMarlon: MegaMan acrescenta o item em `fila-pendente.json` (com as palavras literais) → motor registra em ≤10 s e despacha quando a lane estiver livre — prova viva.

## Delegacao
- OpenCode (1 rodada, free, exit 0): `6de6003` (2.1) e `91cf95f` (2-Gestor).
- Gestor: brief (seq 791, fdf345c), testes de verificação, dry-run real, relato/falha_push/fechamento e restart pós-fechamento.

## Perguntas do OpenCode
nenhuma

## Onde está registrado
`2.1`: `motor/ponte_fila.py`, `motor/despachante.py`, `motor/ESPEC.md` §23, `motor/testes/test_fase10_ponte_fila.py`, `DOCS/FILA-PENDENTE.md`, commit `6de6003`; `2-Gestor`: `scripts/vigia_despacho.py`, `scripts/testes/test_vigia_despacho.py`, `DOCS/16-PONTE-FILA-APROVADA-MOTOR.md`, `DOCS/00-INDICE.md`, commit `91cf95f`, `briefs/2026-12-28-ponte-fila-aprovada-motor.md`, `logs/oc-ponte-fila-motor.log`; `2.3 - Fiscal`: ledger seq 789 (ordem), 790 (despacho), 791 (brief), este relato.

Ordem: IF-20261228-003
