# P-10 · Minha Árvore Genealógica com IA — caderno do gestor

**Estado:** 2026-12-06 · fase de planejamento; pesquisa de APIs, mercado, stack e monetização em andamento; nenhum código novo escrito.

## Objetivo do Marlon

App **Windows + Android**, local-first, em que a pessoa importa a árvore (GEDCOM/GEDZIP
exportado do FamilySearch/MyHeritage) e uma IA analisa: qualidade dos dados, erros,
duplicatas, lacunas e sugestões de pesquisa. Fase atual: **somente planejamento e
documentação** — produzir só depois de o plano ser aprovado.

## Decisões tomadas pelo DEV (06/12/2026)

| # | Decisão | Resposta |
|---|---|---|
| D1 | Público | App público, **local-first**: dados no aparelho, sem conta nem servidor |
| D2 | Importação v1 | Arquivo **GEDCOM/GEDZIP**; integração direta (FamilySearch OAuth) fica para fase posterior. Já existe `gedcom_to_json.py` no repo como referência |
| D3 | IA | **Híbrido**: BYOK + modelo local opcional; Android gratuito com anúncios — economia a estudar com números |
| D4 | Empacotamento | **Em aberto** — pediu prós e contras de Tauri 2, PWA+TWA e Capacitor |
| D5 | MVP | Importar GEDCOM + diagnóstico da árvore; **máximo de funções de análise** (lista de ideias a produzir, incluindo botão de detectar erros/duplicatas) |
| D6 | Monetização | Quer planos de receita; app Android gratuito sustentado por anúncios; pesquisar custo de IA × receita de anúncio |

## Contexto já verificado (não re-investigar)

- Repo: `C:\MarlonScripts\Minha-Arvore-Genealogica-Com-IA` — GitHub
  `NMarlon/Minha-Arvore-Genealogica-Com-IA`, LICENSE MIT, branch `master`.
- Já existe no repo: `gedcom_to_json.py` (GEDCOM→JSON v2), `parse_tree.py`,
  `extract_sources.py`, `design_ai_analysis_schema.py`, `ai_analysis.json` (schema v2),
  README e `Se você for uma IA, Leia isso.md`.
- Árvore de referência do Marlon: ~1.019 indivíduos, 175 famílias, 9.021 URLs do
  FamilySearch catalogadas, 149 pessoas sem pais.
- `planning/Sobre GenealogIA.md`: SvelteKit para web **e** Play Store (decisão do DEV).
- `planning/For AI/API do FamilySearch - documentação e limitações.md`: exportação GEDCOM
  descontinuada; API exige aprovação e certificação de produção; Private Spaces para
  vivos; limite de 8 gerações na exportação; throttling por tempo de processamento.
  **Confirmar o estado em dez/2026 na pesquisa.**
- A pasta do projeto tem `.opencode/`, `.claude/`, `.mcp.json` (repowise apontando para
  caminho antigo `C:/MarlonScripts/Minha Árvore Genealógica/...`).
- O repo tem 1 arquivo modificado não commitado (`Se você for uma IA, Leia isso.md`);
  não é meu e não se toca.
- **Empacotamento:** `DOCS/P-10-Genealogia/AVALIACAO-EMPACOTAMENTO-2026-12-06.md`
  (commit `ac065fc`, autor `GESTOR` — sessão delegada, 06/12 13:43) compara PWA+TWA,
  Capacitor 9 e Electron, com fontes de 06/12. É insumo da decisão D4; **não foi escrita
  por esta sessão**.

## Plano desta fase (só documentação)

1. Pesquisa com fonte e data: fontes de dados/APIs; mercado e UX; stack técnico;
   economia de anúncios × custo de IA.
2. Documentos em `DOCS/P-10-Genealogia/`:
   - `00-PLANO.md` — visão, público, escopo, fases, riscos, decisões.
   - `01-PESQUISA.md` — APIs, concorrentes, padrões de UX, oportunidades.
   - `02-EXPERIENCIA-E-DESIGN.md` — jornadas, árvore de possibilidades, telas, identidade.
   - `03-ANALISE-IA.md` — catálogo de análises, metodologia genealógica, schema, custos.
   - `04-ARQUITETURA.md` — stack, modelo de dados, importação, storage, privacidade, i18n.
   - `05-MONETIZACAO.md` — custo de IA, anúncios, planos de receita.
3. Revisão do DEV nos documentos.
4. Um brief ao OpenCode: copiar os documentos aprovados para `docs/` do repo do projeto
   e commitar — **sem código de produção**.

## Pendências / perguntas para o DEV

- D4 (empacotamento): apresentar matriz de decisão; depende da pesquisa técnica.
- Mercado-alvo do plano gratuito com anúncios (Brasil × global) — eCPM muda muito.
- Nome do produto: "GenealogIA" (arquivo `planning/Sobre GenealogIA.md`) é nome de
  trabalho ou o nome final?
- **Colisão de pasta:** em 06/12 13:43 outra sessão delegada criou
  `DOCS/P-10-Genealogia/` com a avaliação de empacotamento. Esta sessão adotou a mesma
  pasta (o `GESTOR.md` mudou para lá) para não existirem dois cadernos do mesmo projeto.
  Se outra sessão retomar P-10, o Gerente precisa definir **um dono só** — regra "um
  projeto, um gestor".

## Riscos iniciais

- **Prometer "extrair do FamilySearch" sem API aprovada.** A v1 depende de o usuário
  conseguir exportar o GEDCOM — e a exportação oficial foi descontinuada. O produto
  precisa de um caminho claro de importação.
- **Anúncios em app local-first:** política do Google Play, consentimento (LGPD) e a
  diferença entre AdMob (app) e AdSense (web/TWA).
- **Custo de IA por usuário pode superar a receita de anúncio.** Precisa de limite,
  cache e modelo barato por padrão.
- **1.000–10.000 pessoas:** visualização e análise precisam de desempenho e custo
  controlados; análise de árvore inteira não pode ser uma chamada de LLM por pessoa
  sem fila e cache.
