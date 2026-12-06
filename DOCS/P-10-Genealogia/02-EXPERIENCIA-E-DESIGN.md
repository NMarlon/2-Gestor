# 02 — Experiência e design

> **Status:** planejamento, 2026-12-06. Sem mockup produzido. Este documento define a
> experiência, as telas e a linguagem visual para o OpenCode implementar depois.
> Princípio: **calma editorial, evidência visível, nada de hype.**

---

## 1. Princípios de experiência

1. **O usuário não cria conta.** Abre, escolhe o arquivo, vê valor. Cadastro é atrito
   que o produto não precisa.
2. **Primeiro insight em minutos.** A primeira tela depois do import não é a árvore; é
   o diagnóstico com as três ações mais úteis.
3. **Uma decisão por tela.** Cada tela responde a uma pergunta: "como está minha
   árvore?", "quem é esta pessoa?", "o que eu faço agora?".
4. **Tudo é clicável e explicável.** Fonte, confiança, cálculo: o usuário pode abrir o
   "por quê" de qualquer conclusão.
5. **Nada de vergonha.** Lacuna não é erro do usuário; é oportunidade. O tom é de
   arquivo e método, não de corretor.
6. **Offline é normal.** O app não depende de rede para importar, navegar, diagnosticar
   ou ler análises antigas. Só a IA em nuvem e o anúncio pedem conexão.
7. **Privacidade visível.** Pessoas vivas mascaradas com explicação, não com sumiço
   silencioso.

---

## 2. Jornada principal (o "primeiro ato")

```
1. ABRIR
   "Sua árvore, auditada e explicada."
   [Importar GEDCOM]  [Ver como funciona]
        │
2. IMPORTAR
   Escolher arquivo → detectar versão/fonte → prévia:
   "1.019 pessoas · 175 famílias · 9.021 fontes · 149 sem pais"
        │
3. RAIO-X (primeiro insight)
   Nota geral + 3 cartões:
   "47 datas impossíveis" · "12 duplicatas prováveis" · "149 pessoas sem pais"
   [Ver as 10 mais fáceis de resolver]
        │
4. PRIMEIRA ANÁLISE
   Ficha de uma pessoa + dossiê + "o que fazer agora"
   [Gerar plano de pesquisa]  [Marcar como tarefa]
        │
5. VOLTAR
   "Sua árvore mudou? Importe a versão nova e veja o que mudou."
```

O "aha" é o passo 3–4: o usuário vê que o app **sabe onde doer** e **qual peça sair
primeiro**. Sem isso, é só mais um visualizador de árvore.

---

## 3. Árvore de possibilidades

O que o usuário pode experimentar, em ordem de valor:

| # | O usuário quer… | O app faz… | O usuário recebe… |
|---|---|---|---|
| 1 | Entender o que tem | Inventário + diagnóstico | Raio-X com nota e prioridades |
| 2 | Saber o que está errado | Checks determinísticos | Lista por severidade, com "por quê" |
| 3 | Achar duplicatas | Exact + fuzzy | Pares lado a lado, merge/ignorar |
| 4 | Saber quem pesquisar primeiro | Fila "Jenga" | Cartões ordenados por chance × custo |
| 5 | Entender uma pessoa | Dossiê + contexto | Narrativa, evidência, contradições, próximos passos |
| 6 | Saber onde procurar | Plano de pesquisa | Arquivo, registro, janela de ano, o que confirmaria |
| 7 | Explorar a família | Árvore + busca + mapa | Fan chart, pedigree, hourglass, migração |
| 8 | Ver o que mudou | Diff entre imports | Pessoas/fatos/fontes novos, removidos, alterados |
| 9 | Guardar o que descobriu | Tarefas, notas, tags | Diário de pesquisa persistente |
| 10 | Compartilhar | Relatório/livro | PDF/HTML com fontes e mapa |
| 11 | Proteger os vivos | Máscara + consentimento | Controle do que aparece e do que sai |
| 12 | Continuar no celular | Local-first | Mesmo arquivo, mesma experiência |

