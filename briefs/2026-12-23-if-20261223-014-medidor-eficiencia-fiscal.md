# Brief · IF-20261223-014 · Fase B1: medidor de eficiência no Fiscal (script determinístico, zero token)

**order_id:** `IF-20261223-014`
**Origem:** DEV via MegaMan (aprovado pelo NMarlon em 2026-12-23 12:31; plano `plano-fluxo-eficiente-2026-12-23.md`, Fase B1, fila posição 20.9)
**Executor:** OpenCode (`OPENCODE-WORKSPACE`)
**Gestor:** GESTOR-IF (workspace `2-Gestor`)
**Repos despachados (base já gravada no despacho):**
- `C:\MarlonScripts\2.3 - Fiscal` (código do medidor; repo SEM remoto)
- `C:\MarlonScripts\Site TechFinder Servicos` (envio e exibição no Painel; remoto GitHub)
- `C:\MarlonScripts\2.1 - Industries Flow` (resumo de 1 página; repo SEM remoto)
- `C:\MarlonScripts\2-Gestor` (brief e relato do gestor; `origin` GitHub — o executor não precisa commitar aqui)

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- O Fiscal é script determinístico Python 3.11 stdlib, sem IA e sem rede (`C:\MarlonScripts\2.3 - Fiscal`). O log `log\industries-flow.jsonl` é append-only com cadeia de hashes (`DOCS\JSONL.md`) e **só scripts escrevem**: o medidor lê, nunca grava nem altera o log.
- O log já tem os eventos por ordem: `ordem` (ts, `descricao`, `projeto`, `fila`), `despacho` (`repos`, `gestor`), `brief`, `relato`, `fechamento`, `veredito` (`escopo` = order_id ou `geral`, `gravidade` em `sem_achado`/`leve`/`grave`, `achados`, `pausa`), `modelos` (por ordem: `modelo_pedido`, `modelo_usado`, `tier`, `custo_total`, `modelos_resposta` com `provider`/`model`/`tier`/`tokens_in`/`tokens_out`/`custo`, `tentativas`, `escopo_temporal`), `excecao`, `retomada`, `falha_push`. O campo do tipo é `tipo` (não `evento`).
- `scripts\fiscal.py` já tem o subcomando `resumo-modelos` (função `resumo_modelos`, `linha_resumo`, `cmd_resumo_modelos`) com o padrão de `montar_parser()`/`main()` a repetir: subparser com `add_override_args(p, suppress=True)`, `--json`, `--now`, e `main()` despachando por `args.cmd`. O parser aceita overrides (`--log`, `--relatorios-dir`, `--stats`, `--briefs-dir`) antes ou depois do subcomando.
- `scripts\fiscal_lib.py` tem `ler_eventos`, `validar_cadeia`, `parse_iso`, `now_utc`, `LOCAL_TZ`; use-os (não reimplemente hash/leitura).
- `scripts\test_fiscal.py` é a suíte canônica (`unittest`, longa: ~7 min inteira — rode só a classe nova: `python scripts\test_fiscal.py EficienciaFiscalTest`). `-k` é glob de fnmatch, não expressão booleana; um `-k` por invocação.
- `C:\MarlonScripts\Site TechFinder Servicos\scripts\sincronizar_fila_estado.py` roda a cada 5 min (tarefa Windows `IndustriesFlow-SyncEstadoPainel`) e monta o estado publicado no Painel a partir de `despachante.py status` + `log/industries-flow.jsonl`. A página PHP é `painel/industries-flow/index.php` + `lib.php` (CSP sem JS; todo texto passa por `if_e`; estado normalizado em `if_normalizar`); o schema e a exibição estão em `docs/PAINEL-INDUSTRIES-FLOW.md`. Testes do sync: `python scripts\test_sincronizar_fila_estado.py` (rápido, fixtures temp, sem rede).
- Existe PHP portátil para validar/rodar local: `C:\Users\Marlon\AppData\Local\Temp\opencode\php-portatil\php\php.exe`. `logs/test_local_e2e.py` (ignorado pelo git) mostra como subir `php -S` sobre o repo com `config.php` local temporário lendo o `.env` (nunca imprima segredo; remova o `config.php` temporário ao final).
- O relatório "das 21:30" é composto pelo MegaMan/sessão a partir dos resumos dos scripts; o medidor entrega a linha humana (para o relatório) e o JSON (`--json`, para o Painel). Não existe script gerador do relatório das 21:30 neste repo — não invente um.
- Regras vigentes que NÃO mudam (não contradiga em doc nem em código): fila única, uma ordem por vez por projeto, fiscal audita depois, correção enfileirada sem pausa, regra do rio, domingo nada roda, teto OpenCode Go, modelos grátis primeiro. O medidor só lê; não pausa, não despacha, não audita, não altera veredito. **Não antecipe B2–B5 nem a Fase C** (nada de despacho por evento, ponte/sessão, brief mínimo, auto-recuperação ou semana de certificação).
- Git: identidade de agente via `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "<assunto>" -m "Ordem: IF-20261223-014" -- <caminhos explícitos>` (rodar de dentro do repo; o script acha o toplevel). Proibidos `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`. Push: `C:\MarlonScripts\Site TechFinder Servicos` tem `origin` (use `"C:/Program Files/Git/cmd/git.exe" -C "C:/MarlonScripts/Site TechFinder Servicos" push origin master` e prove `git rev-list --left-right --count origin/master...master` = `0 0`); `2.3 - Fiscal` e `2.1 - Industries Flow` são **sem remoto** (declare assim, não invente push).

