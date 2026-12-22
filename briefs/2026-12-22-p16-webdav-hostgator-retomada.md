# Brief 2026-12-22 (5) — P-16 MacroHard Todo: retomada da ordem IF-20261222-008 (WebDAV na HostGator) apos timeout do wrapper

**Ordem:** IF-20261222-008 · fila aprovada (origem DEV via MegaMan; aprovacao do NMarlon 2026-12-22 10:41; projeto P-16) · **Executor:** OpenCode (`OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`).
**cwd de execucao:** `C:\MarlonScripts\MacroHard-Todo` (branch `master`; `origin` = https://github.com/NMarlon/MacroHard-Todo.git — **push so aqui**; `fork`/`upstream` nunca).
**Bases do despacho:** `MacroHard-Todo` = `39b2bf295b91b60a5685a628d5d1de9b80fb4789`; `2-Gestor` = `4a26bb146b554679aabbc7cb354417512c30df08`; `2.3 - Fiscal` = `f9900a325d552b05203ab8dca40eab17c09bd7d9`.
**Repos tocados:** `C:\MarlonScripts\MacroHard-Todo` (codigo/doc do WebDAV remoto), `C:\MarlonScripts\2-Gestor` (brief/relato do Gerente), `C:\MarlonScripts\2.3 - Fiscal` (so o JSONL escrito pelos scripts do despachante).
**Brief anterior da mesma ordem:** `briefs/2026-12-22-p16-webdav-hostgator.md` (ja registrado; leia para o escopo completo). **Este brief so retoma o que faltou.**

## Contexto ja verificado (nao re-investigue)

- A execucao anterior (mesma ordem) rodou ~15 min e foi morta pelo **timeout do wrapper** (`oc-brief`, exit 124) **sem commit**; ela criou o pacote PHP em `local/macrohard-dav/` (dav.php 778 linhas, install.php 304, status.php, schema.sql, .htaccess, config/.htaccess, config.php.example, README.md, .gitignore) e um script de deploy de staging em `C:\Users\Marlon\AppData\Local\Temp\opencode\p16_deploy_dav.py`, mas **nada foi commitado nem enviado** ao servidor. O trabalho anterior e insumo: leia os arquivos antes de reescrever.
- O servidor e a HostGator (`techfinder.dev.br`, cPanel user `marlo470`, home `/home4/marlo470`, IP `192.185.209.244`). O site principal mora em `/public_html` e **nao pode ser tocado**. A conta FTP do `.env` do site cai direto no `public_html` (raiz do FTP = `/`).
- Nao ha PHP nem cliente MySQL no PC (so o servidor real pode validar o PHP). O Apache da HostGator serve PHP e Basic auth (`/painel/` responde 401), mas nao tem WebDAV nativo (PROPFIND em path real = 405).
- Acesso existente no PC (NAO imprimir valores): `C:\MarlonScripts\Site TechFinder Servicos\.env` com `TF_FTP_*`, `TF_DB_*` (MySQL `marlo470_techfinder`), `TF_FF_DB_*` (MySQL `marlo470_filefuse`). O `TF_CPANEL_TOKEN` respondeu 401/403 na sessao do Gerente; nao conte com ele.
- Segredos ja gerados pela execucao anterior (fora de repo): `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\p16-hostgator-webdav.env`, `p16-hostgator-secrets.txt`, `p16-hostgator-deploy-state.json`. **Reuse-os** (nao gere novos se os arquivos existirem) e nunca os imprima.

## Escopo unico (o que falta)

1. **Conferir/revisar o pacote** `local/macrohard-dav/` (leia os arquivos; corrija o que estiver errado). Sem PHP local, revise por leitura + `php -l` se aparecer PHP algum dia; aqui vale revisao cuidadosa.
2. **Deploy real por FTP** usando o script de staging (ou equivalente proprio) com o `.env` do site: subir `macrohard-dav/` para a raiz FTP (`public_html/macrohard-dav/`) com `config/config.php` gerado fora do repo (fora do git) contendo as credenciais MySQL existentes e o token de instalacao. **Nao** subir `config.php` para o repo. `.htaccess` do pacote deve negar `config/` e `*.env`.
3. **Instalar as tabelas/usuarios** rodando `install.php` por HTTP (o instalador tem self-test; proteja por token de instalacao). Se o token de instalacao for exigido por query/header, leia o codigo para saber o formato exato. Se o `install.php` falhar por permissao de MySQL/mod_security/etc., registre o HTTP/status exato da resposta e siga.
4. **Teste de ponta a ponta** (colar saidas): `PROPFIND` sem auth -> `401` com `WWW-Authenticate`; com auth -> `207`; `MKCOL`, `PUT` de `MacroHardTodo/data.json` com tarefa de teste `[TESTE P-16]`, `GET` de volta com hash igual, `If-Match` errado -> `412`, `DELETE` no fim; caminho de teste `/macrohard-dav/mht-teste/`, nunca dados reais. Rodar o e2e do projeto com `--url https://techfinder.dev.br/macrohard-dav/mht-teste` e um `webdav.env` remoto (se o e2e recusar `https`/path, adapte o teste no repo mantendo a recusa ao caminho de producao `/mht`).
5. **Prova de PC desligado:** o endpoint e servido pela HostGator; o teste HTTPS acima ja prova que a sincronizacao nao depende do PC. O WebDAV local 8789/Tailscale segue como fallback (nao tocar).
6. **Docs:** `local/docs/FEATURE-3-SERVIDOR-PAGO.md` de "PLAN ONLY" para "IMPLEMENTADO E TESTADO" (URL final sem segredo, o que foi medido, limitacoes); `docs/GESTOR.md` com a ordem IF-20261222-008, URL final, resultado e passo a passo curto PC/celular (Settings -> WebDAV Sync -> URL -> usuario -> senha (onde pegar) -> Test connection -> Save & Sync); `local/README.md` com a linha do pacote.
7. **Commit + push** no repo `MacroHard-Todo` (identidade `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261222-008`).

## Nao tocar / proibicoes

- **Nao tocar no site principal Tech Finder**: no servidor, nada fora de `public_html/macrohard-dav/`; no PC, nada em `C:\MarlonScripts\Site TechFinder Servicos` (so ler o `.env`); nada em `api/`, `painel/`, `.htaccess` raiz.
- Sem migrar tarefas reais do Microsoft To Do; so dados de teste identificados.
- Nao quebrar o WebDAV local (`127.0.0.1:8789` / Tailscale).
- Nenhum segredo em brief, relato, commit, log ou arquivo versionado.
- Nao criar conta nova na HostGator.
- Nao tocar `C:\MarlonScripts\2.1 - Industries Flow`; `2-Gestor`/`2.3 - Fiscal` so o Gerente/scripts.
- Nao `git add -A`/`.`, `commit -a`, `--amend`, `rebase`, `push --force`; push so em `origin`.
- Se algo depender so do NMarlon (senha do cPanel/MySQL/2FA, mod_security bloqueando PROPFIND/PUT), **nao invente**: registre a evidencia, feche o que der (pacote + docs) e escale no retorno.

## Commits e push

Repo `MacroHard-Todo`, identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`, trailer `Ordem: IF-20261222-008` no corpo (segundo `-m`), `git add` por caminho explicito; push `"C:/Program Files/Git/cmd/git.exe" push origin master`; `git status --short` vazio e sem `ahead` no fim.

## Criterio de aceite (colar saida crua no retorno)

1. `PROPFIND` sem auth -> `401`; com auth -> `207`.
2. Ciclo de teste completo (MKCOL/PUT/GET hash/If-Match 412/DELETE) com horarios.
3. e2e do projeto contra o endpoint HostGator (resultado real).
4. Site principal intacto (200 em `/`; 405 fora do endpoint; `public_html` so com `macrohard-dav/` a mais).
5. `git log --oneline -3`, `git status -sb`, hash do commit, trailer, push.
6. Docs atualizados com URL final sem segredo.

## Contrato de retorno (9 campos)

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo / Onde está registrado` + `Ordem: IF-20261222-008` no texto. `Onde está registrado: briefs/2026-12-22-p16-webdav-hostgator-retomada.md` (este brief) e `docs/GESTOR.md` no repo.

## Pragmatismo

Priorize nesta ordem: (a) deploy + auth 401/207 + ciclo de teste + docs + commit; (b) e2e completo; (c) refinamentos. Se o tempo apertar, entregue (a) e reporte (b)/(c) como nao feito em `nao_testado`.
