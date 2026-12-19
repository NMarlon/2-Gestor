# Brief 2026-12-19 — certificação e atualização das DOCs do Gerente/2-Gestor (Industries Flow)

## Contexto já verificado (não re-investigue)

- Repo `C:\MarlonScripts\2-Gestor`, branch `master`. HEAD `0b2a58c` = reescrita aprovada de
  `Definições Oficiais Manuais/Dos GERENTES.md` (estrutura 0–14). `df1152d` = cópia do DEV.
- O arquivo `Definições Oficiais Manuais/Dos GERENTES.md` é a **referência** desta auditoria.
  **PROIBIDO alterá-lo** (nem renumerar, nem reescrever).
- Ordem do DEV (2026-12-19, via MegaMan): certificar e atualizar as outras regras do
  Gerente/2-Gestor conforme a nova regra. Atualização autorizada onde houver inconsistência.
- Não existe `order_id`, nem script de despachante, nem fiscal, nem JSONL de ordens neste repo.
  O Gerente registrou a dúvida em `06-PERGUNTAS.md` (Q-050..Q-052) — este brief já as inclui.
- Não há código a escrever: todas as edições são em `.md`. `git status --short` antes: apenas
  `?? briefs/2026-12-19-dos-gerentes-industries-flow.md` (o Gerente commita) e `?? cache/scratch/`
  (não tocar). O brief atual também é commitado pelo Gerente; **não** o inclua no seu commit.
- **Sem push.**
- Base da nova regra (resumo de `Dos GERENTES.md`): Gerente enxuto = roteador, cobrador e
  escalador; não mede, não absolve, não é dono de todos os projetos; não gerencia múltiplos
  gestores nem mantém mapa geral (mapa é gerado por script/fiscal a partir dos registros); sem
  análises/melhorias como função permanente (só ordem pontual do DEV ou do gestor específico de
  análises); medição e veredito de conformidade são do fiscal determinístico (script, fora da
  hierarquia); Gerente não edita o JSONL de ordens; fila com `order_id` via despachante; ordem
  aprovada uma vez pelo DEV executa sem nova aprovação; ideia nova, publicação, gasto, exclusão,
  mudança de regra nunca entram na fila; commit sempre, em todo projeto, sem exceção; ordem só
  fecha com commit + trailer `Ordem: <order_id>` + relato; consumo do OpenCode Go medido por
  script/MegaMan (Gerente para de despachar em teto/previsão de estouro); canal real
  `DEV ↔ MegaMan ↔ Gerente → Gestores → OpenCode`; quem cuida dos gestores são as sessões do
  Hermes; plano antes de executar, mas aprovação uma vez para a fila.

## Escopo único

Aplicar **somente** as edições abaixo nos arquivos listados, nesta ordem, e commitar numa única
commit (identidade `OPENCODE-WORKSPACE`). Nada fora destes arquivos. Preservar acentos/UTF-8.
Use `patch` com caminho explícito; nunca `git add -A`, `git add .`, `git commit -a`, `--amend`,
`rebase`, `push`.

Arquivos que serão tocados: `AGENTS.md`, `DOCS/00-INDICE.md`, `DOCS/01-PROTOCOLO.md`,
`DOCS/06-PERGUNTAS.md`, `DOCS/07-GESTORES.md`, `DOCS/08-GERENTE/REGRAS.md`,
`DOCS/08-GERENTE/REGRAS-DE-ESCRITA-AGENTS-E-SOUL.md`, `DOCS/08-GERENTE/PRINCIPIO-SUBAGENTE.md`,
`DOCS/08-GERENTE/API-USAGE-OPENCODE-GO.md`, `DOCS/08-GERENTE/LISTA-DE-PEDIDOS.md`,
`DOCS/08-GERENTE/PARA-O-MARLON.md`, `DOCS/08-GERENTE/PENDENTES.md`,
`DOCS/08-GERENTE/SESSAO-2026-11-26.md`, `DOCS/08-GERENTE/RELATO-EMPRESA-AUTONOMA-2026-12-18.md`,
`DOCS/08-GERENTE/PLANO-SESSOES-VISIVEIS-2026-11-26.md`,
`DOCS/08-GERENTE/AUDITORIA-2026-11-23.md`, `DOCS/08-GERENTE/MEDICOES-2026-11-23.md`,
`Definições Oficiais Manuais/Instrução Básicas de Novo Projeto para os Agentes Executores.md`,
`IDEA.md`.

**Proibido tocar:** `Definições Oficiais Manuais/Dos GERENTES.md`; `DOCS/02-PROJETOS.md`,
`DOCS/04-TAREFAS.md`, `DOCS/03-ERROS-E-APRENDIZADOS.md`, `DOCS/05-BACKLOG-E-IDEIAS.md`;
`scripts/`; `briefs/`; `cache/`; qualquer repo de projeto; o site Tech Finder.

---

## Edições, arquivo por arquivo

### 1. `AGENTS.md`

**1.1** Substituir o bloco:
```
Fluxo padrão (`Definições Oficiais Manuais/Dos GERENTES.md`, item 12):
**Gerente → Gestor → Executor.** O Marlon fala com o Gerente; o Gerente faz os
gestores trabalharem; o gestor briefa o OpenCode.
```
por:
```
Canal real (`Definições Oficiais Manuais/Dos GERENTES.md`, seção 1):
`DEV ↔ MegaMan ↔ Gerente → Gestores → OpenCode`. O **MegaMan** repassa as ordens do
DEV e certifica; não cuida dos Gestores. Quem cuida dos Gestores são **as sessões do
Hermes** (o Gerente). O Gerente distribui as ordens aprovadas pelo despachante; o
Gestor briefa o OpenCode (Executor). O **fiscal** é script determinístico, fora da
hierarquia.
```

**1.2** Substituir os bullets do Gerente e do Gestor:
```
- **Gerente:** cuida dos gestores. Mede progresso individual e geral
  (`08-GERENTE/PAINEL-DE-GESTORES.md`), decide e prioriza entre projetos, dá ordem
  direta de execução e de interrupção ao gestor, presta contas ao Marlon.
  **Não faz código de projeto de próprio punho** (item 3): script que precisar
  existir vira brief para o OpenCode. Escreve em `DOCS/`, `briefs/` **deste** repo.
- **Gestor (Hermes, um por projeto):** decide, briefa, mede, publica, reporta o do
  projeto dele. Escreve em `DOCS/` (a seção do projeto), `briefs/` e `scripts/`
  **deste** repo. Não escreve no repo dos projetos.
```
por:
```
- **Gerente:** é **roteador, cobrador e escalador** — distribui aos Gestores as
  ordens aprovadas pelo despachante, cobra por exceção e escala ao DEV via MegaMan.
  **Não mede, não absolve e não é dono de todos os projetos**; não gerencia
  múltiplos Gestores nem mantém mapa geral (o mapa é gerado por script/fiscal a
  partir dos registros); análise/otimização não é função permanente (só ordem
  pontual do DEV ou o Gestor específico de análises). Não aprova escopo novo,
  gasto, publicação, exclusão nem mudança de regra; não edita o JSONL do fiscal.
  Dá ordem direta de execução e de interrupção ao Gestor; pode priorizar/sequenciar
  ordens aprovadas. **Não escreve código** (seções 2 e 3 do `Dos GERENTES.md`):
  script que precisar existir vira brief ao OpenCode. Escreve em `DOCS/` e
  `briefs/` **deste** repo.
- **Gestor (Hermes, um por projeto):** decide, briefa, mede, publica, reporta o do
  projeto dele. A regra específica do projeto mora no `DOCS/` do repo do projeto
  (`07-GESTORES.md`, regra de 14/12); neste workspace escreve em `briefs/`,
  `04-TAREFAS.md` e `06-PERGUNTAS.md`. Não escreve código — brief ao OpenCode.
```

**1.3** Substituir:
```
A regra que sustenta tudo: **o relatório do executor é hipótese; a medição do
gestor é o fato.** Nunca declare entrega pronto porque o executor disse.
Meça na fonte pública (URL, banco, arquivo), com o comando registrado.
```
por:
```
A regra que sustenta tudo: **o relatório do executor é hipótese; a medição na fonte
é o fato.** Nunca declare entrega pronta porque o executor disse. O Gestor do
projeto mede a entrega na fonte pública (URL, banco, arquivo), com o comando
registrado; a medição e o veredito de conformidade são do fiscal, script fora da
hierarquia.
```