## ESCOPO (um escritor)

### A. Medidor no Fiscal — `2.3 - Fiscal\scripts\medidor_eficiencia.py` (novo) + subcomando em `fiscal.py`

Script puro stdlib, sem IA, sem rede, somente leitura do JSONL. Funções públicas:
- `montar_resumo_eficiencia(eventos: list[dict], *, projeto: str | None = None, now_dt: datetime | None = None, limite: int = 0) -> dict`
- `linha_eficiencia(resumo: dict) -> str`

Regras de cálculo (exatas):
1. **Ordens:** considere cada `order_id` que tem evento `ordem` (com `projeto` do evento). Com `--projeto P`, filtre eventos por `projeto == P`. Ordens com mesmo `order_id` têm seus eventos agrupados.
2. **Marcos por ordem** (UTC): `ts_registro` = `ordem` (primeiro); `ts_despacho` = primeiro `despacho`; `ts_brief` = primeiro `brief`; `ts_relato` = último `relato`; `ts_fechamento` = último `fechamento`. Tudo `null` se o evento não existir. `estado` = `"concluida"` se há `fechamento`, senão `"sem_fechamento"`.
3. **Tempo total:** `tempo_total_s = ts_fechamento - ts_registro` em segundos inteiros (`int(round(...))`); `null` quando `estado == "sem_fechamento"` (não estimar com "agora").
4. **Tempo morto entre ordens (por projeto):** dentro de cada `projeto`, ordene as ordens **com `ts_despacho`** por `ts_despacho` crescente. Para cada par consecutivo `(prev, next)` em que `prev` tem `ts_fechamento`: em `next` grave
   - `tempo_morto_ate_registro_s = next.ts_registro - prev.ts_fechamento` (negativo = a próxima já estava registrada na fila antes do fechamento);
   - `tempo_morto_ate_despacho_s = next.ts_despacho - prev.ts_fechamento` (tempo morto operacional do projeto; negativo = sobreposição).
   Sem `prev` fechado ou sem par, ambos `null`. Ordens de projetos diferentes nunca formam par. Ordens sem `despacho` não entram na sequência (e continuam com campos de tempo morto `null`).
5. **Tokens e modelo:** pegue o último evento `modelos` da ordem (maior `seq`). Se não houver: `modelo_pedido/modelo_usado/tier/tokens` = `null`. Se houver:
   - `modelo_pedido`, `modelo_usado`, `tier` do evento;
   - some `tokens_in`/`tokens_out` das entradas de `modelos_resposta` **como registradas** (não deduplique, não invente custo): `tokens = {"entrada": N, "saida": N, "total": N, "por_modelo": {"<provider>/<model>": {"entrada": N, "saida": N}}}` (se `provider` vazio use só `<model>`).
