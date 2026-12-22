# Relato — Ordem IF-20261222-004 — P-16 MacroHard Todo: correção da porta do WebDAV local (8787 → 8789) e prova viva

**Ordem:** IF-20261222-004 · fila aprovada (correção da IF-20261222-003; origem DEV via MegaMan; projeto P-16; despacho seq 70; bases `MacroHard-Todo` `03d7982`, `2-Gestor` `5e1cf15`, `2.3 - Fiscal` `e34fcf9`) · **Gerente:** GERENTE (esta sessão) · **Executor:** OpenCode (`OPENCODE-WORKSPACE`, sessão `ses_d63a5af99ffeoeW8UuuUBE19z2`, log `logs/oc-20261222-p16-correcao-porta-8789.log`, exit 0)
**Brief:** `briefs/2026-12-22-p16-correcao-porta-8789.md` — sha256 `364ca48e0d2d9978e6d553e109da913b1a4c7f1d388f0a0aac99801d1d04d5b6` (inalterado; evento `brief` seq 71, `2026-12-22T06:04:59Z`).

## RESULTADO

**CONCLUÍDO** — a porta padrão do WebDAV local passou de 8787 para **8789** em código/instalador/docs; o instalador agora preserva a senha e atualiza a porta no `webdav.env` existente, sonda o serviço após subir (`server probe: 401`) e o servidor sai com código 3 em bind ocupado; builds refeitos; reinstalação `/silent` exit 0; `tailscale serve` `:8445 → 127.0.0.1:8789`; **prova viva medida pelo Gerente (03:14)**: `401` sem auth em `127.0.0.1:8789/mht/` e em `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht/`, `e2e_installed_service.py` **PASS 28/28** nas duas URLs, `test_webdav_server.py` **19/19**, servidor `pythonw` (PID 23472) escutando 8789, app instalado abre (`MacroHard Todo`, Responding); `grep 8787` = 0; commit `39b2bf2` + push; `git status` limpo.

## status

🟢 **CONCLUÍDO** — entrega da P-16 completa no que foi autorizado: instalação local simples (portable + instalador) + servidor WebDAV local + acesso celular pronto para o passo único do DEV + docs das 3 features; HostGator só plano; Microsoft To Do não migrado.

## arquivos_alterados

**Repo `C:\MarlonScripts\MacroHard-Todo` — commit `39b2bf295b91b60a5685a628d5d1de9b80fb4789` (`OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`, trailer `Ordem: IF-20261222-004`), push `03d7982..39b2bf2 master -> master` (origin `NMarlon/MacroHard-Todo`), 12 arquivos:**
`local/webdav_server.py`, `local/windows/installer/MacroHardTodoSetup.cs`, `local/windows/configurar-celular.ps1`, `local/windows/portable/build_portable.ps1`, `local/tests/test_webdav_server.py`, `local/tests/e2e_installed_service.py`, `local/README.md`, `local/docs/FEATURE-1-ABRIR-E-RODAR.md`, `local/docs/FEATURE-2-CELULAR.md`, `local/docs/FEATURE-3-SERVIDOR-PAGO.md`, `local/docs/GUIA-RAPIDO-PT-BR.md`, `docs/GESTOR.md` (+309/−131).

**Artefatos ignorados (rebuild):** `dist/portable/MacroHard-Todo-Portable-0.4.2.zip` (5.252.365 B, sha256 `f49093a9f3d0d66cc11b4b145e16710a6733d57470ebdc09e01030db5dbd3796`); `dist/installer/MacroHard-Todo-Setup.exe` (15.629.312 B, sha256 `10a3dd1d6ed47e6e2c1af1f24c3f4bfeb312e2ab39c2ba858efaec2b2f8d2dfc`).

**Instalação local atualizada (fora de repo):** `%LOCALAPPDATA%\Programs\MacroHard-Todo-Local\webdav.env` com `MHT_WEBDAV_PORT=8789` (senha preservada: sha256 do valor antes/depois `8a97a86f…31c1`); `install.log` com `webdav.env already exists; preserved credentials and set port 8789` + `server probe: 401`; `tailscale serve` 8445→8789 (demais 10000/443/8443/8444 intactos).

