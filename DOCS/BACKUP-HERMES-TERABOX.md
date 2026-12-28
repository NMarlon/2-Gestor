# Backup diário do Hermes Agent (local + Terabox bloqueado)

Ordem: IF-20261226-017 · Script: `C:\MarlonScripts\2-Gestor\scripts\hermes_backup.py` (Python stdlib).

## O que entra
Origem: `C:\Users\Marlon\AppData\Local\hermes`.
- Arquivos do topo: `config.yaml`, `.env`, `auth.json`, `SOUL.md`, `state.db`, `kanban.db`, `projects.db`, `response_store.db`, `runs_idempotency.db`, `shared-state.db`, `verification_evidence.db`.
- `state.db` (e cada `*.db` encontrado): copiado via API de backup do `sqlite3` (`src.backup(dst)`, consistente com o banco em uso), deixando um `.db` único e consistente no zip — nunca `-wal`/`-shm` soltos. Medido em 26/12: `backup()` do `state.db` leva 10–14 s.
- Diretórios: `cron/`, `memories/`, `memory/`, `skills/`, `desktop/` (se existir) e `profiles/` (cada perfil: configs, `*.db`, `SOUL.md`/`AGENTS.md`, memórias, skills, cron).
- Zip com `compresslevel=1` (zip do Hermes completo fica grande; ver tamanho no relato).

## O que sai (excluído em qualquer nível, constante `DIRS_EXCLUIDOS`)
`cache`, `installs`, `tools`, `node_modules`, `__pycache__`, `.venv`, `uv`, `logs`, `chrome-debug`, `backups`, `.curator_backups`, `attachments`, `audio_cache`, `assets`, `images`, `image_cache`, `bootstrap-cache`, `pastes`, `composer-pastes`, `terminal-sessions`, `locks`, `pending`, `pending_messages`, `plugin-data`, `telemetry`, `runtime`, `sessions`, `source-checks`, `.deleted` (perfis apagados), `.archive`, `.hub`, `.locks`; dirs `eprof-cdp*` (lixo de diagnóstico de skill em perfil, ~16 mil arquivos) e `.curator_*`.
Arquivos ignorados: `*.lock`, `*-wal`, `*-shm`, `*-journal`, `.env.bak-*`, `config.yaml.bak-*` (cópias antigas; o `.env` e o `config.yaml` atuais entram).

