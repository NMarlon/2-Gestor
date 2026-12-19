# Lista de pedidos e perguntas do Marlon

> **Nota (19/12/2026):** documento de 29/11 (histórico). A regra vigente está em
> `Definições Oficiais Manuais/Dos GERENTES.md` (reescrita Industries Flow) e `REGRAS.md`;
> pela regra vigente o Gerente não mede, não absolve, não mantém mapa geral e não mede o
> consumo do OpenCode Go (script/MegaMan).

> Arquivo de continuidade do GERENTE. Se eu sumir, quem chegar lê **este** arquivo,
> depois `PAINEL-DE-GESTORES.md`, depois `DOCS/04-TAREFAS.md`. Cada linha tem estado,
> evidência e próximo passo — não é ata de conversa, é fila de trabalho.
> Atualizado: **29/11/2026, 15:50** (America/Sao_Paulo).

## Decisões dele em 24/11 (turno das 21 respostas)

1. **Publicar as 4 páginas de serviço: APROVADO.** "Pode publicar… quero ver como
   ficaram. E me diga exatamente o que mudou."
2. **Dropdown: 4 itens.** "Qualquer coisa eu mudo depois."
3. **Cor do botão "Aceito": decisão minha.** "Pode deixar o que achar melhor."
4. **Revisão editorial (`Q-033`): eu reviso** e apresento **antes/depois**.
5. **`Q-030`: sem cron job.** Ele não quer consumo de IA nisso — quer um **script
   read-only** e análise **esporádica** (não diária), quando ele perguntar.
6. **P-04 (Portfólio): não mexer.** Ele decidiu ontem; **não será WordPress**; stack
   ainda indefinida. Congelado até ele dar os detalhes.
7. **P-02 (Reconhecedor): não mexer.** Ele está fazendo o destrinchamento manual das
   imagens e chama quando precisar.
8. **Prioridade de tokens, dita por ele:** Jéssica Haguiwara é urgente **porque já
   está paga**. Erdos 711 só consome o que sobrar do mês, antes da renovação.
   "Não quero ultrafocus em tokens" — qualidade e segurança primeiro.
9. **Máximo para o OpenCode.** "Quero que você passe o máximo possível para o OpenCode
   executar. Não você." — inclusive scripts.
10. **`AGENTS.md` é mapa para todo tipo de IA** — gestor, gerente e executor, cada um
    com sua especialidade. Regra pedida: "se você for GERENTE, leia tais arquivos".
    **Autorizada.**
11. **Janela do Credential Helper: pode ser GCM.** Ele autorizou abrir quando eu
    precisar e ele clica.
12. **Backup `.bundle`: quer, mas quis entender.** Explicado; feito.
13. **Novo projeto (painel/monitor): aprovado** — pasta em `C:\MarlonScripts`, GitHub
    próprio, gestor novo, docs pelo padrão de "Novo Projeto".
14. **Cliente Jéssica:** ele já cobrou; aguardando o cliente mandar os dados. Esperar.

## Pendências vivas

