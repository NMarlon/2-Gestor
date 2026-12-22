# Relato — Ordem IF-20261222-003 — P-16 MacroHard Todo: perfil/gestor, instalação local e docs das 3 features (PARCIAL: conflito da porta 8787)

**Ordem:** IF-20261222-003 · fila aprovada (origem DEV via MegaMan; decisão 2026-12-21 20:00; projeto P-16; despacho seq 64; bases `2-Gestor` `84d9ddaa`, `MacroHard-Todo` `e8bb3c4`, `2.3 - Fiscal` `deabbad`) · **Gerente:** GERENTE (esta sessão) · **Executor:** OpenCode (`OPENCODE-WORKSPACE`, sessão `ses_d63bae7efffevmn3KbIehURrmF`, log `logs/oc-20261222-p16-macrohard-todo.log`, exit 0)
**Brief:** `briefs/2026-12-22-p16-macrohard-todo.md` — sha256 `4fa1d8debde478f93967698ecb609933f40df04a71c982f2ccfa59a1b4d20101` (inalterado desde o evento `brief` seq 65, `2026-12-22T05:41:18Z`).

## RESULTADO

**PARCIAL** — o perfil/gestor `macrohard-p16` foi criado e leu as regras; o fork (`NMarlon/MacroHardTodo`) e o repo novo (`NMarlon/MacroHard-Todo`) existem com push (`03d7982`, 13 arquivos novos em `local/` e `docs/GESTOR.md`); o build portátil e o instalador foram gerados, o instalador rodou `/silent` e o app instalado abre (processo + janela). **Não fechou a prova ao vivo pedida:** a porta `127.0.0.1:8787` (e o `tailscale serve` `8445 → 8787`) já pertence ao **PainelHermes** (P-05, PID 23088, `PainelHermes/1.0` responde 501 a PROPFIND) — o brief do Gerente fixou 8787 sem conferir a porta; o servidor instalado não sobe nessa porta. Correção enfileirada: ordem `IF-20261222-004` (trocar a porta padrão para livre, atualizar instalador/docs/script do celular e refazer a prova viva).

## status

🟡 **PARCIAL** — itens A (SOUL), B (servidor/testes), C (builds + instalação + app abrindo), D (script/docs celular), E (plano HostGator) e F (docs/caderno) entregues; falta a prova ao vivo nas URLs obrigatórias (bloqueada pelo conflito de porta `8787` com o PainelHermes, P-05). O restante depende da correção `IF-20261222-004`.

## arquivos_alterados

**Repo `C:\MarlonScripts\MacroHard-Todo` — commit `03d7982` (`OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`, trailer `Ordem: IF-20261222-003`), push `e8bb3c4..03d7982 master -> master` (origin = `NMarlon/MacroHard-Todo`):**
- `docs/GESTOR.md` (9.627 B)
- `local/README.md` (6.843 B)
- `local/webdav_server.py` (25.547 B, sha256 `40729ae4…5603b4`)
- `local/tests/test_webdav_server.py` (16.782 B, sha256 `87af66be…ed55f77`)
- `local/tests/e2e_installed_service.py` (10.457 B, sha256 `55c1de9f…a5c6db3`)
- `local/windows/portable/build_portable.ps1` (6.988 B, sha256 `529a3620…a99b269f`)
- `local/windows/installer/MacroHardTodoSetup.cs` (29.619 B, sha256 `20a8221a…ce6a0bb`)
- `local/windows/installer/build_installer.ps1` (5.526 B, sha256 `75b72163…d4a42ab`)
- `local/windows/configurar-celular.ps1` (3.270 B, sha256 `8b05bdea…3bffc03`)
- `local/docs/FEATURE-1-ABRIR-E-RODAR.md` (9.505 B), `FEATURE-2-CELULAR.md` (7.790 B), `FEATURE-3-SERVIDOR-PAGO.md` (13.279 B), `GUIA-RAPIDO-PT-BR.md` (3.280 B)
- **Não commitado (ignorado):** `dist/portable/MacroHard-Todo-Portable-0.4.2.zip` (5.252.335 B, sha256 `ab9a9cb8…600ffa`), `dist/installer/MacroHard-Todo-Setup.exe` (15.627.264 B, sha256 `3c83e016…0ccc90`).

