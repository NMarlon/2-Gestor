# IF-20261224-017 — painel-todos-caminhos-despacho (brief)

- **order_id:** IF-20261224-017
- **Projeto:** IF
- **Origem:** DEV via MegaMan (posição 20.9207 da fila aprovada, aprovada por NMarlon em 2026-12-24 18:10; teste físico dele achou o painel "Livre" com ordem rodando às 18:09 e 19:16)
- **Repos do despacho:** `C:\MarlonScripts\Site TechFinder Servicos` (remoto `origin`), `C:\MarlonScripts\2-Gestor` (remoto), `C:\MarlonScripts\2.3 - Fiscal` (sem remoto; só log/relatório do veredito pelo gestor)
- **Executor:** OpenCode (delegado); gestor/MegaMan registra, verifica na fonte, relata e fecha.
- **Teto de consumo:** teto temporário dez/2026 = 110% mensal (exceção `TETO` seq 356, escopo IF, válida até 2027-01-01T02:59:59Z). Leitura 21:45 BRT: `percentual_atual=19.0`, `consumo_dia_pp=5.0`, `media_permitida_pp_dia=3.7368`, `projecao_fim=114.0`, `gatilho=true` (calculado sobre 90%); exceção aplicada pelo fiscal. Não estourar; se o fiscal bloquear por teto, parar e relatar sem contornar.

## Plano escrito e reavaliado (aprovado antes de executar)

Regra do NMarlon (2026-12-24 09:34): planejar antes sempre — plano por escrito no brief, registrado antes de qualquer commit, reavaliado/aprovado, condições de aceitação testáveis e ao menos um caso que deve falhar/avisar; bug/novidade fora do plano = replanejar. Este plano foi reavaliado e aprovado pelo MegaMan antes de qualquer commit.

**Escolha de desenho:** o painel passa a **ler a sessão viva do Hermes** (state.db, somente leitura) e mostrar "Rodando" mesmo quando nenhum `despacho` foi gravado — cobre de uma vez todos os caminhos (cron Hermes, rede de segurança do MegaMan, despacho direto do MegaMan, retomada) sem alterar cada caminho. NÃO alterar `cron-disparar.py`, `ponte_api_perfil.py`, `despachante.py` nem `fiscal.py` nesta ordem.

### Já feito e conferido na fonte (NÃO refazer)

- **IF-20261224-014** (fechada 15:36 BRT, veredito seq 399 `sem_achado`): hook em `despachante.py` `despachar`/`fechar` + sync a cada 5 min + topo Rodando/Em pausa/Livre + batimento da sessão para ordem em `em_execucao` + aviso de dado velho > 10 min (`IF_ESTADO_VELHO_MINUTOS=10`).
- **IF-20261224-015** (fechada 19:00:39 BRT, veredito seq 407 `sem_achado`): batimento de sessão longeva que começa antes do despacho (`906558f`), verificado ao vivo (`Rodando · IF-20261224-015 ...`).
- **IF-20261224-016** (fechada 21:21 BRT, veredito seq 415 `sem_achado`, fila_livre seq 416): canal de perguntas OpenCode→gestor; nada a ver com o painel.
- Suítes atuais do painel: `test_sincronizar_fila_estado.py` 29 OK, `test_painel_industries_flow.php` PASS=35 FAIL=0, `test_hook_painel.py` 9 OK.

### Gap comprovado na fonte (executar só isto)

O topo só sabe de "Rodando" pelo `status.em_execucao` (evento `despacho` do despachante). Caminhos que trabalham antes de existir `despacho` ficam invisíveis:

