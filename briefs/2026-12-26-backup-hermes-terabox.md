# IF-20261226-017 — Backup diário do Hermes Agent para o Terabox via script (brief)

**order_id:** IF-20261226-017 · **Projeto:** IF · **Repos do despacho:** `2-Gestor`, `2.1 - Industries Flow`, `2.3 - Fiscal` (entrega em `2-Gestor`; docs onde couber).
**Origem:** fila aprovada posição 40 (`backup-hermes-terabox`), aprovação NMarlon 2026-12-23 11:54; 2026-12-26 11:38 (fim da fila: "não urgente: final da fila, sábado/semana que vem" — hoje é sábado); registrada pelo vigia em 2026-12-26 20:03:30Z (seq 730), despachada pelo motor em 20:13:38Z (seq 740).
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261226-017`, sem push.

## PALAVRAS DO NMARLON
Aprovação registrada na fila: NMarlon 2026-12-23 11:54 (item aprovado). Título aprovado na fila-estado: "Backup automático diário de tudo do Hermes Agent (sessões, configurações) p/ Terabox, via script sem consumir tokens depois de pronto; pesquisar junto com o Hermes. Não urgente: final da fila, sábado/semana que vem". (Não há citação literal além dessa; não inventar.)

## Escopo

Objetivo: **backup automático diário de tudo do Hermes Agent para o Terabox, via script, sem consumir tokens depois de pronto.** Entregar o que for possível com o que existe na máquina; o que depender de conta/credencial do NMarlon vai para bloqueio registrado (ver abaixo).

1. **Levantar o que existe (sem inventar)** — rápido, comandos alvo:
   - `C:\Users\Marlon\AppData\Local\hermes\` (config.yaml, .env, state.db ~715 MB, profiles/, gateway/, cron/, assets/…) — tamanhos e o que é "tudo do Hermes Agent".
   - Backup local existente: procurar script/agendamento de backup do Hermes já instalado (ex.: `C:\ARCA\Backup\Hermes\`, tarefas do Windows Task Scheduler com "hermes"/"backup", crons do Hermes, `2-Gestor/scripts/`, skills do Hermes). Reaproveitar o que existir; se nada existir, dizer.
   - Terabox: existe app/credencial/sessão do Terabox na máquina? (`terabox` em PATH/Program Files, cookies de terabox em Edge/Chrome — só a existência, nunca imprimir valor; `.env` com TERABOX_*). Não fazer login, não abrir navegador, não usar senha do NMarlon.
2. **Pesquisa do caminho Terabox (com evidência, tempo-limitado)**: como enviar arquivo ao Terabox por script no Windows (ex.: API não oficial de terceiros / uploader CLI / ponto de montagem / sync do app). Para cada opção: precisa de conta/cookie do NMarlon? precisa de instalar app? risco. Se a única via depender de credencial/sessão do NMarlon → **não improvise**: registre em "Decidir" o que precisaria e implemente todo o resto (itens 3-5).
3. **Implementar o backup local empacotado + rotação** (não depende de Terabox):
   - Script Python stdlib (sem dependências novas) em `C:\MarlonScripts\2-Gestor\scripts\hermes_backup.py`: junta o que o NMarlon chamou de "tudo do Hermes Agent" (perfis/config/sessões — use `sqlite3` `backup()` ou `VACUUM INTO` para copiar `state.db`/DBs de forma consistente com o Hermes rodando; não copiar `-wal`/`-shm` soltos), empacota em `.zip`/`.tar.gz` com data UTC no nome, grava em pasta de destino (ex.: `C:\ARCA\Backup\Hermes\` ou `C:\MarlonScripts\2-Gestor\backups\` — escolha e justifique; nada em OneDrive), rotação (KEEP_BACKUPS configurável, default 2), log JSONL/texto, exit ≠ 0 em falha; `--dry-run`; nunca imprime segredo/caminho de `.env` com conteúdo.
   - Adaptador de upload Terabox: se houver caminho viável sem credencial (item 2), implementar `--enviar` usando-o; senão, deixar o ponto de extensão documentado (`--enviar` recusa com mensagem clara "sem credencial/adaptador Terabox — ver Decidir").
   - Agendamento: registrar a tarefa diária oculta (Windows Task Scheduler ou Hermes cron — escolha conforme o que existe na máquina; nada visível; registrar o comando exato), ou deixe pronto o comando/instalador (`instalar_*.ps1`) se não for seguro registrar.
   - Docs: `C:\MarlonScripts\2-Gestor\DOCS\BACKUP-HERMES-TERABOX.md` curto: o que entra, onde grava, rotação, como agendar, como testar, bloqueio do Terabox (se houver).
4. **Testar de verdade**: rodar o script em `--dry-run` e uma execução real com `KEEP_BACKUPS=1` em pasta temporária (`--destino <tmp>`), mostrar tamanho/hash do arquivo gerado, a rotação apagando o antigo, exit 0; provar que o `state.db` copiado abre (`PRAGMA integrity_check` = ok). Se o envio Terabox não existir, provar que `--enviar` falha com mensagem clara e exit próprio.
5. **Commit** (sem push) e relato ao gestor no contrato de retorno.

## Contexto que o gestor já mediu (não re-medir)

- Hermes: `C:\Users\Marlon\AppData\Local\hermes` (config.yaml, state.db 714.969.088 B em 26/12; profiles em `...\hermes\profiles\`; `gateway/`, `cache/`, `cron/`…). A pasta `C:\ARCA\Backup\Hermes\` existe com conteúdo de novembro/2026 (`logs/`, `perfil-conversa-2026-11-19.zip`, `rotation/`) — pode ser um backup antigo manual.
- Memória do gestor: "backup dual: cron do Hermes + Windows Task Scheduler; KEEP_BACKUPS=2 editável" — procure o script real antes de criar outro (busca pontual; evite `grep -r` em pastas gigantes como `C:\MarlonScripts` inteiro ou OneDrive: estoure timeout e é proibido perder tempo).
- Sem credencial Terabox conhecida nos docs do fluxo; não há app Terabox nos caminhos checados (`Program Files`/`Local`).

## Verificação (colar no relato)

- `python -m py_compile scripts/hermes_backup.py` exit 0 (em 2-Gestor).
- `--dry-run` e execução real em `--destino` tmp: saída colada (arquivo gerado, tamanho, `sha256sum`, rotação, `PRAGMA integrity_check`=ok).
- `schtasks /query /tn <nome>` (ou cron list) se agendou; senão o comando/instalador que ficou.
- `git show --stat HEAD` (2-Gestor) = só os arquivos do escopo; `git log -1 --format='%h %an <%ae>%n%B'` com trailer.

## Limites

- Nada de janela/console visível na tela do NMarlon; nada de instalar aplicativo, abrir navegador, pedir/usar senha ou login do NMarlon (Terabox incluso); não desligar/alterar o Hermes em execução, não mover `state.db` original; não tocar em OneDrive; segredos nunca em brief/relato/commit/log (se precisar de chave, `.env` fora do git); não fazer push; teto OpenCode Go 120%/90%; não ampliar escopo (nada de outros projetos/serviços).
- Se faltar credencial do Terabox, o bloqueio é registrado (linha final `Decidir ...`) e o resto é entregue — não chute API nem credencial.

## Critério de aceite

1. Script de backup que funciona de verdade (saída do teste real colada; zip/arquivo íntegro; rotação ok; exit 0).
2. Agendamento diário oculto instalado (ou comando/instalador pronto e testado) com log.
3. Pesquisa Terabox com evidência (o que dá/não dá; se bloqueio, o que o NMarlon precisa fornecer em `Decidir`).
4. Docs `DOCS/BACKUP-HERMES-TERABOX.md`; commits `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-017`; `.env`/segredos fora do git.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; o que rodou você e o que não rodou. Precisando de decisão: linha final `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-017
