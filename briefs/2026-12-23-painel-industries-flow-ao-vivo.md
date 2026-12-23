# Brief · IF-20261223-002 · Subpágina privada “Indústrias Flow — estado ao vivo” no Painel do Tech Finder

**order_id:** `IF-20261223-002`
**Origem:** DEV via MegaMan — aprovação NMarlon 2026-12-23 00:53 (áudio), fila posição 17; despachada pelo vigia após a IF-20261223-001.
**Projeto da entrega:** P-04 Tech Finder — Painel (`C:\MarlonScripts\Site TechFinder Servicos`). A ordem foi registrada no fluxo sob `IF` (é uma ordem do próprio Industries Flow); a subpágina mora no Painel do site, que vive no repo do P-04. O P-05 é o Painel Hermes local (sem remoto/publicação) e não é o alvo.
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`, trailer `Ordem: IF-20261223-002` em todo commit.
**Repos despachados e bases:**
- `C:\MarlonScripts\Site TechFinder Servicos` — base `345297d0fac758b7d426295f13facf949b588b73` (branch `main`, remoto `origin` GitHub).
- `C:\MarlonScripts\2-Gestor` — base `30e4b2cc418583073e1b634419ca2d94f94c56cf` (brief/relato do Gerente; o OpenCode não commita aqui).
- `C:\MarlonScripts\2.3 - Fiscal` — base `142f76aad8246c373388607b4293adba0849a44e` (só JSONL/relatório do Fiscal, escrito pelos scripts; o OpenCode não commita aqui).
**Autoridades:** esta ordem; `C:\MarlonScripts\2-Gestor\AGENTS.md`; `C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md`; `C:\MarlonScripts\Site TechFinder Servicos\AGENTS.md`; `docs/GESTOR.md` do P-04.

## Contexto já verificado (não re-investigue)

- O site está no ar em `https://techfinder.dev.br` (HTTP 200 em 2026-12-23 05:03 UTC). O Painel fica em `https://techfinder.dev.br/painel/` e já responde **401** sem autenticação (Basic Auth, `WWW-Authenticate: Basic realm="Tech Finder - painel"`), via `painel/.htaccess` + `painel/.htpasswd` gerado no deploy a partir de `TF_PANEL_USER`/`TF_PANEL_PASS` do `.env` do repo do site.
- `https://techfinder.dev.br/painel/industries-flow/` também já responde 401 hoje (herda o Basic Auth do diretório pai; o diretório ainda não existe no repo).
- Stack do Painel: PHP 8.3.38 no servidor (HostGator compartilhado, LiteSpeed/Apache, Cloudflare na frente), sem build, sem JS; CSP do Painel é `default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; script-src 'none'`. O CSS do painel é `painel_estilo()` em `painel/estilo.php`; `painel/lib.php` e `painel/estilo.php` são bloqueados por `painel/.htaccess`.
- O deploy é por FTP (`python scripts/deploy.py --upload --remote-dir /`), lê `.env` (`TF_FTP_HOST/USER/PASS/PORT`, `TF_PANEL_USER/PASS`, `TF_METRICS_TOKEN`, `TF_DB_*`), monta staging em `.deploy-tmp/`, gera `api/config.php` e `painel/.htpasswd` (nunca commitados) e envia as pastas de `PUBLISHABLE_DIRS`. O `.env` do repo NÃO tem `TF_IF_TOKEN` hoje (medido: 0 ocorrências).
- Não existe PHP CLI nesta máquina do PC (medido); a prova de execução é no servidor (PHP 8.3). O OpenCode pode fazer lint/prova local se instalar um PHP portátil fora do repo, mas não é obrigatório.
- A pasta de dados fora do web root já foi provada na conta em `C:\MarlonScripts\2.3 - Fiscal`/P-16: `/home4/marlo470/<dir>` é gravável por PHP e inacessível por URL. Use o mesmo padrão: dados em `dirname(__DIR__, 3) . '/industries-flow-data'` (a partir de `public_html/painel/industries-flow/` isso resolve para `/home4/marlo470/industries-flow-data`), fora de `public_html`.
- `C:\MarlonScripts\Site TechFinder Servicos` está limpo em `main`, `HEAD == origin/main` em 2026-12-23 05:05 UTC. O repo `2-Gestor` tem arquivos não rastreados de outra ordem (`briefs/2026-12-23-p16-sync-webdav-e-tarefas.md`, `cache/...`) — **não toque** neles.
- A página será privada atrás do Basic Auth existente do Painel. O MegaMan atualizará o estado por endpoint autenticado com token dedicado; nenhum segredo vai para o repo, brief, relato, log ou commit.

