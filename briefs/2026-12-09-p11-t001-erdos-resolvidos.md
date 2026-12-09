# BRIEF — T-P11-001 · Banco de casos: Erdős resolvidos

**De:** GESTOR-P11 · **Para:** OpenCode · **Data:** 2026-12-09
**Repo:** `C:\MarlonScripts\Problemas-Matem-ticos` (branch `master`)
**Tipo:** documentação. **Não há código de projeto a escrever** — só um verificador de fontes.

## 0.1 ADENDO — plano revisto e aprovado (build autorizado)

O plano do OpenCode foi lido e aprovado em 09/12/2026, com **uma correção** e três decisões.

1. **Derrogação autorizada (substitui o §2.4, trecho do apêndice):** no
   `APENDICE-ABERTOS.md`, escreva **`2026 (OpenAI, preprint de 24/11/2026)`** — e não
   `preprint 24/11`. O fato é o mesmo, a data já consta do próprio bloco, e sem isso o
   gate §5.3 não passa. Esta é a **única** alteração de texto permitida em relação aos
   blocos literais.
2. **Mensagem de commit:** `P-11: banco de casos Erdos resolvidos (T-P11-001)`.
3. **Verificador:** rodar com cwd = `Erdos-Resolvidos\` e, como prova extra, também da
   raiz do repo. `PDF-SEM-EXTRATOR` conta como **não-OK** (mas `pypdf` está instalado,
   então não deve ocorrer).
4. **Nada além disto no repo:** não criar arquivo de plano, relatório ou log dentro do
   repo do projeto; a evidência vai no retorno, não em arquivo novo.

Confirmado o resto do plano como está. **Executar agora.**

## 0. Missão

Criar a pasta `Erdos-Resolvidos/` na raiz do repo, com **12 fichas** de problemas de
Erdős efetivamente resolvidos (ou anunciados), um arquivo de **princípios
transferíveis**, uma **matriz** comparativa, um **apêndice** sobre problemas abertos,
a **bibliografia verificada** e um **script que verifica as fontes**. Depois, inserir
um ponteiro na documentação do 711 e commitar.

## 1. CONTEXTO JÁ VERIFICADO (não re-investigue, não corrija)

Tudo abaixo foi medido pelo gestor em 09/12/2026. **Não altere números, nomes, anos
nem citações.** Se algo parecer errado, **pare e reporte** — não "conserte".

- **32 citações** foram verificadas por HTTP 200 + presença literal do trecho na página
  (normalização de ligaduras e acentos). Todas estão em `fontes.json` (§2.8).
- **Uma citação do material de pesquisa foi descartada por ser falsa** ("Gerken's proof
  methodically considers 57 cases") — o texto não existe na fonte. Não use esse número.
- O problema 711 está **ABERTO**. O girassol (Erdős–Rado) **não** foi resolvido em 2021:
  o que a Annals publicou foi `(log w)^w`. Há um **preprint da OpenAI de 24/11/2026**
  alegando `c^w`; status: **não verificado independentemente**. Escreva exatamente isso.
- Distribuição de tempo até solução nos 11 casos datáveis: mín 19, mediana **64**,
  média **56,5**, máx 87 anos. Use esses números; não recalcule.
- Onde o "como" é reconstruído da estrutura da prova (e não de relato do autor), o texto
  marca `[inferido da prova]`. Mantenha as marcas.

## 2. ARQUIVOS A CRIAR

Árvore exata (nada além disto):

```
Erdos-Resolvidos/
├── README.md
├── PRINCIPIOS.md
├── MATRIZ.md
├── APENDICE-ABERTOS.md
├── FONTES.md
├── fontes.json
├── FICHAS/
│   ├── f01-erdos-szekeres-suk.md
│   ├── f02-distancias-distintas-guth-katz.md
│   ├── f03-hexagono-vazio-gerken-nicolas.md
│   ├── f04-erdos-ko-rado.md
│   ├── f05-discrepancia-tao.md
│   ├── f06-erdos-kac.md
│   ├── f07-conjuntos-primitivos-lichtman.md
│   ├── f08-szemeredi-erdos-turan.md
│   ├── f09-erdos-faber-lovasz.md
│   ├── f10-intersecao-t-ahlswede-khachatrian.md
│   ├── f11-distancias-unitarias-ia-2026.md
│   └── f12-girassol-openai-2026.md
└── scripts/
    └── verificar_fontes.py
```

**Copie o conteúdo dos blocos abaixo literalmente.** Não parafraseie, não "melhore",
não acrescente exemplo, não acrescente problema que não esteja aqui.

---

### 2.1 `README.md`

```markdown
# Erdős resolvidos — banco de casos

> O que este diretório é: **um banco de precedentes metodológicos**. Doze problemas de
> Paul Erdős que foram resolvidos (ou anunciados) e, para cada um, *como* a solução foi
> encontrada — o caminho, os meios e o princípio por trás.
>
> O que ele **não** é: inspiração, bibliografia completa ou história definitiva. Nenhuma
> fonte usada é um relato de processo escrito pelo autor; todas são retrospectivas. Onde
> o "como" foi reconstruído a partir da prova, está marcado `[inferido da prova]`.

## Para que serve

Quem ataca um problema aberto de Erdős — hoje, o **711** — não precisa de mais uma
cota: precisa saber **qual tipo de movimento** já resolveu problemas parecidos.
Os 711 fecharam 11 rotas com prova (`Problema 711 …/HANDOFF.md` §2) e dizem onde não
insistir. Este banco diz o que costuma funcionar.

## Como usar (3 passos)

1. Leia `PRINCIPIOS.md` — os 10 princípios, cada um com os casos que o usaram e o
   estado dele no 711 (já usado / não usado / barrado).
2. Confira `MATRIZ.md` — quem resolveu o quê, com que instrumento, depois de quantos anos.
3. Antes de propor rota nova para o 711, cruze as duas coisas: **princípio sem rota
   fechada é onde vale investir**; rota já fechada, não se repete.

## O número que importa

Onze casos datáveis. Tempo entre a pergunta e a solução: mínimo 19 anos, **mediana 64**,
média 56,5, máximo 87. A conclusão não é "vai demorar"; é que a solução, em quase todos
os casos, **esperou um instrumento** que só existiu perto do fim (§ `PRINCIPIOS.md`,
princípio 10).

## Mapa

| Arquivo | Papel |
|---|---|
| `PRINCIPIOS.md` | ⭐ o núcleo: 10 princípios + o que isso diz do 711 |
| `MATRIZ.md` | tabela comparativa dos 12 casos |
| `FICHAS/f01…f12` | 1 página por problema, 8 campos fixos |
| `APENDICE-ABERTOS.md` | 711, girassol e #728: prova ≠ verificação |
| `FONTES.md` | bibliografia com o trecho que cada fonte sustenta |
| `fontes.json` + `scripts/verificar_fontes.py` | checagem automática das fontes |

## Regra de honestidade

Cada afirmação histórica tem fonte e trecho citado. `FONTES.md` registra o que cada
trecho prova — e o que a fonte **não** diz. Se uma fonte cair (link morto, página
alterada), o verificador acusa; não "conserte" a citação: refaça a pesquisa.
```

---

### 2.2 `PRINCIPIOS.md`

```markdown
# Os 10 princípios que resolveram Erdős — e o estado de cada um no 711

> Cada princípio abaixo foi extraído de casos concretos (`FICHAS/`). A coluna final é a
> única parte opinativa: o que o 711 já fez com ele. Ela vem do `HANDOFF.md` §2 do 711
> (rotas fechadas com prova), não de impressão.

## 1. Trocar de representação — mas só se a nova perde informação

Não se ataca o enunciado: troca-se o objeto por outro em que a pergunta fique com dentes.

- **Tao (discrepância, f05):** a sequência ±1 vira função multiplicativa estocástica.
- **Guth–Katz (distâncias, f02):** distâncias viram incidência ponto-reta em R³.
- **Szemerédi/Furstenberg (f08):** progressões viram recorrência em sistema dinâmico.
- **Erdős–Kac (f06):** ω(n) vira soma de variáveis quase independentes.

**Critério que o 711 já aprendeu:** se a troca é uma bijeção, não há informação nova.
O 711 testou isso em P40 (dicionário posição↔testemunhas ↔ `P₂`): identidade exata, zero
ganho. Troca boa é a que **descarta** algo.

**No 711:** já usado (P15: Kakeya; P40: posição/CRT — tautológica). Não é caminho novo.

## 2. Minimalidade como arma

Escolha o objeto extremo **mínimo**; a minimalidade proíbe configurações e vira lista finita de casos.

- **Hexágono vazio (f03):** o n-gon convexo com o **mínimo** de pontos dentro; a
  minimalidade elimina casos camada por camada.
- **Erdős–Kac (f06):** o segundo momento de Turán é a versão "mínima" da informação.

**No 711:** já é o coração do P25 — Teorema B descreve o violador minimal (`|Γ| = q−1`,
2-cover, `min(S) > H/q`). A estrutura existe; o que falta é a lista fechar.

## 3. Subestrutura com fração positiva, reaplicada em escala

