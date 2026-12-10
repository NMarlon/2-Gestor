# Casos de Erdős resolvidos — combinatória extremal

Dossiê de método. Data da coleta: 2026-12-09. Escopo: 4 problemas de Erdős com prova publicada,
lidos na fonte primária (fac-símile). Regra aplicada: só entra caso em que a fonte primária prova
o enunciado; progresso parcial não conta.

Correções ao briefing:
- O item "Erdős–Gallai (1959) sobre sequências de graus" está mal datado: 1959 é *On maximal paths
  and circuits of graphs* (Acta Math. Acad. Sci. Hungar. 10, 337–356; DOI 10.1007/BF02024498),
  teorema sobre caminhos/circuitos máximos. A caracterização de sequências gráficas é de **1960**,
  em húngaro, *Mat. Lapok* 11, 264–274.
- Erdős–Kleitman (diâmetro de famílias) foi descartado: não obtive texto da fonte primária
  (J. Combin. Theory 1 (1966) 209–214, DOI 10.1016/S0021-9800(66)80027-3, atrás de paywall).
  O que existe de acesso livre é secundário; não fecha o critério de status.

---

## Caso 1 — Erdős–Stone (1946)

**caso:** Erdős–Stone, estrutura de grafos com densidade acima de 1−1/(r−1)

**enunciado:** Para todo r ≥ 2 e todo ε > 0 existe n₀ tal que todo grafo com n ≥ n₀ vértices e mais de
(1/2 − 1/(2(r−1)) + ε)n² arestas contém r grupos de k vértices, dois a dois completamente ligados entre
grupos distintos, com k → ∞. Equivalentemente, ex(n,H) = (1 − 1/(χ(H)−1) + o(1))·C(n,2) para todo H
com χ(H) ≥ 3.

**antes:** Turán (1941) resolveu exatamente — e só — o caso H = K_k. Para H não completo, o número
extremal exato não é acessível e a obstrução é de outra ordem: se H é bipartido o problema é do tipo
Zarankiewicz/Kővári–Sós–Turán (só se sabe o(n²)). O próprio artigo diz que o teorema "arose originally
out of a topological problem" (trabalho de Stone sobre *connectedness and coherence*), isto é, a rota
não veio do método de Turán. Aberto de 1941 a 1946 (5 anos).

**quem_quando:** P. Erdős e A. H. Stone, 1946, *Bulletin of the American Mathematical Society* 52 (12),
1087–1091; DOI 10.1090/S0002-9904-1946-08715-7; recebido em 20 de março de 1946. Sem arXiv (1946).

**status_prova:** o artigo enuncia e demonstra o teorema na íntegra, e a prova termina com a contradição
fechada: "But this is absurd, since C ≤ 1/2(r−1) ≤ 1/4 ; and the theorem is proved." Além disso:
"The proof will go by induction over r. First we need a combinatorial lemma."

**virada:** Em vez de perseguir o número extremal exato, eles provam uma afirmação com folga ε e a tratam
como um problema de continuidade no parâmetro ε. Definem ε "admissível" se o teorema vale para ele,
tomam c = ínfimo dos admissíveis e supõem c > 0 para derivar contradição. A contradição é obtida
removendo iteradamente q(r−1) vértices (as classes já garantidas pela hipótese de indução em r−1),
contando as arestas que sobram e deixando n → ∞, o que força uma desigualdade em c que é impossível.
A folga ε é o que sobra de "espaço de manobra" para a indução não precisar ser exata.

**mecanismo:** (i) lema combinatório de interseções, provado por contagem dupla: N ≤ M'·C(p,k)/C(r,k)
para famílias de conjuntos de tamanho ≥ p com interseção comum grande; (ii) corolários quantitativos
M/N ≥ ((p−k+1)/n)^k e, com p ≥ εn e k ≤ ε√(ln n), M/N ≥ 1/n^{3/4}; (iii) indução em r; (iv) argumento
de ínfimo sobre "números admissíveis" com contagem de arestas do subgrafo remanescente; (v) iteração do
passo s = ⌈cn/((r−1)q)⌉ vezes; (vi) contraexemplo de justeza: união de r−1 K_{n/(r−1)} disjuntos.

**decisivo:** Turán ter deixado o caso das cliques fechado e exato, e Stone trazer da topologia o lema de
sistemas de conjuntos — o instrumento que faltava para contar vizinhanças comuns sem conhecer H.

**principio:** Se o valor exato é intratável, prove a versão com folga ε, mantenha ε como incógnita e
feche por indução no parâmetro inteiro mostrando que o ínfimo dos ε admissíveis é zero.

