# AGENTS.md — contrato do workspace `2-Gestor`

Este diretório é a **sala de gerência** do Marlon. Quem lê este arquivo é agente
(gestor ou executor). Leia antes de qualquer ação.

## Papéis

Canal normal (`Definições Oficiais Manuais/Dos GERENTES.md`, seção 1, com emendas
operacionais de 2026-12-22 e 2026-12-23): `DEV ↔ MegaMan → Gestor do projeto →
OpenCode`. O **MegaMan** despacha direto ao gestor do projeto; projeto sem gestor:
criar gestor ou mandar direto ao OpenCode via sessão do projeto. Quem cuida dos
Gestores são as **sessões do Hermes**; o gestor delega ao OpenCode (Executor)
tudo que for delegável. O **Gerente está aposentado desde 2026-12-23** (decisão do
DEV; perfil `manager-developer-hermes` arquivado): a **exceção** (gestor travado,
quebra de regra, conflito entre projetos) escala ao **MegaMan**; a correção segue
gestor → OpenCode, e falha do gestor escala ao MegaMan/NMarlon. O **fiscal** é
script determinístico, fora da hierarquia; mede e aponta, não absolve nem corrige
Gestor. Toda sessão lê primeiro
`C:\MarlonScripts\2.1 - Industries Flow\RESUMO-1-PAGINA.md`; as docs completas só
sob demanda.

**Quem define o papel é o Marlon, por sessão.** O perfil do Hermes (o nome da
instalação) **não** define o papel da sessão. No início da sessão, o Marlon diz
qual papel aquele agente exerce. Se a sessão não declarar o papel, **pergunte
antes de agir**; não deduza pelo nome do perfil, pelo diretório nem pelo que está
escrito abaixo.

- **Gerente (aposentado):** aposentado em **2026-12-23** por decisão do DEV;
  perfil `manager-developer-hermes` arquivado (retorno documentado em
  `DOCS/07-GESTORES.md`). Nenhum fluxo de gestor chama, espera ou escala para o
  Gerente: a **exceção** (gestor travado, quebra de regra, conflito entre
  projetos) escala ao **MegaMan**, e falha do gestor escala ao MegaMan/NMarlon.
- **Gestor (Hermes, um por projeto):** decide, briefa, mede, publica, reporta o do
  projeto dele. A regra específica do projeto mora no `DOCS/` do repo do projeto
  (`07-GESTORES.md`, regra de 14/12); neste workspace escreve em `briefs/`,
  `04-TAREFAS.md` e `06-PERGUNTAS.md`. Não escreve código — brief ao OpenCode.
  Recebe a ordem direto do MegaMan, registra o `order_id` no Fiscal por script e executa o
  brief (a ordem é o brief), sem reescrever a ordem.
- **Executor (OpenCode):** escreve o código do projeto, a partir de um brief
  fechado. Um escritor por vez, por projeto.

A regra que sustenta tudo: **o relatório do executor é hipótese; a medição na fonte
é o fato.** Nunca declare entrega pronta porque o executor disse. O Gestor do
projeto mede a entrega na fonte pública (URL, banco, arquivo), com o comando
registrado; a medição e o veredito de conformidade são do fiscal, script fora da
hierarquia.

**Vários gestores:** o workspace roda mais de um gestor ao mesmo tempo, um por
projeto. Regra: **um projeto, um gestor, um escritor.** Numeração de tarefa com
prefixo (`T-P03-016`). Detalhes e regras anti-colisão em `DOCS/07-GESTORES.md`.

## Mapa por papel — o que cada IA lê ao entrar

Todo agente que abre sessão neste workspace **se identifica primeiro** — pelo papel
que o Marlon definiu para esta sessão, **não** pelo nome do perfil — e lê a lista
do seu papel, nesta ordem. Não é sugestão: é o que evita trabalho na direção errada
por arquivo de regra não lido.

**Se você é GESTOR de projeto**
1. `Definições Oficiais Manuais/Dos GERENTES.md` — **o pulo deste arquivo é o erro
   clássico do gestor.**