Não aplique o teorema exato uma vez ao todo: ache uma subestrutura que carrega uma
fração positiva da massa e reaplique **dentro** dela, iterando.

- **Suk (ES, f01):** k-cup com regiões "gordas" (Pór–Valtr) + Dilworth dentro de cada
  região + colagem de anticadeias/cadeias; itera em escalas `k ≈ n^{2/3}`.

**No 711:** parcialmente usado — bloco superior (P29) e hierarquia `k` (P35) são a mesma
ideia de reaplicar em escala. A diferença: em Suk a escala **fecha** por si; aqui cada
nível custa uma cota.

## 4. Média sobre uma família canônica pequena

Para provar um extremo, faça média sobre uma família pequena onde a contagem é trivial.

- **Katona (EKR, f04):** em vez de todos os k-conjuntos, só os **arcos consecutivos** de
  uma ordem circular; numa volta cabem no máximo k arcos dois a dois intersectantes.

**No 711:** é o que a bateria faz o tempo todo (`T`, `Q'`, `Σ_d |A_d|²`). Já usado.

## 5. Separar estrutura de aleatoriedade

Ou o objeto tem estrutura (e você recua para ela), ou é pseudorrandômico (e o argumento
probabilístico resolve). Os dois regimes, provados separadamente.

- **Szemerédi (f08):** regularity lemma — a dicotomia é o lema.
- **Girassol (f12):** ou o *link* é grande (indução), ou a família é κ-spread (restrição
  aleatória iterativa).

**No 711:** **não usado**. A tentativa espectral (P41) colapsa em `M·T` (norma-∞) e não
produz dicotomia. É um dos dois princípios sem análogo construído.

## 6. Absorver o resto

Se você colore/estrutura quase tudo probabilisticamente e **absorve** deterministicamente
a sobra, o "quase" deixa de ser obstáculo.

- **EFL (f09):** nibble de Rödl cobre quase tudo; absorção de vértices fecha o resto;
  estabilidade confirma que longe dos extremos a cota melhora.

**No 711:** **não usado** e sem análogo óbvio — o problema não é de empacotamento, é de
contagem de cobertura. Registrado como lacuna, não como promessa.

## 7. Localizar onde a estimativa perde — e provar que ali é pequeno

Não melhore a cota global: ache a classe de exceção onde ela perde e prove que essa
classe é pequena. O ganho global vem daí.

- **Lichtman (primitivos, f07):** A não pode ter muitos `a` com `P(a)` perto de `a`;
  recuperar esse fator dá exatamente `π/4`, e `e^γ·π/4 < f(𝒫)` fecha.

**No 711:** é exatamente a rota viva. P49 derivou `Q' ≤ q·M(M−1)/2`; P50 matou o ponto
residual; o gap que sobra é 38%. O método está certo — falta fechar o resíduo.

## 8. Mudar o alvo: provar mais forte, ou só "para n grande"

- **EFL e Suk:** resolvem "para todo n suficientemente grande" (`n ≥ n₀`, não explícito).
- **Girassol (f12):** provou-se a versão **robusta**, mais forte, e a cota fica ótima nela.
- **711 (P25):** o alvo `(T)`, `T ≤ Cq^{1+o(1)}`, é **mais forte** que a conjectura.

**No 711:** já usado nas duas formas. O alvo já é assintótico e já existe um alvo mais
forte formulado. Não é frente nova.

## 9. Importar de uma área distante (não da área vizinha)

- **Distâncias unitárias (f11, 2026):** o obstáculo era geométrico; a solução veio de
  **teoria algébrica de números** — torres de corpos, Golod–Shafarevich, Frobenius.
- **Erdős–Kac (f06):** probabilidade. **Tao (f05):** entropia/decremento.

**A lição desconfortável:** a importação que resolveu não foi da área vizinha (geometria
para geometria), foi de uma área **distante**, com estrutura própria.
**No 711:** a importação vizinha já foi feita e bateu na parede — `711 ⟹ Kakeya`
(P15/P36). A pergunta aberta não é "que cota de Kakeya usar", é: **que estrutura de uma
área distante ainda não foi apontada para cá?**

## 10. O instrumento chega antes da ideia

Nos 11 casos datáveis, mediana de **64 anos** entre a pergunta e a solução. Em quase
todos, a virada dependeu de uma ferramenta recém-pronta:

| Caso | Instrumento que destravou | Idade da ferramenta |
|---|---|---|
| f02 Guth–Katz | método polinomial (Dvir, 2008–09) | ~2 anos |
| f05 Tao | Matomäki–Radziwiłł (2015) | meses |
| f07 Lichtman | Lichtman–Pomerance quantitativo (2019) | 3 anos |
| f01 Suk | fração positiva de Pór–Valtr | poucos anos |
| f12 Girassol | método polinomial (cap-set, 2016–17) + "spread" | ~3 anos |

**Consequência prática para o 711:** a pergunta certa não é "qual a ideia?", é
**"que ferramenta de 2023–2026 ainda não foi apontada para o 711?"**. Um problema de
80 anos não costuma cair por esforço; cai quando o instrumento certo aparece.

## O que isso diz do 711 — leitura honesta

1. O 711 **já usa** os princípios 2, 3 (parcial), 4, 7 e 8. A fronteira atual reflete
   isso: os métodos que a literatura consagrou já foram tentados.
2. Os princípios **5 (estrutura × aleatoriedade)** e **6 (absorção)** não têm análogo
   construído no 711. Não é promessa; é onde o repertório está vazio.
3. O princípio **9** é o único com histórico de virar o jogo de forma dramática — e o 711
   já esgotou a versão vizinha (Kakeya). Importar de longe é o que nunca foi tentado
   a sério.
4. O princípio **10** é o mais desconfortável e o mais útil: não há cronograma. Nos casos
   deste banco, 64 anos é o padrão, não a exceção. Qualquer promessa de prazo é falsa.

> **Regra de leitura:** nada aqui autoriza dizer "isto vai resolver o 711". O banco diz
> que tipo de movimento já funcionou em outro lugar; a transposição é conjectura.
```

---

### 2.3 `MATRIZ.md`

```markdown
# Matriz — 12 casos

| # | Problema | Pergunta | Solução | Anos | Quem | Instrumento decisivo | Princípio | Status |
|---|---|---|---|---|---|---|---|---|
| f01 | Erdős–Szekeres (happy ending) | 1935 | 2016 | 81 | Andrew Suk | fração positiva (Pór–Valtr) + Dilworth em escala | 3 | publicado (JAMS 2017) |
| f02 | Distâncias distintas | 1946 | 2010 | 64 | Guth & Katz | método polinomial + reformulação de Elekes–Sharir | 1, 10 | publicado (Annals 2015) |
| f03 | Hexágono vazio | 1977 | 2007 | 30 | Nicolás; Gerken | minimalidade do n-gon + ES como ponte | 2 | publicado (DCG 2007/08) |
| f04 | Erdős–Ko–Rado | ~1938 | 1938 (publ. 1961) | — | Erdős, Ko, Rado; Katona (1972) | compressão/shifting; arcos circulares | 4 | publicado |
| f05 | Discrepância de Erdős | ~1932 | 2015 | 83 | Terence Tao | Matomäki–Radziwiłł + entropy decrement | 1, 10 | publicado (Discrete Analysis 2016) |
| f06 | Erdős–Kac | 1917 | 1940 | 23 | Erdős & Kac | crivo de Brun sobre segundo momento de Turán | 1 | publicado (AJM 1940) |
| f07 | Conjuntos primitivos | 1935 | 2022 | 87 | Jared Duker Lichtman | Lichtman–Pomerance quantitativo + integral π/4 | 7, 10 | publicado (Forum Math. Pi 2023) |
| f08 | Erdős–Turán (progressões) | 1936 | 1975 | 39 | Szemerédi; Furstenberg (1977) | regularity lemma; correspondência ergódica | 5 | publicado |
| f09 | Erdős–Faber–Lovász | 1972 | 2021 | 49 | Kang–Kelly–Kühn–Methuku–Osthus | nibble + absorção | 6, 8 | publicado (Annals 2023) |
| f10 | EKR t-intersecting (Frankl) | 1978 | 1997 | 19 | Ahlswede & Khachatrian | compressão + famílias geradoras + comparação | 2, 4 | publicado (EJC 1997) |
| f11 | Distâncias unitárias | 1946 | 2026 | 80 | modelo interno da OpenAI; verificação Alon et al. | torres de corpos + Golod–Shafarevich | 9 | **refutação**, verificada por 9 matemáticos |
| f12 | Girassol (Erdős–Rado) | 1960 | 2026 | 66 | ALWZ (2021: `(log w)^w`); OpenAI (2026: `c^w`) | dicotomia link/spread; restrição aleatória | 5, 10 | ⚠️ **preprint de 24/11/2026, não verificado** |

**Distribuição (11 casos datáveis):** mín 19 · mediana **64** · média **56,5** · máx 87.
f04 não entra (a prova precede a publicação em 23 anos; não foi um problema aberto).