**principio_familia:** alvo-mais-forte

**confianca:** alta

**fontes:**
1. https://www.renyi.hu/~p_erdos/1946-08.pdf — PDF fac-símile (Bull. AMS 52, 1087–1091) —
   "The proof will go by induction over r. First we need a combinatorial lemma." — sustenta: método
   (indução + lema) e prova completa.
2. https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Stone_theorem — verbete enciclopédico —
   "The Erdős–Stone theorem extends this result to H = K_r(t), the complete r-partite graph with t
   vertices in each class" — sustenta: forma moderna K_r(t) e atribuição 1946.
3. https://mathweb.ucsd.edu/~jverstra/262A-Notes2.pdf — notas de curso (J. Verstraete, UCSD) —
   "For every r, m ≥ 1, π(T_r(m)) = 1 − 1/(r−1) = π(K_r)." — sustenta: leitura via densidade de Turán.

**nao_documentado:** o artigo afirma que o expoente k = (l_{r−1}(n))^{1/2} "can be considerably
improved" e chama de "plausible though unproved" que l_{r−1}(n) seja o melhor possível; não verifiquei
o estado atual dessa questão (quantitativa) em fonte primária. Não verifiquei reivindicação de
prioridade sobre o lema de interseções.

---

## Caso 2 — Erdős–Gallai (1960), sequências gráficas

**caso:** Erdős–Gallai, caracterização das sequências de graus de grafos simples

**enunciado:** Uma sequência não crescente d₁ ≥ … ≥ dₙ de inteiros não negativos é sequência de graus de
algum grafo simples em n vértices se, e somente se, Σdᵢ é par e, para todo k com 1 ≤ k ≤ n,
Σ_{i≤k} dᵢ ≤ k(k−1) + Σ_{i>k} min(dᵢ,k).

**antes:** O caso de multigrafos e o caso bipartido (formulado em matrizes, Gale–Ryser) já eram
conhecidos. Para grafos simples, Havel (1955) deu um **algoritmo** de decisão, mas nenhuma condição
necessária e suficiente explícita havia sido publicada — o próprio artigo registra isso. O obstáculo é
o termo k(k−1): as cotas de prefixo precisam acomodar arestas internas à parte de grau alto e arestas
que saem dela, e a comparação ingênua com o caso bipartido não fecha. Aberto de 1955 a 1960 (5 anos).