---

## 4. Telas

### 4.1 Início / Raio-X

- Saudação curta + nome da árvore importada.
- **Nota geral** (0–100) com anel e legenda: "Boa base, fontes fracas".
- **Três cartões de ação** (os mais graves): datas impossíveis, duplicatas, sem pais.
- **Fila de pesquisa**: 3 cartões "dente mole" com botão "Analisar".
- **Mudanças recentes** (se houver import anterior): "12 pessoas novas, 3 fontes".
- **Rodapé de privacidade:** "Pessoas vivas estão mascaradas. Entenda."

### 4.2 Importação

1. **Escolher arquivo** (drag-and-drop no desktop; seletor no celular).
2. **Detecção:** "GEDCOM 5.5.1 · MyHeritage · 1.019 pessoas".
3. **Prévia:** contagens, fonte provável, aviso de limite (8 gerações do FamilySearch,
   250 pessoas do MyHeritage free).
4. **Mapeamento:** lugares ambíguos, charset, datas — com "corrigir depois".
5. **Relatório:** importados, ignorados, avisos; botão "Ver raio-X".

### 4.3 Árvore

- Modos: **fan chart** (ancestrais), **pedigree** (horizontal/vertical), **hourglass**
  (ancestrais + descendentes), **descendência**.
- Busca por nome/ID; filtros por sobrenome, lugar, década, fonte, status.
- Minimapa, zoom, "modo foco" (uma pessoa no centro).
- Toque/clique no nó → cartão lateral (desktop) ou bottom sheet (mobile).
- Nunca mostrar dado de vivo sem "revelar".
- Alternativa acessível: lista hierárquica da mesma árvore.

### 4.4 Ficha da pessoa

Cabeçalho: nome, anos, lugares, badge "Vivo" (se aplicável), botão "Analisar".
Abas:

| Aba | Conteúdo |
|---|---|
| **Fatos** | nascimento, batismo, casamento, óbito, sepultamento, residência, ocupação; cada um com fonte e confiança |
| **Família** | pais, cônjuges, filhos; links; lacunas marcadas |
| **Linha do tempo** | eventos da pessoa + eventos históricos do lugar |
| **Fontes** | lista com tipo, qualidade, URL, citação |
| **Análise** | dossiê, contradições, hipóteses, próximos passos |
| **Tarefas** | o que pesquisar, status, notas |
| **Mídia** | fotos/documentos (fase 2) |

### 4.5 Resultado de análise

- Resumo em 3 linhas.
- **Evidência:** direta / indireta / negativa, com links para fatos e fontes.
- **Contradições:** o que conflita, hipóteses ranqueadas, o que confirmaria.
- **Próximos passos:** cartões com arquivo, janela, custo e "criar tarefa".
- **Confiança:** pill (confirmado/provável/possível/hipótese) + "por quê".
- Rodapé: modelo usado, tokens/custo aproximado, botão "atualizar análise".
- Feedback: "útil / não útil / errado" (alimenta o golden set).

### 4.6 Duplicatas

- Lista de pares; abrir lado a lado.
- Comparação campo a campo; destaque de diferenças.
- Ações: "é a mesma pessoa" (merge com prévia), "não é" (ignorar), "deixar para depois".
- Nunca merge automático.

### 4.7 Problemas

- Lista filtrável por severidade, tipo e pessoa.
- Cada item: descrição leiga, "por que isso importa", link para a ficha, "ignorar".
- Correção manual só quando o app permitir edição; na v1, "anotar para corrigir na
  fonte".

### 4.8 Fila de pesquisa

- Cartões com: nome, lacuna, dificuldade, chance, custo, "por que agora".
- Filtros: ramo, lugar, década, dificuldade.
- Estados: a fazer, em andamento, concluído, abandonado.
- "Destrava": ao concluir, mostra quantas outras pessoas ficam mais fáceis.

### 4.9 Mapa

- Arcos nascimento→óbito, filtrados por década/ramo.
- Clusters de sobrenome/lugar.
- Toque no arco → pessoa.
- Fase 1.1; no MVP, só a lista de lugares.