## Destino, nome, rotação, log
- Destino padrão: `C:\ARCA\Backup\Hermes\` (fora de repo/OneDrive). `--destino DIR` muda.
- Nome: `hermes-backup-YYYYMMDDTHHMMSSZ.zip` (UTC).
- Rotação: `--manter N` (default 2) apaga apenas os `hermes-backup-*.zip` mais antigos do destino (não toca em `perfil-conversa-*.zip`, `logs/`, `rotation/`).
- Log: uma linha por execução em `C:\ARCA\Backup\Hermes\hermes-backup.log` (`ts arquivo= bytes= sha256= duracao_s= exit=`). `--dry-run` não grava zip nem log.

## CLI e códigos de saída
`python scripts/hermes_backup.py [--destino DIR] [--manter N] [--dry-run] [--enviar]`
- exit 0 = backup ok (ou dry-run)
- exit 1 = erro (ex.: origem ausente, falha de I/O)
- exit 3 = `--enviar` bloqueado: Terabox sem credencial/sessão do NMarlon.

## Agendar (feito)
Tarefa diária às 04:00, sem console (`pythonw.exe`):
```
schtasks /Create /F /SC DAILY /ST 04:00 /TN HermesBackupTerabox /TR "\"C:\Users\Marlon\AppData\Local\Programs\Python\Python311\pythonw.exe\" \"C:\MarlonScripts\2-Gestor\scripts\hermes_backup.py\""
schtasks /Query /TN HermesBackupTerabox /FO LIST
```
Conferir tarefas existentes de backup do Hermes antes de criar outra: `schtasks /query /fo csv | findstr /i "hermes backup"` (em 2026-12-26 não havia tarefa de backup do Hermes; só `Hermes Mobile - *` e `PainelHermes-*`, desabilitadas).

## Testar
```
python scripts/hermes_backup.py --dry-run
python scripts/hermes_backup.py --destino <tmp> --manter 1   # 2x: 1º zip apagado
python scripts/hermes_backup.py --enviar                      # exit 3
```
Verificação do zip: abrir com `zipfile`, extrair `state.db` e rodar `PRAGMA integrity_check` (esperado `ok`).

## Validação (2026-12-26) e tamanho
- Zip completo: 6.180 itens, 1,51 GB não comprimidos → **~607–608 MB** comprimidos (nível 1), ~4–5 min neste disco. Por passar de ~400 MB, a execução real no destino padrão `C:\ARCA\Backup\Hermes\` NÃO foi feita nesta rodada (só `--dry-run`); a tarefa diária vai gerá-lo às 04:00.
- `PRAGMA integrity_check` no `state.db` extraído do zip retorna o MESMO resultado da origem: `malformed inverted index for FTS5 table main.messages_fts_trigram` — corrupção pré-existente do índice FTS5 no Hermes (o banco vivo também retorna isso); a cópia reproduz fielmente a origem. DBs de perfil (`profiles/fiscal/state.db`) e `cron/executions.db` extraídos do zip dão `ok`.

## Bloqueio Terabox + ponto de extensão
Não há app, credencial nem sessão Terabox na máquina (checado em 2026-12-26: `Program Files`/`Local`, variáveis `TERABOX_*`; nada). `--enviar` imprime `Terabox bloqueado: sem credencial/sessao do NMarlon — ver Decidir` e sai com exit 3, sem tentar rede/login. Ponto de extensão: implementar o upload no ramo `if args.enviar:` de `main()` (após a checagem de credencial), mantendo o backup local antes.

Decidir: NMarlon fornecer credencial/sessao Terabox (ou autorizar o app Terabox) para ligar o envio; backup local ja funciona.

## Terabox ligado pelo app Terabox Auto-Backuper (IF-20261228-008, resolve o Decidir acima)
- O envio ao Terabox NAO e pelo `--enviar` (segue exit 3); e pelo app `C:\MarlonScripts\1-Mini-Projetos\Terabox Auto-Backuper` (FastAPI `127.0.0.1:8765`), que sincroniza a pasta do backup para o Terabox.
- Mapping 2 do app (`Hermes Agent - backup diario`): origem `C:\ARCA\Backup\Hermes` **so o topo** (`include_subfolders=false`: zips `hermes-backup-*.zip`, `hermes-backup.log`, `perfil-conversa-*.zip`; `rotation/` e `logs/` ficam fora) -> remoto `/Backup Terabox Auto-Backuper/Hermes Agent/Backups`.
- Auth do app: cookies do navegador (Dia, `dia:Profile 2`) via `rookie-cookies` **0.5.9** (o 0.6.0 e bloqueado pelo Windows Defender); jsToken renova sozinho (`/api/status` authenticated=true).
- App oculto e com autostart: setting `autostart=true` -> HKCU Run `TeraboxAutoBackuper` = `"...pythonw.exe" "...Terabox Auto-Backuper\app.py" --hidden` (flag `--hidden`: nao abre navegador). `auto_sync=true`, intervalo 30 min.
- Prova de envio (2026-12-28, run 99 `completed`): 3 arquivos uploaded (zip 670.850.037 B, log 281 B, perfil-conversa 2.799.507 B), 0 falhas; preview seguinte = `skip 3`; manifesto global com os 3 em `.../Hermes Agent/Backups`.
- Doc do app: `Terabox Auto-Backuper/DOCS/HERMES-BACKUP.md`. Operacao: `POST /api/sync/preview|start {"mapping_ids":[2]}`, `GET /api/sync/status|history`.