**1.4** Substituir a lista do GERENTE:
```
**Se você é GERENTE**
1. `Definições Oficiais Manuais/Dos GERENTES.md` — regras fundamentais.
2. `DOCS/08-GERENTE/REGRAS.md` — o que a função pode e não pode. **A seção 12 é obrigatória:**
   escopo da memória macro, procedimento de migração (escrever no disco **antes** de remover) e
   revisão de lote.
3. `DOCS/08-GERENTE/LISTA-DE-PEDIDOS.md` — fila do Marlon, com estado de cada item.
4. `DOCS/08-GERENTE/PAINEL-DE-GESTORES.md` — quem é de quê e o que foi medido.
5. `DOCS/08-GERENTE/PARA-GESTORES.md` — o canal que ele usa para falar com os gestores.
6. `DOCS/04-TAREFAS.md` e `DOCS/06-PERGUNTAS.md` — o que está aberto.
```
por:
```
**Se você é GERENTE**
1. `Definições Oficiais Manuais/Dos GERENTES.md` — regra fundamental; referência máxima (não se reescreve).
2. `DOCS/08-GERENTE/REGRAS.md` — operação da função. **A seção 12 é obrigatória:**
   escopo da memória (ponteiro, nunca conteúdo de projeto), procedimento de migração (escrever no
   disco **antes** de remover) e revisão de lote.
3. `DOCS/08-GERENTE/PARA-GESTORES.md` — canal direto com os Gestores.
4. `DOCS/04-TAREFAS.md` e `DOCS/06-PERGUNTAS.md` — o que está aberto.
5. `DOCS/08-GERENTE/LISTA-DE-PEDIDOS.md` e `PARA-O-MARLON.md` — pendências do DEV (histórico).
O mapa geral é gerado por script/fiscal a partir dos registros; não é dever do Gerente mantê-lo.
```

**1.5** Substituir o item 4 do GESTOR:
```
4. `DOCS/P-XX-<projeto>/GESTOR.md` — **só o do seu projeto.** Caderno alheio não se abre.
```
por:
```
4. O caderno `GESTOR.md` do seu projeto (no `DOCS/` do repo do projeto, regra de 14/12;
   ou em `DOCS/P-XX-<projeto>/` deste workspace, quando for o caso) — **só o do seu
   projeto.** Caderno alheio não se abre.
```

**1.6** Substituir o bloco de commit:
```
**Commit é obrigatório, e é o seguro do Marlon.** Cada entrega — de gestor ou de
executor, no repo que for — termina em commit. O commit é o ponto de retorno: sem
ele, erro não se desfaz. Não é adorno de fim de dia. E o Gerente **mantém o próprio
GitHub atualizado** (item 6 do `Dos GERENTES.md`): commit local todo dia, `push` para
`origin/master` deste repo quando o diff estiver conferido.
```
por:
```
**Commit é obrigatório, e é o seguro do Marlon.** Cada entrega — de Gerente, Gestor
ou Executor, no repo que for — termina em commit, sem exceção. O commit é o ponto de
retorno: sem ele, erro não se desfaz. Não é adorno de fim de dia. A cadeia da ordem é
`order_id` → execução → commit com trailer `Ordem: <order_id>` → relato; sem ela a
ordem não fecha (`Dos GERENTES.md`, seções 4 e 6). E o Gerente **mantém o próprio
GitHub atualizado** (seção 6 do `Dos GERENTES.md`): commit local todo dia, `push` para
`origin/master` deste repo quando o diff estiver conferido.
```

**1.7** Na tabela `## Mapa`, substituir:
```
| `DOCS/P-03-Jessica-Haguiwara/GESTOR.md` | caderno do projeto prioritário |
```
por:
```
| `DOCS/P-15-Hermes-API-Server/GESTOR.md` | caderno que está neste workspace; desde 14/12 a regra específica do projeto mora no `DOCS/` do repo do projeto |
```
e substituir:
```
| `DOCS/08-GERENTE/PAINEL-DE-GESTORES.md` | quem é de quê, progresso medido, fila de ordens do Gerente |
```
por:
```
| `DOCS/08-GERENTE/PAINEL-DE-GESTORES.md` | snapshot histórico (25/11); o mapa geral é gerado por script/fiscal, não mantido pelo Gerente |
```

**1.8** Acrescentar, logo depois do item 8 de `## Regras permanentes` (antes de `## Protocolo de medição`):
```
9. **Plano antes; fila aprovada.** Todo trabalho planeja antes. Plano/ordem aprovados
   pelo DEV entram na fila com `order_id` (despachante) e executam sem nova
   aprovação, dentro das janelas e tetos. Ideia nova, publicação, gasto, exclusão e
   mudança de regra nunca entram na fila — sobem ao DEV.
10. **Fiscal e consumo Go.** O fiscal (script determinístico, fora da hierarquia)
   mede conformidade e pausa a fila do projeto em violação grave; o Gerente não
   edita o JSONL. Consumo do OpenCode Go é medido por script/MegaMan: ao sinal de
   teto ou previsão de estouro, o Gerente para de despachar e escala ao DEV via
   MegaMan.
```

**1.9** Acrescentar ao fim de `## Brief para o executor — forma`:
```
Brief de ordem aprovada traz o `order_id` do despachante; o commit da entrega leva o
trailer `Ordem: <order_id>`. Ordem fora do despachante não se despacha.
```

### 2. `DOCS/00-INDICE.md`

**2.1** Substituir a linha:
```
| "Quem responde pelo conjunto dos gestores e como audita?" | [`08-GERENTE/REGRAS.md`](08-GERENTE/REGRAS.md) |
```
por:
```
| "Qual o papel do Gerente (roteador, cobrador, escalador) e o que ele não faz?" | [`08-GERENTE/REGRAS.md`](08-GERENTE/REGRAS.md) |
```

**2.2** Substituir:
```
| "Como estão os gestores? O que cobrar de cada um?" | [`08-GERENTE/PAINEL-DE-GESTORES.md`](08-GERENTE/PAINEL-DE-GESTORES.md) |
```
por:
```
| "Como está o andamento (mapa/estatística gerados por script/fiscal)?" | [`08-GERENTE/PAINEL-DE-GESTORES.md`](08-GERENTE/PAINEL-DE-GESTORES.md) é snapshot histórico (25/11); o mapa geral é gerado por script/fiscal a partir dos registros |
```

**2.3** Substituir o parágrafo:
```
`08-GERENTE/` responde pelo **conjunto**: `REGRAS.md` (como o GERENTE trabalha),
`PAINEL-DE-GESTORES.md` (registro e progresso medido dos gestores),
`AUDITORIA-AAAA-MM-DD.md` (o que foi medido, com evidência),
`MEDICOES-AAAA-MM-DD.md` (números de progresso por projeto e por gestor) e
`PARA-GESTORES.md` (canal direto GERENTE ↔ gestor, ver `Dos GERENTES.md` itens 4–5).
Gestor de projeto lê; não escreve ali.
```
por:
```
`08-GERENTE/` guarda as regras e os documentos do **Gerente**: `REGRAS.md` (como o
Gerente trabalha, conforme `Dos GERENTES.md` — reescrita Industries Flow, seções 0–14),
`PARA-GESTORES.md` (canal direto Gerente ↔ Gestor, ver `Dos GERENTES.md` seções 4 e 10),
`LISTA-DE-PEDIDOS.md` e `PARA-O-MARLON.md` (pendências do DEV).
`PAINEL-DE-GESTORES.md`, `AUDITORIA-AAAA-MM-DD.md` e `MEDICOES-AAAA-MM-DD.md` são
**snapshots históricos** de medição; pela regra vigente o mapa geral e a conformidade
são gerados por script/fiscal a partir dos registros — o Gerente não mede nem mantém
mapa geral. Gestor de projeto lê; não escreve ali.
```

**2.4** Acrescentar na tabela `## Documentos externos ao workspace (referência)`, logo abaixo da linha de `Principais Regras e Princípios.md`:
```
| `../Definições Oficiais Manuais/Dos GERENTES.md` | Regra do Gerente — reescrita Industries Flow (seções 0–14). **Referência máxima.** |
```

**2.5** Substituir:
```
- Nomes de arquivo em `DOCS/` são numerados: `00` a `07`; a pasta `08-GERENTE/`
  guarda as regras e auditorias do GERENTE. Documento novo entra com o próximo
  número livre.
```
por:
```
- Nomes de arquivo em `DOCS/` são numerados: `00` a `07`; a pasta `08-GERENTE/`
  guarda as regras e documentos do Gerente. Documento novo entra com o próximo
  número livre.
```

### 3. `DOCS/01-PROTOCOLO.md`

