# IF-20261225-009 — Fase 2A: núcleo do despacho por evento (envelope + ponte + claim→run) (brief)

- **order_id:** IF-20261225-009 · **Projeto:** IF
- **Origem:** DEV via MegaMan 17:40 (seguir Fases 1–6); Fase 1 aceita (veredito 510 sem_achado na 008; 503 sem_achado na 007 após exceção F1).
- **Repo do despacho:** `C:\MarlonScripts\2.1 - Industries Flow` (base `0799441…`; origin/master).
- **Executor:** OpenCode, `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261225-009`; sem push.
- **Escopo desta ordem:** só o NÚCLEO do despacho por evento, com testes e `--uma-vez`/`--simular`. Ficam para a Fase 2B (ordem seguinte): loop `--loop`, wake HTTP, pythonw, tray, Task Scheduler, watchdog, ativação.

## PALAVRAS DO NMARLON (literal)

"Eu mesmo rodo, mas já pode seguir com todas as outras fases né? O que mais falta?" (17:40). Vale também: "6. Confirmo, se entendi bem, não vai ficar criando nova sessão pra um tal "limite de token" por sessão, isso?" e "Outra coisa, Fique atento às contradições... atualize as docs com as novas regras assim que for atualizar, ok? (IMPORTANTE, regra pra TI e TODAS as IA's, não esqueça disso)".

## Contexto já verificado (NÃO re-investigue)

- Já existem: `motor/estado.py` (`inicializar`, `criar_ordem`, `snapshot`), `motor/claim.py` (`reivindicar(db, order_id, agora=None)` → aceita/recusada), `motor/ESPEC.md` (§8 despacho, §9 sessões, §10 envelope, §7 gatilhos), `motor/testes/test_fase1_contrato.py` (4 testes), `motor/testes/test_fase1_vermelhos.py` não existe mais (renomeado).
- `2-Gestor/scripts/ponte_api_perfil.py` tem o que precisa e NÃO deve ser alterado: `ler_chave_perfil(hermes_home, perfil) -> str`; `resolver_sessao_persistente(base_url, perfil, chave, timeout) -> str` (GET `/p/<perfil>/api/sessions?title=Gestor&limit=10`, cria com POST se não houver; título `TITULO_SESSAO="Gestor"`); `http_json("POST", url_base(base_url, perfil, "v1/runs"), chave=..., corpo={"input": texto, "session_id": sid}, cabecalhos={"Idempotency-Key": chave_idem}, timeout=...)` devolve objeto com `.status` e `.dados`; `get_run(base_url, perfil, chave, run_id, timeout) -> dict`.
- O gateway é `http://127.0.0.1:8642`; perfis em `%LOCALAPPDATA%/hermes/profiles/<perfil>`; chave por perfil via `ler_chave_perfil` (nunca imprimir).
- Ledger fiscal: `C:/MarlonScripts/2.3 - Fiscal/log/industries-flow.jsonl`. Eventos relevantes: `ordem` (order_id, projeto, fila="aprovada", origem, decisao_em, descricao, gate?), `despacho` (order_id), `fechamento` (order_id), `veredito` (projeto, pausa bool, seq), `retomada` (projeto, seq), `excecao`, `falha_push`.
- `2.3/scripts/despachante.py despachar --order X --repo R [--repo R...] --gestor GESTOR-IF --ator megaman` grava o evento `despacho` (bases atuais) e recusa se o projeto está pausado ou se há ordem em execução. O daemon deve chamá-lo (subprocesso) para registrar o despacho; não reimplementar a escrita do ledger.
- Nesta ordem, **não** ativar nada: nada roda em background; `--simular` não pode chamar a API nem gravar evento.

## Escopo único

Criar em `2.1 - Industries Flow/motor/`:

1. **`projetos.json`** — registro mínimo: `{"IF": {"perfil": "default", "gestor": "GESTOR-IF", "sessao_titulo": "Gestor", "repos": ["C:/MarlonScripts/2-Gestor", "C:/MarlonScripts/2.1 - Industries Flow", "C:/MarlonScripts/2.3 - Fiscal"]}}`.
2. **`config.py`** — constantes: `BASE_URL="http://127.0.0.1:8642"`, `HERMES_HOME` (default `%LOCALAPPDATA%/hermes`), `LOG_FISCAL="C:/MarlonScripts/2.3 - Fiscal/log/industries-flow.jsonl"`, `FISCAL_PY="C:/MarlonScripts/2.3 - Fiscal/scripts/fiscal.py"`, `DESPACHANTE_PY="C:/MarlonScripts/2.3 - Fiscal/scripts/despachante.py"`, `PONTE_PY="C:/MarlonScripts/2-Gestor/scripts/ponte_api_perfil.py"`, timeout padrão 30 s; helper `agora_local()` (America/Sao_Paulo) e `e_domingo(dt)`.
3. **`ledger.py`** — leitura somente: `ler_eventos(log_path)`, `ordens_registradas(eventos)` (dict por order_id com `projeto, fila, gate, origem, decisao_em, descricao, seq, ts`), `ordem_aberta(eventos)` (despacho sem fechamento → order_id ou None), `projeto_pausado(eventos, projeto)` (último veredito pausa=True sem retomada posterior → (bool, seq)), `despacho_existe(eventos, order_id)`.
4. **`envelope.py`** — `montar_envelope(ordem: dict, projeto_cfg: dict) -> str`: ≤ 2048 **bytes** UTF-8; inclui: `order_id`, projeto, perfil, "PRIMEIRO COMANDO: python motor/checar.py --order <id>", resumo da descrição (≤ 400 chars), caminho do ledger/ordem, e **sempre** o bloco `PALAVRAS DO NMARLON (literal):` com `decisao_em` (verbatim, truncando só se estourar o limite — e nesse caso cortar a descrição primeiro); se vazio, escrever `(nao registradas nesta ordem)`. Função `validar_envelope(texto) -> None` que levanta erro se > 2048 bytes ou sem o bloco. `envelope.py` não chama rede.
5. **`ponte.py`** — carrega `ponte_api_perfil.py` via importlib (caminho de `config.PONTE_PY`) e expõe: `chave(perfil)`, `resolver_sessao(perfil) -> str`, `enviar_run(perfil, session_id, texto, idem_key) -> dict` (status, run_id, session_id; POST com `session_id` e `Idempotency-Key`), `obter_status(perfil, run_id) -> str`. Sem imprimir chave; levanta erro claro em HTTP != 2xx.
6. **`estado.py`** — acrescentar (sem mexer no que existe): `transitar(db_path, order_id, para, ator, motivo, ts=None)` (valida estado atual ≠ terminal; atualiza orders + journal `transicoes`), `gravar_run(db_path, order_id, tentativa, run_id, session_id, perfil, status, ts)` (tabela `runs`), `liberar_lane(db_path, order_id)` para rollback, e `listar_ordens(db_path)`.
7. **`despachante.py`** — `python -m motor.despachante --uma-vez [--simular] [--db PATH] [--log PATH] [--agora ISO]`:
   - `sincronizar(db, log_path)`: para cada `ordem` do ledger ausente no DB, `estado.criar_ordem` (APROVADA; BLOQUEADA se gate).
   - `motivo_para_nao_despachar(db, log_path, agora)`: devolve `None` ou string: "domingo" (domingo local), "ordem em execucao: <id>" (ledger), "projeto pausado: seq N" (ledger), "teto" (chama `fiscal.py teto --json` por subprocesso, `gatilho==true` → bloqueia; erro/timeout → "teto desconhecido" e bloqueia), "sem ordem aprovada".
   - `executar_uma_vez(...)`: sincroniza; checa motivos; escolhe a primeira APROVADA (menor seq de `ordem`); `claim.reivindicar`; resolve sessão (ponte); monta envelope; envia run; se falha antes de aceite → `liberar_lane` + volta para APROVADA + motivo; se aceite → `transitar` para PLANEJANDO, `gravar_run`, e chama `despachante.py despachar --order ... --repo ... (todos do registry) --gestor <gestor> --ator megaman` (se esse registro falhar, reporta erro mas NÃO reenvia o run); imprime JSON `{"resultado":"despachou"|"nada"|"recusado", "order_id", "run_id", "session_id", "motivo"}`.
   - `--simular`: faz tudo até antes do claim/POST/registro (mostra ordem escolhida e envelope, sem chamar API nem escrever ledger/DB).
   - **Injeção para teste**: `executar_uma_vez(..., api=None, registrar=None)` onde `api` é objeto com `resolver_sessao(perfil)`, `enviar_run(...)`, `obter_status(...)` e `registrar` é callable(order_id, config) -> None; default = ponte/real/`despachante.py`.
