# Plano — Banco de casos: Erdős resolvidos (P-11)

**Data:** 2026-12-09 · **Gestor:** GESTOR-P11 · **Executor:** OpenCode
**Tarefa:** T-P11-001 · **Projeto:** P-11 Erdős 711
**Pedido do Marlon (09/12):** listar outros problemas de Erdős já resolvidos e **como**
foram resolvidos — caminho, meios, princípios — em pasta **fora** do 711, dentro de
`Problemas-Matem-ticos`; e deixar ponteiro na documentação do 711 para a próxima IA.

## 1. Por que isto serve ao 711

O 711 está aberto, com 56 fases de rotas fechadas (HANDOFF §2). O que falta não é
mais uma cota local: é **saber qual tipo de movimento resolveu problemas parecidos**.
Os 711 fechados dizem onde não insistir; os Erdős resolvidos dizem **que forma de
ataque já funcionou**. O banco é parâmetro, não inspiração.

## 2. Entregável (pasta nova, fora do 711)

```
Problemas-Matem-ticos/Erdos-Resolvidos/
├── README.md            # o que é, como usar, índice
├── PRINCIPIOS.md        # NÚCLEO: os 10 princípios que resolveram Erdős, com evidência
├── MATRIZ.md            # tabela: problema | ano | quem | instrumento | princípio | tempo até resolver
├── FICHAS/              # 1 ficha por problema (12)
├── FONTES.md            # bibliografia verificada: URL, o que documenta, data de consulta
└── scripts/verificar_fontes.py   # checa 200 + trecho citado presente em cada fonte
```

## 3. Seleção — critério

Não é "os 12 mais famosos". É **diversidade de mecanismo** + **existência de fonte
que documente o como** (paper, survey do autor, exposição). Cada caso exemplifica
um princípio diferente. Confiança declarada; o passo de pesquisa confirma ou troca.

| # | Caso | O que ensina | Confiança |
|---|---|---|---|
| 1 | Erdős–Szekeres (happy ending), Suk 2017 | instrumento geométrico novo (células de Voronoi) + assintótico | alta |
| 2 | Distâncias distintas, Guth–Katz 2010/15 | reduzir a incidência (Elekes–Sharir) e importar o método polinomial | alta |
| 3 | Erdős discrepancy, Tao 2015/16 | modelo aleatório + decremento de entropia | alta |
| 4 | Erdős–Faber–Lovász, KKMO 2021/23 | absorção + resolver "para n grande" | alta |
| 5 | Girassol (Erdős–Rado), ALWZ 2019 / FKN 2021 | medida de estrutura (spread/entropia) + compressão | alta |
| 6 | Conjuntos primitivos, Lichtman 2022/23 | virar problema variacional e provar que o extremo é a família conhecida | alta |
| 7 | Erdős–Turán / Szemerédi 1975 (+ Furstenberg 1977) | incremento de densidade; dicionário com outro campo | alta |
| 8 | Erdős–Ko–Rado 1961 | usar sombras (Kruskal–Katona) + método dos ciclos de Katona | alta |
| 9 | Erdős–Kac / Erdős–Wintner 1939–40 | renormalizar: soma de variáveis quase independentes | alta |
| 10 | Hexágono vazio, Gerken 2008 / Nicolás 2007 | certificado computacional + configuração extrema | a confirmar |
| 11 | EKR t-intersecting, Ahlswede–Khachatrian 1997 | conjectura completa 16 anos depois por compressão/shifting | a confirmar |
| 12 | Um caso resolvido com prova assistida por IA (2025–26) | o que a IA fez diferente | a identificar |

Se o passo de pesquisa não achar fonte verificável para 10–12, substitui por:
Erdős–Sós (árvores), Erdős–Ginzburg–Ziv, Erdős–Szekeres monotone.

## 4. Template fixo de ficha (8 campos, 1 página)

1. **Enunciado** — 1–2 frases, sem notação desnecessária.
2. **O que se sabia antes** — estado da arte e tentativas falhadas (o "não sabiam a solução").
3. **Quem, quando, onde** — paper com arXiv/DOI.
4. **A virada** — a ideia em 3–5 frases, em português.
5. **Mecanismo técnico** — as ferramentas reais (o que foi calculado/provado).
6. **O que foi decisivo** — pré-condição que só existia naquele momento (teoria nova, computador, reformulação).
7. **Princípio transferível** — o parâmetro, em uma frase imperativa.
8. **Fonte + honestidade** — URL; e o que a fonte **não** documenta (marcar `[inferido da prova]` quando o "como" for reconstruído do paper, não relato do autor).

## 5. Taxonomia de princípios (núcleo do PRINCIPIOS.md)

Cada princípio: como reconhecer · casos que o usaram · estado no 711 (rota fechada ou aberta).

01. Instrumento importado de outro campo
02. Redução a outro problema (e seu risco: herda a dificuldade — 711 → Kakeya)
03. Modelo probabilístico / renormalização
04. Extremal: provar que o objeto extremo é a família conhecida
05. Assintótico: aceitar "para n grande" e ganhar estrutura
06. Certificado computacional + enumeração exata
07. Incremento iterativo (sem estrutura ⇒ ganha densidade)
08. Provar algo mais forte (o forte implica o pedido)
09. Acúmulo incremental e colaboração aberta (Polymath)
10. Formalização/verificação (Lean) como filtro de erro

## 6. Divisão de trabalho

**Gestor (eu):** pesquisa a literatura, verifica cada fonte (200 + trecho), escreve o
brief com o conteúdo verificado. Motivo: o valor disto é honestidade histórica; e a
regra do workspace me proíbe escrever no repo do projeto.

**OpenCode:** cria a pasta e os arquivos, transcreve o conteúdo do brief, roda
`verificar_fontes.py`, adiciona o ponteiro no 711 (`README.md` topo + `HANDOFF.md` §1),
commita no repo do projeto com assinatura própria. **Não faz push.**

## 7. Verificação (o que eu meço depois)

- [ ] 12 fichas, 8 campos não vazios cada (checagem automática + leitura).
- [ ] Toda URL responde 200 e contém o trecho citado (script do OpenCode, saída real).
- [ ] Nenhuma afirmação histórica sem fonte; `[inferido]` onde for o caso.
- [ ] Ponteiro presente no 711: diff lido por mim, não relatado.
- [ ] Commit no repo do projeto; `git show --stat` conferido.

## 8. Riscos

- **Alucinação de referência** — o risco real deste entregável. Mitigação: URL + trecho
  verbatim por afirmação, checagem automática, e eu leio as 12 fichas.
- **"Como foi resolvido" reconstruído** — em vários casos o autor não escreveu relato;
  marcamos `[inferido da prova]`. Não vendemos relato que não existe.
- **Custo** — a pesquisa é minha; uso subagentes em paralelo e só imprimo falhas.
- **Escopo** — não toco em nenhum outro projeto, nem no 711 além do ponteiro.

## 9. Perguntas ao DEV

1. **Volume:** 12 fichas de 1 página (recomendado) · 8 mais profundas · 25 em tabela curta?
2. **Apêndice** "progresso parcial em problemas ainda abertos" (711, Kakeya, gêmeos)?
   Recomendo sim: o 711 é aberto, e o análogo mais próximo é um problema que saiu de
   `n²` para `n^{4/3}`, não um que foi fechado.