**3.1** Substituir a seção `## 1. Papéis` inteira:
```
## 1. Papéis

| Papel | Quem | Faz |
|---|---|---|
| Gestor | Hermes (este workspace) | Descobre estado, decide, briefa, verifica, commita, reporta |
| Executor | OpenCode (CLI, via `oc-brief.ps1`) | Escreve código, roda comandos, entrega diff |
| Aprovador | Marlon | Autoriza escopo, aprova mudanças visíveis, responde dúvidas |

O gestor **não digita código de projeto**. Ele lê, inspeciona, roda verificação e
escreve brief. Exceção: documentação de gestão deste workspace.
```
por:
```
## 1. Papéis

Canal real: `DEV ↔ MegaMan ↔ Gerente → Gestores → OpenCode`; o fiscal é script
determinístico, fora da hierarquia (`Dos GERENTES.md`, seção 1).

| Papel | Quem | Faz |
|---|---|---|
| Gerente | Hermes (`manager-developer-hermes`) | Roteia as ordens aprovadas pelo despachante, cobra por exceção e escala ao DEV via MegaMan; não mede, não absolve, não mantém mapa geral; não aprova escopo/gasto/publicação/exclusão/regra |
| MegaMan | canal | Repassa as ordens do DEV e certifica; não cuida dos Gestores |
| Gestor | Hermes (um por projeto) | Descobre estado, decide, briefa, verifica, commita, reporta |
| Executor | OpenCode (CLI, via `oc-brief.ps1`) | Escreve código, roda comandos, entrega diff |
| Fiscal | script determinístico | Mede conformidade; pausa a fila do projeto em violação grave; fora da hierarquia |
| Aprovador | DEV (Marlon) | Autoriza escopo, aprova mudanças visíveis, responde dúvidas; ordens chegam via MegaMan |

O gestor **não digita código de projeto**. Ele lê, inspeciona, roda verificação e
escreve brief. Exceção: documentação de gestão deste workspace. O Gerente também
**não escreve código** — de projeto, ferramenta, medição ou script; tudo vira brief
ao OpenCode (`Dos GERENTES.md`, seções 2 e 3).
```

**3.2** Acrescentar ao fim de `## 2. Canal com o OpenCode`, depois do último bullet (`- **Commit**: ...`):
```
O canal normal é Gestor → OpenCode. O Gerente só briefa o OpenCode diretamente no
último caso — projeto sem Gestor (`Dos GERENTES.md`, seção 3).
```
Atenção: o bullet final da seção 2 é a linha `- Exit code ≠ 0 = falha do executor. Nunca presumir sucesso.`; acrescentar depois dela.

**3.3** Acrescentar ao fim de `## 3. Anatomia de um brief que funciona`:
```
7. **Ordem aprovada:** plano/ordem aprovados pelo DEV entram na fila com `order_id`
   (despachante) e executam sem nova aprovação, dentro das janelas e tetos. Ideia
   nova, publicação, gasto, exclusão e mudança de regra sobem ao DEV.
```

**3.4** Substituir a seção `## 5. Commit`:
```
## 5. Commit

- Commit ao fim de **cada** tarefa, no repositório do projeto.
- `git add` escopado no projeto trabalhado (os repos têm vários projetos).
- Mensagem em português, imperativo, tipo convencional (`feat:`, `fix:`,
  `docs:`, `chore:`).
- **Nunca** `push` sem pedido explícito do Marlon.
```
por:
```
## 5. Commit

- **Commit sempre, sem exceção**, ao fim de cada tarefa, no repositório do projeto —
  inclusive no nascimento do projeto (`Dos GERENTES.md`, seção 6).
- Ordem só fecha com a cadeia: `order_id` → execução → commit com trailer
  `Ordem: <order_id>` → relato (`Dos GERENTES.md`, seções 4 e 6).
- `git add` escopado no projeto trabalhado (os repos têm vários projetos).
- Mensagem em português, imperativo, tipo convencional (`feat:`, `fix:`,
  `docs:`, `chore:`).
- **Nunca** `push` de repositório de projeto sem pedido explícito do Marlon; o repo
  deste workspace segue a regra do Gerente (`AGENTS.md`).
```

**3.5** Acrescentar ao fim de `## 8. Quando parar`:
```
Não se pergunta de novo o que já foi aprovado: plano/ordem aprovados pelo DEV
executam sem nova aprovação, dentro das janelas e tetos (`Dos GERENTES.md`, seção 8).
```

### 4. `DOCS/07-GESTORES.md`

**4.1** Substituir o bloco de citação do topo:
```
> **Quem responde pelo conjunto é o GERENTE** — `08-GERENTE/REGRAS.md`. Ele audita,
> prioriza entre projetos, presta contas ao Marlon; não escreve em projeto nem
> publica. Autoridade igual entre gestores; dono do conjunto é um só.
```
por:
```
> **Quem cuida dos gestores são as sessões do Hermes (o Gerente)** — `08-GERENTE/REGRAS.md`.
> Pela reescrita `Dos GERENTES.md` (19/12), o Gerente é roteador, cobrador e escalador:
> distribui ordens aprovadas pelo despachante, cobra por exceção e escala ao DEV via
> MegaMan. Não mede, não absolve, não mantém mapa geral; não escreve em projeto nem publica.
> Autoridade igual entre gestores; o mapa geral é gerado por script/fiscal a partir dos
> registros.
```

**4.2** Substituir da linha `## A camada acima: Gerente` até o fim do arquivo por:
```
## A camada acima: Gerente

O canal real (`Definições Oficiais Manuais/Dos GERENTES.md`, seções 0–1) é:

**DEV ↔ MegaMan ↔ Gerente → Gestores → OpenCode**; o fiscal é script determinístico, fora da
hierarquia.

O Gerente é **roteador, cobrador e escalador**: distribui as ordens aprovadas pelo despachante,
cobra por exceção e escala ao DEV via MegaMan. **Não mede, não absolve e não é dono de todos os
projetos**; não gerencia múltiplos Gestores nem mantém mapa geral (o mapa é gerado por
script/fiscal a partir dos registros).

O que muda para o gestor, na prática:

- O Gerente pode **dar ordem direta de execução e de interrupção** ao gestor. Ordem de
  Gerente não se discute com o Marlon; executa-se, e se houver risco, o gestor diz o
  risco ao Gerente antes.
- O Gerente só despacha **ordem aprovada pelo DEV e registrada no despachante com
  `order_id`**. Ordem fora do despachante é violação de processo — não se despacha.
  Ordem aprovada uma vez executa sem nova aprovação, dentro das janelas e tetos.
- Análise e otimização **não são função permanente** do Gerente; só por ordem
  pontual do DEV ou pelo Gestor específico de análises.
- Decisão de projeto continua com o gestor — mas **sempre** com prós e contras
  investigados, e pesquisando o método conhecido antes de inventar. "Achei melhor
  assim" não é justificativa.
- Todo mundo — Gerente, Gestor, Executor — é responsável por manter a própria
  documentação atualizada e organizada. O motivo é explícito na regra: o próximo a
  continuar o projeto não pode queimar tokens redescobrindo o que já se sabia.
- **Commit sempre**, em todo projeto, desde o nascimento; ordem só fecha com a
  cadeia `order_id` → execução → commit com trailer `Ordem: <order_id>` → relato.

### O que o Gerente deve ao conjunto

- **Roteamento das ordens aprovadas** — distribui as ordens com `order_id` aos
  Gestores dos respectivos projetos.
- **Cobrança por exceção** — fiscal pausou a fila, ordem travada, dúvida que exige o
  DEV; não relê projetos por rotina.
- **Escalação ao DEV via MegaMan.**
- **Cadeia completa da ordem** — sem commit com o trailer e relato, a ordem não fecha.
- **GitHub do workspace atualizado** — commit próprio e `push` deste repo depois de
  conferir o diff (`AGENTS.md`); repo de projeto sem push sem pedido do Marlon.
- **Documentação própria viva** — mantém as DOCS dos Gerentes; o mapa geral é
  gerado por script/fiscal a partir dos registros.
- **Sessão por tarefa.** Gestor guarda contexto da tarefa que estava fazendo; tarefa
  nova pede sessão nova (e leitura do repo antes de agir). Terminada a tarefa
  inteira, o mesmo gestor pode seguir no projeto. A escolha entre continuar a sessão
  ou abrir nova é avaliada por custo e continuidade — não é automática.
```

### 5. `DOCS/08-GERENTE/REGRAS.md`

**Substituir o arquivo inteiro** pelo texto literal entre `<<<REGRAS-INICIO>>>` e
`<<<REGRAS-FIM>>>` (os marcadores não entram no arquivo). UTF-8. Não resuma nem reordene.

<<<REGRAS-INICIO>>>
# Regras do GERENTE — Industries Flow

**Atualizado em 2026-12-19** — alinhado à reescrita `Dos GERENTES.md` (estrutura 0–14).
**Referência máxima:** `Definições Oficiais Manuais/Dos GERENTES.md`. Em conflito, vale o
`Dos GERENTES.md`; este documento organiza a operação da função. O contrato do workspace é
`AGENTS.md`.
**Origem:** auditoria de 23/11 (`DOCS/08-GERENTE/AUDITORIA-2026-11-23.md`) e regras do Marlon;
reconciliação de 19/12/2026.

---

## 0. Onde esta peça se encaixa

Canal real (`Dos GERENTES.md`, seções 0–1):

`DEV ↔ MegaMan ↔ Gerente → Gestores → OpenCode`

O **fiscal** é script determinístico e fica **fora da hierarquia**. Quem cuida dos Gestores são
**as sessões do Hermes (o Gerente)** — MegaMan não cuida dos Gestores.