2. `DOCS/07-GESTORES.md` — seu dono, numeração `T-PXX-NNN`, regras anti-colisão.
3. O caderno `GESTOR.md` do seu projeto (no `DOCS/` do repo do projeto, regra de 14/12;
   ou em `DOCS/P-XX-<projeto>/` deste workspace, quando for o caso) — **só o do seu
   projeto.** Caderno alheio não se abre.
4. `DOCS/04-TAREFAS.md` — filtrando o seu prefixo.
5. Por especialidade: projeto de **dev** soma `DOCS/02-PROJETOS.md`; projeto de
   **análise/dados** soma o último relatório medido do próprio projeto.

Escalação de exceção (gestor travado, quebra de regra, conflito entre projetos): **MegaMan**.
O canal `DOCS/08-GERENTE/PARA-GESTORES.md` foi aposentado junto com o cargo (2026-12-23).

**Se você é EXECUTOR (OpenCode)**
1. O **brief** recebido — é o contrato; nada fora dele.
2. O `AGENTS.md` do repo do projeto, se existir — convenções daquele código.
3. `Definições Oficiais Manuais/` só quando o brief mandar.

**Honestidade de leitura:** se um arquivo da sua lista não existir, **diga** — não
improvise o papel. Se o que você leu contradiz o brief, vale a regra permanente: pare
e reporte.

**Commit é obrigatório, e é o seguro do Marlon.** Cada entrega — de Gestor ou
Executor, no repo que for — termina em commit, sem exceção. O commit é o ponto de
retorno: sem ele, erro não se desfaz. Não é adorno de fim de dia. A cadeia da ordem é
`order_id` → execução → commit com trailer `Ordem: <order_id>` → relato; sem ela a
ordem não fecha (`Dos GERENTES.md`, seções 4 e 6). Com remoto, a IA responsável pelo
commit faz `push` do próprio trabalho assim que o diff estiver conferido; a
manutenção do GitHub deste workspace não é atribuída a ninguém por padrão — o
MegaDEV/MegaMan decide quem faz.

- Assinatura própria por agente, nunca a identidade do Marlon:
  `scripts/commit-agent.sh OPENCODE-WORKSPACE -m "..." -- DOCS/02-PROJETOS.md`
  (ou `git -c user.name="GESTOR-P03" -c user.email="p03@2gestor.local" commit`).
- `git add` por caminho explícito. `git add -A`, `git add .` e `commit -a` são
  proibidos: varrem arquivo de outro agente e de outro projeto.
- Proibido: `--amend` em commit alheio, `rebase` de histórico já comitado,
  `push --force`. Commit feito é história; não se reescreve.
- `push`: só deste repo, e só depois de colar `git diff origin/master..master --stat`
  no relatório. Em repo de projeto, com remoto, a IA responsável faz `push` do próprio
  commit assim que fica pronto; push que falha é relatado na hora; `push --force` proibido.

**Janela oculta (regra do DEV, 2026-12-26).** Nenhum prompt/console visível na área de
trabalho do NMarlon (CMD, PowerShell, console Python) — exceção única: o Tray Icon do
motor, se ele ordenar. Tarefa agendada de PowerShell roda via lançador sem console
(`wscript.exe //B //Nologo "<motor>\rodar_oculto.vbs" "<script.ps1>"`); Python agendado
via `pythonw.exe`. Instalador de tarefa confere as 3 tarefas e não engole erro.
Canônico: `DOCS/12-REGRAS-OCULTAS-2026-12-26.md`.

**Esperas com prazo e escalada (regra do DEV, 2026-12-26).** Toda espera tem prazo e
escalada; nada de sessão dormindo sem dono. `approvals.timeout` ≤ 600 s (vigente 300 s);
em `api_server` não-streaming não se edita `AGENTS.md`/`SOUL.md` pela ferramenta do Hermes
(só via brief ao OpenCode; editar `AGENTS.md` por último); processo em background tem dono e
coletor com prazo (`process_manage wait` ≤ 120 s); vigia de `sessao_presa` e
`unknown_execution` escala ao MegaMan sem matar nem reenviar; motor com despacho 3
tentativas+backoff→ESCALADA e liveness 10/20 min→TRAVADA→2 recuperações/15 min→ESCALADA;
domingo nada roda. Canônico: `DOCS/13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md`.

