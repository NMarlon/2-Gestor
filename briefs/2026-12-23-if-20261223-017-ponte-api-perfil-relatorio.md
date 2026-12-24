# IF-20261223-017 — Fase B3: ponte estável / API por perfil (relato)

**order_id:** IF-20261223-017 · **Gestor:** GESTOR-IF · **Executor:** OpenCode (`OPENCODE-WORKSPACE`) · **Data:** 2026-12-23

## RESULTADO

**A API do Hermes permite endereçar perfil direto — por rota, não por header/parâmetro.** Medido na fonte instalada (Hermes Agent v1.0.5, pacote `C:\Program Files\WindowsApps\NousResearchInc.HermesAgent_2026.8388.516.0_x64__sznbd6dv1j3v4\app\resources\agent-payload\hermes-agent`) e ao vivo no gateway único (PID 19520, `127.0.0.1:8642`): com `gateway.multiplex_profiles: true` (config do default, linha 1048) toda rota nativa é espelhada em `/p/<perfil>/...` e `hermes gateway status` lista 12 perfis servidos nesse prefixo. A autenticação é escopada pelo perfil: `/p/<perfil>/...` exige a `API_SERVER_KEY` do próprio perfil (`.env` de `profiles\<perfil>\`); a chave default é rejeitada (401), perfil sem chave própria falha fechado (401) e perfil inexistente devolve `404 profile_unknown`. **O que não existe:** nenhum header, parâmetro ou query para escolher perfil na rota raiz (só o prefixo de rota `/p/<perfil>/`); o servidor **não** tem fila nem trava "uma ordem por vez" (`gateway.api_server.max_concurrent_runs: 10` — aceita runs concorrentes), **não** tem registro de `order_id` (só idempotência durável de 24 h por `Idempotency-Key` de header) e **não** detecta travamento (dá `status`/`updated_at`/`events`). Existe também o mecanismo oficial cliente `hermes peer` (`hermes_cli\subcommands\peer.py`): `peer add/run/status/stop` e `peer dm` (sessão canônica "Bot Chat" do perfil); a chave é por peer registrado — para N perfis, N peers apontando `--url .../p/<perfil>`.

**Caminho implantado (a) — API por perfil, sem sessão-ponte nova por ordem:** (1) os 10 perfis de gestor de projeto ganharam `API_SERVER_KEY` própria no `.env` (64 hex, sem imprimir valor, sem `API_SERVER_ENABLED`, sem reiniciar o gateway) — `fiscal` (script) e `manager-developer-hermes` (aposentado) ficaram sem chave por desenho; (2) dispatcher `2-Gestor\scripts\ponte_api_perfil.py` (`despachar|status|sincronizar|contingencia`) manda a ordem via `POST /p/<perfil>/v1/runs` com `Idempotency-Key: <order_id>`, grava registro JSONL por `order_id` (`2-Gestor\logs\ponte-registro.jsonl`: eventos `despacho`, `fim`, `contingencia` com `order_id`, `perfil`, `projeto`, `run_id`, `session_id`, `inicio`/`ts`, `input_sha256`), recusa uma segunda ordem enquanto houver ordem aberta (exit 2), detecta travamento por inatividade (`--limite-min 20` sobre `updated_at`) e faz contingência sem reenviar a ordem já despachada (para o run antigo, cria sessão nova no mesmo perfil, manda nota de retomada com `Idempotency-Key <order_id>-c<N>`, teto 2 → escala ao MegaMan); (3) contrato para o MegaMan em `2.1 - Industries Flow\DOCS\PONTE-API-PERFIL.md`, com linha em `RESUMO-1-PAGINA.md`, `REGRAS.md` e `2-Gestor\DOCS\07-GESTORES.md`. O caminho atual (sessão-ponte nova por ordem no perfil `default`) **não foi tocado** e fica como contingência documentada; nenhuma regra vigente mudou (fila única, uma ordem por vez, fiscal audita depois, correção enfileirada sem pausa, regra do rio, domingo nada roda, teto OpenCode Go, modelos grátis primeiro, Gerentes aposentados com exceção ao MegaMan). B4–B5/Fase C não foram antecipadas.

**Prova de não-mistura (viva, controlada):** duas ordens sequenciais em perfis/projetos diferentes — `TESTE-B3-ALFA` no perfil `researcher` (P-13) e `TESTE-B3-BETA` no perfil `matematico` (P-11). A 2ª foi **recusada** enquanto a 1ª rodava (`skip: ordem-em-andamento TESTE-B3-ALFA status=running`, exit 2, nenhum POST); após o `fim` da 1ª, a 2ª despachou. Respostas: `ALFA-7741-OK` (researcher) e `BETA-3392-OK` (matematico). Nos `state.db` dos perfis: a sessão de `researcher` contém o token ALFA e **não** contém o token BETA (assistente: `ALFA-7741-OK`); a de `matematico` tem na resposta só o token BETA (`BETA-3392-OK`), sem ALFA na resposta (o prompt do teste cita ALFA só como pergunta); nenhuma das duas sessões existe no `state.db` do default. Registro com `order_id`/`run_id`/`session_id` separados por ordem. Cobertura automatizada (stub HTTP local, chaves falsas): 10/10 testes OK.

## status

**CONCLUIDO** (parte do PC): chaves 10/10 (200 própria / 401 default / 401 anônimo em todos; cruzada 401), dispatcher + 10 testes automatizados OK (executor e gestor), prova viva OK (2 ordens sequenciais, recusa da 2ª durante a 1ª, isolamento nos `state.db`), docs nos dois repos, commits com trailer. Não coberto pela prova viva: `contingencia` ao vivo (só em teste com stub), URL tailnet, `hermes peer`, e uso direto pelo MegaMan (contrato).

## arquivos_alterados

- `C:\MarlonScripts\2-Gestor`: `scripts\ponte_api_perfil.py` (novo, 913 linhas), `scripts\testes\test_ponte_api_perfil.py` (novo, 672 linhas, 10 testes), `DOCS\07-GESTORES.md` (bloco "Ponte API por perfil (Fase B3)"); `briefs\2026-12-23-if-20261223-017-ponte-api-perfil.md` (brief), este relato e o adendo do veredito; `logs\ponte-registro.jsonl`, `logs\ponte-prova-viva-b3.txt`, `logs\oc-ponte-api-perfil.log` (ignorados pelo git).
- `C:\MarlonScripts\2.1 - Industries Flow`: `DOCS\PONTE-API-PERFIL.md` (novo, 298 linhas), `RESUMO-1-PAGINA.md` (+ bloco Fase B3 e data), `REGRAS.md` (+ 1 linha em "Canal e papéis" e data). Sem remoto.
- `C:\MarlonScripts\2.3 - Fiscal`: só `log\industries-flow.jsonl` e `relatorios\<veredito>.md` (escritos pelos scripts; commit do gestor após o fechamento). `scripts\` intocado.
- Fora de repo (gitignored): `C:\Users\Marlon\AppData\Local\hermes\profiles\<perfil>\.env` dos 10 perfis (uma linha `API_SERVER_KEY=` acrescentada em cada: `jessica-p03`, `techfinder-p04`, `painel-p05`, `ctm-p06`, `pdf-tts`, `matematico`, `filefuse`, `researcher`, `macrohard-p16`, `plusplus-p17`) e `C:\MarlonScripts\2-Gestor\.scratch\ponte-api-perfil-chaves.txt` (repasse ao DEV; 10 linhas; permissão restrita; NÃO commitado; valores nunca impressos).
- Intocados: `.env` do default, `fiscal`, `manager-developer-hermes`, `p05-painel`, `2.1\MAPA.md`, `fila-estado.json`, `espelho-muse`, crons/jobs, `SOUL.md`/`AGENTS.md` de perfil, skills.

## comandos_executados

- Estado: `python scripts\despachante.py status --projeto IF` → `pausa false`, `em_execucao []` (a IF-20261223-016 fechou 21:37 com seq 242).
- `python scripts\despachante.py registrar-ordem --projeto IF --origem "DEV via MegaMan" --decisao "2026-12-23 12:31 NMarlon (plano fluxo eficiente todo, fila posicao 20.92; pedido B3)" --descricao "..." --ator megaman` → `IF-20261223-017` (seq 244).
- `python scripts\despachante.py despachar --order IF-20261223-017 --repo 2-Gestor --repo "2.1 - Industries Flow" --repo "2.3 - Fiscal" --gestor GESTOR-IF --ator megaman` → seq 245.
- Brief: `python scripts\despachante.py brief --order IF-20261223-017 --arquivo ...\2026-12-23-if-20261223-017-ponte-api-perfil.md --ator gestor` (seq 246); `bash scripts\commit-agent.sh GESTOR-IF -m "brief: ponte API por perfil (fase B3)" -m "Ordem: IF-20261223-017" -- briefs\...` → `dd0e792`; push `origin master` 0/0.
- Delegação: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts\oc-brief.ps1 -Dir "C:/MarlonScripts/2-Gestor" -Brief <brief> -LogPath logs\oc-ponte-api-perfil.log -TimeoutSec 2400 -Detach` → exit 0; `opencode-go/subq-savant-1.4-free` indisponível (tentativa 1) → `opencode/deepseek-v4.1-flash-free` (tentativa 2).
- Verificação do gestor: `git log/show` nos dois repos; probes de auth (`probe_b3_keys.py`, sem imprimir chave); `python scripts\testes\test_ponte_api_perfil.py -v` → `Ran 10 tests in 22.578s OK`; prova viva `python scripts\ponte_api_perfil.py despachar|sincronizar|status` (ordens `TESTE-B3-ALFA`/`TESTE-B3-BETA`); consulta sqlite somente leitura nos `state.db` de researcher/matematico/default; `sha256sum logs\ponte-registro.jsonl` antes/depois de `status` (idêntico `7d8d5819…`).
- Fechamento: `relato --order IF-20261223-017 --arquivo <este> --delegacao opencode --ator megaman`; commit/push do relato; `fechar --order IF-20261223-017 --ator megaman`; adendo do veredito commit/push; commit do log/relatório em 2.3 - Fiscal.

## evidencia

- **Autorização por perfil (todos os 10, chaves nunca impressas):** própria=200 · default=401 · anon=401 em `jessica-p03`, `techfinder-p04`, `painel-p05`, `ctm-p06`, `pdf-tts`, `matematico`, `filefuse`, `researcher`, `macrohard-p16`, `plusplus-p17`; cruzada `researcher → /p/matematico` 401 e `researcher → /p/techfinder-p04` 401; `default → /p/default/v1/models` 200; `default → /v1/models` 200; `/p/nosuchprofile/v1/models` 404 `profile_unknown`; `/health` anônimo 200. `chaves lidas: 10 de 10 len ok: True`. (`API_SERVER_ENABLED` ausente nos 10.)
- **Testes automatizados (stub HTTP local; estes nomes):** `test_chave_ausente_401_e_perfil_desconhecido`, `test_contingencia_para_run_travado_sem_reenviar_ordem`, `test_contingencia_recusas_e_teto`, `test_duas_ordens_sequenciais_perfis_diferentes`, `test_fim_destrava_sincronizar_e_despacha_proxima`, `test_ordem_ja_registrada_nao_reenvia`, `test_segunda_ordem_recusada_enquanto_primeira_roda`, `test_simular_nao_faz_post_nem_grava`, `test_status_somente_leitura_e_json_valido`, `test_travamento_por_inatividade` → `Ran 10 tests in 22.578s` · `OK` (minha execução; executor: `Ran 10 tests in 21.790s OK`).
- **Prova viva (trechos reais, log em `2-Gestor\logs\ponte-prova-viva-b3.txt`):**
  - `22:13:50 despachar ALFA (researcher P-13)` → `despacho ok order=TESTE-B3-ALFA perfil=researcher run_id=run_efaf70a80fe145679ce8afefc62aaa14 session_id=run_efaf70a80fe145679ce8afefc62aaa14 status=queued` (exit 0)
  - `22:13:52 despachar BETA (matematico P-11)` → `skip: ordem-em-andamento TESTE-B3-ALFA status=running` (exit 2)
  - `22:14:18 sincronizar` → `fim order=TESTE-B3-ALFA status=completed duracao_s=27`; `GET /p/researcher/v1/runs/run_efaf…` → `status=completed output=ALFA-7741-OK usage={"input_tokens": 25853, "output_tokens": 53, "total_tokens": 25906}`
  - `22:14:41 despachar BETA` → `despacho ok order=TESTE-B3-BETA perfil=matematico run_id=run_60724d32e297499fbffaf14edcd27fa6 session_id=run_60724d32e297499fbffaf14edcd27fa6 status=queued` (exit 0)
  - `22:15:02 sincronizar` → `fim order=TESTE-B3-BETA status=completed duracao_s=21`; `GET /p/matematico/v1/runs/run_6072…` → `output=BETA-3392-OK usage={"input_tokens": 12650, "output_tokens": 92, "total_tokens": 12742}`
  - **Isolamento (sqlite somente leitura):** `researcher` sessão `run_efaf…` `source=api_server`, 3 msgs, contém ALFA (2), **não** contém BETA (0); `matematico` sessão `run_6072…` `source=api_server`, 3 msgs, assistente `BETA-3392-OK` (sem ALFA na resposta; o prompt do teste cita ALFA como pergunta), contém BETA (2); `default` `state.db` não tem nenhuma das duas sessões.
  - **Registro (`logs\ponte-registro.jsonl`):** 4 linhas — `despacho` (ALFA, researcher, P-13, run_efaf…, input_sha256 `84b6953d…`), `fim` (completed, 27 s), `despacho` (BETA, matematico, P-11, run_6072…, sha `2d50ac68…`), `fim` (completed, 21 s). `status` é somente leitura (sha do registro igual antes/depois `7d8d5819…`).
- **Commits (trailer `Ordem: IF-20261223-017` em linha própria):** `2-Gestor` `eab37b6` OPENCODE-WORKSPACE (`scripts/ponte_api_perfil.py`, `scripts/testes/test_ponte_api_perfil.py`, `DOCS/07-GESTORES.md`), `dd0e792` GESTOR-IF (brief), + commits do relato/adendo; `2.1` `3e940cb` OPENCODE-WORKSPACE (`DOCS/PONTE-API-PERFIL.md`, `RESUMO-1-PAGINA.md`, `REGRAS.md`, sem remoto). Varredura: 0 valores 64-hex nos diffs commitados; `API_SERVER_ENABLED` ausente nos 10 `.env`.
- **Docs:** `git show --stat` de `eab37b6` (3 arquivos, +1590) e `3e940cb` (3 arquivos, +312/-2); contrato com as 5 partes (o que a API permite, contrato do MegaMan, registro/uma por vez/travamento/contingência, contingência mantida, limites).

## nao_testado

- **`contingencia` ao vivo:** só nos testes com stub (parar run antigo, criar sessão nova no perfil, nota diferente da ordem, teto 2). Não provoquei travamento real para exercitá-la ao vivo.
- **URL tailnet** `https://marlon-dell-pc.tail6ded59.ts.net:10000/p/<perfil>/...` não exercitada (probes só em `127.0.0.1:8642`).
- **`hermes peer`** (dm/run/status/stop, peer por perfil) documentado a partir da fonte/docs oficiais; não exercitado ao vivo.
- **MegaMan chamando `/p/<perfil>/...` direto:** o contrato está pronto; ele ainda não foi ligado (a prova viva foi pelo dispatcher local). O servidor aceita runs concorrentes — a trava uma-por-vez fora do dispatcher é disciplina/regra (fila do MegaMan/despachante), não do servidor.
- **Recarga a quente** do `.env` foi medida por GET autenticado pós-append (200) sem reiniciar o gateway; não testada após restart do gateway (o gateway não foi reiniciado).
- `icacls` do arquivo de chaves aplicado, não testado com outro usuário do Windows. `--limite-min 20` não calibrado em ordem longa real (limiar operacional; falso positivo é possível).

## riscos

- **Entrega das 10 chaves ao MegaMan:** estão nos `.env` dos perfis e no repasse local `2-Gestor\.scratch\ponte-api-perfil-chaves.txt` (gitignored, 600). O DEV precisa passar cada chave ao cofre do MegaMan; se o `.scratch\` for limpo antes, a chave continua só no `.env` do perfil (fonte de verdade). Nenhum valor foi para brief/relato/log/commit/doc.
- **Duas sessões de teste** ficaram nos `state.db` de `researcher` e `matematico` (ids `run_efaf70a80fe145679ce8afefc62aaa14` e `run_60724d32e297499fbffaf14edcd27fa6`, source `api_server`, título "TESTE TECNICO DA PONTE (Fase B3 …)") como evidência; podem ser apagadas quando o DEV quiser (não apaguei para preservar a prova).
- Trava uma-ordem-por-vez depende do dispatcher + regras da fila; se o MegaMan chamar a API direto e em paralelo, o servidor aceita (`max_concurrent_runs: 10`).
- O registro do dispatcher é local e ignorado pelo git; o registro oficial continua despachante/fila do MegaMan (o dispatcher não consulta o fiscal).
- `--limite-min 20` pode marcar `travada` em ordem longa com ferramenta silenciosa (só aponta; `contingencia` exige ação explícita).
- `fiscal` e `manager-developer-hermes` sem chave própria: `/p/fiscal/...` e `/p/manager-developer-hermes/...` respondem 401 (por desenho).

## proximo_passo

- DEV: entregar as 10 chaves ao cofre do MegaMan (fonte: `.scratch\ponte-api-perfil-chaves.txt` ou os `.env` dos perfis) e decidir o momento de o MegaMan passar a despachar direto por `/p/<perfil>/...` conforme `2.1 - Industries Flow\DOCS\PONTE-API-PERFIL.md` (ou via `hermes peer` com um peer por perfil). Com a prova viva feita, o MegaMan pode aposentar a sessão-ponte nova por ordem para ordens de projeto (mantendo-a como contingência).
- Divergência/decisão do DEV: as sessões de teste nos perfis `researcher`/`matematico` (apagar ou manter); se quiser `--limite-min` diferente de 20.

## Delegacao

- **OpenCode** (`OPENCODE-WORKSPACE`, sessão `ses_d5a720ed6ffey4NmutPGZn7uiG`, modelo `opencode/deepseek-v4.1-flash-free` na tentativa 2 porque `opencode-go/subq-savant-1.4-free` estava indisponível; log `2-Gestor\logs\oc-ponte-api-perfil.log`, exit 0): provisionou as 10 chaves nos `.env` dos perfis (sem imprimir; repasse em `.scratch`), implementou `scripts\ponte_api_perfil.py` e os 10 testes, rodou a suíte, escreveu `DOCS\PONTE-API-PERFIL.md` e as linhas em `RESUMO-1-PAGINA.md`/`REGRAS.md`/`07-GESTORES.md`, e commitou em `2-Gestor` (`eab37b6`) e `2.1` (`3e940cb`).
- **GESTOR-IF (esta sessão):** investigou a fonte instalada e mediu os probes de auth (evidência), registrou/despachou a ordem, escreveu o brief e o commitou, delegou ao OpenCode, **verificou na fonte** (releu script/testes/docs, rodou os 10 testes de novo, mediu a matriz de auth, fez a prova viva das 2 ordens com o dispatcher, conferiu o `state.db` dos perfis, o registro e os commits/trailers), escreveu este relato, registra e fecha no despachante e registra o veredito no adendo.
- **Não delegado e por quê:** brief, registro/despacho no despachante, verificação independente, prova viva controlada, relato, fechamento e adendo do veredito ficam com o gestor (regra do fluxo: relatório do executor é hipótese; verificação e registro são do gestor/fiscal). Nenhum código foi escrito pelo gestor; nenhum `SOUL.md`/`AGENTS.md` de perfil foi tocado.

## Onde está registrado

- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` (eventos `IF-20261223-017`: ordem seq 244, despacho seq 245, brief seq 246; fechamento/veredito depois)
- Brief: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-017-ponte-api-perfil.md`
- Relato: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-017-ponte-api-perfil-relatorio.md` (este)
- Contrato: `C:\MarlonScripts\2.1 - Industries Flow\DOCS\PONTE-API-PERFIL.md`; resumo/regras: `2.1 - Industries Flow\RESUMO-1-PAGINA.md`, `2.1 - Industries Flow\REGRAS.md`, `2-Gestor\DOCS\07-GESTORES.md`
- Dispatcher/testes: `C:\MarlonScripts\2-Gestor\scripts\ponte_api_perfil.py`, `C:\MarlonScripts\2-Gestor\scripts\testes\test_ponte_api_perfil.py`
- Registro da ponte (local, ignorado): `C:\MarlonScripts\2-Gestor\logs\ponte-registro.jsonl`; prova viva: `C:\MarlonScripts\2-Gestor\logs\ponte-prova-viva-b3.txt`; log do executor: `C:\MarlonScripts\2-Gestor\logs\oc-ponte-api-perfil.log`
- Repasse das chaves (segredo, fora de repo): `C:\MarlonScripts\2-Gestor\.scratch\ponte-api-perfil-chaves.txt`