1. **Rede de segurança (sessão-ponte/chat no perfil default):** a sessão `api_1798145497_355bc6d6` rodou de **17:51:37 a 19:02:48 BRT** de 2026-12-24; a 1ª mensagem user (17:51:59 BRT) diz "MegaMan — rede de segurança do Industries Flow ... posição 20.9205 plano-pacote-regras-painel-goal-perguntas ... Despache a próxima pendente aprovada". O log do sync registrou `exec=0` em `2026-12-24T21:02:35Z`, `21:07:37Z`, `21:12:36Z` e `21:17:35Z` (= 18:02–18:17 BRT) — ou seja, o painel publicou **Livre** enquanto a sessão trabalhava. O evento `ordem` de IF-20261224-015 só saiu em `21:18:31Z` (18:18:31 BRT) e o `despacho` em `21:18:35Z` (18:18:35 BRT); o sync seguinte (`21:18:37Z`) já trouxe `exec=1`. É a janela do teste físico dele (18:09).
2. **Cron Hermes:** `2-Gestor/scripts/cron-disparar.py` (linhas ~202-209 e ~501-503) dispara `hermes -p <perfil> -z "Você é o gestor ... Execute a ordem <order_id>..."`; não grava `despacho` — a ordem só entra em `em_execucao` quando a sessão do gestor chama `despachante.py despachar`. Janela idêntica de "Livre" rodando.
3. **Despacho direto do MegaMan → gestor (ponte API):** `ponte_api_perfil.py despachar` cria sessão/run no perfil do gestor via API (`logs/ponte-registro.jsonl`), sem escrita no painel; se o `despacho` no despachante não acontecer antes (ou em exceção/chat direto), o painel fica "Livre".
4. **Retomada:** usa `hermes -p <perfil> -z` ou a ponte API — mesmo caso.
5. **Código que comprova a causa:** `sincronizar_fila_estado.py` monta `em_execucao` só a partir de `status.em_execucao` (bloco ~486-527); `painel/industries-flow/lib.php` `if_estado_topo()` só olha `em_execucao`/`pausa`; `if_normalizar()` não conhece sessão viva; `index.php` só renderiza `em_execucao`.

## Escopo único

Implementar a leitura da **sessão viva** no sync + painel (aditivo, tolerante a payload antigo), com testes e prova:

### 1. `scripts/sincronizar_fila_estado.py`

- Novo `SESSAO_VIVA_MINUTOS = 10`.
- Ler bancos em somente leitura: `<hermes_dir>/state.db` (perfil `default`) e `<hermes_dir>/profiles/*/state.db` (todos os perfis com banco; excluir `fiscal` e o aposentado `manager-developer-hermes`). Banco ausente/ilegível não derruba: ignora.
- Sessão viva = `ended_at IS NULL` e `COALESCE(last_activity_at, started_at) >= momento - 10 min`.
- Para cada sessão viva, extrair referência da **última mensagem `role='user'`** (fallback: últimas 10 mensagens):
  - id de ordem `\bIF-\d{8}-\d{3}\b`;
  - senão posição `posi[çc][ãa]o\s+(20\.\d+)` (+ slug opcional seguinte, ex. `plano-pacote-...`);
  - mapear posição → order_id pelos eventos `ordem` do JSONL (campo `decisao_em`, ex. "posição 20.9205 da fila aprovada"); se não mapear, é referência ainda não registrada;
  - classificar com o `status` atual (ordem existe e não fechada = registrada; existe e fechada = trabalho encerrado; não existe = não registrada).
- Publicar no estado o campo topo aditivo **`sessoes_vivas`** (lista, mais recente primeiro, limite 5), cada item:
  `perfil`, `sessao_id`, `inicio` (UTC Z), `ultima_atividade` (UTC Z), `ultima_atividade_idade_min` (int), `trabalhando` (bool), `referencia` (texto curto para exibição: ex. `posição 20.9205 plano-pacote-...` ou `ordem IF-...` ou `""`), `order_id` (str|null), `registrada` (bool), `situacao` (texto honesto: `em execução` / `aguardando despacho` / `não registrada no despachante` / `encerrada` / `sem referência`).
