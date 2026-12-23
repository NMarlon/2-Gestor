# Relato — Ordem IF-20261223-005 — P-16 MacroHard Todo: corrigir o pareamento parcial (leitura de 38 listas)

**Ordem:** IF-20261223-005 · fila aprovada (origem DEV via MegaMan; correção enfileirada, plano aprovado pelo MegaMan em 2026-12-23 ~04:00) · **projeto:** P-16 · **Gestor:** GESTOR-P16 (esta sessão, perfil `default` do Hermes) · **Executor do script de pareamento:** OpenCode.

**Brief:** `briefs/2026-12-23-p16-pareamento-completo-fantasmas.md`.

## RESULTADO

**CONCLUÍDO.** O pareamento anterior (IF-20261223-004) era parcial: ele leu **38** listas do Microsoft To Do pelo endpoint simples `/me/todo/lists`, que devolve silenciosamente só 38 das **65**. Enumerando por **`/me/todo/lists/delta`** (2 páginas, `truncated=False`), a fonte tem **65 listas, 678 tarefas abertas e 319 concluídas** (não 369 abertas). Havia **28 listas sem par no MacroHard com 309 tarefas abertas** fora do pareamento. Criei no MacroHard HostGator (CLI oficial `todo`, agente `agent:hermes-p16`) as 28 listas e as **309 tarefas** (títulos literais do Microsoft, sem emoji novo), preservando notas, vencimento, recorrência e steps quando o destino suporta. A releitura prova **678/678 abertas do Microsoft presentes, faltantes = 0, listas sem par = 0** e **nenhum grupo novo de duplicadas**. Nada foi apagado ou concluído em nenhum dos dois lados; o Microsoft To Do não foi alterado.

## status

🟢 **CONCLUÍDO** com divergências reportadas (as decisões de mesclar/limpar são do NMarlon).

## arquivos_alterados

- **Workspace `C:\MarlonScripts\2-Gestor`:**
  - `briefs/2026-12-23-p16-pareamento-completo-fantasmas.md` (brief) — commit `5135741` `GESTOR-P16`, trailer `Ordem: IF-20261223-005`, push em `origin`.
  - `DOCS/03-ERROS-E-APRENDIZADOS.md` (E-072) — commit `0b7713f` `GESTOR-P16` + trailer, push.
  - este relato e o adendo de veredito — commit `GESTOR-P16` + trailer, push.
- **Repo `C:\MarlonScripts\MacroHard-Todo`:** `docs/GESTOR.md` (Estado, correção da seção IF-20261223-004 e seção IF-20261223-005) — commit `02cf64b` `GESTOR-P16` + trailer, push em `origin` (`fork`/upstream não recebem push).
- **Repo `C:\MarlonScripts\2.3 - Fiscal`:** só o `log/industries-flow.jsonl` escrito pelos scripts do despachante e os relatórios do Fiscal (sem remoto).
- **MacroHard HostGator (dados, fora de repo):** 28 listas criadas e 309 tarefas criadas. Nada apagado, nada concluído.
- **Não tocados:** Microsoft To Do (só leitura), WebDAV local (`127.0.0.1:8789`, Tailscale `:8445`, autostart), `📆 Planejamento Semanal` × `📆 Planejamento Semanal (AGENDAR)`, site Tech Finder/HostGator fora do endpoint, segredos.

## comandos_executados

