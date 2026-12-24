# Brief · IF-20261224-001 · Painel Industries Flow: fila pendente real e fim do tempo morto entre ordens

**order_id:** `IF-20261224-001`
**Origem:** DEV via MegaMan — aprovação NMarlon 2026-12-23 23:34 (captura dele mostrando o painel sem pendentes; pedido aprovado). Fila posição 20.925.
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; **todo commit desta ordem leva, em linha própria, o trailer `Ordem: IF-20261224-001`**.
**Gestor:** GESTOR-IF (`C:\MarlonScripts\2-Gestor`).
**Repos do despacho (base já gravada):**
- `C:\MarlonScripts\2.1 - Industries Flow` (SEM remoto) — `fila-pendente.json` + doc
- `C:\MarlonScripts\Site TechFinder Servicos` (`origin` `main`) — sync + testes + doc
- `C:\MarlonScripts\2.3 - Fiscal` (SEM remoto) — `despachante.py` + teste + doc (SOMENTE código/teste/doc; NUNCA `log\industries-flow.jsonl` nem `relatorios\`)
- `C:\MarlonScripts\2-Gestor` (`origin` `master`) — `cron-disparar.py` + teste
**Push:** não faça push; o gestor faz o push antes de fechar.

## Contexto já verificado (não re-investigue)

- **Causa do painel vazio:** `painel/industries-flow/index.php` exibe a `fila` montada por `scripts/sincronizar_fila_estado.py` a partir de `despachante.py status` + `log/industries-flow.jsonl`. O `status` só conhece ordens registradas via `registrar-ordem` no Fiscal. As próximas ordens aprovadas vivem só no `fila-estado.json` do MegaMan e só entram no Fiscal na hora do despacho de cada uma. Em 2026-12-24 00:02 (local), `despachante.py status` dava `pausa:false`, `em_execucao:[]`, nenhuma pendente; a página no ar (`GET https://techfinder.dev.br/painel/industries-flow/`, Basic Auth, HTTP 200, 27.215 bytes) dizia **"Nenhuma ordem pendente na fila."** enquanto a fila aprovada real tem 13 itens (posições 20.93–36).
- `registrar-ordem --gate "<motivo>"` já grava `gate` no evento `ordem` (teste `test_gate_pula_pela_regra_do_rio` em `test_fiscal.py`), mas: `despachante.py` `montar_status_dict` **não expõe `gate`** em cada ordem; `proxima_aprovada` **não pula** gate; `cmd_ociosidade` **não pula** gate (`--auto-despachar` poderia escolher ordem com gate); `2-Gestor\scripts\cron-disparar.py` escolhe a primeira `pendente`+`fila:aprovada` **sem olhar `gate`**. O `fila_livre` do `despachante.py` já pula gate.
- O sync não lê nenhuma fonte externa de pendentes. A página e `lib.php` já renderizam `fila` com `posicao` (inteiro), `order_id`, `projeto`, `titulo` e `gate` (pílula `Gate: ...`; vazio mostra "sem gate"). **Não é necessário alterar PHP nem fazer deploy** nesta ordem.
- Esta ordem (`IF-20261224-001`) está registrada e será despachada pelo gestor. O gestor já registrou no despachante, como pendentes aprovadas, **na ordem da fila**, as 8 próximas despacháveis:
  - 20.93 `brief-minimo-padrao` → `IF-20261224-002` (IF)
  - 20.94 `auto-recuperacao-bloqueios` → `IF-20261224-003` (IF)
 20.95 `certificacao-eficiencia-semana` → `IF-20261224-004` (IF)
  - 24.5 `app-pc-apontar-hostgator` → `IF-20261224-005` (P-16)
  - 28 `macrohard-altgr-fix` → `IF-20261224-006` (P-16)
  - 32 `gestor-curriculos-info` → `IF-20261224-007` (IF)
  - 33 `macrohard-coisas-ctm` → `IF-20261224-008` (P-16)
  - 36 `certificado-entrada-manual` → `IF-20261224-009` (P-04)
  Itens de GATE/FUTURO/FINAL **não** foram registrados no despachante e viverão só na fonte nova `fila-pendente.json` (o cron nunca os vê).
- Testes atuais: `python scripts/test_sincronizar_fila_estado.py` (Site) verde. `test_fiscal.py` é longo (minutos): rode com tempo suficiente (ex.: `python -m unittest ...` ou o arquivo inteiro em background aguardando terminar). `cron-disparar.py` ainda não tem suíte — o teste novo é `scripts/testes/test_cron_disparar.py` (2-Gestor).

## Escopo único

### 1. `C:\MarlonScripts\2.1 - Industries Flow\fila-pendente.json` (novo)

Criar **exatamente** com este conteúdo (UTF-8; JSON válido; `json.load` OK):

```json
{
  "atualizado_em": "2026-12-24T03:05:00Z",
  "origem": "Fila aprovada do MegaMan (fila-estado.json) — posicoes reais da fila; itens sem order_id no despachante sao GATE/FUTURO/FINAL e nunca sao despachados pelo cron",
  "itens": [
    {
      "posicao": 20.93,
      "id": "brief-minimo-padrao",
      "titulo": "Fase B4: brief minimo por referencia + relato curto fixo, fiscal reprova fora do formato",
      "order_id": "IF-20261224-002",
      "gate": ""
    },
    {
      "posicao": 20.94,
      "id": "auto-recuperacao-bloqueios",
      "titulo": "Fase B5: auto-recuperacao de bloqueios conhecidos (AGENTS/SOUL, Hermes fora, sessao parada)",
      "order_id": "IF-20261224-003",
      "gate": ""
    },
    {
      "posicao": 20.95,
      "id": "certificacao-eficiencia-semana",
      "titulo": "Fase C: semana de medicao com metas e certificacao final com evidencia",
      "order_id": "IF-20261224-004",
      "gate": ""
    },
    {
      "posicao": 24.5,
      "id": "app-pc-apontar-hostgator",
      "titulo": "App MacroHard do PC apontar para o WebDAV oficial HostGator e resolver sync; remover autostart local",
      "order_id": "IF-20261224-005",
      "gate": ""
    },
    {
      "posicao": 25.5,
      "id": "backup-hermes-terabox",
      "titulo": "Backup diario do Hermes para Terabox via script; nao urgente, final da fila/semana que vem",
      "order_id": "",
      "gate": "FUTURO — não urgente (final da fila/semana que vem); não despachar automaticamente"
    },
    {
      "posicao": 28,
      "id": "macrohard-altgr-fix",
      "titulo": "MacroHard: trazer correcao AltGr+W (issue #37) pro fork e testar",
      "order_id": "IF-20261224-006",
      "gate": ""
    },
    {
      "posicao": 29,
      "id": "app-notificacao-industries-flow",
      "titulo": "App Android de notificacao do passo atual do Industries Flow; nao urgente, proximas semanas",
      "order_id": "",
      "gate": "FUTURO — não urgente (próximas semanas); não despachar automaticamente"
    },
    {
      "posicao": 31,
      "id": "linkedin-atualizar-perfil",
      "titulo": "Atualizar perfil LinkedIn: login feito e supervisao dispensada, conteudo aprovado",
      "order_id": "",
      "gate": "FINAL DA FILA — não despachar antes das anteriores; login/supervisão dispensados, conteúdo aprovado"
    },
    {
      "posicao": 32,
      "id": "gestor-curriculos-info",
      "titulo": "Novo gestor Curriculos/INFO: organizar pasta e atualizar infos profissionais",
      "order_id": "IF-20261224-007",
      "gate": ""
    },
    {
      "posicao": 33,
      "id": "macrohard-coisas-ctm",
      "titulo": "Atualizar lista Coisas pra o CTM (18 tarefas); prazo sabado 2026-12-26 de manha",
      "order_id": "IF-20261224-008",
      "gate": ""
    },
    {
      "posicao": 34,
      "id": "mercado-7-itens-planejar",
      "titulo": "Mercado: 7 itens — planejar/desenhar com o NMarlon antes",
      "order_id": "",
      "gate": "GATE — planejar/desenhar com o NMarlon antes; NÃO executar automático"
    },
    {
      "posicao": 35,
      "id": "corta-o-bolo-planejar",
      "titulo": "Corta-o-bolo — planejar com o NMarlon antes",
      "order_id": "",
      "gate": "GATE — planejar com o NMarlon antes; NÃO executar automático"
    },
    {
      "posicao": 36,
      "id": "certificado-entrada-manual",
      "titulo": "CertificadoEmLote: entrada manual de nomes alem do CSV",
      "order_id": "IF-20261224-009",
      "gate": ""
    }
  ]
}
```

Também criar `C:\MarlonScripts\2.1 - Industries Flow\DOCS\FILA-PENDENTE.md` (curto): o que é (fila aprovada real vinda do `fila-estado.json` do MegaMan), schema (`atualizado_em`, `origem`, `itens[]` com `posicao`, `id`, `titulo`, `order_id` opcional, `gate`), regra de ouro: só ordem registrada no despachante é despachável pelo cron; itens sem `order_id` (ou com `gate` não vazio) são marcos de GATE/FUTURO/FINAL, nunca despachados; o sync do painel lê e mescla; quem mantém (MegaMan/gestor atualiza a cada mudança da fila aprovada); registro desta entrega.

### 2. `C:\MarlonScripts\Site TechFinder Servicos\scripts\sincronizar_fila_estado.py`

- Nova constante `FILA_PENDENTE_PADRAO = Path(r"C:\MarlonScripts\2.1 - Industries Flow\fila-pendente.json")` e argumento CLI `--fila-pendente` (default acima).
- Nova função `ler_fila_pendente(caminho: Path) -> list[dict] | None` (somente leitura; nunca escreve no 2.1):
  - arquivo ausente → `None` (silencioso; comportamento atual);
  - JSON inválido/estrutura inválida (não objeto, `itens` não-lista) → `registrar_log("aviso", ...)` e `None` (nunca derruba o sync);
  - válido → lista `itens` filtrando só dicts.
- `montar_estado(status, eventos, momento, eficiencia=None, fila_pendente=None)`:
  - Sem `fila_pendente` (None): **comportamento idêntico ao atual** (pendentes do status ordenadas por `order_id`, `posicao` 1..N, gate `motivo_bloqueio` ou "projeto ocupado (execução em andamento)").
  - Com `fila_pendente` (lista): montar primeiro as pendentes do status como hoje (incluindo `gate` novo do status: usar `ordem.get("gate")` quando existir; fallback `motivo_bloqueio`; e "projeto ocupado (execução em andamento)" quando projeto em execução e gate vazio). Depois **mesclar** nesta ordem:
    1. para cada item `q` da `fila_pendente` (na ordem do arquivo): `q_oid = order_id`, `q_gate = gate`, `q_titulo = titulo`, `q_projeto = projeto`, `q_id = id`;
       - se `q_oid` casa com pendente do status → usa essa pendente (remove do mapa), com `titulo` = título do status (evento) ou `q_titulo` se o do status estiver vazio; `gate` = `q_gate` se não vazio, senão o gate do status; inclui na fila;
       - se `q_oid` existe no status mas **não** é pendente (em execução/concluída/fechada) → ignora o item (o status é a verdade);
       - se `q_oid` não existe no status → inclui o item com `order_id=q_oid`, `projeto=q_projeto`, `titulo=q_titulo`, `gate=q_gate` (raro);
       - se `q_oid` vazio → inclui item externo com `order_id = q_id`, `projeto = q_projeto`, `titulo = q_titulo`, `gate = q_gate` (os gates/futuros/finais; `projeto` normalmente vazio → página mostra "projeto não informado"); copiar `situacao` se o item tiver (campo extra opcional).
    2. depois da fila do arquivo, acrescentar as pendentes do status que não casaram com nenhum item, na ordem atual (order_id ascendente).
    3. renumerar `posicao` 1..N na ordem final (inteiros; a página usa inteiro).
  - Sem duplicidade: cada `order_id` aparece uma vez (dedupe pelo mapa). `em_execucao`, `pausa`, `concluidas`, `eficiencia`, `observacao` inalterados.
- `main`: chamar `ler_fila_pendente(Path(args.fila_pendente))` e passar a `montar_estado`; `--dry-run` funciona igual; testes existentes devem continuar passando sem alteração (default new arg must not break tests using temp fiscal dirs: nos testes, apontar `--fila-pendente` para caminho inexistente ou mockar `ler_fila_pendente`; o default real só é usado quando não informado — nos testes CLI atuais sem flag, o arquivo real do 2.1 existirá e mudaria a saída! **Ajuste os testes existentes** para passar `--fila-pendente` de fixture inexistente ou mockar, garantindo determinismo).
- Testes novos em `scripts/test_sincronizar_fila_estado.py` (unittest, fixtures em tempdir; sem rede):
  1. merge: status com 2 pendentes (ordem/ids) + `fila_pendente` com matches, 1 item GATE, 1 FUTURO, 1 FINAL e 1 item sem `order_id` → fila na ordem do arquivo, `posicao` 1..N, sem duplicatas, gates preservados, item externo com `order_id = id`;
  2. item da `fila_pendente` cujo `order_id` já está em execução/concluído no status → fora da fila;
  3. `fila_pendente=None` → comportamento antigo (ordenamento por order_id e gate de projeto ocupado);
  4. `--fila-pendente` com JSON inválido → sync sai 0 em dry-run, loga `aviso`, fila vem só do status;
  5. status com campo `gate` (ex.: `"gate": "aguardando login"`) → item da fila carrega esse gate; e gate da fila-pendente não some.
  Rode `python scripts/test_sincronizar_fila_estado.py` e cole a saída crua.
- Doc `docs/PAINEL-INDUSTRIES-FLOW.md` (P-04): nova subseção curta "Fila pendente real do MegaMan (fusão)": caminho `C:\MarlonScripts\2.1 - Industries Flow\fila-pendente.json`, flag `--fila-pendente`, regras de mesclagem acima, que gate/futuro/final vêm daí e **nunca** viram despacháveis pelo cron (só o despachante decide despacho), comportamento com arquivo ausente/inválido. Ajustar a frase que diz que a fila vem só do status, se necessário.

### 3. `C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py`

- `montar_status_dict`: incluir em cada item de `ordens` o campo `"gate"`: string do `gate` do evento `ordem` quando não vazia, senão `None`. (Nada mais muda no status.)
- `proxima_aprovada` (em `montar_status_dict`): pular ordem com `gate` não vazio (não pode ser a próxima aprovada).
- `cmd_ociosidade`: ao montar `pendentes`, pular ordem da fila aprovada com `gate` não vazio (não entra em `pendentes`/`proxima`/`ocioso`; `--auto-despachar` nunca escolhe gate). Nada mais muda (domingo, prazo, etc. não são tocados aqui).
- `despachar_ordem` continua permitindo despacho manual de ordem com gate (decisão do MegaMan/DEV) — não recusar.
- Testes novos em `scripts/test_fiscal.py` (classe nova ou na `FilaLivreTest`, usando `setup_completo`/`chamar_despachante`): 
  1. registrar ordem A com `--gate "aguardando login"` e ordem B sem gate → `status` JSON traz `gate` em A e `None` em B; `proxima_aprovada == B` (pula A);
  2. `ociosidade --json`: com A (gate) antes de B → `proxima == B`; só A (gate) → `proxima is None` (e não alerta ocioso por pendente gated).
  Rode a suíte do Fiscal inteira se o tempo permitir (`python scripts/test_fiscal.py`; é longa) e cole a saída crua do final; se não der, rode a classe nova + `FilaLivreTest` (usando `python -m unittest test_fiscal.<Classe>.<teste>` a partir de `scripts/`) e declare o restante em `nao_testado`.
- Doc `DOCS/FASE-0.md`: nota curta na parte que descreve `despachante.py status`/`ociosidade`: cada ordem traz `gate` (null quando sem gate); `proxima_aprovada` e `ociosidade --auto-despachar` pulam ordem com gate; `despachar` manual continua permitido.

### 4. `C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py`

- No passo de escolha (`for ordem in pendentes:`), pular ordem cujo `gate` (campo novo do status, `str(ordem.get("gate") or "").strip()`) não seja vazio: `motivo_recusa = motivo_recusa or f"gate {order_id}"` e `continue`. Ordem com gate **nunca** é disparada pelo cron (gate/futuro/final). Não mudar mais nada: domingo, 24h seg–sáb, trava de duplicação global, pausa/rio, mapa `PERFIS`, sem teto diário, JSONL, exit codes (0/2/1), flags.
- Atualizar o docstring (passo de escolha: "...com perfil no mapa e sem gate (gate pulado pela regra do rio)") e `2.1 - Industries Flow\DOCS\CRON-DISPARO.md`: acrescentar a trava de gate na lista "Como funciona" e o registro desta ordem (data 2026-12-24, `IF-20261224-001`) na seção de testes/decisões, sem contradizer as demais travas.
- Teste novo `C:\MarlonScripts\2-Gestor\scripts\testes\test_cron_disparar.py` (unittest, Python puro, fixtures em `tempfile`; **nunca** tocar o log real nem o log do launcher real):
  - montar log JSONL temporário chamando `C:/MarlonScripts/2.3 - Fiscal/scripts/despachante.py --log <tmp> registrar-ordem ...` (o `despachante.py` aceita `--log` global antes do subcomando; `--ator megaman`): ordem A com `--gate "GATE: aguardando decisao"`, ordem B sem gate;
  - rodar `python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-24T12:00 --despachante "C:/MarlonScripts/2.3 - Fiscal/scripts/despachante.py" --despachante-log <tmp> --log-arquivo <tmp_saida>` → stdout `dry-run: dispararia <B> projeto=IF perfil=default` (A pulada), exit 0;
  - cenário só com ordem gated → stdout `skip: gate <A>` (exit 0, nenhum disparo);
  - cenário só sem gate → `dry-run: dispararia <id> ...` (regressão).
  Rode o teste e cole a saída crua.

### 5. Commits (OpenCode)

Em cada repo, commitar só os arquivos do escopo com `commit-agent.sh` + trailer em linha própria (`-m "assunto" -m "Ordem: IF-20261224-001"`), rodando de dentro do repo respectivo:
- `2.1 - Industries Flow`: `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "feat(fila): fila-pendente.json com fila aprovada real e gates" -m "Ordem: IF-20261224-001" -- "fila-pendente.json" "DOCS/FILA-PENDENTE.md" "DOCS/CRON-DISPARO.md"`
- `Site TechFinder Servicos`: `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "feat(painel): mescla fila pendente real com gates/futuros" -m "Ordem: IF-20261224-001" -- "scripts/sincronizar_fila_estado.py" "scripts/test_sincronizar_fila_estado.py" "docs/PAINEL-INDUSTRIES-FLOW.md"`
- `2.3 - Fiscal`: `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "feat(despachante): status expoe gate e pula gate em proxima/ociosidade" -m "Ordem: IF-20261224-001" -- "scripts/despachante.py" "scripts/test_fiscal.py" "DOCS/FASE-0.md"`
- `2-Gestor`: `bash scripts/commit-agent.sh OPENCODE-WORKSPACE -m "fix(cron): pula ordem com gate no disparo automatico" -m "Ordem: IF-20261224-001" -- "scripts/cron-disparar.py" "scripts/testes/test_cron_disparar.py"`
Não commitar brief, relato, log do Fiscal, relatórios, nem qualquer outro arquivo. Não fazer push.

## Proibido

- Tocar em `2.3 - Fiscal\log\industries-flow.jsonl` e `relatorios\`; rodar `despachante.py registrar-ordem/despachar/brief/relato/fechar` (isso é do gestor).
- Editar este brief; criar relato; commitar `.env`, log, `__pycache__`; `git add -A`/`.`, `commit -a`, `--amend`, `rebase`, `push --force`, `push`.
- Tocar no site principal Tech Finder, PHP do painel, `receber.php`, `.htaccess`, deploy; criar segredo novo; ler/imprimir valor de `.env`.
- Mudar comportamento do cron além do skip gate (domingo nunca, 24h seg–sáb, trava global de duplicação, pausa/rio, sem teto diário, JSONL, exit codes) ou do `despachante.py` além do exposto.
- Registrar/despachar/executar qualquer outra ordem da fila; inventar dado (títulos/gates/posições vêm do JSON e do status).

## Critério de aceite

1. `fila-pendente.json` criado com os 13 itens/posições/`order_id`s exatos; `python -c "import json;...json.load"` OK; doc `FILA-PENDENTE.md` criada.
2. `python scripts/sincronizar_fila_estado.py --dry-run` (Site) mostra `fila` mesclada em ordem (posições 1..13), sem duplicar, com os 8 `order_id`s registrados e os 5 itens com gate FUTURO/FINAL/GATE; `em_execucao`/`pausa` coerentes com o `despachante.py status`. (Durante a execução desta ordem, `em_execucao` terá `IF-20261224-001` e os pendentes de IF podem mostrar gate "projeto ocupado (execução em andamento)" — correto.)
3. Testes passando com saída crua colada: `test_sincronizar_fila_estado.py` (novos casos), `test_fiscal.py` (novos casos + FilaLivreTest ou suíte inteira), `test_cron_disparar.py` (gate pulado; sem gate escolhido; só gate → skip).
4. `despachante.py status` expõe `gate` por ordem e `proxima_aprovada` pula gate.
5. Commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261224-001` nos 4 repos; `git status` dos arquivos tocados limpo (só `logs/`/`__pycache__` ignorados); docs atualizados.
6. Retorno conforme contrato abaixo.

## Contrato de retorno

Responder no fim com, literalmente, os campos: `RESULTADO`, `status`, `arquivos_alterados` (por repo, com hashes de commit), `comandos_executados`, `evidencia` (saídas cruas dos testes e do `--dry-run`), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, e quem executou o quê (delegação). Nenhum segredo.

## Glossário (regra 19)

- **Gate**: motivo textual pelo qual a ordem aprovada ainda não pode ser despachada (ex.: aguardando login/supervisão, planejamento com o DEV, futuro, final da fila). Pulado pela regra do rio.
- **Fila pendente real**: sequência ordenada das ordens aprovadas pelo NMarlon que ainda não foram despachadas; posições vêm do `fila-estado.json` do MegaMan.
- **Despachante**: `despachante.py` (Fiscal); só ordem registrada nele e com `fila: aprovada` pode ser despachada pelo cron.
- **Merge/fusão**: o sync do painel junta as pendentes do `status` com os itens do `fila-pendente.json`, mantendo uma única fila ordenada sem duplicatas.

## Se algo travar

Não contorne com gambiarra insegura: pare o item, registre a saída exata do erro (sem credencial), entregue o que der e relate o bloqueio com evidência.