6. **Retrabalho:**
   - `vereditos`: eventos `veredito` com `escopo == order_id`: `{"leve": n, "grave": n, "sem_achado": n, "ultimo_seq": int|null, "gravidade_final": str|null}` (contagem dos eventos; `gravidade_final`/`ultimo_seq` do último por `seq`; `ultimo_seq`/`gravidade_final` `null` se nenhum).
   - **ordem de correção (critério objetivo):** evento `ordem` cuja `descricao`, normalizada (NFKD, sem acento, minúscula, strip), **começa com `correcao`**. Ela é ligada a cada outro `order_id` existente no log citado na `descricao` (regex `IF-\d{8}-\d{3}`). Para a ordem de origem: `correcoes_enfileiradas = [ids das ordens de correção que a citam]`; para a ordem de correção: `eh_correcao_de = [ids de origem citados]`. Demais ordens: listas vazias. Descrição que só menciona outra ordem sem começar por "Correção/Correcao" NÃO conta.
7. **Estatísticas (`totais`)**: `{"n", "min", "mediana", "media", "max"}` (segundos, `mediana` = `statistics.median`, `media` arredondada a 1 casa; `n=0` → todos os valores `null`). Bloco `tempo_morto_ate_despacho_s` ganha `"negativos": n` (quantos < 0).
8. **JSON de saída** (chaves nesta estrutura; `--limite N` (default 0 = todas) limita só a lista `ordens` às N mais recentes por `ts_registro`, em ordem **decrescente** de registro; `totais` sempre sobre todas):
```json
{
  "gerado_em": "2026-12-23T22:20:00Z",
  "fonte": "log/industries-flow.jsonl",
  "cadeia_valida": true,
  "filtro": {"projeto": null, "limite": 0},
  "totais": {
    "ordens": 28, "concluidas": 26, "sem_fechamento": 2,
    "tempo_total_s": {"n": 26, "min": 0, "mediana": 0, "media": 0.0, "max": 0},
    "tempo_morto_ate_registro_s": {"n": 0, "min": null, "mediana": null, "media": null, "max": null},
    "tempo_morto_ate_despacho_s": {"n": 0, "min": null, "mediana": null, "media": null, "max": null, "negativos": 0},
    "tokens": {"entrada": 0, "saida": 0, "total": 0,
               "por_tier": {"free": 0, "deepseek_free": 0, "pago_flash": 0, "pago_outro": 0},
               "por_modelo": {"opencode-go/subq-savant-1.4-free": {"tier": "free", "entrada": 0, "saida": 0}}},
    "ordens_com_modelos": 0,
    "vereditos": {"leve": 0, "grave": 0, "sem_achado": 0, "ordens_com_leve": 0, "ordens_com_grave": 0},
    "correcoes_enfileiradas": 0
  },
  "ordens": [
    {
      "order_id": "IF-...", "projeto": "IF", "estado": "concluida",
      "ts_registro": "...Z", "ts_despacho": "...Z", "ts_brief": "...Z", "ts_relato": "...Z", "ts_fechamento": "...Z",
      "tempo_total_s": 0,
      "tempo_morto_ate_registro_s": null, "tempo_morto_ate_despacho_s": null,
      "modelo_pedido": null, "modelo_usado": null, "tier": null,
      "tokens": {"entrada": 0, "saida": 0, "total": 0, "por_modelo": {}},
      "vereditos": {"leve": 0, "grave": 0, "sem_achado": 0, "ultimo_seq": null, "gravidade_final": null},
      "correcoes_enfileiradas": [], "eh_correcao_de": []
    }
  ],
  "nao_medido": ["..."]
}
```
   `cadeia_valida` = `not fl.validar_cadeia(eventos)`. `tokens.por_tier`/`totais.vereditos`/`totais.correcoes_enfileiradas` agregam ordens filtradas; `totais.vereditos.ordens_com_leve/grave` = ordens distintas com ≥1 evento leve/grave; `correcoes_enfileiradas` = total de ordens de correção detectadas. `tokens.por_modelo` no topo idem soma; `por_tier` usa as chaves `free`, `deepseek_free`, `pago_flash`, `pago_outro` (zeros quando ausente).
