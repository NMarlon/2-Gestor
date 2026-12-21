# BRIEF · P-13 · T-P13-012 · Debate 2 — margem que abre dualidade (registro, pesquisa, verbete, MAPA)

**Data:** 2026-12-21
**Dir:** `C:\MarlonScripts\4-Estudos`
**Projeto:** P-13 · 4-Estudos
**Aprovação do DEV:** 2026-12-21 — ordem direta do DEV via MegaMan (sem order_id): áudio
de 6min31s; registrar o princípio como debate (palavras dele), autorizar a perspectiva do
MegaMan e a da IA de estudos (duas IAs); pesquisar cada tópico (Funis), histórico,
perguntas para continuar e estrutura fácil de achar.
**Ordem:** `Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)` — usar
este trailer no commit. Não inventar order_id.
Este brief vence qualquer convenção do repositório em caso de conflito.

## PAPEL

Você é o executor (OpenCode) do P-13. Este brief é o contrato: faça o que está aqui e nada
além. Se algo não casar, **pare e reporte** — não adapte.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- Repo medido pelo gestor em 21/12: `git status --short` → apenas ` M docs/MAPA.md`
  (alteração pré-existente de formatação de tabela; `git diff -w` = 1 linha). **NÃO reverta
  essa alteração**; edite o MAPA como está no working tree e o commit leva o arquivo com
  ela. `git ls-files` = 57 arquivos; último commit `faa55b7` (caderno, GESTOR-P13).
- O DEV mandou um áudio de 6min31s (transcrição automática; restituição na ponte do
  MegaMan, 21/12). O registro é NOVO e independente: **não é rodada 8 do Debate 1**
  (`docs/historico/2026-12-16-consciencia-rodada-7.md` segue aguardando as 6 perguntas da
  rodada 8; não toque nela).
- Dedupe do gestor (21/12): `margem`, `profecia`, `reconsolid`, `nocebo`, `abrir margem` =
  0 ocorrências em `docs/`; `dualidade` só dentro de "individualidade". Não existe verbete
  nem registro do princípio.