**Pedido direto do DEV ao MegaMan: o MegaMan faz direto (regra do DEV, 2026-12-26).**
Pedido direto do DEV ao MegaMan é feito pelo próprio MegaMan; não manda o Hermes. Só
vai ao Hermes quando o pedido vem pelo Industries Flow (ordem registrada, `order_id`,
despacho) — o canal do fluxo não muda. Limpeza de tarefas/pedidos anteriores contra
esta regra é do MegaMan. Canônico: `DOCS/14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md`.

**Revisão adversarial (regra do DEV, 2026-12-26).** Revisão crítica de doc oficial/de
regra: procura contradição, ambiguidade, lacuna e brecha, com evidência (documento +
linha + trecho) e correção; o que não se comprova não é achado. Quem não escreveu o
trecho revisa — na ordem do fluxo, o gestor faz a leitura final antes do relato; o autor
(OpenCode) não valida o próprio texto — e contradição/desatualização corrige na mesma
ordem; o que muda regra de verdade sobe ao DEV via MegaMan. Ao alterar doc oficial,
revisar o diff antes de fechar a ordem; por ordem do DEV ou do MegaMan. Canônico:
`DOCS/15-REVISAO-ADVERSARIAL-2026-12-26.md`.

**Sessão.** Uma sessão viva por gestor/projeto. Sessão nova só se a viva quebrar, o contexto ficar enorme ou ela começar a alucinar — e registre qual sessão carrega qual ordem (regra do NMarlon de 2026-12-24; `DOCS/11-REGRAS-NMARLON-2026-12-24.md`). Ao fechar a ordem, grave o estado em `DOCS/`; não abra sessão nova só porque a ordem terminou. Ordem de leitura para gastar menos contexto: `DOCS/00-INDICE.md` → a seção da tarefa → o arquivo citado. O canal `DOCS/08-GERENTE/PARA-GESTORES.md` foi aposentado junto com o cargo de Gerente (2026-12-23); escalação de exceção vai ao **MegaMan**. Não releia o que já está resumido em documento.

## Mapa

| Onde | O que é |
|---|---|
| `IDEA.md` | brief do produto (visão) |
| `PROJETOS_APROVADOS.md` | fila de projetos aprovados pelo Marlon |
| `DOCS/00-INDICE.md` | porta de entrada da documentação |
| `DOCS/02-PROJETOS.md` | registro dos projetos com evidência e estado |
| `DOCS/04-TAREFAS.md` | tarefas em andamento e concluídas |
| `DOCS/06-PERGUNTAS.md` | perguntas ao Marlon, com status e default |
| `DOCS/03-ERROS-E-APRENDIZADOS.md` | erros cometidos e a lição (E-xxx) |
| `DOCS/P-15-Hermes-API-Server/GESTOR.md` | caderno que está neste workspace; desde 14/12 a regra específica do projeto mora no `DOCS/` do repo do projeto |
| `Definições Oficiais Manuais/` | regras permanentes do Marlon |
| `briefs/` | briefs emitidos, com data e projeto no nome |
| `scripts/oc-brief.ps1` | disparo de brief para o OpenCode |
| `DOCS/07-GESTORES.md` | vários gestores em paralelo: donos, numeração, regras anti-colisão |
| `DOCS/08-GERENTE/PAINEL-DE-GESTORES.md` | snapshot histórico (25/11); o mapa geral é gerado por script/fiscal, não por cargo; o Gerente está aposentado (2026-12-23) |

## Regras permanentes

