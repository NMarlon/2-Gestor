# IF-20261226-015 — Tempo morto após o fechamento da 014: conserto na fonte (fila local + vigia mudo) (brief)

**order_id:** IF-20261226-015 · **Projeto:** IF · **Repos do despacho:** `2-Gestor`, `2.1 - Industries Flow`, `2.3 - Fiscal`.
**Origem:** ordem do vigia MegaMan 2026-12-26 16:43 (2 rodadas sem progresso, tempo morto desde 16:17) — seq 728, despacho 731. **A entrega é em `2-Gestor` e `2.1 - Industries Flow`** (2.3 intocado: ledger/fiscal).
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`, commits com trailer `Ordem: IF-20261226-015`, sem push.

## PALAVRAS DO NMARLON (literal, 2026-12-26 09:57)
"cria um uma tarefa programada pra ti pra dar uma olhada de quinze em quinze minutos o que que está rolando lá e ver se está tendo algum progresso ou não. porque eu sempre olho aqui e descubro que não está indo como deveria. Então quero que você seja o vigia. desse procedimento."
"Não não é só pra avisar pra você consertar, é pra ser autônomo você eu vou colocar de volta você como sendo parte desse fluxo, ok?"

## Descrição da ordem (literal do ledger)
"Tempo morto apos o fechamento da IF-20261226-014 (16:17): diagnosticar por que o motor nao despachou a proxima aprovada e consertar na fonte (mecanismo, nao so desta vez). Causa medida: (a) fila-pendente.json (fonte local do vigia de 5 min e do sync do painel) parada em 2026-12-25T15:40:00Z — sem as posicoes 37-40 do MegaMan; os itens restantes (31 linkedin, 40 backup; 34/35 GATE; 29 FUTURO) nao tem projeto/aprovacao/descricao e/ou tem gate -> item_promovivel() falso para todos; promover() retorna em silencio; (b) ociosidade do despachante so olha ordem registrada -> pendentes=[] -> ocioso=false/alerta=false com 25,57 min parado (estado/ociosidade.json 19:41:24Z); (c) nenhuma ordem 31/40 registrada no motor/ledger. Escopo: (1) 2.1 fila-pendente.json: atualizar a fila real (31 linkedin e 40 backup com projeto/aprovacao/descricao/order_id e gate conforme decisao desta data; atualizado_em); nao inventar item alem dos citados; (2) 2-Gestor vigia_despacho.py: quando nao ha candidato promovivel e a fila tem itens sem order_id, registrar no tick do log-vigia e no estado/ociosidade.json os contadores (itens sem ordem, com gate, sem campos) — fim do silencio; (3) 2.1 DOCS/FILA-PENDENTE.md: regra de manutencao e o aviso novo; (4) testes no test_vigia_despacho.py; suite verde. Limites: nao tocar motor/despachante/fiscal; nao alterar comportamento de promocao/disparo; sem push; sem janela/console visivel; segredos fora de brief/relato/commit; teto OpenCode Go 120%/90%. Aceitacao: diagnostico com evidencia + fila atualizada (31/40 com order_id reais) + vigia registra contadores de sem_candidato + testes verdes + commits com trailer."

## Estado real medido pelo gestor (16:50–17:05 local; não re-investigue)

- Motor vivo (pid 21600), lane livre depois da 014; `despachante.log`: `resultado=nada ... sem ordem aprovada` desde 19:16Z. Ordens criadas agora: **IF-20261226-016** (linkedin, `BLOQUEADA` por gate, "PAUSADO 2026-12-26 17:07 ...") e **IF-20261226-017** (backup, `APROVADA`, aguardando a lane desta 015).
- `2.1 - Industries Flow/fila-pendente.json` (versionado) — `atualizado_em` **2026-12-25T15:40:00Z**, 15 itens; linhas 54-60 = item `backup-hermes-terabox` (posicao 25.5, order_id "", gate "FUTURO — não urgente ..."); linhas 74-81 = item `linkedin-atualizar-perfil` (posicao 31, order_id "", gate "FINAL DA FILA — ..."). Ambos SEM as chaves `projeto`/`aprovacao`/`descricao`. `2-Gestor/scripts/vigia_despacho.py`: `item_promovivel()` exige gate vazio + order_id vazio + id/projeto/aprovacao/descricao → nenhum candidato; `promover()` devolve False em silêncio (nada no log-vigia nem no estado).
- `2-Gestor/scripts/testes/test_vigia_despacho.py`: 8 testes, baseline `python -m unittest scripts.testes.test_vigia_despacho` → `Ran 8 tests ... OK` (29,5 s). O teste `test_estado_e_log_json_validos` afirma que o tick JSONL TEM pelo menos as chaves `ts, evento, domingo, promovido, promovido_order_id, despacho_exit, despacho_saida, alerta, minutos_ocioso, pendentes` e que `estado` tem `schema=1, fonte="vigia_despacho.py", atualizado_em` ISO Z, `limite_min`, e as chaves `ocioso, alerta, minutos_ocioso, pendentes, proxima, em_execucao, pausa, pausa_motivo, domingo` — **chaves a mais são permitidas** (assertIn/issubset).

## Escopo único

### A. `C:\MarlonScripts\2.1 - Industries Flow\fila-pendente.json` (editar SÓ estes pontos; preservar o resto byte a byte)

1. `"atualizado_em": "2026-12-25T15:40:00Z"` → `"atualizado_em": "2026-12-26T20:08:00Z"`.
2. `"origem": "Fila aprovada do MegaMan (fila-estado.json) — posicoes reais da fila; itens sem order_id no despachante sao GATE/FUTURO/FINAL e nunca sao despachados pelo cron"` → acrescentar no fim (antes das aspas finais): ` — atualizada pelo gestor 2026-12-26 (IF-20261226-015): pos 31 (IF-20261226-016, pausada por gate) e 40 (IF-20261226-017) registradas`.
3. Item `backup-hermes-terabox` (bloco das linhas 54-60) — trocar o objeto inteiro por (indentação 4/6 como o resto do arquivo, JSON válido):
```json
    {
      "posicao": 40,
      "id": "backup-hermes-terabox",
      "titulo": "Backup diario do Hermes para Terabox via script; nao urgente, final da fila/semana que vem",
      "projeto": "IF",
      "order_id": "IF-20261226-017",
      "aprovacao": "NMarlon 2026-12-23 11:54 (aprovado); 2026-12-26 11:38 (fim da fila: \"nao urgente: final da fila, sabado/semana que vem\"); vigia MegaMan 2026-12-26 16:43 (seguir apos o LinkedIn bloqueado)",
      "descricao": "Backup automatico diario do Hermes Agent (sessoes e configuracoes) para o Terabox via script; pesquisar o caminho Terabox e implementar",
      "gate": ""
    },