## Escopo único

Entregar a subpágina privada **“Indústrias Flow — estado ao vivo”** no Painel do Tech Finder, alimentada pelo `fila-estado.json` do MegaMan, com endpoint autenticado de atualização, documentação do passo exato de atualização e provas no ar. Tudo que for delegável é delegado ao OpenCode; o Gerente mede na fonte, registra e fecha.

### 1. Página em `painel/industries-flow/` (repo do site)

Criar `painel/industries-flow/` com:

- `index.php` — página privada (PHP 8, sem JavaScript; CSS do Painel via `painel_estilo()` de `../estilo.php`, mais um bloco `<style>` pequeno se precisar de classes novas). Aceita `?refresh=0` para desligar o auto-refresh; por padrão `<meta http-equiv="refresh" content="60">` (a página recarrega sozinha a cada 60 s).
- `lib.php` — funções puras de leitura/normalização/formatação da página (prefixo `if_`; não requer banco). Bloqueado por `.htaccess`.
- `receber.php` — endpoint POST de atualização (item 2).
- `.htaccess` — privacidade e cabeçalhos (item 3).
- `config.php.example` — modelo sem segredo (`token` vazio + `diretorio_dados`).
- `config.php` — **gerado no deploy** a partir do `.env` (`TF_IF_TOKEN`); entrar no `.gitignore`; nunca commitar.

**Conteúdo mínimo da página (obrigatório):**

1. **Cabeçalho** com o título “Indústrias Flow — estado ao vivo”, navegação para `../` (Painel) e `../config.php` (Configurações), e uma linha de meta com:
   - “Atualizado pelo MegaMan em …” (campo `atualizado_em` do JSON de origem, quando houver);
   - “Recebido neste painel em …” (timestamp do servidor gravado pelo endpoint);
   - idade em minutos/horas e aviso claro quando os dados estiverem velhos ou a fonte declarar `fresco: false`.
2. **Aviso de pausa** quando `pausa: true` (motivo em `pausa_motivo`), em destaque.
3. **Em execução agora** — para cada item de `em_execucao`: título (ou “título não informado no estado” quando faltar), `order_id`, `projeto`, status, “desde …” e duração decorrida. Se vazio: “Nenhuma ordem em execução neste momento.” Nunca invente dados que não estão no JSON.
4. **Fila pendente, em ordem** — lista ordenada (posição `posicao` quando houver; senão a ordem do array) com título, `order_id`/projeto e **gate** (`gate`, `gates`, `bloqueio`, `motivo_bloqueio`, `impedimento`); mostre “Gate: …” em pílula; sem gate, “sem gate”. Se vazia: “Nenhuma ordem pendente na fila.”
5. **Concluídas recentes** — tabela com `order_id`, projeto, título, **veredito do fiscal** (gravidade + seq quando houver; ex.: “sem achado · seq 114”; nunca invente veredito) e quando (data/hora). Limite de 10, mais recentes primeiro quando houver data. Se o veredito por ordem não vier no item, use `ultimo_veredito` do topo apenas quando `escopo`/`order_id` casar com a ordem; senão “não informado no estado”.
6. **Estado ausente/velho:** se o arquivo de estado não existir, a página NÃO pode fingir estado atual: deve dizer claramente “Sem dados ainda — o fila-estado.json ainda não foi enviado para este painel.” Se o arquivo existir mas estiver inválido/ilegível, dizer que não foi possível ler os dados. Se os dados tiverem mais de `IF_ESTADO_VELHO_MINUTOS` (defina 30) sem atualização, mostrar aviso “Dados possivelmente desatualizados” com a idade. Sempre mostre a última atualização que existir.
7. **Acessibilidade/segurança de saída:** todo texto vindo do JSON passa por `htmlspecialchars` (`ENT_QUOTES`, UTF-8); nada de HTML/JS vindo do JSON; sem `innerHTML`; sem scripts (CSP `script-src 'none'`). Datas do JSON são UTC; exiba em `America/Sao_Paulo` (fuso do site) no formato brasileiro, e a idade em minutos/horas.

