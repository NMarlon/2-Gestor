# BRIEF · P-13 · T-P13-012 · Organização do acervo — etapa 2: livro, parte 1 (guia, modelo, capítulos 1–3)

**Data:** 2026-12-16
**Dir:** `C:\MarlonScripts\4-Estudos`
**Projeto:** P-13 · 4-Estudos
**Aprovação do DEV:** 2026-12-16 — "Autorizado!" ao plano de organização (Opção C: livro de
verbetes + capítulos + MAPA.md + histórico intacto em `docs/historico/`).
Depende da etapa 1 (histórico em `docs/historico/`). Se a etapa 1 não estiver concluída
(`ls docs/historico | wc -l` ≠ 10), **pare e reporte**.

## PAPEL

Você é o executor (OpenCode) do P-13. Este brief é o contrato: faça o que está aqui e nada
além. Se algo não casar, **pare e reporte** — não adapte.

## CONTEXTO JÁ VERIFICADO

- O acervo está em `docs/`: fixos (`00-REGRAS.md`, `00-INDICE.md`, `01-TAREFAS.md`,
  `02-APRENDIZADOS.md`), `docs/historico/` (10 registros datados, intactos) e `docs/GESTOR/`.
- O que você vai criar: a **primeira parte do livro** — guia de leitura, modelo de verbete
  e o conteúdo dos capítulos 1 a 3. Os demais capítulos, o MAPA e as edições de índice são
  a etapa 3 (outro brief). **Não crie** `docs/livro/04-*`, `05-*`, `06-*`, `99-*` nem
  `docs/MAPA.md` agora.
- As fontes são os registros em `docs/historico/` — **leia-os** antes de escrever os
  verbetes correspondentes. Não invente fato, fonte, autor nem número: use só o que está
  nos registros indicados em `fontes`.

## REGRAS DE CONTEÚDO DO LIVRO

1. **Um conceito = um verbete.** O arquivo é `docs/livro/<capitulo>/<id>.md`; o `id` é o nome
   do arquivo sem `.md` e nunca muda.
2. **Frontmatter obrigatório** (YAML, exatamente estes campos):

```
---
id: <id>
titulo: <Título>
aliases: [<alias>, ...]
estado: firme | hipotese | contestado | em-aberto
pre-requisitos: [<id>, ...]
relacoes:
  - tipo: requer | parte-de | meio-para | causa | atualiza | contem | contrasta-com | mede
    alvo: <id>
fontes: [historico/<arquivo>.md, ...]
atualizado: 2026-12-16
---
```

3. **Corpo** — usar estas seções, nesta ordem (podem ficar curtas; não criar seção vazia sem
   conteúdo — escrever "sem registro nas rodadas 1–7"):
   `# Título`, depois:
   `**Definição vigente (data):** <uma frase; ou "em aberto: ...">`, e as seções
   `## O que é firme`, `## Hipóteses e formalização`, `## Contestação e em aberto`,
   `## Relações`, `## Funil de verificação`, `## Contexto da palavra`,
   `## Origem e mudanças`.
4. **Status por afirmação**: marcar `[firme]`, `[hipótese]`, `[contestado]`, `[em aberto]`
   quando a afirmação não for óbvia. O `estado` do frontmatter é o resumo.
5. **Definição vigente** é a mais recente afirmação do DEV sobre o conceito, com a data da
   rodada (ex.: "(rodada 4, 15/12)"); se o debate não fechou, escrever "em aberto" e dizer a
   última posição.
6. **Relações** em links relativos markdown (ex.: de `01-fundamentos/relacao.md` para
   `../04-consciencia/consciencia.md`: `[consciência](../04-consciencia/consciencia.md)`).
   Coerente com o frontmatter.
7. **Funil de verificação** = os nomes oficiais e a contestação que já estão nos registros
   (ex.: Peirce, enativismo, James; termostato, problema difícil). Não pesquisar de novo.