```
4. Item `linkedin-atualizar-perfil` (bloco das linhas 74-81) — trocar o objeto inteiro por:
```json
    {
      "posicao": 31,
      "id": "linkedin-atualizar-perfil",
      "titulo": "Atualizar perfil LinkedIn: login feito e supervisao dispensada, conteudo aprovado",
      "projeto": "IF",
      "order_id": "IF-20261226-016",
      "aprovacao": "NMarlon 2026-12-22 00:00 (\"Ficou excelente!\"); 2026-12-23 12:17 login feito por ele; 12:18 \"Nao precisa mais da minha supervisao. Minha supervisao era somente pra fazer o login mesmo.\"; 2026-12-26 11:38 (fim da fila); vigia MegaMan 2026-12-26 16:43 (chegou a vez: 31 antes de 40)",
      "descricao": "Atualizar o perfil LinkedIn de NMarlon com a lista aprovada (titulo, experiencia Tech Finder, experiencias adicionais CTM e Itau, projetos, em destaque, competencias) — lista em 2.1/espelho-muse/pacote-continuidade-megaman-2026-12-23/pacote-continuidade-megaman/05-industries-flow/linkedin-atualizar-perfil-2026-12-22.md",
      "gate": "PAUSADO 2026-12-26 17:07 — bloqueado para o executor: login LinkedIn so no perfil pessoal do Edge do NMarlon (User Data\\Default; nenhum perfil do executor); decisao do NMarlon necessaria (autorizar perfil Edge ou outro caminho)"
    },
