# IF-20261226-017 — Backup diário do Hermes Agent para o Terabox via script (relato)

## RESULTADO
CONCLUIDO (com o Terabox bloqueado e registrado): backup local diário do Hermes Agent implementado, provado e agendado; o envio ao Terabox fica dependendo de credencial/sessão do NMarlon (`--enviar` sai com exit 3 e mensagem clara).

Entregue em `2-Gestor`:
- `scripts/hermes_backup.py` (novo, stdlib): junta `C:\Users\Marlon\AppData\Local\hermes` (config.yaml, .env, auth.json, SOUL.md, state.db, kanban.db, projects.db, response_store.db, runs_idempotency.db, shared-state.db, verification_evidence.db, `cron/`, `memories/`, `memory/`, `skills/`, `desktop/`, `profiles/` — cada `.db` copiado com `sqlite3` `backup()` = consistente com o banco em uso), exclui caches/installs/tools/node_modules/logs/attachments/etc., zipa (`compresslevel=1`) como `hermes-backup-YYYYMMDDTHHMMSSZ.zip` em `C:\ARCA\Backup\Hermes\` (fora de repo/OneDrive), rotação `--manter N` (default 2; só `hermes-backup-*.zip`), log de uma linha em `C:\ARCA\Backup\Hermes\hermes-backup.log` (ts/arquivo/bytes/sha256/duração/exit), `--dry-run`, `--destino`, `--enviar` (exit 3).
- `DOCS/BACKUP-HERMES-TERABOX.md` (novo): o que entra/sai, destino, rotação, log, como agendar, como testar, bloqueio Terabox + Decidir.
- Tarefa agendada: `HermesBackupTerabox` (diária 04:00, `pythonw.exe` = sem console); `schtasks /Query` mostra próxima execução 27/12/2026 04:00.
- Terabox: sem app/credencial/sessão na máquina; `--enviar` → exit 3 "Terabox bloqueado: sem credencial/sessao do NMarlon — ver Decidir".

## status
CONCLUIDO — backup local provado por execução real (zip de 607 MB, íntegro) e agendado; **Terabox bloqueado** (Decidir do NMarlon); 1ª execução automática em 27/12 04:00 a conferir.

## arquivos_alterados
- `2-Gestor` commits: `f1a1f5c` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-017`) `scripts/hermes_backup.py` + `DOCS/BACKUP-HERMES-TERABOX.md` (+319); `82dfd68` (idem) fix `copiar_sqlite` → `sqlite3 backup()` + doc (+10/−22); `f05d8bb` (GESTOR-IF, trailer) alinhou o doc ao script (ajuste final deixado pelo executor sem commit na rodada 3); `b4a8c13` brief + este relato; `39c30b9` adendo da 015 (contexto).
- Tarefa Windows `HermesBackupTerabox` (schtasks) criada; `C:\ARCA\Backup\Hermes\hermes-backup-*.zip` + `hermes-backup.log` (do teste foram para tmp e removidos depois).

## comandos_executados
- Gestor: `despachante.py registrar-ordem` (017), brief (seq 741), 4 rodadas `oc-brief.ps1 -Dir 2-Gestor` (r1 `oc-backup-hermes-terabox.log`, r2 `-r2`, r3 `-r3`, r4 `-r4`), `schtasks /query /tn HermesBackupTerabox`, execução real do script (`--destino` tmp, `--manter 1`), verificação do zip (`zipfile`, `state.db` extraído + `PRAGMA integrity_check`), teste da rotação via `hermes_backup.rotacionar(...)`, comparação do `integrity_check` com o state.db vivo copiado por `sqlite3 backup()` (scratch `verify_hb_zip.py`, `check_live_state_integrity.py`).
- OpenCode: rodadas 1–4 (ver Delegacao): escreveu script/doc, registrou a tarefa, testou `--enviar` (3) e `--dry-run`, commitou `f1a1f5c` (rodada 3, com o modelo de fallback `opencode-go/deepseek-v4.1-flash`), ajustou `copiar_sqlite` e commitou `82dfd68` (rodada 4).