| # | O que o Marlon pediu/perguntou | Estado | Evidência / onde está | Próximo passo |
|---|---|---|---|---|
| 1 | **"O menu vai ter um drop com 3–4 opções"** | 🟢 **4 itens, aprovado 24/11**; ainda não está no ar | menu plano de 3 links, 0 submenu, 4 páginas em 404 (medido no HTML servido) | entra no 2º run do `T-P03-022` |
| 2 | **3 ou 4 itens no dropdown?** | ✅ **4** | decisão dele, 24/11 | — |
| 3 | **Revisão editorial das 4 páginas** | 🟢 minha, decidido | `Q-033`; ele quer **antes e depois** do que eu mudar | revisar depois de publicar |
| 4 | **Publicar as 4 páginas de serviço** | 🟢 **aprovado 24/11 10:10**, run 1 em andamento | `T-P03-022`; run 1 para no `--dry-run` | conferir dry-run → liberar run 2 |
| 5 | **Cor do botão "Aceito" dos cookies** | 🟢 decisão minha | `Q-032`, brief `T-P03-023`; azul `rgb(59,41,255)` fora da paleta | vou de tinta escura: 13,72:1 (vs 7,13:1 do azul) |
| 6 | **Como está a comunicação com os gestores** | ✅ respondido | `PARA-GESTORES.md`, `PAINEL-DE-GESTORES.md` | — |
| 7 | **Quantos gestores existem / um por projeto** | ✅ confirmado | regra dele em 20/11 (`155552d`) | — |
| 8 | **Gasto e orçamento do OpenCode Go** | ✅ resolvido; **histórico pesquisado** | ver seção "Quota" | — |
| 9 | **Lista de pedidos para não esquecer** | ✅ este arquivo | — | atualizar a cada sessão |
| 10 | **Compactação: parâmetro melhor** | 🟡 parcial | `Q-029`, `COMPACTACAO.md` | falta decidir o teto |
| 11 | **Relatório de consumo** | ✅ **sem cron**; script sob demanda | `Q-030`; análise esporádica, não diária | brief do script |
| 12 | **Push do workspace para o GitHub** | ✅ **ele fez o push em 24/11** (`origin/master` = `c4b3950`, ahead 0) | `Q-034`; eu continuo sem credencial própria | discutir política (prós/contras entregues) |
| 13 | **Docs com a nova hierarquia** | ✅ feito 24/11 | `AGENTS.md`, `07-GESTORES.md`, `PAINEL` | — |
| 14 | **Mensagem cortada: "E o próximo I…"** | ⚪ sem continuação | veio truncada | perguntar; não adivinhar |
| 15 | **P-04 (Portfólio)** | ⛔ **congelado por ele** 24/11 | não será WordPress; stack indefinida | esperar os detalhes |
| 16 | **P-02 (Reconhecedor)** | ⛔ **congelado por ele** 24/11 | ele faz o destrinchamento manual | ele chama |
| 17 | **`AGENTS.md`: 107 linhas — vira ponteiro?** | 🟡 ele pediu o conteúdo do item; não decidiu enxugar | 107 linhas / 6.063 bytes / ~1.550 tokens; "Papéis" = 50 %; **não há nome de gestor lá** | levar como pergunta na próxima, com o texto na mão |
| 18 | **Janela "Credential Help Selector"** | ✅ resolvido: é o GCM, ele autorizou | `credential.helper=helper-selector` no system; nada gravado | abrir quando eu precisar de push |
| 19 | **Novo projeto: painel de estatísticas ao vivo** | 🟢 **aprovado 24/11** | pasta em `C:\MarlonScripts`, GitHub próprio, gestor novo, scripts de fundo + navegador local | docs pelo padrão + brief do app |
| 20 | **Backup `.bundle` do workspace** | ✅ feito 24/11 | `backups/2-Gestor-20261124.bundle`, 8,1 MB, `git bundle verify` = "complete history", HEAD `c4b3950` | repetir a cada entrega grande |
| 21 | **Coleta de cota em background, com histórico** | 🟢 aprovado | ele quer série para média, não retrato | brief do coletor |
| 22 | **"Histórico no site" do consumo** | ✅ pesquisado 24/11 | **não existe API de série temporal** (feature request aberto no repo do OpenCode) | série só sai de coleta própria |
| 23 | **Dados da cliente Jéssica** | ⏳ ele já cobrou o cliente | "só estou aguardando o retorno" | esperar; não inventar |
| 24 | **Ele atualizou `Dos GERENTES.md`** | ✅ **feito 26/11** | itens 23-25 lidos (numeração à época); regra de escrita documentada em `REGRAS-DE-ESCRITA-AGENTS-E-SOUL.md` | edição de `AGENTS.md` só com o "pode" por escrito, sobre o texto exato |
| 25 | **PAT para os agentes darem `push`** | 🟡 **falta só a chave dele** | `git push` testado 25/11: *"could not read Username"* — não há credencial. Escrevi `scripts/push.sh` + `scripts/git-askpass.sh`: leem `GITHUB_PAT` do `.env`, nunca imprimem o token, e falham com instrução clara quando falta | **ele cria** o token fine-grained (Contents: read/write em `NMarlon/2-Gestor`) e cola `GITHUB_PAT=...` no `.env` do 2-Gestor; depois é só `bash scripts/push.sh` |
| 26 | **Projeto do planejamento missionário (P-06)** | 🟢 criado 25/11 | pasta `81 - Alerta Planejamento Missionario CTM`, docs `00-INDICE/01-ESCOPO/02-ARQUITETURA/03-TAREFAS`, git local, brief `2026-11-25-p06-t001` | **bloqueio externo:** dono do PDF desativou download (`Q-040`); motor em construção com PDFs de teste |
| 27 | **Página 404 personalizada** | 🟢 autorizada por ele 25/11 | `M-016-A`; hoje a URL errada cai no 404 genérico (148 KB, medido) | gestor do P-03 executa, com deploy medido antes/depois |
| 28 | **Texto do WhatsApp por página (Q-038)** | ✅ decidido: um adaptado para cada | `M-016-B`, 4 textos literais na tabela | gestor do P-03 aplica e confere no HTML servido |
| 29 | **Projeto "Agendador por IA" (P-08): MCP do Microsoft To Do** | 🟡 **plano registrado 29/11, aguardando "pode"** | `08-GERENTE/PLANO-AGENDADOR-IA-2026-11-29.md`; Q-045/Q-046 | aprovar F1 (pesquisa do OpenCode); esta sessão faz o papel de gestor do P-08, sem perfil novo |

