# P-13 · 4-Estudos — caderno do gestor

**Estado:** 2026-12-12 · rodada 2 do Debate 1 entregue (commit `12a8951`), aguardando as 4 respostas da rodada 3. 11 arquivos versionados; sem push.

## Objetivo do DEV (palavras dele, 11/12)

> "Eu quero criar uma pasta com projetos meus, estudos meus, onde vão ter — eu vou
> conversando com a IA, e vamos criando coisas para essas pesquisas. Será alguns debates
> e eles vão estar salvos."

- Repo: `C:\MarlonScripts\4-Estudos` · GitHub `NMarlon/4-Estudos` · branch `main`.
- Duas pastas, e só elas por enquanto: `docs/` (uso específico da IA) e
  `Planejamento/` (o que ele escreveu à mão e coisas dele).
- Temas: inteligência, neurologia, espiritualidade, sociologia, matemática, "a realidade
  entre outras coisas assim".

## Decisões

| # | Decisão | Resposta |
|---|---|---|
| 1 | Número do projeto | **P-13** (provisório até o Gerente confirmar no registro) |
| 2 | Papel do gestor | esta sessão, nomeada pelo DEV em 11/12; sem perfil Hermes dedicado por enquanto |
| 3 | Escritor do repo | OpenCode, um por vez; brief `briefs/2026-12-11-p13-estrutura-inicial.md` |
| 4 | Nome da pasta do DEV | **`Planejamento/`** — como ele já criou no disco; não renomear, não converter para minúsculas |
| 5 | Convenção de registro | um arquivo por registro em `docs/`, `AAAA-MM-DD-<slug>.md`, cabeçalho `Data / Tipo / Temas`; índice em `docs/00-INDICE.md` |
| 6 | `AGENTS.md` no repo | sim — é o que faz a IA que abrir o repo trabalhar certo sem depender desta conversa |
| 7 | Push | **não** nesta tarefa; repo de projeto não recebe push sem pedido explícito do DEV |

## Contexto já verificado (não re-investigue)

- `git log`: commit único `1046196` "Initial commit" (`README.md`, `.gitattributes`),
  autor Marlon, 11/12 12:27.
- `IDEA.md` — untracked, escrito pelo Marlon (11/12 13:49). É a visão do projeto.
- `Planejamento/Principal.md` — untracked, criado pelo Marlon por volta de 13:55;
  começou a lista "Alguns passos" (item 1: "ligar uma coisa na outra, só um universo…";
  item 2 em branco). **Documento em escrita** — não editar.
- Não existe `docs/`, `AGENTS.md` nem `.gitignore` no repo.
- `origin` = `https://github.com/NMarlon/4-Estudos.git`; `main` em sincronia com
  `origin/main` (medido com `git branch -vv`).
- OpenCode CLI: `2.4.2-x64` em `%APPDATA%\ai.opencode.desktop\cli`.
- Sem colisão: nenhum registro de "4-Estudos" em `DOCS/`, `briefs/`, `02-PROJETOS.md`
  ou `04-TAREFAS.md` (grep em 11/12).

## Plano desta fase (T-P13-001)

Estrutura mínima; nada além dela:

1. `README.md` — mapa das duas pastas e por onde começar.
2. `AGENTS.md` — regras para a IA: `docs/` é escrita dela; `Planejamento/` é do Marlon;
   nome `AAAA-MM-DD-slug.md`; cabeçalho `Data/Tipo/Temas`; índice atualizado; relações
   entre registros citadas; honestidade de fonte; português.
3. `docs/00-INDICE.md` — índice vazio, pronto para crescer.
4. Commit único `OPENCODE-P13` levando também, **sem editá-los**, `IDEA.md` e
   `Planejamento/Principal.md`.
5. Sem push.

Fora desta fase: subpastas por tema, templates, scripts, qualquer estudo de conteúdo.

## Perguntas abertas e riscos

- **Formato do registro é hipótese.** Revisar o `AGENTS.md` depois dos 2–3 primeiros
  registros reais, não antes.
- **`Planejamento/Principal.md` muda sob nós**: o DEV está escrevendo nele. O commit
  pega o retrato do momento; edição dele posterior não é erro do executor e não se
  reverte.
- **Pasta com maiúscula** (`Planejamento/`) foge do padrão minúsculo de `docs/`. Fica
  como o DEV criou; se ele preferir minúsculo, ele decide.
- Sem perfil Hermes dedicado ao P-13; se o projeto crescer, decidir com o Gerente.

## Sessão de 11/12 — entrega medida