### 4.10 Relatório / livro

- Escolher ramo ou pessoa; incluir fontes, mapa, linha do tempo.
- Prévia paginada; exportar PDF/HTML.
- Marca d'água "rascunho" até o usuário revisar.

### 4.11 Ajustes

- **IA:** provedor, chave (mascarada), modelo, teto de custo, "testar conexão".
- **Privacidade:** mascarar vivos, incluir vivos na IA, exportar vivos.
- **Idioma:** pt-BR + en desde a v1.
- **Tema:** claro (padrão), escuro (fase 2).
- **Dados:** backup, restaurar, apagar tudo.
- **Sobre:** versão, licença, fontes.

### 4.12 Créditos / anúncio

- "Você tem 2 análises grátis hoje."
- [Assistir anúncio → +1 análise] (rewarded; só concede no callback).
- [Ver plano sem anúncio] (se existir).
- Explicar o que o anúncio paga: "cada análise custa tokens; o anúncio cobre".

---

## 5. Mobile × desktop

| Aspecto | Mobile (Android) | Desktop (Windows) |
|---|---|---|
| Navegação | bottom nav: Início, Árvore, Análises, Tarefas, Ajustes | sidebar + atalhos |
| Árvore | fan chart + foco; pinch/pan; bottom sheet | múltiplos painéis; teclado |
| Ficha | tela cheia com abas | painel lateral + conteúdo |
| Análise | tela cheia, progresso | painel + histórico |
| Importação | seletor de arquivo | drag-and-drop + seletor |
| Offline | banner discreto | normal |
| Anúncio | rewarded + banner discreto | nenhum |
| Alvos de toque | ≥ 44 px | mouse/teclado |

---

## 6. Design system

### 6.1 Paleta (claro, padrão)

| Token | Hex | Uso |
|---|---|---|
| `paper` | `#F6F1E7` | fundo |
| `surface` | `#FFFDF8` | cartões |
| `ink` | `#1F1B16` | texto |
| `muted` | `#6B6257` | texto secundário |
| `line` | `#D9CFC0` | bordas |
| `sepia` | `#8A5A3B` | marca, links de arquivo |
| `forest` | `#2E5D4B` | confirmado/positivo |
| `amber` | `#B7791F` | atenção |
| `brick` | `#A33A2E` | erro |
| `blue` | `#2B5C8A` | informação |

**Regra:** cor nunca é o único sinal; sempre acompanha rótulo ou ícone.

### 6.2 Tipografia

- **Display:** Fraunces (serifada, calorosa) — títulos e números grandes.
- **Texto:** Inter (sans humanista) — corpo, tabelas, botões.
- **Fallback:** Georgia / system-ui.
- Base 16 px; escala 12/14/16/20/24/32/40/56; entrelinha 1.5 no corpo, 1.15 no display.

### 6.3 Espaço, forma e movimento

- Grid de 4 px; espaçamentos 4/8/12/16/24/32/48/64.
- Raio: 8 px em cartões, 999 px em chips.
- Sombra: `0 1px 2px rgba(0,0,0,.06)`; nada de sombra pesada.
- Movimento: 150–200 ms, ease-out; respeitar `prefers-reduced-motion`.
- Ícones: linha, 1.5 px (Lucide).

### 6.4 Componentes

`Card`, `Chip`, `Badge`, `Button` (primário/secundário/ghost), `Input`, `Tabs`,
`Timeline`, `TreeNode`, `ConfidencePill`, `SourceRow`, `TaskCard`, `EmptyState`,
`Toast`, `ProgressRing`, `Sheet` (mobile), `Sidebar` (desktop).

---

## 7. Visualização de dados