**Como ler a coluna Status:** `publicado` = passou por periódico com arbitragem.
`refutação verificada` = o resultado foi checado por especialistas independentes (aqui,
nove, com paper de verificação em dias). `preprint` = **anunciado, não verificado** — não
é "resolvido". Essa distinção é o assunto de `APENDICE-ABERTOS.md`.
```

---

### 2.4 `APENDICE-ABERTOS.md`

```markdown
# Apêndice — problema aberto não é problema sem progresso

O banco acima é de problemas **fechados**. O 711 está aberto. O análogo mais próximo,
portanto, não é um problema que caiu: é um problema que **andou**. Este apêndice
registra três casos e a lição que cada um dá sobre medir progresso.

## 1. O 711 — aberto, com fronteira medida

Conjectura (Erdős–Pomerance): `max_m f(n,m) ≤ n^{1+o(1)}`. Estado em 09/12/2026:
aberto, 0 proof claims oficiais. O repo do projeto tem 56 fases, 11 rotas fechadas com
prova e a fronteira atual no `HANDOFF.md` §1–§2.

O que o progresso ensina: o problema saiu de "cotas exponenciais" para uma **janela de
parâmetros** estreita, onde toda família conhecida já está excluída (P42–P48). Isso é
progresso real — e não é solução. A barreira de fundo, `711 ⟹ Kakeya` (P15/P36), diz
que o que falta não é uma cota melhor: é teoria.

## 2. Girassol — como se mede progresso em 66 anos

- Erdős–Rado (1960): cota `w^w`.
- 60 anos de melhorias "difíceis e engenhosas" ficaram **na vizinhança** de `w^w`.
- 2017: `c^w` no caso de 3 pétalas (método polinomial).
- 2021 (ALWZ, Annals): `(log w)^w` para todo `r` — o primeiro salto de ordem, e ainda
  longe da conjectura.
- 2026 (OpenAI, preprint 24/11): alegado `c^w` para todo `r ≥ 3`.

Lição: progresso em problema de Erdős raramente é linear. Fica-se décadas na vizinhança
da cota trivial e, quando cai, cai por um instrumento — não por esforço acumulado.

## 3. Erdős #728 — "resolvido por IA" e o que isso quer dizer

Em 2026, um sistema (GPT-5.2 Pro + Aristotle, da Harmonic) produziu uma prova formal em
Lean de um problema de Erdős; o paper diz que é "the first Erdős problem … regarded as
fully resolved autonomously by an AI system" (arXiv:2601.07421).

Ressalva registrada na própria página de Thomas Bloom (`erdosproblems.com/728`): o
enunciado é ambíguo e a solução "appears to answer the question in the spirit it was
intended". Ou seja: **formalizado** ≠ **o enunciado era o que se pensava**.

## Regra de leitura (vale para este banco inteiro)

1. **Provado** — há prova escrita, checável.
2. **Verificado** — a prova passou por especialistas independentes.
3. **Anunciado** — existe preprint, ninguém checou.

Só os dois primeiros são "resolvido". O caso f12 é o terceiro. O caso f11 é o segundo.
O 711 não é nenhum dos três.
```

---

### 2.5 `FONTES.md`

```markdown
# Fontes — verificadas em 2026-12-09

Cada linha traz o **trecho literal** que sustenta a afirmação na ficha. A verificação é
mecânica: `python scripts/verificar_fontes.py` busca cada trecho na página (HTTP 200),
normalizando ligaduras e acentos. Se uma página mudar, o script acusa.

> **Nenhuma fonte é relato de processo.** Todas são retrospectivas: explicam a prova
> pronta, não o percurso de quem a encontrou. Onde o "como" foi reconstruído da estrutura
> da prova, a ficha marca `[inferido da prova]`. Essa é a limitação central deste banco
> e está registrada de propósito.

| Caso | Fonte | Tipo | Trecho que sustenta |
|---|---|---|---|
| f01 | arxiv.org/abs/1604.08657 | paper | "we nearly settle the Erdos-Szekeres conjecture" |
| f01 | arxiv.org/html/1604.08657v2 | paper | "no improvement in the order of magnitude has ever been made" |
| f01 | link.springer.com/chapter/10.1007/978-3-319-32162-2_10 | survey | "the Erdős-Szekeres problem is still far from being solved" |
| f02 | annals.math.princeton.edu/2015/181-1/p02 | paper | "we create a cell decomposition using the polynomial ham sandwich theorem" |
| f02 | annals.math.princeton.edu/2015/181-1/p02 | paper | "we use the flecnode polynomial of the Rev. George Salmon" |
| f02 | terrytao.wordpress.com/2010/11/20/… | blog | "a recent geometric reformulation of the problem due to Elekes and Sharir" |
| f03 | doi.org/10.1007/s00454-007-9018-x | paper | "every set that contains the vertex set of a convex 9-gon also contains an empty convex hexagon" |
| f03 | link.springer.com/article/10.1007/s00454-007-1343-6 | paper | "Combined with the Erdos-Szekeres theorem, this result implies …" |
| f04 | renyi.hu/~p_erdos/1961-07.pdf | paper | "Quart. J. Math. Oxford" |
| f04 | arxiv.org/abs/2107.06371 | survey | "dates back perhaps to 1938" |
| f04 | arxiv.org/html/2107.06371v8 | survey | "are (cyclic) intervals in C" |
| f05 | arxiv.org/abs/1509.05363 | paper | "The argument uses three ingredients. The first is a Fourier-analytic reduction, obtained as part of the Polymath5 project on this problem" |
| f05 | discreteanalysisjournal.com/article/609-… | editorial | "it was thought that saying anything about such correlations was completely out of reach" |
| f06 | dms.umontreal.ca/~andrew/PDF/ErdosKac.pdf | survey | "original proof was based on the central limit theorem, and Brun" |
| f06 | dms.umontreal.ca/~andrew/PDF/ErdosKac.pdf | survey | "In the late 1930s Mark Kac noticed" |
| f07 | arxiv.org/abs/2202.02384 | paper | "In 1986 he asked if this bound is attained for the set of prime numbers. In this article we answer in the affirmative." |
| f07 | arxiv.org/html/2202.02384v4 | paper | "The proof is a refinement of the argument of" |
| f08 | scholarpedia.org/article/Szemerédi's_Theorem | survey | "was only proven in full generality by Szemerédi" |
| f08 | scholarpedia.org/article/Szemerédi's_Theorem | survey | "understanding this dichotomy between structure and randomness is the key to all the known proofs" |
| f09 | annals.math.princeton.edu/2023/198-2/p02 | paper | "states that the chromatic index of any linear hypergraph on" |
| f09 | arxiv.org/abs/2101.04698 | paper | "We also provide stability versions of this result, which confirm a prediction of Kahn" |
| f09 | arxiv.org/html/2101.04698v3 | paper | "is based on a powerful method known as the Rödl nibble" |
| f10 | math.uni-bielefeld.de/ahlswede/…/122.pdf | paper | "In the present paper we settle all of the remaining cases" |
| f10 | arxiv.org/html/2107.06371 | survey | "Frankl's conjecture was finally proved in 1997 by Ahlswede and Khachatrian" |
| f11 | openai.com/index/model-disproves-discrete-geometry-conjecture/ | anúncio | "An internal OpenAI model has disproved this longstanding conjecture" |
| f11 | arxiv.org/abs/2605.20695 | verificação | "human-verified version of the recent OpenAI-generated counterexample" |
| f11 | arxiv.org/abs/2605.20579 | paper | "This improves on very recent work of a team at OpenAI" |
| f11 | quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/ | reportagem | "had come up with a counterexample to the" |
| f12 | annals.math.princeton.edu/2021/194-3/p05 | paper | "we prove the result for a robust notion of sunflowers" |
| f12 | gilkalai.wordpress.com/2019/08/23/… | blog | "the new result is in the neighborhood of the conjecture" |
| f12 | raw.githubusercontent.com/openai/math/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf | preprint | "We prove the fixed-petal sunflower conjecture of Erdős and Rado." |
| apêndice | arxiv.org/abs/2601.07421 | paper | "regarded as fully resolved autonomously by an AI system" |

**Verificação bibliográfica:** todos os DOIs das fichas foram conferidos na API do
Crossref (título, revista, volume, páginas, ano) em 2026-12-09.
```

---

### 2.6 `FICHAS/` — 12 fichas

**Template obrigatório** (8 seções H2, nesta ordem, sem numeração nos títulos):
`## Enunciado`, `## O que se sabia antes`, `## Quem, quando`, `## A virada`,
`## Mecanismo`, `## O que foi decisivo`, `## Princípio transferível`,
`## Fonte e honestidade`.

---

#### `f01-erdos-szekeres-suk.md`

