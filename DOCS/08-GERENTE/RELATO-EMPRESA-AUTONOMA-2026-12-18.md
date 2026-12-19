# Relato — revisão somente-leitura: empresa de tecnologia autônoma

> **Nota (19/12/2026):** relato histórico da revisão de 18/12. A reescrita `Dos GERENTES.md`
> (seções 0–14, aprovada em 19/12) resolve a contradição apontada no item 8 da seção 2: o
> Gerente não mede nem absolve; medição e conformidade são do fiscal. As propostas da seção 4
> permanecem propostas, não regra.

Ordem do Marlon via MegaMan (17/12/2026, madrugada) · respondido em 18/12/2026 pelo Gerente (`manager-developer-hermes`) · **nada foi alterado**: sem mudança de regra, cron, projeto ou site.

## Quem executou o quê (evidência)

- **OpenCode**, via `scripts/oc-brief.ps1 -Dir 'C:\MarlonScripts\2-Gestor'` com o brief `briefs/2026-12-18-revisao-regras-gerente-gestor.md` (somente leitura): leu os 9 arquivos de regra e devolveu o resumo com `arquivo:linha`. Log: `logs/oc-20261218-120608.log`. Antes/depois: `git status --short` sem alteração em arquivo versionado (só o brief novo e `cache/scratch/`).
- **Gerente** (leitura própria, para conferir — aceita pela ordem): `Definições Oficiais Manuais/Dos GERENTES.md` (90 linhas, cópia em disco), `DOCS/08-GERENTE/REGRAS.md` (525), `DOCS/07-GESTORES.md` (187), `Definições Oficiais Manuais/Principais Regras e Princípios.md` (80), `DOCS/08-GERENTE/PAINEL-DE-GESTORES.md` (170), `PARA-O-MARLON.md` (40), trecho final de `PARA-GESTORES.md`, topo da `LISTA-DE-PEDIDOS.md`, grep em `06-PERGUNTAS.md`.
- **Gerente** (verificação da instalação — comandos literais na seção 3): `hermes --version`, `hermes status --full`, `hermes gateway list`, `hermes cron list` por perfil, `hermes cron status`, `hermes kanban boards/stats`, consulta ro ao `kanban.db`, `grep` no `config.yaml` e `gateway.log`, `ls` do sentinel ESTOP.
- **Estado do repo:** `Definições Oficiais Manuais/Dos GERENTES.md` está **modificado e não commitado** (9+/6− vs HEAD, mtime 14/12 08:41). Li a cópia em disco (a vigente para esta revisão); não comitei nem reverti.

## 1. Regras vigentes hoje

**Gerente** (Dos GERENTES.md itens 1–30; REGRAS.md §0–§15; 07-GESTORES.md "A camada acima"):
- Cuida dos gestores; não é gestor de projeto. Propósito: extrair desempenho e eficiência deles (Dos GERENTES 1, 2, 12).
- Tem autonomia e autoridade para **ordem direta de execução e de interrupção** ao gestor (item 11; 07-GESTORES 157–161).
- Pode decidir sobre projeto **com prós e contras investigados e pesquisa registrada** (item 13).
- **Proibido escrever código de qualquer tipo** (projeto, ferramenta, medição, script); ferramenta que falta vira brief ao OpenCode (itens 4–5; REGRAS §0.3; gate `scripts/guard-code.sh`).
- **Escopo = o pedido literal do Marlon**; não abre frente nem tarefa; máximo progresso só quando ele pedir (item 27; REGRAS §0.2).
- **Planeja, registra o plano e apresenta ao DEV antes de executar** (itens 24–25).
- Não publica em projeto nenhum, não corrige caderno do gestor por cima, não cria projeto, não faz push sem pedido explícito (REGRAS §1).
- Só o Gerente edita `SOUL.md` de gestor; `AGENTS.md` só com aprovação prévia e escrita do Marlon; o próprio `SOUL.md` só o DEV altera (itens 28–30).
- Mantém doc viva, registra erros e aprendizado, entrega resumo do que fez (itens 15, 21–23). Commit com identidade própria, `git add` por caminho (AGENTS.md; REGRAS §4.1).