**Fora de repo (não commitado):**
- `C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\SOUL.md` — reescrito (3.679 B, UTF-8 sem BOM, sha256 `fa0f92d4c68eeeba9dcbf72aa254cd45314a5523bfa07c46ab406c4516eccfa4`).
- Perfil criado: `macrohard-p16` (`hermes profile create macrohard-p16 --clone-from painel-p05`, wrapper `macrohard-p16.bat`).
- Instalação real: `%LOCALAPPDATA%\Programs\MacroHard-Todo-Local\` (`macrohard-todo.exe`, `webdav_server.py`, `webdav.env`, `sync-data\mht\MacroHardTodo\attachments`, `Iniciar MacroHard Todo.cmd`, `Iniciar sincronizacao.cmd`, `ACESSO-CELULAR.txt`, `LEIA-ME.txt`, `install.log`) + atalhos Desktop/Menu Iniciar/Startup.

**Do Gerente (2-Gestor):** `briefs/2026-12-22-p16-macrohard-todo.md` (`086d2ff`), fichas `DOCS/07-GESTORES.md`, `DOCS/02-PROJETOS.md`, `DOCS/04-TAREFAS.md` (`ca4f9d7`), este relato; `logs/nascimento-macrohard-p16-20261222.txt` (saída da 1ª sessão do gestor, 2.317 B, não commitado).

**Não tocados:** `2.1 - Industries Flow` (sujo da IF-20261222-001 bloqueada — intocado), `2.3 - Fiscal` (só scripts do despachante escreveram), arquivos upstream do app (só arquivos novos em `local/` e `docs/GESTOR.md`), `.env`/segredos.

## comandos_executados

**Gerente:** `despachante.py registrar-ordem --projeto P-16 … --ator megaman` → `IF-20261222-003`; `despachante.py despachar --order IF-20261222-003 --repo 2-Gestor --repo MacroHard-Todo --repo "2.3 - Fiscal" --gestor GESTOR-P16 --ator megaman` (seq 64); `despachante.py brief --order IF-20261222-003 --arquivo … --ator gestor` (seq 65); `bash scripts/commit-agent.sh GERENTE …` (brief `086d2ff`, fichas `ca4f9d7`); `hermes profile create macrohard-p16 --clone-from painel-p05`; `hermes -p macrohard-p16 -z '<ler regras>'`; `tailscale serve --bg --https=8445 http://127.0.0.1:8787` (configurado ANTES — era a origem do conflito; não checado); `curl` de checagem, `git status/log`, `sha256sum`.

**OpenCode (delegado, log `logs/oc-20261222-p16-macrohard-todo.log`, exit 0):** `python local\tests\test_webdav_server.py -v` → 19/19; `powershell -File local\windows\portable\build_portable.ps1`; `powershell -File local\windows\installer\build_installer.ps1`; `dist\installer\MacroHard-Todo-Setup.exe /silent` (exit 0); `python local\tests\e2e_installed_service.py --env …\webdav.env --url …` (try 8787/8445 → FAIL 401/501; isolado `8799` e Tailscale `8446` temporário → 28/28 PASS); `powershell -File local\windows\configurar-celular.ps1`; `curl -i -X PROPFIND … 127.0.0.1:8787/mht/` → `HTTP/1.0 501`, `Server: PainelHermes/1.0`; `netstat -ano | findstr :8787` → PID 23088; `Get-CimInstance Win32_Process` → `painel.py` (P-05); abertura do app instalado e do portátil (`Get-Process macrohard-todo | Select Id,MainWindowTitle`); `git add`, `git commit -c user.name/email`, `git push origin master` via `C:/Program Files/Git/cmd/git.exe`.

## evidencia

- **SOUL:** `wc -c` 3.679 B; sha256 `fa0f92d4…`; sem BOM; `head`: parágrafo padrão "You are Hermes Agent…"; contém `# Papel: GESTOR do projeto P-16 — MacroHard Todo`; `has_p16 True`, `has_p05 False`.
- **1ª sessão do gestor `macrohard-p16`** (`logs/nascimento-macrohard-p16-20261222.txt`): leu `AGENTS.md` (12,1 KB), `DOCS/07-GESTORES.md` (13,7 KB), `DOCS/08-GERENTE/PARA-GESTORES.md` (55,2 KB), `Definições Oficiais Manuais/Dos GERENTES.md` (13,9 KB), `2.1 - Industries Flow` (`README`, `MAPA`, `REGRAS`, `RESUMO-1-PAGINA`), `docs/GESTOR.md` (9,6 KB); declarou não lido `04-TAREFAS`, `02-PROJETOS`, `03-ERROS-E-APRENDIZADOS`, `00-INDICE`, `Principais Regras e Princípios`, briefs, espelho-muse e docs do Fiscal (leitura parcial honesta).
- **Testes unitários:** `Ran 19 tests in 2.329s / OK / PASS 19/19` (401/401 errada/207/404/MKCOL 201/405/409/GET 404/PUT 201/204/304/412/If-Match correto/novo com If-Match 412/anexo binário com NUL/traversal/UTF-8/two-ends sync/limite 413/DELETE).
- **E2E no serviço instalado (portas isoladas):** `localhost:8799 -> PASS 28/28`; `Tailscale HTTPS porta temporária 8446 -> PASS 28/28` (mapeamento temporário removido).
- **Bloqueio medido:** `curl -s -i -X PROPFIND -H "Depth: 0" http://127.0.0.1:8787/mht/` → `HTTP/1.0 501 Unsupported method ('PROPFIND') / Server: PainelHermes/1.0`; `netstat -ano` → `127.0.0.1:8787 LISTENING PID 23088` = `pythonw.exe C:\MarlonScripts\5-Painel-Hermes\scripts\painel.py`; `tailscale serve status` → `:8445 → http://127.0.0.1:8787`. `Proc` do servidor instalado sai em silêncio com porta ocupada (comportamento do `webdav_server.py`: sai 0).
- **Builds:** portátil `5.252.335 B` sha256 `ab9a9cb8…`; instalador `15.627.264 B` sha256 `3c83e016…`; exe oficial extraído = `15.579.648 B` (idêntico ao zip oficial v0.4.2, hash conferido contra `SHA256SUMS.txt`).
- **Instalação:** `install.log` registra `=== installation completed successfully ===`; atalhos criados: `%USERPROFILE%\OneDrive\Desktop\MacroHard Todo.lnk` (obs.: Desktop redirecionado ao OneDrive), `…\Start Menu\Programs\MacroHard Todo\MacroHard Todo.lnk`, `…\Acesso pelo celular.txt`, `…\Startup\MacroHard Todo - Sincronizacao.lnk`; app instalado abriu (processo `macrohard-todo` + `MainWindowTitle` pela medição do OpenCode) — ver `logs/oc-20261222-p16-macrohard-todo.log`.
- **Git:** `03d7982b7b1923c76c63c8aac9f0f687f48d51b7` = HEAD = `origin/master`; trailer `Ordem: IF-20261222-003` presente; `git status --short` limpo no repo do projeto; `2-Gestor` com `086d2ff` + `ca4f9d7` (push feito junto ao desta rodada).

