# IF-20261225-012 — Fase 4: lastro das afirmações e sinais de alucinação (relato)

## RESULTADO
Fase 4 entregue em `2.1/motor/`: `lastro.py` (`sha256_arquivo`, `verificar_afirmacao` para arquivo/arquivo_sha/commit/evento, `extrair_afirmacoes` de relato: commits hex e caminhos em crases, `avaliar` → total/com_lastro/sem_lastro/lastro_ok; CLI `--order --relato --json`, exit 0/2), `sinais.py` (`detectar_loop` 3 chamadas idênticas consecutivas; `classificar` com `lastro_falhou` (1), `suspeita_firme` (2 ou 1+outro), `travada` (loop), `ok`; `ler_chamadas_state_db` read-only), `config.py` com `GIT_EXE`, 5 testes novos (honesto passa, sha errado/arquivo ausente falha, evento confere com ledger, commit falso falha, loop e limiares) e 2–4 linhas em README/ESPEC §12. `Ran 21 tests ... OK`.

## status
CONCLUIDO — 21 testes OK; CLI de lastro rodou no relato real da 011 e mostrou 12 afirmações, 8 com lastro, 4 sem lastro; commits sem push.

## arquivos_alterados
- 2.1: `ac15730` (OPENCODE-WORKSPACE, trailer) — `motor/lastro.py`, `motor/sinais.py`, `motor/config.py` (GIT_EXE), `motor/testes/test_fase4_lastro.py`, README/ESPEC; `9a56670` (GESTOR-IF brief); relato (este commit).

## comandos_executados
`despachante.py despachar` (012, 2.1 base `3f5af9c`), `brief`, `oc-brief.ps1` (exit 0, `opencode-go/deepseek-v4.1-flash`), `python -m unittest discover -s motor/testes -p "test_*.py" -v`, `python motor/lastro.py --order IF-20261225-011 --relato <relato 011> --json`, `despachante.py falha-push`.

## evidencia
- `Ran 21 tests in 1.686s / OK`.
- Lastro 011: `{"total": 12, "com_lastro": 8, "sem_lastro": [{"tipo":"arquivo","valor":"2.1/motor/checar.py",...}, {"valor":"2.1/motor/ver.py"}, {"valor":"2.1/motor/propor.py"}, {"valor":"motor/estado/propostas.jsonl"}], "lastro_ok": false}` (exit 2).

## nao_testado
`ler_chamadas_state_db` não foi exercitado em `state.db` real (só a lógica de loop/limiares testada); enforcement (não fechar ordem / pausar sessão por `suspeita_firme`) fica para o motor na Fase 6; `verificar_afirmacao` de commit só teve caso negativo.

## riscos
A primeira rodada real deu 4 falsos positivos de lastro: 3 são caminhos escritos em atalho (`2.1/motor/...` em vez de `2.1 - Industries Flow/motor/...`) e 1 é caminho runtime que ainda não existia (`motor/estado/propostas.jsonl`). O extrator precisa mapear prefixos (`2.1/`, `2-Gestor/`, `2.3/`) para as raízes e ignorar caminhos runtime; calibrar na Fase 6 antes de usar o lastro como gatilho de pausa. Push pendente (2-Gestor, 2.1).

## proximo_passo
Fase 5 (observabilidade: snapshot/heartbeat/painel/ociosidade/incidentes/relatório 21:30 determinístico) como próxima ordem; depois Fase 6 (cutover, ativação do daemon, MegaMan ponte, intake de aprovação, calibragem do lastro).

## Onde está registrado
`2.1/motor/{lastro.py,sinais.py,config.py,testes/test_fase4_lastro.py}`; `2-Gestor/briefs/2026-12-25-fase4-lastro-alucinacao.md`; log `2-Gestor/logs/oc-fase4-lastro.log`.

Ordem: IF-20261225-012
