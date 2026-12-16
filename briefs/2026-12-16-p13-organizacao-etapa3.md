# BRIEF · P-13 · T-P13-013 · Organização do acervo — etapa 3: livro (cap. 4–6, 99), MAPA.md e edições de índex

**Data:** 2026-12-16
**Dir:** `C:\MarlonScripts\4-Estudos`
**Projeto:** P-13 · 4-Estudos
**Aprovação do DEV:** 2026-12-16 — "Autorizado!" ao plano de organização (Opção C).
Depende das etapas 1 e 2 (histórico em `docs/historico/`; `docs/livro/01-*` a `03-*` criados).
Se `git ls-files docs/livro | wc -l` ≠ 17, **pare e reporte**.

## PAPEL

Você é o executor (OpenCode) do P-13. Este brief é o contrato: faça o que está aqui e nada
além. Se algo não casar, **pare e reporte** — não adapte.

## CONTEXTO JÁ VERIFICADO

- `docs/livro/00-como-ler.md`, `_modelo-verbete.md` e os capítulos 1–3 existem (etapa 2).
  Leia `docs/livro/_modelo-verbete.md` e `docs/livro/00-como-ler.md` antes de escrever:
  o template, os estados e os tipos de relação são os mesmos.
- As fontes são os registros em `docs/historico/` — leia os indicados em cada ficha. Não
  invente fato, fonte, autor nem número.

## ARQUIVOS A CRIAR (19) — `docs/livro/` + `docs/MAPA.md`

### Capítulo 4 — `docs/livro/04-consciencia/`

`_capitulo.md`: "Capítulo 4 — Consciência: definição e graus"; o que responde; ordem de
leitura; pré-requisito de entrada: capítulos 1–2.

**`consciencia.md`** — id `consciencia`; título "Consciência"; estado `em-aberto`; pre:
[relacao, acao-e-tempo, fim-e-futuro, representacao]; fontes: as rodadas 1, 3, 4, 5, 6 e 7.
Conteúdo: tese ("a consciência não pode viver sozinha"; relação; três pontos); a **definição
do DEV (rodada 4)**: "o ente sabe o fim e a respectiva ação que leva àquele fim"; adições:
a representação do fim antes da ação (rodada 4); eficácia — a representação tem de mudar o
curso da ação (rodada 5); "ignorar é escolha — aceitar ou ignorar" (rodada 6); unidade =
quem age com propósito para o fim (rodada 5); vida é condição (rodada 3); os graus (cap. 4:
graus-de-estrutura, graus-de-representacao, graus-de-proposito); "o grau mede o tipo";
contestação: termostato (estrutura é necessária, não suficiente), problema difícil,
consciência sem objeto (Forman), IIT contestada (unfolding argument); em aberto: o que é
"saber" (adiado pelo DEV, rodada 5), definição de representação.

**`graus-de-estrutura.md`** — id `graus-de-estrutura`; título "Graus de estrutura"; estado
`hipotese`; pre: [acao-e-tempo]; fontes: rodada 7 e rodada 1 (o ABCD).
Conteúdo: L0 ponto único; L1 A–B sem ação; L2 ABCD (sistema E) com D; L3 F que contém E;
L4 G que precisa de E e F; "o grau mede o tipo, não tanto a quantidade"; "vai aumentando
conforme a possibilidade, a entropia, a quantidade de coisas que posso fazer"; nome oficial
da escada: transição de metassistema (Turchin); [hipótese] L0–L4 é leitura do gestor;
[em aberto] tipo × quantidade.

**`graus-de-representacao.md`** — id `graus-de-representacao`; título "Graus de
representação"; estado `hipotese`; pre: [representacao]; fontes: rodadas 5 e 6.
Conteúdo: g0 nada; g1 representação presente, aceitar/ignorar; g2 guardar; g3 fim+ação;
g4 generalizar; g5 testemunhar; [hipótese] a escala é leitura do gestor (a validar).

**`graus-de-proposito.md`** — id `graus-de-proposito`; título "Graus de propósito"; estado
`hipotese`; pre: [fim-e-futuro]; fontes: rodada 7 e rodada 3.
Conteúdo: fé (sem certeza) × propósito pleno (certeza) — "alguém que sabe de uma coisa e a
faz"; "pela fé, que é pelo conhecimento perfeito" (rodada 3); [hipótese] certeza c ∈ [0,1].