## evidencia
- Execução real (18:04–18:07): `arquivo=/tmp/hb-test\hermes-backup-20261226T210419Z.zip bytes=607142472 sha256=d696130e89b8aa39f3df6311fba5b9d495ff6766e32d3c99b75c12416a95bdc5 itens=6180 origem_bytes=1512472400 duracao_s=190.3 exit=0` (o zip foi parar em `C:\tmp\hb-test\` porque `$TMPDIR=/tmp` no bash — caminho resolvido pelo Python no Windows; não é defeito do script no uso normal, que usa `C:\ARCA\Backup\Hermes\`).
- Zip (verificado pelo gestor): 6.180 entradas, `testzip()=None` (sem corrupção), topo com `config.yaml, .env, auth.json, SOUL.md, state.db, kanban.db...`; `state.db` extraído = 739.241.984 B, `integrity_check` = `malformed inverted index for FTS5 table main.messages_fts_trigram`.
- O mesmo `integrity_check` no state.db VIVO copiado via `sqlite3 backup()` (gestor, 10,1 s): MESMA mensagem — anomalia FTS5 pré-existente do banco, não causada pelo backup.
- `backup()` de state.db: 10,1 s no teste do gestor / 10,78–12,6 s no teste do executor → premissa de ">110 s" que levou à cópia bruta não se confirmou; `copiar_sqlite` voltou a usar a API `backup()` no `82dfd68`.
- Rotação (função `rotacionar` em dir tmp com 3 zips datados + `perfil-conversa-*.zip`): `manter=1` apagou os 2 mais antigos, manteve o mais novo e o `perfil-conversa` intocado.
- `--enviar`: exit 3, mensagem de bloqueio; `--dry-run`: 6179–6180 itens, ~1,51 GB não comprimidos, exit 0.
- `schtasks /query /tn HermesBackupTerabox`: "Hora da próxima execução: 27/12/2026 04:00:00".
- `git show --stat`: `f1a1f5c` 2 arquivos (+319); `82dfd68` 2 arquivos (+10/−22); `f05d8bb` 1 arquivo.

## nao_testado
- Execução automática da tarefa 04:00 (primeira em 27/12 04:00) — conferir zip/log/integridade.
- Zip completo depois do `82dfd68` (a troca para `backup()` foi testada por `copiar_sqlite` direto; o zip de 607 MB foi feito na versão anterior — a estrutura é a mesma, só muda a forma de copiar cada DB).
- Rotação no fluxo real de 2 zips completos (testada pela função `rotacionar`, não por 2 backups completos).
- Envio Terabox (bloqueado; sem credencial/sessão).

## riscos
- O zip contém `.env`/`auth.json` (segredos do Hermes): fica só em `C:\ARCA\Backup\Hermes\` (fora do git/OneDrive) — proteger a pasta; nunca commitar.
- O backup completo leva ~190 s e gera ~607 MB por dia (rotação default 2 = ~1,2 GB em `C:\ARCA\`).
- `state.db` tem anomalia FTS5 pré-existente (`messages_fts_trigram` malformed); não afeta o backup, mas o índice de busca trigram desse banco pode estar quebrado — não é desta ordem.
- A tarefa foi criada sem /RU senha (roda como o usuário no logon interativo do Marlon); se o usuário não estiver logado às 04:00, a tarefa pode não rodar — conferir 27/12.
- `M DOCS/BACKUP-HERMES-TERABOX.md`... (já commitado em f05d8bb/82dfd68; árvore limpa dos arquivos da ordem).
- Free model esgotou limite de uso hoje; rodadas 3 e 4 usaram `opencode-go/deepseek-v4.1-flash` (fallback da cadeia).
- Push pendente: 2-Gestor 85 à frente, 2.1 18, Site 4 (push é do NMarlon).

## proximo_passo
- Conferir 27/12 04:00: `ls C:\ARCA\Backup\Hermes\hermes-backup-*.zip` + `hermes-backup.log`; rodar o `PRAGMA integrity_check` do `state.db` do zip se quiser.
- `Decidir` (NMarlon): fornecer credencial/sessão Terabox ou autorizar o app Terabox para ligar o `--enviar` ao Terabox; o backup local já funciona sem ele.
- Investigar (fora do escopo) a anomalia FTS5 do state.db vivo.

## Perguntas do OpenCode
- "Decidir: fornecer credencial/sessao Terabox do NMarlon para habilitar `--enviar`..." — respondida: escalado ao NMarlon (é o item `Decidir` do proximo_passo); nada mais pendente.

## Delegacao
- OpenCode (4 rodadas oc-brief): r1 timeout 900 s (`du` no hermes); r2 timeout 1200 s (limite do modelo free na metade + execução longa) — deixou script/doc/tarefa; r3 (fallback `opencode-go/deepseek-v4.1-flash`, exit 0) verificou `--enviar`/`--dry-run`, tentou o backup real (morto por timeout do seu comando em ~155 s, sem zip) e commitou `f1a1f5c`; r4 (mesmo fallback, exit 0) ajustou `copiar_sqlite` para `sqlite3 backup()` e commitou `82dfd68`.
- Gestor: registrou a ordem/brief; limpou processos/temporários das rodadas estouradas (`du`, `bash`, zips parciais); fez a execução real do backup (190 s, 607 MB), a verificação do zip/integridade, o teste de rotação, a comparação com o banco vivo, o commit do doc alinhado (`f05d8bb`) e o fechamento.

## Onde está registrado
`2-Gestor`: `scripts/hermes_backup.py`, `DOCS/BACKUP-HERMES-TERABOX.md`, commits `f1a1f5c`, `f05d8bb`, `82dfd68`; brief/relato em `2-Gestor/briefs/2026-12-26-backup-hermes-terabox*.md`; logs `2-Gestor/logs/oc-backup-hermes-terabox*.log`; `2.3 - Fiscal`: ledger seq 730/740/741+ e relatório do veredito; tarefa Windows `HermesBackupTerabox`; destino `C:\ARCA\Backup\Hermes\`.

Ordem: IF-20261226-017