```markdown
# f01 · Erdős–Szekeres (happy ending) — Andrew Suk, 2016

## Enunciado

Qualquer conjunto suficientemente grande de pontos no plano, sem três colineares, contém
n pontos que são vértices de um polígono convexo. ES(n) é o menor tamanho que garante
isso; a conjectura dizia que ES(n) = 2^(n−2) + 1.

## O que se sabia antes

81 anos. Erdős e Szekeres (1935) deram a cota superior ~4^n/√n e, em 1960, a inferior
2^(n−2)+1, conjecturando que era ótima. Em oito décadas só se melhorou a **constante**
(a última, 7/16) — como diz o próprio Suk, "no improvement in the order of magnitude has
ever been made". Um survey de 2016 ainda registrava o problema como longe de resolvido.

## Quem, quando

Andrew Suk. arXiv:1604.08657 (v1 29/04/2016; v2 27/08/2016). *JAMS* 30(4):1047–1053
(2017). DOI 10.1090/jams/869.

## A virada

Suk não ataca o conjunto inteiro. Usa a versão de **fração positiva** do próprio teorema
(devida a Pór–Valtr) para achar um k-cup cujas regiões de suporte contêm, cada uma, uma
fração positiva dos pontos. Dentro de cada região ordena os pontos e aplica **Dilworth**:
sai uma cadeia grande ou uma anticadeia grande. Anticadeias de regiões não adjacentes
podem ser coladas (nenhuma reta de uma cruza a outra); cadeias de regiões consecutivas
também (left-cap + right-cap adjacentes já estão em posição convexa). Iterando em escalas
(`k ≈ n^{2/3}`), monta n pontos convexos a partir de 2^(n+o(n)) — a primeira quebra da
barreira 4^n.

## Mecanismo

(i) cups/caps como coloração transitiva de triplas, com o valor exato binomial;
(ii) teorema de fração positiva de Pór–Valtr; (iii) ordem parcial geométrica + Dilworth;
(iv) estudo dos dois casos de colagem (anticadeias espalhadas × cadeias consecutivas);
(v) escolha de parâmetros `α = 3n^{−1/3} log n` para equilibrar as perdas de cada passo.

## O que foi decisivo

Nada de teoria nova. O que existia era o **kit**: a versão de fração positiva (poucos
anos antes) e a leitura de cups/caps como coloração transitiva. A cota inferior já era
conhecida desde 1960 — o alvo era só tirar 4^n e pôr 2^(n+o(1)).

## Princípio transferível

**Não ataque o problema global: ache uma subestrutura que carregue uma fração positiva da
massa e reaplique o teorema exato dentro dela, em escala.**

## Fonte e honestidade

Fontes: arXiv:1604.08657; arXiv HTML v2; survey Morris–Soltan (Springer 2016).
`[inferido da prova]` A montagem multi-escala é reconstruída da prova: não há entrevista,
rascunho nem relato de tentativas fracassadas. As fontes também não explicam o que mudou
de v1 para v2.
```

---

#### `f02-distancias-distintas-guth-katz.md`

```markdown
# f02 · Distâncias distintas — Guth & Katz, 2010

## Enunciado

Quantas distâncias diferentes, no mínimo, n pontos do plano determinam? Erdős (1946)
conjecturou da ordem de n/√(log n) — valor atingido pela grade quadrada.

## O que se sabia antes

64 anos até o preprint. A cota trivial era √(log n); Moser (1952) chegou a n^(2/3); depois
Chung, Clarkson, Chung–Szemerédi–Trotter, Székely, Solymosi–Tóth e Katz–Tardos (2004)
empurraram o expoente em migalhas. As técnicas — Szemerédi–Trotter, método celular,
combinatória aditiva — pareciam longe do expoente ótimo.

## Quem, quando

Larry Guth e Nets Hawk Katz. arXiv:1011.4105 (17/11/2010). *Annals of Mathematics*
181(1):155–190 (2015). Recebido 18/11/2010, aceito 14/04/2014.

## A virada

A prova não olha para distâncias. Usa a reformulação de **Elekes–Sharir**: em vez de
pares de pontos, olha-se o grupo de movimentos rígidos do plano, e "muitas distâncias
repetidas" vira "muitas incidências entre pontos e retas no espaço 3D". O problema passa a
ser: quantas retas de uma família se cruzam? Para controlar pontos onde muitas retas
concorrem, Guth e Katz criam uma **decomposição em células** cujas paredes são o zero de
um polinômio de grau baixo — e daí a dicotomia: ou os pontos estão no interior das
células (método celular resolve), ou estão sobre a superfície (método algébrico resolve).
No caso de duas retas por ponto, usam o **polinômio flecnode de Salmon** para forçar que
as retas estejam numa superfície regrada.

## Mecanismo

(i) ponte de Elekes–Sharir entre quadruplas de distância igual e simetrias parciais, via
Cauchy–Schwarz; (ii) teorema do sanduíche de presunto polinomial para particionar o espaço
com paredes algébricas; (iii) método polinomial (pontos críticos, "flat"); (iv) flecnode
de Salmon e classificação de superfícies regradas; (v) teoremas de incidência em R³
provados no próprio artigo.

## O que foi decisivo

O método polinomial tinha acabado de amadurecer — Kakeya em corpos finitos (Dvir,
2008–09) e o particionamento polinomial (Guth, 2010) — e a reformulação de Elekes–Sharir
deu o alvo certo. Nenhuma peça isolada resolvia; a combinação topologia + álgebra era
inédita.

## Princípio transferível

**Reformule um problema métrico como incidência geométrica numa dimensão a mais, onde as
ferramentas algébricas têm dentes.**

## Fonte e honestidade

Fontes: Annals 181(1) (as duas citações do mecanismo são do abstract); blog de Tao
(nov/2010); blog de Kalai (Pach, sobre as tentativas falhadas).
`[inferido da prova]` Não há relato de por que o flecnode de Salmon foi a escolha certa,
nem das tentativas fracassadas dos autores; a diferença entre o preprint de 2010 e a
versão de 2014 não é explicada.
```

---

#### `f03-hexagono-vazio-gerken-nicolas.md`

```markdown
# f03 · Hexágono vazio — Nicolás e Gerken, 2007–2008

## Enunciado

Existe um número H(6) tal que qualquer conjunto de pelo menos H(6) pontos em posição geral
no plano contém seis pontos que formam um hexágono convexo **sem nenhum ponto do conjunto
no interior**?

## O que se sabia antes

~30 anos. H(4)=5 é trivial; H(5)=10 (Harborth, 1978); Horton (1983) mostrou que para k ≥ 7
tal número **não existe** — H(6) era o único caso aberto. Overmars (2003), por busca
computacional, exibiu 29 pontos sem hexágono vazio e conjecturou um limite para o tamanho
da casca convexa — conjectura que se revelou **falsa** e que serviu de ponto de partida
para Nicolás.

## Quem, quando

Carlos M. Nicolás, "The Empty Hexagon Theorem", *Discrete & Computational Geometry*
38(2):389–397 (2007). Tobias Gerken, "Empty Convex Hexagons in Planar Point Sets", mesma
revista, 39(1–3):239–272 (2008). Provas **independentes e quase simultâneas** (submetidas
em 2005).

## A virada

Reduzir o problema global a um **núcleo local**: basta provar que todo conjunto que já
contém um polígono convexo grande (25-gon para Nicolás, 9-gon para Gerken) contém um
hexágono vazio; o teorema de Erdős–Szekeres converte isso em "todo conjunto
suficientemente grande". A chave é escolher esse n-gon **minimizando o número de pontos no
seu interior**. A minimalidade vira arma: qualquer configuração que produzisse um n-gon
com menos pontos internos é proibida. Isso força, camada por camada (cascas convexas
aninhadas), que pontos suficientes caiam em setores onde seis deles formam o hexágono
vazio — e um problema de configurações ilimitadas vira uma lista finita de casos.

## Mecanismo

(i) cascas convexas iteradas e a noção de conjunto convexo minimal; (ii) semiplanos e
setores definidos por arestas consecutivas de duas cascas, com cotas de quantos vértices
cabem em cada setor sem gerar hexágono vazio; (iii) contagem por setores cobrindo o
complemento da casca interna; (iv) análise exaustiva de casos (Nicolás desce quatro
camadas e obtém H(6) ≤ N(25); Gerken desce três e obtém H(6) ≤ N(9) ≤ 1717).

## O que foi decisivo

A reformulação por **minimalidade** — trocar "conjunto arbitrariamente grande" por "n-gon
convexo com o mínimo de pontos dentro" — mais o teorema de Erdős–Szekeres como ponte.
Não houve teoria nova nem computador na prova: o computador de Overmars só forneceu o
limite inferior e a conjectura falsa que motivou Nicolás.

## Princípio transferível

**Reduza um "suficientemente grande" a um núcleo local mínimo; a minimalidade elimina
casos e o teorema de existência converte o local no global.**

## Fonte e honestidade

Fontes: Springer (abstract de Gerken); Springer (abstract de Nicolás).
`[inferido da prova]` A mecânica interna dos casos só é conhecida por resumo — não há
exposição legível da análise de casos de Gerken. **Atenção:** um número ("57 casos")
apareceu no material de pesquisa e **não foi confirmado na fonte**; foi descartado.
As fontes não dizem se os dois autores sabiam um do outro durante o trabalho.
```

---

#### `f04-erdos-ko-rado.md`