**`vida-corpo-simulacao.md`** — id `vida-corpo-simulacao`; título "Vida, corpo e simulação";
estado `em-aberto`; pre: [consciencia]; fontes: rodadas 3, 4, 5 e 6.
Conteúdo: "a vida é condição pra consciência" (rodada 3); simulação — "se cada cálculo, cada
lei da física... for reproduzida perfeitamente"; barco de Teseu; "pela lógica, vão ter a
mesma consciência" (rodada 3); simulação em dois parâmetros — o mínimo físico necessário e
o conceito espiritual/matemático (rodada 4); vida emprestada do computador: o computador é
o corpo, "dois corpos", se quebra morre (rodada 5); autossustentável = individualidade
(rodada 6).

**`micro-e-macro.md`** — id `micro-e-macro`; título "Micro e macro"; estado `hipotese`;
pre: [agente-e-unidade]; fontes: rodadas 6 e 7.
Conteúdo: "como uma célula tem uma mini microconsciência sobre seu meio, nós temos uma macro
consciência... abrangemos algumas partes da consciência dela" (rodada 6); "é muitas camadas,
são muitas relações"; escala de composição de agentes (não é grau); [hipótese] S ⊑ G.

**`unidade-e-situacao.md`** — id `unidade-e-situacao`; título "Unidade e situação"; estado
`em-aberto`; pre: [agente-e-unidade]; fontes: rodadas 3, 4 e 5.
Conteúdo: "situação é quase um universo, mas só que está acontecendo agora ou o que pode
acontecer"; "situação é genérica" (rodada 5); a pergunta guardada a pedido do DEV (futura
21): a unidade consciente é o agente externo ou a situação?

### Capítulo 5 — `docs/livro/05-fe-saber-verdade/`

`_capitulo.md`: "Capítulo 5 — Fé, saber, verdade e testemunho"; pre-requisito: cap. 1 e 4.

