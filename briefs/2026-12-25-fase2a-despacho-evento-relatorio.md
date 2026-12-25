# IF-20261225-009 — Fase 2A: núcleo do despacho por evento (relato)

## RESULTADO
Núcleo do despacho por evento entregue em `2.1/motor/`: `projetos.json` (IF → perfil `default`, gestor GESTOR-IF, 3 repos), `config.py`, `ledger.py` (leitura de `ordem/despacho/fechamento/veredito/retomada`, pausa, ordem aberta), `envelope.py` (≤2048 bytes, bloco `PALAVRAS DO NMARLON (literal)` sempre, validar_envelope), `ponte.py` (reusa `ponte_api_perfil.py`: `resolver_sessao`, `enviar_run`, `obter_status`, chave por perfil sem imprimir), `estado.py` (+`transitar`, `gravar_run`, `liberar_lane`, `listar_ordens`), `despachante.py` (`--uma-vez [--simular]`: sincroniza ledger→DB, guardas domingo/ordem aberta/pausa/teto, claim, envelope, POST run, PLANEJANDO, run gravado, registro via `despachante.py despachar`), 6 testes novos com API fake (sem rede) e 3–5 linhas em README/ESPEC. `python -m unittest discover -s motor/testes -p "test_*.py" -v` → 10 testes OK. `--simular` respondeu `nada` com motivo `ordem em execucao: IF-20261225-009` (a própria ordem ainda aberta), sem API nem escrita.

## status
CONCLUIDO — 10 testes OK (4 da Fase 1 + 6 novos); simulação sem efeito; loop/wake/tray/tarefas ficam para a 2B (não ativado).

## arquivos_alterados
- 2.1: `0b39772` (OPENCODE-WORKSPACE, trailer) — `motor/{config.py,ledger.py,envelope.py,ponte.py,despachante.py,projetos.json,estado.py,README.md,ESPEC.md}`, `motor/testes/test_fase2_despacho.py`; `e9b696b` (GESTOR-IF brief); relato (este commit).

## comandos_executados
`despachante.py despachar` (009, repo 2.1 base `0799441`), `brief`, `oc-brief.ps1` (exit 0; free → `opencode-go/deepseek-v4.1-flash`), `python -m unittest discover -s motor/testes -p "test_*.py" -v`, `python -m motor.despachante --uma-vez --simular`, `despachante.py falha-push`, `fiscal.py pre-averiguar --order IF-20261225-009`.

## evidencia
- `Ran 10 tests in 0.823s / OK`.
- `{"resultado": "nada", "order_id": null, "run_id": null, "session_id": null, "motivo": "ordem em execucao: IF-20261225-009", "simulado": true}`.
- Commit `0b39772 OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>` com 10 arquivos, 1150 inserções.

## nao_testado
Nenhuma chamada real ao gateway nesta fase (por desenho). A costura real `despachante.py despachar` (subprocesso) não foi exercitada nos testes (o `registrar` é injetado); será provada na 2B. `--simular` só rodou com a fila vazia (a ordem atual aberta). Loop, wake, pythonw, tray, Task Scheduler e watchdog: Fase 2B.

## riscos
O envelope usa `decisao_em` do ledger como bloco literal (não há campo dedicado `palavras` ainda); em ordens cujo `decisao_em` seja só referência, o bloco sai com a referência. A integração real (ponte + despacho + confirmação) só será medida na 2B/ativação. Free tier esgotou; rodou no pago com teto 120% (22%, projeção 60, sem gatilho). Push pendente (2.1 e 2-Gestor).

## proximo_passo
Fase 2B (loop `--loop`, wake HTTP, pythonw, tray, Task Scheduler, watchdog; ativação e prova viva) como próxima ordem; depois Fase 3.

## Onde está registrado
`2.1 - Industries Flow/motor/` (arquivos acima), `2-Gestor/briefs/2026-12-25-fase2a-despacho-evento.md`, ledger (ordem/despacho 009), log `2-Gestor/logs/oc-fase2a-despacho.log`.

Ordem: IF-20261225-009
