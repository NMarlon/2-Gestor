# IF-20261225-007 — Fase 1: motor em sombra (estado + claim) e teto 120 configurável (brief)

- **order_id:** IF-20261225-007
- **Projeto:** IF · **Origem:** DEV via MegaMan — 2026-12-25 17:40 ("Eu mesmo rodo, mas já pode seguir com todas as outras fases né? O que mais falta?"); autorização para seguir Fases 1–6; aceitação da Fase 0 registrada (IF-20261225-006, veredito seq 488 `sem_achado`, fechamento 486).
- **Repos do despacho (bases no despacho):**
  - `C:\MarlonScripts\2-Gestor` — base `d8f0b37…` (origin/master, 6 commits locais à frente — push pendente do NMarlon)
  - `C:\MarlonScripts\2.1 - Industries Flow` — base `5f19db4…` (origin/master, 1 commit local à frente — push pendente)
  - `C:\MarlonScripts\2.3 - Fiscal` — base `5a536fe…` (sem remoto)
- **Executor:** OpenCode (`oc-brief.ps1`, identidade `OPENCODE-WORKSPACE`; todo commit leva `Ordem: IF-20261225-007` em linha própria). **Sem push.**
- **Teto:** exceção 120% dez/2026 (ledger seq 481); teto lido em 16:50 BRT: 22%, projeção 60%, `gatilho=false`.

## PALAVRAS DO NMARLON (literal, 2026-12-25 17:40 — regra 3)

- "Eu mesmo rodo, mas já pode seguir com todas as outras fases né? O que mais falta?"
- (contexto aprovado em 16:44, vale para esta fase) "6. Confirmo, se entendi bem, não vai ficar criando nova sessão pra um tal "limite de token" por sessão, isso?"; "5. teto "fixo", 120%, é só por esse mês... Depois no próximo mês, volta ao default 90% de limite do OpenCode Go"; "Outra coisa, Fique atento às contradições... atualize as docs com as novas regras assim que for atualizar, ok? (IMPORTANTE, regra pra TI e TODAS as IA's, não esqueça disso)".

## Contexto já verificado (NÃO re-investigue)

- Fase 0 entregue: `motor/ESPEC.md` (contrato), `motor/testes/test_fase1_vermelhos.py` com 3 testes `@unittest.expectedFailure` que definem o contrato desta fase; `motor/ferramentas/{replay_ledger.py,linha_base.py}`.
- `fiscal_lib.calcular_teto` tem `90.0` fixo nas linhas 490 e 506 e não aceita `teto_pct` (os 3 testes falham por isso). `fiscal.py` chama `fl.calcular_teto` em 3 pontos (1207, 1994, 2287) e copia chaves do teto para o veredito em ~2040; `cmd_teto` imprime e serializa.
- `2-Gestor/scripts/certificacao_eficiencia.py` tem `TETO_MENSAL_PCT = 90` (linha 47), usado em 893 e 1347.
- A exceção TETO seq 481 (120%) já existe no ledger; o código continua calculando com 90 e a exceção apenas anula o achado TETO. Esta fase faz o cálculo refletir 120% até `2027-01-01T02:59:59Z` e voltar a 90 sozinho depois.
- Estado atual: `python -m unittest discover -s motor/testes -p "test_fase1_vermelhos.py" -v` → `OK (expected failures=3)`; `fiscal.py teto --json` → `teto` com media 3.5789 e sem chave `teto_pct`.

## Escopo único

### 1. `2.1 - Industries Flow/motor/estado.py` (novo) e `motor/claim.py` (novo) e `motor/__init__.py` (novo)

