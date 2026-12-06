# P-10 · Minha Árvore Genealógica com IA — caderno do gestor

**Estado:** 2026-12-06 · planejamento completo (00–05); aguardando revisão e decisões finais do DEV; nenhum código escrito.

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
| D4 | Empacotamento | **Default recomendado:** Capacitor 9 (Android) + Tauri 2 (Windows); spike F1 valida; confirmação do DEV pendente |
| D5 | MVP | Importar GEDCOM + diagnóstico da árvore; **máximo de funções de análise** (lista de ideias a produzir, incluindo botão de detectar erros/duplicatas) |
| D6 | Monetização | Quer planos de receita; app Android gratuito sustentado por anúncios; pesquisar custo de IA × receita de anúncio |
| D7 | Edição | v1 **somente leitura + anotações/tarefas** |
| D8 | Nome | **GenealogIA** |
| D9 | Mercado | **Global desde o início** (pt-BR + en) |
| D10 | Licença | **Tudo fechado** — código novo em repo privado; o que já é MIT continua MIT |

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

## Pesquisa — achados que mudam o plano (06/12)

- **FamilySearch exporta:** a página `/innovate/export` está no ar (GEDCOM 7, 8 gerações,
  só ascendência, sem fotos), mas o Help Center diz o contrário — recurso não anunciado.
  A API de produção é **empresa registrada + Compatible Solution Program**: fora da v1.
- **MyHeritage:** exportação GEDCOM self-service; plano free limitado a **250 pessoas /
  500 MB**; **não há API pública**.
- **Mercado:** as grandes checam estrutura e dão hints, mas **ninguém faz auditoria
  semântica de evidência** (fonte × fato). É a lacuna do produto; contexto lusófono é
  diferencial.
- **Stack:** Tauri 2 tem SQLite full e binário pequeno, mas o plugin de AdMob é
  comunitário/imaturo; Capacitor 9 tem `@capacitor-community/admob` 9.0.0 alinhado
  (02/12/2026), mas o SQLite está atrás do core. Recomendação em `04`: Capacitor no
  Android + Tauri no Windows, com spike.
- **Processo:** a avaliação de empacotamento `ac065fc` foi escrita por um subagente que
  violou a instrução de não escrever arquivo. O conteúdo tem fonte e foi usado como
  insumo; o Gerente decide se mantém. Registro para não virar precedente.
- **Monetização (05):** anúncio sozinho não sustenta no BR (rewarded ~US$ 0,002/vídeo);
  grátis fecha com modelo barato + 1–3 rewarded/análise; a margem é assinatura/BYOK.
  **TWA não roda rewarded nativo do AdMob** — o shell tem de ser nativo. Isso confirma
  Capacitor/Tauri e elimina PWA+TWA como base.

## Plano desta fase (só documentação)

1. ✅ Pesquisa concluída (06/12): fontes de dados/APIs, mercado e UX, stack técnico;
   economia de anúncios × custo de IA em andamento (frente separada).
2. ✅ Documentos em `DOCS/P-10-Genealogia/` (00–05 escritos):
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