**`fe.md`** — id `fe`; título "Fé"; estado `em-aberto`; pre: [representacao]; fontes:
rodadas 2, 3, 4 e 7.
Conteúdo: a pergunta da rodada 3 ("fé — consciência ou confiança? consciência plena,
parcial ou confiança?"); "pela fé, que é pelo conhecimento perfeito" (rodada 3); adendo da
fé — meio derivado por princípio (rodada 4); graus de propósito fé × saber (rodada 7).

**`saber-e-verdade.md`** — id `saber-e-verdade`; título "Saber e verdade"; estado
`em-aberto`; pre: [representacao]; fontes: rodadas 3, 4, 5, 6 e 7.
Conteúdo: os três eixos — consciência × verdade × testemunho (rodada 3: combinações, não
tipos); "saber, por enquanto no sentido geral — destrinchar depois" (rodada 5); verdade =
semelhança da representação com a realidade (rodada 6: "se tornar mais parecido com a
realidade... torna aquela consciência mais verdadeira"); consciência mais verdadeira;
propósito pleno = c=1 (rodada 7).

**`testemunho.md`** — id `testemunho`; título "Testemunho"; estado `em-aberto`; pre:
[saber-e-verdade]; fontes: rodadas 3 e 6.
Conteúdo: "consciência verdadeira com/sem testemunho" como categorias (rodada 3);
"até virar uma experiência que vira um testemunho" (rodada 6).

### Capítulo 6 — `docs/livro/06-vicio-e-moralidade/`

`_capitulo.md`: "Capítulo 6 — Vício, virtude e moralidade"; pre-requisito: cap. 2 e 4.

**`vicio.md`** — id `vicio`; título "Vício"; estado `hipotese`; pre: [escolha]; fontes:
rodada 7 (§4).
Conteúdo: definição ampla — "eu não tenho meu poder de escolha por causa de alguma coisa";
necessário × vício (o necessário é para a subsistência e a escolha continua); subvertentes:
inconsciente (não tem o conceito de vício; "para ele aquilo só é bom"), consciente (sabe,
não consegue sair; "não vê necessidade de usar, a não ser pelo prazer momentâneo"), do
corpo (o computador em while true — "vício computacional"), e o exemplo do Windows (a
solução veio dos engenheiros → não é consciência do computador); quando o computador seria
consciente (reconhecer o estado, decidir, agir sem ninguém ensinar — checklist);
quem valora: os três (corpo, agente, união dos dois); funil: wanting × liking (Berridge &
Robinson), Everitt & Robbins (ação → hábito → compulsão), problema da parada (Turing).

**`virtude.md`** — id `virtude`; título "Virtude"; estado `hipotese`; pre: [vicio]; fontes:
rodada 7.
Conteúdo: "a ideia da vida, o nosso princípio bom, moral, é que a gente tenha controle
sobre essas coisas; claro que não queremos dar controle ao mal, mas para o bem o controle é
bom. Então esse é o sentido de virtude também" (rodada 7).

**`bem-e-mal.md`** — id `bem-e-mal`; título "Bem e mal"; estado `hipotese`; pre:
[valoracao]; fontes: rodada 7 (anexo 2).
Conteúdo: dois cursos de ação (destruir até não sobrar nada — e destruir a si mesmo — é
ruim); "de nada pra nada, o nada já existe"; as distinções (sim/não, 1/0, lá/cá... tempo,
espaço) tornam a vida existível — tirando todas → "real nada"; "se existe alguma coisa, faz
sentido que a existência busque uma existência"; as duas direções — vida (complexidade,
diversidade, individualidade) × nada (monotonia); a homeostase e a separação dos que buscam
a vida e os que buscam o nada; contestação: Moore (falácia naturalista), Benatar (assimetria
da existência).

**`autossustentavel.md`** — id `autossustentavel`; título "Autossustentável"; estado
`em-aberto`; pre: [agente-e-unidade]; fontes: rodadas 5, 6 e 7.
Conteúdo: "me refiro mais no sentido de individualidade"; "ele consegue se suprir por si
mesmo, porque se outro supre ele, aquela linha pela qual ele é suprido se torna dependente";
"não tem muito a ver com consciência"; suspenso até definir "consciência por si só";
funil: autarkeia (Aristóteles, EN I.7).

### Anexo — `docs/livro/99-formalizacao/notacao-e-grafo.md`
id `notacao-e-grafo`; título "Notação e grafo"; estado `hipotese`; pre: []; fontes: os dois
mapas em `historico/` (v1 e v2) e a nota de valoração.
Conteúdo: objetos (X, T, A, F, R, G, w, u, P/τ, π, v, w_t; L0–L4; A(x); E(x,o); c; C);
definições [hipótese] de Cons(x,f,a) e Ef; decisão a* = argmax_a Σ_f w_f · P(τ(x,a) ∈ f);
tupla (c, v, w) dos três eixos; micro ⊑ macro; vida derivada; e a lista "o que falta no
mapa" (as 9 lacunas + as novas da rodada 7). Citar os arquivos v1 e v2 como fonte.

### `docs/MAPA.md` — a porteira

Estrutura fixa (preencher a partir dos 27 verbetes e dos frontmatters):

```
# MAPA — porteira do acervo

> Para achar qualquer informação: procure o termo ou a pergunta; o link leva ao verbete; a
> primeira frase do verbete é a definição vigente. O inventário de arquivos é `00-INDICE.md`.

## Como usar
(3–5 linhas: buscar o termo; abrir o verbete; ver o estado; o histórico está em `historico/`)

## Busca rápida (termo ou alias → verbete)
| Termo | Verbete | Estado |
|---|---|---|
| consciência | [Consciência](livro/04-consciencia/consciencia.md) | em-aberto |
(uma linha por alias de cada um dos 27 verbetes; mínimo 27 linhas; estado = frontmatter)

## Perguntas → verbete
| Pergunta | Verbete |
|---|---|
| O que é consciência? | [Consciência](livro/04-consciencia/consciencia.md) |
| O que é vício? | [Vício](livro/06-vicio-e-moralidade/vicio.md) |
| Por que algo é negativo ou positivo? | [Valoração](livro/02-agente-valor-escolha/valoracao.md) |
| Quais são os graus e de quê? | [Graus de estrutura](...), ... |
(8–12 perguntas reais)

## Trilha do livro (ordem de aprendizado)
1. [Capítulo 1 — Peças mínimas](livro/01-fundamentos/_capitulo.md)
...
8. [Anexo — Formalização](livro/99-formalizacao/notacao-e-grafo.md)

## Grafo de pré-requisitos
(lista de adjacência de todos os verbetes, um por linha: "- id: requer a, b"; quem não tem
pré-requisito entra como "- id: (raiz)")

## Lacunas
(temas ainda sem resposta/verbete: apontar para 01-TAREFAS.md; ex.: Entendimento,
emoções, consciência coletiva, unidade/situação, "consciência por si só", moralidade ideal)
```

## EDIÇÕES EM ARQUIVOS EXISTENTES

Use troca exata (patch por trecho). Se um trecho não casar, **pare e reporte**.

### A. `docs/00-INDICE.md` — SUBSTITUIR pelo bloco (íntegra)

```markdown
# 00 — Índice dos registros

> Inventário do que existe em `docs/` e onde. Para achar um **conceito** (ex.: "definição de
> consciência"), abra `MAPA.md` — é a porta de entrada conceitual. Este arquivo é o
> inventário de arquivos.

## Arquivos fixos

| Arquivo | O que é |
|---|---|
| `00-REGRAS.md` | Manual de regras do Marlon — ler antes de qualquer coisa |
| `00-INDICE.md` | Este inventário |
| `01-TAREFAS.md` | Debates e tarefas em andamento e futuras |
| `02-APRENDIZADOS.md` | Erros e lições das IA's |
| `MAPA.md` | Mapa conceitual: termo/pergunta → verbete → estado; trilha; grafo de pré-requisitos |

## Livro (informação consolidada, em ordem de aprendizado) — `livro/`

| Capítulo | Pasta | O que responde |
|---|---|---|
| Como ler | `livro/00-como-ler.md` | estados, relações, como o livro é atualizado |
| 1 — Peças mínimas | `livro/01-fundamentos/` | estado, relação, ação, tempo, fim, representação |
| 2 — Agente, valor e escolha | `livro/02-agente-valor-escolha/` | agente, valoração, força, escolha |
| 3 — Aprender, lembrar, automatizar | `livro/03-aprendizado-e-instinto/` | aprendizado, instinto, hábito |
| 4 — Consciência | `livro/04-consciencia/` | definição, graus, vida/corpo, micro/macro, unidade |
| 5 — Fé, saber, verdade | `livro/05-fe-saber-verdade/` | fé, saber/verdade, testemunho |
| 6 — Vício, virtude e moralidade | `livro/06-vicio-e-moralidade/` | vício, virtude, bem/mal, autossustentável |
| Anexo — Formalização | `livro/99-formalizacao/` | notação, grafo, lacunas |

- Modelo de verbete: `livro/_modelo-verbete.md`.

## Histórico (registro do debate, por rodada; não se reescreve) — `historico/`

| Data | Título | Tipo | Temas | Arquivo |
|---|---|---|---|---|
| 2026-12-11 | Consciência como relação — Debate 1 | debate | consciência, matemática, relação, ação, tempo | `historico/2026-12-11-consciencia-relacional.md` |
| 2026-12-12 | Consciência como relação — Debate 1, rodada 2 | debate | consciência, verdade, memória, vida, ação, representação | `historico/2026-12-12-consciencia-rodada-2.md` |
| 2026-12-15 | Consciência como relação — Debate 1, rodada 3 | debate | consciência, simulação, célula, fé, controle, enativismo | `historico/2026-12-15-consciencia-rodada-3.md` |
| 2026-12-15 | Consciência como relação — Debate 1, rodada 4 | debate | consciência, fim, meios, valoração, simulação, fé | `historico/2026-12-15-consciencia-rodada-4.md` |
| 2026-12-15 | Consciência como relação — Debate 1, rodada 5 | debate | consciência, ação, valoração, força, aprendizado | `historico/2026-12-15-consciencia-rodada-5.md` |
| 2026-12-15 | Consciência como relação — Debate 1, rodada 6 | debate | consciência, escolha, valor, bem e mal, grafo, linguagem | `historico/2026-12-15-consciencia-rodada-6.md` |
| 2026-12-15 | Valoração: por que algo é negativo ou positivo — perspectivas | estudo | valoração, dor, desejo, ética, neurociência | `historico/2026-12-15-valoracao-por-que-algo-importa.md` |
| 2026-12-15 | Mapa matemático da consciência — primeira tradução | estudo | matemática, consciência, grafo, formalização | `historico/2026-12-15-mapa-matematico-consciencia.md` |
| 2026-12-16 | Consciência como relação — Debate 1, rodada 7 | debate | consciência, estrutura, vício, moralidade, contexto, grafo | `historico/2026-12-16-consciencia-rodada-7.md` |
| 2026-12-16 | Mapa matemático da consciência — segunda tradução | estudo | matemática, consciência, estrutura, vício, moralidade | `historico/2026-12-16-mapa-matematico-consciencia-v2.md` |

## Gestor

| Arquivo | O que é |
|---|---|
| `GESTOR/GESTOR.md` | Caderno do gestor do projeto (P-13) |
```

### B. `docs/00-REGRAS.md` — SUBSTITUIR a seção 6 inteira por

```markdown
## 6. Organização do acervo (16/12 — aprovada pelo Marlon e executada)

- `historico/` — os registros datados (`AAAA-MM-DD-*.md`), intactos. É o registro do que
  aconteceu; não se reescreve.
- `livro/` — a informação consolidada: um verbete por conceito (`livro/<capitulo>/<id>.md`),
  capítulos como trilha de leitura (do mais simples ao mais complexo), `_capitulo.md` em
  cada capítulo; `livro/00-como-ler.md` e `livro/_modelo-verbete.md`.
- `MAPA.md` — a porta de entrada conceitual: termo/alias → verbete → estado; perguntas;
  trilha; grafo de pré-requisitos; lacunas. `mapa.json` é fase 2 (gerado).
- `00-INDICE.md` — inventário de arquivos (não de conceitos).
- **Fluxo de cada rodada:** novo registro em `historico/` (sem editar os anteriores) → a
  rodada fecha com uma tabela "Conceitos afetados" (conceito → verbete → o que mudou) →
  atualizar só os verbetes afetados (pelo `id`, sem renomear) → atualizar `MAPA.md`,
  `00-INDICE.md`, `01-TAREFAS.md`, `02-APRENDIZADOS.md`.
- `README.md` e `AGENTS.md` espelham esta estrutura.
```

### C. `AGENTS.md` — duas trocas

Troca 1: onde está
```
- `docs/` — área de escrita da IA: registros de estudo, debates, sínteses.
```
passa a ser
```
- `docs/` — área de escrita da IA: registros de estudo, debates, sínteses.
- `docs/historico/` — registros datados (o que aconteceu, por rodada); não se reescrevem.
- `docs/livro/` — informação consolidada: um verbete por conceito; capítulos como trilha.
- `docs/MAPA.md` — mapa conceitual (termo/pergunta → verbete → estado); `docs/00-INDICE.md`
  é o inventário de arquivos.
```

Troca 2: onde está
```
- Arquivos fixos: `00-REGRAS.md` (manual), `00-INDICE.md` (mapa), `01-TAREFAS.md`
  (listas), `02-APRENDIZADOS.md` (lições). Registro datado: `AAAA-MM-DD-<slug>.md` (slug
  curto, minúsculo, com hífens).
```
passa a ser
```
- Arquivos fixos: `00-REGRAS.md` (manual), `00-INDICE.md` (inventário), `01-TAREFAS.md`
  (listas), `02-APRENDIZADOS.md` (lições), `MAPA.md` (mapa conceitual). Registro datado:
  `historico/AAAA-MM-DD-<slug>.md` (slug curto, minúsculo, com hífens); verbete:
  `livro/<capitulo>/<id>.md`.
```

### D. `README.md` — SUBSTITUIR a seção "## Estrutura" até o fim por

```markdown
## Estrutura

| Pasta / arquivo | O que é | Quem escreve |
|---|---|---|
| `docs/livro/` | O livro: informação consolidada, um verbete por conceito, em ordem de aprendizado | A IA, a pedido do Marlon |
| `docs/MAPA.md` | Mapa conceitual: termo ou pergunta → verbete → estado | A IA |
| `docs/historico/` | Registros datados por rodada (o histórico do debate) | A IA |
| `docs/` (fixos) | `00-REGRAS.md` (manual), `00-INDICE.md` (inventário), `01-TAREFAS.md`, `02-APRENDIZADOS.md` | A IA |
| `Planejamento/` | Anotações do Marlon: planos, rascunhos, material dele | O Marlon |

Antes de escrever aqui, uma IA lê [`AGENTS.md`](AGENTS.md) e [`docs/00-REGRAS.md`](docs/00-REGRAS.md),
e as regras do Marlon em `Planejamento/Principal - IA Rules.md`, com os `Planejamento/Funis de Verificação.md`.
```

### E. `docs/01-TAREFAS.md` — três trocas exatas

1) Tabela Em andamento, linha 1: o trecho
`| Rodada 7 escrita (16/12); aguarda as respostas da rodada 8; organização do acervo em plano, aguarda autorização |`
passa a
`| Rodada 7 escrita (16/12); aguarda as respostas da rodada 8; organização do acervo executada (livro + MAPA) |`