Implementar o que o contrato da Fase 0 pede (apêndice: `motor/ESPEC.md` §§3–8), mínimo e sem despacho:
- `estado.inicializar(db_path)`: cria SQLite em WAL com tabelas mínimas `orders(order_id TEXT PK, projeto TEXT, estado TEXT, gate TEXT, retomar_para TEXT, tentativas INTEGER DEFAULT 0, criado_em TEXT, atualizado_em TEXT)`, `lane(id INTEGER PK CHECK(id=1), order_id TEXT, lease_ate TEXT, heartbeat_em TEXT)`, `transicoes(seq INTEGER PK AUTOINCREMENT, ts TEXT, order_id TEXT, de TEXT, para TEXT, ator TEXT, motivo TEXT, dados_sha256 TEXT, hash TEXT, hash_anterior TEXT)`, `eventos_vistos(event_id TEXT PK, ts_visto TEXT)`; idempotente (rodar 2x não quebra).
- `estado.criar_ordem(db_path, order_id, projeto="IF", estado="APROVADA", gate=None)`: insere a ordem (recusa duplicada); `estado.snapshot(db_path)`: devolve **exatamente** as chaves `{gerado_em, heartbeat_em, ordem_ativa, fila, pausas, teto, ociosidade, nao_medido}` (nada a mais, nada a menos); `nao_medido` é lista (com DB vazio, ao menos os motivos de heartbeat/teto/ociosidade não medidos); valores desconhecidos em `null`, nunca omitidos; `heartbeat_em` é timestamp UTC do último heartbeat conhecido (na ausência do daemon, o instante da leitura).
- `claim.reivindicar(db_path, order_id, agora=None)` → devolve `{"resultado":"aceita", "tentativa":N, "lease_ate": "..."}` ou `{"resultado":"recusada", "motivo": "..."}`. Regras: transação `BEGIN IMMEDIATE`; só aceita ordem em `APROVADA` e vaga livre na `lane`; na mesma transação: ordem → `DESPACHANDO`, `tentativas+1`, `lane` com order_id/lease_ate (agora+5 min)/heartbeat_em, linha em `transicoes` (`de=APROVADA`, `para=DESPACHANDO`, `ator=despachante`, `motivo=claim`), commit. Segunda chamada para a mesma ordem recusa (estado não é APROVADA e vaga ocupada). Precisa ser atômico sob dois processos (SQLite faz o lock; `busy_timeout`).
- `motor/__init__.py`: docstring e nada de IA.

### 2. Testes (mudar o vermelho para verde, sem mexer nas asserts)

- `git mv motor/testes/test_fase1_vermelhos.py motor/testes/test_fase1_contrato.py`; remover os 3 `@unittest.expectedFailure`; atualizar o docstring. AS ASSERTS DOS 3 TESTES NÃO MUDAM.
- Acrescentar `test_teto_vigente_expira`: com `fiscal_lib.ler_teto_vigente(cfg, agora)` num `teto-vigente.json` temporário (`teto_pct=120`, `ate=2027-01-01T02:59:59Z`): em `2026-12-26T12:00:00Z` → 120.0; em `2027-01-02T03:00:00Z` → 90.0; arquivo ausente → 90.0.
- Rodar de `2.1`: `python -m unittest discover -s motor/testes -p "test_*.py" -v` → `Ran 4 tests ... OK` (0 expected failures).

### 3. Teto configurável (2.3 - Fiscal + 2-Gestor)

- `2.3 - Fiscal/scripts/fiscal_lib.py`:
  - `calcular_teto(stats_path, now, teto_pct: float = 90.0)`: substituir os `90.0` das linhas 490 e 506 por `teto_pct`; incluir `"teto_pct": round(float(teto_pct), 4)` no retorno.
  - `ler_teto_vigente(config_path, now) -> float`: lê JSON `{"teto_pct": N, "ate": "ISO"}`; devolve `teto_pct` se `now <= ate`, senão `90.0`; arquivo ausente/inválido/campos ruins → `90.0` (nunca levanta exceção).
