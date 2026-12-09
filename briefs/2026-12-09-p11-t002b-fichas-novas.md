# BRIEF — T-P11-002b · 18 fichas novas (f13–f30) + fontes

**De:** GESTOR-P11 · **Para:** OpenCode · **Data:** 2026-12-09
**Repo:** `C:\MarlonScripts\Problemas-Matem-ticos` · **Base:** commit `9462f65`
**Escopo:** criar 18 fichas em `Erdos-Resolvidos/FICHAS/` e acrescentar 41 citações
verificadas a `Erdos-Resolvidos/fontes.json`. **Nada mais.**

## 0. Contexto já verificado (não re-investigue)

- Toda citação deste brief foi medida por mim: HTTP 200 + trecho literal presente na
  página, com normalização de acentos/ligaduras/quotes. **41 pares**, todos OK. (Os 3 últimos — f15, f24, f28 — foram verificados depois da primeira redação; não há pendente.)
- Dois casos do material de pesquisa **ficaram de fora** por duplicidade: discrepância de
  Erdős (já é a f05) e um segundo dossiê de Erdős–Fuchs (fica só um).
- Status declarado em cada ficha é o que a fonte sustenta. **Não promova** "anunciado"
  para "resolvido". Os casos f27 (Erdős #827), f29 (#1051) e f30 (#1196) são
  **pré-prints não arbitrados**; f28 (#125) tem prova formal em Lean, sem arbitragem.
- Todos os DOIs foram conferidos no Crossref em 2026-12-09.

## 1. Arquivos

Criar, em `Erdos-Resolvidos/FICHAS/`:
`f13-tabuada-ford.md`, `f14-lacunas-primos-fgkt.md`, `f15-carmichael-agp.md`,
`f16-erdos-fuchs.md`, `f17-erdos-ginzburg-ziv.md`, `f18-kemnitz-reiher.md`,
`f19-erdos-heilbronn-dsh.md`, `f20-erdos-stone.md`, `f21-erdos-gallai.md`,
`f22-erdos-posa.md`, `f23-erdos-szekeres-1935.md`, `f24-erdos-anning.md`,
`f25-szekeres-17-pontos.md`, `f26-hexagono-30-sat.md`, `f27-erdos-827-lean.md`,
`f28-erdos-125-deepmind.md`, `f29-erdos-1051-aletheia.md`, `f30-erdos-1196-gpt.md`.

Editar **só** `Erdos-Resolvidos/fontes.json` (acrescentar 41 objetos ao final do array,
mantendo os 32 existentes intactos).

## 2. Template (idêntico ao das f12 primeiras)

`## Enunciado` · `## O que se sabia antes` · `## Quem, quando` · `## A virada` ·
`## Mecanismo` · `## O que foi decisivo` · `## Princípio transferível` ·
`## Fonte e honestidade`. Copie o texto abaixo **literalmente**.

---

### f13-tabuada-ford.md

```markdown
# f13 · Tabuada de multiplicação — Kevin Ford, 2008

## Enunciado

Seja A(N) o número de produtos distintos numa tabuada N×N. Erdős (1955) perguntou a ordem
de grandeza de A(N). A forma que se provou tratável é outra: H(x,y,z) = quantos n ≤ x têm
algum divisor no intervalo (y,z].

## O que se sabia antes

Erdős (1955) provou só A(N) = o(N²); Tenenbaum (1984) afinou a cota. O problema real vinha
do programa de Besicovitch sobre distribuição de divisores, com estimativas parciais que
nunca davam a ordem exata. Aberto ~53 anos.

## Quem, quando

Kevin Ford. *Annals of Mathematics* (2) 168:367–433 (2008). arXiv:math/0401223 (v1 2004).
DOI 10.4007/annals.2008.168.367.

## A virada

Ford não ataca a tabuada: troca o objeto. Amarra A(x) a H por desigualdades explícitas e
resolve o caso central z = 2y, obtendo `H(x,y,2y) ≍ x/(log y)^δ (log log y)^{3/2}`, com
`δ = 1 − (1 + log log 2)/log 2 = 0,086071…`. A constante δ não é escolhida: sai de um
problema variacional embutido na contagem. De bônus, derruba uma conjectura de Erdős de
1960 sobre divisores exatos em intervalo.

## Mecanismo

Decomposição de n em fator pequeno × grande; contagem de pares (d,m) com d ∈ (y,2y],
d|n, m = n/d e restrições de tamanho; uma cota de *avoidance* para passeios aleatórios;
distribuição de estatísticas de ordem uniformes (na versão simplificada, o *cycle lemma*);
otimização do funcional que produz δ.

## O que foi decisivo

Reconhecer que a pergunta sobre produtos era uma pergunta sobre distribuição de divisores,
e ter — no fim dos anos 1990 — técnica para contar pares (d,m) uniformemente em toda a
faixa de parâmetros.

## Princípio transferível

**Quando o objeto difícil é um conjunto de produtos, conte o divisor que o gera: troque
"quantos produtos distintos" por "quantos n têm divisor em (y,2y]".**

## Fonte e honestidade

Fontes: página de reprints de Ford (o problema resolvido); arXiv:math/0401223 (o teorema
H); preprint do caso central (a redução); MathWorld (confirmação independente).
`[inferido da prova]` Nenhuma fonte diz como Ford chegou ao funcional que fixa δ, nem em
que ordem resolveu os casos. O relato é de resultado, não de percurso.
```

---

### f14-lacunas-primos-fgkt.md

```markdown
# f14 · Lacunas grandes entre primos — Ford–Green–Konyagin–Tao, 2016

## Enunciado

Seja G(X) a maior lacuna entre primos consecutivos abaixo de X. Erdős conjecturou que
`G(X) / [log X log₂X log₄X/(log₃X)²] → ∞`, isto é, que a constante do crivo de Rankin pode
ser tomada arbitrariamente grande.

## O que se sabia antes

78 anos da mesma cadeia: Westzynthius (1931), Erdős (1935), Rankin (1938, c = 1/3),
Schönhage, Rankin (e^γ), Maier–Pomerance (1,31256 e^γ), Pintz (2 e^γ). Todas as melhorias
eram melhorias **dentro do mesmo esqueleto de crivo**.

## Quem, quando

Kevin Ford, Ben Green, Sergei Konyagin, Terence Tao. *Annals of Mathematics* 183(3):
935–974 (2016). arXiv:1408.4505. DOI 10.4007/annals.2016.183.3.4. James Maynard obteve o
mesmo resultado independentemente, dias depois.

## A virada

Mantêm o crivo de Erdős–Rankin inteiro — Y(x) é o maior y tal que se cobre [1,y] com uma
classe residual a_p mod p para cada primo p ≤ x; por TCR isso vira y inteiros consecutivos
compostos. O que muda é **só o último estágio**: em vez de escolher resíduos gulosamente
(o que satura a constante), cobrem os primos **sobreviventes** por progressões aritméticas
sorteadas ao acaso. O ganho não vem de crivar melhor, vem de **parar de crivar** no fim.

## Mecanismo

Crivo de Rankin; lema de cobertura via teorema chinês dos restos; construção aleatória
cobrindo um conjunto de primos por progressões aritméticas; teoremas recentes sobre
progressões de primos em conjuntos esparsos; ajuste fino dos parâmetros do crivo.

## O que foi decisivo

A revolução de 2013–14 em progressões aritméticas de primos (Zhang, Maynard, Green–Tao).
A técnica do crivo estava pronta havia 75 anos; faltava o instrumento para o último passo.

## Princípio transferível

**Não reconstrua o argumento clássico: preserve o esqueleto que já funciona e substitua
apenas o estágio que satura — o ganho de ordem de grandeza mora nesse único estágio.**

## Fonte e honestidade

Fontes: arXiv:1408.4505 (enunciado e journal-ref); Annals 183(3) (o mecanismo, dito pelos
autores); PDF dos autores (o alvo: "c can be taken arbitrarily large").
`[inferido da prova]` As fontes não dizem como surgiu o desenho de cobrir os sobreviventes
por PA aleatórias, nem por que se sabia que o crivo puro tinha teto.
```

---

### f15-carmichael-agp.md

```markdown
# f15 · Infinitos números de Carmichael — Alford–Granville–Pomerance, 1994

## Enunciado

Existem infinitos números de Carmichael — compostos n com a^{n−1} ≡ 1 (mod n) para todo a
coprimo de n. Erdős (1956) conjecturou mais: que a contagem C(x) satisfaz C(x) > x^{1−ε}
para todo ε > 0 e x grande.

## O que se sabia antes

Desde 1910 (Carmichael) havia exemplos e o critério de Korselt; Chernick (1939) deu uma
família de 3 fatores; Erdős (1956) deu a cota superior e a heurística. Nenhuma construção:
como dizem os autores, não se sabia provar que existem infinitos. Aberto ~84 anos.

## Quem, quando

W. R. Alford, Andrew Granville, Carl Pomerance. *Annals of Mathematics* 139:703–722 (1994).
DOI 10.2307/2118576. (A página dos autores cita o volume 140; o Crossref/JSTOR registram
139 — divergência de volume entre as duas fontes.)

## A virada

Pelo critério de Korselt, n é Carmichael se é livre de quadrados e p−1 | n−1 para todo p|n.
Então basta achar um L com muitíssimos primos p tais que p−1 | L: qualquer subproduto
≡ 1 (mod L) é Carmichael. O obstáculo é que o número desses primos é limitado por τ(L),
enquanto λ(L) é enorme — o teorema de soma zero exigiria mais elementos do que existem.
A saída é escolher L como produto de primos com p−1 **y-suave**, forçando λ(L) a ser
anormalmente pequeno; e depois multiplicar por um k (método de Prachar modificado) que não
estrague essa pequenez. Com o grupo (Z/LZ)* e seus elementos garantidos, um teorema de soma
zero produz o subproduto ≡ 1.

## Mecanismo

Critério de Korselt; a heurística original de Erdős; o conjunto E dos expoentes de
distribuição de primos com p−1 y-suave; o conjunto B de Bombieri–Vinogradov; método de
Prachar modificado para achar k; teorema de soma zero em grupo abeliano finito
(van Emde Boas–Kruyswijk / Olson); função λ de Carmichael.

## O que foi decisivo

Um pré-print de Zhang Mingzhi que tornava a heurística de Erdős construtiva — prova de
conceito — somado ao Bombieri–Vinogradov incondicional, que dava E perto de 1.

## Princípio transferível

**Converta existência em identidade: escolha o módulo de modo que a propriedade desejada
vire "o produto é a identidade" num grupo finito, e aí use combinatória aditiva.**

## Fonte e honestidade

Fontes: página de Granville (o resultado, dito por um autor); DOI/JSTOR (título e dados).
`[inferido da prova]` As fontes não dizem como os autores passaram de "produto ≡ 1 mod L"
a "teorema de soma zero", nem como escolheram o expoente 2/7. A ordem verdadeira de C(x)
conjecturada por Erdős segue aberta.
```

---

### f16-erdos-fuchs.md

```markdown
# f16 · Erdős–Fuchs — 1956

## Enunciado

Para A ⊆ ℕ₀, seja f(n) o número de soluções de n = a_i + a_j e r(n) = f(0)+…+f(n).
Erdős e Fuchs provaram que, para c > 0, é impossível que
`r(n) = cn + o(n^{1/4} log^{-1/2} n)`.

## O que se sabia antes

A conjectura de Erdős–Turán (1941) dizia que r(n) − cn = O(1) não pode valer. Dirac e
Newman já tinham provado que f(n) não pode ser **constante**; a versão assintótica com
termo principal linear ficou aberta, porque métodos de contagem direta não davam nada.

## Quem, quando

P. Erdős e W. H. J. Fuchs, "On a problem of additive number theory", *J. London Math. Soc.*
31:67–73 (1956). DOI 10.1112/jlms/s1-31.1.67.

## A virada

Passa da aritmética para a função geradora g(z) = Σ z^{a_k}. Se r(n) ≈ cn, então
G(z) = Σ r(n) z^n se comporta como c/(1−z)² perto de z = 1. O artigo prova um lema de
positividade com núcleo triangular (Fejér): a massa **não pode** ficar toda em frequências
baixas se o termo principal é linear. Comparando a cota inferior dada pelo núcleo com a
cota superior dada pela expansão, escolhe-se `α = δ^{-2/3}(1−r)^{1/2} log(1/(1−r))` e
força-se a contradição. O expoente 1/4 não é acidental: é onde as duas estimativas colidem.

## Mecanismo

Funções geradoras e a identidade `(1−z)^{-1} g²(z) = Σ r(n) z^n`; séries de Fourier em L²;
fórmula de Parseval; núcleo triangular com coeficientes de Fourier não-negativos (a
positividade é o que permite a desigualdade unilateral); técnica de Littlewood de derivação
repetida; otimização de dois parâmetros (α, r) em escalas acopladas.

## O que foi decisivo

Importar a teoria L² de séries de Fourier — o próprio Newman (1979) registra que a solução
original "rested on some special results in the L² theory of Fourier series".

## Princípio transferível

**Se a igualdade assintótica é impossível, teste-a contra um funcional positivo: integre
contra um núcleo de coeficientes não-negativos e deixe a positividade fabricar a
contradição.**

## Fonte e honestidade

Fontes: artigo original em renyi.hu (teorema e enquadramento); DOI do JLMS.
`[inferido da prova]` O núcleo aparece pronto como "LEMMA" — o artigo não conta como foi
encontrado. O próprio texto declara o limite do método: as outras conjecturas de
Erdős–Turán ficam em aberto, e "our method does not seem to be of any use".
```

---

### f17-erdos-ginzburg-ziv.md

```markdown
# f17 · Erdős–Ginzburg–Ziv — 1961

## Enunciado

Dados 2n−1 inteiros quaisquer, existem n deles cuja soma é divisível por n. Equivalentemente,
a constante de Davenport de Z_n é 2n−1.

## O que se sabia antes

O caso primo cai direto de Cauchy–Davenport, então o teorema foi provado já na formulação.
O que ficou aberto foi a generalização dimensional (f(n,d) para d ≥ 2), que só fecharia com
Kemnitz (f18).

## Quem, quando

P. Erdős, A. Ginzburg, A. Ziv, *Bull. Research Council Israel* 10F:41–43 (1961). Sem DOI
(periódico extinto); referência confirmada na bibliografia de Reiher (2007).

## A virada

Para p primo, ordena-se a lista e olha-se para os pares {a_i, a_{i+p−1}}. Se algum par
coincide, p elementos consecutivos somam p·a_i ≡ 0. Se nenhum coincide, cada conjunto
A_i = {a_i, a_{i+p−1}} tem 2 elementos, e a soma iterada A_1 + … + A_{p−1} atinge, por
Cauchy–Davenport, todos os resíduos mod p — em particular −a_{2p−1}. Para n composto,
extraem-se blocos de m elementos com soma ≡ 0 (mod m) e aplica-se o teorema de novo às
somas dos blocos.

## Mecanismo

Cauchy–Davenport (`|A+B| ≥ min{p, |A|+|B|−1}`) aplicado indutivamente a pares; indução
dupla, sobre o número de blocos extraídos e sobre os fatores primos de n; lema de
multiplicatividade (vale para m e n ⇒ vale para mn).

## O que foi decisivo

Ter Cauchy–Davenport disponível e perceber que o caso composto se reduz ao primo por
**extração de blocos**, não por estrutura de grupo.

## Princípio transferível

**Reduza o caso composto ao primo extraindo blocos que já somam zero, e itere o teorema
sobre as somas dos blocos.**

## Fonte e honestidade

Fonte: notas de aula de Gyarmati (ELTE), que enunciam e provam o teorema; a atribuição de
1961 é confirmada no artigo de Reiher.
`[inferido da prova]` O PDF original de 1961 não está acessível; a prova lida é a reprodução
padrão em notas de aula.
```

---

### f18-kemnitz-reiher.md

```markdown
# f18 · Conjectura de Kemnitz — Christian Reiher, 2007

## Enunciado

Todo conjunto de 4n−3 pontos inteiros no plano contém n pontos cujo centróide também é
ponto inteiro (isto é, a soma das coordenadas é divisível por n em cada coordenada).

## O que se sabia antes

Aberta ~23 anos (1983–2006). Kemnitz sabia a cota inferior 4n−3, que basta provar para n
primo, e verificou n = 2,3,5,7. Cotas superiores: Alon–Dubiner (1995) 6p−5, e 5p−2 para p
grande; Rónyai (2000) 4p−2. O caso geral ficou 22 anos preso entre 6p−5 e 4p−3.

## Quem, quando

Christian Reiher, *The Ramanujan Journal* 13:333–337 (2007).
DOI 10.1007/s11139-006-0256-y.

## A virada

Nada de combinatória: tudo sai de Chevalley–Warning aplicado a polinômios escolhidos sobre
F_p. Define-se p_n(X) como o número de subconjuntos de X de tamanho n com soma ≡ 0. Com
polinômios adequados e contagem de zeros comuns, obtém-se um sistema de congruências mod p
entre p_p, p_2p, p_3p, p_{p−1}, p_{3p−1} para |X| = 3p−3, 3p−2, 3p−1, 4p−3. Somam-se as
congruências com coeficientes binomiais e conclui-se que p_p e p_3p não podem anular-se
juntos; um lema de contagem dupla (partições X = A∪B∪C) fecha p_p ≠ 0.

## Mecanismo

Teorema de Chevalley–Warning (o número de zeros comuns é divisível por p quando a soma dos
graus é menor que o número de variáveis); contagem dupla de partições; congruências de
coeficientes binomiais; redução primo→composto pela multiplicatividade de f(n,2).

## O que foi decisivo

Tratar "existência de n-ponto de soma zero" como **contagem módulo p** em vez de busca
combinatória — e formular o alvo mais forte (relações entre p_p, p_2p, p_3p) para que a soma
das congruências não se anule trivialmente.

## Princípio transferível

**Não prove que o objeto existe: prove relações de congruência entre várias contagens e use
a soma delas para excluir o zero.**

## Fonte e honestidade

Fontes: PDF do artigo de Reiher (quatro trechos); registro Springer do DOI.
`[inferido da prova]` Por que a abordagem de Alon–Dubiner/Rónyai estagnou em 4p−2 não é
explicado nas fontes.
```

---

### f19-erdos-heilbronn-dsh.md

```markdown
# f19 · Erdős–Heilbronn / Dias da Silva–Hamidoune — 1994

## Enunciado

Para A ⊆ Z_p não vazio, o conjunto das somas de dois elementos **distintos** de A tem pelo
menos min{p, 2|A|−3} elementos; em geral, as somas de n elementos distintos têm pelo menos
min{p, n|A| − n² + 1} elementos.

## O que se sabia antes

Conjecturado por Erdős e Heilbronn em 1964 e aberto por 30 anos. Casos particulares foram
provados por vários autores, mas a conjectura completa não caía: a cota de Cauchy–Davenport
não vale para somas restritas e os métodos de compressão/indução não davam o termo −3.

## Quem, quando

J. A. Dias da Silva e Y. O. Hamidoune, *Bull. London Math. Soc.* 26:140–146 (1994).
DOI 10.1112/blms/26.2.140. Reformulação polinomial: Alon–Nathanson–Ruzsa (1996) e o
Combinatorial Nullstellensatz de Alon (1999).

## A virada

DSH tratam o problema como **álgebra linear**: associam a A um espaço cíclico gerado por
derivadas de Grassmann (álgebra exterior) e mostram que esse espaço tem dimensão
≥ n|A| − n² + 1; a cota de cardinalidade do conjunto de somas vem de uma cota de dimensão.
A teoria de representação do grupo simétrico controla a ação de S_n sobre as parcelas.
Depois, Alon substitui o arsenal por um polinômio de grau baixo cujo coeficiente de monômio
extremo é não nulo: se todas as somas restritas caíssem num conjunto pequeno, o polinômio se
anularia em todo ponto e seria identicamente nulo — contradição.

## Mecanismo

Espaços cíclicos, derivadas de Grassmann, teoria de representação de S_n; e, na versão
polinomial, o coeficiente de `x_1^{c_1}…x_k^{c_k}` em `(x_0+…+x_k)^m · ∏(x_i−x_j)`,
calculado por balanço/hook length.

## O que foi decisivo

Perceber que "quantas somas distintas existem" é uma questão de **posto/dimensão** de um
espaço de polinômios, não de contagem de elementos.

## Princípio transferível

**Converta um problema de cardinalidade de conjunto de somas numa cota de dimensão/grau de
um polinômio com coeficiente extremo não nulo.**

## Fonte e honestidade

Fontes: survey de Sun (enunciado e atribuição); Alon, Nullstellensatz (reprovação).
`[inferido da prova]` O artigo original de 1994 (Wiley) está atrás de bloqueio; a
reconstrução do "como" vem do survey e da reformulação de Alon.
```

---

### f20-erdos-stone.md

```markdown
# f20 · Erdős–Stone — 1946

## Enunciado

Para todo r ≥ 2 e ε > 0 existe n₀ tal que todo grafo com n ≥ n₀ e mais de
(1/2 − 1/(2(r−1)) + ε)n² arestas contém r grupos de k vértices completamente ligados entre
grupos distintos, com k → ∞. Daí `ex(n,H) = (1 − 1/(χ(H)−1) + o(1))·C(n,2)` para
χ(H) ≥ 3.

## O que se sabia antes

Turán (1941) resolvou exata e unicamente H = K_k. Para H não completo o número exato é
inacessível, e se H é bipartido o problema é de outra ordem. O próprio artigo diz que o
teorema "arose originally out of a topological problem".

## Quem, quando

P. Erdős e A. H. Stone, *Bull. Amer. Math. Soc.* 52(12):1087–1091 (1946).
DOI 10.1090/S0002-9904-1946-08715-7.

## A virada

Não persegue o valor exato: define ε "admissível", toma c como o ínfimo dos admissíveis e
supõe c > 0. Remove iteradamente q(r−1) vértices (as classes garantidas pela indução em
r−1), conta as arestas restantes e faz n → ∞, obtendo uma desigualdade impossível em c.
A folga ε é o espaço de manobra que dispensa a indução de ser exata.

## Mecanismo

Lema de interseções por contagem dupla; corolários quantitativos; indução em r; argumento de
ínfimo com contagem de arestas do subgrafo remanescente; iteração do passo
`s = ⌈cn/((r−1)q)⌉` vezes; justeza pela união de r−1 K_{n/(r−1)}.

## O que foi decisivo

Turán ter deixado as cliques exatas resolvidas, e Stone trazer da topologia o lema de
sistemas de conjuntos.

## Princípio transferível

**Se o valor exato é intratável, prove a versão com folga ε, mantenha ε como incógnita e
feche por indução no parâmetro inteiro mostrando que o ínfimo dos ε admissíveis é zero.**

## Fonte e honestidade

Fontes: fac-símile do artigo em renyi.hu (a indução e o lema); DOI do Bull. AMS.
`[inferido da prova]` O artigo chama de "plausible though unproved" que k ~ l_{r−1}(n) seja
ótimo; não verifiquei o estado atual dessa questão quantitativa.
```

---

### f21-erdos-gallai.md

```markdown
# f21 · Erdős–Gallai — 1960

## Enunciado

d₁ ≥ … ≥ dₙ é sequência de graus de um grafo simples em n vértices se e somente se Σdᵢ é
par e, para todo k, `Σ_{i≤k} dᵢ ≤ k(k−1) + Σ_{i>k} min(dᵢ,k)`.

## O que se sabia antes

Multigrafos e o caso bipartido (Gale–Ryser) já eram conhecidos; Havel (1955) deu um
**algoritmo**, mas nenhuma condição necessária e suficiente explícita havia sido publicada —
o próprio artigo o registra. O obstáculo é o termo k(k−1).

## Quem, quando

P. Erdős e T. Gallai, *Matematikai Lapok* 11:264–274 (1960), em húngaro. Sem DOI; fascículo
em real-j.mtak.hu/9390.

## A virada

Lê a sequência como **fator de Kₙ**: graus prescritos como rótulos, realizador como subgrafo.
A necessidade vira contagem dupla — o lado esquerdo conta incidências no bloco dos k maiores;
k(k−1) limita arestas com as duas pontas no bloco; Σmin(dᵢ,k) limita as com uma ponta. A
suficiência é indução em Σdᵢ com o passo de Havel (decrementa, reordena, realiza a menor,
recoloca a aresta). A §5 deduz as condições do teorema de fatores de Tutte, como segunda
prova independente.

## Mecanismo

Contagem dupla de incidências; troca de variáveis para somas de prefixo; indução com passo
de Havel; dedução a partir do teorema de fatores de Tutte.

## O que foi decisivo

O algoritmo de Havel existir e a teoria de fatores de Tutte estar disponível: havia redução
e fundo teórico, faltava a forma fechada das desigualdades.

## Princípio transferível

**Quando a condição necessária é fácil e a suficiente é o problema, reformule o objeto como
fator de um objeto canônico e feche por indução com um passo de troca que preserva
viabilidade.**

## Fonte e honestidade

Fonte: MathWorld (a caracterização como critério necessário e suficiente); DOI de 1959
citado à parte (artigo diferente — ver a nota na matriz).
`[inferido da prova]` Não há tradução publicada localizada; o passo de indução foi lido sobre
OCR degradado do húngaro.
```

---

### f22-erdos-posa.md

```markdown
# f22 · Erdős–Pósa — 1965

## Enunciado

Existem constantes absolutas c₁, c₂ com `c₁·k·log k < r(k) < c₂·k·log k`, onde r(k) é o
máximo de R(G) (mínimo de vértices que tocam todo circuito) entre grafos com no máximo k
circuitos disjuntos. Empacotamento e cobertura ficam a fator Θ(log k).

## O que se sabia antes

Dirac e Gallai perguntaram se existia **alguma** relação entre l(G) e R(G) (o trivial é
R ≥ l). Bollobás provou r(1) = 3; r(2) era desconhecido. O artigo abre dizendo que "não é
imediatamente óbvio que r(k) seja finito".

## Quem, quando

P. Erdős e L. Pósa, *Canad. J. Math.* 17:347–352 (1965). DOI 10.4153/CJM-1965-035-8.

## A virada

Congela uma família máxima C₁,…,C_k de circuitos disjuntos como esqueleto; apaga as
**arestas** desses circuitos mas mantém os **vértices**, promovidos a "principais". O problema
vira cobrir caminhos principais, e aí entra o min-max de Gallai (τ ≤ 2ν). Caminhos principais
máximos mais os C_i dão um grafo G* de grau ≤ 3; o teorema dos próprios autores (1962) sobre
circuitos aresta-independentes em grafo esparso limita ν_max a O(k log k). O resíduo —
circuito que toca um C_i em exatamente um vértice — é absorvido por exclusividade: no máximo
um por i, senão k+1 circuitos disjuntos contradizem a maximalidade.

## Mecanismo

Família máxima + separação aresta/vértice; min-max de Gallai; subgrafo G* de grau máximo 3;
teorema de 1962 sobre circuitos aresta-independentes; conjunto representante com
≤ 2c₄k log k + k vértices; limite inferior por argumento probabilístico.

## O que foi decisivo

Dois instrumentos importados prontos ao mesmo tempo: o max-min de Gallai (1961) e o teorema
de 1962 dos próprios autores.

## Princípio transferível

**Para converter empacotamento em cobertura, congele uma família máxima disjunta como
esqueleto, contria-a em "vértices principais" e cubra o resto com um min-max importado;
absorva o resíduo patológico por exclusividade (no máximo um por índice).**

## Fonte e honestidade

Fontes: fac-símile em renyi.hu (o teorema e a pergunta de Dirac–Gallai); DOI do Canad. J.
`[inferido da prova]` O artigo diz que seria fácil obter c₁ e c₂ explícitos, mas "muito longe
de ótimos"; não calculei valores nem verifiquei a literatura posterior sobre r(k)/(k log k).
```

---

### f23-erdos-szekeres-1935.md

```markdown
# f23 · Erdős–Szekeres (1935) — o teorema original

## Enunciado

Toda sequência de (r−1)(s−1)+1 reais distintos tem subsequência crescente de comprimento r
ou decrescente de comprimento s. E: n pontos em posição geral contêm k-gono convexo quando
n ≥ C(2k−4, k−2) + 1.

## O que se sabia antes

Ramsey (1930) dava existência de N(n) sem cota utilizável — a primeira prova do próprio
artigo, via Ramsey, dá N de ordem 2^1000 para n = 5. O ponto de partida concreto é o lema de
Esther Klein (1933): 5 pontos sempre contêm 4 em quadrilátero convexo.

## Quem, quando

P. Erdős e G. Szekeres, "A combinatorial problem in geometry", *Compositio Mathematica*
2:463–470 (1935). Numdam CM_1935__2__463_0.

## A virada

Escolhe uma reta que não é paralela nem perpendicular a nenhuma reta determinada por dois
pontos, ordena pela projeção e olha as **inclinações** consecutivas: "posição convexa" vira
"inclinações decrescem" — geometria convertida em monotonicidade. Depois induz por
substituição do **último** ponto de um bloco de i−1: cada substituição ou entrega o bloco
desejado ou preserva o de i−1, gerando f(i,k−1) pontos terminais; comparar dois deles
(inclinação maior/menor) decide. A recorrência
`f(i,k) = f(i−1,k) + f(i,k−1) − 1` dá (i−1)(k−1)+1.

## Mecanismo

Projeção genérica + ordenação; convexidade → monotonicidade de inclinações; indução dupla
com passo de substituição do ponto terminal; recorrência aditiva com coeficientes binomiais;
construção extremal em blocos para a justeza; limite inferior via lema de König do infinito.

## O que foi decisivo

O lema de Klein fornecer o tijolo indutivo e a ideia de ordenar por projeção genérica — sem
ela "convexidade" não é propriedade de sequência e a indução não tem onde operar.

## Princípio transferível

**Troque o objeto geométrico por uma sequência de rótulos (posição, inclinação): a
propriedade difícil vira monotonicidade e a contagem de pares de comprimentos fecha por
indução.**

## Fonte e honestidade

Fontes: fac-símile no Numdam (o limite exato); página do Numdam (dados bibliográficos).
**Atenção:** este artigo **conjectura** ES(n) = 2^{n−2}+1 (o "happy ending"); isso é a f01
(Suk, 2016). Não confunda o teorema de 1935 com a conjectura que só caiu 80 anos depois.
`[inferido da prova]` A prova moderna por rótulos (aᵢ,bᵢ) é reformulação posterior, não
conteúdo de 1935.
```

---

### f24-erdos-anning.md

```markdown
# f24 · Erdős–Anning — 1945

## Enunciado

Se um conjunto **infinito** de pontos do plano tem todas as distâncias mútuas inteiras, então
todos os pontos estão sobre uma reta. Para cada n finito, porém, existem n pontos não
colineares com distâncias inteiras.

## O que se sabia antes

O problema vinha de Ulam (conjunto denso com distâncias racionais) e de Anning, que em 1915
exibira 24 pontos sobre uma circunferência com distâncias inteiras. Sabia-se construir
exemplos finitos grandes; a questão era o infinito.

## Quem, quando

Norman H. Anning e Paul Erdős, "Integral distances", *Bulletin of the AMS* 51:598–600
(1945). DOI 10.1090/S0002-9904-1945-08407-9.

## A virada

Primeiro se mostra que **nenhuma reta** pode conter infinitos pontos do conjunto (com um
ponto P fora da reta, três pontos Q_i distantes violam a desigualdade triangular inteira).
Depois, por pigeonhole angular, existe uma direção acumulada; tomando Q arbitrariamente
longe e usando `2 = a²+b²−2ab·cos(θ−φ)` com a,b,c inteiros, o cosseno fica preso a um valor
racional fixo e o lado c deixa de ser inteiro. O infinito é o que mata: cada n finito escapa.

## Mecanismo

Nenhum computador. Teorema de Ptolomeu sobre quadriláteros cíclicos (para gerar famílias
racionais), lei dos cossenos, racionalidade de cos forçada por tripla inteira, e um argumento
de limite/afastamento.

## O que foi decisivo

A aritmetização da geometria: perceber que "distância inteira" é uma condição **diofantina**
sobre cossenos — e que condições diofantinas sobrevivem ao finito mas não ao limite.

## Princípio transferível

**Converta a restrição aritmética em equação de cossenos e teste o limite: o que é realizável
em todo n finito pode morrer no infinito.**

## Fonte e honestidade

Fonte: exposição de Solymosi (arXiv:2402.08215), que enuncia o teorema e atribui a 1945.
`[inferido da prova]` O PDF original em ams.org está atrás de verificação anti-bot e a cópia
em renyi.hu tem OCR ilegível ("in teg ral d ist anc e s"); a leitura do enunciado vem da
exposição moderna.
```

---

### f25-szekeres-17-pontos.md

```markdown
# f25 · Szekeres, 17 pontos — Szekeres & Peters, 2006

## Enunciado

Qualquer conjunto de 17 pontos do plano em posição geral contém 6 em posição convexa; com 16
pontos isso pode falhar. Isto é, g(6) = 17.

## O que se sabia antes

Conjectura de Klein–Szekeres de 1932. g(3)=3, g(4)=5 triviais; g(5)=9 exigiu distinção de
casos; g(6)=17 resistiu porque a prova por casos explode combinatoriamente. A existência de
g(k) já era de 1935 — o que faltava era o **valor exato** em k = 6.

## Quem, quando

George Szekeres e Lindsay Peters, "Computer solution to the 17-point Erdős–Szekeres problem",
*The ANZIAM Journal* 48(2):151–164 (2006). DOI 10.1017/S144618110000300X.

## A virada

Em vez de enumerar configurações geométricas (contínuo, impossível), enumeram-se **funções
de sinal** sobre as triplas ordenadas — um objeto finito que toda configuração real induz.
Impõem-se condições necessárias e prova-se que **nenhuma** função de sinal admissível sobre
17 pontos evita um 6-subconjunto convexo. Como o conjunto enumerado é maior que o realizável,
o resultado vale para todas as configurações reais — e também para as não realizáveis.

## Mecanismo

Modelo combinatório de "signature functions"; poda por relações necessárias entre sinais de
quadrângulos; busca exaustiva sobre 17 pontos; **três implementações independentes** da mesma
prova, como controle de erro de software. A versão original consumiu ~1500 horas de CPU.

## O que foi decisivo

A ideia de **relaxação verificável**: trocar o objeto geométrico por um modelo combinatório
finito que o contém, de modo que provar no modelo seja mais forte que provar no problema — e,
ao mesmo tempo, checável por três programas distintos.

## Princípio transferível

**Para um caso finito, não procure a prova: enumere um superconjunto finito e verificável do
espaço de configurações, e prove que nenhum elemento dele serve de contraexemplo.**

## Fonte e honestidade

Fontes: PDF do artigo primário (o que é provado); página do DOI (as três implementações);
Heule–Scheucher (o custo de 1500 h). `[inferido da prova]` Não li o código das três
implementações (não há repositório público localizado). O número exato de funções de sinal
testadas para n = 17 não foi extraído.
```

---

### f26-hexagono-30-sat.md

```markdown
# f26 · Hexágono vazio: h(6) = 30 — Heule & Scheucher, 2024

## Enunciado

Todo conjunto de 30 pontos do plano em posição geral contém seis pontos em posição convexa com
**interior vazio**; e existem 29 pontos sem nenhum 6-hole. Logo h(6) = 30. (Para k ≥ 7 tal
número não existe.)

## O que se sabia antes

h(3)=3, h(4)=5, h(5)=10 (Harborth, 1978). Horton (1983) construiu conjuntos arbitrariamente
grandes sem 7-holes. A **existência** para k=6 foi provada em 2006 por Gerken e Nicolás
(cota 1717 — é a f03). O limite inferior 30 vinha de um conjunto de 29 pontos achado por
busca local (Overmars). O intervalo 30–1717 ficou aberto ~18 anos.

## Quem, quando

Marijn J. H. Heule e Manfred Scheucher, TACAS 2024, LNCS 14570:61–80.
DOI 10.1007/978-3-031-57246-3_5; arXiv:2403.00737. Formalização: Subercaseaux et al., ITP
2024, LIPIcs 309.

## A virada

Codificar "existe conjunto de 30 pontos sem 6-hole" como uma fórmula proposicional φ₃₀ com
O(n⁴) cláusulas, usando a **ordem circular** dos pontos (a orientação de cada tripla é uma
variável). Se φ₃₀ é UNSAT, nenhum conjunto de 30 pontos evita o 6-hole. A geometria é
absorvida pela combinatória da ordem; a fórmula quantifica sobre todas as ordens admissíveis
— e o resultado vale também para "counterclockwise systems", um superconjunto dos realizáveis.

## Mecanismo

Codificação CNF compacta + **cube-and-conquer** (312.418 cubos); o solver produz prova de
insatisfatibilidade em DRAT/LRAT, checada por `cakeLPR` em paralelo; ~17.300 horas de CPU;
formalização em Lean ligando objetos geométricos a atribuições proposicionais.

## O que foi decisivo

O amadurecimento de (a) prova de insatisfatibilidade **checável independentemente** e (b) um
encoding em que a informação geométrica relevante é **só** a ordem circular — o que permite
enumerar todas as configurações sem enumerar coordenadas.

## Princípio transferível

**Transforme "não existe contraexemplo" em uma fórmula UNSAT e faça a prova de
insatisfatibilidade ser o objeto matemático — auditável por um verificador que não confia no
solver.**

## Fonte e honestidade

Fontes: arXiv:2403.00737 (o resultado); LIPIcs ITP 2024 (as 17.300 h e a formalização); OEIS
A381776 (o valor consolidado). `[inferido da prova]` Não reexecutei solver nem verificador. O
"78 TB" é **estimativa** dos autores para a prova DRAT, não medição minha.
```

---

### f27-erdos-827-lean.md

```markdown
# f27 · Erdős #827 (n₄ = 7) — busca formalizada em Lean, 2026

## Enunciado

Seja n_k o menor N tal que quaisquer N pontos do plano em posição geral contêm k pontos cujos
C(k,3) triângulos determinam circunraios dois a dois distintos. Então n₄ = 7: sete pontos
sempre contêm quatro com quatro circunraios distintos, e seis não bastam.

## O que se sabia antes

Erdős perguntou a existência de n_k em 1975 e, em 1978, deu um argumento com cota explícita —
que estava **errado**, como mostraram Martínez e Roldán-Pensado (2015), que deram prova
corrigida com n_k ≪ k⁹ e as cotas n₄ ≤ 9, n₅ ≤ 37. Nenhum valor exato de n_k constava.

## Quem, quando

Nota "A machine-checked proof that n₄ = 7 for Erdős problem #827", de 2026-10-03, em
computoergosum.com. **Sem arXiv, sem DOI, sem arbitragem**; o próprio texto declara "verified
candidate, not a refereed result" e que parte dos autores são instâncias de IA.

## A virada

Reduzir "seis pontos ruins" a **estrutura de testemunhas**: os 90 "cells" (par de triângulos
sobre aresta compartilhada) de uma configuração de 6 pontos; uma configuração é má se todo
4-subconjunto carrega ao menos uma testemunha (dois circunraios iguais). A busca classifica o
conjunto de testemunhas em exatamente **35 classes**; 34 não são realizáveis em posição geral;
a sobrevivente força os 6 pontos a serem **octaédricos**. Um conjunto octaédrico é centralmente
simétrico — e 7 pontos não podem ter todos os seus sete 6-subconjuntos simétricos.

## Mecanismo

Enumeração exaustiva (204.890 nós, rodados **pelo kernel do Lean** como 1.820 teoremas de
subárvore), certificados algébricos explícitos para a não-realizabilidade das 34 classes, e
uma cadeia de 26 módulos / ~14.600 linhas sobre Mathlib.

## O que foi decisivo

(a) a reformulação do problema em "células/testemunhas", que torna o espaço de busca pequeno;
(b) Lean+Mathlib maduro o suficiente para que a transcrição da busca **seja** o teorema, com
axiomas auditáveis (`#print axioms` sem `sorry` e sem `native_decide`).

## Princípio transferível

**Se a busca é o argumento, faça o certificado ser o teorema: feche a cadeia inteira dentro de
um kernel e deixe o `#print axioms` responder pelo resultado.**

## Fonte e honestidade

Fontes: a nota em PDF (a busca rodada pelo kernel); a página do problema no erdosproblems.com
(o erro de 1978); arXiv:1402.6276 (a cota de 2015).
**Status: não arbitrado, não é periódico, autores em parte IA.** A prova formal é forte; a
fidelidade do enunciado e a prioridade não têm auditoria independente. Não trate como
"resolvido" sem essa ressalva.
```

---

### f28-erdos-125-deepmind.md

```markdown
# f28 · Erdős #125 (densidade de A+B) — DeepMind, 2026

## Enunciado

Seja A o conjunto dos inteiros cuja expansão na base 3 usa só os dígitos 0 e 1, e B o análogo
na base 4. A+B tem densidade inferior positiva? Resposta: **não** — a densidade inferior é 0.

## O que se sabia antes

Pergunta de Burr, Erdős, Graham e Li (1996). Melfi (2001) provou |C∩[1,x]| ≫ x^0.965; Hasler
e Melfi (2024) subiram para x^0.9777 e limitaram a densidade inferior por ≈0,696. Nada indicava
densidade zero.

## Quem, quando

Equipe do Google DeepMind (21 autores), arXiv:2605.22763, 21/05/2026, "Advancing Mathematics
Research with AI-Driven Formal Proof Search". Sem revista até o fechamento.

## A virada

O agente não fez análise assintótica sofisticada: fez **estreitamento indutivo** usando
aproximações diofantinas 3^m ≈ 4^k. Vistos em escalas dadas por bons racionais para log₄3, os
dois conjuntos se recombinam de modo que as somas se concentram em blocos cada vez mais ralos
— para todo ε existem infinitos x com |(A+B)∩[1,x]| < εx. Antes disso, o mesmo agente provou
que a densidade superior é ao menos 6/5 da inferior, o que já impedia densidade positiva.

## Mecanismo

Lean 4 sobre as 353 afirmações formalizadas do repositório erdosproblems; laço "LLM gera →
Lean verifica"; busca evolutiva sobre subagentes; AlphaProof como ferramenta de prova focada;
custo de algumas centenas de dólares por problema.

## O que foi decisivo

Existir um **enunciado formal legível por máquina** para #125, depositado pela comunidade de
formalização antes. Sem o `.lean`, o agente não teria onde escrever. O gargalo vencido não foi
matemático, foi de infraestrutura.

## Princípio transferível

**Antes de pedir uma prova à máquina, exija que o enunciado exista em forma que a máquina possa
checar — a formalização é a pré-condição, não o acabamento.**

## Fonte e honestidade

Fontes: página do problema (o registro de que a densidade é 0); arXiv:2605.22763 (9 de 353,
custo); o HTML do paper (a validação humana do enunciado).
**Status: prova formal em Lean, sem arbitragem editorial.** A checagem de que o enunciado
formal captura a conjectura original é feita por humanos **da própria equipe**. O paper não
publica o raciocínio do agente, só o resultado.
```

---

### f29-erdos-1051-aletheia.md

```markdown
# f29 · Erdős #1051 (irracionalidade de uma série) — Aletheia, 2026

## Enunciado

Se 1 ≤ a₁ < a₂ < … é sequência de inteiros com liminf aₙ^{1/2ⁿ} > 1, então
Σ_{n≥1} 1/(aₙ aₙ₊₁) é irracional.

## O que se sabia antes

Erdős (1988) observou que é verdade se aₙ → ∞ "rapidamente"; Erdős e Graham (1980)
perguntaram qual seria o teorema mais forte desse tipo. O intervalo entre "rápido" e a taxa 2ⁿ
era terra de ninguém: nenhuma prova para a condição óbvia, nenhum contraexemplo.

## Quem, quando

Aletheia, agente de pesquisa sobre Gemini Deep Think (Google DeepMind); registro em
arXiv:2601.22401 (v1 29/01/2026), com 24 autores. Página do problema editada em 01/02/2026.

## A virada

Em vez de atacar a soma diretamente, passa-se para a **cauda da série** e aplica-se o
**critério de Mahler** — critério clássico de irracionalidade de séries, da teoria da
transcendência. `[inferido da prova]` Com a cauda controlada por Mahler, a condição
liminf aₙ^{1/2ⁿ} > 1 vira exatamente o que impede aproximação racional boa o bastante.

## Mecanismo

Agente de pesquisa sobre Gemini Deep Think; verificadores em linguagem natural para reduzir o
espaço de busca de **700** problemas para algumas dezenas; auditoria humana de correção e
novidade; classificação em quatro baldes (resolução autônoma / solução parcial / redescoberta
independente / identificação de literatura).

## O que foi decisivo

O **banco curado** — 700 enunciados com a versão canônica fixada por Thomas Bloom. Sem
enunciados unívocos, um agente que produz texto ambíguo não é auditável; e sem o funil de
verificação, 700 problemas não caberiam na atenção de uma equipe pequena.

## Princípio transferível

**Use a máquina para triar milhares e escrever candidatos; reserve o humano para auditar
dezenas — e nunca deixe a máquina assinar o veredito de novidade.**

## Fonte e honestidade

Fontes: página do problema (o crédito a Aletheia); arXiv:2601.22401 (o escopo de 700).
**Status: anunciado.** Preprint sem arbitragem e sem prova formal; a extensão posterior também
é preprint. O paper admite risco de "plágio subconsciente" em outros casos.
```

---

### f30-erdos-1196-gpt.md

```markdown
# f30 · Erdős #1196 (somas de primitivos) — GPT-5.4 Pro + humanos, 2026

## Enunciado

Se A ⊂ [x,∞) é primitivo (nenhum elemento divide outro), vale
`Σ_{a∈A} 1/(a log a) < 1 + o(1)` com o(1) → 0 quando x → ∞.

## O que se sabia antes

Conjectura de Erdős, Sárközy e Szemerédi (1966). A melhor constante era de Lichtman (2023):
< e^γ·π/4 + o(1) ≈ 1,399 — a mesma técnica da f07. Chegar ao 1 exato era a fronteira.

## Quem, quando

Boris Alexeev, Kevin Barreto, Yanyang Li, Jared Duker Lichtman, Liam Price, Jibran Iqbal Shah,
Quanyu Tang, Terence Tao. arXiv:2605.00301, 01/05/2026. Sem revista até o fechamento.

## A virada

Trocar a contagem por um **processo estocástico**: uma cadeia de Markov nos inteiros com pesos
da função de von Mangoldt Λ(n). `[inferido da prova]` A cadeia desce (dividindo por primos) e
sobe, a condição de conjunto primitivo vira condição de fluxo, e o balanço de fluxo entre
estados entrega a constante 1 — não uma cota, a constante exata. O paper nota que o método
"seems to have been overlooked by the prior literature since Erdős's seminal 1935 paper".

## Mecanismo

Execução autônoma de GPT-5.4 Pro gerando a prova inicial (um único disparo, scaffold da Arb
Research); reescrita e verificação por oito autores; reformulação em redes de fluxo e "zeta
process" para tornar o argumento legível; numerais para calibrar um dos lemas.

## O que foi decisivo

Um coautor humano capaz de **reconhecer, reescrever e generalizar** saída de máquina. A prova
crua do modelo era ilegível para a área; o valor só se realizou quando virou cadeia de Markov
explícita com pesos de von Mangoldt.

## Princípio transferível

**Quando a máquina propõe, o valor está em quem sabe reescrever a prova na linguagem que a
área aceita — e em quem sabe até onde ela generaliza.**

## Fonte e honestidade

Fontes: arXiv:2605.00301 (o resumo atribui a ideia à máquina; a declaração de IA distingue
"ideia sugerida" de "prova gerada autonomamente"); página do problema.
**Status: anunciado.** Sem prova formal e sem arbitragem; a correção repousa em oito
matemáticos. As fontes não dizem qual prompt exato produziu a prova.
```

---

## 0.1 Plano aprovado

A dúvida foi respondida: **os 41 entram**, e os 3 que faltavam já foram medidos por mim (f15, f24, f28 — todos OK). O `fontes.json` final tem **73** objetos. Mantenha a estratégia de um único `edit` ancorado no último objeto, e o `documento` `json.load` conferindo 73.

## 3. `fontes.json` — acrescentar 41 objetos

Acrescente ao final do array existente (não reordene, não altere os 32 primeiros):

```json
[
 {"caso":"f13","url":"https://ford126.web.illinois.edu/papers-ann.html","trecho":"One application is the solution of the"},
 {"caso":"f13","url":"https://arxiv.org/abs/math/0401223","trecho":"We determine the order of magnitude of"},
 {"caso":"f13","url":"https://mathworld.wolfram.com/MultiplicationTableProblem.html","trecho":"The multiplication table problem asks for the growth of the number of distinct products"},
 {"caso":"f14","url":"https://arxiv.org/abs/1408.4505","trecho":"Answering a question of Erdos, we show that"},
 {"caso":"f14","url":"https://annals.math.princeton.edu/2016/183-3/p04","trecho":"Our proof combines existing arguments with a random construction covering a set of primes by arithmetic progressions."},
 {"caso":"f14","url":"https://ford126.web.illinois.edu/wwwpapers/primegaps.pdf","trecho":"Our aim in this paper is to show that c can be taken arbitrarily large."},
 {"caso":"f15","url":"https://dms.umontreal.ca/~andrew/1994.php","trecho":"We establish that there are"},
 {"caso":"f15","url":"https://dms.umontreal.ca/~andrew/1994.php","trecho":"Carmichael numbers up to"},
 {"caso":"f16","url":"https://www.renyi.hu/~p_erdos/1956-07.pdf","trecho":"In the present paper we prove"},
 {"caso":"f16","url":"https://www.renyi.hu/~p_erdos/1956-07.pdf","trecho":"If c > 0, then r(n) = cn"},
 {"caso":"f17","url":"https://gyarmatikati.web.elte.hu/jegyzet/combnumb.pdf","trecho":"arbitrary integers are given, there will always be m pieces among them whose sum is divisible by m"},
 {"caso":"f17","url":"https://gyarmatikati.web.elte.hu/jegyzet/combnumb.pdf","trecho":"If EGZT is true for the integers m and n, it is true for mn"},
 {"caso":"f17","url":"https://www.math.uni-hamburg.de/home/reiher/artikel/Kemnitz.pdf","trecho":"In 1961, P. Erdős, A. Ginzburg, and A. Ziv proved a remarkable theorem"},
 {"caso":"f18","url":"https://www.math.uni-hamburg.de/home/reiher/artikel/Kemnitz.pdf","trecho":"We will prove a similar result for pairs of integers"},
 {"caso":"f18","url":"https://www.math.uni-hamburg.de/home/reiher/artikel/Kemnitz.pdf","trecho":"deduced without the use of combinatorial arguments"},
 {"caso":"f18","url":"https://www.math.uni-hamburg.de/home/reiher/artikel/Kemnitz.pdf","trecho":"Any choice of 4p"},
 {"caso":"f19","url":"http://maths.nju.edu.cn/~zwsun/96p.pdf","trecho":"This conjecture remained open until it was confirmed by Dias da Silva"},
 {"caso":"f19","url":"http://maths.nju.edu.cn/~zwsun/96p.pdf","trecho":"Dias da Silva-Hamidoune Theorem"},
 {"caso":"f19","url":"https://www.tau.ac.il/~nogaa/PDFS/null2.pdf","trecho":"the full conjecture has recently been proved by Dias Da Silva and Hamidoune"},
 {"caso":"f20","url":"https://www.renyi.hu/~p_erdos/1946-08.pdf","trecho":"The proof will go by induction over r"},
 {"caso":"f20","url":"https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Stone_theorem","trecho":"The Erdős–Stone theorem extends this result"},
 {"caso":"f21","url":"https://mathworld.wolfram.com/Erdos-GallaiTheorem.html","trecho":"gives a necessary and sufficient criterion for a finite sequence"},
 {"caso":"f21","url":"https://real-j.mtak.hu/9390/","trecho":"Matematikai Lapok"},
 {"caso":"f22","url":"https://www.renyi.hu/~p_erdos/1965-05.pdf","trecho":"There are absolute constants"},
 {"caso":"f22","url":"https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93P%C3%B3sa_theorem","trecho":"vertex-disjoint cycles"},
 {"caso":"f23","url":"https://numdam.org/item/CM_1935__2__463_0.pdf","trecho":"this limit is exact"},
 {"caso":"f23","url":"http://www.numdam.org/item?id=CM_1935__2__463_0","trecho":"A combinatorial problem in geometry"},
 {"caso":"f24","url":"https://arxiv.org/pdf/2402.08215","trecho":"if an infinite point set in the plane has integer pairwise distances only, then the points are collinear"},
 {"caso":"f25","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0EC7876789232266D60439A4C00D86D9/S144618110000300Xa.pdf/computer-solution-to-the-17-point-erdos-szekeres-problem.pdf","trecho":"computer proof of the 17-point version"},
 {"caso":"f25","url":"https://arxiv.org/pdf/2403.00737","trecho":"It took until 2006 to determine that"},
 {"caso":"f26","url":"https://arxiv.org/abs/2403.00737","trecho":"Every 30-point set in the plane in general position contains an empty hexagon"},
 {"caso":"f26","url":"https://drops.dagstuhl.de/storage/00lipics/lipics-vol309-itp2024/LIPIcs.ITP.2024.35/LIPIcs.ITP.2024.35.pdf","trecho":"found with a SAT solver using 17300 CPU hours"},
 {"caso":"f26","url":"https://oeis.org/A381776","trecho":"3, 5, 10, 30"},
 {"caso":"f27","url":"https://computoergosum.com/en/principia/papers/erdos827-distinct-circumradii.pdf","trecho":"204,890 nodes"},
 {"caso":"f27","url":"https://www.erdosproblems.com/827","trecho":"but this argument is incorrect"},
 {"caso":"f28","url":"https://www.erdosproblems.com/125","trecho":"later improved this argument"},
 {"caso":"f28","url":"https://arxiv.org/abs/2605.22763","trecho":"autonomously resolved"},
 {"caso":"f29","url":"https://www.erdosproblems.com/1051","trecho":"solved in the affirmative by Aletheia"},
 {"caso":"f29","url":"https://arxiv.org/abs/2601.22401","trecho":"using Gemini to systematically evaluate 700 conjectures"},
 {"caso":"f30","url":"https://arxiv.org/abs/2605.00301","trecho":"suggested from output of GPT-5.4 Pro"},
 {"caso":"f30","url":"https://www.erdosproblems.com/1196","trecho":"This was solved by GPT-5.4 Pro"}
]
```

## 4. Aceite

1. 18 arquivos criados, cada um com as 8 seções H2 na ordem e ≥ 1.200 caracteres.
2. `fontes.json`: 32 + 41 = **73** objetos. Rodar
   `cd Erdos-Resolvidos && PYTHONPATH= PYTHONIOENCODING=utf-8 python scripts/verificar_fontes.py --quiet`
   e obter `TOTAL 73 · OK 73 · MUDOU 0 · ERRO 0`, `EXIT=0`. Se alguma falhar, **não
   conserte a citação**: reporte qual e por quê.
3. `grep` de controle: `f13` contém `0,086071`; `f16` contém `rested on some special
   results`; `f18` contém `não podem anular-se`; `f23` contém `não confunda`;
   `f27` contém `verified candidate, not a refereed result`; `f28` contém `sem arbitragem
   editorial`; `f29` contém `plágio subconsciente`.
4. Só `FICHAS/` e `fontes.json` alterados. Nenhum outro arquivo, incluindo os dois
   diretórios do 711 e os 17 arquivos da T-P11-001.
5. Commit com paths explícitos, autor `OPENCODE-P11 <p11@2gestor.local>`, mensagem:
   `P-11: 18 fichas novas (T-P11-002b)`. **Sem push.**

## 5. Contrato de retorno

```
RESULTADO: ok | parcial | falhou
status: <1 linha>
arquivos_alterados: <lista>
comandos_executados: <inclui a linha TOTAL do verificador e os greps>
evidencia: <saída real>
nao_testado: <o que não rodou>
riscos: <o que pode estar errado>
proximo_passo: <1 linha>
```