```markdown
# f04 · Erdős–Ko–Rado (1961) e o método dos ciclos de Katona

## Enunciado

Se uma família de subconjuntos de tamanho k de um conjunto de n elementos (n ≥ 2k) é tal
que dois membros quaisquer se intersectam, então a família tem no máximo C(n−1, k−1)
membros — o tamanho de uma "estrela" (todos os k-conjuntos que contêm um elemento fixo).

## O que se sabia antes

Não foi um problema aberto por décadas: foi **resolvido por volta de 1938 e publicado em
1961** — 23 anos entre a prova e a impressão. O antecedente direto é Sperner (1928), cujo
teorema sobre antichains é o modelo; a novidade era impor limite no tamanho dos conjuntos
e exigir interseção não vazia.

## Quem, quando

P. Erdős, Chao Ko e R. Rado, "Intersection theorems for systems of finite sets",
*Quarterly Journal of Mathematics* 12(1):313–320 (1961). A simplificação decisiva é de
G. O. H. Katona, "A simple proof of the Erdős–Chao Ko–Rado theorem", *J. Combin. Theory
Ser. B* 13(2):183–184 (1972).

## A virada

A prova original identifica que o extremo é a estrela e ataca por **compressão**
(shifting): substitui a família por outra, do mesmo tamanho e ainda com a propriedade de
interseção, "empurrada" para a esquerda; a partir daí induz sobre n e m e usa Sperner.
Katona, onze anos depois, troca a álgebra por geometria: em vez de olhar todos os
k-subconjuntos, olha só os que são **arcos consecutivos** numa ordenação circular de [n].
Numa volta do círculo cabem no máximo k arcos de tamanho k dois a dois intersectantes —
fato elementar, porque arcos disjuntos estão a k posições. Como cada k-conjunto aparece
como arco em exatamente k!(n−k)! ordenações circulares, a dupla contagem dá a cota.

## Mecanismo

Prova original: compressões/shifting, indução em n e m, redução a famílias descendentes.
Prova de Katona: intervalos cíclicos, dupla contagem sobre as ordens circulares, e o lema
"no máximo k arcos por ordem".

## O que foi decisivo

Na prova original, a técnica de compressão já disponível na tradição húngara de
combinatória. Em Katona, a ideia de **amostrar** o problema numa família pequena (os arcos
de uma ordem circular) onde a restrição de interseção se lê localmente — reformulação, não
teoria nova.

## Princípio transferível

**Para provar um extremo, faça média sobre uma família canônica pequena onde a contagem é
trivial — e escolha a família que torna a restrição local.**

## Fonte e honestidade

Fontes: PDF do artigo original (renyi.hu); survey de Ellis (arXiv:2107.06371).
`[inferido da prova]` As fontes não explicam **por que** a prova de 1938 levou 23 anos para
sair (o survey diz apenas "perhaps 1938"), nem como Erdős/Ko/Rado chegaram ao shifting.
```

---

#### `f05-discrepancia-tao.md`

```markdown
# f05 · Discrepância de Erdős — Terence Tao, 2015

## Enunciado

Para qualquer sequência f: ℕ → {−1,+1}, a discrepância sup |Σ_{j≤n} f(jd)| é infinita.
Erdős conjecturou (~1932) que nenhuma sequência ±1 mantém somas parciais limitadas sobre
todas as progressões aritméticas.

## O que se sabia antes

~83 anos. O Polymath5 (2010) produzira a redução Fourier-analítica ao caso multiplicativo
— e parou ali: controlar correlações de funções multiplicativas era considerado fora de
alcance. Em 2014, Konev–Lisitsa provaram por SAT apenas o caso C = 2, com certificado de
13 GB. Não havia prova para C geral.

## Quem, quando

Terence Tao. arXiv:1509.05363 (17/09/2015). *Discrete Analysis* 2016:1.
DOI 10.19086/da.609.

## A virada

Tao monta um argumento de três peças que existiam **separadas**. (1) A redução do
Polymath5 troca f por uma função completamente multiplicativa estocástica g. (2) Uma
versão com média logarítmica da conjectura de Elliott — que Tao acabara de provar — força
qualquer contraexemplo multiplicativo a "fingir" ser um caráter de Dirichlet modulado.
(3) O argumento final do Polymath5, estendido, mostra discrepância ilimitada nesse caso
residual.

## Mecanismo

Redução por análise de Fourier em grupos cíclicos finitos; média logarítmica (Σ 1/n em vez
de densidade natural); correlações de dois pontos de funções multiplicativas; o **entropy
decrement argument**, transferido do trabalho de Tao sobre Chowla; extensão do argumento
de discrepância do Polymath5.

## O que foi decisivo

Matomäki–Radziwiłł (2015) sobre correlações de funções multiplicativas em intervalos
curtos — antes disso, como diz o editorial do periódico, "saying anything about such
correlations was completely out of reach". Somado à conjectura de Elliott log-average que
Tao provou no mesmo período.

## Princípio transferível

**Se o objeto original resiste, reduza-o ao caso multiplicativo e ataque as correlações
com a técnica mais recente — não a sequência.**

## Fonte e honestidade

Fontes: arXiv:1509.05363 (abstract, os três ingredientes); editorial do *Discrete
Analysis* (a pré-condição histórica e a estratégia de redução).
`[inferido da prova]` Nenhuma fonte descreve a ordem real em que Tao montou as peças, nem
quantas tentativas falharam com a versão não-averageada. O editorial é retrospectivo.
```

---

#### `f06-erdos-kac.md`

```markdown
# f06 · Erdős–Kac — 1940

## Enunciado

Para ω(n) = número de primos distintos de n, (ω(n) − log log n)/√(log log n) converge em
distribuição para a normal padrão. Vale mais geralmente para funções aditivas fortemente
limitadas.

## O que se sabia antes

Hardy–Ramanujan (1917) deram a ordem normal log log n, mas não a distribuição dos desvios.
Turán (1934) deu prova por segundo momento da ordem normal — o elo intermediário.
Erdős–Wintner (1939) provaram existência de distribuição limite sob convergência de três
séries em primos, o que cobre o regime de variância finita, **não** o caso de variância
divergente. Faltava a ponte entre independência estatística e teorema limite central.

## Quem, quando

Paul Erdős e Mark Kac, 1940, *American Journal of Mathematics* 62:738–742.
DOI 10.2307/2371483. Anúncio preliminar: PNAS 25 (1939).

## A virada

Kac percebeu que ω(n) se comporta como soma de variáveis **quase independentes**: os
eventos "p divide n" são aproximadamente independentes e há ~log log n primos relevantes.
Isso sugere normalidade assintótica por teorema limite central. Erdős tornou a heurística
rigorosa — não com teoria da probabilidade, mas com o **crivo de Brun**, que controla o
erro de dependência entre os eventos.

## Mecanismo

Heurística de independência de Kac; segundo momento de Turán; crivo de Brun; funções
características e momentos. Releituras posteriores: fórmula de Sathe–Selberg, momentos de
Halberstam, prova por crivo de Granville–Soundararajan.

## O que foi decisivo

A reinterpretação probabilística de uma identidade de segundo momento **que já existia**
(Turán, 1934), combinada com o crivo de Brun, disponível desde os anos 1920. A ferramenta
existia; faltava ler um teorema aritmético como teorema limite central.

## Princípio transferível

**Traduza o problema aritmético em independência probabilística e depois pague o rigor com
o instrumento analítico mais forte que você tem.**

## Fonte e honestidade

Fontes: survey Granville–Soundararajan (a virada de Kac e o crivo de Brun como prova
original); artigo original de 1940 (enquadramento).
`[inferido da prova]` As fontes não dizem como Erdős e Kac dividiram o trabalho nem quanto
tempo levou de 1939 a 1940. Não há relato de tentativas falhadas: a literatura trata o
resultado como consequência "natural" da heurística.
```

---

#### `f07-conjuntos-primitivos-lichtman.md`

```markdown
# f07 · Conjuntos primitivos de Erdős — Jared Duker Lichtman, 2022

## Enunciado

Um conjunto A ⊂ ℤ_{>1} é primitivo se nenhum elemento divide outro. Erdős (1935) provou
que f(A) = Σ_{a∈A} 1/(a log a) é uniformemente limitado; a conjectura diz que o máximo é
atingido nos primos, f(𝒫) ≈ 1,6366.

## O que se sabia antes

87 anos. Erdős deu a limitação em 1935; a conjectura está impressa pelo menos desde 1974
(possivelmente antes). Erdős–Zhang (1993) provaram f(A) < 1,84; Lichtman–Pomerance (2019)
baixaram para e^γ ≈ 1,781. A rota óbvia — integrar `f_t(A) ≤ f_t(𝒫)` — estava bloqueada:
a desigualdade vale apenas para `t ≥ τ ≈ 1,1403`, e não se estende até t = 1.

## Quem, quando

Jared Duker Lichtman. arXiv:2202.02384 (04/02/2022). *Forum of Mathematics, Pi* 11 (2023),
e18. DOI 10.1017/fmp.2023.16.

## A virada

A prova refina o argumento de Lichtman–Pomerance e explora um fato novo sobre a estrutura
de A: **A não pode conter muitos elementos a cujo maior fator primo P(a) esteja logo
abaixo de a**. O erro em limitar por P(a) é maior justamente quando a é composto distante
de primo; recuperar um fator de salvamento dependente de v (onde P(a)^{1+v} > a) e
integrar dá exatamente **π/4** de ganho. Como `e^γ · π/4 < f(𝒫)`, o máximo só pode
ocorrer quando todos os elementos são primos.

## Mecanismo

Teorema do produto de Mertens; conjuntos `L_a = {ba : p|b ⇒ p ≥ P(a)}`, disjuntos por
primitividade; noção refinada de "L-primitive"; dupla contagem de densidades dos `L_{ac}`
(autossemelhantes, fator ~1/√v); a integral `∫₀¹ dv/(2√v(1+v)) = π/4`; cotas explícitas
para números pequenos.

## O que foi decisivo

O método de comparação por densidades de Lichtman–Pomerance (2019) **e sua constante
explícita e^γ**. A margem entre e^γ e f(𝒫) é estreita; foi preciso tornar quantitativo
"quanto A pode concentrar compostos com P(a) ≈ a". Sem o e^γ quantificado, não havia de
onde descontar π/4.

## Princípio transferível

**Localize a classe de exceções onde sua estimativa perde e prove que ela é pequena — o
ganho global vem daí.**

## Fonte e honestidade

Fontes: arXiv:2202.02384 (abstract e §1.1 do HTML); DOI da versão publicada.
`[inferido da prova]` Nada explica como Lichtman chegou à noção de L-primitive, nem por que
a rota da integração (t ≥ τ) foi abandonada em vez de contornada. Não se sabe se π/4 foi
previsto antes ou reconhecido depois. A datação da conjectura é incerta (1974 vs. 1986).
```

