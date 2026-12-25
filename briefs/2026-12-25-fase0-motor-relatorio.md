# IF-20261225-006 — Fase 0 do motor determinístico: contrato, linha de base e testes vermelhos (relato)

## RESULTADO
Fase 0 do plano v2 entregue: `motor/ESPEC.md` (contrato em 17 seções: 10 estados, tabela de transições, proibidos, persistência, despacho, sessões, envelope, lastro/alucinação, observabilidade, teto 120% deste mês, fila/governança, fases), `motor/README.md`, `motor/ferramentas/replay_ledger.py`, `motor/ferramentas/linha_base.py`, `motor/testes/test_fase1_vermelhos.py` (3 testes vermelhos esperados da Fase 1), correções de doc pedidas pelo NMarlon (REGRAS item 25, Dos GERENTES §9, CERTIFICACAO-EFICIENCIA, MAPA) e docs do gestor (brief, diário do NMarlon 25/12, HAIFBE erros e aprendizados). Repo privado `NMarlon/Industries-Flow` criado (private=true, default master) e 2.1 com `origin` (push inicial do base feito: origin/master = `8631854`). O push final desta ordem foi BLOQUEADO pela guarda do ambiente (sessão api_server unattended não escreve em branch default de remoto): `falha_push` registrado para 2-Gestor e 2.1; commits locais prontos e push pendente do NMarlon. Sem lógica de despacho nesta fase, como planejado.

## status
CONCLUIDO — aceite 1–6 conferidos na fonte; 3 falhas esperadas nos testes da Fase 1; teto 120% registrado por exceção (seq 481) e ainda com 90 fixo no código (mudança é da Fase 1).

## arquivos_alterados
- 2.1 - Industries Flow (commit `5f19db4`, OPENCODE-WORKSPACE, trailer): `motor/ESPEC.md`, `motor/README.md`, `motor/ferramentas/replay_ledger.py`, `motor/ferramentas/linha_base.py`, `motor/testes/test_fase1_vermelhos.py`, `MAPA.md`, `REGRAS.md`, `DOCS/CERTIFICACAO-EFICIENCIA.md`.
- 2-Gestor (GESTOR-IF): `7a4decf` brief; `b915b74` diário do NMarlon 25/12; `960ac3b` HAIFBE erros e aprendizados; relato (este commit).
- 2-Gestor (OPENCODE-WORKSPACE): `d7443ad` `Definições Oficiais Manuais/Dos GERENTES.md` §9.
- Remoto: `https://github.com/NMarlon/Industries-Flow` (privado), branch `master`; `2-Gestor` origin/master.

## comandos_executados
`despachante.py registrar-ordem` (IF-20261225-006, seq 479), `despachar` (seq 480; repos 2-Gestor base `abacb2f` e 2.1 base `8631854`), `excecao --regra TETO` (seq 481, 120% até 2027-01-01T02:59:59Z), `brief` (seq 482), `oc-brief.ps1` (OpenCode, free esgotado → `opencode-go/deepseek-v4.1-flash`, exit 0), `python -m unittest discover -s motor/testes -p "test_fase1_vermelhos.py" -v`, `python motor/ferramentas/replay_ledger.py --json`, `python motor/ferramentas/linha_base.py --json`, `git push` (2-Gestor e 2.1) tentado e bloqueado pela guarda do ambiente (api_server unattended; não repetido por outro caminho), `despachante.py falha-push` para 2-Gestor e 2.1 com o motivo, `fiscal.py pre-averiguar --order IF-20261225-006`. O push inicial do base do 2.1 (origin/master = `8631854`) foi feito antes da guarda.