9. **`nao_medido` (declarar explicitamente, sempre presente; acrescente a contagem dinâmica de ordens sem fechamento quando houver):**
   - tokens/custo por ordem: o evento `modelos` registra respostas coletadas na janela da ordem (inclui sessões Hermes sem filtro de ordem e repete respostas entre ordens); o medidor soma o registrado e não deduplica nem atribui custo exato por ordem;
   - causa do tempo morto: o log não registra por que o intervalo existiu (ausência/decisão do DEV, pausa, domingo, janela ou falha); o intervalo é medido, a causa não;
   - tempo dentro da execução: o log só marca ordem, despacho, brief, relato e fechamento; não há tempo por etapa nem iterações do executor;
   - retrabalho: só conta ordem de correção cuja descrição começa em Correção/Correcao e cita o order_id de origem; correção registrada de outro jeito não é contada; vereditos leve/grave contam eventos do log, inclusive reauditorias;
   - tempo parado no fim da fila (pendente aprovada sem próxima ordem despachada) não entra no tempo morto entre ordens; para isso existe `despachante.py ociosidade`;
   - tempo morto é por projeto (uma ordem por vez): ordens de projetos diferentes rodam em paralelo e não formam par entre si;
   - custo em créditos/R$ e a quota do teto não são calculados por ordem; o `custo_total` do evento `modelos` é o registrado (0.0 para modelos free) e a quota fica em `stats.jsonl`;
   - (dinâmico) `"N ordem(ns) sem fechamento: tempo total fica nulo e não é estimado"` quando `sem_fechamento > 0`.
10. **`linha_eficiencia`** (uma linha curta para o relatório das 21:30, no estilo de `linha_resumo`), contendo obrigatoriamente os rótulos `eficiencia:`, `ordens=`, `concluidas=`, `sem_fechamento=`, `tempo_total`, `tempo_morto`, `tokens`, `vereditos`, `correcoes`. Formato de duração legível (ex.: `94s`, `12.3min`, `2.1h`) e percentuais por tier calculados sobre `totais.tokens.total` (0% se total 0). Exemplo do formato (valores ilustrativos):
    `eficiencia: ordens=28 concluidas=26 sem_fechamento=2 | tempo_total mediana=24.1min max=1414.1min | tempo_morto ate_despacho mediana=10.5min max=165.0min n=12 | tokens=1000 free=90% deepseek_free=0% pago_flash=10% pago_outro=0% | vereditos leve=3 grave=5 | correcoes=2`
11. **CLI em `fiscal.py`:** novo subcomando `resumo-eficiencia` com `--json`, `--projeto`, `--limite` (int, default 0), `--now` (ISO opcional, usado em `gerado_em`; default agora) e overrides suprimidos como `resumo-modelos`. Sem `--json` imprime a linha; com `--json` imprime um objeto JSON (uma linha, `ensure_ascii=False`/`sort_keys=True`). Exit 0 em sucesso; log inválido (`fl.LogError`) mensagem em stderr e exit 1. Não alterar `auditar` nem nenhum comportamento existente.

### B. Testes novos no Fiscal — `2.3 - Fiscal\scripts\test_fiscal.py`

Classe `EficienciaFiscalTest` (stdlib, fixtures em diretório temporário, sem tocar o log real; use `fl.append_event` para montar o log com cadeia válida e chame a CLI por subprocess como o resto da suíte):
1. `test_ordem_sem_fechamento_fica_nula_e_contada` — ordem só registrada: `estado="sem_fechamento"`, `tempo_total_s is None`, `totais.sem_fechamento == 1`, `concluidas == 0`, `nao_medido` cita ordem sem fechamento.
2. `test_tempo_morto_entre_ordens_por_projeto` — duas ordens no mesmo projeto com fechamento/despacho em tempos conhecidos (ex.: A fecha 10:00, B registrada 09:50 e despachada 10:30 → `tempo_morto_ate_registro_s == -600`, `tempo_morto_ate_despacho_s == 1800`); uma ordem de outro projeto rodando no intervalo NÃO recebe par; `totais.tempo_morto_ate_despacho_s.n` confere; verificas `min/mediana/media/max`.
3. `test_correcao_enfileirada_ligada_a_ordem_de_origem` — ordem de correção com descrição `"Correção F3 leve da IF-..."` (e variante sem acento) liga origem→correção (`correcoes_enfileiradas`) e correção→origem (`eh_correcao_de`); ordem que apenas cita a origem sem começar por "Correção" não é contada.
4. `test_tokens_modelo_e_vereditos_do_historico` — evento `modelos` com respostas free/pago_flash e dois vereditos (leve e sem_achado, seqs distintos): soma `tokens_in/out`, `por_modelo`, `por_tier`, `tier`/`modelo_pedido`/`modelo_usado`, `vereditos.leve == 1`, `gravidade_final` do último evento, `ordens_com_leve == 1`.
5. `test_cli_json_e_linha_e_somente_leitura` — roda `fiscal.py resumo-eficiencia --json --log <temp> --now ...` e sem `--json`; valida JSON parseável com as chaves acima, a linha com os rótulos obrigatórios, `--limite 1` respeitando ordem decrescente; sha256 do log temporário antes == depois (o comando não escreve); código 0. Também `--projeto` filtrando corretamente.
(≥5 testes; podem ser subcasos de método, mas os nomes acima devem existir.)

