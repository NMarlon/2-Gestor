# IF-20261228-008 — Ligar o Terabox Auto-Backuper ao backup diário do Hermes (mapping novo + auth + sync provado + autostart oculto)

**order_id:** IF-20261228-008 · **Projeto:** IF · **Repos do despacho:** `2-Gestor` (f3c2d07), `2.1` (905922f), `2.3` (e534f1b) + **despacho complementar `1-Mini-Projetos`** (HEAD `0c05ced`, despachado pelo gestor antes de qualquer commit desta ordem). **Executor (parte de código):** OpenCode (`OPENCODE-WORKSPACE`), sem push. **Gestor:** GESTOR-IF (faz a parte operacional via API do app nesta sessão).

## PALAVRAS DO NMARLON (literal, 2026-12-28 09:54-09:55)
"E mais uma coisa eu tenho um projeto que já está feito um sincronizador com o Terabox é só colocar lá na no aplicativo desenvolvido já os diretórios e arquivos respectivos que devem ser salvos no Terabox e pra onde eles vão. Eu quero que você encontre essa sessão está usando esse projeto ou não." e "C:\MarlonScripts\1-Mini-Projetos\Terabox Auto-Backuper Está dentro do git de mini projetos, está aqui. Procure as respectivas sessões dele. E junte com a sessão que estava cuidando disso. Eu quero que agora. Os respectivos arquivos e passos que precisam ser salvos sejam salvados automaticamente no TeraBox por esse sincronizador que criei com essa sessão do Hermes que vai achar."

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- **App Terabox Auto-Backuper**: `C:\MarlonScripts\1-Mini-Projetos\Terabox Auto-Backuper` (FastAPI em `127.0.0.1:8765`, frontend + API em `backend/`). `data/app.db` tem 18 mappings; `settings`: `auto_sync=true`, `sync_interval_minutes=30`, `autostart=false`. Mapeamentos são pastas/arquivos locais → pasta remota do Terabox. **Já está rodando** (o gestor subiu via `pythonw` oculto — não é para reiniciar nem derrubar sem avisar no retorno).
- **Auth**: `auth_cache` com `dia:Profile 2` (de 2026-12-14) e `/api/status` mostra `authenticated=true` (jsToken renova sozinho). **Não é preciso reautenticar; não fechar o Dia.**
- **rookie-cookies**: o 0.6.0 é bloqueado pelo Windows Defender (`DLL load failed ... vírus ou software possivelmente indesejado` — já documentado em `DOCS/ERRORS_LEARNINGS.md` 2026-11-08). O gestor reinstalou **0.5.9** e `import rookie_cookies` funciona (as chamadas de cookie do app vão usar 0.5.9).
- **Backup do Hermes (da sessão/ordem IF-20261226-017)**: tarefa diária 04:00 `HermesBackupTerabox` → `C:\ARCA\Backup\Hermes\hermes-backup-AAAAMMDDTHHMMSSZ.zip` com rotação `--manter 2` e `hermes-backup.log`. Hoje existe `hermes-backup-20261228T070001Z.zip` (670.850.037 B); 27/12 falhou (exit=1, log). Subpastas `rotation/` (956 MB de zips antigos de novembro) e `logs/` (logs antigos) — **ficam FORA** do sync.
- **Mapping 2 ("Hermes Agent ZIP BACKUP")** aponta para `C:\Hermes` (local antigo, anterior ao 017) → `/C_1173db/Hermes`. O gestor vai atualizá-lo pela API: nome "Hermes Agent - backup diario", local `C:\ARCA\Backup\Hermes`, remoto `/Backup Terabox Auto-Backuper/Hermes Agent/Backups`, `include_subfolders=false` (só o topo: zips + log + perfil-conversa.zip), `enabled=true`.
- **UI do app**: `frontend/` (HTML/JS). **Regras do NMarlon**: nenhum console/janela visível; sem push (dono é o gestor); sem senha/cookie em log/commit/relato.