## nao_testado

- **Prova ao vivo nas URLs obrigatórias** `http://127.0.0.1:8787/mht/` e `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht/` — bloqueada (porta do PainelHermes); será refeita na correção `IF-20261222-004`.
- Sincronização clicada na **UI** do app desktop (Settings → WebDAV) e no **celular Android físico** — não executada; protocolo validado pelas chamadas exatas do `syncClient.ts`/`mobileWebdav.ts`.
- Importação do Microsoft To Do (proibida nesta ordem) e qualquer ação na HostGator (Feature 3 é só plano).
- Push do commit do relato/fichas em `2-Gestor` (feito nesta rodada; se falhar é relatado na hora).

## riscos

- **Porta 8787 ocupada pelo PainelHermes (P-05)** — qualquer tentativa de subir o `webdav_server` com a configuração atual falha silenciosamente; corrigir default/instalador e `tailscale serve` (ordem `IF-20261222-004`).
- `tailscale serve` agora tem `:8445 → 127.0.0.1:8787` (PainelHermes) — configuração inócua (tailnet, aponta para o painel), mas precisa ser trocada para a porta nova do WebDAV na correção.
- O instalador grava `webdav.env` com a porta 8787; a correção precisa atualizar a porta **preservando** a senha gerada (ou gerar nova e atualizar `ACESSO-CELULAR.txt`).
- `docs/GESTOR.md` do projeto já registra o bloqueio da porta; atualizar após a correção.
- Erro de processo: o Gerente fixou porta 8787 no brief sem checar `netstat`/`tailscale serve` (PainelHermes já usava 8787); registrar aprendizado E-065 em `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`.

## proximo_passo

1. **Gerente (já enfileirado):** ordem `IF-20261222-004` (P-16) — trocar porta padrão do WebDAV local para **8789** (livre; conferir `netstat` e `tailscale serve` antes), atualizar `webdav_server.py`, instalador, `configurar-celular.ps1`, docs; rebuild portable/instalador; reinstalar `/silent` (preservando senha, atualizando porta no `webdav.env`); `tailscale serve --bg --https=8445 http://127.0.0.1:8789`; provar `401` sem auth + `207` com auth em `127.0.0.1:8789` e no `https://…:8445`, e2e 28/28 nas duas; commit `OPENCODE-WORKSPACE` + push; relato e fechamento.
2. Depois da 004: atualizar fichas (P-16 🟢) e entregar ao DEV o passo único do celular (instalar APK oficial arm64-v8a, Tailscale ativo, colar URL/usuário/senha do `ACESSO-CELULAR.txt`).
3. Registrar E-065 nos erros/aprendizados do 2-Gestor.

## Onde está registrado

- Brief: `C:\MarlonScripts\2-Gestor\briefs\2026-12-22-p16-macrohard-todo.md` (sha256 `4fa1d8de…20101`).
- Relato: `C:\MarlonScripts\2-Gestor\briefs\2026-12-22-p16-macrohard-todo-relatorio.md` (este arquivo).
- Caderno do projeto: `C:\MarlonScripts\MacroHard-Todo\docs\GESTOR.md` (commit `03d7982`).
- Docs das features: `C:\MarlonScripts\MacroHard-Todo\local\docs\FEATURE-1-ABRIR-E-RODAR.md`, `FEATURE-2-CELULAR.md`, `FEATURE-3-SERVIDOR-PAGO.md`, `GUIA-RAPIDO-PT-BR.md`.
- Execução OpenCode: `C:\MarlonScripts\2-Gestor\logs\oc-20261222-p16-macrohard-todo.log` (exit 0) e sessão `ses_d63bae7efffevmn3KbIehURrmF`.
- 1ª sessão do gestor `macrohard-p16`: `C:\MarlonScripts\2-Gestor\logs\nascimento-macrohard-p16-20261222.txt`.
- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` — ordem seq 63, despacho seq 64, brief seq 65, relato e fechamento desta ordem.