### C. Consumo no Painel — `C:\MarlonScripts\Site TechFinder Servicos`

1. `scripts/sincronizar_fila_estado.py`:
   - nova função `ler_eficiencia(fiscal_dir: Path) -> dict | None`: chama `[sys.executable, str(fiscal_dir/"scripts"/"fiscal.py"), "resumo-eficiencia", "--json", "--limite", "10", "--log", str(fiscal_dir/"log"/"industries-flow.jsonl")]` com `timeout=120`; retorna o objeto JSON se exit 0 e dict; em faltar `fiscal.py`, exit ≠ 0, JSON inválido ou exceção → `None` (nunca derruba o sync; registre uma linha no log local com `registrar_log("aviso", ...)` sem segredos).
   - `montar_estado(status, eventos, momento, eficiencia: dict | None = None)`: incluir a chave `"eficiencia": eficiencia` **somente** quando `eficiencia is not None`; não alterar nenhuma chave existente nem a ordem/valores atuais (formato atual do painel não quebra; payload antigo continua aceito).
   - `main()`: chama `ler_eficiencia(fiscal_dir)` e passa a `montar_estado`; o resumo do log local pode ganhar `eficiencia=1/0`.
2. `painel/industries-flow/lib.php`: normalizador tolerante do campo topo `eficiencia` (ausente/null/inválido → `null`); expor `'eficiencia' => ...` no retorno de `if_normalizar`; helper de duração formatada (segundos → texto legível) e leitura segura (só escalares/listas esperados; nada de executar/computar regra de negócio).
3. `painel/industries-flow/index.php`: nova seção `<section class="bloco" aria-labelledby="titulo-eficiencia">` com `<h2 id="titulo-eficiencia">Eficiência medida (Fiscal)</h2>`, **depois** de "Concluídas recentes", reutilizando as classes existentes (`.if-card`, `.rolagem`, `table`, `dl`, `.vazio`, `if_e` em TODO texto vindo do estado). Conteúdo: quando `eficiencia` é `null`, parágrafo honesto "Medidor de eficiência não enviado no estado."; quando presente: números de `totais` (ordens/concluídas/sem fechamento; tempo total mediana/máx; tempo morto até despacho mediana/máx/n; tokens total e % por tier; vereditos leve/grave; correções) e tabela das ordens recebidas (ordem, projeto, tempo total, tempo morto até despacho, tokens, vereditos, correções), com "—" para nulo. Sem JS, sem recurso externo, sem quebrar as seções atuais (fila, execução, concluídas, veredito).
4. `scripts/test_sincronizar_fila_estado.py`: acrescentar testes — `montar_estado(..., eficiencia={...})` inclui a chave e sem o parâmetro fica ausente; CLI `--dry-run` com `fiscal.py` stub em `--fiscal-dir` (que responda JSON para `resumo-eficiencia`) inclui `eficiencia` no JSON montado; sem `fiscal.py`/com stub que falha, o estado continua montando e a chave fica ausente (compatibilidade). Os testes existentes devem continuar passando.
5. `docs/PAINEL-INDUSTRIES-FLOW.md`: atualizar "Envio automático" (passa a ler `fiscal.py resumo-eficiencia --json --limite 10`; falha deixa o campo ausente sem derrubar o envio), o schema (bloco `eficiencia` marcado **EXEMPLO**) e a seção "Exibição" (nova seção "Eficiência medida (Fiscal)", "—"/ausente honesto).

### D. Documentação do Fiscal e do fluxo