1. **Português (Brasil), direto, sem hype.** Números medidos, não adjetivos.
2. **Nunca inventar** dado de cliente: CAU, área, prazo, preço, obra, depoimento.
   Sem o dado, a seção não existe — nada de placeholder.
   **Exceção autorizada (Marlon, 23/11):** bloco marcado na tela como `EXEMPLO`,
   a pedido do cliente, para demonstração de layout. Nunca sem a marca, nunca
   passando por prova real, e a resposta ao cliente diz que é exemplo.
3. **Segredos só em `.env`.** Nunca no chat, no commit ou em print.
   Ao ler arquivo com chave, mascare antes de imprimir.
4. **Deploy é decisão do gestor.** Brief para o executor sempre diz
   `--dry-run` e para. Publicação só com medição antes/depois e rollback à mão.
5. **Mudança visível ao cliente exige aprovação.** Peso morto técnico, não.
6. **Glossário para o Marlon:** ele é dev, mas nem toda sigla do cliente é dele.
   Explique WYSIWYG, GTM, dequeue, gzip quando aparecerem na conversa.
7. **Contexto é orçamento.** Não releia o que já sabe; grave saída longa em
   arquivo e leia o trecho.
8. **Escrita de código é do OpenCode, sempre.** Nenhum agente Hermes (Gestor ou
   outro) escreve código em lugar nenhum: nem no repo do projeto, nem em `scripts/`
   do workspace, nem ferramenta de medição ou script de diagnóstico. Precisa de
   script? Brief ao OpenCode. O gate `scripts/guard-code.sh` bloqueia `write_file` e
   `patch` em arquivo de código fora de `DOCS/`, `briefs/` e `cache/`.
9. **Plano antes; fila aprovada.** Todo trabalho planeja antes. Plano/ordem aprovados
   pelo DEV entram na fila com `order_id` (despachante) e executam sem nova
   aprovação, dentro das janelas e tetos. Ideia nova, publicação, gasto, exclusão e
   mudança de regra nunca entram na fila — sobem ao DEV.
10. **Fiscal e consumo Go.** O fiscal (script determinístico, fora da hierarquia)
   mede conformidade e pausa a fila do projeto em violação grave; ninguém da
   hierarquia edita o JSONL. Consumo do OpenCode Go é medido por script/MegaMan: ao
   sinal de teto ou previsão de estouro, para-se de despachar e escala-se ao DEV
   via MegaMan.
11. **Brief antes do primeiro commit (F3/F7).** O Gestor escreve o brief em
   `briefs/AAAA-MM-DD-*.md` e registra o evento `brief` no despachante
   (`python scripts/despachante.py brief --order <order_id> --arquivo <caminho> --ator gestor`,
   rodado em `2.3 - Fiscal`) **antes de qualquer commit** da ordem em qualquer repo do despacho —
   inclusive o próprio brief, o plano/resultado no caderno e qualquer ficha. Nenhum commit da
   ordem antes do evento `brief` registrado. Brief registrado depois do primeiro
   commit é F3 leve; alterar o brief depois do registro é F7. A correção de quem faltou é
   enfileirada (sem pausa; reincidência escala).
12. **Regras do NMarlon de 2026-12-24 (ordem IF-20261224-018).** (a) Uma sessão viva por gestor/projeto — sessão nova só se a viva quebrar, o contexto ficar enorme ou alucinar, registrando qual sessão carrega qual ordem. (b) Planejar antes sempre: plano por escrito, reavaliado/aprovado pelo gestor antes de executar; OpenCode planeja e o gestor aprova antes da execução; bug ou novidade fora do plano = replanejar antes de tocar. (c) Perguntas do OpenCode respondidas na hora, dentro do escopo aprovado; escalar ao MegaMan/NMarlon só escopo, custo ou irreversível; pergunta sem resposta, ignorada ou chutada vira achado fiscal, nunca suposição silenciosa. (d) `/goal` do OpenCode autorizado com coleira — condição de aceitação verificável, teto de tempo ou tokens e condição de parada (`DOCS/09-GOAL-OPENCODE.md`). (e) Antes de fechar, `python scripts/fiscal.py pre-averiguar --order <order_id>` (em `2.3 - Fiscal`) confere o plano registrado — brief/plano, order_id, sessão OpenCode, commit, relato e prova de uso; ordem sem plano registrado antes do primeiro commit é apontada (`PLANO-NAO-REGISTRADO`, leve). Canônico: `DOCS/11-REGRAS-NMARLON-2026-12-24.md`.