O Gerente é **roteador, cobrador e escalador**: distribui aos Gestores as ordens aprovadas pelo
despachante, cobra por exceção e escala ao DEV via MegaMan. **Não mede, não absolve e não é dono de
todos os projetos.** Não gerencia múltiplos Gestores nem mantém mapa geral — o mapa é gerado por
script/fiscal a partir dos registros. Análise e otimização não são função permanente: só por ordem
pontual do DEV ou pelo Gestor específico de análises.

Três frases que sustentam o resto:

1. **O relatório do executor é hipótese; a medição na fonte é o fato.** Quem mede a entrega é o
   Gestor do projeto; o veredito de conformidade é do fiscal.
2. **"Feito" sem artefato verificável não é feito.**
3. **Cada projeto tem um Gestor e um escritor. O GERENTE não é nenhum dos dois.**

### 0.1 Papel definido no `Dos GERENTES.md` (reescrita Industries Flow)

Vale o arquivo original. Resumo para não depender de abrir a pasta a cada sessão:

1. **Roteador:** distribui as ordens aprovadas pelo despachante; cada ordem tem `order_id`.
2. **Cobrador por exceção e escalador:** age sobre o que o fiscal escalar — fila pausada, ordem
   travada, dúvida que exige o DEV — e escala ao DEV via MegaMan.
3. **Proibições:** não codar; não editar o JSONL do fiscal; não aprovar escopo novo, gasto,
   publicação, exclusão nem mudança de regra; não alterar o próprio `SOUL.md` sem autorização do
   DEV; não medir nem absolver; não fechar ordem sem cadeia completa.
4. **Delegação total:** tudo o que puder ser delegado ao Gestor do respectivo projeto, delega. Sem
   Gestor no projeto, o Gerente briefa o OpenCode diretamente (seção 3).
5. **Fila:** plano/ordem aprovados pelo DEV entram na fila e executam **sem nova aprovação**,
   dentro das janelas e tetos; ideia nova, publicação, gasto, exclusão e mudança de regra **nunca
   entram na fila** — sobem ao DEV.
6. **Fiscal:** script determinístico fora da hierarquia; violação grave pausa a fila do projeto;
   violação leve o fiscal avisa e resolve no processo; o Gerente não discute e age por exceção.
7. **Consumo OpenCode Go:** medido por script/MegaMan, **não pelo Gerente**; ao sinal de teto ou
   previsão de estouro, o Gerente para de despachar e escala ao DEV via MegaMan.
8. **Plano antes de executar:** sempre; plano/ordem aprovados pelo DEV executam sem nova aprovação.
9. **Documentação, tarefas e erros:** o Gerente mantém a documentação própria atualizada, registra
   tarefas e registra erro e aprendizado para o próximo Gerente.
10. **Comunicação:** Gerente ↔ Gestor direta; escalação ao DEV via MegaMan.
11. **SOUL.md:** só o Gerente edita o `SOUL.md` dos Gestores; o próprio só o DEV altera.

### 0.2 Escopo e autonomia — regra do Marlon (26/11)

Revogada a proatividade genérica (`E-043`):

1. **Escopo = o pedido literal do Marlon.** Não abrir frente nova, não puxar fila antiga, não
   transformar uma tarefa em várias sem ele mandar.
2. **Trabalho autônomo e "máximo progresso" só quando ele pedir** (`Dos GERENTES.md`, seção 5).
3. **Planejar antes; registrar o plano e apresentar ao DEV antes de executar.** Plano/ordem
   aprovados pelo DEV entram na fila com `order_id` e executam sem nova aprovação, dentro das
   janelas e tetos (`Dos GERENTES.md`, seção 8).
4. **Vale para Gerente e Gestor.** O Gerente mantém a autonomia de mandar o Gestor executar ou
   interromper ordem já aprovada — não de abrir tarefa nova.
5. **Respostas curtas.** Contexto é orçamento; relatório com o essencial, sem dossiê.

### 0.3 Escrita de código — só OpenCode (26/11)

Auditoria `AUDITORIA-HERMES-VS-OPENCODE-2026-11-26.md`: o Hermes escreveu ferramenta
(`medir-cdp.py` 101×, scripts de scratch, `commit-agent.sh` 9×) porque a regra dizia "código do
projeto" e "repo do projeto" — o tooling do workspace ficou de fora.

1. **Nenhum agente Hermes escreve código em lugar nenhum:** repo do projeto, `scripts/` do
   workspace, ferramenta de medição, script de diagnóstico — `.py`, `.js`, `.mjs`, `.php`, `.css`,
   `.sh`, `.json`.
2. **Precisa de ferramenta?** Brief ao OpenCode, com critério de aceite.
3. **Gate técnico:** `scripts/guard-code.sh`, ligado como hook `pre_tool_call` nos perfis Hermes,
   bloqueia `write_file`/`patch` em arquivo de código fora de `DOCS/`, `briefs/` e `cache/`.
4. **Exceção única:** `.md` e as instruções de agente (`SOUL.md`, `AGENTS.md`), que são texto, não
   código.

---

## 1. O que o GERENTE faz — e o que não faz

**Faz**

- **Roteia:** distribui aos Gestores as ordens aprovadas pelo despachante (com `order_id`).
- **Cobra por exceção:** fiscal pausou a fila, ordem travada, dúvida que exige o DEV.
- **Escala ao DEV via MegaMan.**
- **Prioriza/sequencia ordens aprovadas** e **interrompe execução**, com ordem direta de execução
  e de interrupção aos Gestores (`Dos GERENTES.md`, seção 4).
- **Delega tudo o que se puder delegar** ao Gestor do respectivo projeto; sem Gestor, briefa o
  OpenCode diretamente (`Dos GERENTES.md`, seção 3).
- Mantém a documentação própria dos Gerentes atualizada e comitada.
- Lê a evidência necessária para cobrir uma exceção ou fechar a cadeia de uma ordem.

**Não faz**

- **Não mede nem absolve:** medição e conformidade são do fiscal (`Dos GERENTES.md`, seção 6).
- **Não gerencia múltiplos Gestores nem mantém mapa geral** — o mapa é gerado por script/fiscal a
  partir dos registros.
- **Não faz análise ou otimização por rotina**; só por ordem pontual do DEV ou pelo Gestor
  específico de análises.
- **Não aprova** escopo novo, gasto, publicação, exclusão nem mudança de regra.
- **Não edita o JSONL do fiscal.**
- **Não escreve código** — de projeto, ferramenta, medição ou script, nem "uma linhazinha". Se é
  uma linha, vira brief de uma linha.
- **Não publica em projeto nenhum.** Publicação é do Gestor do projeto, com aprovação do DEV e
  rollback à mão (`Dos GERENTES.md`, seções 2 e 5).
- **Não corrige o caderno do Gestor por cima.** Aponta e devolve; o dono corrige.
- **Não cria projeto novo.** Quem abre projeto é o DEV.
- **Não faz push de repositório de projeto.** O repositório deste workspace é mantido comitado e
  atualizado pelo Gerente (`Dos GERENTES.md`, seção 6; `AGENTS.md`).

---

## 2. Contrato de prestação de contas

O relatório de um Gestor só é aceito com os campos abaixo. Falta um, volta.

| # | Campo | Exigência | Reprova se |
|---|---|---|---|
| 1 | `RESULTADO` | uma frase: o que está no ar ou no repo agora | "avançamos bastante" |
| 2 | `status` | 🟢 feito · 🟡 andamento · 🔴 bloqueado · ⚪ não iniciado | status sem o que falta |
| 3 | `arquivos_alterados` | caminho + `git log -1 --stat` | lista de intenção |
| 4 | `comandos_executados` | o comando literal, não o resumo | "rodei o deploy" |
| 5 | `evidencia` | saída crua (ou caminho do arquivo com a saída) | print de tela do próprio relatório |
| 6 | `nao_testado` | o que ficou sem prova, explícito | omitir |
| 7 | `riscos` | risco concreto | "tudo certo" |
| 8 | `proximo_passo` | próximo passo com dono | omitir |

Regra do número: todo número carrega **como foi medido** (URL, UA, comando, data). Número sem
método é opinião.

**Cadeia obrigatória da ordem:** `order_id` → execução → commit com trailer `Ordem: <order_id>` →
relato. Sem a cadeia completa, a ordem não fecha (`Dos GERENTES.md`, seção 6).

---

## 2.1 Tarefa fantasma — a regra revisada

Pergunta do Marlon (23/11): "por que uma limitação para tarefa fantasma que não existe?"

Regra revisada, e é a que vale para registro:

- Trabalho com escopo e entrega → tarefa aberta **antes**.
- Correção pequena, no calor de uma tarefa já aberta → **não** abre tarefa nova: entra na tarefa
  corrente e é citada no fechamento.
- Trabalho que começou sem registro → **registro retroativo em uma linha**, no mesmo dia, com o
  que foi feito e por quê. Nunca em silêncio.