1. `2.3 - Fiscal\DOCS\FASE-0.md`: acrescentar seção "Medidor de eficiência (Fase B1, ordem IF-20261223-014)" — arquivo `scripts/medidor_eficiencia.py`, comando `resumo-eficiencia [--json] [--projeto P] [--limite N] [--now ISO]`, fontes (só JSONL, leitura; `cadeia_valida`), definições (tempo total registro→fechamento; tempo morto até registro e até despacho por projeto; tokens/modelo do evento `modelos`; retrabalho = correções iniciadas por "Correção" citando o order_id + vereditos leve/grave), o que NÃO mede (`nao_medido`), onde o resumo aparece (linha/JSON para o relatório das 21:30; campo `eficiencia` do estado publicado no Painel), e que nada nas regras muda (fila única, uma ordem por vez, fiscal audita depois, correção enfileirada sem pausa, regra do rio, domingo nada roda, teto OpenCode Go, modelos grátis primeiro). Atualizar a lista de arquivos/linha de comandos.
2. `2.3 - Fiscal\README.md`: incluir `scripts\medidor_eficiencia.py` e o subcomando na lista do que existe (sem duplicar regra).
3. `2.1 - Industries Flow\RESUMO-1-PAGINA.md`: uma linha aditiva (sem mudar regra) em "Verificação e relato" ou seção adequada: **Eficiência medida (Fase B1):** `python scripts/fiscal.py resumo-eficiencia` lê o JSONL (script, zero token) e resume tempo total, tempo morto entre ordens, tokens/modelo e retrabalho/correções; resumo no relatório das 21:30 e no Painel. Atualizar a linha "Atualizado" citando `IF-20261223-014`. Não alterar nenhuma outra regra.

## PROIBIDO

- Editar `2.3 - Fiscal\log\industries-flow.jsonl`, `relatorios\` ou `estado\` à mão (só scripts do Fiscal escrevem); o medidor é somente leitura.
- Mexer em `2.1 - Industries Flow\espelho-muse\` ou em qualquer outro projeto/site principal.
- Antecipar B2–B5/Fase C, alterar checagens F1–F14, schema do JSONL, regras de pausa/despacho/auditoria ou o formato existente do Painel (só adicionar campo/seção).
- Publicar/deployar no HostGator (`deploy.py`) ou enviar estado ao endpoint de produção; a prova PHP é local.
- Imprimir segredo/`.env`/token; commitar como Marlon/DEV; `git add -A`, `--amend`, `rebase`, `push --force`.
- Editar este brief depois de registrado (F7).

## CRITÉRIO DE ACEITE

- `python "C:/MarlonScripts/2.3 - Fiscal/scripts/fiscal.py" resumo-eficiencia` imprime a linha humana com os rótulos exigidos; `--json --limite 8` imprime JSON válido com `totais`, `ordens` (8 mais recentes) e `nao_medido`.
- Rodado no log real (somente leitura; sha256 do log igual antes/depois): mostre a linha e os números reais das últimas ordens (≥8), com pelo menos um caso conferido à mão (ex.: IF-20261223-013: `ts_registro`→`ts_fechamento` = 1063 s; mostre a subtração dos `ts` contra o log bruto). Mostre também a contagem de ordens sem fechamento do histórico real (IF-20261221-001 e IF-20261223-010).
- `python scripts\test_fiscal.py EficienciaFiscalTest` → `Ran N tests ... OK` (N≥5, os nomes exigidos).
- `python scripts\test_sincronizar_fila_estado.py` (no repo do Site) → todos OK, incluindo os novos.
- `php -l` sem erro em `painel/industries-flow/lib.php` e `painel/industries-flow/index.php`; prova de render local com PHP portátil: a seção "Eficiência medida (Fiscal)" aparece com números do fixture e sem `Warning`/`Fatal`; e estado sem `eficiencia` mostra a mensagem honesta (anexe o trecho HTML/`grep` medido).
- Docs atualizados (FASE-0, README, RESUMO-1-PAGINA, PAINEL-INDUSTRIES-FLOW) sem contradizer as regras vigentes; nenhum arquivo fora do escopo; `log/industries-flow.jsonl` real intocado.
- Commits com autor `OPENCODE-WORKSPACE` e trailer `Ordem: IF-20261223-014` em linha própria nos repos alterados; Site com push (`origin/master == HEAD`, `git rev-list --left-right --count origin/master...master` = `0 0`); Fiscal e 2.1 declarados "sem remoto".
- Retorno no formato abaixo, com evidências (saídas, contagens, hashes, caminhos).

## CONTRATO DE RETORNO

Responda no fim com: `RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (saídas reais: linha do medidor, trecho do JSON real, testes `Ran N tests ... OK`, php -l/render, git log/status/push, sha256 do log antes/depois), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`. Não use rótulo genérico como prova: mostre saída real.

Todo commit desta ordem leva em linha própria:

```
Ordem: IF-20261223-014
```