**Normalizador tolerante (o JSON do MegaMan pode vir em mais de um formato; aceite todos):**

- Topo: objeto; se vier uma lista, trate como `ordens`.
- Aliases de topo: `atualizado_em`/`atualizadoEm`/`updated_at`/`gerado_em`; `em_execucao`/`emExecucao`/`em_andamento`; `fila`/`fila_pendente`/`filaPendente`/`pendentes`/`aguardando`; `concluidas`/`concluidas_recentes`/`concluidasRecentes`/`recentes`/`ultimas`; `ordens`; `ultimo_veredito`; `pausa`/`paused`; `pausa_motivo`.
- Item: `order_id`/`id`/`ordem`; `projeto`/`project`; `titulo`/`title`/`nome`/`assunto`/`descricao` (corte títulos longos em ~160 caracteres na exibição); `status`/`estado`/`situacao`; `desde`/`desde_quando`/`iniciado_em`/`despachado_em`/`inicio`; `gate`/`gates`/`bloqueio`/`motivo_bloqueio`/`impedimento`; `veredito`/`veredito_fiscal`/`gravidade`; `fechada_em`/`concluida_em`/`ts`/`atualizado_em`. Strings simples viram `order_id` quando aplicável. `gate` pode ser array (junte com “, ”). Se topo tiver um mapa `gates` por `order_id`, use quando o item não trouxer gate.
- **Fallback para o formato do `despachante.py status`** (é um JSON real que o MegaMan pode enviar): `em_execucao` é lista de `order_id` (string) ou de objetos; `ordens` traz `{order_id, projeto, estado, despachada, fechada, fila, motivo_bloqueio, atualizado_em}`; `ultimo_veredito` traz `{escopo, gravidade, seq, ts, relatorio, achados, pausa}`. Derive:
  - em execução: use `em_execucao` (string vira card com `order_id`, projeto/status do `ordens` quando existir; sem título → “título não informado no estado”);
  - fila pendente: use `fila`/`pendentes` quando existirem; **somente se não existirem**, derive de `ordens` com `estado == "pendente"` e `fechada == false` (sem inventar gate: use `motivo_bloqueio` quando houver);
  - concluídas: use `concluidas` quando existir; senão `ordens` com `estado == "concluida"`, mais recentes por `atualizado_em`/`fechada_em`, anexando `ultimo_veredito` se `escopo == order_id`.
- Nunca invente título, veredito, gate ou data que não estejam no JSON; campos ausentes aparecem como “não informado no estado”/“—”.

### 2. Endpoint `receber.php` (POST autenticado)