## evidencia
- Testes: `Ran 3 tests in 0.062s` / `OK (expected failures=3)` — `test_claim_unico_sem_duplicata`, `test_snapshot_tem_nao_medido_e_heartbeat`, `test_teto_120_por_parametro`.
- Replay: `{"total": 482, "primeiro_seq": 1, "ultimo_seq": 482, "por_tipo": {"brief": 61, "despacho": 60, "excecao": 12, "falha_push": 3, "fechamento": 58, "fila_livre": 26, "modelos": 58, "ordem": 59, "relato": 62, "retomada": 12, "veredito": 71}, "desconhecidos": [], "lacunas_seq": [], "ok": true}` exit 0.
- Linha de base: macrohard-p16 24/24 oneshot, médias 126,2 msgs / 50,2 chamadas / 276.850,7 input / 6.548.209,3 cache_read; última 48 msgs, 32 ferramentas, 161.428 chars (43.403 nas 5 primeiras); techfinder-p04 3/3 (131,3 msgs); jessica-p03 128/128, 116 marcadores de compactação, 16 ineficaz.
- Docs: `REGRAS.md` linha 41 com "Atualização 2026-12-25 (NMarlon 16:44, resposta 6..."; `Dos GERENTES.md` linha 94 substituiu o parágrafo de sessão nova; `CERTIFICACAO-EFICIENCIA.md` com a nota do teto 120% (seq 481); `MAPA.md` com a linha do `motor/`.
- Repo: `git remote -v` 2.1 → origin `https://github.com/NMarlon/Industries-Flow.git`; API confirmou `private=True`, `default_branch=master`; working trees limpos (pycache removido); `rev-list --count origin/master..HEAD` = 4 (2-Gestor) e 1 (2.1) antes do commit deste relato, coberto pelos `falha_push`.
- Teto: `{"percentual_atual": 22.0, "consumo_dia_pp": 2.0, "projecao_fim": 60.0, "dias_restantes": 19, "gatilho": false, "media_permitida_pp_dia": 3.5789}`.

## nao_testado
Nada do motor em execução (não existe código de despacho nesta fase, por desenho). O teste do teto 120 falha de propósito até a Fase 1 (hoje `fiscal_lib` usa 90 fixo; `certificacao_eficiencia.py` tem `TETO_MENSAL_PCT=90`). Não testei compactação em sessão viva, notificação Windows (adiada por decisão dele), nem a criação automática de sessão Gestor.

## riscos
O tier free do OpenCode esgotou no meio do run; a execução caiu para `opencode-go/deepseek-v4.1-flash` (pago, 2ª tentativa da cadeia), com a exceção TETO de 120% deste mês ativa — consumo a acompanhar. O ESPEC tem pontos marcados para decisão nas fases seguintes (schema/DB, claim, endpoints); a Fase 1 deve começar por eles. O total do replay é 482 (a ordem e o brief somaram eventos depois dos 481 citados no brief). PUSH PENDENTE: os commits desta ordem (2-Gestor e 2.1) estão locais; a guarda do ambiente api_server unattended bloqueia `git push` em branch default. `falha_push` registrado nos dois repos; NMarlon precisa rodar o push (ou autorizar sessão com permissão).

## proximo_passo
Push pendente: NMarlon (ou sessão com permissão) roda `git push` em `C:/MarlonScripts/2-Gestor` (origin master) e `C:/MarlonScripts/2.1 - Industries Flow` (origin master). Depois, Fase 1 (motor em sombra + teto 120 configurável: `fiscal_lib.calcular_teto(..., teto_pct)` e `TETO_MENSAL_PCT` de `certificacao_eficiencia.py`) como ordem própria, depois da aceitação desta. Sem Fase 1 antes do veredito.

## Onde está registrado
`2.1 - Industries Flow/motor/` (ESPEC, README, ferramentas, testes); `2-Gestor/briefs/2026-12-25-fase0-motor-contrato.md`; `2-Gestor/DOCS/HAIFBE-ERROS-E-APRENDIZADOS.md`; ledger seq 479–482 + veredito; log do OpenCode `2-Gestor/logs/oc-fase0-motor.log`.

Ordem: IF-20261225-006