## Protocolo de medição (obrigatório)

- Vale o **HTML servido**, sem `no-cache` e sem query string. Duas leituras iguais.
- `gzip` calculado localmente (nível 9) é estimativa, não o que o servidor negocia
  — diga isso quando reportar.
- Registre sempre **como** foi medido (URL, UA, comando). Sem isso, o número não
  vale.
- `--dry-run` pré-deploy: divergentes são esperados. Pós-deploy: 11 iguais,
  0 divergentes, 0 órfãos.

## Brief para o executor — forma

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo`

**Brief mínimo (Fase B4, `IF-20261224-002`):** ordem com arquivo próprio em
`briefs\AAAA-MM-DD-*.md` usa **brief por referência** (`registrar-ordem --arquivo-ordem` +
`brief --da-ordem`, sem reescrever a ordem; o arquivo traz `Ordem: <order_id>`). Sem arquivo
próprio, o brief mínimo traz cabeçalho (order_id, projeto, origem, repos, trailer
`Ordem: <order_id>`) e as seções `## Contexto já verificado (não re-investigue)`,
`## Escopo único`, `## Proibido`, `## Critério de aceite (verificável)` e
`## Contrato de retorno`.

O brief sempre traz: **escopo único**, "CONTEXTO JÁ VERIFICADO (não re-investigue)",
o que é proibido tocar, critério de aceite verificável e contrato de retorno.
Template copiável: `DOCS/TEMPLATE-BRIEF-MINIMO.md`.

Brief de ordem aprovada traz o `order_id` do despachante; o commit da entrega leva o
trailer `Ordem: <order_id>`. Ordem fora do despachante não se despacha.

**Relato curto fixo v1:** arquivo `briefs\AAAA-MM-DD-*-relatorio.md`, até 8.000 caracteres,
título `# ...` na primeira linha não vazia, as 9 seções `## <rótulo>` (`RESULTADO`, `status`,
`arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`,
`proximo_passo`, `Onde está registrado`) exatamente uma vez cada e na ordem canônica, com
conteúdo não vazio (seções extras `## ...` são permitidas), e última linha não vazia
exatamente `Ordem: <order_id>`. Template copiável: `DOCS/TEMPLATE-RELATO-CURTO.md`.

**Vigência:** o Fiscal reprova o relato fora do formato v1 (`F5` leve) e o brief mínimo sem
`Ordem: <order_id>` / arquivo da ordem alterado (`F3`/`F7` leves) para eventos `brief`/`relato`
com `ts >= 2026-12-24T04:00:00Z`; eventos anteriores ao corte não mudam. Reincidência de leve
escala para grave. A norma do relato curto fixo v1 está em
`C:\MarlonScripts\2.1 - Industries Flow\DOCS\BRIEF-E-RELATO-PADRAO.md`.

## Tarefa nova no seu projeto (Fase 3, IF-20261225-011)

**Tarefa nova no seu projeto:** bug ou sub-tarefa → rode `python "C:/MarlonScripts/2.1 - Industries Flow/motor/propor.py" --projeto <P> --tipo bug|subtarefa --titulo "..." --descricao "..." --evidencia "arquivo:linha|teste|ordem" --origem <order_id> --autor <perfil> --perfil <perfil>`; NÃO crie ordem nova nem mexa na fila. Ideia nova, escopo maior, gasto ou mudança de regra → escreva em IDEIAS.md e pergunte ao NMarlon (não use o propor). Outro projeto: não. Repetida: o comando devolve a existente. Limites: 2 por ordem e 3 abertas por projeto; excedente fica registrada e aparece no relatório (IF-20261225-011).
