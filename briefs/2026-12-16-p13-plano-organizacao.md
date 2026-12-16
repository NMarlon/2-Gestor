# PLANEJAMENTO (somente leitura) · P-13 · Organização do acervo `docs/`

**Data:** 2026-12-16
**Dir:** `C:\MarlonScripts\4-Estudos`
**Pedido do DEV:** "eu quero que vocês façam um plano de como vão organizar os arquivos...
coloque ele no modo planejamento, manda ele fazer um plano, depois me apresente, e aí então
eu autorizando, eu mando você executar."

## MODO

**PLANEJAMENTO — você NÃO escreve nada.** Não crie, não edite, não apague nenhum arquivo;
não rode `git add`, `git commit` nem qualquer comando que modifique o repositório. Leia o
repositório (`docs/`, `AGENTS.md`, `docs/00-REGRAS.md`, `README.md`), pense e **devolva o
plano no texto da resposta**. O gestor vai apresentar o plano ao DEV e só depois da
autorização dele pedirá a execução.

## O QUE O DEV PEDIU (palavras dele, restituídas)

1. "eu dei uma olhada lá nos arquivos e vi que não está muito bem organizado as
   informações lá. Eu quero que vocês façam um plano de como vão organizar os arquivos."
2. "Aqueles arquivos com as datas estão muito bons. Eu gostei. Pode colocar nas docs para
   continuar fazendo esse tipo de registro histórico por rodada porque mostra um progresso
   e também responde várias perguntas — isso é muito importante. Mas eu quero também que a
   informação final com as informações, com cada informação e instrução, vamos pôr como, por
   exemplo, um livro didático, que tem ali um progresso sobre cada informação, do mais
   fácil ao mais... do mais simples e fácil ao mais complexo."
3. "Eu quero que você estabeleça uma ordem talvez ontológica, hierárquica de aprendizado e
   assim faça uma espécie de um mapa — vai ter um arquivo que vai ser um como se fosse um
   mapa que vai direcionar para as informações — então, se eu preciso de tal informação ou
   de tal coisa, por exemplo, a definição de consciência, vai saber facilmente aonde está
   pelo mapa. Faz sentido?"
4. "And you can organize talvez por pastas, coloque como se fosse um grafo mesmo,
   encadeando a informação, de forma que fique fácil de achar information. Pesquise como
   fazer isso, faça plano, apresente planos de como você vai organizar essas informações."
5. "Porque a gente só está começando, vão ser muitas informações. E essas informações...
   talvez comecem descasadas, como por exemplo a cor verde, o que é uma célula, depois
   comecem a formar coisas mais macro. Como por exemplo, o órgão, a funcionalidade, como que
   uma célula interage com outra. Então aquelas informações vão começando a se casarem
   entre si. E vão criando mais informações e dando mais aprendizado, tornando mais
   complexo, tornando um sistema mais amplo. Então, assim, preciso que as informações
   estejam organizadas para que a gente não se perca e saiba onde estão cada uma delas."

## CONTEXTO ÚTIL

- O repo é um caderno de estudos em Markdown puro, escrito pelas IAs a pedido do Marlon,
  com registro datado por rodada desde 11/12 (10 registros) + 2 mapas matemáticos + 4
  arquivos fixos (`00-REGRAS.md`, `00-INDICE.md`, `01-TAREFAS.md`, `02-APRENDIZADOS.md`).
- O debate em curso é o **Debate 1 — Consciência como relação** (7 rodadas). Há temas
  futuros (Entendimento, Fé, emoções, vício, moralidade...).
- O DEV escreve no Obsidian; lê em markdown; gosta de registro histórico e de estrutura
  clara. Quer que a IA também proponha, não só execute.
- Regras já existentes em `docs/00-REGRAS.md` (leia): funis de verificação, dedupe, listas,
  tradução matemática, relações, contribuição própria, contexto das palavras, deduzir por
  si, consolidação.
- O acervo vai crescer: informação "descasada" no começo (ex.: o que é uma cor, o que é uma
  célula) que depois se casa em coisas macro (órgão, função, interação).

## O QUE O PLANO DEVE TRAZER (responda em português, enxuto e concreto)

1. **Diagnóstico** — o que existe hoje em `docs/`, o que está bom, o que está ruim ou
   confuso.
2. **Opções de arquitetura** (2 a 3) com prós/contras e uma **recomendação**. Exemplos a
   considerar: (a) "livro" em capítulos + histórico datado + mapa; (b) base de verbetes
   (uma nota por conceito, estilo zettelkasten/MoC); (c) híbrido. Diga qual serve melhor
   ao "livro didático em ordem ontológica" + "grafo" + "não se perder quando crescer".
3. **Árvore de pastas e arquivos proposta** (nomes concretos), incluindo onde ficam: os
   arquivos fixos, o histórico datado, o livro, o mapa, materiais de apoio.
4. **O livro** — como se constrói a partir das rodadas (método de compilação), estrutura de
   cada capítulo/verbete (definição, status: firme/hipótese/em aberto, relações, fonte na
   rodada, funil, contestação), e um **esboço do primeiro sumário** com o conteúdo atual
   (capítulos e conceitos, do mais simples ao mais complexo).
5. **O mapa** — formato do arquivo de mapa: como ele encadeia (pergunta → arquivo/seção;
   grafo de pré-requisitos; lista de adjacência; IDs de conceito?; backlinks). Como um
   leitor (humano ou IA) acha "a definição de consciência" em um passo. Se propuser um
   formato legível por máquina (ex.: `mapa.json`), diga por quê e como mantê-lo.
6. **Migração** — passos ordenados (o que move, o que cria, o que só linka; como não
   quebrar citações entre registros; o que fazer com os mapas v1/v2; commits).
7. **Manutenção** — o que cada nova rodada faz (append no histórico; atualiza capítulo(s) do
   livro; atualiza o mapa; atualiza índice/tarefas) e quem confere.
8. **Riscos e lacunas** — o que pode dar errado (duplicação entre livro e histórico,
   divergência, crescimento, links quebrados) e como evitar.
9. **Esforço** — quantos arquivos/linhas a migração cria ou move, em ordem de grandeza.

## RETORNO

Escreva o plano em markdown, direto, com títulos numerados como acima. Sem preâmbulo longo.
Se algo do pedido for ambíguo, diga a ambiguidade e a sua leitura.