2) acrescentar, ao final da tabela Em andamento (depois da linha `| 14 | Manual de regras consolidado | ...`):
```
| 15 | Organização do acervo — livro de verbetes + MAPA (Opção C) | `docs/livro/`, `docs/MAPA.md` | Executada em 16/12 |
```

3) na tabela Futuras, a linha 28 inteira
`| 28 | Organização do acervo — livro didático (ordem ontológica) + mapa (plano de 16/12; aguarda autorização do DEV) | autorização do DEV |`
passa a
`| 28 | Organização do acervo — livro didático (ordem ontológica) + mapa — executada em 16/12 | — |`

### F. `docs/02-APRENDIZADOS.md` — acrescentar no fim da tabela

```
| 14 | 2026-12-16 | Migração do acervo (Opção C): histórico datado vai para `historico/`; verbete canônico em `livro/`; `MAPA.md` é a porta | Uma definição por conceito; o histórico conta o que aconteceu, o livro diz o que se sabe hoje | Atualizar o verbete afetado e o MAPA na mesma rodada; nunca renomear o `id` |
```

## PROIBIDO

- Editar registros em `docs/historico/`; editar `Planejamento/`, `docs/GESTOR/`.
- Criar arquivo fora da lista; alterar `.gitattributes`; `git push`, `--amend`, `rebase`,
  `git add -A`, `git add .`.