- Prior art verificada pelo gestor em 21/12 (nomes, anos e fontes; sem citação literal
  além da definição de Merton e do que está no bloco 1): Merton (1948, Antioch Review
  8(2):193–210, DOI 10.2307/4609267 — "a false definition of the situation evoking a new
  behavior which makes the originally false conception come true"); Rosenthal & Jacobson
  (1968, Pygmalion in the Classroom, Urban Review 3:16–20); Kennedy (1961, "The nocebo
  reaction", Medical World 95:203–205 — cunhou "nocebo"); Hahn (1997, Prev Med
  26(5):607–611 — "expectations of sickness... cause sickness in the expectant"; "evidence
  is piecemeal and ambiguous"); Colloca & Barsky (2020, N Engl J Med 382(6):554–561);
  Carrasco, Ling & Read (2004, Nat Neurosci 7(3):308–313 — atenção aumenta o contraste
  aparente); Wason (1960, Q J Exp Psychol 12(3):129–140 — tarefa 2-4-6); Nickerson (1998,
  Review of General Psychology 2(2):175–220 — "confirmation bias... many guises");
  Nolen-Hoeksema (1991, J Abnorm Psychol 100(4):569–582 — ruminação); Treynor, Gonzalez &
  Nolen-Hoeksema (2003, Cogn Ther Res 27:247–259 — brooding × reflection); Wegner (1994,
  Psychological Review 101(1):34–52 — processos irônicos); Wang, Hagger & Chatzisarantis
  (2020, Perspect Psychol Sci 15(3):778–793 — meta-análise: rebote consistente; aumento
  imediato só sob carga cognitiva); Nader, Schafe & LeDoux (2000, Nature 406(6797):722–726
  — reconsolidação); Lee, Nader & Schiller (2017, Trends Cogn Sci 21(7):531–545);
  Elsey, Van Ast & Kindt (2018, Psychological Bulletin 144(8):797–848 — "a viable but
  hotly contested explanation"; "inconsistent findings"); Bartlett (1932, Remembering);
  Loftus & Palmer (1974, J Verbal Learning Verbal Behav 13:585–589); Downey & Feldman
  (1996, J Pers Soc Psychol 70(6):1327–1343 — rejection sensitivity); Downey, Freitas,
  Michaelis & Khouri (1998, J Pers Soc Psychol 75(2):545–560); Murray, Holmes & Griffin
  (1996, J Pers Soc Psychol 71(6):1155–1180 — ilusões positivas); Solomon & Corbit (1974,
  Psychological Review 81(2):119–145 — processo oponente, vizinho); Wood et al. (2016,
  Pers Soc Psychol Rev 20(3):245–268 — efeito pergunta-comportamento); Jussim & Harber
  (2005, Pers Soc Psychol Rev 9(2):131–155 — efeitos pequenos, dissipam, expectativa
  acurada); Hahn & Harris (2014, Psychol Learn Motiv 61:41–102 — viés × racionalidade).
  NÃO há fonte para o princípio inteiro ("abrir margem que instala dualidade"): registrar
  como síntese de peças conhecidas e [hipótese].
- Não invente fonte, citação, autor nem número fora desta lista. Sem fonte verificável,
  escreva "sem fonte" e trate como hipótese.
- O caderno `docs/GESTOR/GESTOR.md` NÃO é escopo deste brief (o gestor cuida dele).

## ESCOPO (único)

1. Criar `docs/historico/2026-12-21-margem-e-dualidade.md` (bloco 1, literal).
2. Criar `docs/livro/03-aprendizado-e-instinto/margem-e-dualidade.md` (bloco 2, literal).
3. Editar 5 verbetes existentes (bloco 3; só as linhas indicadas).
4. Editar `docs/livro/03-aprendizado-e-instinto/_capitulo.md` (bloco 4).
5. Editar `docs/00-INDICE.md` (bloco 5; instruções).
6. Editar `docs/MAPA.md` (bloco 6; instruções; integrar sobre o working tree atual).
7. Editar `docs/01-TAREFAS.md` (bloco 7; instruções).
8. Editar `docs/02-APRENDIZADOS.md` (bloco 8; lições 15 e 16).
9. Um único commit `OPENCODE-P13`, com o trailer da Ordem. **Push: não** (o gestor faz).
   Nada em `Planejamento/`.

## BLOCOS — CONTEÚDO LITERAL

Grave exatamente (UTF-8, LF). Nenhum bloco contém linha de cercas de código.

### 1. `docs/historico/2026-12-21-margem-e-dualidade.md` (novo)

```markdown
# Margem que abre dualidade — Debate 2, rodada 1

Data: 2026-12-21
Tipo: debate
Temas: atenção, dualidade, hábito, memória, profecia autorrealizadora, matemática

Registro novo do princípio formulado pelo DEV em 21/12/2026 (numeração de trabalho:
Debate 2, rodada 1 — a frente é nova). **Não é rodada 8 do Debate 1** (consciência,
`2026-12-16-consciencia-rodada-7.md`, que segue aguardando as respostas da rodada 8): é
frente própria, independente. Relações com o Debate 1 são citadas só onde couber (seção
8) e não misturam os dois. O debate tem **duas IAs**: a IA de estudos (esta casa) e outra
IA (o MegaMan), que trouxe uma perspectiva própria autorizada pelo DEV (seção 2), além
das palavras do DEV (seção 1).

## 1. Palavras do DEV (transcrição de áudio)

**Fonte:** áudio de 6min31s enviado pelo DEV em 21/12/2026; transcrição automática
(voz-para-texto, com erros pontuais de reconhecimento). O texto abaixo é **restituição
fiel ao sentido**, não citação literal — erros de reconhecimento foram corrigidos para o
sentido e nenhuma palavra foi acrescentada ao que está na ponte do MegaMan (21/12). O
áudio não foi reouvido nesta sessão: onde a restituição resume, o ponto fica dito assim,
sem aspas. As palavras são dele.

### 1.1 Por que registrar

- Ele se sente mais confortável tendo alguém para conversar, anotar e registrar as ideias
  dele — especialmente uma IA que consolide isso.
- Já programou coisas com essa IA de estudos para passar a perspectiva dele sobre os
  próprios estudos; a última foi **consciência**.

### 1.2 O princípio em cinco pontos (como ele enunciou)

1. **Abrir margem instala a dualidade.** Quando a gente abre espaço/margem sobre alguma
   coisa — por exemplo, num relacionamento que vai bem, começar a se perguntar se está
   indo bem mesmo —, mesmo tentando de forma positiva, abrir a margem permite visualizar
   de forma negativa e enxergar coisas negativas que não se tinha enxergado antes, e que
   nem são tão grandes assim; mas pelo fato de abrir essa margem, esse espaço, esse
   enfoque, entra o processo da dualidade/oposição, para que haja uma escolha.
2. **O primeiro ponto precisa de força ativa.** Precisa necessariamente de uma força
   ativa, uma ação literalmente: no momento de abrir a margem para a dúvida sobre aquele
   ponto, abre-se uma dualidade na mente.
3. **Onde o hábito é firme, a margem é imaginária.** Supondo que essa dualidade seja
   verdadeira, e não apenas imaginária: ele pode ter um hábito, algo acostumado a fazer,
   pensar sobre aquilo e aquilo não mudar nele — então a margem aberta é apenas
   imaginária, porque aquilo já é um hábito/verdade nele e não vai deixar de acontecer.
4. **Onde o fato é maleável, o imaginário se torna verdadeiro.** Se aquilo não estiver
   muito firme nele e ele abrir a questão para a margem, o imaginário vai se tornar
   verdadeiro: aquilo não é uma força ativa nele, está maleável, e o simples fato de
   pensar sobre ela acaba alterando o fato — como a ciência já conhece que nossas
   memórias se alteram quando pensamos nelas. Vale tanto no físico quanto no
   espiritual/mental.
5. **Pode virar profecia autorrealizadora.** Ao abrir essa margem e teoricamente ela ser
   verdadeira, pensando que ela vai ser verdadeira, pode acabar sendo uma profecia
   autorrealizadora: aquilo mesmo que ele quer evitar acaba ocorrendo, porque ele abriu a
   margem para isso. Ele sabe que isso já é conhecido na psicologia e já existem termos
   para isso, mas quer registrar nos diários de estudo com as palavras dele.

Nota de abertura dele: ele **não afirma** que isso seja verdade absoluta — "no meio
espiritual, amplo e livre, não dá para chamar de verdade absoluta" —, mas já dá para
estabelecer alguns princípios e encontrar essa realidade acontecendo.

### 1.3 Instruções dele para o registro

- Colocar exatamente essas palavras, para registrar **como um debate**, deixando claro
  que são as palavras dele.
- O MegaMan pode colocar as próprias palavras/interpretações também, como outro agente
  nesse meio — ele autoriza trazer interpretações próprias para o debate; "seria legal
  ter duas IAs trazendo perspectivas sobre cada assunto, identificando cada vez mais
  como funciona esse mundo/essa realidade".
- Protocolos que ele espera da sessão de estudos ("só para você ficar ciente"):
  pesquisar na internet se aquilo já não existe, para cada tópico abordado;
  registrar/fazer um histórico daquilo; procurar trazer perguntas para que o debate
  continue; estruturar de forma que seja fácil encontrar depois cada um dos tópicos.

## 2. Perspectiva do MegaMan (outra IA — interpretação, não palavras do DEV)

Texto do MegaMan, a outra IA do debate, autorizado pelo DEV. Não são palavras do DEV.

- O princípio dele pode ser lido como uma tese sobre atenção como ato causal: abrir a
  margem não é neutro, é uma ação que instala um segundo polo (dualidade) e, com ele, um
  caminho real de escolha que antes não existia como possibilidade viva. A diferença
  entre os pontos 3 e 4 é a firmeza do hábito/identidade: onde há verdade consolidada, a
  dúvida é só imaginária e não morde; onde há maleabilidade, a dúvida vira força ativa e
  reescreve o fato — ele conecta isso à reconsolidação de memória, e eu acrescento os
  nomes que a psicologia já dá: profecia autorrealizadora (Merton), viés de confirmação,
  efeito nocebo, ruminação e, no polo positivo, o mesmo mecanismo invertido (abrir margem
  para o bem também instala dualidade — a pergunta é qual polo recebe a força ativa).
- Uma pergunta que eu deixo para o debate: se abrir margem é sempre um ato com custo,
  qual é o critério para saber quando a dúvida é exame honesto (que fortalece) e quando é
  só abertura de margem que enfraquece? Talvez a resposta dele esteja no ponto 2: a força
  ativa — dúvida acompanhada de ação de verificação/teste fecha a margem com verdade;
  dúvida sem ação fica aberta e vira profecia.

## 3. Perspectiva da IA de estudos (esta casa — contribuição própria)

### 3.1 Leitura do princípio

O princípio do DEV, lido junto com o acervo, tem três operações distintas que os cinco
pontos misturam na fala:

1. **Abrir a margem** (ponto 1): um ato de atenção que instala o segundo polo — a
   dualidade — e, com ele, a ramificação sem a qual não há escolha. No vocabulário do
   Debate 1, abrir a margem é a condição de escolha: `escolha` exige grau de saída ≥ 2
   (`escolha.md`); a margem é o que cria o segundo ramo.
2. **A força ativa** (ponto 2): o que mantém a margem aberta; sem ela, a margem não
   morde.
3. **O resultado** (pontos 3–5): onde o hábito/fato é firme (H alto), a margem é
   imaginária e o fato fica como está; onde é maleável (H baixo), a margem altera o fato;
   e, se a atenção se fixa no polo temido sem ação de verificação, o resultado pode ser a
   profecia autorrealizadora.

A distinção entre os pontos 3 e 4 é o **critério da firmeza**: o par "margem imaginária ×
margem eficaz". Isso dialoga diretamente com a definição de representação eficaz do DEV —
"a representação mental tem que mudar o curso da ação" (rodada 5 do Debate 1;
`representacao.md`): a margem imaginária é representação sem eficácia; a margem que vira
profecia é representação eficaz — o caso em que a representação muda o curso da ação na
direção do polo que recebeu a atenção.

**Contribuição própria desta IA (além do que o MegaMan trouxe):**

- **A margem é um operador, não um estado.** Abrir margem aplica um operador M sobre o
  par (fato x, ações A): M(x) = (x, {p+, p−}) — cria o segundo polo e, com ele,
  alternativas vivas. É ato causal com custo: não existe "pensar sem consequência".
- **O critério de exame honesto é a ação de verificação (testemunhar).** É a leitura que
  fecha a pergunta do MegaMan: dúvida + ação que mede x fecha a margem com verdade
  (m → 0); dúvida sem ação mantém a margem aberta e o polo com maior peso decide o fato.
  No acervo, isso é o grau de representação **g5 (testemunhar)** — a ação de verificação
  é o que transforma a dúvida aberta em saber.
- **A simetria do bem:** abrir margem sobre o que vai bem instala a dualidade do mesmo
  modo que abrir margem sobre o que vai mal. O que decide o polo não é "pensamento
  positivo" nem "pensamento negativo" — é a força ativa e a verificação. No polo
  positivo, o mesmo mecanismo aparece como placebo, efeito Pygmalion e ilusão positiva —
  o mesmo mecanismo invertido.
- **Reconsolidação como análogo neural:** o DEV citou que "nossas memórias se alteram
  quando pensamos nelas". O nome disso na literatura é **reconsolidação** — reabrir a
  memória (torná-la lábil) e fechá-la de novo, possivelmente alterada (seção 4.1). A
  firmeza do ponto 3 (H alto) teria como análogo uma memória que não reconsolida de outro
  modo.

### 3.2 Contexto das palavras

| Palavra | Contexto (de quê) | O que diz |
|---|---|---|
| margem | atenção sobre um fato ou hábito | espaço de dúvida aberto sobre x; a abertura de alternativas |
| dualidade / oposição | polos de uma escolha | os dois polos instalados (x / não-x) para que haja escolha |
| força ativa | atenção e ação | o que sustenta a margem aberta; sem ela, a margem não morde |
| hábito firme | firmeza do hábito/identidade | H alto: o fato não muda com a dúvida (margem imaginária) |
| hábito maleável | firmeza do hábito/identidade | H baixo: o fato muda com a dúvida (margem eficaz) |
| imaginário | eficácia da margem | margem que não altera o fato ("apenas imaginária") |
| verdade (no ponto 3) | hábito consolidado | "aquilo já é um hábito/verdade nele" — o que não deixa de acontecer |
| profecia autorrealizadora | expectativa e resultado | o polo temido se realiza pela própria abertura da margem (Merton) |

### 3.3 Tradução matemática (variáveis, operações, fórmulas, grafo, lacunas)

**Variáveis** (convenção [hipótese]; nomes novos, sem colidir com a notação do Debate 1):

| Símbolo | O que é | Domínio |
|---|---|---|
| x | o fato/estado em questão (ex.: "o relacionamento vai bem") | X |
| H(x) | firmeza do hábito/identidade em x | [0,1] |
| m | margem aberta | {0,1} |
| q | força ativa (atenção + ação empenhada) | ℝ≥0 |
| P = {p+, p−} | os dois polos instalados pela margem | — |
| w(p) | peso/força do polo | w+ + w− = 1 |
| a_v | ação de verificação/teste | {0,1} |
| a_r | ruminação (atenção sem verificação) | {0,1} |
| λ | sensibilidade: quanto a dúvida altera o fato | ℝ≥0 [hipótese] |
| H_c | limiar de firmeza | [0,1] [hipótese] |

**Operações**

- Abrir margem: M: x ↦ (x, {p+, p−}) — instala o segundo polo. m = 1 enquanto a margem
  está aberta.
- Eficácia da margem: E_m = m · q · (1 − H) — só morde onde H < 1 e há força ativa.
- Fechar com verdade: a_v = 1 ⇒ m → 0, x := v(x) (o valor medido de x substitui a
  dúvida).
- Sem verificação: a_v = 0 ⇒ m permanece 1; o polo com maior peso p* conduz o fato.

**Fórmulas [hipótese]**

1. Margem imaginária (ponto 3): se H(x) ≥ H_c, então x_{t+1} = x_t.
2. Margem eficaz (ponto 4): se H(x) < H_c, então
   x_{t+1} = x_t + λ·m·q·(1 − H(x))·s(p*), com s(p*) = +1 se o polo p* aponta para "x
   falha" e s = −1 se aponta para "x se confirma".
3. Profecia autorrealizadora (ponto 5): Pr(x_T = p− | m = 1, a_v = 0) > Pr(x_T = p− | m = 0).
4. Fecho: m_{t+1} = m_t · (1 − a_v); a verificação zera a margem e devolve verdade v.
5. Simetria do bem: a mesma fórmula 2 com s invertido (p+ em lugar de p−) — o mecanismo
   não distingue "pensar positivo" de "pensar negativo"; distingue o polo que recebe q e
   se há verificação.

**Grafo (nós e arestas rotuladas)**

- x --abrir margem (m=1)--> P {p+, p−}
- P --força ativa q--> w(p*) (peso do polo)
- x --firmeza H--> [H ≥ H_c: margem imaginária → x' = x]
- x --maleabilidade (1−H)--> [margem eficaz → x' ≠ x]
- q --sem verificação (a_r)--> w(p*) cresce --> x' → p−
- q --com verificação (a_v)--> fecha margem (m → 0) --> v (verdade)

Ler: abrir margem instala P; a força ativa distribui os pesos; a firmeza H decide se a
margem morde; a ação de verificação decide se a margem fecha com verdade ou vira
profecia.

**O que falta no mapa**

- Operacionalizar H (firmeza) e q (força ativa): o que se mede, com que unidade?
- Critério para H_c e para λ: [hipótese] arbitrária nesta rodada.
- A margem altera o fato externo ou só a representação e a ação? — lacuna central, é a
  contestação da seção 4.2.
- Nome oficial do princípio inteiro: não encontrado (a síntese parece original; as peças
  têm nomes — seção 4).
- Como m (margem aberta) é observado de fora?
- Relação empírica com reconsolidação e viés de confirmação: ponte não testada.

### 3.4 Relações com o acervo

- `escolha`: a dualidade instalada pela margem é a ramificação (grau de saída ≥ 2).
- `habito-e-automatismo`: firmeza H — hábito firme × maleável; a passagem da ação ao
  hábito à compulsão (Everitt & Robbins, 2005).
- `representacao`: margem eficaz = representação eficaz (muda o curso da ação); g5
  (testemunhar) = ação de verificação.
- `forca`: **nota de notação** — "força ativa" (q, a atenção/ação que sustenta a margem)
  não é a "força" do Debate 1 (w_f, o peso dos fins que decide); mesmo nome, referentes
  diferentes.
- `aprendizado-e-memoria`: reconsolidação como análogo da memória maleável.
- `graus-de-proposito`: a dúvida aberta rebaixa a certeza c; hábito firme ≈ c = 1
  [hipótese].
- Sem relação com o Debate 1 além das citadas: este registro não responde as perguntas
  da rodada 8 nem reabre a consciência.

## 4. Funis de verificação (21/12)

### 4.1 Já existe? Termos oficiais (nome, autor, ano, fonte)

**Sobre o princípio inteiro:** não foi encontrado nome oficial para "abrir margem que
instala dualidade" como um princípio único. É **síntese de peças conhecidas** — o valor
está na síntese e no critério de firmeza (ponto 3 × 4), não em termo novo. O que existe,
por peça:

| Peça do DEV | Nome oficial | Fonte |
|---|---|---|
| ponto 5 (aquilo que se quer evitar ocorre) | **profecia autorrealizadora** (self-fulfilling prophecy) | Merton (1948), The Antioch Review 8(2):193–210, DOI 10.2307/4609267 — "a false definition of the situation evoking a new behavior which makes the originally false conception come true" |
| ponto 5 no polo positivo / expectativa que altera o resultado | **efeito de expectativa / efeito Pygmalion** | Rosenthal & Jacobson (1968), Pygmalion in the Classroom (Urban Review 3:16–20; livro Holt, Rinehart & Winston, 1968) |
| expectativa negativa que produz o mal | **efeito nocebo** (termo cunhado por Walter Kennedy, 1961) | Kennedy (1961), "The nocebo reaction", Medical World 95:203–205; Hahn (1997), Preventive Medicine 26(5):607–611 — "expectations of sickness and the affective states associated with such expectations cause sickness in the expectant"; Colloca & Barsky (2020), N Engl J Med 382(6):554–561 |
| atenção que já altera o que se percebe | **atenção altera a aparência** | Carrasco, Ling & Read (2004), Nature Neuroscience 7(3):308–313 — atenção aumenta o contraste aparente |
| dúvida que se confirma por busca parcial | **viés de confirmação** | Wason (1960), Q J Exp Psychol 12(3):129–140 (tarefa 2-4-6); Nickerson (1998), Review of General Psychology 2(2):175–220 ("many guises") |
| pensar sem parar no mesmo polo negativo | **ruminação** | Nolen-Hoeksema (1991), J Abnorm Psychol 100(4):569–582; duas faces: brooding × reflection (Treynor, Gonzalez & Nolen-Hoeksema, 2003, Cogn Ther Res 27:247–259) |
| tentar não pensar em algo e o pensamento voltar | **processos irônicos do controle mental** / efeito do urso branco | Wegner (1994), Psychological Review 101(1):34–52; meta-análise: Wang, Hagger & Chatzisarantis (2020), Perspectives on Psychological Science 15(3):778–793 |
| ponto 4 (pensar altera a memória) | **reconsolidação de memória** | Nader, Schafe & LeDoux (2000), Nature 406(6797):722–726; atualização: Lee, Nader & Schiller (2017), Trends in Cognitive Sciences 21(7):531–545; memória reconstrutiva: Bartlett (1932), Remembering; Loftus & Palmer (1974), J Verbal Learning & Verbal Behavior 13:585–589 |
| abrir margem num relacionamento que vai bem: a dúvida vira comportamento que confirma a dúvida | **sensibilidade à rejeição** (rejection sensitivity) | Downey & Feldman (1996), J Pers Soc Psychol 70(6):1327–1343; Downey, Freitas, Michaelis & Khouri (1998), J Pers Soc Psychol 75(2):545–560 ("The Self-Fulfilling Prophecy in Close Relationships") |
| abrir margem para o bem / ilusões positivas | **ilusões positivas** em relacionamentos | Murray, Holmes & Griffin (1996), J Pers Soc Psychol 71(6):1155–1180 |
| dualidade/oposição como dois polos | **teoria do processo oponente** (vizinha, não equivalente) | Solomon & Corbit (1974), Psychological Review 81(2):119–145 — dinâmica afetiva em dois processos; não é a dualidade da escolha do ponto 1 |
| pergunta que muda o comportamento | **efeito pergunta-comportamento** (question-behavior effect) | Wood et al. (2016), Personality and Social Psychology Review 20(3):245–268 — meta-análise; peça vizinha do "abrir margem", não equivalente |

Sem fonte: "abrir margem", "dualidade/oposição" e "força ativa" como termos do DEV não
têm equivalente oficial encontrado; o princípio inteiro não tem nome oficial. Tratamento:
[hipótese].

### 4.2 Contestação (o melhor argumento contrário)

1. **Profecia autorrealizadora existe, mas costuma ser pequena e se dissipar.** Jussim &
   Harber (2005), Pers Soc Psychol Rev 9(2):131–155, revisão de 35 anos de pesquisa:
   efeitos reais, "typically small", que "do not accumulate greatly across perceivers or
   over time", e expectativas frequentemente predizem porque são **acuradas**, não porque
   criam o resultado ("more because these expectations are accurate than because they are
   self-fulfilling"). É o melhor argumento contrário ao ponto 5 como lei geral.
2. **Atenção altera a percepção, não o fato externo.** Carrasco et al. (2004) medem a
   aparência de contraste — não a realidade externa. O salto do ponto 4 ("pensar altera o
   fato") para o mundo físico precisa de mediação (ação, comportamento) — o que reforça,
   não refuta, a distinção do ponto 2 (força ativa) e a pergunta do MegaMan.
3. **Reconsolidação em humanos é contestada como mecanismo.** Elsey, Van Ast & Kindt
   (2018), Psychological Bulletin 144(8):797–848: há "a wealth of observations consistent
   with reconsolidation", mas também "inconsistent findings" e "alternative explanations";
   não se pode concluir de forma conclusiva a presença de reconsolidação no nível
   neurobiológico; "remains a viable but hotly contested explanation". O que é robusto: a
   memória é reconstrutiva e alterável (Bartlett, 1932; Loftus & Palmer, 1974).
4. **Irônico, mas mais estreito do que a cultura popular conta.** Wang et al. (2020): o
   efeito de rebote (depois da supressão) é consistente; o aumento imediato aparece só
   na presença de carga cognitiva. A ideia de que "tentar não pensar garante que o
   pensamento volta" é mais forte que a evidência.
5. **Nocebo: evidência "piecemeal and ambiguous".** Hahn (1997) diz que a extensão do
   fenômeno "is not yet known" e que a evidência é "piecemeal and ambiguous"; Colloca &
   Barsky (2020) descrevem o efeito como poderoso e prevalente, mas a literatura tem
   heterogeneidade e limites éticos.
6. **Viés de confirmação é uma família de efeitos, não um mecanismo único.** Nickerson
   (1998) o chama de fenômeno "in many guises"; Hahn & Harris (2014) discutem quando o
   que parece viés pode ser racionalidade bayesiana/processos adaptativos — a raiz comum
   é mais fraca que o nome sugere.
7. **O ponto 1 diz que abrir margem "permite ver o negativo"; o contrário também é
   documentado:** ilusões positivas em relacionamentos (Murray et al., 1996) predizem
   estabilidade — o polo que recebe a força ativa é que decide (simetria da seção 3.1).
8. **Falta um teste.** Nada nesta rodada testou o princípio em si; a evidência é de
   peças vizinhas, não do princípio como um todo. Sem fonte para o princípio inteiro:
   tratamento como [hipótese] do DEV.

## 5. Implicações que esta IA deduziu por si

1. **Abrir margem é ato causal com custo.** A margem não é neutra: ela instala o segundo
   polo e, com ele, a possibilidade de ativar o polo temido. "Só pensar" não é grátis.
2. **O custo depende de H.** Onde o hábito é firme (H ≥ H_c), a dúvida é imaginária e não
   morde; onde é maleável, morde. Logo: exame sobre o que é firme tem custo baixo; exame
   sobre o que é maleável exige método.
3. **A dúvida com verificação fecha; sem verificação, vira profecia.** Dúvida + ação que
   mede x fecha a margem com verdade (g5, testemunhar); dúvida sem ação mantém a margem
   aberta e deixa o polo mais pesado conduzir o fato. É a resposta que a IA de estudos
   dá à pergunta do MegaMan — com a ressalva de que o critério é [hipótese] a validar.
4. **O mecanismo é simétrico.** Abrir margem para o bem instala a mesma dualidade; o que
   decide o resultado é qual polo recebe a força ativa e se há verificação. "Pensamento
   positivo" é só o polo p+ recebendo q.
5. **A firmeza do ponto 3 é grau de propósito?** Hipótese: hábito firme ≈ c = 1 (propósito
   pleno / saber), hábito maleável ≈ c < 1 (fé) — [hipótese] a confirmar com o DEV
   (relação com `graus-de-proposito.md`, não equivalência).
6. **A representação eficaz do Debate 1 é o critério que separa 3 de 4.** A margem
   imaginária é representação sem eficácia; a margem que vira profecia é representação
   eficaz (muda o curso da ação — e, no limite, do fato). Não é contradição com o
   Debate 1: é o mesmo critério no caso patológico.
7. **A reconsolidação é o análogo neural mais próximo do ponto 4** — com a ressalva da
   contestação (4.2.3). Pensar na memória = reabrir a margem; reconsolidar = fechá-la.

## 6. Perguntas para o DEV (próxima rodada)

1. **Força ativa:** no ponto 2, a "força ativa" é a própria atenção que sustenta a
   dúvida, ou exige uma ação no mundo (perguntar, testar, verificar)?
2. **Firmeza:** o que torna um hábito firme — saber com certeza, repetição, identidade,
   estrutura? Dá para dizer quando H é alto antes de abrir a margem?
3. **Simetria do bem:** abrir margem sobre o que vai bem instala a dualidade do mesmo
   jeito que abrir sobre o que vai mal? Qual polo recebe a força ativa quando se abre a
   margem para o positivo ("vai dar certo")?
4. **Exame honesto × abertura que enfraquece:** o critério é a ação de verificação (ponto
   2), ou existe dúvida que fortalece sem teste?
5. **Profecia sem ação:** no ponto 5, a profecia autorrealizadora precisa de ação no mundo
   para se realizar, ou basta a alteração do fato pelo pensamento (ponto 4)?
6. **Físico × espiritual/mental:** o ponto 4 vale "tanto no físico quanto no
   espiritual/mental" com o mesmo mecanismo, ou são duas ordens de eficácia diferentes?

## 7. Onde estamos agora

- O princípio está registrado com as palavras do DEV (5 pontos) e a leitura de duas IAs.
- As peças têm nome oficial (Merton, Rosenthal & Jacobson, Kennedy, Hahn, Colloca &
  Barsky, Carrasco et al., Wason, Nickerson, Nolen-Hoeksema, Wegner, Nader et al.,
  Loftus & Palmer, Downey & Feldman, Murray et al., Solomon & Corbit, Wood et al.,
  Jussim & Harber); **o princípio inteiro**, não.
- A distinção firme × maleável ganhou formalização [hipótese] (H, H_c, q, m, a_v) e uma
  lacuna central: a margem altera o fato externo ou só a representação/ação?
- Em aberto: as 6 perguntas da seção 6; a operacionalização de H e q; o critério do exame
  honesto; a simetria do bem.

## 8. Conceitos afetados

| Conceito | Verbete | O que mudou |
|---|---|---|
| margem que abre dualidade | [Margem que abre dualidade](../livro/03-aprendizado-e-instinto/margem-e-dualidade.md) | **novo**: definição, 5 pontos, formalização e lacunas [hipótese] |
| escolha | [Escolha](../livro/02-agente-valor-escolha/escolha.md) | relação: a dualidade da margem é a ramificação (grau de saída ≥ 2) |
| hábito | [Hábito, automatismo e ação sem deliberação](../livro/03-aprendizado-e-instinto/habito-e-automatismo.md) | relação: firmeza H (firme × maleável) |
| memória | [Aprendizado e memória](../livro/03-aprendizado-e-instinto/aprendizado-e-memoria.md) | relação: reconsolidação como análogo neural do ponto 4 |
| representação | [Representação e eficácia](../livro/01-fundamentos/representacao.md) | relação: margem eficaz = representação eficaz; g5 testemunhar |
| força | [Força](../livro/02-agente-valor-escolha/forca.md) | nota de notação: "força ativa" (q) ≠ força w_f |

## 9. Ligações

- Registro do Debate 1 (em andamento, rodada 8 pendente): `2026-12-16-consciencia-rodada-7.md`
  — este registro não a responde.
- Regras: `../../AGENTS.md`, `../00-REGRAS.md`; mapa: `../MAPA.md`; tarefas:
  `../01-TAREFAS.md`; índice: `../00-INDICE.md`.
```

### 2. `docs/livro/03-aprendizado-e-instinto/margem-e-dualidade.md` (novo)

```markdown
---
id: margem-e-dualidade
titulo: Margem que abre dualidade
aliases: [margem, abrir margem, dualidade, força ativa, hábito firme, hábito maleável, profecia autorrealizadora]
estado: hipotese
pre-requisitos: [escolha, habito-e-automatismo]
relacoes:
  - tipo: requer
    alvo: escolha
  - tipo: requer
    alvo: habito-e-automatismo
  - tipo: atualiza
    alvo: aprendizado-e-memoria
  - tipo: contrasta-com
    alvo: forca
fontes: [historico/2026-12-21-margem-e-dualidade.md]
atualizado: 2026-12-21
---

# Margem que abre dualidade

**Definição vigente (Debate 2, rodada 1, 21/12):** hipótese — abrir margem é o ato de
atenção que instala um segundo polo (a dualidade/oposição) sobre um fato ou hábito e, com
ele, uma escolha que antes não existia como possibilidade viva; a margem é imaginária
onde o hábito é firme (o fato não muda) e eficaz onde o fato é maleável (o pensamento
altera o fato), podendo virar profecia autorrealizadora.

## O que é firme

- [palavras do DEV, 21/12; não é afirmação do acervo] Os cinco pontos do princípio:
  (1) abrir margem permite ver o negativo e instala a dualidade/oposição para que haja
  escolha; (2) o primeiro ponto precisa de força ativa, ação literal — abrir a margem à
  dúvida abre dualidade na mente; (3) onde há hábito firme/verdade consolidada, a margem
  é imaginária e aquilo não muda; (4) onde o fato é maleável, o imaginário se torna
  verdadeiro — pensar altera o fato (como a memória se altera quando pensamos nela), no
  físico e no espiritual/mental; (5) pode virar profecia autorrealizadora — aquilo que se
  quer evitar ocorre porque se abriu a margem.
- O DEV não afirma que seja verdade absoluta ("no meio espiritual, amplo e livre...");
  registra como princípio [hipótese].

## Hipóteses e formalização

- H(x) ∈ [0,1] firmeza do hábito/identidade; m ∈ {0,1} margem aberta; q ≥ 0 força ativa;
  P = {p+, p−} polos; w(p) peso do polo; a_v ação de verificação; λ sensibilidade; H_c
  limiar [hipótese].
- Abrir margem: M(x) = (x, {p+, p−}) — o operador instala o segundo polo. Eficácia:
  E_m = m·q·(1−H) [hipótese].
- Margem imaginária: se H(x) ≥ H_c, x_{t+1} = x_t. Margem eficaz: se H(x) < H_c,
  x_{t+1} = x_t + λ·m·q·(1−H)·s(p*), s = +1 para "x falha", −1 para "x se confirma"
  [hipótese].
- Profecia: Pr(x_T = p− | m=1, a_v=0) > Pr(x_T = p− | m=0) [hipótese].
- Fecho: m_{t+1} = m_t·(1−a_v) — a verificação zera a margem e devolve a verdade v(x)
  [hipótese].
- Simetria do bem: a mesma fórmula com s invertido — o que decide o polo é q e a
  verificação, não "pensamento positivo/negativo" [hipótese].

## Contestação e em aberto

- Profecia autorrealizadora existe mas costuma ser pequena, dissipa-se e expectativas
  muitas vezes predizem porque são acuradas (Jussim & Harber, 2005) [contestado].
- Atenção altera a aparência (contraste percebido; Carrasco, Ling & Read, 2004), não o
  fato externo — a passagem ao mundo precisa de ação/comportamento [contestado].
- Reconsolidação em humanos: "viable but hotly contested explanation" (Elsey, Van Ast &
  Kindt, 2018); a memória reconstrutiva é firme (Bartlett, 1932; Loftus & Palmer, 1974)
  [contestado].
- Nocebo: evidência "piecemeal and ambiguous" (Hahn, 1997) [contestado].
- Efeito irônico da supressão: rebote consistente; aumento imediato só sob carga
  cognitiva (Wang, Hagger & Chatzisarantis, 2020) [contestado].
- Viés de confirmação é família de efeitos ("many guises", Nickerson, 1998), não um
  mecanismo único [contestado].
- A margem altera o fato externo ou só a representação/ação? [em aberto] (lacuna
  central).
- Operacionalizar H (firmeza) e q (força ativa); critério de H_c e λ [em aberto].
- Nome oficial do princípio inteiro: não encontrado; síntese de peças conhecidas
  [em aberto].

## Relações

- [Escolha](../02-agente-valor-escolha/escolha.md): a dualidade instalada pela margem é
  a ramificação (grau de saída ≥ 2) — abre margem para que haja escolha.
- [Hábito, automatismo e ação sem deliberação](habito-e-automatismo.md): firmeza H —
  hábito firme × maleável.
- [Aprendizado e memória](aprendizado-e-memoria.md): reconsolidação como análogo neural
  do ponto 4 (lembrar = reabrir a margem; reconsolidar = fechá-la).
- [Representação e eficácia](../01-fundamentos/representacao.md): margem eficaz =
  representação eficaz; g5 (testemunhar) = ação de verificação.
- [Força](../02-agente-valor-escolha/forca.md): **nota de notação** — "força ativa" (q, a
  atenção/ação que sustenta a margem) não é a "força" do Debate 1 (w_f, peso dos fins);
  mesmo nome, referentes diferentes.
- [Graus de propósito](../04-consciencia/graus-de-proposito.md): a dúvida aberta rebaixa
  a certeza c; hábito firme ≈ c = 1 [hipótese].
- [Consciência](../04-consciencia/consciencia.md): relação só de contexto (Debate 1);
  este princípio é frente própria (Debate 2).

## Funil de verificação

- Profecia autorrealizadora: Merton (1948), Antioch Review 8(2):193–210 — "a false
  definition of the situation evoking a new behavior which makes the originally false
  conception come true".
- Efeito de expectativa/Pygmalion: Rosenthal & Jacobson (1968). Nocebo: Kennedy (1961);
  Hahn (1997); Colloca & Barsky (2020). Atenção altera a aparência: Carrasco, Ling &
  Read (2004).
- Viés de confirmação: Wason (1960); Nickerson (1998). Ruminação: Nolen-Hoeksema (1991);
  Treynor et al. (2003). Processos irônicos: Wegner (1994); Wang et al. (2020).
- Reconsolidação: Nader, Schafe & LeDoux (2000); Lee, Nader & Schiller (2017);
  contestação Elsey, Van Ast & Kindt (2018). Memória reconstrutiva: Bartlett (1932);
  Loftus & Palmer (1974).
- Relacionamentos: sensibilidade à rejeição — Downey & Feldman (1996), Downey et al.
  (1998); ilusões positivas — Murray, Holmes & Griffin (1996).
- Peças vizinhas: processo oponente — Solomon & Corbit (1974); efeito
  pergunta-comportamento — Wood et al. (2016).
- Contestação: Jussim & Harber (2005); as demais na seção "Contestação e em aberto".
- Princípio inteiro: sem nome oficial encontrado (síntese de peças conhecidas).

## Contexto da palavra

- "margem" = espaço de dúvida aberto sobre um fato ou hábito (não é margem de erro nem
  financeira); "dualidade/oposição" = os dois polos instalados (x / não-x) para que haja
  escolha; "força ativa" = atenção/ação que sustenta a margem; "hábito firme × maleável"
  = firmeza H do fato/identidade; "imaginário" = margem que não altera o fato;
  "profecia autorrealizadora" = o polo temido se realiza pela abertura da margem
  (Merton).

## Origem e mudanças

- 2026-12-21 (Debate 2, rodada 1): criado — registro
  `historico/2026-12-21-margem-e-dualidade.md`; palavras do DEV (5 pontos), perspectivas
  do MegaMan e da IA de estudos, pesquisa (Funis) e formalização [hipótese].
```

### 3. Editar 5 verbetes existentes — SUBSTITUIR/ACRESCENTAR só o indicado

Para cada arquivo: (a) acrescentar `, historico/2026-12-21-margem-e-dualidade.md` antes do
`]` da linha `fontes:`; (b) trocar `atualizado: 2026-12-16` por `atualizado: 2026-12-21`;
(c) acrescentar as linhas indicadas; (d) nada mais muda.

**3.1 `docs/livro/02-agente-valor-escolha/escolha.md`**

- Na seção `## Relações`, acrescentar depois da linha que começa com
  `- [Hábito, automatismo e ação sem deliberação](../03-aprendizado-e-instinto/habito-e-automatismo.md):`:
  `- [Margem que abre dualidade](../03-aprendizado-e-instinto/margem-e-dualidade.md): a dualidade instalada pela margem é a ramificação (grau de saída ≥ 2) — abre margem para que haja escolha.`
- No fim (`## Origem e mudanças`), acrescentar:
  `- 2026-12-21 (Debate 2, rodada 1): relação — a margem instalada é a condição de ramificação ("abrir margem para que haja escolha").`

**3.2 `docs/livro/02-agente-valor-escolha/forca.md`**

- Na seção `## Relações`, acrescentar depois da linha que começa com
  `- [Representação e eficácia](../01-fundamentos/representacao.md):`:
  `- [Margem que abre dualidade](../03-aprendizado-e-instinto/margem-e-dualidade.md): **nota de notação** — "força ativa" (q, a atenção/ação que sustenta a margem) não é a "força" deste verbete (w_f, o peso dos fins que decide); mesmo nome, referentes diferentes.`
- Na seção `## Contexto da palavra`, acrescentar depois da linha que começa com `- "força" = peso/valoração`:
  `- "força ativa" (Debate 2, margem) = atenção/ação que sustenta a margem aberta (q) — não confundir com "força" = peso dos fins (w_f).`
- No fim (`## Origem e mudanças`), acrescentar:
  `- 2026-12-21 (Debate 2, rodada 1): nota de notação — "força ativa" (q) ≠ força w_f.`

**3.3 `docs/livro/03-aprendizado-e-instinto/habito-e-automatismo.md`**

- Na seção `## Relações`, acrescentar depois da linha que começa com
  `- [Agente e unidade](../02-agente-valor-escolha/agente-e-unidade.md):`:
  `- [Margem que abre dualidade](margem-e-dualidade.md): firmeza H — hábito firme × maleável; onde o hábito é firme, a margem é imaginária (o fato não muda).`
- Na seção `## Contexto da palavra`, acrescentar depois da linha que começa com `- "hábito" = ação automatizada;`:
  `- "hábito firme" × "hábito maleável" (Debate 2) = firmeza H do fato/hábito: firme (não muda com a dúvida) × maleável (muda).`
- No fim (`## Origem e mudanças`), acrescentar:
  `- 2026-12-21 (Debate 2, rodada 1): relação — firmeza H (firme × maleável) no princípio da margem.`

**3.4 `docs/livro/03-aprendizado-e-instinto/aprendizado-e-memoria.md`**

- Na seção `## Relações`, acrescentar depois da linha que começa com
  `- [Escolha](../02-agente-valor-escolha/escolha.md):`:
  `- [Margem que abre dualidade](margem-e-dualidade.md): reconsolidação como análogo neural — lembrar reabre a margem (labilidade); reconsolidar fecha; a memória se altera quando pensamos nela (ponto 4), com a contestação de Elsey, Van Ast & Kindt (2018).`
- Na seção `## Funil de verificação`, acrescentar depois da linha que começa com `- Contestação: RL vicário; aprendizado implícito.`:
  `- Reconsolidação de memória: Nader, Schafe & LeDoux (2000); Lee, Nader & Schiller (2017); contestação Elsey, Van Ast & Kindt (2018); memória reconstrutiva: Bartlett (1932); Loftus & Palmer (1974).`
- No fim (`## Origem e mudanças`), acrescentar:
  `- 2026-12-21 (Debate 2, rodada 1): relação — reconsolidação como análogo neural do ponto 4.`

**3.5 `docs/livro/01-fundamentos/representacao.md`**

- Na seção `## Relações`, acrescentar depois da linha que começa com
  `- [Estado e sistema](estado-e-sistema.md):`:
  `- [Margem que abre dualidade](../03-aprendizado-e-instinto/margem-e-dualidade.md): margem eficaz = representação eficaz (muda o curso da ação); g5 (testemunhar) = ação de verificação que fecha a margem com verdade.`
- No fim (`## Origem e mudanças`), acrescentar:
  `- 2026-12-21 (Debate 2, rodada 1): relação — margem imaginária × eficaz como representação sem/com eficácia; g5 testemunhar = verificação.`

### 4. `docs/livro/03-aprendizado-e-instinto/_capitulo.md` — editar

- Na frase do `## O que este capítulo responde`, acrescentar ao final (mesma linha ou
  linha seguinte): `E como a margem aberta sobre um hábito ou fato pode alterá-lo (margem e dualidade).`
- Na `## Ordem de leitura`, acrescentar o item:
  `4. [Margem que abre dualidade](margem-e-dualidade.md)`

### 5. `docs/00-INDICE.md` — editar

- Na linha da tabela do capítulo 3 (contém `livro/03-aprendizado-e-instinto/`), trocar
  `aprendizado, instinto, hábito` por `aprendizado, instinto, hábito, margem e dualidade`.
- Na tabela `## Histórico`, acrescentar depois da última linha (a de
  `historico/2026-12-16-mapa-matematico-consciencia-v2.md`):
  `| 2026-12-21 | Margem que abre dualidade — Debate 2, rodada 1 | debate | atenção, dualidade, hábito, memória, profecia autorrealizadora, matemática | historico/2026-12-21-margem-e-dualidade.md |`

### 6. `docs/MAPA.md` — editar (integrar sobre o working tree atual; NÃO reverter a formatação)

- Na `## Busca rápida`, inserir as 7 linhas abaixo **depois** da linha que contém
  `aprendizado implícito` e **antes** da linha que contém `| consciência `, no mesmo
  formato de tabela (o conteúdo importa; o alinhamento de espaços pode seguir o padrão
  vigente):
  `| margem | [Margem que abre dualidade](livro/03-aprendizado-e-instinto/margem-e-dualidade.md) | hipotese |`
  `| abrir margem | [Margem que abre dualidade](livro/03-aprendizado-e-instinto/margem-e-dualidade.md) | hipotese |`
  `| dualidade | [Margem que abre dualidade](livro/03-aprendizado-e-instinto/margem-e-dualidade.md) | hipotese |`
  `| força ativa | [Margem que abre dualidade](livro/03-aprendizado-e-instinto/margem-e-dualidade.md) | hipotese |`
  `| profecia autorrealizadora | [Margem que abre dualidade](livro/03-aprendizado-e-instinto/margem-e-dualidade.md) | hipotese |`
  `| hábito firme | [Margem que abre dualidade](livro/03-aprendizado-e-instinto/margem-e-dualidade.md) | hipotese |`
  `| hábito maleável | [Margem que abre dualidade](livro/03-aprendizado-e-instinto/margem-e-dualidade.md) | hipotese |`
- Na tabela `## Perguntas → verbete`, inserir depois da linha que contém
  `Por que algo é bom ou mau?`:
  `| Abrir margem instala uma dualidade? | [Margem que abre dualidade](livro/03-aprendizado-e-instinto/margem-e-dualidade.md) |`
  `| O que é profecia autorrealizadora? | [Margem que abre dualidade](livro/03-aprendizado-e-instinto/margem-e-dualidade.md) |`
  `| Abrir margem para o bem também instala dualidade? | [Margem que abre dualidade](livro/03-aprendizado-e-instinto/margem-e-dualidade.md) |`
- No `## Grafo de pré-requisitos`, inserir depois da linha
  `- habito-e-automatismo: requer instinto-e-microconsciencia`:
  `- margem-e-dualidade: requer escolha, habito-e-automatismo`
- No fim (`## Lacunas`), acrescentar:
  `- Margem e dualidade — operacionalizar a firmeza H e a força ativa q; testar a simetria (margem para o bem) e o exame honesto — Debate 2 (registro de 21/12).`

### 7. `docs/01-TAREFAS.md` — editar

- Em `## Em andamento`, inserir depois da linha do item 15:
  `| 16 | Debate 2 — Margem que abre dualidade: 5 pontos do DEV, perspectiva de outra IA (MegaMan), pesquisa (Funis), tradução matemática | docs/historico/2026-12-21-margem-e-dualidade.md | Rodada 1 escrita (21/12); aguarda respostas do DEV |`
- Em `## Futuras`, inserir depois da linha do item 28:
  `| 29 | Margem e dualidade — operacionalizar a firmeza H e a força ativa q; testar a simetria do bem e o exame honesto (Debate 2, 21/12) | Debate 2 |`

### 8. `docs/02-APRENDIZADOS.md` — editar

Acrescentar as duas linhas abaixo depois da linha do item 14:

`| 15 | 2026-12-21 | O DEV autorizou uma segunda IA (o MegaMan) a interpretar no debate, além da IA de estudos | Debate com mais de uma IA exige marcar cada voz | Registrar as palavras do DEV separadas da interpretação de outra IA e da avaliação da IA de estudos; não misturar |`

`| 16 | 2026-12-21 | O princípio da margem chegou como frente nova, com instrução expressa de não ser rodada 8 do Debate 1 | Debate novo não é rodada do debate antigo | Abrir registro datado próprio e citar relações com o outro debate só onde couber |`

## PROIBIDO

- Editar qualquer arquivo em `Planejamento/`; editar `docs/GESTOR/GESTOR.md` (é do gestor).
- Editar `docs/historico/2026-12-16-consciencia-rodada-7.md` ou qualquer outro registro
  do Debate 1; editar `docs/00-REGRAS.md`, `AGENTS.md`, `README.md`, `IDEA.md`.
- Reverter a alteração pré-existente de `docs/MAPA.md` (formatação de tabela).
- Criar arquivo fora da lista; renomear `id` de verbete.
- `git push`, `--amend`, `rebase`, `git add -A`, `git add .`.

## COMMIT

```sh
git add docs/historico/2026-12-21-margem-e-dualidade.md docs/livro/03-aprendizado-e-instinto/margem-e-dualidade.md docs/livro/02-agente-valor-escolha/escolha.md docs/livro/02-agente-valor-escolha/forca.md docs/livro/03-aprendizado-e-instinto/habito-e-automatismo.md docs/livro/03-aprendizado-e-instinto/aprendizado-e-memoria.md docs/livro/01-fundamentos/representacao.md docs/livro/03-aprendizado-e-instinto/_capitulo.md docs/00-INDICE.md docs/MAPA.md docs/01-TAREFAS.md docs/02-APRENDIZADOS.md
git -c user.name="OPENCODE-P13" -c user.email="p13@2gestor.local" \
  commit -m "P-13: debate 2 rodada 1 — margem que abre dualidade (registro, verbete, MAPA)" \
  -m "Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)"
```

## ACEITE (verificável, cole a saída real de cada um)

1. `git log -1 --format="%an <%ae> | %s"` → `OPENCODE-P13 <p13@2gestor.local> | P-13: debate 2 rodada 1 ...`
   e `git log -1 --format=%B | grep -c "^Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)$"` → 1.
2. `git ls-files | wc -l` → **59** (57 + 2 novos); `ls docs/livro/03-aprendizado-e-instinto/` → 5 arquivos (com o novo).
3. `git status --short` → vazio. Se `Planejamento/` aparecer modificado, é o DEV: não reverta, registre.
4. `git show --name-only --format= HEAD | wc -l` → **12**; `git show --name-only --format= HEAD | grep -c "^Planejamento/"` → 0.
5. `git grep -c "Palavras do DEV" -- docs/historico/2026-12-21-margem-e-dualidade.md` → ≥ 1;
   `git grep -c "Perspectiva do MegaMan" -- docs/historico/2026-12-21-margem-e-dualidade.md` → 1;
   `git grep -c "Perspectiva da IA de estudos" -- docs/historico/2026-12-21-margem-e-dualidade.md` → 1;
   `git grep -c "Funis de verificação" -- docs/historico/2026-12-21-margem-e-dualidade.md` → 1;
   `git grep -c "Perguntas para o DEV" -- docs/historico/2026-12-21-margem-e-dualidade.md` → 1;
   `git grep -c "Contexto das palavras" -- docs/historico/2026-12-21-margem-e-dualidade.md` → 1;
   `git grep -c "Tradução matemática" -- docs/historico/2026-12-21-margem-e-dualidade.md` → 1;
   `git grep -c "O que falta no mapa" -- docs/historico/2026-12-21-margem-e-dualidade.md` → 1;
   `git grep -c "profecia autorrealizadora" -- docs/historico/2026-12-21-margem-e-dualidade.md` → ≥ 1;
   `git grep -ci "sem fonte" -- docs/historico/2026-12-21-margem-e-dualidade.md` → ≥ 1.
6. `git grep -c "^id: margem-e-dualidade$" -- docs/livro/03-aprendizado-e-instinto/margem-e-dualidade.md` → 1;
   `git grep -c "^estado: hipotese$" -- docs/livro/03-aprendizado-e-instinto/margem-e-dualidade.md` → 1;
   `git grep -c "## Hipóteses e formalização" -- docs/livro/03-aprendizado-e-instinto/margem-e-dualidade.md` → 1;
   `git grep -c "## Contestação e em aberto" -- docs/livro/03-aprendizado-e-instinto/margem-e-dualidade.md` → 1;
   `git grep -c "## Contexto da palavra" -- docs/livro/03-aprendizado-e-instinto/margem-e-dualidade.md` → 1.
7. Verbetes editados: `git grep -c "margem-e-dualidade" -- docs/livro/02-agente-valor-escolha/escolha.md docs/livro/02-agente-valor-escolha/forca.md docs/livro/03-aprendizado-e-instinto/habito-e-automatismo.md docs/livro/03-aprendizado-e-instinto/aprendizado-e-memoria.md docs/livro/01-fundamentos/representacao.md` → cada um ≥ 1 (normalmente 3);
   `git grep -c "margem-e-dualidade" -- docs/livro/03-aprendizado-e-instinto/_capitulo.md` → 1.
8. `git grep -c "margem-e-dualidade" -- docs/MAPA.md` → ≥ 4; `git grep -c "margem-e-dualidade" -- docs/00-INDICE.md` → 1; `git grep -c "2026-12-21" -- docs/00-INDICE.md` → 1; `git grep -c "Debate 2" -- docs/01-TAREFAS.md` → ≥ 1; `git grep -c "2026-12-21-margem-e-dualidade" -- docs/01-TAREFAS.md` → 1.
9. `git grep -c "^| 15 |" -- docs/02-APRENDIZADOS.md` → 1; `git grep -c "^| 16 |" -- docs/02-APRENDIZADOS.md` → 1.
10. `git grep -c "margem e dualidade" -- docs/00-INDICE.md` → 1.
11. `git remote -v` inalterado; o commit NÃO foi enviado (o gestor faz o push).

## RETORNO (contrato de 8 campos)

```
RESULTADO:
status: OK | PARCIAL | FALHOU
arquivos_alterados:
comandos_executados:
evidencia: (saída real dos 11 itens de aceite)
nao_testado:
riscos:
proximo_passo:
```