8. **Contexto da palavra** = o contexto do termo em uma linha (ex.: "graus de quê?").
9. **Origem e mudanças** = lista datada: qual rodada definiu, mudou ou contestou o quê.
10. 25–60 linhas por verbete. Português do Brasil. Sem prosa decorativa.

## ARQUIVOS A CRIAR (17)

### `docs/livro/00-como-ler.md`
Guia do livro: o que é (informação consolidada, distinta do histórico — o histórico conta o
que aconteceu; o livro diz o que se sabe hoje); os estados (`firme`, `hipotese`,
`contestado`, `em-aberto`); os tipos de relação; os IDs; como ler (trilha dos capítulos ou
busca pelo `MAPA.md`); como o livro é atualizado a cada rodada (registro datado em
`historico/` → verbetes afetados → mapa/índice). 40–70 linhas.

### `docs/livro/_modelo-verbete.md`
O template acima, com um exemplo fictício curto ("verbete-exemplo") marcado como modelo.

### Capítulo 1 — `docs/livro/01-fundamentos/` (cap 1)

`_capitulo.md`: "Capítulo 1 — Peças mínimas". O que o capítulo responde; ordem de leitura
(links); pré-requisito de entrada: nenhum.

**`estado-e-sistema.md`** — id `estado-e-sistema`; título "Estado e sistema"; estado
`hipotese`; pre: []; fontes: rodada 1 e rodada 7.
Conteúdo: estado (ponto x), tempo t, sistema (estados + ações + transição); "um único
ponto, uma única informação, uma existência, por si só não é nada" (rodada 7); L0 (ponto
único) e L1 (A–B sem ação — "se eu não consigo interagir com o objeto, somente existe A e
B; é um grau menor"); "essa possibilidade [de ação] já implica que existe um ser"
(rodada 7); distinção antes de informação (Shannon) e escolha exige ramificação (grau de
saída ≥ 2) (rodada 1).

**`relacao.md`** — id `relacao`; título "Relação"; estado `hipotese`; pre:
[estado-e-sistema]; fontes: rodada 1 e rodada 6.
Conteúdo: "a consciência não pode viver sozinha"; relação com algo; pelo menos três pontos
(A, B, C); "não há como ter consciência de algo que não muda"; relações "muitas camadas,
muitas relações" (rodada 6, 16/12); funil: Peirce (tríade irredutível), William James
(mudança + escolha), enativismo, Whitehead; contestação: mudança também sem consciência
(rio, clima).

**`acao-e-tempo.md`** — id `acao-e-tempo`; título "Ação e tempo"; estado `firme`; pre:
[estado-e-sistema]; fontes: rodadas 1, 5 e 7.
Conteúdo: D = ação (própria ou externa — resposta do DEV, 12/12), E = tempo/efeito/fator/ação;
"D está no meio da linha A–C"; "D é obrigatoriamente uma ação se E for algo estático"
(rodada 1); ação interna × ação externa (rodada 5: a consciência não exige ação externa,
mas exige ação interna); o grafo do modelo ABCD: arestas A--E-->B e A--D-->C.

**`fim-e-futuro.md`** — id `fim-e-futuro`; título "Fim, futuro buscável e futuros
concorrentes"; estado `firme`; pre: [acao-e-tempo]; fontes: rodadas 4, 5 e 7.
Conteúdo: definição do DEV (rodada 4): o fim é o alvo/a finalidade; futuros concorrentes e
futuro buscável; "a representação do fim deve existir antes da ação" (rodada 4); busca
ativa do fim (rodada 5); "A e B: a linha futura daquele ponto pode permanecer como está"
(rodada 7); "se eu tive representação, tive um fim diferente" (rodada 5).

**`representacao.md`** — id `representacao`; título "Representação e eficácia"; estado
`em-aberto`; pre: [fim-e-futuro]; fontes: rodadas 3, 4, 5, 6 e 7.
Conteúdo: representação como conceito (não réplica; "equivalente a simular uma maçã",
rodada 3); representação do fim antes da ação (rodada 4); eficácia: "a representação mental
tem que mudar o curso da ação" (rodada 5); "ignorar é escolha" — aceitar ou ignorar = uma
ação sobre a representação (rodada 6); a língua tem por fim representação (rodada 6);
graus de representação g0–g5 (só citar; o verbete próprio é do cap. 4); funil: o
símbolo/distinção de Shannon; contestação: "há percepção consciente que não muda ação?".

### Capítulo 2 — `docs/livro/02-agente-valor-escolha/` (cap 2)

`_capitulo.md`: "Capítulo 2 — Agente, valor e escolha"; ordem de leitura; pré-requisito de
entrada: capítulo 1.

**`agente-e-unidade.md`** — id `agente-e-unidade`; título "Agente e unidade"; estado
`em-aberto`; pre: [relacao]; fontes: rodadas 3, 5, 6 e 7.
Conteúdo: a consciência é individual e delimitada ao sistema (rodada 2/3); unidade = quem
age com propósito para o fim específico; se ambos (célula e agente externo) compartilham o
mesmo propósito, "a consciência foi de ambos" (rodada 5); "situação é genérica" (rodada 5);
"existe um ser" (rodada 7); "micro e macro" (rodada 6); pergunta guardada da "situação"
(futura 21).

**`valoracao.md`** — id `valoracao`; título "Valoração"; estado `em-aberto`; pre:
[fim-e-futuro]; fontes: `historico/2026-12-15-valoracao-por-que-algo-importa.md`, rodada 4
e rodada 6 (anexo).
Conteúdo: por que algo é negativo ou positivo — perspectivas (Scherer/appraisal; Damasio/
homeostase; Schultz, Dayan & Montague/erro de predição; Kahneman & Tversky/perda e
referência; Parfit: hedonismo, desejo, lista objetiva; Bandura/espelho social; perda de
agência); o valor é relativo ao agente i (u_i) e existe a afirmação do DEV de uma moralidade
ideal (u*); "o corpo valora o que faz mal" (cigarro, rodada 7); o menino e o carro (rodada
4); contestação: falácia naturalista (Moore), Benatar.

**`forca.md`** — id `forca`; título "Força"; estado `hipotese`; pre: [valoracao]; fontes:
rodadas 4, 5 e 7.
Conteúdo: "força da consciência" (rodada 4: o menino e o carro — a consciência dos fins era
a mesma, o que mudou foi a força); "força, ponto. O saber pode ter influência no
entendimento, o que pode afetar a força" (rodada 5); a representação/valoração como pesos.

**`escolha.md`** — id `escolha`; título "Escolha"; estado `hipotese`; pre:
[acao-e-tempo, forca]; fontes: rodadas 1, 4, 5, 6 e 7.
Conteúdo: escolha exige ramificação (grau de saída ≥ 2 — rodada 1); "minha ação pode
decidir se eu vou para B ou para C no estado A" (rodada 1); aceitar ou ignorar (rodada 6);
poder de escolha e "necessário × vício" (rodada 7); alternativas.

### Capítulo 3 — `docs/livro/03-aprendizado-e-instinto/` (cap 3)

`_capitulo.md`: "Capítulo 3 — Aprender, lembrar, automatizar"; pré-requisito de entrada:
capítulo 1.

**`aprendizado-e-memoria.md`** — id `aprendizado-e-memoria`; título "Aprendizado e
memória"; estado `hipotese`; pre: [representacao]; fontes: rodadas 3, 4, 5, 6 e 7.
Conteúdo: RL vicário (aprender com a trajetória do outro; "ele aprende com a trajetória de
outro porque é consciente", rodada 3); "sem consciência do aprendizado cairia no mesmo
erro" (rodada 4); aprendizado implícito (Squire); "se aprendeu, aprendeu — não vai cair no
mesmo erro" (rodada 5, sobre o menino e a intuição); "aprender a aprender" — representações
sobre o próprio aprender (rodada 6); erro de predição (nota de valoração).

**`instinto-e-microconsciencia.md`** — id `instinto-e-microconsciencia`; título "Instinto
e microconsciência"; estado `em-aberto`; pre: [aprendizado-e-memoria]; fontes: rodadas 6 e
7.
Conteúdo: micro e macro consciências (rodada 6); "microconsciência e instinto acho que são
similares, pelo menos por enquanto" (rodada 7); o sistema interno que busca a língua tem
propósito mas não a representação do que é a língua (rodada 7); "como uma câmera gravando...
como um robô" (rodada 7); teleonomia (Pittendrigh; Mayr) — finalidade sem representação.

**`habito-e-automatismo.md`** — id `habito-e-automatismo`; título "Hábito, automatismo e
ação sem deliberação"; estado `hipotese`; pre: [instinto-e-microconsciencia]; fontes:
rodadas 5, 7 e a nota de valoração.
Conteúdo: língua materna e rosto são automáticos, "não muito conscientes" (rodada 5/7);
consciência implícita × explícita (rodada 5); "câmera gravando" (rodada 7); hábito e
compulsão (Everitt & Robbins 2005, no funil — da ação ao hábito à compulsão);
"aprendizado implícito".

## PROIBIDO

- Editar arquivos existentes (qualquer um) — esta etapa só **cria** arquivos em `docs/livro/`.
- Criar `docs/livro/04-consciencia/`, `05-fe-saber-verdade/`, `06-vicio-e-moralidade/`,
  `99-formalizacao/`, `docs/MAPA.md` (etapa 3).
- Editar `Planejamento/`, `docs/GESTOR/`, `AGENTS.md`, `docs/00-REGRAS.md`, `README.md`,
  `docs/00-INDICE.md`, `docs/01-TAREFAS.md`, `docs/02-APRENDIZADOS.md`.
- `git push`, `--amend`, `rebase`, `git add -A`, `git add .`.

## COMMIT

```sh
git add docs/livro
git -c user.name="OPENCODE-P13" -c user.email="p13@2gestor.local" \
  commit -m "P-13: organizacao etapa 2 — livro: guia, modelo e capitulos 1-3"
```

## ACEITE (verificável, cole a saída real de cada um)

1. `git log -1 --format="%an <%ae> | %s"` → `OPENCODE-P13 <p13@2gestor.local> | P-13: organizacao etapa 2 ...`
2. `git ls-files docs/livro | wc -l` → **17**; `git ls-files | wc -l` → **38**.
3. Lista dos 17: `git ls-files docs/livro`.
4. `git grep -c "estado:" -- docs/livro | wc -l` → ≥ 12 (cada verbete com frontmatter);
   `git grep -c "^id: " -- docs/livro | wc -l` → ≥ 12.
5. `git grep -c "## O que é firme" -- docs/livro | wc -l` → ≥ 12;
   `git grep -c "## Origem e mudanças" -- docs/livro | wc -l` → ≥ 12.
6. `git grep -c "## Contexto da palavra" -- docs/livro | wc -l` → ≥ 5.
7. `git grep -c "id: consciencia" -- docs/livro` → 0 (cap. 4 é etapa 3 — não pode existir ainda).
8. `git status --short` → vazio. Se `Planejamento/` aparecer modificado, é o DEV: não reverta, registre.
9. `git rev-list --count origin/main..HEAD` → 24. Sem push; `git remote -v` inalterado.

## RETORNO (contrato de 8 campos)

```
RESULTADO:
status: OK | PARCIAL | FALHOU
arquivos_alterados:
comandos_executados:
evidencia: (saída real dos 9 itens de aceite)
nao_testado:
riscos:
proximo_passo:
```