- Regra: `trabalhando=true` quando a referência é uma ordem aberta (registrada, não fechada), posição ainda não registrada, ou ordem citada inexistente no despachante; `trabalhando=false` quando a referência mapeia ordem já fechada ou não há referência. Nunca inventar: campos ausentes = null/"".
- `montar_estado()` recebe/usa `hermes_dir` para isso (já existe); CLI `--dry-run` deve mostrar `sessoes_vivas`.

### 2. `painel/industries-flow/lib.php` e `index.php`

- `if_normalizar()`: normalizar `sessoes_vivas` de forma tolerante (ausente/inválido → `[]`; item inválido ignorado; nunca quebra payload antigo).
- `if_estado_topo()`: precedência **`em_execucao` → Rodando** (atual); depois **`pausa` → Em pausa**; depois **existe `sessoes_vivas` com `trabalhando=true` → Rodando** (novo, com dados da sessão); senão **Livre**. Guardar no retorno a origem (sessão viva) e os dados para a página.
- `index.php`: quando o topo for Rodando por sessão viva, exibir na linha do topo: `Rodando · sessão viva do Hermes · <referencia ou "sem ordem identificada"> · perfil <perfil> · sessão <id> · última atividade há N min` e, quando `registrada=false`, `· ainda não registrada no despachante`; quando `situacao=aguardando despacho`, `· aguardando despacho no despachante`. Na seção "Em execução agora" vazia com sessão viva trabalhando, mostrar aviso honesto "Nenhuma ordem despachada no despachante; há sessão viva trabalhando: ...". Sessão viva com `trabalhando=false` (ex.: pós-fecho) NÃO muda o topo, mas mostra aviso visível "Sessão Hermes ativa no perfil X (última atividade há N min) sem ordem aberta identificada." — nunca "Livre silencioso".
- Manter o aviso de dado velho > 10 min e o qualificador "último estado conhecido" como estão.

### 3. Testes

- `scripts/test_sincronizar_fila_estado.py` (temporários, sem rede): sessão viva por posição ainda não registrada (caso do teste físico) → `trabalhando=true`, `registrada=false`, `situacao="não registrada no despachante"`; sessão com ordem pendente citada (prompt do cron) → `registrada=true`, `situacao="aguardando despacho"`; ordem fechada → `trabalhando=false`; sessão com última atividade há 11 min → fora da lista; perfil de gestor (ex. `techfinder-p04`) lido certo; sessão sem referência → `trabalhando=false` e listada; banco inválido/ausente não derruba.
- `scripts/test_painel_industries_flow.php`: fixture `em_execucao=[]`, `pausa=false`, `sessoes_vivas` com `trabalhando=true`/`registrada=false` → topo `Rodando` (não `Livre`), com `sessão viva`, referência e `ainda não registrada no despachante`; `pausa=true` + sessão viva → `Em pausa`; `em_execucao` presente → comportamento atual; sessão viva `trabalhando=false` → topo `Livre` + aviso `Sessão Hermes ativa`; estado antigo sem `sessoes_vivas` → tolerado; 11 min → aviso de dado velho continua; 9 min não avisa.

### 4. Docs

- `Site TechFinder Servicos/docs/PAINEL-INDUSTRIES-FLOW.md`: seção nova "Sessão viva — cobre todos os caminhos de despacho" com o campo `sessoes_vivas`, regras, tabela de cobertura (cron / rede de segurança / direto via ponte / retomada / hook do despachante) e comandos de teste.
- `Site TechFinder Servicos/docs/GESTOR.md`: registro curto da ordem (append).
- Não editar `2-Gestor` além do brief/relato/veredito; não editar `2.3 - Fiscal` código nesta ordem.

### 5. Deploy e prova

