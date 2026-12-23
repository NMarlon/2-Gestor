# AGENTS.md — contrato do workspace `2-Gestor`

Este diretório é a **sala de gerência** do Marlon. Quem lê este arquivo é agente
(gestor ou executor). Leia antes de qualquer ação.

## Papéis

Canal normal (`Definições Oficiais Manuais/Dos GERENTES.md`, seção 1, com emenda
operacional de 2026-12-22): `DEV ↔ MegaMan → Gestor do projeto → OpenCode`. O
**MegaMan** despacha direto ao gestor do projeto; projeto sem gestor: criar gestor
ou mandar direto ao OpenCode via sessão do projeto. Quem cuida dos Gestores são as
**sessões do Hermes**; o gestor delega ao OpenCode (Executor) tudo que for
delegável. O **Gerente** fica **fora do caminho normal** e só entra em **exceção**
(gestor travado, quebra de regra, conflito entre projetos). O **fiscal** é script
determinístico, fora da hierarquia; mede e aponta, não absolve nem corrige Gestor.
Toda sessão lê primeiro `C:\MarlonScripts\2.1 - Industries Flow\RESUMO-1-PAGINA.md`;
as docs completas só sob demanda.

**Quem define o papel é o Marlon, por sessão.** O perfil do Hermes (o nome da
instalação) **não** define se a sessão é Gerente ou Gestor. No início da sessão,
o Marlon diz qual papel aquele agente exerce — como fez nesta sessão. Se a sessão
não declarar o papel, **pergunte antes de agir**; não deduza pelo nome do perfil,
pelo diretório nem pelo que está escrito abaixo.

- **Gerente:** só em **exceção** (gestor travado, quebra de regra, conflito entre
  projetos): **cobra e corrige o Gestor** quando ele faz algo de errado (inclusive
  violação leve apontada pelo fiscal) e **escala ao DEV via MegaMan**.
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

**Se você é GERENTE**
1. `Definições Oficiais Manuais/Dos GERENTES.md` — regra fundamental; referência máxima (não se reescreve).
2. `DOCS/08-GERENTE/REGRAS.md` — operação da função. **A seção 12 é obrigatória:**
   escopo da memória (ponteiro, nunca conteúdo de projeto), procedimento de migração (escrever no
   disco **antes** de remover) e revisão de lote.
3. `DOCS/08-GERENTE/PARA-GESTORES.md` — canal direto com os Gestores.
4. `DOCS/04-TAREFAS.md` e `DOCS/06-PERGUNTAS.md` — o que está aberto.
5. `DOCS/08-GERENTE/LISTA-DE-PEDIDOS.md` e `PARA-O-MARLON.md` — pendências do DEV (histórico).
O mapa geral é gerado por script/fiscal a partir dos registros; não é dever do Gerente mantê-lo.

**Se você é GESTOR de projeto**
1. `Definições Oficiais Manuais/Dos GERENTES.md` — **o pulo deste arquivo é o erro
   clássico do gestor.**
2. `DOCS/08-GERENTE/PARA-GESTORES.md` — mensagem não lida é trabalho errado.
3. `DOCS/07-GESTORES.md` — seu dono, numeração `T-PXX-NNN`, regras anti-colisão.
4. O caderno `GESTOR.md` do seu projeto (no `DOCS/` do repo do projeto, regra de 14/12;
   ou em `DOCS/P-XX-<projeto>/` deste workspace, quando for o caso) — **só o do seu
   projeto.** Caderno alheio não se abre.
5. `DOCS/04-TAREFAS.md` — filtrando o seu prefixo.
6. Por especialidade: projeto de **dev** soma `DOCS/02-PROJETOS.md`; projeto de
   **análise/dados** soma o último relatório medido do próprio projeto.

**Se você é EXECUTOR (OpenCode)**
1. O **brief** recebido — é o contrato; nada fora dele.
2. O `AGENTS.md` do repo do projeto, se existir — convenções daquele código.
3. `Definições Oficiais Manuais/` só quando o brief mandar.

**Honestidade de leitura:** se um arquivo da sua lista não existir, **diga** — não
improvise o papel. Se o que você leu contradiz o brief, vale a regra permanente: pare
e reporte.