## COMMIT

```sh
git add docs/livro docs/MAPA.md docs/00-INDICE.md docs/00-REGRAS.md AGENTS.md README.md docs/01-TAREFAS.md docs/02-APRENDIZADOS.md
git -c user.name="OPENCODE-P13" -c user.email="p13@2gestor.local" \
  commit -m "P-13: organizacao etapa 3 — livro cap. 4-6 e anexo, MAPA e indices"
```

## ACEITE (verificável, cole a saída real de cada um)

1. `git log -1 --format="%an <%ae> | %s"` → `OPENCODE-P13 <p13@2gestor.local> | P-13: organizacao etapa 3 ...`
2. `git ls-files docs/livro | wc -l` → **35**; `git ls-files | wc -l` → **57**
   (21 + 17 da etapa 2 + 18 do livro da etapa 3 + `docs/MAPA.md` = 57).
3. `git ls-files docs/livro | grep -c "04-consciencia/"` → 8 (7 verbetes + `_capitulo.md`);
   `grep -c "05-"` → 4; `06-` → 5; `99-` → 1; `MAPA.md` existe.
4. `git grep -c "^id: " -- docs/livro | wc -l` → **27**; `git grep -c "^| " -- docs/MAPA.md` → ≥ 30.
5. `git grep -c "## Busca rápida" -- docs/MAPA.md` → 1;
   `git grep -c "## Grafo de pré-requisitos" -- docs/MAPA.md` → 1;
   `git grep -c "## Trilha do livro" -- docs/MAPA.md` → 1;
   `git grep -c "## Lacunas" -- docs/MAPA.md` → 1.