- Só depois das suítes passarem: `python scripts/deploy.py --upload --remote-dir / --somente painel/industries-flow` (nunca o site principal). O sync local já publica o campo novo antes do deploy (PHP antigo ignora campo desconhecido).
- Leitura no ar com UA de navegador e Basic Auth lido do `.env` **sem imprimir segredo**: sem auth `401`, com auth `200`, `/` `200`; conferir marcadores (`Estado gerado em`, `Recebido neste painel em`, ausência de `possivelmente desatualizados` no estado fresco) e registrar tamanho/bytes.
- Prova de ponta a ponta da cadeira do NMarlon (sem envio manual): durante esta ordem, `em_execucao` preenchido e o hook de `despachar` devem publicar `Rodando · IF-20261224-017 ...`; ao `fechar`, o hook publica `Livre` (ou a próxima). O gestor confere no ar e no log do sync.

## Proibido

- Tocar o site principal Tech Finder (só `painel/industries-flow/` e o deploy com `--somente painel/industries-flow`).
- Alterar `cron-disparar.py`, `ponte_api_perfil.py`, `despachante.py`, `fiscal.py` nesta ordem; alterar `PERFIS` do sync/cron (fora do escopo; a leitura de sessão viva descobre os perfis pelo disco).
- Segredos (`.env`, tokens, Basic Auth) em brief, relato, commit, log ou stdout; imprimir credencial.
- Editar o brief depois de registrado; `git add -A`/`git add .`/`commit -a`, `--amend`, `rebase`, `push --force`; push (o gestor faz); `taskkill /F`; heredoc em sessão unattended (grave scripts em arquivo).
- Inventar dado: sessão ausente/ilegível = campo ausente/null, nunca 0 ou "Livre" fabricado; não gravar estado falso no painel real (fixtures só em teste local).

## Critério de aceite (verificável)

1. **A1 (suítes):** `python scripts/test_sincronizar_fila_estado.py` OK (com os novos casos), `php scripts/test_painel_industries_flow.php` com `FAIL=0` e mais checagens que 35, `python scripts/test_hook_painel.py` 9 OK; `php -l` limpo em `lib.php`/`index.php`.
2. **A2 (gap fechado em Python):** `python scripts/sincronizar_fila_estado.py --dry-run` sobre os dados reais mostra `sessoes_vivas` com a sessão viva atual (perfil `default`) e `trabalhando=true` para a ordem desta execução; com fixture do caso físico (posição 20.9205 sem ordem registrada) o item sai com `trabalhando=true`, `registrada=false`, `situacao="não registrada no despachante"`.
3. **A3 (caso que deve falhar/avisar):** fixture PHP com `em_execucao=[]`, `pausa=false`, `sessoes_vivas[0].trabalhando=true`, `registrada=false` **DEVE** renderizar topo `Rodando` + `sessão viva` + `ainda não registrada no despachante` e **não** `Livre` no selo do topo; fixture com sessão antiga/sem referência mantém `Livre` mas mostra o aviso `Sessão Hermes ativa`; estado antigo sem `sessoes_vivas` não quebra; 11 min ainda mostra `Dados possivelmente desatualizados` e 9 min não.
4. **A4 (cobertura dos caminhos):** testes provam sessão viva lida em `default` (rede de segurança/cron IF) e em perfil de gestor (ponte direta/retomada); relato documenta a tabela caminho→onde a sessão nasce→teste que cobre.
5. **A5 (no ar):** deploy só do painel concluído (contagem de arquivos/bytes); leitura sem auth `401`, com auth `200`, `/` `200`; durante a ordem o painel mostra `Rodando` com `IF-20261224-017` e timestamp recente; depois do `fechar` mostra `Livre` (conferido pelo gestor).
6. **A6 (docs e git):** docs atualizados; commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261224-017` em `Site TechFinder Servicos` e `2-Gestor`; push `origin` 0/0; `git status --short` limpo nos caminhos tocados; zero segredo.

## Contrato de retorno (texto final do OpenCode)

Responder curto com: `RESULTADO`, `status`, `arquivos_alterados` (por repo, com hashes), `comandos_executados`, `evidencia` (saídas resumidas: OK/FAIL, bytes, status HTTP, commits), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, o que foi delegado e qualquer bloqueio (parar e relatar em vez de improvisar).

Ordem: IF-20261224-017