## Regras que ele deu e valem sempre

- **Commit constante**, sempre, em todo repo. Nunca reescrever commit antigo — o
  commit é o ponto de retorno.
- **Não apagar os depoimentos fictícios**: são exemplo pedido pelo cliente, e estão
  marcados como `EXEMPLO`. Nunca apresentar como prova real.
- **Tokens**: agentes podem **ver** o consumo, nunca ganhar acesso a mais token nem
  criar credencial. Tudo read-only.
- **`AGENTS.md` é editável** — ele liberou; mas pediu **aprovação antes** de editar e
  deixar para o fim da fila.
- **Gerente não escreve código de projeto de próprio punho**; briefa o OpenCode.
  Vale para script também: script vira brief.
- **Nunca inventar dado de cliente**: CAU, área, prazo, preço, obra, depoimento.
- **Quando ele pede opinião, é opinião**: "não execute nada ainda sobre isso" é ordem.
  Reflexão primeiro, execução só com "pode".
- **Não é ultrafocus em tokens.** Economizar é meio, não fim: qualidade e segurança
  vêm antes. Prioridade dele: Jéssica (paga) → demais → Erdos 711 só com a sobra.

## Quota do OpenCode Go — como se mede (24/11)

Não existe painel local: o `opencode` CLI não está no PATH desta máquina e o
`opencode.db` não guarda percentual de cota. O que existe é o endpoint que o
console usa, e ele responde com a chave que já está no `.env`:

```bash
curl -s -H "Authorization: Bearer $OPENCODE_GO_API_KEY" \
     -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131.0" \
     https://opencode.ai/zen/go/v1/usage
```

Resposta medida hoje, 24/11, 09:00 local:

| Janela | Uso | Reseta |
|---|---|---|
| Rolante (5 h) | **1 %** | 24/11 13:12 (local) |
| Semanal | **11 %** | 29/11 21:00 (local) |
| Mensal | **32 %** | 12/12 21:45 (local) |

**O que a pesquisa de 24/11 acrescentou (item 19 do pedido dele):**

- **Não existe API de histórico.** "Expose OpenCode Go usage history through the API
  key" é *feature request* ainda aberto no repo do OpenCode. O endpoint devolve **o
  percentual de agora** (arredondado para baixo), não série temporal. O "histórico no
  site" que ele lembra é a página Console → Go, com os mesmos três números.
- **A única série temporal real está na máquina**: o `opencode.db` guarda custo e
  requisições **por dia**, por dispositivo. É dele que saem histórico e média.
- **Rota mais rica, não testada:** a Console API tem permissão `Usage: Read` e
  medidores em **micro-centavos** (`usedMicroCents`/`limitMicroCents`) — **dólar**,
  não porcentagem. Exigiria criar chave de API, e ele disse que agentes **não** criam
  credencial. Fica como pergunta, não como ação.
- Existe também `GET /api/experimental/usage/limits` no servidor local do OpenCode
  (experimental, mesmas três janelas).
- **Plano:** a doc lista Go (US$ 10/mês) e Go Plus (US$ 40/mês); cada modelo tem teto
  mensal próprio em dólares (DeepSeek V4.1 Flash: US$ 100 no Go). **Não sei qual é o
  plano dele** — o endpoint não diz. A cota é um balde único ponderado, por isso o
  percentual sobe devagar num modelo barato.

Ressalvas do endpoint: **não é documentado** e pode sumir sem aviso (é o mesmo que o
console usa); `User-Agent` de `curl`/`urllib` padrão leva 403; o campo `cost` das
respostas do Go é sempre `"0"`, então não serve para contabilidade. A visão por
projeto continua sendo `python scripts/consumo.py --dias 30`, que lê os bancos locais.

Automação: o coletor em background (item 21) precisa gravar **as três janelas + o
`resetsAt`** de tempos em tempos — é o único jeito de ter série. Daí saem média por dia
e projeção de esgotamento. **Não escrevo isso de próprio punho** (seção 2 do
`Dos GERENTES.md`, e ele reforçou em 24/11): vira brief para o OpenCode. Pela regra de
19/12, a medição do consumo Go é de script/MegaMan (seção 7), não do Gerente.

