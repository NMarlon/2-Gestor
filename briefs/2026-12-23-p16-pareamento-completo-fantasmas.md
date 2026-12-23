# Brief 2026-12-23 (3) — P-16: script de pareamento completo Microsoft To Do -> MacroHard Todo

**Ordem:** IF-20261223-005 · fila aprovada (origem DEV via MegaMan; correcao enfileirada, plano aprovado pelo MegaMan em 2026-12-23 ~04:00) · **projeto:** P-16 · **Gestor:** GESTOR-P16.
**Repos do despacho:** `C:\MarlonScripts\2-Gestor` (brief, relato, cadernos) e `C:\MarlonScripts\MacroHard-Todo` (caderno `docs/GESTOR.md`).
**Autoridades:** esta ordem; `C:\MarlonScripts\2-Gestor\AGENTS.md`; `C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md`; `docs/GESTOR.md` do P-16.

## CONTEXTO JA VERIFICADO (nao re-investigue)

- **Leitura anterior parcial:** a IF-20261223-004 inventariou o Microsoft To Do com `/me/todo/lists` (endpoint simples), que devolve silenciosamente **38** das **65** listas. Medido de novo nesta ordem: simples = 38 listas (1 pagina); **`/me/todo/lists/delta` = 65 listas** (2 paginas, `truncated=False`, 27 a mais, incluindo `🛒Lista de compras (atual)`). Fonte completa e o delta.
- **Microsoft To Do (delta, hoje):** 65 listas, **678 abertas**, 319 concluidas. Conta `marlonrviana@gmail.com`. Token DPAPI do Agendador To Do (P-08).
- **MacroHard Todo oficial:** WebDAV HostGator `https://techfinder.dev.br/macrohard-dav/mht`, CLI oficial `todo` 0.4.2. Hoje: **39 listas**, 376 abertas, 128 concluidas.
- **Pareamento atual:** 369 tarefas abertas do Microsoft ja existem no MacroHard (criterio lista+titulo normalizado); **0 faltantes** nas 37 listas com par; **28 listas do Microsoft nao tem par no MacroHard**, somando **309 tarefas abertas** (159 com notas, 1 com vencimento, 1 com recorrencia, 0 importancia alta, 0 lembrete).
- **Duplicadas pre-existentes no MacroHard (nao criadas nesta ordem):** 8 grupos, ex.: `🌄 Horário Matinal / 🧖🏻 tomar banho` x8, `👨‍👩‍👧‍👦 Família / ♟️ xadrez com sarinha (ou jogar com sarinha)` x8, `🌄 Horário Matinal / 🍌 lanche da manhã 🥣` x7. Nao apagar.

## ESCOPO UNICO

Escrever UM script Python em `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\apply_pairing_full.py` que le os inventarios de scratch e cria, no MacroHard HostGator, as tarefas faltantes das listas sem par, com `--dry-run` por padrao. NAO rode a aplicacao real: o Gestor roda depois de conferir o dry-run.

Entradas (ja existem, nao regerar):
- `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\ms-inventory-delta.json` (listas abertas/concluidas com `title`, `body`, `due`, `reminder`, `recurrence`, `importance`, `checklist`).
- `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\mh-inventory-full.json` (listas e tarefas abertas+concluidas do MacroHard).
- `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\reconcile-full-plan.json` (plano: `listas_sem_par`, `aberta_mh_concluida_ms`, `duplicadas_destino`).

Credenciais: ler em runtime de `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\p16-hostgator-secrets.txt` (chaves `MHT_WEBDAV_URL`, `MHT_WEBDAV_USER`, `MHT_WEBDAV_PASS`). NUNCA imprimir valores.

## Requisitos do script

1. **Criterio de identidade:** lista por nome normalizado (NFC, casefold, espacos colapsados) + titulo normalizado, com fallback do titulo sem prefixo emoji. Antes de criar, procure a mesma (lista, titulo) entre abertas E concluidas do destino: se existir concluida, NAO crie (divergencia, so reporte).
2. **Criar lista quando faltar:** `todo list add "<nome literal do Microsoft>" --confirm`. Comparar por nome normalizado antes (nunca criar lista com nome que ja existe).
3. **Criar as tarefas:** `todo add "<titulo literal>" --list <listId> --agent agent:hermes-p16`. Preservar:
   - `--notes "<body literal>"` quando houver nota (texto puro; nunca html);
   - `--due YYYY-MM-DD` (e `--time HH:mm` se houver hora) a partir de `dueDateTime.dateTime` (UTC);
   - `--remind` a partir de `reminderDateTime` (ISO com offset) quando houver;
   - `--repeat <daily|weekly|monthly|yearly>` + `--repeat-interval N` + `--repeat-weekday` quando a recorrencia mapear; o que nao mapear, registrar em `nao_preservado`.
   - `--importance high` quando o Microsoft tiver `importance == "high"`.
   - Tarefas com `checklist` do Microsoft: criar com `--step "<titulo>"` por item (o MacroHard suporta steps).
4. **NUNCA:** apagar, concluir ou alterar nada no Microsoft To Do; apagar tarefas no MacroHard; mesclar `📆 Planejamento Semanal` com `📆 Planejamento Semanal (AGENDAR)`; tocar no WebDAV local (`127.0.0.1`) nem no autostart; mexer em `任务` alem de parear.
5. **Saida do dry-run:** contagens por lista (criar N, ja presentes N, divergentes N, listas a criar N) e total; gravar `pairing-full-plan.json` em scratch.
6. **Aplicacao (`--apply`):** executar so quando o flag for passado; gravar `pairing-full-apply.json` com cada acao (lista, titulo, id novo, campos enviados). Idempotente: rodar duas vezes nao duplica.
7. **Fuso:** o MacroHard usa `America/Sao_Paulo` (TODO_TIMEZONE). Converta datas UTC do Graph para a data local antes de `--due`; registre no relatorio as conversoes.

## O que NAO se faz (limites)

- Nao aplicar nada no servidor real (so `--dry-run` nesta rodada).
- Nao editar `data.json` cru nem usar `curl`/PUT direto no WebDAV: so o CLI oficial.
- Nao commitar em `lei-ctyh/MacroHardTodo` (upstream) nem em `origin` sem o trailer da ordem.
- Segredos nunca em codigo, log, commit ou relatorio.

## Criterio de aceite

1. `apply_pairing_full.py` existe, roda `--dry-run` sem erro e imprime contagens por lista coerentes com o plano (28 listas a criar, 309 tarefas).
2. Dry-run duas vezes seguidas da o mesmo resultado (idempotente).
3. Nenhuma escrita no servidor.
4. O codigo passa `python -m py_compile`.
5. Commit do script em scratch NAO se aplica (fora de repo): devolver o caminho do arquivo.

## Contrato de retorno

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo / Onde esta registrado` + `Ordem: IF-20261223-005`.
