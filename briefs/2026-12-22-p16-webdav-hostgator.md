# Brief 2026-12-22 (4) — P-16 MacroHard Todo: WebDAV na HostGator (servidor pago, PC desligado) + teste de ponta a ponta + docs

**Ordem:** IF-20261222-008 · fila aprovada (origem DEV via MegaMan; aprovacao do NMarlon 2026-12-22 10:41; projeto P-16) · **Executor:** OpenCode (`OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`).
**cwd de execucao:** `C:\MarlonScripts\MacroHard-Todo` (branch `master`; `origin` = https://github.com/NMarlon/MacroHard-Todo.git — **push so aqui**; `fork`/`upstream` nunca).
**Bases do despacho:** `MacroHard-Todo` = `39b2bf295b91b60a5685a628d5d1de9b80fb4789`; `2-Gestor` = `4a26bb146b554679aabbc7cb354417512c30df08`; `2.3 - Fiscal` = `f9900a325d552b05203ab8dca40eab17c09bd7d9`.
**Repos tocados:** `C:\MarlonScripts\MacroHard-Todo` (codigo/doc do WebDAV remoto), `C:\MarlonScripts\2-Gestor` (brief/relato do Gerente), `C:\MarlonScripts\2.3 - Fiscal` (so o JSONL escrito pelos scripts do despachante).
**Autoridades:** esta ordem; `C:\MarlonScripts\2-Gestor\AGENTS.md`; `C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md`; `docs/GESTOR.md` do P-16.

## Contexto ja verificado (nao re-investigue)

- O P-16 ja tem o WebDAV **local** provado em `127.0.0.1:8789` e via Tailscale `:8445 -> 8789` (ordens IF-20261222-003/004; unit 19/19, e2e 28/28). Ele **continua como fallback** e nao deve ser quebrado.
- O plano da Feature 3 (`local/docs/FEATURE-3-SERVIDOR-PAGO.md`, escrita na IF-20261222-003) descreve exatamente este alvo: endpoint WebDAV PHP + MySQL na HostGator compartilhada, isolado do site, com Basic auth, ETag/If-Match, 64 MB, dados fora do web root. **Este brief executa aquele plano** (o documento esta marcado "PLAN ONLY" e deve ser atualizado ao final).
- O servidor e a HostGator (`techfinder.dev.br`, Plano M, cPanel user `marlo470`, home `/home4/marlo470`, IP `192.185.209.244`). O site principal Tech Finder mora em `/public_html` e **nao pode ser tocado**.
- Acesso existente no PC (NAO imprimir valores): FTP de publicacao em `C:\MarlonScripts\Site TechFinder Servicos\.env` (`TF_FTP_HOST/USER/PASS/PORT`) — a conta FTP esta presa ao `public_html` (raiz vista = `/` do FTP); MySQL `TF_DB_*` e cPanel `TF_CPANEL_TOKEN` no mesmo `.env` (o token do cPanel respondeu 401/403 nesta sessao do Gerente; nao conte com ele).
- O Apache da HostGator atende por Cloudflare (O2O da HostGator) e ja roda PHP + Basic auth (o `/painel/` responde `401` + `WWW-Authenticate: Basic realm="Tech Finder - painel"`). **Nao existe mod_dav/servico WebDAV nativo na conta** (PROPFIND em path real = 405).

## Escopo unico

Entregar o WebDAV do MacroHard Todo na HostGator, **isolado do site**, funcionando com o PC desligado, com teste de ponta a ponta e documentacao do P-16.

### 1. Pacote `macrohard-dav/` (PHP 8 + MySQL) no repo `MacroHard-Todo`

Criar em `local/macrohard-dav/` os arquivos do plano da Feature 3 (voce pode partir do plano, que ja traz o desenho e o schema):

- `dav.php` — front controller WebDAV: `OPTIONS`, `PROPFIND` (207, Depth 0/1), `MKCOL`, `GET`/`HEAD` (ETag forte `"<sha256>"`, If-None-Match -> 304), `PUT` (201/204, If-Match -> 412, limite 64 MB -> 413), `DELETE` (204/404/409). HTTP Basic em todas as requisicoes (`hash_equals`), `401` + `WWW-Authenticate: Basic realm="MacroHard Todo"` sem credencial. Sanitizacao de caminho igual ao `local/webdav_server.py` (rejeitar NUL, `\`, `..`, `%2e%2e`, dois-pontos; realpath dentro do data dir). Bytes em disco fora do web root; metadados/ETag em MySQL com transacao para If-Match. Nunca logar senha nem `Authorization`.
- `install.php` (ou `install-cli.php` + `install.php`) — instalador unico: cria tabelas (`schema.sql`), cria/atualiza o usuario WebDAV com `password_hash`, faz self-test HTTP (PROPFIND/MKCOL/PUT/GET/If-Match 412/DELETE) e se trava/instrui a apagar depois da instalacao. Precisa funcionar por **HTTP** (sem SSH na conta), protegido por token de instalacao.
- `config.php.example` + `schema.sql` + `.htaccess` (rewrite para `dav.php`, passthrough de `Authorization`[`CGIPassAuth On`/`SetEnvIf`], sem cache para `/macrohard-dav/`) + `README.md` curto de instalacao/teste.
- `status.php` opcional: JSON de saude sem segredo.

Regras: nenhuma credencial real no repo; o `.htaccess` do projeto pode negar `*.env` (`/macrohard-dav/*.env`) por seguranca.

### 2. Instalacao no servidor (executar de verdade)

1. Diretorio do endpoint: **`/macrohard-dav`** na raiz da conta FTP (o FTP cai direto em `public_html`), ou seja no disco `public_html/macrohard-dav/`. **Nao tocar** em nenhum outro arquivo/pasta de `public_html` (site, `api/`, `painel/`, `.htaccess` raiz, `certificados/`, etc.).
2. Dados e config fora do web root: `/macrohard-dav-data/` e `/macrohard-dav-config/` (ao lado de `public_html`). Se a conta FTP nao alcancar essas pastas, crie `public_html/macrohard-dav/{data,config}/` com `.htaccess` `Require all denied` (defesa equivalente) e documente.
3. Banco MySQL: use o acesso `TF_DB_*` ja existente (crie as tabelas `mht_users`/`mht_files` num banco proprio/prefixo `mht_`; nao altere tabelas do Tech Finder). Se o usuario MySQL nao puder criar tabelas, use o `TF_FF_DB_*` (banco do FileFuse) com prefixo `mht_` e documente o que foi usado.
4. Suba os arquivos por FTP usando o `.env` existente (leia as variaveis; **nunca** imprima os valores; nao grave segredo em log).
5. Gerar a senha do usuario WebDAV (`marlon`) sem imprimi-la: grave em `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\p16-hostgator-secrets.txt` (fora de qualquer repo, formato `MHT_WEBDAV_URL=`, `MHT_WEBDAV_USER=`, `MHT_WEBDAV_PASS=`) e no mesmo padrao do projeto (`webdav.env` local fora do git). No relato diga so onde o NMarlon a encontra.

### 3. Teste de ponta a ponta (medir, colar saida)

- `curl -i -X PROPFIND -H "Depth: 0" https://techfinder.dev.br/macrohard-dav/mht/` **sem auth -> 401** + `WWW-Authenticate`.
- `curl` com auth: `MKCOL`, `PUT` de `MacroHardTodo/data.json` com uma tarefa de **teste** (marcada como tal, ex.: `[TESTE P-16]`), `GET` de volta conferindo os bytes (hash), `If-Match` errado -> 412, `DELETE` no fim; usar caminho de teste (`/macrohard-dav/mht-teste/`), nunca dados reais.
- Rodar o e2e do projeto contra o endpoint real: `python local\tests\e2e_installed_service.py --env <webdav.env remoto> --url https://techfinder.dev.br/macrohard-dav/mht-teste` (se ele recusar o esquema/path, adapte o teste no repo mantendo a recusa ao caminho de producao). Registrar resultado e horarios.
- `GET` anonimo de um arquivo existente -> 401; listagem anonima -> 401.
- Confirmar que o site principal continua igual: `curl -s https://techfinder.dev.br/` -> 200 e o `PROPFIND` fora do endpoint continua 405; conferir que nada em `public_html` mudou alem de `macrohard-dav/` (listar antes/depois por FTP).

### 4. Prova de "PC desligado"

O servidor do endpoint e a HostGator: o teste do item 3 feito por HTTPS ja prova que a sincronizacao nao depende do PC. Registre isso explicitamente (e que o WebDAV local 8789/Tailscale segue funcionando como fallback).

### 5. Docs (P-16)

- `local/docs/FEATURE-3-SERVIDOR-PAGO.md`: atualizar de "PLAN ONLY" para "IMPLEMENTADO E TESTADO" com URL final (sem segredo), o que foi medido, limitacoes.
- `docs/GESTOR.md`: registrar a ordem IF-20261222-008, URL final, resultado do teste e passo a passo curto do NMarlon (PC e celular: Settings -> WebDAV Sync -> URL -> usuario -> senha (onde pegar) -> Test connection -> Save & Sync).
- `local/README.md`: nova linha do pacote `macrohard-dav/`.

## Nao tocar / proibicoes

- **Nao tocar no site principal Tech Finder** (nenhum arquivo fora de `public_html/macrohard-dav/` no servidor; nenhum arquivo do repo do site em `C:\MarlonScripts\Site TechFinder Servicos`; nada em `api/`, `painel/`, `.htaccess` raiz).
- **Sem migrar tarefas reais** do Microsoft To Do, sem apagar/sobrescrever dados reais de tarefas; so dados de teste identificados.
- Nao quebrar o WebDAV local atual (`127.0.0.1:8789` / Tailscale).
- Segredos: nenhum valor de senha/token no brief, relato, commit, log ou arquivo versionado.
- Nao criar conta nova na HostGator; usar o acesso existente.
- Nao tocar `C:\MarlonScripts\2.1 - Industries Flow`; `2-Gestor`/`2.3 - Fiscal` so o Gerente/scripts.
- Nao `git add -A`/`.`, `commit -a`, `--amend`, `rebase`, `push --force`; push so em `origin`.

## Commits e push

Repo `MacroHard-Todo`, identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`, trailer `Ordem: IF-20261222-008` no corpo (segundo `-m`), `git add` por caminho explicito; push `"C:/Program Files/Git/cmd/git.exe" push origin master`; `git status --short` vazio e sem `ahead` no fim. Se voce tocar algum arquivo fora do repo MacroHard-Todo, avise no retorno.

## Criterio de aceite (colar saida crua no retorno)

1. `PROPFIND` sem auth -> `401` e com auth -> `207`.
2. Ciclo completo com dados de teste (MKCOL/PUT/GET hash igual/If-Match 412/DELETE) com horarios.
3. e2e do projeto contra o endpoint HostGator (resultado real).
4. Site principal intacto (200 em `/`; 405 fora do endpoint; lista FTP de `public_html` so com `macrohard-dav/` a mais).
5. `git log --oneline -3`, `git status -sb`, hash do commit, trailer da ordem, push.
6. Docs atualizados (Feature 3, GESTOR, README) com URL final sem segredo.

## Contrato de retorno (9 campos)

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo / Onde está registrado` + `Ordem: IF-20261222-008` no texto. `Onde está registrado: briefs/2026-12-22-p16-webdav-hostgator.md` (este brief) e `docs/GESTOR.md` no repo.

## Se o acesso existente nao bastar

Se faltar algo que so o NMarlon tem (ex.: senha do MySQL, permissao do cPanel, mod_security bloqueando PROPFIND/PUT), **nao invente nem crie conta nova**: registre a evidencia do que foi tentado, feche o que der (pacote + docs + plano), escreva no relato o passo exato que depende dele e siga o item seguinte que nao dependa disso.