**quem_quando:** P. Erdős e T. Gallai, 1960, *Matematikai Lapok* 11, 264–274, em húngaro ("Gráfok előírt
fokú pontokkal", dedicado aos 50 anos de Turán). Sem DOI; fascículo digitalizado em real-j.mtak.hu/9390.
Fac-símile: https://www.renyi.hu/~p_erdos/1961-05.pdf.

**status_prova:** o teorema (1.2) enuncia a caracterização e a prova é distribuída explicitamente pelos
parágrafos seguintes: "E tétel bizonyítását a 2-5. paragrafusokban végezzük el." ("A prova deste teorema
é feita nos parágrafos 2 a 5".)

**virada:** Ler a sequência prescrita como um **fator** do grafo completo: os graus pedidos são rótulos
nos vértices de Kₙ e o grafo realizador é o subgrafo (fator) que respeita os rótulos. Com essa troca, a
necessidade das desigualdades vira contagem dupla — o lado esquerdo conta incidências entre os k vértices
de grau alto, o termo k(k−1) limita as arestas com as duas pontas no bloco alto, e Σmin(dᵢ,k) limita as
que têm exatamente uma ponta lá. A suficiência sai por indução sobre a soma dos graus, usando a ideia de
Havel: retira-se um grau, decrementa-se o bloco adequado, reordena-se, e a sequência menor é realizada
por hipótese; a aresta correspondente é recolocada.

**mecanismo:** (i) contagem dupla de incidências vértice-aresta no bloco dos k maiores graus;
(ii) troca de variáveis para somas de prefixo (sᵢ = a₁+…+aᵢ, rᵢ = sₙ − sᵢ), que reescreve a condição
(b) em formas equivalentes (b'), úteis na indução; (iii) indução sobre Σdᵢ com passo de Havel
(subtrair 1 de um grau e do último termo, remover zeros, reordenar); (iv) caso base trivial;
(v) o parágrafo 5 mostra que as condições decorrem do teorema de fatores de Tutte — segunda prova,
independente, do mesmo enunciado.

**decisivo:** O algoritmo guloso de Havel (1955) existir e o teorema de fatores de Tutte já estar
disponível: havia um mecanismo de redução e uma teoria de fundo, faltava a forma fechada das
desigualdades — que é exatamente o que a contagem dupla no bloco alto produz.

**principio:** Quando uma condição necessária é fácil de provar e a suficiente é o problema, reformule o
objeto como fator de um objeto canônico (aqui Kₙ) e feche por indução com um passo de troca que preserva
a viabilidade.

**principio_familia:** representacao

**confianca:** alta

**fontes:**
1. https://www.renyi.hu/~p_erdos/1961-05.pdf — PDF fac-símile (Mat. Lapok 11, 264–274) —
   "E tétel bizonyítását a 2-5. paragrafusokban végezzük el." — sustenta: prova completa do enunciado.
   (Acentuação restaurada: o PDF usa codificação de fonte antiga que o extrator devolve como "�".)
2. https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Gallai_theorem — verbete —
   "A sequence of non-negative integers d1≥⋯≥dn can be represented as the degree sequence of a finite
   simple graph on n vertices if and only if" — sustenta: enunciado e ano 1960.
3. https://mathworld.wolfram.com/Erdos-GallaiTheorem.html — referência técnica —
   "The Erdős-Gallai theorem gives a necessary and sufficient criterion for a finite sequence of
   nonnegative integers to be a graphic sequence." — sustenta: estatuto de caracterização.
4. https://real-j.mtak.hu/9390/ — arquivo da revista (MTA) — "Matematikai Lapok, 11 - 1960." —
   sustenta: volume e ano bibliográficos.

**nao_documentado:** o artigo é em húngaro e não localizei tradução publicada; a leitura do passo de
indução em §§2–4 foi feita sobre o fac-símile com OCR degradado, então a reconstrução do passo de troca
está marcada como **inferida da prova**. Não verifiquei se Erdős–Gallai tinham conhecimento do enunciado
de Gale–Ryser de 1957 no momento da redação (o artigo cita o caso bipartido apenas por referência).

---

## Caso 3 — Erdős–Pósa (1965), empacotamento de circuitos vs. transversal

**caso:** Erdős–Pósa, relação entre circuitos independentes e conjunto representante (feedback vertex set)

**enunciado:** Existem constantes absolutas c₁, c₂ tais que c₁·k·log k < r(k) < c₂·k·log k, onde r(k) é o
maior valor de R(G) (mínimo de vértices que tocam todo circuito) entre todos os grafos com no máximo k
circuitos disjuntos. Em particular, empacotamento e cobertura ficam a um fator Θ(log k).

**antes:** Dirac e Gallai perguntaram se existia **alguma** relação entre o número máximo de circuitos
disjuntos l(G) e o tamanho mínimo de um conjunto representante R(G); a desigualdade trivial é R ≥ l.
Bollobás (não publicado) provou r(1) = 3, com K₅ mostrando a justeza; r(2) não era conhecido. O próprio
artigo diz que "It is not immediately obvious that r(k) is finite". Aberto de ~1961–62 a 1965.

**quem_quando:** P. Erdős e L. Pósa, 1965, *Canadian Journal of Mathematics* 17, 347–352; DOI
10.4153/CJM-1965-035-8; recebido em 10 de janeiro de 1964. Sem arXiv.

**status_prova:** o teorema é enunciado com as duas cotas e provado nas duas direções no corpo do artigo:
"THEOREM. There are absolute constants c1 and c2 such that (1) c1 k log k < r(k) < c2 k log k."

**virada:** Fixa-se uma família máxima C₁,…,C_k de circuitos disjuntos — ela é o "esqueleto". Apagam-se as
**arestas** desses circuitos mas mantêm-se os **vértices**, que passam a ser "principais"; o resto é
"subsidiário". O problema vira: cobrir todos os caminhos principais (caminhos entre principais sem
principal no interior). Aí entra um teorema min-max de Gallai (τ ≤ 2ν para caminhos principais).
Os caminhos principais máximos, somados aos C_i, produzem um grafo G* de grau máximo 3, e um teorema
anterior dos próprios autores garante que grafo esparso com muitas arestas tem muitos circuitos
independentes — o que limita o número de caminhos principais a O(k log k). O resíduo (circuitos que tocam
um C_i em exatamente um vértice) é absorvido por um argumento de exclusividade: para cada i existe no
máximo um tal circuito, senão k+1 circuitos disjuntos contradiriam a maximalidade.

**mecanismo:** (i) família máxima de circuitos disjuntos + separação aresta/vértice (reter vértices,
remover arestas); (ii) teorema min-max de Gallai para caminhos principais, μ_min ≤ 2ν_max;
(iii) construção de subgrafo G* com grau máximo ≤ 3 (grafo esparso, m arestas, m+ν_max vértices);
(iv) teorema de Erdős–Pósa (1962): todo G(n, n+l) tem ≥ c₃·l/log l circuitos aresta-independentes, logo
ν_max ≤ c₄·k·log k; (v) conjunto representante final com ≤ 2c₄k log k + k vértices; (vi) para o limite
inferior, argumento probabilístico sobre G(n;100n) com dois lemas (toda metade de vértices induz ≥ 2n
arestas; menos de n circuitos curtos), apagando uma aresta de cada circuito curto para forçar cintura
grande e R(G') grande.

**decisivo:** Dois instrumentos importados estarem prontos no mesmo momento — o teorema max-min de Gallai
(1961) para caminhos e o teorema dos próprios autores (1962) sobre circuitos aresta-independentes em
grafos esparsos. Sem o primeiro não há como passar de "cobrir circuitos" para "cobrir caminhos"; sem o
segundo não há cota superior.

**principio:** Para converter empacotamento em cobertura, congele uma família máxima disjunta como
esqueleto, contraia-a em "vértices principais" e cubra o que sobra com um min-max importado; o resíduo
patológico deve ser absorvido por um argumento de exclusividade (no máximo um por índice).

**principio_familia:** localizar-excecao

**confianca:** alta

**fontes:**
1. https://www.renyi.hu/~p_erdos/1965-05.pdf — PDF fac-símile (Canad. J. Math. 17, 347–352) —
   "THEOREM. There are absolute constants C1 and c2 such that (1) c1 k log k < r(k) < c2 k log k." —
   sustenta: enunciado provado; e "Dirac and Gallai asked whether there is any relation between l(G)
   and R(G)" — sustenta: estado anterior.
2. https://doi.org/10.4153/CJM-1965-035-8 — registro DOI/Cambridge Core —
   "On Independent Circuits Contained in a Graph | Canadian Journal of Mathematics | Cambridge Core" —
   sustenta: veículo, volume e ano.
3. https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93P%C3%B3sa_theorem — verbete —
   "every graph either contains a collection of k vertex-disjoint cycles, or has a feedback vertex set
   of at most f(k) vertices" — sustenta: forma moderna e a propriedade de Erdős–Pósa.

**nao_documentado:** o artigo declara que "It would be easy to obtain explicit inequalities for c1 and c2,
but they would be very far from being best possible" — não calculei nem verifiquei valores explícitos.
Não verifiquei a literatura posterior sobre o limite exato de r(k)/ (k log k) (existência do limite
seguia aberta no artigo).

---

## Caso 4 — Erdős–Szekeres (1935), subseqüência monótona e cotas para polígono convexo

**caso:** Erdős–Szekeres, teorema da subsequência monótona (e a cota C(2k−4,k−2)+1 para k-gono convexo)

**enunciado:** Toda sequência de (r−1)(s−1)+1 números reais distintos contém subseqüência crescente de
comprimento r ou decrescente de comprimento s; e de n pontos em posição geral (sem três colineares)
sempre se extrai um k-gono convexo quando n ≥ C(2k−4,k−2)+1.

**antes:** Ramsey (1930) dava existência de N(n) para o k-gono convexo, mas sem cota utilizável; a
primeira prova do próprio artigo, via Ramsey, dá N astronômico (ordem 2^1000 para n = 5). O ponto de
partida foi a observação de Esther Klein (1933): 5 pontos em posição geral sempre contêm 4 formando
quadrilátero convexo. O que faltava era uma cota explícita e uma prova que não passasse por Ramsey.
Aberto de 1933 a 1935 (2 anos).

**quem_quando:** P. Erdős e G. Szekeres, 1935, *Compositio Mathematica* 2, 463–470; recebido em 7 de
dezembro de 1934. Digitalizado em Numdam (CM_1935__2__463_0); sem DOI original.

**status_prova:** o artigo enuncia o valor e prova a justeza: "It is not difficult to see, that this limit
is exact i.e. we can give (i−1)(k−1) points such that it is impossible to select out of them the desired
number of monotonously increasing or decreasing ordinates." E, para o caso convexo, fecha com a cota
"it is evident that [C(2k−4,k−2)+1] points always contain a convex k-gon".

**virada:** Primeiro troca-se a representação: escolhe-se uma reta que não é paralela nem perpendicular a
nenhuma reta determinada por dois pontos dados, ordenam-se os pontos pela projeção e passa-se a olhar as
**inclinações** dos segmentos consecutivos. "Estar em posição convexa" vira "as inclinações decrescem
monotonicamente" — geometria convertida em monotonicidade de uma sequência. Segundo, prova-se a cota por
indução com um passo de substituição: tomam-se f(i−1,k) pontos; se não há k decrescentes, há i−1
crescentes; substitui-se o **último** ponto desse bloco por outro, repetidamente, até esgotar os pontos —
cada substituição ou produz o bloco desejado ou preserva o bloco de i−1. Isso gera f(i,k−1) "pontos
terminais", e a comparação entre dois deles (inclinação maior ou menor) decide o caso. A recorrência
f(i,k) = f(i−1,k) + f(i,k−1) − 1 com f(i,1) = f(1,k) = 1 dá (i−1)(k−1)+1.

**mecanismo:** (i) projeção genérica + ordenação por abcissa; (ii) redução de convexidade a monotonicidade
de inclinações; (iii) indução dupla com passo de substituição do ponto terminal (o "último ponto" é o
portador da informação); (iv) recorrência aditiva com coeficientes binomiais, resolvida para f(i,k) e para
o caso convexo f₂(i,k); (v) construção extremal em blocos (i−1 grupos de tamanho k−1) provando a justeza;
(vi) limite inferior independente via lema de König do infinito (prova de existência sem cota).

**decisivo:** O lema de Klein (5 pontos → quadrilátero convexo) fornecer o "tijolo" indutivo, e a ideia de
ordenar por uma projeção genérica — sem ela, "convexidade" não é uma propriedade de sequência e a indução
não tem onde operar.

**principio:** Troque o objeto geométrico por uma sequência de rótulos (posição e inclinação): a
propriedade difícil vira monotonicidade, e a contagem de pares de comprimentos (maior crescente, maior
decrescente) fecha por indução/pigeonhole.

**principio_familia:** representacao

**confianca:** alta (para os dois teoremas provados no artigo)

**fontes:**
1. https://www.numdam.org/item/CM_1935__2__463_0.pdf — PDF fac-símile (Compositio Math. 2, 463–470) —
   "It is not difficult to see, that this limit is exact i.e. we can give (i-l)(k-1) points such that it
   is impossible to select out of them the desired number" — sustenta: valor exato e justeza.
2. https://www.numdam.org/item?id=CM_1935__2__463_0 — registro bibliográfico —
   "Compositio Mathematica, Tome 2 (1935) p. 463-470 ... A combinatorial problem in geometry Erdös, P. ;
   Szekeres, G." — sustenta: veículo, tomo, páginas.
3. https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Szekeres_theorem — verbete —
   "any sequence of distinct real numbers with length at least (r-1)(s-1)+1 contains a monotonically
   increasing subsequence of length r or a monotonically decreasing subsequence of length s" — sustenta:
   enunciado moderno.

**nao_documentado:** o artigo **conjectura** N₀(n) = 2^{n−2}+1 para o menor número que força k-gono
convexo; essa conjectura (Happy Ending) não está resolvida no artigo e não verifiquei seu estado atual em
fonte primária — não entra como caso resolvido. As cotas do artigo para o caso convexo são explícitas mas
não ótimas. Não localizei fonte primária para a prova moderna por rótulos (a_i,b_i) (pigeonhole), que é
reformulação posterior e aqui está marcada como **inferida**, não como conteúdo de 1935.

---

## Leitura transversal para o 711

| caso | movimento | o que se importa para cotas de cobertura |
|---|---|---|
| Erdős–Stone | folga ε + indução no parâmetro + ínfimo dos admissíveis | se a cota exata trava, prove a versão ε-folgada e feche por continuidade no parâmetro |
| Erdős–Gallai | necessidade por contagem dupla, suficiência por indução com troca | separar "contar" de "construir": a cota de prefixo é contagem dupla no bloco alto |
| Erdős–Pósa | esqueleto máximo + min-max importado + resíduo com exclusividade | empacotamento→cobertura com perda log; exceções absorvidas uma por índice |
| Erdős–Szekeres | projeção genérica, propriedade → monotonicidade | trocar representação até a propriedade virar ordenação contável |

Padrão comum aos quatro: nenhum deles ataca o objeto original. Stone troca o alvo (exato → ε-folgado),
Gallai troca o objeto (sequência → fator de Kₙ), Pósa troca o problema (circuitos → caminhos principais),
Szekeres troca a geometria (convexidade → monotonicidade).