- URL final: `https://techfinder.dev.br/painel/industries-flow/receber.php` (privado pelo Basic Auth herdado do Painel + token dedicado).
- Somente `POST`; `GET`/outros → `405` com `Allow: POST` e JSON `{"ok":false,"erro":"metodo"}`.
- Exige o header `X-IF-Token: <token>` (não use `Authorization` para o token: o Basic Auth já usa esse header). Compare com `hash_equals` contra `token` do `config.php`; ausente/errado → `401` JSON `{"ok":false,"erro":"token"}` (sem `WWW-Authenticate` no caso de Basic presente; o Apache já desafia quando o Basic falta).
- Aceita corpo JSON objeto (até **256 KB**; acima → `413`; JSON inválido → `400`). Rejeite com `422` um objeto sem nenhuma chave conhecida (`atualizado_em`, `em_execucao`, `fila`, `pendentes`, `concluidas`, `ordens`, `ultimo_veredito`, `pausa`). Não rejeite por `Content-Type` ausente.
- Grava o envelope de forma atômica em `diretorio_dados . '/estado.json'` (crie o diretório com `0700` se faltar; arquivo `0600`; escrita em temporário no mesmo diretório + `rename`; `flock` se simples). Envelope:
  ```json
  {"recebido_em":"2026-12-23T05:10:00Z","bytes":12345,"sha256":"<sha256 do corpo>","dados":{ ...corpo JSON... }}
  ```
  Use `DATE_ATOM`/UTC com `Z`. Não guarde o header, o token nem credencial no arquivo/log.
- Resposta `200` JSON: `{"ok":true,"recebido_em":"...Z","bytes":N,"sha256":"...","atualizado_em":"..."}` (inclua `atualizado_em` se o corpo trouxer). Erros do servidor → `500` JSON genérico e `error_log('if-painel: ...')` sem segredo.
- O endpoint não deve expor o token, nem diferenciar “config ausente” de “token errado” para o cliente; no log interno pode registrar o motivo sem segredo.
- `config.php` gerado no deploy (item 4) fornece `token` e `diretorio_dados`. Se o config faltar, `500` genérico.

### 3. `.htaccess` da subpasta

- `DirectoryIndex index.php`, `Options -Indexes`.
- Basic Auth explícito (defesa em profundidade, mesmo herdando do pai): `AuthType Basic`, `AuthName "Tech Finder - painel"`, `AuthUserFile /home4/marlo470/public_html/painel/.htpasswd`, `Require valid-user` (use blocos `IfModule mod_authz_core.c` com fallback `Order deny,allow`/`Deny from all` só se quiser; o servidor é Apache 2.4/LiteSpeed e o pai já usa `Require`).
- Negar por URL `lib.php`, `config.php` e `config.php.example` (`<Files ...> Require all denied`), mantendo `receber.php` e `index.php` acessíveis com auth.
- Headers (com `IfModule mod_headers.c`): `Cache-Control: no-store, no-cache, must-revalidate`, `X-Robots-Tag: noindex, nofollow`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`, `Content-Security-Policy: default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; script-src 'none'`. `Header unset Content-Security-Policy` antes de setar, como no pai, para não duplicar.
- Nada de listagem de diretório; nada de arquivo de dados dentro de `public_html`.

### 4. Deploy e segredos

- **`.env` (local, fora do git):** gerar um token aleatório forte (`secrets.token_hex(32)`), acrescentar `TF_IF_TOKEN=<token>` e `TF_IF_URL=https://techfinder.dev.br/painel/industries-flow/receber.php` ao `C:\MarlonScripts\Site TechFinder Servicos\.env`. **Nunca imprimir o valor.** O `.env` real está no `.gitignore`.
- **`.env.example`:** acrescentar `TF_IF_TOKEN=` (placeholder) e `TF_IF_URL=https://techfinder.dev.br/painel/industries-flow/receber.php` com comentário curto.
- **`.gitignore`:** acrescentar `painel/industries-flow/config.php` (e, se necessário, o diretório de dados local de teste).
- **`scripts/deploy.py`:**
  - gerar `painel/industries-flow/config.php` no staging a partir de `TF_IF_TOKEN`, com o mesmo padrão de `build_api_config`/`build_htpasswd`: `<?php ... return ['token' => '<token>', 'diretorio_dados' => dirname(__DIR__, 3) . '/industries-flow-data'];`; o conteúdo nunca é impresso; se `TF_IF_TOKEN` faltar, abortar com mensagem clara (nada é enviado);
  - manter o comportamento atual sem a flag nova;
  - acrescentar `--somente PREFIXO` **repetível** (`action="append"`): após montar o staging, enviar apenas os arquivos cujo caminho relativo seja igual ao prefixo ou comece por `PREFIXO/` (prefixo normalizado, sem `..`, sem caminho absoluto). O `config.php` gerado em `painel/industries-flow/` deve entrar quando o prefixo for `painel/industries-flow`. O dry-run continua listando tudo; no upload com `--somente`, imprima a lista filtrada e o total. Prefixo que não casa nenhum arquivo → abortar com erro (nada é enviado).