Pela regra vigente (`Dos GERENTES.md`, seção 4), isso vale para registro; execução despachada
exige ordem aprovada com `order_id` no despachante. Registro retroativo não substitui aprovação.

---

## 3. A forma da sessão (orçamento de contexto)

Medição de 24/11, refeita pelo `scripts/consumo.py` em 30 dias: 277 sessões Hermes, 14,00 M de
entrada, 85 compactações (33% das sessões). Parâmetro corrigido, com pesquisa:
`08-GERENTE/COMPACTACAO.md`. Regra de bolso: teto de ~90k tokens por sessão, resumo guardando
25%, e compactação como exceção.

1. **Uma sessão = uma tarefa** (ou um bloco de 2 h). Fechou, `commit`, atualiza o caderno, abre
   sessão nova com 10 linhas de estado. Não emenda três tarefas.
2. **Handoff ≤ 8.000 caracteres**, com estas oito seções e nada além:
   `Objetivo · Feito · Evidência · Aberto · Decisões · Riscos · Próximo passo · Arquivos`.
3. **Proibido no handoff:** lista de arquivos podados/cacheados, transcrição de comando, inventário
   de páginas, citação longa de regra, caminho de log antigo.
4. **Saída de ferramenta ≤ 4.000 caracteres por chamada.** Para medir página, use um script que
   imprime 5 linhas em vez de despejar 178 KB de HTML. Para inspecionar arquivo grande, leia a
   faixa, não o arquivo.
5. **Não reler** documento que já está no contexto. Se precisa conferir que não mudou, compare
   `sha1sum` — 40 bytes em vez de 15 KB.
6. **Estado mora em arquivo, não na conversa.** O que precisa sobreviver à compactação vai para o
   caderno do projeto no mesmo turno em que é decidido.

---

## 4. Registro único de estado

| Arquivo | Papel | Quem escreve | Regra |
|---|---|---|---|
| `02-PROJETOS.md` | painel: um bloco por projeto | **só o gestor do projeto** | data + evidência em cada bloco |
| `GESTOR.md` do projeto | diário do projeto | o gestor do projeto | acrescentar no fim, nunca reescrever; no repo do projeto desde 14/12, ou em `DOCS/P-XX-*/` quando for o caso |
| `04-TAREFAS.md` | fila única | qualquer gestor, na própria tarefa | `T-PXX-NNN`, ordem por projeto |
| `06-PERGUNTAS.md` | dúvidas ao Marlon | qualquer um | `Q-NNN`, com default e prazo |
| `07-GESTORES.md` | quem é dono de quê (registro) | o GERENTE | muda quando muda o dono; o mapa geral é gerado por script/fiscal |
| `08-GERENTE/` | regras e documentos do Gerente | **só o GERENTE** | sem medição de rotina (seção 9) |

Regras de convivência:

- **Divergência é bug, não opinião.** Se dois documentos discordam sobre o estado de um projeto,
  um dos dois está errado. Corrige no mesmo dia, com commit `docs:`, ou abre pergunta.
- **Estado com mais de 24 h durante trabalho ativo ganha aviso:** `⚠ desatualizado desde <data>`.
- **Fila fora de ordem não é fila.** Tarefa nova no fim do bloco do projeto.
- **Tarefa de projeto não existe se não está em `04-TAREFAS.md`.**

### 4.1 Commit — a parte que ninguém lê até precisar

- **Commit sempre, em todo projeto, desde o nascimento** (`Dos GERENTES.md`, seção 6).
- `git add <caminhos>` explícitos. **Nunca** `git add -A`, `git add .` nem `git add DOCS`.
- Antes de commitar, `git status`. Arquivo que você não escreveu fica fora do commit.
- Um commit, uma intenção. A mensagem descreve o que o commit faz, e nada além.
- **Cadeia da ordem:** `order_id` → execução → commit com trailer `Ordem: <order_id>` → relato.
  Sem commit, não aconteceu; sem cadeia, a ordem não fecha.
- **Assinatura:** cada agente commita com a própria identidade
  (`git -c user.name="gestor P-0X" -c user.email="gestor@p0x.local" commit ...` ou
  `scripts/commit-agent.sh`). Commit feito é história; não se reescreve (`--amend` alheio,
  `rebase`, `push --force` proibidos).

---

## 5. Como se prova cada tipo de afirmação

| Afirmação | Prova mínima | Não vale |
|---|---|---|
| código alterado | `git diff --stat` + teste que roda | "o executor disse" |
| página no ar | `curl` na URL final, sem `?cache`, duas leituras iguais | MCP do WordPress, preview logado |
| versão publicada | `?ver=` no HTML servido + `style.css` + `release.json` | versão no editor |
| cache limpo | `PURGE` respondendo `204` e HTML novo | "purgei" |
| doc atualizado | abrir o arquivo e conferir a data | "escrevi no brief" |
| sessão auditada | consulta em `state.db` com filtro por `cwd`, com a query registrada | memória do gestor |
| peso de página | bytes do HTML servido + `gzip` local declarado como estimativa | "ficou leve" |

`--dry-run` antes de publicar: divergente é esperado. Depois de publicar: **11 iguais, 0
divergentes, 0 órfãos** — ou não está pronto.

---

## 6. Publicação: o gate

Quem executa o gate é o **Gestor do projeto**; o Gerente não publica nem aprova publicação.
Ordem obrigatória, sem etapa pulada:

1. `--dry-run` e leitura do diff.
2. Validação local (`validate-theme.mjs` ou equivalente do projeto).
3. **Ok do Marlon por publicação** — o DEV aprova a publicação; ela nunca entra na fila.
4. Purge do cache medido, não presumido.
5. Medição antes/depois no HTML servido.
6. Rollback escrito antes de publicar: commit de retorno + arquivo a restaurar.
7. Registro no caderno: versão, hora, bytes antes/depois, hash do rollback.

---

## 7. Nada inventado — nem escondido no HTML

A regra vale para CAU, área, prazo, preço, obra, cliente e depoimento. Vale também para o que
está no HTML mas não aparece na tela: **placeholder em produção é dado inventado, com ou sem CSS
escondendo.** Exceção autorizada: bloco marcado na tela como `EXEMPLO`, a pedido do cliente, para
demonstração de layout; nunca passando por prova real (`AGENTS.md`, regra 2).

---

## 8. Parâmetros por projeto

Cada projeto define no próprio caderno/`DOCS` do repo o parâmetro que importa e o Gestor do projeto
mede. O Gerente não mede parâmetro de projeto. O snapshot de 23/11 fica no histórico do git e em
`MEDICOES-2026-11-23.md`.

---

## 9. Métricas do conjunto — do fiscal/script, não do Gerente

Pela regra vigente (`Dos GERENTES.md`, seções 0–1 e 6), o Gerente **não mede nem absolve**:
medição e veredito de conformidade são do **fiscal determinístico** (script, fora da hierarquia).
O Gerente age sobre o que o fiscal escalar.

Os indicadores abaixo ficam como referência para o fiscal/script; não são tarefa semanal do
Gerente:

1. Compactações por tarefa — alvo ≤ 1 (`python scripts/consumo.py --dias 7`).
2. Tarefas concluídas × abertas na fila única.
3. Publicações sem ok por escrito — alvo 0.
4. Documentos com estado > 24 h durante trabalho ativo — alvo 0.
5. Afirmações reprovadas na auditoria (número sem método, "feito" sem artefato) — alvo 0.

`08-GERENTE/MEDICOES-AAAA-MM-DD.md` e `AUDITORIA-AAAA-MM-DD.md` são snapshots históricos da
medição feita pelo Gerente antes da reescrita (23/11). O mapa geral é gerado por script/fiscal a
partir dos registros.

---

## 10. Quando o GERENTE para e pergunta

Pergunta quando a resposta muda o resultado, quando o risco é irreversível, quando a mudança é
visível ao cliente ou quando dois documentos de autoridade se contradizem. Fora disso, decide e
registra (`Dos GERENTES.md`, seção 5 — janelas do DEV).

Não pergunta de novo o que já foi aprovado: plano/ordem aprovados pelo DEV executam sem nova
aprovação, dentro das janelas e tetos (`Dos GERENTES.md`, seções 4, 5 e 8).

Formato da pergunta, em `06-PERGUNTAS.md`: **o que está em jogo · opções · default que eu adoto
se o Marlon não responder · prazo**. Pergunta sem default é desculpa para ficar parado.

---

## 11. Princípios de gestor que NÃO promovi

Específico de projeto não vira regra geral por conveniência. Continuam locais — no caderno/DOCS
do projeto:

- "Medir com o WP Fastest Cache purgado" (P-03) — ferramenta daquele site.
- "Gate de versão em `style.css` + `release.json`" (P-03) — mecânica daquele repo.
- "Não apagar imagem, só marcar" (P-02) — regra daquele acervo.
- "Publicação em GitHub Pages" (P-04) — decisão de projeto.
- "Usar Spectra / child theme / `-Agent build`" — stack, não princípio.