---

#### `f08-szemeredi-erdos-turan.md`

```markdown
# f08 · Erdős–Turán / Szemerédi (1975) e Furstenberg (1977)

## Enunciado

Todo A ⊂ ℤ⁺ com densidade superior positiva contém progressões aritméticas de todo
comprimento k. Resolve a conjectura de Erdős–Turán (1936) de que densidade positiva basta
para progressões arbitrariamente longas.

## O que se sabia antes

39 anos. Roth tratou k = 3 por análise de Fourier com incremento de densidade, mas o
argumento não se estendeu ao caso geral "por razões não totalmente compreendidas até
Gowers". Szemerédi provou k = 4 em 1969 por argumento combinatório elementar mas
intrincado. Havia prêmio de US$ 1.000 de Erdős.

## Quem, quando

Endre Szemerédi, *Acta Arithmetica* 27:199–245 (1975). DOI 10.4064/aa-27-1-199-245.
Prova ergódica: Hillel Furstenberg, *Journal d'Analyse Mathématique* 31:204–256 (1977).
DOI 10.1007/BF02813304.

## A virada

Szemerédi explora a dicotomia **estrutura × aleatoriedade**: um conjunto denso arbitrário
pode ser aproximado por um grafo de complexidade limitada (regularity lemma), separando a
parte estruturada da pseudorrandômica; progressões surgem em cada regime por razões
diferentes. Furstenberg reenquadra: via princípio de correspondência, um conjunto denso
vira um conjunto de medida positiva num sistema que preserva medida, e o teorema equivale
a **recorrência múltipla**; a prova é indução sobre uma decomposição do sistema em
componentes compactas (periódicas) e mixing.

## Mecanismo

Szemerédi: lemma de regularidade para grafos, incremento de densidade, remoção
combinatória. Furstenberg: princípio de correspondência, recorrência de Poincaré como caso
k=2, dicotomia quase-periodicidade × weak mixing, teorema de estrutura, sistemas IP.

## O que foi decisivo

O **regularity lemma**: nenhuma ferramenta anterior lidava com conjuntos de densidade
positiva arbitrariamente pequena, e ele fornece a decomposição estrutura/aleatoriedade que
todas as provas posteriores reutilizam. Em Furstenberg, a pré-condição foi o acervo da
teoria ergódica já conter a dicotomia compacto/mixing.

## Princípio transferível

**Separe estrutura de aleatoriedade, prove o resultado separadamente em cada regime e
decomponha o objeto entre os dois.**

## Fonte e honestidade

Fontes: Scholarpedia (Green & Tao, 2007) para datas, mecanismo e o princípio ("understanding
this dichotomy … is the key to all the known proofs"); DOIs das duas provas.
`[inferido da prova]` Nenhuma fonte descreve como Szemerédi chegou ao regularity lemma,
quanto tempo a prova de 1975 levou, ou se a prova de k=4 (1969) foi degrau ou desvio.
```

---

#### `f09-erdos-faber-lovasz.md`

```markdown
# f09 · Erdős–Faber–Lovász — Kang, Kelly, Kühn, Methuku, Osthus, 2021

## Enunciado

Todo hipergrafo linear com n vértices tem índice cromático no máximo n. Equivalentemente:
se A₁,…,Aₙ são conjuntos de tamanho n que se intersectam dois a dois em no máximo um
ponto, dá-se a cada conjunto uma cor própria por elemento usando n cores.

## O que se sabia antes

49 anos. Proposta em 1972. Havia exemplos extremos (planos projetivos de ordem k, com
n = k²+k+1), o que impedia melhorar a cota por argumentos gerais. Kahn já provara
(1+o(1))n via nibble, e casos de arestas de tamanho limitado; o caso de arestas de tamanho
arbitrário resistia.

## Quem, quando

Dong Yeap Kang, Tom Kelly, Daniela Kühn, Abhishek Methuku, Deryk Osthus. arXiv:2101.04698
(jan/2021). *Annals of Mathematics* 198(2):537–618 (2023). DOI 10.4007/annals.2023.198.2.2.

## A virada

A prova decompõe as arestas por tamanho (grandes/médias/pequenas) e trata cada faixa com
uma ferramenta distinta. A maior parte do hipergrafo é colorida com o **nibble de Rödl**
— procedimento probabilístico iterativo que constrói um matching quase perfeito. O que
sobra (vértices não cobertos) é **absorvido** em classes de cor já existentes, por um
argumento de absorção de vértices importado da teoria de decomposições de arestas. Uma
versão de estabilidade confirma que, longe dos exemplos extremos, a cota melhora.

## Mecanismo

Rödl nibble; teorema de Pippenger–Spencer; absorção de vértices (Rödl–Ruciński–Szemerédi);
coloração de listas de grafos localmente esparsos; teorema de (g,f)-factor; estabilidade em
torno dos exemplos extremos.

## O que foi decisivo

A maturidade do **método de absorção** para decomposições de arestas, combinada com o
nibble de Kahn — sem essas duas peças prontas, o "quase" do nibble não fechava.

## Princípio transferível

**Se você consegue colorir quase tudo probabilisticamente e absorver deterministicamente o
resto, o "quase" deixa de ser obstáculo.**

## Fonte e honestidade

Fontes: Annals 198(2) (enunciado e data); arXiv:2101.04698 (estabilidade); arXiv HTML v3
(nibble e absorção).
`[inferido da prova]` A prova vale para "every large n" — a constante n₀ não é explícita, e
não há algoritmo efetivo. As fontes não descrevem o caso de igualdade além dos exemplos
extremos já conhecidos.
```

---

#### `f10-intersecao-t-ahlswede-khachatrian.md`

```markdown
# f10 · Interseção t-geral — Ahlswede & Khachatrian, 1997

## Enunciado

Uma família k-uniforme é t-intersecting se quaisquer dois de seus membros se intersectam
em pelo menos t elementos. Determinar o tamanho máximo M(n,k,t) e a estrutura das famílias
ótimas, para todos n, k, t.

## O que se sabia antes

36 anos desde EKR, 19 desde a conjectura de Frankl (1978). Erdős–Ko–Rado resolveram só
t = 1 e n grande: M = C(n−t, k−t). Frankl provou o caso t ≥ 15; Wilson estendeu a todo t,
mas apenas para n ≥ (k−t+1)(t+1). Para n menor, a "conjectura 4m" e os casos intermediários
ficaram abertos.

## Quem, quando

Rudolf Ahlswede e Levon H. Khachatrian. *European Journal of Combinatorics* 18:125–136
(1997). DOI 10.1006/eujc.1995.0092. Método detalhado em "A Pushing-Pulling Method",
*Combinatorica* 19(1):1–15 (1999).

## A virada

Em vez de uma cota única, o máximo é o maior entre poucas famílias **candidatas**
`F_i = {S : |S ∩ [t+2i]| ≥ t+i}`. A prova reduz, por compressão à esquerda (shifting),
qualquer família ótima a uma família comprimida; introduz **generating sets** (conjuntos
que geram a família por superconjunto) e prova um lema que compara duas famílias geradas,
mostrando qual é maior conforme a posição de n. Complementos entram para transpor entre k
e n−k. Assim todos os casos restantes são decididos pela comparação das F_i.

## Mecanismo

ij-compressions / left-compression (shifting); generating sets; o "pushing-pulling method";
indução nos parâmetros; passagem a complementos.

## O que foi decisivo

A formulação exata das famílias candidatas F_i (de Frankl) e a técnica de compressão, já
disponível desde EKR/Katona. O que AK acrescentaram foi o **lema de comparação** entre
famílias geradas — sem ele, a compressão sozinha não ordena as candidatas.

## Princípio transferível

**Reduza ao caso comprimido; se as candidatas ótimas são poucas e ordenadas, basta uma
desigualdade de comparação entre vizinhas.**

## Fonte e honestidade

Fontes: PDF do artigo (site do autor); survey de Ellis (arXiv HTML, mecanismo e atribuição).
`[inferido da prova]` As fontes não explicam heuristicamente **por que** as F_i são as
candidatas certas — o survey as chama de "intricate (perhaps rather miraculous)". Não há
versão curta ou conceitual da prova.
```