- **Uso no deploy desta ordem:** subir SÓ o necessário, sem tocar no restante do site:
  `python scripts/deploy.py --upload --remote-dir / --somente painel/industries-flow --somente painel/index.php --somente painel/config.php`
  (confira o dry-run antes; o `--noindex` NÃO é usado na raiz). O FTP existente é a conta presa a `public_html`; não criar conta nova.
- **Arquivo local de segredos/atalho (fora do repo, não commitado):** criar `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\if-painel-secrets.env` com `IF_PAINEL_URL`, `IF_PAINEL_USER` (de `TF_PANEL_USER`), `IF_PAINEL_PASS` (de `TF_PANEL_PASS`), `IF_PAINEL_TOKEN` (de `TF_IF_TOKEN`) — permissão restrita, nunca imprimir. Criar também `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\if-painel-atualizar.sh`: script bash sem segredo que carrega esse env e chama `curl --fail-with-body -sS -X POST -u "$IF_PAINEL_USER:$IF_PAINEL_PASS" -H "X-IF-Token: $IF_PAINEL_TOKEN" -H "Content-Type: application/json" --data-binary @"$1" "$IF_PAINEL_URL"` (o `$1` é o caminho do `fila-estado.json`). No relato/brief/commit só o **caminho** desses arquivos, nunca valores.
- **`scripts/publicar_fila_estado.py` (script do repo, sem segredo, commitado):** lê o `.env` do repo (reutilize `read_env` de `deploy.py` ou parser equivalente), exige `TF_PANEL_USER`, `TF_PANEL_PASS`, `TF_IF_TOKEN` (e `TF_IF_URL`, com default `https://techfinder.dev.br/painel/industries-flow/receber.php`), recebe o caminho do JSON como argumento (`python scripts/publicar_fila_estado.py <caminho>`), envia o arquivo **byte a byte** com Basic Auth + `X-IF-Token`, imprime a resposta JSON do endpoint e sai 0 em `ok:true` / ≠0 em erro. Nunca imprime credencial; valida antes que o arquivo existe e é JSON objeto. Este é o comando documentado para o MegaMan (funciona no PC; para outro ambiente, o mesmo endpoint aceita qualquer cliente HTTP com Basic + `X-IF-Token`).
- **`docs/PAINEL-INDUSTRIES-FLOW.md` (novo, no repo do site):** explicar o que é, URL privada, como o estado chega (endpoint), schema aceito (canônico + aliases/fallback), limite de 256 KB, staleness de 30 min, auto-refresh, e o **passo exato de atualização para o MegaMan**: rodar `python "C:/MarlonScripts/Site TechFinder Servicos/scripts/publicar_fila_estado.py" "<caminho do fila-estado.json>"` (ou o curl equivalente) após cada rodada do despachante/vigia; credenciais lidas do `.env`/arquivo local, nunca no doc. Incluir exemplo de payload **marcado como EXEMPLO** e nada de valor real de produção.
- **`docs/GESTOR.md` do P-04:** atualizar a linha `**Estado:**` com a data 2026-12-23 e registrar a ordem `IF-20261223-002`, a URL privada, a fonte `fila-estado.json`, o endpoint e a referência ao doc novo (sem segredo).
- **Navegação do Painel:** em `painel/index.php` (rodapé, nav “Rodapé do painel”) e em `painel/config.php` (nav do topo e rodapé), acrescentar o link `industries-flow/` com o rótulo “Indústrias Flow”. Mudança mínima, sem alterar lógica das telas.