**Do Gerente (2-Gestor):** `briefs/2026-12-22-p16-correcao-porta-8789.md` (brief, `a8ed1d5`); fichas finais `DOCS/07-GESTORES.md`, `DOCS/02-PROJETOS.md`, `DOCS/04-TAREFAS.md` e `DOCS/03-ERROS-E-APRENDIZADOS.md` (E-065) no commit `43804b4`; este relato.

**Não tocados:** PainelHermes (P-05, PID 23088) e vigia (PID 23024); `2.1 - Industries Flow`; `2.3 - Fiscal` (só scripts do despachante); arquivos upstream do app; `.env`/segredos.

## comandos_executados

**OpenCode (delegado):** edições (12 arquivos); `python local\tests\test_webdav_server.py -v` (19/19); `powershell … build_portable.ps1`; `powershell … build_installer.ps1`; teste de bind ocupado (`EXIT=3`, log `bind failed: 127.0.0.1:18789 already in use`); `dist\installer\MacroHard-Todo-Setup.exe /silent`; `netstat`/`Get-CimInstance`; `powershell … configurar-celular.ps1`; `tailscale serve status`; `curl -i -X PROPFIND …`; `python local\tests\e2e_installed_service.py --env … --url …` (local e Tailscale); abertura/fechamento do app instalado; `git add` explícito, `git commit -c user.name/email`, `git push origin master` via `C:/Program Files/Git/cmd/git.exe`.

**Gerente (remedição independente, 03:14):** `git log -1/status/rev-parse`; `grep -rn 8787 local docs/GESTOR.md` (0); `netstat -ano | grep 127.0.0.1:8789` (LISTENING PID 23472); `tailscale serve status` (8445→8789); `curl` 401 local e HTTPS; `e2e_installed_service.py` local 28/28 e Tailscale 28/28; `test_webdav_server.py` 19/19; `Start-Process` do app instalado + `Get-Process macrohard-todo` (MainWindowTitle `MacroHard Todo`, Responding) + `CloseMainWindow`; `ls sync-data` (só `mht`, sem `mht-teste`).

## evidencia

- **Porta/serviço:** `TCP 127.0.0.1:8789 LISTENING 23472` (`pythonw.exe … MacroHard-Todo-Local\webdav_server.py --env …\webdav.env`); `grep -rn 8787 local docs/GESTOR.md` → 0 linhas.
- **Tailscale:** `https://marlon-dell-pc.tail6ded59.ts.net:8445 (tailnet only) |-- / proxy http://127.0.0.1:8789`; 10000/443/8443/8444 inalterados; PainelHermes PID 23088 e vigia PID 23024 não tocados.
- **HTTP:** `PROPFIND /mht/` sem auth em `http://127.0.0.1:8789` → `HTTP/1.1 401 Unauthorized`, `Server: MacroHardTodoLocalWebDAV/1.0`, `WWW-Authenticate: Basic realm="MacroHard Todo"`; em `https://…:8445` → 401 idem.
- **E2E (Gerente 03:14):** `PASS 28/28` em `http://127.0.0.1:8789/mht-teste` e `PASS 28/28` em `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht-teste`; `CHECK_MHT_TESTE: False`; `sync-data` final só com `mht` (produção intacta). Unit `PASS 19/19`.
- **Instalação:** `INSTALL_EXIT=0`; `PRE_PASS_SHA256=POST_PASS_SHA256=8a97a86f…31c1`; `webdav.env: MHT_WEBDAV_PORT=8789`; `install.log`: `webdav.env already exists; preserved credentials and set port 8789` / `started sync server with pythonw` / `server probe: 401` / `=== installation completed successfully ===`.
- **App instalado:** `Get-Process macrohard-todo` → `Id 21460, MainWindowTitle MacroHard Todo, Responding True`; após `CloseMainWindow` fica em bandeja (`com.macrohardtodo.app-siw`) — comportamento do app; o processo foi deixado em bandeja e o servidor `pythonw` segue escutando 8789.
- **Builds:** portátil 5.252.365 B sha256 `f49093a9…d3796`; instalador 15.629.312 B sha256 `10a3dd1d…d2dfc`; `macrohard-todo.exe` interno inalterado (15.579.648 B, sha256 `9542e74c…5b2b09b`).
- **Git:** `39b2bf2` = HEAD = `origin/master`; trailer `Ordem: IF-20261222-004`; `git status --short` vazio; `git status -sb` `## master...origin/master`; push `03d7982..39b2bf2 master -> master`.

