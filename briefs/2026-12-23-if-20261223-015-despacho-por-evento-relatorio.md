# IF-20261223-015 — Fase B2: despacho por evento — gatilho `fila_livre` (relato)

**order_id:** IF-20261223-015 · **Gestor:** GESTOR-IF · **Executor:** OpenCode (`OPENCODE-WORKSPACE`) · **Data:** 2026-12-23

## RESULTADO

Funcional (parte do PC/Hermes/fiscal). Ao fechar uma ordem, o `despachante.py fechar` passa a emitir, depois do veredito do Fiscal, **um** evento `fila_livre` no JSONL `log/industries-flow.jsonl` quando o veredito tem `pausa=false` (`sem_achado` ou `leve`), fora de domingo local (America/Sao_Paulo), sem outra ordem em execução em qualquer projeto, com a ordem fechada aprovada e sem `fila_livre` anterior para o mesmo `order_id` (idempotente). O evento leva `fechamento_seq`, `veredito {seq, gravidade, pausa, escopo, relatorio}`, `proxima {order_id, projeto}|null` e `pulados_gate []`; a `proxima` é a primeira ordem `fila:aprovada` sem `despacho`/`brief`/`relato`/`fechamento`, de projeto não pausado, pulando gate conhecido (`--gate` novo em `registrar-ordem`) pela regra do rio e listando o pulado. Novo subcomando somente leitura `despachante.py fila-livre [--json]` consulta o último sinal. `fechar --now ISO` (hook de relógio/teste) e o contrato exato para a ponta do MegaMan estão em `DOCS/FASE-0.md`. O sinal **não despacha nada**; a ponta do MegaMan (vigia/fila-estado) não foi implementada nem testada nesta ordem — contrato abaixo e na doc.

## status

CONCLUIDO (parte do PC). `FilaLivreTest` 7/7 OK; suíte inteira do Fiscal 61/61 OK; log real do Fiscal intocado pelo executor (sha256 antes == depois). A meta de tempo morto < 5 min não é declarada provada: sem a ponta do MegaMan o tempo morto segue como está, e a meta se mede na Fase C com o medidor B1.

## arquivos_alterados

- `C:\MarlonScripts\2.3 - Fiscal`: `scripts\despachante.py` (`--gate` em `registrar-ordem`; `--now` em `fechar`; `chamar_fiscal(..., now=None)`; `ordem_em_execucao_global`; `talvez_emitir_fila_livre`; subcomando `fila-livre [--json]`), `scripts\test_fiscal.py` (classe `FilaLivreTest`, 7 testes; ajuste mínimo no teste existente `test_extra_fechar_exige_brief_e_relato_e_audita`), `DOCS\FASE-0.md` (seção "Fila livre — gatilho por evento (Fase B2, ordem IF-20261223-015)" + comandos/eventos), `DOCS\JSONL.md` (tipos `fila_livre` e `gate` em `ordem`), `README.md` (linha do gatilho/subcomando); `log\industries-flow.jsonl` (eventos desta ordem, escritos só pelos scripts no despacho/fechamento).
- `C:\MarlonScripts\2.1 - Industries Flow`: `RESUMO-1-PAGINA.md` (linha "Despacho por evento (Fase B2)" e data), `REGRAS.md` (regra 11 aditiva e data do cabeçalho), `DOCS\CRON-DISPARO.md` (seção "Relação com o despacho por evento (Fase B2, IF-20261223-015)"; job `39d8e987eb53` continua PAUSADO; ponta do MegaMan não implementada).
- `C:\MarlonScripts\2-Gestor`: brief `briefs\2026-12-23-if-20261223-015-despacho-por-evento.md`, este relato, adendo de veredito `briefs\2026-12-23-if-20261223-015-despacho-por-evento-veredito-fiscal.md` (gerado após o fechamento). Sem mudança em `Site TechFinder Servicos`, `espelho-muse`, crons/jobs ou `fila-estado.json`.

## comandos_executados