---

#### `f11-distancias-unitarias-ia-2026.md`

```markdown
# f11 · Distâncias unitárias — refutação por IA, 2026

## Enunciado

Seja U(n) o número máximo de pares de pontos a distância exatamente 1 entre n pontos do
plano. Erdős (1946) conjecturou `U(n) ≤ n^{1+C/log log n}`. O resultado de 2026: existe
ε > 0 fixo com `U(n) ≥ n^{1+ε}` para infinitos n — logo a conjectura é **falsa**.

## O que se sabia antes

80 anos. Cota superior `O(n^{4/3})` (Spencer–Szemerédi–Trotter, via incidências); a melhor
construção era a do próprio Erdős, `n^{1+c/log log n}`. Acreditava-se que a grade quadrada
era essencialmente ótima — Brass–Moser–Pach a chamam de "possibly the best known (and
simplest to explain) problem in combinatorial geometry".

## Quem, quando

Um **modelo interno da OpenAI**, anunciado em 20/05/2026, com paper "Planar Point Sets with
Many Unit Distances". Verificação humana independente por Noga Alon, Thomas Bloom, Timothy
Gowers, Daniel Litt, Will Sawin, Arul Shankar, Jacob Tsimerman, Victor Wang e Melanie
Matchett Wood — arXiv:2605.20695 (no mesmo dia). Seguido por Will Sawin, arXiv:2605.20579,
com expoente explícito `n^{1.014}`.

## A virada

A construção não é geométrica: é **aritmética**. Usa-se uma torre infinita não ramificada
de corpos de números totalmente reais, com grupos de Galois 3-potência de grau crescente,
na qual um conjunto fixo de primos racionais se decompõe completamente. Após adjuntar i,
esses corpos produzem reticulados de alta dimensão com muitos elementos de valor absoluto
1 em toda imersão complexa; projetar esses reticulados no plano dá os pontos com muitas
distâncias unitárias. A teoria de Golod–Shafarevich garante a existência da torre mesmo
após quocientar para trivializar classes de Frobenius prescritas.

## Mecanismo

Torres de corpos de números com discriminante e número de classe controlados; critério de
Golod–Shafarevich; classes de Frobenius e decomposição completa de primos; reticulados via
imersões complexas; linhagem Ellenberg–Venkatesh, Golod–Shafarevich, Hajir–Maire–Ramakrishna.

## O que foi decisivo

A ponte entre **teoria algébrica de números** e configurações de pontos no plano — uma ideia
de uma área **distante**, que nenhum matemático havia aplicado a este problema. E a
verificação humana rápida (paper companheiro em horas), que transformou o achado em
resultado aceito.

## Princípio transferível

**Quando o obstáculo é geométrico, troque o espaço de busca: importe a estrutura de uma área
distante — e trate o achado como hipótese até a verificação humana.**

## Fonte e honestidade

Fontes: anúncio da OpenAI (20/05/2026); arXiv:2605.20695 (verificação); arXiv:2605.20579
(expoente explícito); Quanta (03/08/2026).
**O que a fonte não documenta:** a OpenAI não divulga o modelo exato, o prompt nem o
scaffold; não há prova formal em Lean; o paper original só dá ε existencial — Sawin o
tornou explícito (1,014). O "como" aqui é a **estrutura da prova**, não um relato de
processo: ninguém sabe quantas tentativas a máquina fez.
```

---

#### `f12-girassol-openai-2026.md`

```markdown
# f12 · Girassol (Erdős–Rado) — 60 anos até um salto, e um anúncio de 2026

## Enunciado

Um girassol de r pétalas é uma família de conjuntos cujas interseções dois a dois são todas
iguais. Erdős–Rado (1960) provaram que toda família de conjuntos de tamanho w com cerca de
`w^w` membros contém um girassol de r pétalas; a conjectura é que `c^w` membros já bastam,
para alguma constante c.

## O que se sabia antes

60 anos na vizinhança da cota trivial. Todas as melhorias "difíceis e engenhosas" ficaram
perto de `w^w` — nas palavras de Kalai, "the old difficult and ingenious improvements
stayed in the neighborhood of Erdos and Rado initial upper bound". O Polymath10 foi
dedicado ao problema. O caso de 3 pétalas caiu em 2017, pelo método polinomial.

## Quem, quando

- Ryan Alweiss, Shachar Lovett, Kewen Wu, Jiapeng Zhang — *Annals of Mathematics*
  194(3):795–815 (2021). Provaram **`(log w)^w`** para todo r, e a versão "robusta".
- Eric Naslund & William Sawin (2017), método polinomial, caso de 3 pétalas.
- Frankston–Kahn–Narayanan–Park, *Annals* 194(2) (2021), prova por compressão.
- **OpenAI, preprint de 24/11/2026** (36 páginas): alega `c^w` para todo `r ≥ 3`, com
  `log B_r = O((log r)^4 (log log 2r)^{5/2})`.

## A virada

ALWZ abandonam a tentativa de melhorar a cota diretamente e usam a dicotomia
**estrutura × aleatoriedade**: ou a família tem um *link* grande (caso estruturado) e se
recua a ele por indução, como no argumento original de Erdős–Rado; ou a família é
**κ-spread** (pseudorrandômica), com todos os links pequenos. No caso spread, sorteia-se um
conjunto aleatório W com `p = O(1/log w)` e substitui-se cada conjunto S por S′∖W,
encolhendo o tamanho dos conjuntos a cada rodada e pagando um fator log w; iterando, sobra
`(log w)^w`.

## Mecanismo

Noção de κ-spread (controle de todos os links), "robust sunflowers", restrição aleatória
iterativa com `p = O(1/log w)`, indução sobre links, e a redução "spread ou link" herdada
de Li–Lovett–Zhang e Rossman. No caso de 3 pétalas: método polinomial / slice rank
(Ellenberg–Gijswijt, Croot–Lev–Pach).

## O que foi decisivo

Duas pré-condições históricas: (a) o avanço cap-set de 2016–17 (método polinomial), que
pela primeira vez deu `c^w` no caso de 3 pétalas; (b) a noção de "spread", vinda de
extratores de aleatoriedade e compressão de DNF, que permitiu tratar o caso geral por
amostragem em vez de contagem combinatória.

## Princípio transferível

**Separe estrutura de aleatoriedade: se todo link é grande, recue e induza; se nenhum é, a
família é spread e o argumento probabilístico resolve.**

## Fonte e honestidade

Fontes: Annals 194(3) (o resultado de 2021 e sua versão robusta); blog de Kalai (o "antes");
preprint da OpenAI de 24/11/2026 (o anúncio de 2026).

**Status — leia com cuidado:** o resultado de 2021 é `(log w)^w`, **não** `c^w`. A
conjectura geral **não** foi resolvida em 2021. O preprint de 24/11/2026 **alega** `c^w`;
até 09/12/2026 **não há verificação independente** que eu tenha encontrado. Portanto: este
caso é "anunciado", não "resolvido". Não use como precedente fechado.
```

---

### 2.7 `fontes.json`

Crie com **exatamente** o array abaixo (32 objetos, nesta ordem). Formato:
`{"caso": "...", "url": "...", "trecho": "..."}`.