- **Leitura Microsoft:** `ms_lists_delta.py` (compara `/me/todo/lists?$top=100` com `/me/todo/lists/delta`) e `ms_inventory_delta.py` (delta paginado + tarefas de cada lista, abertas e concluídas, com `body`, `dueDateTime`, `reminderDateTime`, `recurrence`, `importance`, `checklistItems`), usando o token DPAPI do Agendador To Do (P-08). Somente leitura.
- **Leitura MacroHard:** `mh_inventory_full.py` (CLI oficial `todo lists/tasks/tasks --completed --json`; credenciais lidas de arquivo local em runtime e nunca impressas).
- **Reconciliação:** `reconcile_full.py` (critério lista + título normalizado, fallback sem emoji, concluídas conferidas) → `reconcile-full-plan.json` e `reconcile-after-plan.json`.
- **Delegação:** `powershell ... oc-brief.ps1 -Dir <scratch> -Brief briefs/2026-12-23-p16-pareamento-completo-fantasmas.md -LogPath logs/oc-p16-pareamento-completo.log -TimeoutSec 900` (exit 0; o OpenCode escreveu `apply_pairing_full.py`).
- **Aplicação:** `apply_pairing_full.py --dry-run` (duas vezes, saída idêntica) e `apply_pairing_full.py --apply`; `retry_two.py` para as 2 tarefas cujo `--notes` começava com `-` (o CLI exige `--notes=<valor>`).
- **Governança:** `despachante.py registrar-ordem/despachar/brief/relato/fechar`; `commit-agent.sh GESTOR-P16`; `git push` (git do Git for Windows).

## evidencia

**Antes:**

- Microsoft (`/me/todo/lists?$top=100`): 38 listas, 1 página. Microsoft (`/me/todo/lists/delta`): **65 listas**, 2 páginas, `truncated=False`, 27 listas a mais (incluindo `🛒Lista de compras (atual)`); 678 abertas / 319 concluídas / 997 tarefas, `trunc=False`.
- MacroHard HostGator: **39 listas, 376 abertas, 128 concluídas**.
- Reconciliação: 369 abertas já presentes; **0 faltantes nas 37 listas com par**; **28 listas sem par** (309 abertas: 159 com nota, 1 vencimento, 1 recorrência, 84 steps em 17 tarefas, 0 importância alta, 0 lembrete); 2 abertas no MH e concluídas no MS; 0 abertas no MS e concluídas no MH; **8 grupos de duplicadas pré-existentes** (38 tarefas).

**Dry-run:** 309 a criar em 28 listas; confere com o plano de entrada; duas execuções com saída idêntica.

**Aplicado:** 28 listas criadas; **309 tarefas** criadas (307 no apply + 2 no retry). Erros: 2 (ambos `Option '--notes' argument is ambiguous` por a nota começar com `-`, corrigidos no retry com `--notes=<valor>`, rc=0).

**Depois (releitura):**

- MacroHard: **67 listas, 685 abertas, 128 concluídas** (813 tarefas no total).
- Reconciliação: **678/678 abertas presentes**, **faltantes = 0**, **listas sem par = 0**, duplicadas 38 tarefas em 8 grupos (os mesmos de antes; **nenhum grupo novo**), 4 abertas no MH e concluídas no MS.
- Idempotência: segunda rodada de `--dry-run` = **0 a criar, 309 já presentes, 0 divergentes**.
- Microsoft recontado: 65 listas (mesmo total; só leitura).

**Divergências para o NMarlon decidir (não resolvidas):**

1. Abertas no MacroHard e concluídas no Microsoft (4): `Carne` e `Não Prioridade:` (em `🛒 Compras da Família` — no próprio Microsoft existem abertas E concluídas com o mesmo título), `Avisar sobre o P-Day dos missionários do dia seguinte`, `Tentar arranjar espaço pra Templo`.
2. Concluídas do Microsoft não migradas: **186** (a ordem pediu só as abertas).
3. Só no MacroHard (abertas): 7 (`👞 Engraxar o sapato` em `📆 Planejamento Semanal` e 6 no Distrito 48B).
4. Duplicadas pré-existentes: 8 grupos / 38 tarefas (ex.: `🎖️ Responsabilidades / Tentar arranjar espaço pra Templo` x2; `👨‍👩‍👧‍👦 Família / ♟️ xadrez com sarinha (ou jogar com sarinha)` x8; `🌄 Horário Matinal / 🧖🏻 tomar banho` x8).