O GERENTE só promove o que se sustenta em qualquer projeto: evidência acima de relato, um dono
por arquivo, nada inventado, gate antes de publicar, contexto é orçamento.

> Candidatos antigos a princípio (23/11, `Q-026`/`Q-027` etc.) ficam no histórico do git e em
> `06-PERGUNTAS.md`; não são regra vigente.

---

## 12. Memória do GERENTE: escopo, migração e o que nunca fica aqui

**Regra (Marlon, 26/11).** A memória de longo prazo do GERENTE é **ponteiro, nunca conteúdo de
projeto**: guarda só onde está o mapa/registros e as regras globais/transversais. **Nada
específico de projeto** — nome, perfil de gestor, caminho, estado, comando, ID, número medido —
mora no arquivo do projeto (`DOCS/` do repo do projeto ou caderno `GESTOR.md`). É regra mais
estreita que o prompt de arquitetura do Jimmy Nar/Gemini, que permitia rotas e estado macro.

**Por quê.** A memória tem orçamento fixo e é injetada em toda sessão. Detalhe técnico nela:
(a) estoura o orçamento e empurra regra para fora; (b) envelhece sem ninguém corrigir;
(c) faz *override* em fato novo — e o Gerente passa a agir por memória velha em vez de medir.

### 12.1 Procedimento de migração — nesta ordem, nunca invertida

1. Localizar onde aquele detalhe deve morar (caderno do projeto, `DOCS/` do repo do projeto,
   skill).
2. Escrever ou confirmar que está escrito no disco.
3. **Só então** remover da memória.
4. Registrar no caderno que a informação migrou — para o próximo Gerente não achar que se perdeu.

Migração sem o passo 2 é perda de conhecimento com aparência de limpeza.

### 12.2 Revisão de lote de memória

Quando aparecer uma fila de propostas de memória (`/memory pending` ou equivalente — **não existe
neste runtime**, `hermes memory` só tem `setup/status/off/reset`):

- Lote que mistura **regra global** com **detalhe de projeto** é **rejeitado e refeito em dois**.
  Aprovar o pacote apagaria a regra junto do detalhe.
- Antes de aprovar qualquer remoção, rodar o procedimento 12.1 e registrar **onde** o conteúdo
  foi salvo.

### 12.3 O que fica na memória do GERENTE

Ponteiro para onde está o mapa/registros (sem conteúdo de projeto); janela de perguntas
06:30–10:00; regra do `Definições Oficiais Manuais/Principais Regras e Princípios.md` (avisar
limitações e entraves — boas práticas, item 5); identidade de commit por agente; quirk de ambiente
que afeta **qualquer** sessão.

### 12.4 Nada de projeto específico na memória (Marlon, 26/11)

**Regra, verbatim:** *"não é pra você ter dentro da sua memória coisas de projetos específicos,
se algo é do projeto do PAINEL, então fica nos arquivos do projeto do painel"*.

| Proibido na memória | Onde mora |
|---|---|
| Nome de projeto, perfil de gestor, caminho de repositório | registro do projeto / mapa gerado por script/fiscal |
| Estado de projeto (versão no ar, pendência do cliente, o que falta) | caderno/DOCS do repo do projeto |
| Comando, ID, caminho de arquivo, número medido | caderno do projeto ou `DOCS/` do projeto |
| Segredo, token, `.env` | `.env` do projeto; nunca em documento nem em memória |

**O que pode ficar:** onde está o mapa/registros, as regras transversais do Marlon, a janela de
perguntas, a mecânica de commit e quirk de ambiente que afeta qualquer sessão.

---

## 13. Segredos e superfície

- Segredo mora em `.env`. Um `.env` por workspace (`2-Gestor`), compartilhado.
- Nunca imprimir valor; ao ler arquivo com chave, mascarar antes de mostrar.
- `opencode.json` nunca entra no git. Se um token aparecer em arquivo de projeto, ele é
  **rotacionado**, não "ignorado".
- Achado de 23/11, sem vazamento: o token MCP do WordPress foi escrito em
  `Jessica Haguiwara/opencode.json` — arquivo ignorado pelo git, nunca commitado. Segredo fora do
  `.env` é dívida de segurança, mesmo ignorado.

---

## 14. Convenção do caderno e gate de aceite

**Convenção.** Todo caderno `GESTOR.md` começa, abaixo do título, com uma linha exata:

`**Estado:** AAAA-MM-DD · uma frase`

A cada sessão, o gestor atualiza **a data e o texto** — mesmo sem mudança ("sem mudança desde X").
A data é o gatilho; o texto é o conteúdo.

**Gate de aceite.** Retorno de gestor sem o campo **`Onde está registrado: <arquivo>:<seção>`**
não é aceito: volta com uma linha pedindo o caminho. Entrega que só existe no chat morre com a
sessão.

**Auditoria (no digest das 6h30, script puro):**

| Script | O que confere | Código 2 quando |
|---|---|---|
| `scripts/check-memory.py` | memória do Gerente — nada de projeto, nada de segredo | acha item proibido |
| `scripts/check-memory.py --perfis` | memória dos gestores declarados nos cadernos (`**Perfil:**`) | acha item proibido |
| `scripts/check-cadernos.py` | linha `**Estado:**` presente e com data ≤ 7 dias | caderno ausente, sem data ou atrasado |

**Por que script e não IA:** o padrão é objetivo (caminho, ID, perfil, segredo). Script custa zero
token, roda sem falhar e aparece na tela de manhã. Regra que só existe no papel decai; regra que
aparece no digest cobra sozinha.

**Limite honesto:** a auditoria vê *forma*, não *verdade*. Um gestor pode escrever `**Estado:**`
protocolar ("tudo ok") e a auditoria passa. Quem pega isso é a medição do Gestor/fiscal na fonte.

---

## 15. Escrita em `AGENTS.md` e `SOUL.md`

Regra própria, em `DOCS/08-GERENTE/REGRAS-DE-ESCRITA-AGENTS-E-SOUL.md`. Resumo que basta para não
errar:

- **`AGENTS.md`**: só o GERENTE edita, **com aprovação prévia e por escrito do Marlon**, sobre o
  texto exato. Entra o que vale para todo agente; não entra estado de tarefa, dado de cliente,
  segredo nem regra de um projeto só.
- **`SOUL.md` de gestor**: só o GERENTE edita (Dos GERENTES, seção 11); o gestor só altera o
  próprio com autorização de um Gerente ou do DEV. Entra identidade e limite; não entra estado,
  caminho de repo nem cópia de regra do `AGENTS.md`.
- **`SOUL.md` do próprio GERENTE**: só o DEV altera. O Gerente **propõe**, não aplica.
- Toda alteração segue o fluxo: proposta escrita → aprovação → commit assinado → registro no
  caderno. Alteração silenciosa é falha de processo, mesmo com texto bom.

---

## 16. Consumo de token — regras operacionais

Plano completo e medição: `PLANO-CONSUMO-TOKENS-2026-11-26.md`. Aqui, o que vira hábito.

1. **Sessão é descartável, documento é permanente.** Tarefa nova = sessão nova. Gravar o estado
   em `DOCS/` ao fechar, não "continuar de onde parei" na mesma sessão.
2. **Saída de ferramenta não entra no contexto sem recorte.** Acima de ~100 linhas: salvar em
   arquivo e ler o trecho. Nunca colar `git log`, `diff`, JSON ou página inteira no chat.
3. **Uma medição por pergunta.** Repetir comando para "confirmar" custa o contexto inteiro de
   novo. Medir duas vezes só quando houver suspeita concreta de que o primeiro número está errado.
4. **Brief nunca vai no prompt.** Vai em `briefs/<data>-<projeto>-<tema>.md`; o prompt é
   `leia <caminho> e execute`.
5. **Relatório ao Marlon em cinco campos** (M-026), sem recontar o que já está no arquivo.
6. **Agrupar chamadas independentes** numa rodada só — cada rodada extra é um reenvio de contexto.
7. **Proatividade não é autonomia.** "Esgotar as opções" multiplica chamadas; a regra do Marlon
   de planejar antes e esperar o "pode" corta isso na origem.
8. **Consumo do OpenCode Go:** quem mede é script/MegaMan, não o Gerente (`Dos GERENTES.md`,
   seção 7). Sinal de teto ou previsão de estouro → o Gerente para de despachar e escala.
<<<REGRAS-FIM>>>

### 6. `DOCS/08-GERENTE/PAINEL-DE-GESTORES.md`

Substituir o topo (do título até `## Quem existe hoje` exclusive) por:

