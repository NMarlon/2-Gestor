# IF-20261226-013 — Retomada após reinício do PC no motor (relato)

## RESULTADO
CONCLUIDO. O motor agora tem retomada no boot: ao subir depois de reinício do PC (ou kill), o loop ativo reconcilia pelo ledger, detecta a ordem ativa e manda UMA nota de retomada à sessão viva (mesma sessão, `Idempotency-Key <id>#retomada<N>`, teto 2 por ordem) dizendo para continuar de onde parou sem repetir o feito; despacho interrompido em `DESPACHANDO` só vira `PLANEJANDO` com prova (run/ledger/mensagem na `state.db`); sem prova → `ESCALADA` + incidente + lane livre, sem reenvio às cegas. Nada reiniciou o PC nem matou processo; prova em simulação isolada + suíte.

- `motor/retomada.py` (novo, 479 linhas): `boot_time_utc()` (GetTickCount64), `detectar` (boot.json/heartbeat: reinício do PC ou daemon reiniciado), `ordem_ativa`, `_prova_despacho` (runs.run_id | ledger despacho | mensagem `ORDEM: <id>` nas 200 últimas `role='user'` da `state.db` ro), `_nota`, `ao_iniciar` (detecta, grava boot.json, reconcilia, DESPACHANDO→PLANEJANDO só com prova senão ESCALADA, teto 2, pendente), `tentar_enviar` (envia pendente com mesmo idem key; falha mantém e repete; expira em 900 s/10 tentativas → incidente).
- `motor/despachante.py`: import + `retomada.ao_iniciar` no início do `rodar_loop` ativo e `retomada.tentar_enviar` a cada volta, em try/except que nunca derruba o loop; `--loop` sem `--ativo`, `executar_uma_vez`, `executar_tick`, `reconciliar`, `liveness`, `claim` intactos.
- `motor/ESPEC.md`: 1 bullet em §8 ("Retomada no boot").
- `motor/testes/test_fase8_retomada.py` (novo): 15 testes (reinício por boot/pid, lane livre, EXECUTANDO→nota única sem duplicar, teto 2→escalada, fechamento no ledger, DESPACHANDO com/sem prova, falha de API com mesma chave, expirado/desistiu, FECHANDO/TRAVADA, boot.json idempotente).
- Ajuste de revisão do gestor (2ª rodada OpenCode, commit `bb71fcc`): cadência de 60 s entre tentativas de envio (o loop chama a cada ~2 s; sem isso o gateway que sobe depois do motor perderia a nota em ~20 s) + 2 testes novos.
- Suíte do motor: 61 testes OK (46 antigos + 15 novos), por módulo.

## status
CONCLUIDO — mecanismo provado em simulação isolada (3 cenários + 15 testes); código novo carrega no próximo start do motor (restart do daemon programado para depois do fechamento, sem janela). Push pendente (falha_push).