## Auditoria item a item — a lista que o Marlon colou (24/11, 23:53)

Contagem: **12 feitos · 3 parciais · 3 não começaram · 4 respeitados (congelados) ·
3 esperando decisão dele.** Conferida contra o disco e o site em 24/11, 21h.

| # | Pedido | Estado | Prova / onde |
|---|---|---|---|
| 1 | Regra "se você é GERENTE, leia tais arquivos" | ✅ | `AGENTS.md` §Mapa por papel (`e168b31`) |
| 2 | `agentes.md` como mapa por papel e especialidade | ✅ | mesma seção, listas nominais GERENTE/GESTOR/EXECUTOR |
| 3 | Sem ultrafocus em tokens | ✅ em vigor | decidido por prioridade, não por economia |
| 4 | Ordem: Jéssica urgente → Marcelo depois → Erdős só com sobra | ✅ em vigor | P-03 entregue; P-02/P-04 congelados; Erdős não tocado |
| 5 | Help selector: Git Credential Manager | ✅ | resolvido; janela fechou |
| 6 | Publicar as 4 páginas + dizer o que mudou | 🟡 parcial | números medidos e entregues; **revisão editorial não** (`Q-033`) |
| 7 | Cor do botão a meu critério (azul serve) | ⏸ espera "pode" | `Q-032`: override escuro fora do CSS servido |
| 8 | Prós e contras do push | ✅ | entregue na sessão; política no `AGENTS.md` |
| 9 | `Q-030`: sem cron, mas script mostrando a cota | 🟡 parcial | `consumo.py` lê tokens locais; **nada mede quota** |
| 10 | `Q-033`: revisar e apresentar antes/depois | ❌ | não começou |
| 11 | P-04 não mexer (não será WordPress) | ✅ respeitado | nada tocado |
| 12 | P-02 / `Q-024` não mexer | ✅ respeitado | nada tocado |
| 13 | Explicar o item 17 (enxugar `AGENTS.md`) | ✅ | respondido; recomendo riscar o item |
| 14 | Dropdown com 4 itens | ✅ | no ar: submenu SOLUÇÕES, 4 filhos |
| 15 | Push feito por ele | ✅ registrado | hoje 6 commits locais à frente (`Q-034`) |
| 16 | Explicar o backup `.bundle` | ✅ | `backups/`, 8,1 MB, `git bundle verify` completo |
| 17 | Consertar o bloco "estado atual / onde parei" no P-03 | ✅ nesta rodada | `02-PROJETOS.md` P-03 + bloco do painel reescritos |
| 18 | Máximo para o OpenCode; script em vez de IA | ✅ em vigor | deploys e medições pelo OpenCode/gestor |
| 19 | Script de fundo medindo cota + pesquisar histórico | 🟡 parcial | pesquisa feita (sem API de série); **script não existe** |
| 20 | Dados da cliente Jéssica | ⏸ espera cliente | nada a fazer do nosso lado |
| 21 | `Dos GERENTES.md` atualizado por ele | ✅ lido | regras 17-22 em vigor; arquivo **não commitado** (edição dele) |

**Projeto novo (P-05 Painel Hermes)**

| # | Pedido | Estado | Prova / onde |
|---|---|---|---|
| 1 | App + gestor + GitHub + pasta + scripts + UI local | 🟡 parcial | perfil `painel-p05` (ex-`painel-p05`); pasta, doc e coletor **existem** (T-P05-001); agendador e UI pendentes |
| 2 | Entrar em projetos aprovados | ✅ | `PROJETOS_APROVADOS.md`, item 5 |
| 3 | Doc conforme "Instruções Básicas de Novo Projeto" | ✅ | repo `5-Painel-Hermes`: `AGENTS.md` (62 linhas, cita commit autônomo, sigilo de chave e "PARE e pergunte") + `DOCS/00-INDICE`, `01-ESCOPO`, `02-ARQUITETURA`, `03-ERROS-E-APRENDIZADOS`, `04-TAREFAS`, `05-BACKLOG` |
| 4 | Dúvidas → perguntar | ✅ | `06-PERGUNTAS.md` |

## Ordem de leitura para quem chegar depois

1. Este arquivo.
2. `DOCS/08-GERENTE/PAINEL-DE-GESTORES.md` — quem é de quê e o que foi medido.
3. `DOCS/08-GERENTE/PARA-GESTORES.md` — canal e protocolo.
4. `DOCS/04-TAREFAS.md` — tarefas por projeto, com ID.
5. `DOCS/06-PERGUNTAS.md` — o que espera resposta do Marlon, com default.