### 5. Testes e provas (executar de verdade e colar a saída crua no retorno)

Use as credenciais lidas do `.env`/arquivo local (nunca as imprima). Salve os testes em `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\` (fora do repo).

1. **Deploy:** `python scripts/deploy.py --dry-run --somente ...` e depois `--upload --somente ...`; mostrar a lista de arquivos enviados (só os da subpasta e os dois `painel/*.php`). Conferir por FTP a listagem de `public_html` antes/depois: nada além de `painel/industries-flow` novo e os dois arquivos do Painel alterados.
2. **Privacidade:**
   - `curl -s -o /dev/null -w "%{http_code}" https://techfinder.dev.br/painel/industries-flow/` → **401**; `curl -s -i` sem auth mostra `WWW-Authenticate: Basic realm="Tech Finder - painel"`.
   - Com Basic Auth (sem token): `GET` na página → **200**, HTML contém “Indústrias Flow — estado ao vivo” e “Sem dados ainda” (se o estado ainda não existir).
   - `curl -s -o /dev/null -w "%{http_code}" https://techfinder.dev.br/painel/industries-flow/lib.php` com Basic Auth → **403**; `config.php` → **403**; `config.php.example` → **403**.
   - `GET https://techfinder.dev.br/` → **200** (site principal intacto).
3. **Endpoint:**
   - `POST` sem Basic Auth → **401** (Apache); com Basic Auth sem `X-IF-Token` → **401** JSON; com token errado → **401** JSON; `GET` com Basic+token → **405**; corpo inválido → **400**; corpo > 256 KB → **413**.
   - `POST` com Basic + token + payload **EXEMPLO** (marcado `"exemplo": true` no JSON, com `atualizado_em` recente, `em_execucao` com título “EXEMPLO — ordem em execução”, `fila` com posição 17 e gate “EXEMPLO — gate login/supervisão”, `concluidas` com order_id e veredito `sem_achado` seq 114) → **200** `ok:true` com `bytes` e `sha256`; a página (com Basic Auth) mostra os títulos/gates/veredito de exemplo e o horário.
   - **Atualização reflete mudança:** enviar um segundo payload de exemplo com um título/ordem/status diferente (mesmos campos, outro valor) → a página mostra o novo valor e o novo horário; confirmar que o antigo sumiu. Registrar os dois horários.
   - **Limpeza do exemplo:** ao final, enviar um snapshot **real** do estado atual (`python "C:/MarlonScripts/2.3 - Fiscal/scripts/despachante.py status"` salvo em arquivo temporário) pelo mesmo endpoint, para a página não ficar com dado de exemplo. Se o snapshot real não contiver título/gate, a página deve mostrar “não informado no estado” — isso é esperado. Confirmar que a página não exibe mais nenhum “EXEMPLO”.
   - Conferir que a página mostra a idade (“há … min”), o aviso de dados velhos quando forçar `atualizado_em` antigo num payload de teste (ex.: 2 h atrás) e “Sem dados ainda” quando o estado não existe (pode ser medido antes do primeiro POST ou apagando o arquivo via PHP/endpoint de teste; se não for simples apagar, medir antes do primeiro POST e registrar).
4. **Deploy completo/FTP:** confirmar que `api/config.php` e `painel/.htpasswd` não foram sobrescritos no upload parcial (não são necessários; o `.htpasswd` existente já autentica); se o `--somente` incluir só o que foi pedido, não deve subir esses dois.
5. **Git:** `git log --oneline -5`, `git status --short` vazio; cada commit `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261223-002`; push em `origin main` e `git rev-list --left-right --count origin/main...HEAD` = `0 0`.

## Proibido

- Tocar no site principal Tech Finder (arquivos fora de `painel/` no servidor; no repo, só `painel/industries-flow/`, `painel/index.php`, `painel/config.php`, `scripts/`, `docs/`, `.env.example`, `.gitignore`). Nada em `index.html`, `api/`, `assets/`, `certificados/`, `projetos/`, `en/`, `es/`, `.htaccess` raiz.
- Criar conta/senha nova na HostGator; usar o acesso FTP/credenciais existentes do `.env`. Não usar `TF_CPANEL_TOKEN` para contornar FTP.
- Expor segredo (token, senha do painel, senha FTP, qualquer valor de `.env`) em brief, relato, commit, doc, log, stdout do OpenCode ou chat. Não imprime valores; o log do `oc-brief` também não pode conter segredo.
- Deixar a página pública, indexável, com `X-Robots-Tag` ausente ou sem Basic Auth. Não usar JavaScript na página (CSP `script-src 'none'`); não carregar recursos externos.
- Inventar dados/estados/vereditos; dado de exemplo só marcado `"exemplo": true` e removido/sobrescrito ao final.
- `git add -A`/`.`, `commit -a`, `--amend`, `rebase`, `push --force`; push fora de `origin main`. Não commitar `.env`, `config.php` gerado, `painel/.htpasswd`, `.deploy-tmp/`.
- Editar brief/relato depois de registrados; mexer em `2-Gestor`/`2.3 - Fiscal` (só o Gerente/scripts do fluxo).
- Rodar `despachante.py fechar`/`registrar-ordem`/`despachar` — isso é do Gerente.

## Critério de aceite (colar saída crua no retorno)

1. Página privada responde **401** sem auth e **200** com Basic; mostra “Indústrias Flow — estado ao vivo”; `lib.php`/`config.php`/`config.php.example` negados (403).
2. Endpoint: sem token 401, token errado 401, GET 405, inválido 400, grande 413, válido 200 com `bytes`/`sha256`/`recebido_em`.
3. Payload EXEMPLO aparece na página (título, gate, veredito, horário) e um segundo envio altera o que a página mostra; aviso de dados velhos funciona com `atualizado_em` antigo; “Sem dados ainda” aparece antes do primeiro envio.
4. Snapshot real final enviado; página sem “EXEMPLO”.
5. Site principal `200`; lista FTP de `public_html` só com `painel/industries-flow` novo e os dois arquivos do Painel; `api/config.php` e `painel/.htpasswd` intactos.
6. Commits `OPENCODE-*` com trailer `Ordem: IF-20261223-002`, `git status` limpo, push `origin main` (0/0).
7. `docs/PAINEL-INDUSTRIES-FLOW.md` e `docs/GESTOR.md` atualizados; `scripts/publicar_fila_estado.py` commitado com o comando exato para o MegaMan; `.env.example`/`.gitignore` atualizados.

## Contrato de retorno (9 campos — o Gerente lê e registra)

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo / Onde está registrado` + `Ordem: IF-20261223-002` no corpo.

- `evidencia`: saída crua dos curls (401/200/403/405/400/413), os dois envios de exemplo com horários, o snapshot real, status do git/push.
- `arquivos_alterados`: lista por repo e por arquivo, com hashes de commit.
- `Onde está registrado`: este brief, este relato no 2-Gestor, docs do P-04.
- `nao_testado`: o que não foi exercitado (ex.: UI clicking; PHP local sem CLI).
- Não inclua nenhum segredo; se precisar citar, diga só o caminho do arquivo local.

## Se algo travar

Se o FTP, o Basic Auth, o endpoint ou o deploy falharem, **não contorne com exposição pública, arquivo em `public_html`, GET com token na URL ou gambiarra insegura**: pare o item, registre a saída exata do erro (sem credencial), feche o que der e relate o bloqueio com evidência. O Gerente mede na fonte e registra o achado para correção.