## arquivos_alterados
- `2.1 - Industries Flow`, commits `efa03f2` e `bb71fcc` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-013`), 4 arquivos: `motor/retomada.py` +479 (novo), `motor/despachante.py` +12/−1, `motor/ESPEC.md` +1, `motor/testes/test_fase8_retomada.py` +633 (novo). Total vs base: +1124/−1.
- 2-Gestor: brief `briefs/2026-12-26-retomada-apos-reinicio-pc.md` (`09013e0`) + este relato. 2.3: ledger.

## comandos_executados
- `despachante.py brief --order IF-20261226-013` (seq 710) + commit do brief; `oc-brief.ps1 -Dir "2.1 - Industries Flow" -Brief briefs/2026-12-26-retomada-apos-reinicio-pc.md -LogPath logs/oc-retomada-reinicio.log` → exit 0 (`opencode/deepseek-v4.1-flash-free`, 1 tentativa).
- 2ª rodada (ajuste): `oc-brief.ps1 -Brief <scratch>/ajuste-retomada-cadencia.md -LogPath logs/oc-retomada-cadencia.log` → exit 0 (brief original intocado).
- Verificação do gestor: `git log/show/diff --stat`; `python -m unittest motor.testes.test_fase8_retomada` (15 OK); laço dos 11 módulos `motor.testes.test_*` (61 OK); simulação própria `sim_retomada_gestor.py` (3 cenários em tmp, FakeAPI).

## evidencia
- `git show --stat`: `efa03f2` 4 arquivos +1032/−1; `bb71fcc` 2 arquivos +94/−2; autor `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`, corpo `Ordem: IF-20261226-013`.
- Testes: por módulo 4/6/3/6/4/3/5/4/4/7 + `test_fase8_retomada` 15 → `TOTAL=61 FALHAS_MOD=0`; `test_fase8_retomada` → `Ran 15 tests in 3.478s / OK`.
- Simulação do gestor (tmp, sem rede): cenário EXECUTANDO+reinício → `{'acao': 'pendente', 'estado': 'EXECUTANDO', 'idem_key': 'IF-20261227-901#retomada1'}`; envio → `enviada run_id=run-2 idem #retomada1` (1 chamada), 2ª chamada `{'acao':'nada'}` (0 chamadas novas), transição `EXECUTANDO→EXECUTANDO ator=retomada`, pendente removido; DESPACHANDO sem prova → `{'acao':'escalada','motivo':'ambiguidade no despacho'}`, estado `ESCALADA`, lane `None`, incidente `retomada_ambigua`, 0 POST; DESPACHANDO com prova (runs.run_id) → `PLANEJANDO` (`retomada: despacho interrompido com prova (run run-abc tentativa 1)`).
- Log do executor: `Ran 13 tests ... OK` e (2ª rodada) `Ran 15 tests ... OK`; laço dos módulos OK.

## nao_testado
- Reinício real do PC (proibido pelo escopo; prova em simulação/ambiente isolado). O boot real só será exercitado no próximo reboot; o start do daemon após o fechamento foi conferido (boot.json/log).
- `boot_time_utc` via GetTickCount64 não foi comparado com o LastBootUpTime do Windows no momento do boot (medido só o caminho de detecção com boot_em injetado).
- Envio real da nota pela API (FakeAPI; sem POST em 127.0.0.1:8642) — o caminho real usa `ponte.enviar_run`, já provado em despachos normais.
- Sem teste em Firefox/Safari (nada de UI); sem teste de corrida entre dois daemons (porta 8781 já impede).

## riscos
- No primeiro start do código novo (sem boot.json anterior, heartbeat velho), se houvesse ordem ativa, a retomada dispararia — por isso o start foi depois do fechamento (lane livre).
- Teto conta transições com `ator='retomada'`; a conversão DESPACHANDO→PLANEJANDO também conta, então uma ordem que sofreu despacho interrompido tem 1 retomada a menos (conservador, não perde ordem).
- Se a API falhar >10 vezes com 60 s (10 min), a nota desiste (incidente `retomada_falhou`); a ordem segue ativa e o liveness continua cobrindo.
- Push pendente: 2.1 17 à frente, 2-Gestor 71, Site 4.

## proximo_passo
- NMarlon testar o próximo reinício real (ou rodar ordens); a retomada entra sozinha no próximo boot. Restart do daemon será feito logo após o fechamento para carregar o código (verificação no adendo).

## Perguntas do OpenCode
nenhuma

## Delegacao
- OpenCode (2 rodadas oc-brief, exit 0): escreveu `motor/retomada.py`, integrou no `rodar_loop`, atualizou `ESPEC.md`, criou `test_fase8_retomada.py` (13 testes), rodou a suíte, commitou `efa03f2`; na 2ª rodada aplicou a cadência de 60 s + 2 testes e commitou `bb71fcc`.
- Gestor: despacho/brief `09013e0`, disparo das rodadas, revisão do código (achou a cadência e mandou corrigir), verificação independente (git, suíte 61 OK, simulação própria em tmp) e fechamento.

## Onde está registrado
`2.1 - Industries Flow`: `motor/retomada.py`, `motor/despachante.py`, `motor/ESPEC.md`, `motor/testes/test_fase8_retomada.py` (commits `efa03f2`, `bb71fcc`); `2-Gestor/briefs/2026-12-26-retomada-apos-reinicio-pc.md` e este relato; logs `2-Gestor/logs/oc-retomada-reinicio.log`, `oc-retomada-cadencia.log`; ledger 2.3.

Ordem: IF-20261226-013