- `python scripts\despachante.py status --projeto IF` → `pausa false`, `em_execucao []`; `registrar-ordem --projeto IF --origem "DEV via MegaMan" --decisao "2026-12-23 12:31 NMarlon (plano fluxo eficiente todo, fila posicao 20.91; pedido B2)" --descricao "...Fase B2..." --ator megaman` → `IF-20261223-015`
- `python scripts\despachante.py despachar --order IF-20261223-015 --repo "C:/MarlonScripts/2.3 - Fiscal" --repo "C:/MarlonScripts/2.1 - Industries Flow" --repo "C:/MarlonScripts/2-Gestor" --gestor GESTOR-IF --ator megaman`
- `python scripts\despachante.py brief --order IF-20261223-015 --arquivo "C:/MarlonScripts/2-Gestor/briefs/2026-12-23-if-20261223-015-despacho-por-evento.md" --ator gestor`
- `bash scripts/commit-agent.sh GESTOR-IF -m "brief: despacho por evento (fase B2, fila livre no fechamento)" -m "Ordem: IF-20261223-015" -- briefs/2026-12-23-if-20261223-015-despacho-por-evento.md` → `b68f6ee`; push `origin master` 0/0
- `powershell -File scripts/oc-brief.ps1 -Dir "C:/MarlonScripts/2.3 - Fiscal" -Brief <brief> -LogPath logs/oc-despacho-por-evento.log -TimeoutSec 1800 -Detach` → exit 0; modelo `opencode/deepseek-v4.1-flash-free` (tentativa 2; `opencode-go/subq-savant-1.4-free` indisponível)
- `python scripts\test_fiscal.py FilaLivreTest` (gestor, de novo) → `Ran 7 tests in 112.788s ... OK`
- `python scripts\test_fiscal.py` (executor, suíte inteira) → `Ran 61 tests in 538.940s ... OK` (log em `2-Gestor\logs\oc-despacho-por-evento-testes-full.txt`)
- `python scripts\despachante.py fila-livre --json` → `null`; `python scripts\despachante.py fila-livre` → `sem fila_livre`; `python scripts\despachante.py status --projeto IF` → JSON válido; sha256 do log antes == depois (`afa51af1...`)
- `python scripts\fiscal.py resumo-eficiencia` → linha em `2-Gestor\logs\eficiencia-antes-fechar-015.txt`
- `bash scripts/commit-agent.sh OPENCODE-WORKSPACE -m "feat(fiscal): gatilho fila_livre no fechamento e CLI fila-livre (Fase B2)" -m "Ordem: IF-20261223-015" -- ...` (Fiscal) → `fd9d3b0`; idem docs em 2.1 → `982ece1`
- `python scripts\despachante.py relato --order IF-20261223-015 --arquivo <este> --delegacao opencode --ator megaman`; commit/push do relato; `python scripts\despachante.py fechar --order IF-20261223-015 --ator megaman`; commit no Fiscal do log/relatório do veredito; adendo do veredito commit/push no 2-Gestor.

## evidencia

