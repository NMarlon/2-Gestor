# IF-20261225-013 — Fase 5: observabilidade (snapshot, ociosidade, incidentes, relatório 21:30) (brief)

- **order_id:** IF-20261225-013 · **Projeto:** IF
- **Origem:** DEV via MegaMan 17:40 (Fases 1–6); Fase 4 aceita (veredito 547 sem_achado).
- **Repo:** 2.1 (`base ac15730…`). **Executor:** OpenCode, `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261225-013`; sem push.
- **PALAVRAS DO NMARLON (literal):** "Eu mesmo rodo, mas já pode seguir com todas as outras fases né? O que mais falta?" (17:40); "7. Boa pergunta, sim, sem relatório, mas pode deixar painel ativado. Esse painel é importante." (16:44).

## Contexto verificado (NÃO re-investigue)

- `motor/` tem: `estado.py` (`snapshot` com 8 chaves, `listar_ordens`), `ledger.py` (`ler_eventos`), `config.py` (LOG_FISCAL, FISCAL_PY), `despachante.py` (`--uma-vez/--loop`), `checar.py`, `lastro.py`, `sinais.py`, `propor.py`; testes 21 OK.
- `motor/estado/heartbeat.json` é gravado pelo loop (Fase 2B) com `ts, pid, ativo, ultima_ordem, ultimo_motivo` (pode não existir agora).
- Teto: `fiscal.py teto --json` (`teto_pct`, `percentual_atual`, `projecao_fim`, `gatilho`, `status`).
- Relatório 21:30 do NMarlon: `2.3 - Fiscal` gera relatórios de veredito; o relatório diário 21:30 do fluxo é novo (determinístico, domingo sem relatório).

## Escopo único (2.1/motor/)

1. **`observador.py`** (novo): `gerar_snapshot(db_path, log_path, estado_dir, agora=None) -> dict` com chaves: `gerado_em`, `heartbeat_em` (de `estado_dir/heartbeat.json`; ausente → null + entra em `nao_medido`), `estado_motor` (`ativo`/`inativo`/`parado`), `ordem_ativa` (do ledger: despacho sem fechamento, com `run_id`/`session_id` do DB se houver), `fila` (ordens `ordem` sem despacho: até 3, com id/projeto), `pausas` (projetos pausados por veredito sem retomada), `teto` (de `fiscal.py teto --json`; falha → `{"status":"desconhecido"}` + `nao_medido`), `ociosidade` (`{"minutos": x|null, "alerta": bool, "motivo": str}`), `nao_medido` (lista), `incidentes_recentes` (últimos 5 de `estado_dir/incidentes.jsonl`). Grava `estado_dir/estado.json` por escrita atômica (`.tmp` + `os.replace`), e `estado_dir/painel.md` (texto curto legível com os mesmos campos; "—" para desconhecido). CLI: `python -m motor.observador [--json] [--agora ISO] [--estado-dir DIR] [--db PATH] [--log PATH]`.
2. **Ociosidade** (regra no observador): existe ordem `ordem` aprovada sem despacho, sem gate, sem ordem aberta, dentro da janela (não domingo) e a mais antiga tem mais de **5 min** → `minutos` = idade, `alerta` true; senão false/motivo. Usar `agora` injetável.
3. **`incidentes.py`** (novo): `registrar(estado_dir, tipo, detalhe, agora=None)` (append em `incidentes.jsonl` com `ts/tipo/detalhe`) e `recentes(estado_dir, n=5)`.
4. **`relatorio.py`** (novo): `gerar(estado_dir, agora, log_path, db_path) -> Path|None`: se domingo local → não gera arquivo e retorna None (texto "domingo sem relatorio"); senão grava `estado_dir/relatorio-AAAA-MM-DD-2130.md` com: data, snapshot resumido (ordem ativa/últimas 5 concluídas na janela se houver), ociosidade, teto, incidentes recentes, e seção `nao_medido`. Determinístico, sem IA. CLI `python -m motor.relatorio [--agora ISO] [--json]`.
5. **`testes/test_fase5_observabilidade.py`** (novo; 4 testes, temp dirs): `test_snapshot_chaves_e_atomico` (chaves exigidas; não sobra `.tmp`; heartbeat ausente → null + nao_medido); `test_ociosidade_5min` (ordem de 10 min atrás, quinta-feira → alerta true, minutos>=5; domingo → sem alerta; com despacho aberto → sem alerta); `test_incidentes_append_e_recentes`; `test_relatorio_2130_e_domingo` (quinta gera arquivo com seções; domingo retorna None e não cria arquivo). Rodar `python -m unittest discover -s motor/testes -p "test_*.py" -v` → 25 testes OK.
6. **Docs**: 2–4 linhas em README/ESPEC §13 (observador/incidentes/relatório; publicação no site via sync existente fica para o cutover).

## Proibido

Alterar `despachante.py`, `estado.py`, `checar.py`, etc. (só acrescentar imports se necessário); tocar 2.3/2-Gestor; rodar loop/API; publicar no site; push; `git add -A`; segredos.

## Critério de aceite

1. `Ran 25 tests ... OK`.
2. `python -m motor.observador --json` roda no estado real e imprime JSON com as chaves (colar; sem erro).
3. `python -m motor.relatorio --json` (hoje 25/12, quinta) gera relatório e imprime o caminho; colar.
4. Commit `OPENCODE-WORKSPACE` trailer em 2.1 só `motor/**`; `git show --stat`.

## Contrato de retorno
`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, delegação, bloqueios.

Ordem: IF-20261225-013