**Campos não preservados por tipo e quantidade:** 2 recorrências (`absoluteMonthly` com `dayOfMonth` fixo e `recurrenceTimeZone=UTC` não mapeiam com fidelidade) e 4 steps (título de step ambíguo). Preservados: notas com texto (29 nesta rodada; 130 corpos só de espaço ignorados como vazios), vencimento (1, convertido UTC → America/Sao_Paulo), steps (84 em 17 tarefas).

## nao_testado

- **Sync pelo app/celular** do resultado: só o CLI `todo` foi exercitado; a UI e o Android físico seguem pendentes de ordens anteriores.
- **Migração das 186 concluídas** e das notas das tarefas já existentes: fora do escopo desta ordem.
- **WebDAV local × HostGator:** o pareamento foi só contra o HostGator (oficial), como ordenado.

## riscos

- O MacroHard cresceu de 376 para 685 abertas no HostGator; o app deste PC ainda aponta para o WebDAV local (pendência do DEV), então as novas tarefas não aparecem no app até ele sincronizar do HostGator.
- Duplicadas pré-existentes e divergências de conclusão continuam sem resolução automática: só uma decisão do NMarlon as resolve.
- Se alguma nota do Microsoft tinha HTML, ela foi enviada como texto; medi 0 casos de markup HTML nas abertas.

## proximo_passo

1. NMarlon decidir as divergências (4 de conclusão, 8 grupos de duplicadas, 186 concluídas, 7 só no MacroHard).
2. Decidir WebDAV local × HostGator (pendência 5 do caderno) antes de qualquer sync automático.
3. Corrigir o `todo_core.list_todo_lists` do P-08 para usar `/me/todo/lists/delta` (o app herdou o mesmo limite de 38 listas) — é ordem nova.

## Quem executou o quê (certificação de delegação)

- **Delegado ao OpenCode:** o script de pareamento `apply_pairing_full.py` (inventário, plano, dry-run idempotente, lógica de apply, testes com CLI falso). Brief `briefs/2026-12-23-p16-pareamento-completo-fantasmas.md`; `oc-brief.ps1` exit 0; modelo `opencode-go/subq-savant-1.4-free`, tentativa 1.
- **Feito pelo Gestor:** leitura dos dois lados (inventários), reconciliação, conferência do dry-run, aplicação no HostGator, retry das 2 falhas, releitura, caderno, E-072, brief, relato e governança.
- **Não delegado e por quê:** a leitura do Microsoft To Do (token local do P-08) e a conferência/medição independente ficam com o Gestor, como manda o fluxo. `execute_code` continua bloqueado nesta sessão api_server sem aprovação; scripts foram escritos em scratch (fora de repo) e rodados pelo `terminal`.

## order_id e veredito do fiscal

- **order_id:** IF-20261223-005
- **Veredito do fiscal:** preenchido no adendo `briefs/2026-12-23-p16-pareamento-completo-fantasmas-veredito-fiscal.md` (o veredito sai depois deste relato; relato registrado não se reedita).

## Onde está registrado

- Brief: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-pareamento-completo-fantasmas.md`.
- Relato: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-pareamento-completo-fantasmas-relatorio.md` (este arquivo).
- Caderno do projeto: `C:\MarlonScripts\MacroHard-Todo\docs\GESTOR.md` (seções IF-20261223-004 corrigida e IF-20261223-005).
- Erro/aprendizado: `C:\MarlonScripts\2-Gestor\DOCS\03-ERROS-E-APRENDIZADOS.md` (E-072).
- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`.
- Evidências de medição (scratch, fora de repo): `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\` (`ms-inventory-delta.json`, `mh-inventory-full.json`, `reconcile-full-plan.json`, `reconcile-after-plan.json`, `pairing-full-plan.json`, `pairing-full-apply.json`, `pairing-full-retry.json`, `apply_pairing_full.py`).