8. **`testes/test_fase2_despacho.py`** — unittest, sem rede, sem subprocesso real; usa ledger temporário (JSONL mínimo com eventos `ordem`) e DB temporário:
   - `test_envelope_limite_e_palavras`: ≤2048 bytes; contém "PALAVRAS DO NMARLON (literal):" e a decisão literal; >2048 estoura erro.
   - `test_uma_vez_despacha_e_nao_duplica`: 1 ordem aprovada; api fake (resolve "s1", enviar devolve run "r1", obter "running"), registrar fake conta; 1ª chamada → `despachou`, estado PLANEJANDO, run gravado, registrar chamado 1x com os repos do registry; 2ª chamada → `nada`/motivo "ordem em execucao: ..." e enviar continua 1x.
   - `test_domingo_bloqueia`: `agora` num domingo (ex.: `2026-12-27T12:00:00-03:00`) → motivo "domingo", sem enviar.
   - `test_pausa_bloqueia_e_retomada_libera`: ledger com veredito pausa=true → motivo "projeto pausado"; com `retomada` depois → elegível.
   - `test_falha_antes_do_aceite_volta_para_aprovada`: `enviar_run` levanta exceção → estado APROVADA, lane liberada, motivo; registrar não chamado.
   - `test_teto_gatilho_bloqueia`: api de teto fake devolvendo `{"gatilho": true}` via parâmetro `teto_fn` → bloqueia "teto".
   Rodar: `python -m unittest discover -s motor/testes -p "test_*.py" -v` (de 2.1) → 4 antigos + 6 novos = `Ran 10 tests ... OK`.
9. **`motor/README.md`** e **`motor/ESPEC.md`**: acrescentar 3–5 linhas sobre a Fase 2A (arquivos novos, `--uma-vez/--simular`, que loop/wake/tray ficam na 2B) — sem reescrever o resto.

## Proibido

Alterar `estado.py`/`claim.py` além do acrescentado (os 4 testes da Fase 1 continuam passando); tocar `ponte_api_perfil.py`, `fiscal.py`, `fiscal_lib.py`, `despachante.py`, cron/vigia; chamar a API real do gateway nos testes; instalar tarefa/tray/loop; usar `git add -A`/`commit -a`; push; segredos; commitar estado/`__pycache__`.

## Critério de aceite

1. `python -m unittest discover -s motor/testes -p "test_*.py" -v` → `Ran 10 tests ... OK`.
2. `python -m motor.despachante --uma-vez --simular` (de 2.1) → `nada`/motivo coerente, sem gravar nada e sem chamar API (o ledger real hoje não tem ordem pendente; colar saída).
3. `python -c "from motor import envelope, ledger, ponte, despachante, config"` importa sem rede.
4. Commit `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261225-009` em 2.1, só com `motor/**` (exceto estado runtime) e README/ESPEC.
5. Colar `git show --stat` e saídas.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, delegação, bloqueios.

Ordem: IF-20261225-009