**Gestor** (07-GESTORES.md; REGRAS §2/§6; PARA-GESTORES.md M-026/27/28/29; Principais Regras):
- "Um projeto, um gestor, um escritor": decide e mede o próprio projeto; mesma autoridade entre gestores.
- **Toda execução é do OpenCode**, por brief: canal único `scripts/oc-brief.ps1`, brief em `briefs/`, nunca no prompt; Plan mode antes do Build; brief pede `--dry-run` e para.
- **Relatório do executor é hipótese; medição na fonte é fato** (REGRAS 20–21). Página no ar: `curl` na URL final, sem cache, duas leituras iguais; código: `git diff --stat` + teste; peso: bytes servidos + gzip local declarado estimativa; todo número carrega URL/UA/comando/data.
- Retorno com campos fixos (REGRAS §2): `RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo` + `Onde está registrado` + relatório em `briefs/<data>-<projeto>-relatorio.md`.
- **Publicação tem gate de 7 passos** (REGRAS §6): dry-run, validação local, **ok do Marlon por publicação** (autorização genérica não cobre mudança visível ao cliente), purge medido, medição antes/depois, rollback escrito, registro no caderno.
- Proibido inventar dado de cliente; bloco `EXEMPLO` marcado só com autorização (AGENTS.md; REGRAS §7); segredo só em `.env`.
- Escopo estrito (M-028); plano antes; ao esgotar, para e reporta; sessão por tarefa e handoff ≤ 8.000 caracteres (REGRAS §3, §15); anti-colisão e numeração `T-PXX-NNN`/`Q-NNN` (07-GESTORES).

**Limites de gasto e aprovação:** não existe teto financeiro nas regras. Só higiene de contexto (teto de bolso ~90k tokens/sessão) e prioridade de token (Jéssica > demais > Erdos com sobra). Exigem aprovação escrita do Marlon: mudança visível ao cliente, publicação, projeto novo, exceções, edição de `AGENTS.md`, `SOUL.md` do Gerente.

## 2. O que falta para a empresa autônoma com cron

1. **Portão de ideias → aprovação → execução:** nada define o funil. Só há o backlog `DOCS/05-BACKLOG-E-IDEIAS.md` e o item 10 de Principais Regras ("pedir aprovação do DEV e então executar"), genérico. Falta: formato da lista, critérios (demanda, monetização, custo estimado, esforço, risco), quem pesquisa, onde registra, como o Marlon aprova com modificações, e a trava "nenhum projeto nasce fora do funil".
2. **Orçamento/teto:** nenhum limite de tokens ou custo por projeto, por dia ou por rodada; nenhuma regra de parar ao estourar; nenhuma ligação com a cota do OpenCode Go.
3. **Kill switch:** existe ordem de interrupção do Gerente e o `hermes pause` nativo; nenhuma regra diz quando/por quem acionar, o que suspende, como retoma e onde registra.
4. **Fila/kanban entre perfis:** as regras só conhecem a fila `04-TAREFAS.md` e o canal `PARA-GESTORES.md`; não citam o kanban do Hermes (existe e funciona). Falta dizer quem cria/reivindica tarefa e como sessões de cron devolvem resultado sem colidir.
5. **Registro de decisões:** decisão fica espalhada em caderno/handoff/pergunta; falta registro único com data, decisão, evidência e quem aprovou.
6. **Matar projeto que não vende:** não existe. Só "fim de projeto quando esgota o permitido" e prioridade por rentabilidade. Falta prazo/custo de revisão e condição de congelar, com decisão final do Marlon.
7. **Proibições da janela autônoma (sem o Marlon):** falta a lista dura — não publicar, não gastar acima do teto, não apagar, não mexer no site principal, não criar/alterar cron, não editar regra, não falar com cliente.
8. **Contradição em aberto:** `Dos GERENTES.md` item 3 (cópia em disco) tira a análise estatística do Gerente e a entrega a "um outro GESTOR específico"; `REGRAS.md` §0.1.2 e `PAINEL-DE-GESTORES.md` continuam dizendo dever do Gerente.
9. **Notificação:** nenhuma plataforma de mensageria configurada; o cron entrega em "origin" (local). Falta definir como o resultado chega ao Marlon.

## 3. O que a instalação Hermes já suporta (verificado, não suposto)