## ESCOPO (OpenCode — só isto; o resto é do gestor)

1. **`app.py` — modo oculto `--hidden`**: `main()` deve checar `sys.argv` e, com `--hidden` presente, **não** abrir o navegador (nem o thread do `webbrowser.open`); sem a flag, comportamento atual idêntico. (Assim o autostart pelo registro HKCU passa a iniciar só servidor, sem janela.)
2. **`backend/windows_startup.py` — `_get_command()`**: passar a montar `'"<pythonw>" "<app.py>" --hidden'`.
3. **`DOCS/HERMES-BACKUP.md` (novo) + ponteiro em `DOCS/README.md`**: seção curta em pt-BR explicando a integração: mapping do backup diário (origem `C:\ARCA\Backup\Hermes` topo → remoto `/Backup Terabox Auto-Backuper/Hermes Agent/Backups`, sem subpastas), a sessão de origem (IF-20261226-017 do backup local 04:00 + sessão de nov do projeto), auth via perfis de navegador (`dia:Profile 2`), `rookie-cookies` 0.5.9 (0.6.0 bloqueado pelo Defender), autostart `--hidden` (HKCU Run `TeraboxAutoBackuper`), e como provar um envio (API `POST /api/sync/start` com `{"mapping_ids":[2]}` + `GET /api/sync/status` + histórico).
4. **`DOCS/ERRORS_LEARNINGS.md`**: adicionar entrada `### [2026-12-28] rookie-cookies 0.6.0 bloqueado de novo pelo Defender` (2-3 linhas: reinstalar `rookie-cookies==0.5.9` funcionou; 0.6.0 segue bloqueado; precisa admin só para exclusão definitiva).
5. **Commit no repo `1-Mini-Projetos`** (um só; trailer em linha própria; sem push):
   ```
   cd "C:\MarlonScripts\1-Mini-Projetos" && bash "C:\MarlonScripts\2-Gestor\scripts\commit-agent.sh" OPENCODE-WORKSPACE -m "feat(terabox-backuper): app oculto (--hidden) no autostart + doc da integracao com o backup diario do Hermes" -m "Ordem: IF-20261228-008" -- "Terabox Auto-Backuper/app.py" "Terabox Auto-Backuper/backend/windows_startup.py" "Terabox Auto-Backuper/DOCS/HERMES-BACKUP.md" "Terabox Auto-Backuper/DOCS/README.md" "Terabox Auto-Backuper/DOCS/ERRORS_LEARNINGS.md"
   ```
   Compile-check antes: `python -m py_compile app.py backend/windows_startup.py` (dever do cwd do projeto).
6. **Nada mais**: não mexer em `data/app.db`, mappings, frontend, outros módulos; não rodar sync; não reiniciar o servidor; não tocar em outros projetos do repo (há pastas untracked de outros — não commitar).

## PROIBIDO

- Reautenticar/fechar navegador; imprimir cookie/senha/URL assinada; `git push`; `git add -A`/`.`/`--amend`; janela/console visível; editar o brief; mexer em outros projetos do repo.

## CRITÉRIO DE ACEITE

- `python -m py_compile app.py backend/windows_startup.py` ok; `main()` com `--hidden` não chama `webbrowser.open` (evidência: trecho do diff); `_get_command()` devolve o comando com `--hidden` (evidência: `python -c "from backend import windows_startup as w; print(w._get_command())"` — sem abrir nada).
- `DOCS/HERMES-BACKUP.md` criado, `ERRORS_LEARNINGS.md` com a entrada nova, `DOCS/README.md` com ponteiro.
- Commit `OPENCODE-WORKSPACE` + `Ordem: IF-20261228-008` só com os 5 arquivos; `git status --short` sem resto fora do já-untracked.

## CONTRATO DE RETORNO

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`. Sem pergunta aberta; se faltar decisão, UMA linha `Decidir GESTOR-IF: ...`.

Ordem: IF-20261228-008