```
ATENÇÃO ao `\\` do JSON no gate (no arquivo o `\` de `User Data\Default` precisa ser duplo no JSON). Os demais 13 itens ficam intocados (não reordenar). Validar com `python -c "import json; json.load(open(...,encoding='utf-8'))"` e conferir que só os 2 objetos mudaram.

### B. `2-Gestor/scripts/vigia_despacho.py` — fim do silêncio (sem mudar comportamento de promoção/disparo)

1. Nova função `contar_fila(itens: list[dict]) -> dict`:
   - percorre `itens`; para cada item: `total += 1`; se `str(item.get("order_id") or "").strip()` → conta `com_ordem` e segue; senão `sem_ordem += 1`; se `str(item.get("gate") or "").strip()` → `com_gate += 1`; senão se `item_promovivel(item)` → `promoviveis += 1`; senão `sem_campos += 1`.
   - devolve `{"fila_itens": total, "fila_sem_ordem": sem_ordem, "fila_com_gate": com_gate, "fila_sem_campos": sem_campos, "fila_promoviveis": promoviveis}`.
2. Em `_executar_com_lock` (caminho não-domingo): depois de `promover(...)` e `chamar_cron(...)`, ler a fila de novo (`ler_fila`) — em erro de leitura, deixar os contadores zerados e registrar `aviso` no log-vigia (não pode derrubar o tick) — calcular `contar_fila(itens)` e:
   - copiar os 5 contadores para `resultado` (vão para o log JSONL do tick);
   - `resultado["sem_candidato"] = True` quando `fila_sem_ordem > 0 and fila_promoviveis == 0 and resultado["promovido"] is None`; senão `False`;
   - no dict `estado` antes de `gravar_estado`: gravar também os 5 contadores e `sem_candidato` (chaves extras permitidas; schema continua 1);
   - `dry-run`: os contadores entram só no `print`/`resultado` (nada gravado).
3. `finalizar()` (impressão de uma linha, só o formato): acrescentar no fim ` fila_sem_ordem={...} fila_com_gate={...} fila_sem_campos={...} fila_promoviveis={...} sem_candidato={true|false}`. O ramo `domingo` não muda (ou, se quiser, contadores zeros).
4. Nenhuma outra mudança: locks, domingo, idempotência, `[fila:<id>]`, `--dry-run`, chamada ao cron, tratamento de exceções, CLI — tudo igual.

### C. `2.1 - Industries Flow/DOCS/FILA-PENDENTE.md` — regra de manutenção + o aviso novo

- Na seção "### Itens promovíveis (vigia de 5 min, `vigia_despacho.py`)": acrescentar parágrafo:
  "- **Visibilidade do bloqueio (IF-20261226-015):** a cada tick o vigia grava no log (`2-Gestor/logs/vigia-despacho.jsonl`) e no `2.3 - Fiscal/estado/ociosidade.json` os contadores `fila_itens`, `fila_sem_ordem`, `fila_com_gate`, `fila_sem_campos`, `fila_promoviveis` e `sem_candidato` (true quando há item sem ordem e nenhum promovível). `sem_candidato: true` = frente da fila travada por gate/campos: o gestor/MegaMan precisa atualizar o item (gate vazio + projeto/aprovacao/descricao) ou registrar a ordem à mão (`despachante.py registrar-ordem`). Antes (até 26/12) isso era silencioso: após a 014 fechar às 16:17, a fila local estava parada em 25/12 15:40Z e o vigia ficou mudo 26 min."
- Na seção "## Quem mantém": acrescentar: "**Manutenção obrigatória:** a cada fechamento de ordem (e a cada mudança da fila do MegaMan), o gestor confere a frente da fila local: item seguinte com `order_id` preenchido (registrado) ou com `gate` vazio + `projeto`/`aprovacao`/`descricao` preenchidos (promovível pelo vigia). Item liberado por decisão (ex.: fim da fila alcançado) tem o `gate` reescrito/limpo com a decisão no texto e a data; item pausado tem o motivo no `gate` (ex.: pos 31 em 26/12: login só no perfil Edge do NMarlon)."

### D. `2-Gestor/scripts/testes/test_vigia_despacho.py` — testes novos (manter os 8 existentes passando)

1. `test_fila_sem_candidato_aparece_no_log_e_no_estado`: `escrever_fila` com 2 itens: um com `gate="GATE — ..."` (sem order_id, completo nos campos) e outro sem gate e **sem** `projeto`/`aprovacao`/`descricao` (só `posicao,id,titulo,order_id="",gate=""`); rodar tick (não dry-run) → exit 0; ler o último tick do log-vigia: `fila_itens == 2`, `fila_sem_ordem == 2`, `fila_com_gate == 1`, `fila_sem_campos == 1`, `fila_promoviveis == 0`, `sem_candidato is True`, `promovido is None`; `estado` JSON idem; nenhuma ordem registrada no log fiscal.
2. `test_fila_com_promovivel_nao_marca_sem_candidato`: `escrever_fila` com 1 item completo e sem gate (o caso do `test_estado_e_log_json_validos`) → `sem_candidato is False` e `fila_promoviveis == 1` (contador lido da fila antes/depois — a fila não muda).
3. `test_fila_com_todos_registrados`: fila com 1 item com `order_id` preenchido → `fila_sem_ordem == 0`, `sem_candidato is False`.
4. Conferir que os asserts antigos (campos do tick, estado, schema) seguem passando sem ajuste.

## Verificação (rodar e colar no relato)

1. `cd "C:/MarlonScripts/2-Gestor" && python -m unittest scripts.testes.test_vigia_despacho -v` → OK (8 + 3 = 11 testes; colar `Ran ...` / `OK`).
2. `python -c "import json;d=json.load(open(r'C:\MarlonScripts\2.1 - Industries Flow\fila-pendente.json',encoding='utf-8'));print(d['atualizado_em']);[print(i['posicao'],i['id'],i.get('order_id'),repr(i.get('gate',''))[:60],bool(i.get('projeto')),bool(i.get('aprovacao')),bool(i.get('descricao'))) for i in d['itens']]"` → 15 itens; `2026-12-26T20:08:00Z`; pos 31 `IF-20261226-016` gate "PAUSADO..." ; pos 40 `IF-20261226-017` gate vazio; demais iguais ao git.
3. `git -C "C:/MarlonScripts/2.1 - Industries Flow" diff --stat` → só `fila-pendente.json` e `DOCS/FILA-PENDENTE.md`; `git -C "C:/MarlonScripts/2-Gestor" diff --stat` → só `scripts/vigia_despacho.py` e `scripts/testes/test_vigia_despacho.py`.
4. `python -m py_compile scripts/vigia_despacho.py` (em 2-Gestor) exit 0.
5. Rodar 1 tick real de leitura sem gravar? **Não**: não executar `vigia_despacho.py executar` contra os caminhos reais (o vigia real roda pela tarefa `IndustriesFlow-VigiaDespacho` a cada 5 min; não interferir). O teste com `--estado`/`--log-vigia` em tmp já cobre.

## Commit (sem push)

```
cd "C:/MarlonScripts/2-Gestor"
bash scripts/commit-agent.sh OPENCODE-WORKSPACE -m "fix(vigia): tempo morto visivel — contadores de fila sem candidato no log do tick e no estado/ociosidade" -m "Ordem: IF-20261226-015" -- scripts/vigia_despacho.py scripts/testes/test_vigia_despacho.py

