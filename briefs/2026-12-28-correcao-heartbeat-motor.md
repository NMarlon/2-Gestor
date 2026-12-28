# IF-20261228-001 — Correção do motor: gravar_heartbeat nunca derruba o daemon (try/except + retry)

**order_id:** IF-20261228-001 · **Projeto:** IF · **Repos do despacho:** `2.1 - Industries Flow` (código/testes/ESPEC), `2-Gestor` (E-085), `2.3 - Fiscal` (só ledger/relatórios do gestor). Base: `2.1` `4ab7121`, `2-Gestor` `b5640c9`.
**Origem:** ordem do MegaMan (vigia) 2026-12-28 00:13, posição 27 (primeira de segunda), aprovada pelo NMarlon em 2026-12-26 23:56. **Executor:** OpenCode (`OPENCODE-WORKSPACE`), trailer `Ordem: IF-20261228-001`, sem push.

## PALAVRAS DO NMARLON (letra por letra, 2026-12-26 23:56)
"Enfileira a correção pra próxima vez isso é segunda depois da meia-noite."

## Contexto já verificado (não re-investigue)

- `2.1 - Industries Flow/motor/despachante.py:572-601` — `gravar_heartbeat(estado_dir, ativo, ultima_ordem, ultimo_motivo, pid, ts)`: monta `dados`, grava em `heartbeat.json.<pid>.tmp` e chama `os.replace(tmp, hb)` **sem try/except**. Chamado no loop em `motor/despachante.py:904` (a cada `heartbeat_intervalo` ≈ 10 s) **sem proteção** — os blocos vizinhos (liveness) têm try/except, o heartbeat não.
- No Windows, `os.replace(tmp, hb)` falha com `PermissionError` (WinError 5/32) quando um leitor concorrente tem `heartbeat.json` aberto sem compartilhar delete (watchdog, vigia, sync do painel, leitura manual). O `PermissionError` escapa do `gravar_heartbeat`, sobe do `rodar_loop` e **derruba o daemon**; o `IF-Motor-Watchdog` (PT1M) reinicia em ~10–60 s. Em 2026-12-26 o `despachante.log` tem 11 `loop iniciado` (o MegaMan contou 9 mortes do motor) e o `watchdog.log` tem dezenas de `motor iniciado`.
- Teste existente do caminho feliz: `motor/testes/test_fase2b_loop.py::test_heartbeat_grava` (linha ~85). Testes do motor: 61 OK em 2026-12-26.
- Contrato `motor/ESPEC.md` §19 (Fase 2B): "grava heartbeat a cada 10 s".

## Escopo único (só isto)

1. **`motor/despachante.py` — `gravar_heartbeat` blindado.** Envolver `mkdir`/escrita do tmp/`os.replace` num laço com try/except `OSError` (cobre `PermissionError`), com retry limitado: até 5 tentativas com espera curta crescente (ex.: 0,05/0,1/0,2/0,4 s via `time.sleep`; constantes de módulo no topo, ex. `HEARTBEAT_TENTATIVAS=5`, `HEARTBEAT_ESPERA_SEG=(0.05, 0.1, 0.2, 0.4)`). Em sucesso devolve `dados` como hoje. Em falha persistente: limpar o tmp (`unlink(missing_ok=True)` dentro de try), gravar **uma** linha `heartbeat erro: <exc>` via `_append_log(est, ...)` e **devolver `dados` sem levantar exceção** — o loop continua; a próxima gravação (10 s) tenta de novo. Assinatura e formato do `heartbeat.json` (chaves/ordem/conteúdo) inalterados. Nada mais em `motor/despachante.py` muda (loop, tick, liveness intactos).
2. **Teste que falha antes** — novo arquivo `motor/testes/test_fase9_heartbeat.py` (não mexer nos testes existentes):
   - `test_permission_error_transitorio_retenta_e_grava`: com `unittest.mock.patch` em `despachante.os.replace` (1ª chamada levanta `PermissionError`, depois chama o replace real) e `time.sleep` patchado, `gravar_heartbeat` devolve `dados` e `heartbeat.json` existe com o conteúdo. **No código antigo este teste levanta `PermissionError`** (prova no relato: rodar contra `git show HEAD:motor/despachante.py` numa cópia temporária em scratch).
   - `test_permission_error_persistente_nao_derruba`: `os.replace` sempre levanta `PermissionError` → `gravar_heartbeat` retorna normalmente (não levanta), `heartbeat.json` não fica com tmp sujo e `despachante.log` contém `heartbeat erro`.
   - Rodar: `cd "C:/MarlonScripts/2.1 - Industries Flow" && python -m unittest motor.testes.test_fase9_heartbeat motor.testes.test_fase2b_loop motor.testes.test_fase8_retomada -v` → tudo OK (anexar `Ran N tests ... OK`). Suíte completa do motor: `python -m unittest motor.testes.test_fase1_contrato motor.testes.test_fase2_despacho motor.testes.test_fase2b_loop motor.testes.test_fase2b_oculto motor.testes.test_fase2c_reconciliacao motor.testes.test_fase3_ferramentas motor.testes.test_fase4_lastro motor.testes.test_fase5_observabilidade motor.testes.test_fase6_intake_consulta motor.testes.test_fase7_prazos motor.testes.test_fase8_retomada motor.testes.test_fase9_heartbeat` (não usar `discover` — importa mal aqui; rodar módulo a módulo; ela pode demorar: use `-q`).