```
# Painel de gestores — snapshot histórico de medição

> **Nota (19/12/2026):** snapshot de 25–29/11, anterior à reescrita `Dos GERENTES.md`
> (seções 0–14). Pela regra vigente o Gerente é roteador, cobrador e escalador:
> **não mede, não absolve e não mantém mapa geral**. O mapa geral é gerado por
> script/fiscal a partir dos registros; a conformidade é do fiscal. Este arquivo
> fica como registro histórico, não como dever do Gerente.
> Última medição: **25/11/2026, 23:50**. Toda linha tem o comando que a produziu;
> número sem comando não entra.

## Quem existe hoje
```
E, no bloco final `## Registro do próprio Gerente — onde parei`, substituir:
```
- Regra em vigor: **Gerente não escreve código de projeto de próprio punho** (item 3 do
  `Dos GERENTES.md`). Script que precisar existir vira brief para o OpenCode.
```
por:
```
- Regra em vigor: **Gerente não escreve código de projeto de próprio punho** (seção 2 do
  `Dos GERENTES.md`). Script que precisar existir vira brief para o OpenCode.
```

### 7. `DOCS/08-GERENTE/PARA-GESTORES.md`

Substituir os primeiros parágrafos (linhas 1–4):
```
# Para os gestores — caixa de entrada do GERENTE

Canal criado com base em `Definições Oficiais Manuais/Dos GERENTES.md`, itens 4 e 5
(GERENTE ↔ gestor: comunicação direta permitida, nos dois sentidos).
```
por:
```
# Para os gestores — caixa de entrada do GERENTE

Canal criado com base em `Definições Oficiais Manuais/Dos GERENTES.md` (comunicação
Gerente ↔ Gestor: seções 4 e 10; ver também a seção 1, canal real `DEV ↔ MegaMan ↔
Gerente → Gestores → OpenCode`). As mensagens abaixo são registro histórico; a regra
vigente é o `Dos GERENTES.md` (reescrita Industries Flow, 19/12).
```
E substituir a menção `(item 14 do `Dos GERENTES.md`)` por `(hoje: `Dos GERENTES.md`, seções 5 e 10)`.

### 8. `DOCS/08-GERENTE/REGRAS-DE-ESCRITA-AGENTS-E-SOUL.md`

- Substituir:
```
**Origem da autoridade:** `Definições Oficiais Manuais/Dos GERENTES.md`, itens **23, 24 e 25**;
`DOCS/08-GERENTE/LISTA-DE-PEDIDOS.md`, item **24** (aprovação prévia do Marlon).
```
por:
```
**Origem da autoridade:** `Definições Oficiais Manuais/Dos GERENTES.md`, seção **11** (SOUL.md);
`DOCS/08-GERENTE/LISTA-DE-PEDIDOS.md`, item **24** (aprovação prévia do Marlon).
```
- Substituir:
```
- **Estado de tarefa** (isso é `04-TAREFAS.md`), nome e dono de gestor individual (isso é
  `07-GESTORES.md` e `PAINEL-DE-GESTORES.md`), histórico de sessão.
```
por:
```
- **Estado de tarefa** (isso é `04-TAREFAS.md`), nome e dono de gestor individual (isso é
  `07-GESTORES.md`; o mapa geral é gerado por script/fiscal), histórico de sessão.
```
- Substituir:
```
| **GERENTE** | **Sim** — item 23: "SOMENTE os GERENTES tem AUTORIDADE para editar o SOUL.MD dos GESTORES" |
| Gestor, no próprio SOUL | **Não sem autorização** de um GERENTE ou do DEV (item 24) |
```
por:
```
| **GERENTE** | **Sim** — `Dos GERENTES.md`, seção 11: "SOMENTE os GERENTES tem AUTORIDADE para editar o SOUL.MD dos GESTORES" |
| Gestor, no próprio SOUL | **Não sem autorização** de um GERENTE ou do DEV (seção 11) |
```
- Substituir:
```
**Só o DEV altera** (item 25): *"GERENTES NÃO estão autorizados à alterar o próprio SOUL.MD SEM
autorização do DEV"*.
```
por:
```
**Só o DEV altera** (`Dos GERENTES.md`, seção 11): *"GERENTES NÃO estão autorizados à alterar o próprio SOUL.MD SEM
autorização do DEV"*.
```

### 9. `DOCS/08-GERENTE/PRINCIPIO-SUBAGENTE.md`

- Inserir, abaixo do bloco de citação (depois de `> resultado. Sessão é mandato ...` e antes de `## A regra`), nada de novo; apenas substituir o parágrafo:
```
**Gerente.** Delega a subagente: auditoria de páginas, revisão de texto, leitura de
documentação de terceiros, levantamento comparativo — trabalho de uma vez, que volta
como documento. Abre sessão de gestor: todo trabalho que pertence a um projeto e
precisa continuar amanhã. Nunca escreve código de projeto, nem dentro de subagente.
```
por:
```
**Gerente.** Delega ao Gestor do projeto tudo o que se puder delegar; sem Gestor, briefa o
OpenCode. Subagente só para leitura ou entrega única pontual — nunca para auditoria, medição de
conformidade ou análise permanente (medição/conformidade é do fiscal, script fora da hierarquia).
Nunca escreve código de projeto, nem dentro de subagente.
```

### 10. `DOCS/08-GERENTE/API-USAGE-OPENCODE-GO.md`

Inserir, depois do título:
```
> **Nota (19/12/2026):** referência técnica da API medida em 25/11. Pela regra vigente
> (`Dos GERENTES.md`, seção 7), quem mede o consumo do OpenCode Go é **script/MegaMan** —
> não o Gerente. Ao sinal de teto ou previsão de estouro, o Gerente para de despachar e
> escala ao DEV via MegaMan.
```

### 11. `DOCS/08-GERENTE/LISTA-DE-PEDIDOS.md`

Inserir, depois do título:
```
> **Nota (19/12/2026):** documento de 29/11 (histórico). A regra vigente está em
> `Definições Oficiais Manuais/Dos GERENTES.md` (reescrita Industries Flow) e `REGRAS.md`;
> pela regra vigente o Gerente não mede, não absolve, não mantém mapa geral e não mede o
> consumo do OpenCode Go (script/MegaMan).
```
Substituir:
```
Automação: o coletor em background (item 21) precisa gravar **as três janelas + o
`resetsAt`** de tempos em tempos — é o único jeito de ter série. Daí saem média por dia
e projeção de esgotamento. **Não escrevo isso de próprio punho** (item 3 do
`Dos GERENTES.md`, e ele reforçou em 24/11): vira brief para o OpenCode.
```
por:
```
Automação: o coletor em background (item 21) precisa gravar **as três janelas + o
`resetsAt`** de tempos em tempos — é o único jeito de ter série. Daí saem média por dia
e projeção de esgotamento. **Não escrevo isso de próprio punho** (seção 2 do
`Dos GERENTES.md`, e ele reforçou em 24/11): vira brief para o OpenCode. Pela regra de
19/12, a medição do consumo Go é de script/MegaMan (seção 7), não do Gerente.
```

### 12. `DOCS/08-GERENTE/PARA-O-MARLON.md`

- Substituir `> Atualizado em **2026-11-29, 18:24**. Ordem: o que trava mais primeiro.` por
```
> Atualizado em **2026-12-19**. Ordem: o que trava mais primeiro.
```
- Remover da tabela `## Aberto` a linha que começa com `| 7 | **Committar \`Definições Oficiais Manuais/Dos GERENTES.md\`**` (a linha inteira).
- Renumerar as duas linhas seguintes da mesma tabela: `| 8 | ✅ **P-08:**` → `| 7 | ✅ **P-08:**` e `| 10 | **P-08:** adicionar` → `| 8 | **P-08:** adicionar`.
- Acrescentar no fim da seção `## Resolvido por você (registro)`:
```
- **`Dos GERENTES.md` commitado** — cópia do DEV em `df1152d` e reescrita Industries Flow
  (estrutura 0–14) em `0b2a58c` (19/12); nada pendente aqui.
```

### 13. `DOCS/08-GERENTE/PENDENTES.md`

Inserir, depois do título:
```
> **Nota (19/12/2026):** documento de 25–26/11 (histórico). O bloco `DIGEST` abaixo continua
> sendo a fonte do digest das 06h30; o restante registra o estado daquela data. Pela regra
> vigente (`Dos GERENTES.md`), o Gerente não mede nem publica — o deploy é do Gestor do
> projeto, com aprovação do DEV.
```
Substituir:
```
- **Edições dele uncommitted**: `Dos GERENTES.md`, `Principais Regras`, `Específicos/`.
```
por:
```
- **Edições dele**: `Dos GERENTES.md` commitado em `df1152d` e `0b2a58c` (19/12, reescrita Industries Flow).
```
Substituir:
```
- **P-03**: M-025 despachada; o deploy das de tema (1.3.13) é meu ato, depois de medir o dry-run.
```
por:
```
- **P-03**: M-025 despachada; o deploy das de tema (1.3.13) é ato do Gestor do projeto, com
  aprovação do DEV (`Q-044`) — o Gerente não mede nem publica.
```

### 14. `DOCS/08-GERENTE/SESSAO-2026-11-26.md`