- Brief despachado às 14:00, com aprovação do DEV registrada no próprio brief.
- Executor: commit `3ad2e7e`, assinatura `OPENCODE-P13 <p13@2gestor.local>`
  ("5 files changed, 78 insertions"), mais o `README.md` reescrito.
- **Medido por mim no repo** (não é relatório do executor): `git ls-files` = 6 arquivos
  (`.gitattributes`, `AGENTS.md`, `IDEA.md`, `Planejamento/Principal.md`, `README.md`,
  `docs/00-INDICE.md`); `git status --short` vazio; `git rev-list --count
  origin/main..HEAD` = 1; `git remote -v` inalterado; `IDEA.md` 597 B e
  `Planejamento/Principal.md` 177 B — mesmos tamanhos de antes do commit, não editados;
  `README.md`, `AGENTS.md` e `docs/00-INDICE.md` idênticos aos blocos literais do brief.
- Log do executor: `logs/oc-p13-20261211-1400.log` — `status: OK`, 6 gates de aceite
  colados, LF puro e sem BOM nos arquivos novos.
- Não feito (fora do escopo): push, subpastas de tema, template, qualquer estudo de
  conteúdo.
- Falha nenhuma. Aviso apenas: `core.autocrlf=true` na máquina; o blob está em LF, um
  checkout futuro pode materializar CRLF. Não é defeito do repo.

## 11/12 — segunda sessão (T-P13-002): regras do DEV, listas, lições e Debate 1

- O DEV entregou as regras do projeto: `Planejamento/Principal - IA Rules.md` (substituiu
  `Principal.md`, mantendo a seção "Alguns passos") e `Planejamento/Funis de Verificação.md`.
  Regras: (1) toda reflexão passa pelos funis — verificar se já existe fora, com nome
  oficial, e procurar contestação; (2) dedupe em `docs/` e `Planejamento/`; conceito
  quase-duplicado sem critério de distinção vira debate; (3)+(4) listas de tarefas em
  andamento e futuras.
- Decisões minhas: arquivos fixos numerados `docs/01-TAREFAS.md` e `docs/02-APRENDIZADOS.md`;
  registros continuam datados (`AAAA-MM-DD-<slug>.md`); o Debate 1 vira
  `docs/2026-12-11-consciencia-relacional.md`.
- Brief: `briefs/2026-12-11-p13-sessao-1.md`. Prior art verificada por mim na web
  (James 1890; Peirce, tríades irredutíveis; Ashby, variedade requerida; Forman, pure
  consciousness event; Doerig et al. 2019, unfolding argument; IIT, GWT, HOT; enativismo;
  Whitehead; Bateson; Shannon). Sem citações literais no registro.
- Fora de escopo: pesquisa nova além da pedida, subpastas, push.

## 11/12 — T-P13-002 entregue: regras aplicadas, listas, lições e Debate 1

- Executor: commit `55efb29` (`OPENCODE-P13`), 9 arquivos no commit (6 escritos, 2 novos do
  DEV, 1 remoção). `git ls-files` = 10; `git status` limpo; `origin/main..HEAD` = 2; sem push.
- Conteúdo: `README.md`/`AGENTS.md` com as regras do DEV; `docs/00-INDICE.md` com arquivos
  fixos e o primeiro registro; `docs/01-TAREFAS.md` (em andamento + futuras);
  `docs/02-APRENDIZADOS.md` (6 lições); `docs/2026-12-11-consciencia-relacional.md`
  (Debate 1: tese restituída, 5 fatos exatos, 3 correções, tese funcional F1/F2/F3,
  prior art verificada, 6 contestações, 4 perguntas).
- **Erro meu no aceite:** o gate pedia `Funis de Verificação` ≥ 2 no Debate 1, mas o bloco
  literal só tem 1 linha com a expressão. O executor não adaptou o texto (certo) e reportou
  PARCIAL. O entregável está correto; o limiar é que estava errado.
- **Honestidade do executor:** flagrou também que Damasio, Clark e Friston estavam no texto
  literal mas não na lista de prior art verificada por mim. Confirmei os três na web depois
  do brief (Damasio: homeostatic feelings; Clark/Friston: predictive processing, com a
  ressalva de que PP não é teoria da consciência). A nota "a confirmar" ficou desatualizada.
- Pendências para a próxima rodada (não fazer sem o DEV responder):
  1. Atualizar a "Notas do executor" (Damasio/Clark/Friston confirmados) e remover a ressalva.
  2. Acrescentar a lição #7 em `docs/02-APRENDIZADOS.md`: `git grep -c` conta linhas, não
     ocorrências; conferir o limiar contra o bloco literal, não contra o brief inteiro.