3. **`motor/ESPEC.md` §19**: acrescentar 1 linha ao bullet do heartbeat: falha de `os.replace` (PermissionError concorrente) não derruba o loop: retry limitado, falha persistente loga `heartbeat erro` e o loop segue.
4. **`2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`**: novo `## E-085 — daemon do motor morria quando heartbeat.json estava aberto por leitor concorrente (2026-12-26)` (formato dos E- anteriores: **O que aconteceu**, **Por que dói**, **Regra**) — citar `gravar_heartbeat` sem try/except (`despachante.py`), 9–11 reinícios em 26/12, correção com retry e `heartbeat erro`. Número E-085 é o próximo livre (último = E-084) — conferir com `grep -oE '^## E-[0-9]+' | tail -1`.

## Proibido

- Tocar em `motor/retomada.py`, `motor/liveness.py`, `motor/observador.py`, `motor/flow.db`, `motor/estado/*` reais (testes usam `tmp_path`); não reiniciar nem matar o daemon do motor (isso é do gestor depois); não rodar o motor de verdade; não escrever `heartbeat.json` real.
- Push (é do gestor; a guarda do ambiente bloqueia) — não rode `git push` nem `git add -A`/`.`/`--amend`.
- Tocar `2.3 - Fiscal` (só gestor) e briefs/relatos do gestor; não editar o brief.
- Janela/console visível; imprimir segredo; inventar regra; alterar `motor/ESPEC.md` além da 1 linha do §19.
- Teste contra o log real; rodar `despachante.py` de verdade.

## Critério de aceite (verificável)

1. `git -C "C:/MarlonScripts/2.1 - Industries Flow" diff --stat`: `motor/despachante.py` (~+18/−2), `motor/testes/test_fase9_heartbeat.py` (novo), `motor/ESPEC.md` (+1 linha).
2. `python -m py_compile motor/despachante.py` exit 0; os 3 módulos de teste citados OK + suíte do motor OK (colar `Ran N tests` / `OK`).
3. Prova "falha antes": cópia temporária `$TMP/old_despachante.py` = `git show HEAD:motor/despachante.py` e o mesmo mock de `os.replace` → levanta `PermissionError` (colar a saída).
4. `git log -2 --format='%h %an <%ae>%s'` em `2.1` = commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261228-001`; `2-Gestor` = commit do E-085 `OPENCODE-WORKSPACE` + trailer.
5. Arquivos permitidos no commit: só os do item 1 + `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`.

## Commits (sem push)

```
cd "C:/MarlonScripts/2.1 - Industries Flow"
bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "fix(motor): gravar_heartbeat com try/except+retry (PermissionError de leitor concorrente nao derruba o daemon)" -m "Ordem: IF-20261228-001" -- motor/despachante.py motor/testes/test_fase9_heartbeat.py motor/ESPEC.md

cd "C:/MarlonScripts/2-Gestor"
bash scripts/commit-agent.sh OPENCODE-WORKSPACE -m "docs(erros): E-085 — daemon do motor morria com heartbeat.json aberto por leitor concorrente" -m "Ordem: IF-20261228-001" -- DOCS/03-ERROS-E-APRENDIZADOS.md
```

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (testes colados, prova "falha antes"), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`. Sem linha de pergunta no fim (se precisar decidir algo, use `Decidir GESTOR-IF: ...` UMA vez e pare).

Ordem: IF-20261228-001
