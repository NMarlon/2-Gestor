# Relato — Ordem IF-20261222-008 — P-16 MacroHard Todo: WebDAV na HostGator (sincroniza com o PC desligado) + teste de ponta a ponta + docs

**Ordem:** IF-20261222-008 · fila aprovada (origem DEV via MegaMan; aprovação do NMarlon 2026-12-22 10:41, posição 14 da fila; repassada pelo MegaMan 2026-12-22 11:49) · **Gerente:** GERENTE (esta sessão, perfil `default`) · **Executor:** OpenCode (`OPENCODE-WORKSPACE`, log `logs/oc-20261222-p16-webdav-hostgator.log` exit 124 na 1ª tentativa / `logs/oc-20261222-p16-webdav-hostgator-retomada.log` exit 0 na retomada em detach)
**Briefs:** `briefs/2026-12-22-p16-webdav-hostgator.md` e `briefs/2026-12-22-p16-webdav-hostgator-retomada.md` (registro de retomada; a 1ª execução foi morta pelo timeout do wrapper sem commit).

## RESULTADO

**CONCLUÍDO (com uma limitação de proxy documentada).** O endpoint WebDAV do MacroHard Todo está no ar na HostGator, isolado do site: `https://techfinder.dev.br/macrohard-dav/mht` (HTTP Basic, usuário `marlon`; a senha fica só em arquivo local fora do repo). O servidor é a HostGator, então a sincronização não depende do PC ligado. Medido pelo Gerente em 2026-12-22 16:11–16:13 UTC: PROPFIND sem auth `401` (com `WWW-Authenticate`), `GET` anônimo `401`, e com auth o ciclo MKCOL `201`/PUT `201`/GET `200` com SHA-256 de volta idêntico ao enviado/`If-None-Match` `304`/`If-Match` errado `412`/`If-Match` certo `204`/DELETEs `204`; `e2e_installed_service.py` **PASS 28/28** contra a URL real; site principal `200` e PROPFIND fora do endpoint `405`. Limitação: o Cloudflare (proxy da HostGator) remove o `ETag` só da resposta `201 Created`; `GET`/`204`/`304` mantêm e o app tolera (faz GET depois).

## status

🟢 **CONCLUÍDO** para o que estava no acesso existente. O endpoint está instalado, autenticado, testado de ponta a ponta e documentado; o PC desligado não é mais requisito. Config/deploy feitos por OpenCode delegado; medição independente e docs finais pelo Gerente.

## arquivos_alterados

**Repo `C:\MarlonScripts\MacroHard-Todo`** (2 commits, `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`, trailer `Ordem: IF-20261222-008`, ambos com push em `origin` `NMarlon/MacroHard-Todo`):
- `5675352` "feat(local): HostGator WebDAV endpoint package and deployment docs" — 13 arquivos: `local/macrohard-dav/` (`dav.php` 784 linhas, `install.php` 316, `status.php`, `schema.sql`, `.htaccess`, `config/.htaccess`, `config.php.example`, `README.md`, `.gitignore`), `local/tests/e2e_installed_service.py`, `local/docs/FEATURE-3-SERVIDOR-PAGO.md`, `local/README.md`, `docs/GESTOR.md` (+1530/−34).
- `1f03dbc` "docs(local): attribute the 201 ETag omission to Cloudflare" — `docs/GESTOR.md`, `local/docs/FEATURE-3-SERVIDOR-PAGO.md` (+11/−9).
- `git status --short` vazio; `## master...origin/master`.

**Servidor (fora de repo, por FTP com o acesso existente do `.env` do site):** criado só `public_html/macrohard-dav/` (9 arquivos na 1ª subida; `config/config.php` com credenciais MySQL existentes, fora do git). `public_html` passou de 23 para 24 entradas; nada mais mudou. Bytes em `/home4/marlo470/macrohard-dav-data/` (fora do web root). `install.php` apagado do servidor depois da instalação; `config/installed.lock` presente.

**Do Gerente (2-Gestor):** dois briefs (`2026-12-22-p16-webdav-hostgator.md` commit `1cf4cc0`, `...-retomada.md` commit `2689c5d`, ambos com push) e este relato.

**Não tocados:** site principal Tech Finder (nenhum arquivo em `public_html` além do novo diretório; nenhum arquivo do repo do site no PC), `api/`, `painel/`, `.htaccess` raiz do site; WebDAV local 8789/Tailscale; `2.1 - Industries Flow`; tarefas reais do Microsoft To Do; segredos em nenhum commit/log/docs.

## comandos_executados

**OpenCode (delegado):** revisão por leitura do pacote PHP; deploy FTP por script de staging (`p16_deploy_dav.py`, lê o `.env` do site, nunca imprime valores); `status.php`; POST HTTPS no `install.php` com token/usuário/senha lidos de arquivo; `e2e_installed_service.py --url https://techfinder.dev.br/macrohard-dav/mht-teste`; ciclo manual PROPFIND/MKCOL/PUT/GET/If-Match/If-None-Match/DELETE; probes de `ETag` (origem no IP direto × Cloudflare, matriz de status); `git add` por caminho, commit com identidade e trailer, push origin.

**Gerente (medição independente, 16:11–16:13 UTC):** `curl` PROPFIND anônimo/GET anônimo/status.php/config/install.php/site/PROPFIND fora do endpoint; script próprio de ciclo WebDAV completo em `/macrohard-dav/mht-teste-gerente/` (MKCOL/PUT/GET/hash/304/412/204/DELETE) com os segredos lidos de arquivo, nunca impressos; `python local/tests/e2e_installed_service.py --env <webdav.env remoto> --url https://techfinder.dev.br/macrohard-dav/mht-teste`; `git log/show/status`.