- **Teste do gatilho (nomes exigidos, todos OK):** `test_pausa_false_gera_fila_livre_uma_vez`, `test_pausa_true_nao_gera_fila_livre`, `test_domingo_nao_gera_fila_livre`, `test_ordem_em_execucao_nao_gera_fila_livre`, `test_gate_pula_pela_regra_do_rio`, `test_so_ordem_aprovada_vira_proxima`, `test_cli_fila_livre_json_e_texto` → `Ran 7 tests in 112.788s` · `OK` (minha execução); suíte inteira `Ran 61 tests in 538.940s` · `OK` (log do executor copiado).
- **Cenário pausa=false no fixture (item 1):** `fechamento` seq 6 (ts `2026-12-23T15:00:00Z`) → `veredito` seq 8 `sem_achado`/`pausa=false` → `fila_livre` seq 9 com `order_id=IF-20261221-001`, `fechamento_seq=6`, `veredito.seq=8`, `veredito.gravidade="sem_achado"`, `veredito.pausa=false`, `veredito.escopo=IF-20261221-001`, `proxima={"order_id":"IF-20261221-002","projeto":"IF"}`, `pulados_gate=[]`, `ts="2026-12-23T15:00:00Z"`, `ator=megaman`, `resultado=fila_livre`; segundo `fechar` da mesma ordem não criou outro `fila_livre` (continua 1); `validar_cadeia == []`. **Tempo fechamento→sinal: `ts_fila_livre - ts_fechamento = 0.0 s`** (mesmo segundo; asserção no teste).
- **Guardas provadas pelos testes:** pausa=true/grave (exit 3, `pausa=true`, zero `fila_livre`); domingo local `2026-12-27T15:00:00Z` (zero `fila_livre`, veredito `sem_achado`), com borda `2026-12-27T02:00:00Z` = sábado 23:00 local emitindo; ordem X em execução em outro projeto bloqueando o sinal de A e o sinal de X saindo depois de fechado; B com `--gate "aguardando login/supervisao do NMarlon"` pulada (`pulados_gate` com B) e C escolhida, e só-B gerando `proxima=null` sem travar; ordem com `fila:"proposta"` nunca escolhida como `proxima`; `--gate` vazio recusado (exit 2); `--now` inválido recusado sem gravar linha.
- **Log real (somente leitura):** antes do fechamento ainda não há `fila_livre`; `fila-livre --json` = `null`, `fila-livre` = `sem fila_livre`, `status --projeto IF` OK; sha256 do log antes == depois (`afa51af1eae702b0a59b3e6f168a80dd1cdd834cd1790f12a56cf49bfaef9020`). O fechamento real desta ordem (feito depois deste relato) grava o primeiro `fila_livre` real e o já medido `tempo morto até despacho` do medidor B1 é de contexto: mediana 42,6 min (n=23) em `resumo-eficiencia` antes do fechamento; nesta ordem, fechamento anterior (IF-20261223-014, `23:19:20Z`) → registro desta ordem (`23:47:17Z`) = 27,95 min, → despacho (`23:47:26Z`) = 28,1 min (tempo de fila, não do gatilho).
- **Docs:** `git show --stat` do commit `fd9d3b0` (5 arquivos, 579 inserções) e `982ece1` (3 arquivos, 19 inserções); revisão do diff feita pelo gestor; nenhuma regra alterada.

## nao_testado

- **Ponta do MegaMan (vigia/fila-estado):** não implementada nem testada; nenhum despacho real foi feito pelo sinal. O contrato para ele ligar está em `DOCS\FASE-0.md` e resumido abaixo.
- **Meta tempo morto < 5 min:** não medida; medição é da Fase C com o medidor B1. O `0,0 s` medido é só fechamento→registro do evento no mesmo processo; não inclui acordar/consumir do MegaMan nem despachar.
- **Domínio real de `fechar` sem `--now`:** o teste usa `--now` determinístico; no fechamento real desta ordem o mesmo caminho roda com relógio real (sem `--now`).
- **Gate nos registros existentes:** ordens já pendentes no log do PC não têm `gate` (campo novo); só passa a valer quando o MegaMan registrar com `--gate`.
- Não rodei a suíte inteira de novo (só o executor; `Ran 61 tests OK` no log dele); rodei a classe nova.

## riscos

- Sem a ponta do MegaMan, o `fila_livre` é só registro/dica: o tempo morto entre ordens continua dependendo do vigia/rede atuais.
- **`proxima` é dica do log do PC, não a fila oficial:** o log do PC tem registros legados/órfãos — `IF-20261221-001` (aprovada, com `brief`/`relato` sem `despacho`, pulada pelo filtro de evidência de execução) e `IF-20261223-010` (aprovada, sem nenhum evento além do `ordem`; duplicata órfã da posição 20.4, executada como `IF-20261223-011` em P-04). Fechada esta ordem, o `fila_livre` real aponta `proxima=IF-20261223-010`; **o MegaMan não deve tratar isso como ordem nova** — a fila oficial é o `fila-estado.json` dele. Decisão do DEV/MegaMan: como regularizar os órfãos (não toquei neles).
- Guarda de execução é **global** (qualquer projeto) — conservadora, alinhada à fila única sem paralelo do MegaMan e ao `cron-disparar.py`; se o DEV quiser a regra do rio estrita por projeto no sinal, é ajuste de uma linha (decisão dele).
- `PAPEL-GESTOR` etc. inalterados; `fila_livre` é ignorado por `status`, `ociosidade`, `vigia_sessao`, `medidor_eficiencia` e pelo Fiscal (não altera veredito/exit).

## proximo_passo