| Visual | Pergunta | Regra |
|---|---|---|
| Fan chart | "Quem são meus ancestrais?" | 4–7 gerações; cor por ramo; lacuna = tracejado |
| Pedigree | "Como essa linha se conecta?" | horizontal/vertical; foco em uma pessoa |
| Hourglass | "Ancestrais e descendentes" | 3–4 gerações cada lado |
| Heatmap de completude | "Onde falta dado?" | geração × ramo; verde→âmbar→vermelho |
| Linha do tempo | "O que aconteceu, quando?" | eventos + história local |
| Mapa de migração | "De onde vieram?" | arcos; espessura = volume; filtro por década |
| Barras de fontes | "Quão bem documentado?" | por pessoa/ramo; original vs derivada |

**Desempenho:** canvas com virtualização; LOD; nunca renderizar 10k cards completos.
No mobile, o fan chart é o modo padrão; no desktop, pedigree.

---

## 8. Microcopy e confiança

- **Nunca** "achamos seus antepassados". Sempre "encontramos indícios", "não
  encontrado", "hipótese".
- Confiança em português claro:
  - **Confirmado** — fonte original, consistente.
  - **Provável** — fonte derivada, consistente.
  - **Possível** — indício, falta fonte direta.
  - **Hipótese** — padrão/analogia, sem evidência.
- "O que isso significa?" em cada termo técnico (GEDCOM, QUAY, fonte derivada).
- "Por que estou vendo isso?" em cada cartão de análise: fatos e fontes usados.
- "Nada foi inventado. Se não há fonte, está marcado como hipótese."
- Erro do app: "Não consegui ler este arquivo. O motivo é X. Você pode tentar Y."

---

## 9. Privacidade na interface

- Badge **Vivo** em toda pessoa sem óbito e nascida há menos de 110 anos.
- Nome mascarado por padrão em listas, árvore e exportações: "M. V. (vivo)".
- "Revelar" exige toque e explica: "Este dado fica só no seu aparelho."
- Antes de qualquer IA em nuvem: tela "O que sai do aparelho?" com a lista exata do
  recorte enviado; botão "Não enviar vivos".
- Exportação: aviso se inclui vivos; opção "mascarar vivos no PDF".
- "Apagar tudo" com confirmação dupla e explicação do que será apagado.

---

## 10. Acessibilidade

- WCAG 2.2 AA: contraste ≥ 4,5:1 no texto; ≥ 3:1 em componentes.
- Fonte base 16 px; escala até 200% sem quebrar.
- Navegação por teclado completa; foco visível; atalhos no desktop.
- Árvore tem alternativa em lista hierárquica para leitor de tela.
- Não usar hover como única ação; no mobile, tudo por toque.
- Respeitar `prefers-reduced-motion`; animações curtas.
- Textos alternativos em ícones e gráficos.

---

## 11. Onboarding e estados vazios

- **Sem árvore:** "Importe um GEDCOM para começar. Não sabemos o que é? Veja como
  exportar do FamilySearch, MyHeritage ou Ancestry." (links e passo a passo)
- **Import falhou:** motivo + o que tentar + "falar com o suporte" (e-mail).
- **Árvore pequena (< 50):** "Sua árvore é pequena; o diagnóstico ainda ajuda, mas as
  análises ficam melhores com mais gerações."
- **Sem IA configurada:** "O diagnóstico local funciona sem IA. Para dossiês e planos,
  conecte uma chave." (botão "Configurar")
- **Sem rede:** "Você está offline. Diagnóstico e leitura funcionam; análise de IA e
  anúncio precisam de conexão."
- **Sem análise:** "Ainda não analisamos esta pessoa. [Analisar agora]"

---

## 12. Protótipo e validação

1. **Wireframes de baixa fidelidade** das 6 telas principais (papel/Figma/HTML).
2. **Teste com 3 usuários** (um curador, um curioso, um pesquisador) antes do MVP.
3. **Teste de compreensão:** mostrando o resultado de uma análise, o usuário entende o
   que é fato, hipótese e próximo passo?
4. **Teste de confiança:** o usuário sabe por que o app disse aquilo?
5. **Teste de privacidade:** o usuário entende por que o vivo está mascarado?

**Critério de aceite da experiência:** um usuário novo importa uma árvore de 1.000
pessoas e chega a uma análise acionável em menos de 5 minutos, sem tutorial longo.