- `2.3 - Fiscal/scripts/fiscal.py`: constante `TETO_CONFIG = Path(__file__).resolve().parent.parent / "estado" / "teto-vigente.json"`; nos 3 call sites de `calcular_teto`, passar `teto_pct=fl.ler_teto_vigente(TETO_CONFIG, now_dt)`; no veredito, incluir `teto_pct` entre as chaves copiadas de `teto` (~linha 2040); no `cmd_teto` o dict já sai com `teto_pct` e o texto pode mostrar `teto_pct=...`.
- `2.3 - Fiscal/estado/teto-vigente.json` (novo): `{"teto_pct": 120, "ate": "2027-01-01T02:59:59Z", "aprovado_por": "NMarlon (DEV), 2026-12-25 16:44", "motivo": "Teto de 120% neste mes (excecao ledger seq 481); volta ao default 90 em 2027-01-01."}`.
- `2-Gestor/scripts/certificacao_eficiencia.py`: trocar o uso de `TETO_MENSAL_PCT` (linhas 893 e 1347) por uma função local `teto_mensal_pct(now)` que lê `C:/MarlonScripts/2.3 - Fiscal/estado/teto-vigente.json` (mesma regra de expiração; fallback 90), mantendo a mensagem "teto mensal {pct} pp".
- `2.1 - Industries Flow/DOCS/CERTIFICACAO-EFICIENCIA.md`: atualizar a frase do `TETO_MENSAL_PCT=90` para dizer que o teto vigente vem de `2.3 - Fiscal/estado/teto-vigente.json` (120% até 2027-01-01; fallback 90), conforme a Fase 1 (IF-20261225-007).

### 4. Rodar e colar

- `python -m unittest discover -s motor/testes -p "test_*.py" -v` (de 2.1)
- `python -c "from motor import estado, claim; import tempfile, pathlib; d=pathlib.Path(tempfile.mkdtemp())/'f.db'; estado.inicializar(d); estado.criar_ordem(d,'IF-X','IF'); print(claim.reivindicar(d,'IF-X')); print(claim.reivindicar(d,'IF-X'))"`
- `python fiscal.py teto --json` (de 2.3/scripts) — esperado `teto_pct=120`, media ≈ 5.1579 (com 22% e 19 dias), `gatilho=false`
- `python fiscal.py teto --json --now 2027-01-02T03:00:00Z` — esperado `teto_pct=90`
- `python scripts/certificacao_eficiencia.py --help` (de 2-Gestor) — não quebrar
- `git status --short` dos 3 repos; `git log -1 --format="%h %an %s%n%b"` por repo.

## Proibido

- Tocar em `despachante.py`, `cron-disparar.py`, `vigia_despacho.py`, `ponte_api_perfil.py`, `oc-brief.ps1`; editar o JSONL do Fiscal; commitar `estado/modelos-*` ou `relatorios/` ou `log/industries-flow.jsonl` (mudanças de runtime de outras ordens — NÃO commitar); tocar no diário, brief, relato; push; rede; segredos; `git add -A`/`commit -a`/`--amend`/`rebase`; alterar asserts dos 3 testes; criar sessão/`hermes -p`.
- Se algo divergir, parar o item e relatar a saída.

## Critério de aceite (verificável)

1. `motor/testes/test_fase1_contrato.py` com 4 testes, sem `expectedFailure`; `Ran 4 tests ... OK`.
2. `fiscal.py teto --json` → `teto_pct=120.0`, `media_permitida_pp_dia≈5.1579`, `gatilho=false`; com `--now 2027-01-02T03:00:00Z` → `teto_pct=90.0`.
3. `certificacao_eficiencia.py --help` roda (exit 0) e não usa mais o literal 90 no cálculo (usa `teto_mensal_pct`).
4. Docs: frase de `CERTIFICACAO-EFICIENCIA.md` atualizada.
5. Commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261225-007` nos 3 repos: 2.1 (`motor/estado.py`, `motor/claim.py`, `motor/__init__.py`, `motor/testes/test_fase1_contrato.py`, remoção do antigo), 2.3 (`scripts/fiscal_lib.py`, `scripts/fiscal.py`, `estado/teto-vigente.json`), 2-Gestor (`scripts/certificacao_eficiencia.py`). Nenhum outro arquivo; sem push.
6. Relatar saídas literais e hashes.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados` (por repo com commit), `comandos_executados`, `evidencia` (colar saídas dos testes, teto 120, teto expirado 90, help), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, delegação e bloqueios.

Ordem: IF-20261225-007