6. `git grep -c "id: consciencia$" -- docs/livro` → 1; `git grep -c "id: vicio$" -- docs/livro` → 1;
   `git grep -c "id: notacao-e-grafo$" -- docs/livro` → 1.
7. `git grep -c "docs/historico/" -- README.md docs/00-REGRAS.md` → ≥ 1 em cada;
   `git grep -c "livro/" -- README.md docs/00-INDICE.md AGENTS.md` → ≥ 1 em cada;
   `git grep -c "MAPA.md" -- docs/00-INDICE.md AGENTS.md docs/00-REGRAS.md` → ≥ 1 em cada.
8. `git grep -c "Mapa conceitual" -- docs/00-INDICE.md` → 1;
   `git grep -c "organização do acervo executada" -- docs/01-TAREFAS.md` → 1;
   `git grep -c "Organização do acervo — livro de verbetes" -- docs/01-TAREFAS.md` → 1;
   `git grep -c "^| 14 |" -- docs/02-APRENDIZADOS.md` → 1.
9. `git status --short` → vazio. Se `Planejamento/` aparecer modificado, é o DEV: não reverta, registre.
10. `git rev-list --count origin/main..HEAD` → 25. Sem push; `git remote -v` inalterado.

## RETORNO (contrato de 8 campos)

```
RESULTADO:
status: OK | PARCIAL | FALHOU
arquivos_alterados:
comandos_executados:
evidencia: (saída real dos 10 itens de aceite)
nao_testado:
riscos:
proximo_passo:
```