## nao_testado

- **Celular Android físico**: instalar o APK oficial arm64-v8a, ativar Tailscale, colar URL/usuário/senha e clicar **Test connection**/**Save & Sync** — não executado (sem aparelho nesta sessão). Protocolo do app (`mobileWebdav.ts`) validado contra o endpoint real via HTTPS Tailscale (`e2e` 28/28).
- **Sincronização clicada na UI do app desktop** (Settings → WebDAV Sync): não clicada; abertura do app e protocolo (chamadas exatas de `syncClient.ts`/`sync.rs`) validados; rotina de sync no app em si não exercitada pela interface.
- Aviso visual do instalador no modo GUI (implementado; provado só `/silent`).
- Importação do Microsoft To Do e qualquer ação HostGator (proibidos nesta ordem).
- Push de `2.3 - Fiscal` (repo sem remoto, declarado).

## riscos

- O app segue binário oficial **sem assinatura** (SmartScreen pode avisar); não somos os autores do binário.
- Sync local exige o PC ligado 24 h com o servidor `pythonw` rodando (startup criado em `Startup\MacroHard Todo - Sincronizacao.lnk`) e Tailscale ativo no celular; se o PC dormir/desligar, o celular não sincroniza.
- O `tailscale serve` `:8445` agora aponta para o WebDAV local (tailnet only, Basic auth) — quem estiver no tailnet chega ao endpoint (401 sem credencial); a senha está só em `webdav.env`/`ACESSO-CELULAR.txt` local.
- Serviços do P-05 usam 8787/8788 e ficaram intactos; qualquer outro serviço futuro precisa evitar 8789.
- Se o DEV reconfigurar o celular, a URL é `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht` (a porta `:8445` não mudou; só o alvo interno passou a 8789).

## proximo_passo

1. **DEV (passo único do celular):** instalar o APK oficial `MacroHard-Todo_0.4.2_android-arm64-v8a.apk` (link da release oficial), manter o Tailscale ativo no celular e colar em Configurações → WebDAV Sync a URL/usuário/senha do `C:\Users\Marlon\AppData\Local\Programs\MacroHard-Todo-Local\ACESSO-CELULAR.txt` (a senha fica no `webdav.env` ao lado) → **Test connection** → **Save & Sync**. No PC, ligar o WebDAV Sync nas mesmas configurações para os dois lados conversarem.
2. **Gerente/MegaMan:** registrar/arquivar E-065 (feito, commit `43804b4`), dados da P-16 atualizados nas fichas; nada pendente do P-16 neste escopo.
3. **Futuro (exige aprovação nova do DEV):** Feature 3 (HostGator) só quando ele mandar; importação das tarefas reais do Microsoft To Do só com aprovação nova; eventual release no GitHub/npm também exige aprovação.

## Onde está registrado

- Brief 004: `C:\MarlonScripts\2-Gestor\briefs\2026-12-22-p16-correcao-porta-8789.md` (sha256 `364ca48e…4d5b6`).
- Relato: `C:\MarlonScripts\2-Gestor\briefs\2026-12-22-p16-correcao-porta-8789-relatorio.md` (este arquivo).
- Brief 003: `briefs/2026-12-22-p16-macrohard-todo.md`; relato 003: `briefs/2026-12-22-p16-macrohard-todo-relatorio.md`; veredito 003: `briefs/2026-12-22-p16-macrohard-todo-veredito-fiscal.md`.
- Caderno do projeto: `C:\MarlonScripts\MacroHard-Todo\docs\GESTOR.md` (commit `39b2bf2`).
- Docs das features: `local/docs/FEATURE-1-ABRIR-E-RODAR.md`, `FEATURE-2-CELULAR.md`, `FEATURE-3-SERVIDOR-PAGO.md`, `GUIA-RAPIDO-PT-BR.md`, `local/README.md`.
- Execução OpenCode: `C:\MarlonScripts\2-Gestor\logs\oc-20261222-p16-correcao-porta-8789.log` (exit 0), sessão `ses_d63a5af99ffeoeW8UuuUBE19z2`.
- Erro/aprendizado: `C:\MarlonScripts\2-Gestor\DOCS\03-ERROS-E-APRENDIZADOS.md` (E-065), commit `43804b4`.
- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` — ordem seq 69, despacho seq 70, brief seq 71, relato e fechamento desta ordem.