- **Versão:** Hermes Agent v1.0.5 stable (`hermes --version`).
- **Gateway:** rodando — PID 29436, multiplexer do perfil default, servindo os 9 perfis no mesmo processo: default, ctm-p06, filefuse, jessica-p03, manager-developer-hermes, matematico, painel-p05, pdf-tts, researcher (`hermes gateway list`; `gateway_state.json`: `gateway_state=running`, `api_server` conectado em 127.0.0.1:8642). Nenhuma plataforma de mensageria configurada (`hermes status --full`: Telegram/Discord/etc. "not configured").
- **Cron por perfil:** sim. `hermes cron list` por perfil: manager-developer-hermes tem 1 ativo — "Digest 6h30 — ações manuais" (diário 06:30, `digest-manha.py`, no-agent, deliver origin; última execução 18/12 06:30 ok); default tem 1 job "Hermes Backup Diario" **[paused]**; os demais 7 perfis: nenhum. Scheduler roda no gateway (`hermes cron status`: "Gateway is running — cron jobs will fire automatically", heartbeat 4s). Subcomandos: create/edit/pause/resume/run/cancel/runs/incidents/notepad/doctor/tick.
- **Kanban entre perfis:** sim. `hermes kanban` é board SQLite durável compartilhado entre os perfis; a tarefa roda no perfil indicado em `assignee`. Config: `kanban.dispatch_in_gateway: true`, `dispatch_interval_seconds: 60`, `failure_limit: 2`, `auto_decompose: false`. `gateway.log` 16/12 13:50: "kanban dispatcher: embedded in gateway (interval=60.0s)". Existe 1 board (`default`) com 7 ready, 1 blocked, 17 done (tarefas antigas, a mais velha pronta há ~91 dias); `task_runs` registra execuções concluídas pelo perfil `matematico` (`t_1456fac3`, `t_684b9743`, com `worker_session_id`) — dispatch entre perfis já rodou. Board por projeto é suportado (`hermes kanban boards create`), nenhum criado.
- **Kill switch nativo:** `hermes pause` grava sentinel `$HERMES_HOME/ESTOP` e suspende cron dispatch, kanban dispatch e novos turnos; `hermes resume` retira. Verificado: nenhum ESTOP presente (não está pausado).
- **Aprovações:** `approvals.mode: manual`, `cron_mode: deny` (cron não obtém aprovação interativa).
- **Não testado nesta revisão:** disparo de um cron de agente (o único job ativo é script puro), dispatch de tarefa nova no kanban, acionar/retomar o pause.

## 4. Proposta mínima de mudanças nas regras (não aplicadas)

1. **Funil de ideias** (arquivo novo `DOCS/08-GERENTE/IDEIAS-PIPELINE.md` ou seção no REGRAS.md): pesquisa gera lista numerada (alvo 100) com demanda/evidência, público, monetização, esforço, custo estimado de tokens e risco; grava em `05-BACKLOG-E-IDEIAS.md` e apresenta ao Marlon; aprovação escrita, com modificações; só o aprovado vira projeto/tarefa.
2. **Registro de aprovação:** linha única por ideia (ideia → decisão → data → versão aprovada); nada executa sem essa linha.
3. **Teto de gasto:** por projeto, por rodada de cron e mensal global; medido com `scripts/consumo.py`; ao atingir, para e reporta; sem teto definido, cron não roda.
4. **Kill switch na regra:** `hermes pause` acionável pelo Gerente ou pelo Marlon (gasto anômalo, publicação sem ok, loop); registra motivo; retomada com relatório do pendente.
5. **Kanban:** adotar como transporte do despacho de cron — um board por projeto, `assignee` = perfil do gestor, tarefa = `T-PXX-NNN` espelhada, só Gerente/gestor cria; ou declarar `04-TAREFAS.md` fonte única e o kanban só transporte. Escolher uma e escrever.
6. **Registro de decisões:** arquivo único (`DOCS/08-GERENTE/DECISOES.md`) com data, decisão, evidência, aprovador.
7. **Critério de matar/pausar projeto:** revisão após N semanas ou M tokens sem receita/sinal → congela automático + relatório; decisão final do Marlon.
8. **Proibições da janela autônoma:** texto curto — sem ok escrito do Marlon, proibido publicar/deployar, gastar fora do teto, apagar, mexer no site principal, criar/alterar cron, editar regra (Definições/AGENTS/SOUL), responder cliente; cron só em projeto aprovado.
9. **Resolver a contradição** item 3 do `Dos GERENTES.md` × `REGRAS.md` §0.1.2 (análise estatística) e as numerações duplicadas do REGRAS.md (§12×2, §13×2).
10. **Notificação:** definir como o resultado de cron chega ao Marlon — sugestão: reusar o digest das 06:30 já ativo.
