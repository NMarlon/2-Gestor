# IF-20261225-014 — Fase 6: intake de aprovação, consulta do MegaMan.ps1, runbook de cutover (brief)

- **order_id:** IF-20261225-014 · **Projeto:** IF
- **Origem:** DEV via MegaMan 17:40 (Fases 1–6); Fase 5 aceita (veredito 557 sem_achado).
- **Repo:** 2.1 (`base 3deb1a6…`). **Executor:** OpenCode, `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261225-014`; sem push.
- **PALAVRAS DO NMARLON (literal):** "Eu mesmo rodo, mas já pode seguir com todas as outras fases né? O que mais falta?" (17:40); "2. Opa!! Isso seria BEM legal! Pode deixar pra implementar como mais uma tarefa do próprio Industries flow, não agora..." (16:47); "4. Parece bom, então vai perguntar somente quando ele estiver livre, e se não estiver? Como faz?" (16:47).

## Contexto verificado (NÃO re-investigue)

- `motor/` tem tudo das fases 1–5; testes 25 OK. `despachante.py` (daemon/motor) tem `--uma-vez/--loop/--simular`; `ponte.py` tem `resolver_sessao/enviar_run/obter_status`; `ledger.py` tem `ler_eventos` e `ordem_aberta`; `projetos.json` tem IF→perfil `default`.
- `2.3 - Fiscal/scripts/despachante.py registrar-ordem` imprime o order_id (linha única) e grava o evento; campos `--projeto --origem --decisao --descricao [--gate]`.
- Nesta ordem **nada é ativado**: `ativar.ps1 -Aplicar`, `instalar_tarefas.ps1 -Aplicar` e `--loop --ativo` NÃO rodam; o cutover fica documentado e manual (depende de push do NMarlon e validação sombra).
- `motor/estado/` é runtime (gitignored): flags/arquivos lá não entram em commit.

## Escopo único (2.1/motor/)

1. **`intake.py`** (novo): `processar(dir_aprovacoes, estado_dir, registrar=None, agora=None) -> dict {"processadas": [...], "duplicadas": n, "invalidas": [...]}`. Lê `*.json` de `dir_aprovacoes` (default `C:/MarlonScripts/2-Gestor/aprovacoes`); cada arquivo: `{id, palavras_literais, resumo_derivado, aprovado_por, quando, sessao, projeto, gate?}`. Valida: `id`, `palavras_literais` não vazio, `projeto` em `projetos.json`, `aprovado_por` não vazio; inválido → lista em `invalidas`, não registra. Dedupe por `id` em `estado_dir/aprovacoes-processadas.json` (append/atualiza). Novo → chama `registrar(projeto, origem, decisao, descricao, gate)` (default: subprocesso `despachante.py registrar-ordem ... --ator megaman`, parses do stdout o order_id) com `origem = "aprovacao <id> (<quando>, <sessao>)"`, `decisao = "PALAVRAS DO NMARLON (literal): " + palavras_literais`, `descricao = resumo_derivado`, gate se houver; grava order_id no processadas. CLI `python -m motor.intake --uma-vez [--dir D] [--estado-dir E] [--json]`.
2. **`consulta.py`** (novo): `pedir(perfil, texto, agora=None, api=None, estado_dir=None, log_path=None) -> dict`. Se houver despacho aberto no ledger (`ledger.ordem_aberta`) → grava `{ts, perfil, texto, estado:"pendente", id}` em `estado_dir/consultas.jsonl` e devolve `{"resultado":"enfileirada"}`. Sem ordem aberta → chama `api.resolver_sessao(perfil)` e `api.enviar_run(perfil, sid, "CONSULTA (nao e ordem; nao altere estado, nao commite; verifique e responda):\n" + texto, "consulta-<ts>")` e devolve `{"resultado":"enviada","run_id"}`. `listar(estado_dir)`; CLI `python -m motor.consulta --perfil P --texto "..." [--json]` e `--listar`. Default `api = ponte`.
3. **`ativar.ps1`** (novo): `-Check` (default) valida caminhos e imprime os passos do cutover sem executar; `-Aplicar` cria `motor/estado/ativado.flag` e chama `instalar_tarefas.ps1 -Aplicar` (não rodar agora).
4. **`2.1 - Industries Flow/DOCS/MOTOR-CUTOVER.md`** (novo): runbook com: pré-requisitos (push dos 2 repos; validação sombra `python -m motor.despachante --loop` sem `--ativo` por ≥15 min conferindo o log; conferir que a sincronização não pega ordem já fechada; `fiscal.py teto --json`); passos (ativar.ps1 -Aplicar; desligar o disparo do cron de 15 min e a promoção do vigia de 5 min, mantendo o watchdog; subir tray; conferir heartbeat/estado.json); verificação (fechamento → despacho ≤60 s; mesmo session_id em duas ordens; painel mostra ociosa falso com ordem ativa); rollback (remover `ativado.flag`, desinstalar tarefas, religar cron/vigia; como `-Remover` se existir); pendências conhecidas (calibrar prefixos do lastro; publicar `estado.json` no painel do site; notificação Windows de "fila terminou" fica para depois como tarefa do próprio fluxo).
5. **`testes/test_fase6_intake_consulta.py`** (novo; 4 testes): `test_intake_registra_com_literal` (1 aprovação válida; registrar fake recebe decisao com "PALAVRAS DO NMARLON (literal): ..." e order_id; processadas 1); `test_intake_duplicada_e_invalida` (mesma id 2ª vez → duplicada sem chamar registrar; sem palavras → inválida); `test_consulta_enfileira_com_ordem_aberta` (ledger temp com despacho sem fechamento; api fake não chamado; 1 linha em consultas.jsonl); `test_consulta_envia_com_vaga_livre` (ledger temp sem ordem aberta; api fake devolve sid/run; resultado enviada; texto do run começa com "CONSULTA (nao e ordem"). Rodar `python -m unittest discover -s motor/testes -p "test_*.py" -v` → 29 testes OK.
6. **Docs**: 2–4 linhas em README/ESPEC §15 (intake/consulta/cutover) e link para `DOCS/MOTOR-CUTOVER.md`.

## Proibido

Ativar/instalar/rodar loop, mexer no cron/vigia/tarefas existentes, chamar API real, tocar 2-Gestor/2.3, push, `git add -A`, segredos, alterar testes existentes.

## Critério de aceite

1. `Ran 29 tests ... OK`.
2. `python -m motor.intake --uma-vez --json` (dir default vazio hoje) → `processadas=[]` sem erro (colar).
3. `python -m motor.consulta --listar` → vazio, exit 0; `ativar.ps1 -Check` → imprime passos, exit 0 sem ativar.
4. `DOCS/MOTOR-CUTOVER.md` criado com os 6 blocos (pré-requisitos, passos, verificação, rollback, pendências, e o aviso de validação sombra).
5. Commit `OPENCODE-WORKSPACE` trailer em 2.1; `git show --stat`.

## Contrato de retorno
`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, delegação, bloqueios.

Ordem: IF-20261225-014