**Commit é obrigatório, e é o seguro do Marlon.** Cada entrega — de Gerente, Gestor
ou Executor, no repo que for — termina em commit, sem exceção. O commit é o ponto de
retorno: sem ele, erro não se desfaz. Não é adorno de fim de dia. A cadeia da ordem é
`order_id` → execução → commit com trailer `Ordem: <order_id>` → relato; sem ela a
ordem não fecha (`Dos GERENTES.md`, seções 4 e 6). E o Gerente **mantém o próprio
GitHub atualizado** (seção 6 do `Dos GERENTES.md`): commit local todo dia, `push` para
`origin/master` deste repo quando o diff estiver conferido.

- Assinatura própria por agente, nunca a identidade do Marlon:
  `scripts/commit-agent.sh GERENTE -m "..." -- DOCS/02-PROJETOS.md`
  (ou `git -c user.name="GERENTE-P03" -c user.email="p03@2gestor.local" commit`).
- `git add` por caminho explícito. `git add -A`, `git add .` e `commit -a` são
  proibidos: varrem arquivo de outro agente e de outro projeto.
- Proibido: `--amend` em commit alheio, `rebase` de histórico já comitado,
  `push --force`. Commit feito é história; não se reescreve.
- `push`: só deste repo, e só depois de colar `git diff origin/master..master --stat`
  no relatório. Em repo de projeto, com remoto, a IA responsável faz `push` do próprio
  commit assim que fica pronto; push que falha é relatado na hora; `push --force` proibido.

**Sessão e compactação.** Uma tarefa, uma sessão. Ao fechar a tarefa, grave o
estado em `DOCS/` e comece sessão nova — compactação é exceção, não rotina.
Ordem de leitura para gastar menos contexto: `DOCS/00-INDICE.md` → a seção da
tarefa → o arquivo citado. **Gestor, ao abrir sessão, lê também
`DOCS/08-GERENTE/PARA-GESTORES.md`**: é o canal direto do Gerente, e mensagem não
lida é trabalho feito na direção errada. Não releia o que já está resumido em
documento.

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
| `DOCS/08-GERENTE/PAINEL-DE-GESTORES.md` | snapshot histórico (25/11); o mapa geral é gerado por script/fiscal, não mantido pelo Gerente |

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
8. **Escrita de código é do OpenCode, sempre.** Nenhum agente Hermes — Gerente ou
   Gestor — escreve código em lugar nenhum: nem no repo do projeto, nem em `scripts/`
   do workspace, nem ferramenta de medição ou script de diagnóstico. Precisa de
   script? Brief ao OpenCode. O gate `scripts/guard-code.sh` bloqueia `write_file` e
   `patch` em arquivo de código fora de `DOCS/`, `briefs/` e `cache/`.
9. **Plano antes; fila aprovada.** Todo trabalho planeja antes. Plano/ordem aprovados
   pelo DEV entram na fila com `order_id` (despachante) e executam sem nova
   aprovação, dentro das janelas e tetos. Ideia nova, publicação, gasto, exclusão e
   mudança de regra nunca entram na fila — sobem ao DEV.
10. **Fiscal e consumo Go.** O fiscal (script determinístico, fora da hierarquia)
   mede conformidade e pausa a fila do projeto em violação grave; o Gerente não
   edita o JSONL. Consumo do OpenCode Go é medido por script/MegaMan: ao sinal de
   teto ou previsão de estouro, o Gerente para de despachar e escala ao DEV via
   MegaMan.
11. **Brief antes do primeiro commit (F3/F7).** O Gestor escreve o brief em
   `briefs/AAAA-MM-DD-*.md` e registra o evento `brief` no despachante
   (`python scripts/despachante.py brief --order <order_id> --arquivo <caminho> --ator gestor`,
   rodado em `2.3 - Fiscal`) **antes de qualquer commit** da ordem em qualquer repo do despacho —
   inclusive o próprio brief, o plano/resultado no caderno e qualquer ficha. O Gerente só commita
   as próprias fichas depois do evento `brief` registrado. Brief registrado depois do primeiro
   commit é F3 leve; alterar o brief depois do registro é F7. A correção de quem faltou é
   enfileirada (sem pausa; reincidência escala).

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

O brief sempre traz: **escopo único**, "CONTEXTO JÁ VERIFICADO (não re-investigue)",
o que é proibido tocar, critério de aceite verificável e contrato de retorno.

Brief de ordem aprovada traz o `order_id` do despachante; o commit da entrega leva o
trailer `Ordem: <order_id>`. Ordem fora do despachante não se despacha.