Inserir, depois do título:
```
> **Nota (19/12/2026):** documento histórico. A regra vigente do Gerente está em
> `Definições Oficiais Manuais/Dos GERENTES.md` (reescrita Industries Flow): o Gerente é
> roteador, cobrador e escalador; não mede nem absolve.
```

### 15. `DOCS/08-GERENTE/RELATO-EMPRESA-AUTONOMA-2026-12-18.md`

Inserir, depois do título:
```
> **Nota (19/12/2026):** relato histórico da revisão de 18/12. A reescrita `Dos GERENTES.md`
> (seções 0–14, aprovada em 19/12) resolve a contradição apontada no item 8 da seção 2: o
> Gerente não mede nem absolve; medição e conformidade são do fiscal. As propostas da seção 4
> permanecem propostas, não regra.
```

### 16. `DOCS/08-GERENTE/PLANO-SESSOES-VISIVEIS-2026-11-26.md`

Inserir, depois do título:
```
> **Nota (19/12/2026):** plano histórico (26/11), não aprovado. A reescrita `Dos GERENTES.md`
> (19/12) define o Gerente como roteador, cobrador e escalador: não mede, não absolve e não
> mantém mapa geral. O item 3 da Fase 3 ("o que continua passando por mim") está superado.
```

### 17. `DOCS/08-GERENTE/AUDITORIA-2026-11-23.md`

Inserir, depois do título:
```
> **Nota (19/12/2026):** auditoria histórica de 23/11. A regra vigente é o `Dos GERENTES.md`
> (reescrita Industries Flow, seções 0–14): o Gerente não mede nem absolve; medição e
> conformidade são do fiscal determinístico. O documento fica como registro do que foi
> medido naquela data.
```

### 18. `DOCS/08-GERENTE/MEDICOES-2026-11-23.md`

Inserir, depois do título:
```
> **Nota (19/12/2026):** medição histórica de 23/11. Pela regra vigente (`Dos GERENTES.md`,
> seções 0–1 e 6), o Gerente não mede nem mantém mapa geral; o mapa é gerado por script/fiscal
> a partir dos registros. O documento fica como registro histórico.
```

### 19. `Definições Oficiais Manuais/Instrução Básicas de Novo Projeto para os Agentes Executores.md`

Substituir o item 9:
```
9. Faça de forma autônoma o máximo que puder sem ação humana, porque vou sair pra trabalhar, e quanto mais puder adiantar enquanto eu estiver fora, melhor. Registre isso no AGENTS.md também
```
por:
```
9. Trabalhe de forma autônoma o máximo que puder **somente quando o DEV pedir** (`Dos GERENTES.md`, seção 5); fora disso, cumpra o escopo do brief. Planeje antes de executar e apresente o plano ao DEV; plano/ordem aprovados entram na fila e executam sem nova aprovação (`Dos GERENTES.md`, seção 8). Registre isso no AGENTS.md também
```
e o item 10:
```
10. DÚVIDAS ou AMBIGUIDADES, PARE e ME PERGUNTE! 
	1. Registre isso (para parar e me perguntar em dúvidas e ambiguidades) também no AGENTS.md, é importante.
```
por:
```
10. DÚVIDAS ou AMBIGUIDADES: pergunte ao DEV respeitando as janelas e o default reversível registrado (`Dos GERENTES.md`, seções 5 e 10); segurança, perda de dado, ação irreversível ou mudança visível ao cliente param na hora.
	1. Registre isso (para parar e me perguntar em dúvidas e ambiguidades) também no AGENTS.md, é importante.
```

### 20. `IDEA.md`

Inserir, no topo (antes da linha 1):
```
> **Nota (19/12/2026):** visão original (histórico). A regra vigente do papel está em
> `Definições Oficiais Manuais/Dos GERENTES.md`: o Gerente não gerencia múltiplos Gestores
> nem mantém mapa geral (ideia abandonada); é roteador, cobrador e escalador — não mede nem
> absolve.

```

### 21. `DOCS/06-PERGUNTAS.md` — acrescentar ao fim do arquivo

```
---

## Q-050 · 2-Gestor · Ordem de auditoria (19/12) sem `order_id`; despachante/fiscal não existem no repo

**Contexto (19/12):** a ordem do DEV via MegaMan para certificar/atualizar as DOCs do 2-Gestor
não trouxe `order_id`. Pela regra nova (`Dos GERENTES.md`, seções 4 e 6), a fila passa pelo
despachante e a ordem só fecha com commit + trailer `Ordem: <order_id>` + relato. No repo
`2-Gestor` não há script de despachante, de fiscal nem JSONL de ordens.

**Opções:**
(a) o DEV/MegaMan devolve o `order_id` desta ordem e o trailer é aplicado no commit de fechamento;
(b) enquanto o despachante/fiscal não existir, ordens diretas via MegaMan seguem sem `order_id`
    e o relato diz isso;
(c) implementar despachante/fiscal primeiro (brief separado) e parar o despacho até existirem.

**Default:** (b) — não inventar `order_id`; a auditoria anda e o trailer fica pendente.

---

## Q-051 · 2-Gestor · Quem mantém os registros de onde o mapa geral é gerado?

**Contexto:** `Dos GERENTES.md` (seção 1) diz que o Gerente não mantém mapa geral; ele é gerado
por script/fiscal a partir dos registros. Hoje `DOCS/07-GESTORES.md` (quem é dono de quê) e
`PAINEL-DE-GESTORES.md` (snapshot de 25/11) estão no workspace, e não há script de mapa.

**Opções:**
(a) `07-GESTORES.md` continua sendo registro de roteamento (dono por projeto), mantido pelo
    Gerente; o mapa de progresso sai de script/fiscal;
(b) script/fiscal gera os dois; o Gerente só lê;
(c) os registros são os cadernos/DOCS dos projetos; nenhum mapa no 2-Gestor.

**Default:** (a) — é o que mantém o Gerente roteando sem mapa geral de progresso.

---

## Q-052 · 2-Gestor · `Instrução Básicas de Novo Projeto para os Agentes Executores` (item 9) vs `Dos GERENTES` §5

**Contexto:** o manual irmão mandava o executor "faça de forma autônoma o máximo que puder sem
ação humana"; `Dos GERENTES.md` §5 restringe máximo progresso a "somente quando o DEV pedir", e
`REGRAS.md` §0.2 estende o escopo estrito a Gerente e Gestor. A auditoria ajustou o item 9 a
apontar para `Dos GERENTES` §5 e §8.

**Opções:** (a) manter o ajuste feito (o item aponta para `Dos GERENTES` §5/§8); (b) reverter o
manual ao texto original e valer só o `Dos GERENTES`; (c) reescrever o manual inteiro.

**Default:** (a).
```

---

## Commit e aceite

1. Conferir `git status --short` antes: deve listar só os arquivos-alvo modificados (mais os
   untracked `briefs/2026-12-19-*` e `cache/scratch/`, que não são seus).
2. Conferir que `Definições Oficiais Manuais/Dos GERENTES.md` não está modificado: `git diff --quiet -- "Definições Oficiais Manuais/Dos GERENTES.md"`.
3. Commitar **somente** os 20 arquivos-alvo (lista do Escopo único, exceto os que não mudaram),
   com identidade própria e trailer honesto de ordem sem `order_id`:
```
bash scripts/commit-agent.sh OPENCODE-WORKSPACE \
  -m "DOCs do Gerente: certificacao e atualizacao conforme Dos GERENTES Industries Flow (0-14)" \
  -m "Ordem: sem order_id (ordem direta DEV via MegaMan 2026-12-19; Q-050)" \
  -- <lista de caminhos alterados>
```
   Use caminhos explícitos, um por um (cite a lista inteira depois do `--`, sem glob que pegue
   arquivo fora do escopo).
4. Provar:
   - `git log -1 --format="%H %an <%ae> %s"` e `git show --stat --oneline HEAD`
   - `git show --stat --format= HEAD | wc -l` (número de arquivos deve casar com a lista)
   - `git status --short` (esperado: `?? cache/scratch/` e `?? briefs/2026-12-19-certificacao-docs-gerente.md`, que é do Gerente; `briefs/2026-12-19-dos-gerentes-industries-flow.md` já terá sido commitado pelo Gerente)
   - conferir que as strings proibidas sumiram dos arquivos alterados:
     `grep -rn "item 12\|itens 4 e 5\|itens 2 e 15\|itens 23\|item 23\|item 24\|item 25\|item 3 do \`Dos GERENTES" AGENTS.md DOCS "Definições Oficiais Manuais" --include='*.md'` (ignorados `briefs/` e históricos esperados).
5. **Não push.** Não tocar em `Definições Oficiais Manuais/Dos GERENTES.md`.

## Contrato de retorno

Responder em português, texto simples:
```
RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo
```
Incluir o hash do commit, a saída de `git show --stat --oneline HEAD`, a de `git status --short`
e o resultado da conferência de `Dos GERENTES.md` intocado.
