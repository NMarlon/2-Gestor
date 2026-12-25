# IF-20261225-015 — Cutover do motor (ativação) (brief)

- **order_id:** IF-20261225-015 · **Projeto:** IF
- **Origem:** NMarlon via MegaMan 2026-12-25 20:33: "O que falta ligar? Então ligue? Certo?" — ordem para executar o cutover do `2.1 - Industries Flow/DOCS/MOTOR-CUTOVER.md`.
- **Repos do despacho:** 2.1 (base `85e6098…`), 2-Gestor (base `50aec65…`).
- **Executor:** GESTOR-IF (operação de cutover, sem código novo; sem OpenCode).

## PALAVRAS DO NMARLON (literal)
"O que falta ligar? Então ligue? Certo?" (20:33). Instrução do MegaMan: sombra sem `--ativo` por no mínimo 15 min validando que não pega ordem já fechada nem duplica; depois `ativar.ps1 -Aplicar`; desligar cron de 15 min e promoção do vigia mantendo watchdog; tray no ar; prova viva com ordem elegível despachada pela sessão viva do gestor; se a sombra divergir, NÃO ativar e escalar com evidência.

## Contexto verificado
- Cutover é manual por desenho (Fase 6). Sombra iniciada em `2026-12-25T23:39:19Z` (pid 2728, `--loop` sem `--ativo`); log `motor/estado/despachante.log`: `loop iniciado ... ativo=False` e `inativo: haveria nada (sem ordem aprovada elegivel)`; heartbeat `ativo=false`, `2026-12-25T23:39:22Z`.
- Cron Hermes a desligar: `39d8e987eb53` "Industries Flow: dispara a proxima ordem aprovada (sem IA)" (mantém o cron do vigia de modelos, que alimenta a cota). Tarefa Windows a desligar: `IndustriesFlow-VigiaDespacho` (mantém AutoRecuperacao, CertificacaoEficiencia, SyncEstadoPainel e o novo watchdog IF-Motor-Watchdog).
- Tarefas novas a instalar: IF-Motor (AtLogOn, pythonw --loop --ativo), IF-Motor-Watchdog (1 min), IF-Motor-Tray (AtLogOn). Flag: `motor/estado/ativado.flag`.

## Escopo único (passos, na ordem)
1. Manter a sombra até `>= 2026-12-25T23:55:00Z` (15 min completos). Ao fim, ler o log: deve ter só `inativo: haveria nada` (nenhum `haveria despacho`, nenhuma duplicata, nenhum erro). Se houver divergência: NÃO ativar; registrar incidente e escalar.
2. Matar o processo da sombra (PID 2728), confirmar porta 8781 livre (`heartbeat.json` some ao sair).
3. `powershell -NoProfile -ExecutionPolicy Bypass -File motor/ativar.ps1 -Aplicar` (cria flag e instala as 3 tarefas). Conferir `schtasks /Query /FO CSV | findstr /I "IF-Motor"`.
4. Iniciar `IF-Motor` (`schtasks /Run /TN IF-Motor`), conferir heartbeat `ativo=true`, `estado.json` atualizado, `despachante.log` com `loop iniciado ... ativo=True`.
5. Desligar `39d8e987eb53` do Hermes (`hermes cron pause 39d8e987eb53`) e a tarefa `IndustriesFlow-VigiaDespacho` (`schtasks /Change /TN "IndustriesFlow-VigiaDespacho" /DISABLE`), mantendo `IF-Motor-Watchdog`. Iniciar `IF-Motor-Tray` (`schtasks /Run /TN IF-Motor-Tray`).
6. Prova viva: registrar a ordem de fumaça `IF-20261225-016` (projeto IF; descrição "ORDEM DE FUMACA do cutover: NAO altere arquivos; apenas responda 'recebida' e pare") e NÃO despachar à mão; esperar o daemon despachar (≤120 s): conferir no ledger um evento `despacho` de `IF-20261225-016`, `flow.db` em `PLANEJANDO` com `run_id/session_id`, `estado.json` com `ordem_ativa` `IF-20261225-016` e heartbeat fresco. Fechar a 016 depois (brief/relato/fechar) para liberar a vaga.
7. Fechar esta ordem com relato das evidências.

## Proibido
Forçar push; ativar se a sombra divergir; mexer no cron do vigia de modelos; alterar código nesta ordem; instalar mais tarefas que as 3; deixar a sombra rodando junto com o daemon ativo.

## Critério de aceite
Sombra 15 min sem divergência; tarefas instaladas e IF-Motor ativo; cron 15 min pausado e VigiaDespacho desabilitado; tray iniciado; prova viva com `IF-20261225-016` despachada pelo daemon (ledger + DB + estado.json + heartbeat); relato com os números/seqs.

Ordem: IF-20261225-015