```json
[
 {"caso":"f01","url":"https://arxiv.org/abs/1604.08657","trecho":"we nearly settle the Erdos-Szekeres conjecture"},
 {"caso":"f01","url":"https://arxiv.org/html/1604.08657v2","trecho":"no improvement in the order of magnitude has ever been made"},
 {"caso":"f01","url":"https://link.springer.com/chapter/10.1007/978-3-319-32162-2_10","trecho":"the Erdős-Szekeres problem is still far from being solved"},
 {"caso":"f02","url":"https://annals.math.princeton.edu/2015/181-1/p02","trecho":"we create a cell decomposition using the polynomial ham sandwich theorem"},
 {"caso":"f02","url":"https://annals.math.princeton.edu/2015/181-1/p02","trecho":"we use the flecnode polynomial of the Rev. George Salmon"},
 {"caso":"f02","url":"https://terrytao.wordpress.com/2010/11/20/the-guth-katz-bound-on-the-erdos-distance-problem/","trecho":"a recent geometric reformulation of the problem due to Elekes and Sharir"},
 {"caso":"f03","url":"https://doi.org/10.1007/s00454-007-9018-x","trecho":"every set that contains the vertex set of a convex 9-gon also contains an empty convex hexagon"},
 {"caso":"f03","url":"https://link.springer.com/article/10.1007/s00454-007-1343-6","trecho":"Combined with the Erdos-Szekeres theorem, this result implies that every set P with sufficiently many points contains an empty convex hexagon"},
 {"caso":"f04","url":"https://www.renyi.hu/~p_erdos/1961-07.pdf","trecho":"Quart. J. Math. Oxford"},
 {"caso":"f04","url":"https://arxiv.org/abs/2107.06371","trecho":"dates back perhaps to 1938"},
 {"caso":"f04","url":"https://arxiv.org/html/2107.06371v8","trecho":"are (cyclic) intervals in C"},
 {"caso":"f05","url":"https://arxiv.org/abs/1509.05363","trecho":"The argument uses three ingredients. The first is a Fourier-analytic reduction, obtained as part of the Polymath5 project on this problem"},
 {"caso":"f05","url":"https://discreteanalysisjournal.com/article/609-the-erdos-discrepancy-problem","trecho":"it was thought that saying anything about such correlations was completely out of reach"},
 {"caso":"f06","url":"https://dms.umontreal.ca/~andrew/PDF/ErdosKac.pdf","trecho":"original proof was based on the central limit theorem, and Brun"},
 {"caso":"f06","url":"https://dms.umontreal.ca/~andrew/PDF/ErdosKac.pdf","trecho":"In the late 1930s Mark Kac noticed"},
 {"caso":"f07","url":"https://arxiv.org/abs/2202.02384","trecho":"In 1986 he asked if this bound is attained for the set of prime numbers. In this article we answer in the affirmative."},
 {"caso":"f07","url":"https://arxiv.org/html/2202.02384v4","trecho":"The proof is a refinement of the argument of"},
 {"caso":"f08","url":"http://www.scholarpedia.org/article/Szemer%C3%A9di%27s_Theorem","trecho":"was only proven in full generality by Szemerédi"},
 {"caso":"f08","url":"http://www.scholarpedia.org/article/Szemer%C3%A9di%27s_Theorem","trecho":"understanding this dichotomy between structure and randomness is the key to all the known proofs"},
 {"caso":"f09","url":"https://annals.math.princeton.edu/2023/198-2/p02","trecho":"states that the chromatic index of any linear hypergraph on"},
 {"caso":"f09","url":"https://arxiv.org/abs/2101.04698","trecho":"We also provide stability versions of this result, which confirm a prediction of Kahn"},
 {"caso":"f09","url":"https://arxiv.org/html/2101.04698v3","trecho":"is based on a powerful method known as the Rödl nibble"},
 {"caso":"f10","url":"https://www.math.uni-bielefeld.de/ahlswede/homepage/public/122.pdf","trecho":"In the present paper we settle all of the remaining cases"},
 {"caso":"f10","url":"https://arxiv.org/html/2107.06371","trecho":"Frankl's conjecture was finally proved in 1997 by Ahlswede and Khachatrian"},
 {"caso":"f11","url":"https://openai.com/index/model-disproves-discrete-geometry-conjecture/","trecho":"An internal OpenAI model has disproved this longstanding conjecture"},
 {"caso":"f11","url":"https://arxiv.org/abs/2605.20695","trecho":"human-verified version of the recent OpenAI-generated counterexample"},
 {"caso":"f11","url":"https://arxiv.org/abs/2605.20579","trecho":"This improves on very recent work of a team at OpenAI"},
 {"caso":"f11","url":"https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/","trecho":"had come up with a counterexample to the"},
 {"caso":"f12","url":"https://annals.math.princeton.edu/2021/194-3/p05","trecho":"we prove the result for a robust notion of sunflowers"},
 {"caso":"f12","url":"https://gilkalai.wordpress.com/2019/08/23/amazing-ryan-alweiss-shachar-lovett-kewen-wu-jiapeng-zhang-made-dramatic-progress-on-the-sunflower-conjecture/","trecho":"the new result is in the neighborhood of the conjecture"},
 {"caso":"f12","url":"https://raw.githubusercontent.com/openai/math/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf","trecho":"We prove the fixed-petal sunflower conjecture of Erdős and Rado."},
 {"caso":"apendice","url":"https://arxiv.org/abs/2601.07421","trecho":"regarded as fully resolved autonomously by an AI system"}
]
```

### 2.8 `scripts/verificar_fontes.py`

Requisitos (o código é seu; **não** copie de lugar nenhum, escreva):

1. Ler `fontes.json` da raiz de `Erdos-Resolvidos/` (resolver o caminho a partir do
   próprio arquivo, não do cwd).
2. Para cada entrada: `GET` a URL com User-Agent de navegador, timeout de 45 s, seguindo
   redirects. Aceitar HTML e PDF (PDF: extrair texto com `pypdf` se disponível; se não
   estiver instalado, marcar `PDF-SEM-EXTRATOR` em vez de falhar).
3. Normalizar antes de comparar: NFKC, colapsar espaços, remover acentos (NFKD + tirar
   combining), unificar aspas/dashes e ligaduras (`ﬀ→ff`, `ﬁ→fi`, `ﬂ→fl`), lowercase.
4. Comparar o trecho normalizado como **substring** do texto normalizado da página.
5. Saída por linha: `OK|MUDOU|ERRO <caso> <url> [detalhe]` e um resumo final
   `TOTAL n · OK k · MUDOU m · ERRO e`.
6. `exit 0` se e somente se todas as entradas derem `OK`. Caso contrário `exit 1`.
7. Sem dependências além da stdlib (e `pypdf` opcional). Rodar em Python 3.11+.
8. `--quiet` mostra só o resumo e as linhas que não são `OK`.

## 3. Ponteiro na documentação do 711

Dois arquivos, duas inserções. **Não altere mais nada neles.**

### 3.1 `Problema 711 - Fichas nas portas divisiveis/README.md`

Inserir como **primeiro item** da lista "Ler primeiro, por esta ordem" (antes do item 1
atual, que é `LEARNINGS.md`), mantendo a numeração markdown existente intacta (use `0.`):

```
0. **`../Erdos-Resolvidos/PRINCIPIOS.md`** — os 10 princípios que resolveram outros
   problemas de Erdős, com o estado de cada um aqui. Ler **antes de propor rota nova**:
   o que falta neste problema não é cota, é um tipo de movimento que ainda não foi tentado.
```

### 3.2 `Problema 711 - Fichas nas portas divisiveis/HANDOFF.md`

Inserir imediatamente **depois** do bloco de citação que começa com `> **Atualizado:` e
termina em `> trackers erdosproblemaday/prizeproblems — todos "OPEN").`, antes do
`## 1. Onde paramos`:

```

> **Antes de propor rota nova:** ler `../Erdos-Resolvidos/PRINCIPIOS.md` (banco de casos de
> Erdős resolvidos) junto com a tabela de rotas fechadas do §2. Princípio sem rota fechada
> é onde vale investir; rota já fechada, não se repete. `../Erdos-Resolvidos/MATRIZ.md` dá
> o tempo e o instrumento de cada caso.
```

## 4. Proibido

- Tocar em qualquer arquivo fora da lista do §2 e das duas inserções do §3.
- Alterar `HANDOFF.md` além da inserção; alterar `README.md` além do item `0.`.
- Criar ficha, princípio ou caso novo. **São 12 e são estes.**
- Apagar, mover ou reformatar os dois diretórios `Problema 711 …` existentes.
- `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push`.
- Colocar número, data ou citação que não esteja neste brief.

## 5. Critério de aceite (verificável)

1. Árvore do §2 completa: `README.md`, `PRINCIPIOS.md`, `MATRIZ.md`,
   `APENDICE-ABERTOS.md`, `FONTES.md`, `fontes.json`, 12 fichas em `FICHAS/`,
   `scripts/verificar_fontes.py`.
2. Cada ficha tem as 8 seções H2 do template, na ordem, e ≥ 1.500 caracteres.
3. `grep` de controle — estas frases têm de existir:
   - `PRINCIPIOS.md`: `Trocar de representação`, `Minimalidade como arma`,
     `Absorver o resto`, `O instrumento chega antes da ideia`, `mediana de **64 anos**`.
   - `APENDICE-ABERTOS.md`: `preprint de 24/11/2026`, `Provado`, `Anunciado`.
   - `MATRIZ.md`: `mediana **64**`, `não verificado`.
   - `f12`: `não há verificação independente`, `(log w)^w`.
   - `f11`: `n=1.014` ou `n^{1.014}`.
   - `f03`: `não foi confirmado na fonte`.
4. `python scripts/verificar_fontes.py` → `TOTAL 32 · OK 32`, `exit 0`.
5. As duas inserções do §3 presentes, e `git diff` mostrando **só** esses dois arquivos
   alterados fora a pasta nova.
6. Commit no repo do projeto, assinatura própria (não a do Marlon):
   `git -c user.name="OPENCODE-P11" -c user.email="p11@2gestor.local" commit`
   com paths explícitos. **Sem push.**

## 6. Contrato de retorno

Responda exatamente neste formato:

```
RESULTADO: ok | parcial | falhou
status: <1 linha>
arquivos_alterados: <lista>
comandos_executados: <lista, com a linha de resumo do verificador>
evidencia: <saída real do verificador + saída dos greps do §5.3>
nao_testado: <o que você não rodou e por quê>
riscos: <o que pode estar errado>
proximo_passo: <1 linha>
```