- O Debate 1 aguarda as 4 respostas do DEV (seção 7 do registro).

## 12/12 — rodada 2 (T-P13-003): respostas do DEV, rodada 2 do debate e correções

- O DEV respondeu as quatro perguntas e ampliou a tese (mensagem de 12/12, 4743 tokens,
  com ruído de voz-para-texto): parâmetro verdade/realidade, memória + força em direção à
  verdade, seleção natural, aprendizado vicário como marca de consciência, escopo
  individual/autossustentável, hierarquia, o agente que só observa, F3 deliberado +
  intuitivo, D = ação (própria ou externa), representação física × consciência mental,
  consciência ≠ ação (ente enjaulado), consciência ≠ controle mas inseparáveis,
  consciência do que não muda com meio teórico (Mary + 2 Néfi 2:11–25), discernimento +
  teste da bola como evidência, um universo/uma linha do tempo.
- Pergunta dele: "Como assim IIT contestada?" — respondida com duas contestações reais:
  Doerig et al. 2019 (unfolding argument) e IIT-Concerned/Fleming et al. 2023
  ("The Integrated Information Theory of Consciousness as Pseudoscience", PsyArXiv,
  DOI 10.31234/osf.io/zsr78).
- Prior art nova verificada por mim em 12/12: Bandura (aprendizado vicário), autopoiese
  (Maturana/Varela) e life-mind continuity (Thompson), Jackson 1982/1986 (Mary's room),
  Evans & Stanovich 2013 (Type 1/Type 2), Tolman 1948 (mapa cognitivo), Dennett
  (multiple drafts / user illusion), João 8:32 e 2 Néfi 2:11 (textos verificados).
- Dedupe: "consciência coletiva" não existia em docs/ nem Planejamento/ → entra como
  tarefa futura, como o DEV pediu.
- Decisões minhas: rodada 2 é registro próprio `docs/2026-12-12-consciencia-rodada-2.md`,
  ligado ao Debate 1; o Debate 1 recebe nota de estado e a atualização da "Notas do
  executor" (Damasio/Clark/Friston confirmados); lições #7 e #8 em 02-APRENDIZADOS.
- Fora de escopo: formalização completa do grafo (fica para a rodada 3), subpastas, push.

## 12/12 — T-P13-003 entregue: rodada 2 medida

- Executor: commit `12a8951` (`OPENCODE-P13`), 5 arquivos (1 novo, 4 editados); blob do
  registro novo verificado pelo executor: LF puro, UTF-8 válido, 16492 B.
- **Medido por mim no repo:** `git ls-files` = 11; `git status` limpo;
  `origin/main..HEAD` = 3; gates 4–10 todos passaram (incluindo "a confirmar" = 0, a nota
  desatualizada foi resolvida); conteúdo do registro novo lido e idêntico ao bloco literal.
- Log: `logs/oc-p13-20261212-1100.log` — `status: OK`, 11 gates colados, dedupe de
  "coletiv" vazio antes da escrita.
- O Debate 1 agora tem nota de estado (12/12) apontando para a rodada 2; a rodada 2 tem as
  respostas restituídas, ampliações, avaliação (fica de pé / precisa de reparo), IIT
  contestada com as duas fontes, prior art nova, estado do debate e 4 perguntas da rodada 3.
- Consciência coletiva entrou em futuras (pedido do DEV); lições #7 e #8 gravadas.
- Aguardando: as 4 respostas do DEV (seção 6 do registro novo). Nada mais em despacho.

## 12/12 — segunda passagem do DEV (decisões parciais)

- Aceitou separar os três eixos: consciência (experiência) × verdade (conteúdo pareia com
  o real) × testemunho (há prova). A tipologia "consciência verdadeira com/sem testemunho"
  vira combinação de eixos; confirmar na rodada 3.
- Respondeu a pergunta do enjaulado: ação interna conta; sem ação interna (simular, decidir,
  lembrar) não há consciência — "de que vale essa consciência?". Tese revisada: consciência
  exige ação, mas ação interna basta. O "de que vale" é premissa funcional/teleológica.
- Pendente: Q1 (RL vicário — pediu explicação do que é RL) e Q2 (planta — pediu explicação
  de life-mind continuity/enativismo). Explicações dadas no chat em 12/12; respostas dele
  ficam para a próxima mensagem. Q3 (controle) e Q4 (mapeamento dos eixos) ainda abertas.
- Nada no repo ainda: essas decisões entram na rodada 3 do Debate 1.