cd "C:/MarlonScripts/2.1 - Industries Flow"
bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "docs(fila): fila aprovada atualizada (31=IF-20261226-016 pausada, 40=IF-20261226-017) e regra de manutencao do vigia" -m "Ordem: IF-20261226-015" -- fila-pendente.json DOCS/FILA-PENDENTE.md
```
Conferir `git show --stat HEAD` nos dois (2-Gestor: 2 arquivos; 2.1: 2 arquivos) e `git log -1 --format='%h %an <%ae>%n%B'` (identidade + trailer).

## Proibido

- Tocar em motor (`motor/`), `despachante.py`, `fiscal.py`, `cron-disparar.py`, `2.3 - Fiscal`, outros docs/scripts; rodar o vigia real ou o cron; matar processo; `git add -A`/`.`; push; amend/rebase; janela/console visível; imprimir segredo.
- Inventar item novo na fila, mudar posições dos demais itens, apagar itens, ou mudar o comportamento de promoção (quem é promovível continua igual).
- Se algum texto citado não bater com o arquivo, PARE o item e relate (não adivinhe).

## Critério de aceite

1. Commits `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-015` nos 2 repos, só os 4 arquivos.
2. `python -m unittest scripts.testes.test_vigia_despacho -v` verde (11 testes) com os asserts novos.
3. `fila-pendente.json` válido com os 2 itens atualizados (31 pausada com gate; 40 com order_id 017) e os 13 demais intocados; `atualizado_em` novo.
4. `DOCS/FILA-PENDENTE.md` com a seção de visibilidade e a manutenção obrigatória.
5. Saídas das verificações 1-4 coladas no relato.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou. Se precisar de decisão, linha final começando por `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-015