- Ponta do MegaMan (ordem futura, dele): vigia lê o último `fila_livre` (`despachante.py fila-livre --json` ou JSONL), compara `seq` com o último visto, e ao novo evento despacha a próxima da fila oficial `fila-estado.json` respeitando as travas (uma por vez, aprovadas, pausa, gate) — sem re-despachar ordem já despachada. Sem isso, o gatilho fica só registrado.
- MegaMan/DEV decidirem sobre `IF-20261221-001` e `IF-20261223-010` (órfãos do log do PC) e sobre marcar gates com `--gate` ao registrar ordem.

## Contrato do sinal (ponta do MegaMan ainda não existe)

- **Formato/onde:** evento JSONL `tipo:"fila_livre"` em `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`; campos comuns (`seq`, `ts`, `order_id`, `tipo`, `ator` do `fechar`, `projeto`, `resultado:"fila_livre"`, `prev_hash`, `hash`) + `fechamento_seq` (seq do `fechamento` que disparou), `veredito {seq, gravidade, pausa, escopo, relatorio}`, `proxima {order_id, projeto}|null`, `pulados_gate [{order_id, projeto, gate}]`. Máximo 1 evento por `order_id`.
- **Como consumir:** `python "C:/MarlonScripts/2.3 - Fiscal/scripts/despachante.py" fila-livre --json` (somente leitura; `null` se nenhum) ou ler o JSONL; comparar `seq` com o último `fila_livre` já tratado do lado do MegaMan; `proxima` é dica do PC (pode estar defasada/ter órfão), a fila oficial é o `fila-estado.json`; respeitar pausa/domingo/uma-por-vez/gate do lado dele; nunca re-despachar ordem já despachada.

## Verificacao das guardas implementadas

- domingo local (America/Sao_Paulo, UTC-3) não emite; `pausa=true`/`grave` não emite (escala pelo veredito; pausa ativa no projeto também bloqueia); só ordem `fila:"aprovada"` emite e só aprovada pode ser `proxima`; qualquer ordem em execução em qualquer projeto bloqueia; idempotente por `order_id` (repetir `fechar` não emite de novo); gate conhecido é pulado pela regra do rio (não trava) e listado; `leve` sem pausa emite (correção enfileirada sem pausa segue o fluxo).

## Delegacao

OpenCode (`OPENCODE-WORKSPACE`) executou a implementação, os testes e a documentação e os commits nos dois repos do escopo (`2.3 - Fiscal`: `fd9d3b0`; `2.1 - Industries Flow`: `982ece1`), em 1 execução do canal oficial `oc-brief.ps1 -Detach` (log `2-Gestor\logs\oc-despacho-por-evento.log`, exit 0, modelo `opencode/deepseek-v4.1-flash-free` na tentativa 2 porque `opencode-go/subq-savant-1.4-free` estava indisponível; cadeia com fallback). GESTOR-IF leu regras/fontes, escreveu/registrou o brief, registrou/despachou a ordem, verificou na fonte (leu o diff de código/testes/docs, rodou `FilaLivreTest` de novo, conferiu `validar_cadeia`, rodou `fila-livre --json`/`status` no log real com sha antes/depois, leu os commits e trailers), escreve este relato, registra o relato, fecha, registra o veredito no adendo e commita log/relatório. Não delegado: brief, registro/despacho, verificação independente, relato, fechamento, adendo do veredito e commits do gestor no 2-Gestor/Fiscal (registro). Nenhum SOUL.md/AGENTS.md de perfil foi tocado.

## Onde está registrado

- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` (`IF-20261223-015`, seq 228–230 do registro/despacho/brief + fechamento/veredito/fila_livre)
- Brief: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-015-despacho-por-evento.md`
- Relato: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-015-despacho-por-evento-relatorio.md`
- Gatilho/CLI/testes: `C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py`, `scripts\test_fiscal.py` (`FilaLivreTest`); docs `DOCS\FASE-0.md`, `DOCS\JSONL.md`, `README.md`
- Fluxo: `C:\MarlonScripts\2.1 - Industries Flow\RESUMO-1-PAGINA.md`, `REGRAS.md`, `DOCS\CRON-DISPARO.md`
- Logs do OpenCode: `C:\MarlonScripts\2-Gestor\logs\oc-despacho-por-evento.log`, `...-testes-full.txt`, `...-testes-filalivre.txt` (ignorados pelo git)
