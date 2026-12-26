# HAIFBE — erros e aprendizados (documento próprio)

Criado em 2026-12-25 por pedido do NMarlon (16:44): "P.S.: VOCÊ também, crie um
documento pra TI (é mais um documento super importante), que vai ter os aprendizados
de SEUS erros, para que não caia no mesmo erro 2x."

Regra deste arquivo: registrar todo erro do HAIFBE (Hermes Agent Industries Flow
Brainstorm-execution) com o que aconteceu, por que doeu e a regra para não repetir.
Atualizar na mesma hora em que o erro aparecer; corrigir junto a doc relacionada
(regra do NMarlon: contradição ou doc desatualizada se corrige na hora e se registra).

## 1. Confiei em premissa sem medir o código (2026-12-25)

- O que aconteceu: o diagnóstico que recebi dizia que o cron ainda usava
  `hermes -p <perfil> -z`; ao medir, o commit `96557b6` (12:59 de hoje) já chamava
  `ponte_api_perfil.py` com a sessão `Gestor`. O "teto 110%" também não estava no
  código: `fiscal_lib.calcular_teto` está fixo em 90 (linhas 490 e 506) e o 110 era
  só exceção no ledger; há ainda `TETO_MENSAL_PCT = 90` em
  `certificacao_eficiencia.py`.
- Por que doeu: o plano poderia nascer desatualizado e contradizer o próprio código.
- Regra: antes de desenhar, ler o código e o estado atuais (git log, grep, state.db)
  e citar a fonte. Premissa de terceiro não é medição.

## 2. Propus trocar sessão por 60% de contexto sem medir a compactação (2026-12-25)

- O que aconteceu: sugeri rodízio de sessão de gestor a 60% de contexto; o NMarlon
  recusou (16:44, item 9). Medi depois que o Hermes já compacta sozinho
  (`compression.threshold 0.7`, `target_ratio 0.25`, `protect_last_n 24`,
  `protect_first_n 3`) e que a memória do projeto mora nos arquivos. Retirei a
  proposta e passei a regra para: compactação nativa + docs + PASSAGEM; sessão nova
  só por quebra, alucinação confirmada por sinal objetivo, ou decisão do DEV.
- Por que doeu: era uma política de memória contra o mecanismo que já existia,
  pagando releitura sem ganho.
- Regra: antes de propor política de memória/contexto, medir o mecanismo existente e
  o custo real; preferir o que preserva a sessão e documenta em arquivo.

## 3. Não conferi o git status dos repos citados antes de fechar o plano (2026-12-25)

- O que aconteceu: o arquivo `Definições Oficiais Manuais/Principais Regras e
  Princípios.md` (diário de 25/12, palavras do NMarlon) estava modificado e sem
  commit no 2-Gestor; o 2.1 estava sem remoto. Corrigido na Fase 0.
- Por que doeu: "tudo no Git" não valia para o próprio texto que eu estava tratando
  como canônico.
- Regra: antes de fechar plano, rodar `git status` e `git remote -v` nos repos
  citados; doc alterada e não commitada é pendência que aparece no relatório.

## 4. Encontrei contradição em doc e deixei para depois (2026-12-25)

- O que aconteceu: o `Dos GERENTES.md` §9 ainda recomendava abrir sessão nova por
  tarefa; a regra 25 (2026-12-24) e a resposta 6 do NMarlon (2026-12-25 16:44) dizem
  o contrário. Eu tinha agendado a correção para a Fase 3.
- Por que doeu: o NMarlon pediu explicitamente (16:44): "atualize as docs com as
  novas regras assim que for atualizar" e "Fique atento às contradições".
- Regra: contradição ou doc desatualizada encontrada ⇒ corrigir a doc na mesma hora,
  registrar o que mudou e seguir. Não postergar correção de doc.

## 5. Quase tratei número medido como se fosse opinião (2026-12-25)

- O que aconteceu: nas respostas 5-9 eu tinha os números (sessões oneshot 24/24,
  média de 126 mensagens e 277 mil tokens de entrada por sessão nova), mas o primeiro
  plano ainda pedia troca de sessão por percentual. Número medido não é enfeite de
  relatório: é o que decide o desenho.
- Regra: se medi, o desenho tem que obedecer à medição; se a medição contradiz a
  proposta, a proposta cai.

## 6. Ativação do motor deixou CMD visível e o motor morto (2026-12-25/26)

- O que aconteceu: no cutover (IF-20261225-015) o `instalar_tarefas.ps1` engoliu
  `Acesso negado` de `New-ScheduledTaskTrigger -AtLogOn` sem `-User` e só registrou
  `IF-Motor-Watchdog`, imprimindo "Tarefas criadas"; o watchdog rodava
  `powershell.exe -WindowStyle Hidden` a cada 1 min em sessão interativa e abria
  console visível na tela do NMarlon (o "CMD"); o `Start-Process -ArgumentList @(...)`
  não citava o caminho com espaço; e o motor era chamado por caminho
  (`pythonw ...\motor\despachante.py`) em vez de módulo (`-m motor.despachante`),
  então o `from . import` quebrava e o watchdog repetia `motor iniciado`/`exit=1`
  a cada minuto. O NMarlon pausou, fechou o Hermes à força, reiniciou o PC e
  desativou as tarefas; o CMD voltou quando reabilitou.
- Por que doeu: automação que deveria ser invisível virou janela na cara do DEV e
  mentiu "criado" sem estar; o motor nunca subiu e o watchdog virou máquina de
  piscar console.
- Regra: nenhum console/janela visível na área de trabalho do NMarlon; tarefa
  PowerShell só via `wscript.exe //B //Nologo motor\rodar_oculto.vbs <script.ps1>`;
  Python via `pythonw -m motor.despachante` com cwd na raiz do 2.1; instalador com
  `-AtLogOn -User`, erro não engolido e verificação das 3 tarefas; caminho com
  espaço citado no `Start-Process`. Canônico:
  `DOCS/12-REGRAS-OCULTAS-2026-12-26.md`; ordem `IF-20261226-001`.
