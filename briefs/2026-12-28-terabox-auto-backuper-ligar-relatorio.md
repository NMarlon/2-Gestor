# IF-20261228-008 — relato: Terabox Auto-Backuper ligado ao backup diário do Hermes (mapping 2 + upload provado + autostart oculto)

## RESULTADO
CONCLUIDO — o backup diário do Hermes agora vai para o Terabox pelo app Terabox Auto-Backuper. Mapping 2 atualizado: `Hermes Agent - backup diario`, origem `C:\ARCA\Backup\Hermes` (só o topo, `include_subfolders=false`) → remoto `/Backup Terabox Auto-Backuper/Hermes Agent/Backups`, enabled. Auth pelo cache do app (`dia:Profile 2`, de 14/12, ainda válido; jsToken renova sozinho). **Sync run 99 `completed`**: 3 arquivos enviados — `hermes-backup-20261228T070001Z.zip` (670.850.037 B), `hermes-backup.log` (281 B), `perfil-conversa-2026-11-19.zip` (2.799.507 B), 0 falhas/0 erros; preview seguinte = `skip 3`; manifesto global com os 3 caminhos. App rodando oculto e com **autostart**: flag `--hidden` nova em `app.py` + `windows_startup._get_command()`; setting `autostart=true` → HKCU Run `TeraboxAutoBackuper` = `pythonw ... app.py --hidden` (não abre navegador); `auto_sync=true` (30 min). `rookie-cookies` 0.6.0 estava bloqueado pelo Defender (documentado em 11/08); reinstalado **0.5.9** e import ok.

## status
CONCLUIDO. run 99 completed 12:09:11 (UTC). push `1-Mini-Projetos` `0c05ced..7b5933a` 0/0; 2-Gestor 0/0.

## arquivos_alterados
- `1-Mini-Projetos` `7b5933a` (OPENCODE-WORKSPACE, `Ordem: IF-20261228-008`): `Terabox Auto-Backuper/app.py` (+4/-2: `--hidden`), `backend/windows_startup.py` (+1: comando do Run com `--hidden`), `DOCS/HERMES-BACKUP.md` (novo, 55 linhas), `DOCS/README.md` (+1), `DOCS/ERRORS_LEARNINGS.md` (+7, entrada 2026-12-28) — 5 files, +67/-2.
- `2-Gestor`: brief `0610521`; `DOCS/BACKUP-HERMES-TERABOX.md` `8918b38` (+8: seção "Terabox ligado pelo app"); este relato.
- Fora do git (estado do app em `data/app.db` e registro do Windows): mapping 2 atualizado; settings `autostart=true`; auth_cache jstoken renovado; HKCU\...\Run\TeraboxAutoBackuper; `rookie-cookies` 0.6.0→0.5.9.

## comandos_executados
- Gestor: `pip install --force-reinstall --no-deps rookie-cookies==0.5.9` (0.6.0 dava ImportError por bloqueio do Defender); subiu o app oculto (`pythonw` + uvicorn em :8765); `GET /api/status` (auth ok); `PUT /api/mappings/2` (novo nome/origem/remoto/subpastas); `POST /api/sync/preview` (3 upload); `POST /api/sync/start {"mapping_ids":[2]}` (run 99); polling `/api/sync/status`; `PUT /api/settings {"autostart":true}`; restart com `pythonw app.py --hidden` (novo código); `reg query HKCU Run`; push.
- OpenCode (1 rodada, free, exit 0, `logs/oc-terabox-auto-backuper-ligar.log`): `--hidden` no `app.py` e no comando do autostart; docs; commit `7b5933a`.

## evidencia
- `PUT /api/mappings/2` → `{"id":2,"name":"Hermes Agent - backup diario","local_path":"C:\\ARCA\\Backup\\Hermes","remote_path":"/Backup Terabox Auto-Backuper/Hermes Agent/Backups","include_subfolders":false,"enabled":true}`.
- Preview antes: `files_total 3, counts {"upload":3,"replace":0,"skip":0,"error":0}` (zip 670850037, log 281, perfil 2799507).
- Sync: run 99 — `files_uploaded 3, files_failed 0, errors_total 0, phase completed`; `finished_at 2026-12-28T12:09:11`; depois: preview `{"upload":0,"skip":3}`, manifestos: 3 entradas em `.../Hermes Agent/Backups` (zip md5 8beea0a3ed4f..., `remote_md5 af07567e...`).
- App: `/api/health` ok (0.3.6); `/api/status` `authenticated true`; settings `autostart true, auto_sync true, sync_interval_minutes 30`; processo `pythonw app.py --hidden` (MainWindowHandle 0); registro `TeraboxAutoBackuper = "...pythonw.exe" "...\app.py" --hidden`.
- `git show --stat 7b5933a`: 5 files, 67 insertions, 2 deletions; `git rev-list --left-right --count origin/main...HEAD` = `0 0` (1-Mini-Projetos).

## nao_testado
- Logon seguinte com o autostart (registro já gravado; só vale no próximo logon; agora quem roda é o processo iniciado manualmente).
- Auto-sync do app depois do backup das 04:00 (o scheduler está ligado com intervalo 30 min; não esperei o horário).
- Restore pelo app e upload dos outros 17 mappings (fora do escopo).
- Causa da falha do backup de 27/12 (`exit=1` no `hermes-backup.log`; antes desta ordem).

## riscos
- Se a sessão Terabox do Dia (perfil 2) cair, o sync para até reautenticar (`POST /api/auth/connect`); a renovação automática cobre só o jsToken, não o cookie `ndus`.
- Remoto acumula: cada dia sobe zip novo com nome datado (não há delete remoto); ~670 MB/dia (TeraBox free oficial ~1 TB). Rotação local `--manter 2` não reflete no remoto.
- 670 MB por upload: ~5–11 min (medido ~2–3 MB/s); se o upload falhar a meio o retry repete os blocos (chunked, 7 blocos).
- Defender/pip: o 0.6.0 segue bloqueado; se um `pip install -U` futuro subir para 0.6.x o auth quebra de novo — o pin é 0.5.9.

## proximo_passo
- NMarlon: abrir o Terabox (web/app) e conferir `/Backup Terabox Auto-Backuper/Hermes Agent/Backups` com o zip de hoje; nada mais é necessário.
- Fila: 009 (`fase-u-unificacao-industries-flow`) registrada aguardando; restam espelho-automatico-script (44), teto-ciclos (45), botao .ics (46).

## Delegacao
- OpenCode (1 rodada, free, exit 0): `--hidden` no `app.py` e `windows_startup.py`, docs do app, commit `7b5933a`.
- Gestor: reinstalação do rookie-cookies 0.5.9, subir app oculto, mapping via API, sync + verificação independente (status/histórico/manifesto/DB), autostart (setting + registro), restart com código novo, push dos dois repos, doc 2-Gestor.

## Perguntas do OpenCode
nenhuma

## Onde está registrado
`1-Mini-Projetos`: `7b5933a` (`Terabox Auto-Backuper/app.py`, `backend/windows_startup.py`, `DOCS/HERMES-BACKUP.md`, `DOCS/README.md`, `DOCS/ERRORS_LEARNINGS.md`); `2-Gestor`: brief, `DOCS/BACKUP-HERMES-TERABOX.md`, `logs/oc-terabox-auto-backuper-ligar.log`, este relato; `2.3 - Fiscal`: ledger 846 (despacho complementar 1-Mini-Projetos), 847 (brief), este relato.

Ordem: IF-20261228-008