## evidencia

- **Anônimo:** `PROPFIND /macrohard-dav/mht/` → `HTTP/1.1 401 Unauthorized` + `WWW-Authenticate: Basic realm="MacroHard Todo"`; `GET /macrohard-dav/mht/MacroHardTodo/data.json` → `401`; `PROPFIND` das bases `mht`, `mht-teste`, `mht-teste-raw` → `401`.
- **Saúde:** `status.php` → `{"ok":true,"name":"MacroHard Todo WebDAV","version":"1.0","time":"2026-12-22T16:11:39+00:00","php":"8.3.38","pdo_mysql":true,"curl":true,"installed":true,"db_connected":true,"tables_present":true,"data_dir_writable":true}`.
- **Ciclo completo (Gerente, 16:12:18–16:12:19Z):** MKCOL base `201`; MKCOL subpasta `201`; PUT `data.json` `201`; GET `200` com `ETag: "5d6bb214…2b02"` = SHA-256 local = SHA-256 remoto (IGUAL: True); `If-None-Match` igual `304`; PUT `If-Match` errado `412`; PUT `If-Match` correto `204`; DELETE arquivo/subpasta/base `204`; PROPFIND da base depois `404` (limpo).
- **e2e do projeto:** `PASS 28/28` em `https://techfinder.dev.br/macrohard-dav/mht-teste` (Gerente), com limpeza (`ok 27/28` 404 no fim). O log do OpenCode registra também self-test do `install.php` 13/13 na instalação.
- **Site intacto:** `GET https://techfinder.dev.br/` → `200`; `PROPFIND /index.html` → `405`; `GET /macrohard-dav/config/config.php` → `403`, `/macrohard-dav/config.php` → `401`, `/macrohard-dav/install.php` → `401` (arquivo removido; o rewrite responde 401 sem auth); `/macrohard-dav-data/` → `404`. Lista FTP de `public_html`: 23 → 24 entradas, só `macrohard-dav` nova.
- **PC desligado:** o endpoint é servido pela HostGator; todos os testes acima foram HTTPS direto no servidor, sem o `webdav_server.py`, sem 8789 e sem Tailscale. O local continua como fallback.
- **Limitação de ETag no 201:** medido pelo OpenCode (origem Apache/LiteSpeed direto no IP × Cloudflare): a origem envia o `ETag`, o Cloudflare o remove só em `201 Created`; `GET` 200, `304` e `204` passam, e o `PROPFIND` traz `getetag`. O app faz GET depois do PUT, então sincroniza; só o primeiro upload de arquivo novo vai sem `If-Match`.

## nao_testado

- **UI do app no PC e no celular físico** clicando **Test connection**/**Save & Sync** (desktop e Android): o protocolo foi exercitado por e2e/ciclo HTTP equivalentes, mas a UI não foi clicada; aparelho físico não existe nesta sessão.
- `ETag` no `PUT 201` (limitação do Cloudflare, não do nosso código) — `If-Match` no 201 fica de fora; resolução exigiria suporte/Cloudflare ou subdomínio sem proxy.
- Anexos grandes perto do cap de 64 MB (só anexo pequeno binário foi testado no e2e).
- O backup/restauração dos dados remotos ainda não foi exercitado (sem dados reais).

## riscos

- A conta FTP é do site (raiz = `public_html`): a configuração sensível fica em `macrohard-dav/config/` protegida por `.htaccess` (`403` medido) e os dados em `/home4/marlo470/macrohard-dav-data/` fora do web root (`404` medido). Se o `.htaccess` da pasta for removido, a configuração ficaria exposta.
- O endpoint compartilha o MySQL do Tech Finder (tabelas `mht_*`): alterações no banco do site são evitadas, mas o mesmo usuário MySQL é usado.
- Se o Cloudflare mudar as regras de método/ETag, reconferir com o e2e.
- A senha do WebDAV está só em `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\p16-hostgator-secrets.txt` (e `p16-hostgator-webdav.env`); se o scratch for limpo (24h), regenerar pela reinicialização do `install.php`/banco.

## proximo_passo

1. **NMarlon (PC e celular):** Settings → WebDAV Sync → URL `https://techfinder.dev.br/macrohard-dav/mht` → usuário `marlon` → senha do `p16-hostgator-secrets.txt` → **Test connection** → **Save & Sync**. A URL local (`https://SEU-PC.SEUTAILNET.ts.net:8445/mht`) pode ficar salva como alternativa.
2. Se quiser o `If-Match` também no 201: pedir ao suporte/Cloudflare para preservar `ETag` em 201, ou usar subdomínio sem proxy laranja.
3. Futuro (exige aprovação nova): migração das tarefas reais do Microsoft To Do.

## Onde está registrado

- Briefs: `C:\MarlonScripts\2-Gestor\briefs\2026-12-22-p16-webdav-hostgator.md` e `...-retomada.md`.
- Relato: `C:\MarlonScripts\2-Gestor\briefs\2026-12-22-p16-webdav-hostgator-relatorio.md` (este arquivo).
- Caderno do projeto: `C:\MarlonScripts\MacroHard-Todo\docs\GESTOR.md` (commits `5675352`, `1f03dbc`).
- Docs da feature: `local/docs/FEATURE-3-SERVIDOR-PAGO.md`, `local/macrohard-dav/README.md`, `local/README.md`.
- Execução OpenCode: `C:\MarlonScripts\2-Gestor\logs\oc-20261222-p16-webdav-hostgator.log` (exit 124) e `oc-20261222-p16-webdav-hostgator-retomada.log` (exit 0).
- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` — ordem/despacho/briefs/relato/fechamento da IF-20261222-008.
