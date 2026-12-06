# 00 — Plano mestre: Minha Árvore Genealógica com IA

> **Status:** plano de planejamento, 2026-12-06. Nada produzido. Este documento é o
> mapa; o detalhe vive em `01-PESQUISA.md`, `02-EXPERIENCIA-E-DESIGN.md`,
> `03-ANALISE-IA.md`, `04-ARQUITETURA.md` e `05-MONETIZACAO.md`.
> Nome de trabalho: **GenealogIA** (arquivo `planning/Sobre GenealogIA.md`). Confirmar
> com o DEV.

---

## 1. Visão

**"Sua árvore genealógica, auditada e explicada."**

O usuário importa o GEDCOM que já tem (FamilySearch, MyHeritage, Ancestry), e o app
mostra, em minutos:

- o que está **sólido** (fato + fonte + consistência);
- o que está **contraditório** (datas, lugares, relações);
- o que está **faltando** (pais, fontes, lugares);
- **qual é o próximo passo mais barato** para destravar a pesquisa.

Não é mais um site de árvore. É a **camada de auditoria e método** que falta entre o
arquivo GEDCOM e a pesquisa real.

---

## 2. Público

| Persona | Quem é | Dor | O que o app entrega |
|---|---|---|---|
| **Curador** | Tem 1.000–10.000 pessoas, anos de pesquisa | Árvore cheia de duplicatas, fontes fracas, não sabe onde focar | Raio-X + fila de pesquisa priorizada |
| **Curioso** | Importou a árvore da família, quer entender | Não sabe o que os dados significam | Diagnóstico leigo + narrativa + PDF |
| **Pesquisador** | Vai a cartório, arquivo, FamilySearch | Perde tempo em alvo errado | Plano de pesquisa com arquivo, janela e o que confirmaria |
| **Família** | Quer o livro, não a ferramenta | Não usa software de genealogia | Livro/PDF, linha do tempo, mapa |

**Mercado inicial:** Brasil e países lusófonos; usuários de FamilySearch/MyHeritage com
árvore média/grande. O contexto brasileiro (cartórios, imigração, escravidão, registros
paroquiais) é diferencial — as grandes são EUA/Reino Unido-centradas.

---

## 3. Princípios do produto

1. **Evidência acima de história bonita.** Toda conclusão mostra a fonte e a confiança.
2. **Determinístico primeiro.** Conta, data impossível e duplicata não gastam token.
3. **Nunca inventar registro.** "Não encontrado" é resposta; história plausível não é.
4. **Local-first.** Sem conta, sem servidor; o arquivo é do usuário.
5. **Sem lock-in.** Exporta GEDCOM a qualquer momento, sempre.
6. **Privacidade por padrão.** Pessoas vivas mascaradas; IA em nuvem só com consentimento.
7. **Calma editorial.** Interface sem ruído, sem gamificação barata, sem promessa mágica.
8. **Custo justo.** BYOK, modelo local opcional, anúncio só onde não atrapalha.

---

## 4. Escopo

### 4.1 MVP (v1.0)

| Área | Entra |
|---|---|
| Importação | GEDCOM 5.5.1, GEDCOM 7, GEDZIP; detecção de fonte; relatório de importação |
| Diagnóstico | Camada 0/1 completa: integridade, pessoas, famílias, nomes, lugares, fontes, estrutura, privacidade |
| Duplicatas | Exata + fuzzy, revisão lado a lado, ignorar |
| Pessoa | Ficha com fatos, fontes, timeline, contradições e análise |
| IA | Dossiê da pessoa, explicação de contradição, plano de pesquisa, priorização "Jenga", relatório de qualidade |
| Privacidade | Máscara de vivos, aviso, opção explícita |
| Exportação | Relatório PDF/HTML; GEDCOM de volta |
| Plataformas | Windows (Tauri 2) e Android (Capacitor 9) |
| IA | BYOK (OpenAI/Anthropic/Gemini/OpenRouter) + Ollama local no Windows |
| Monetização | Android grátis com **rewarded por análise**; 3 análises/mês grátis; BYOK ilimitado; premium anual sem anúncio; números em `05` |

### 4.2 Fora do MVP

- Integração direta com API do FamilySearch/MyHeritage (fase posterior; exige aprovação).
- Edição completa da árvore (decidir: v1 é **somente leitura + anotação**; escrita vem
  depois, com diff e aprovação).
- Transcrição/tradução de documentos (fase 2).
- Chat com a árvore (fase 2).
- Livro da família completo (fase 2).
- Sync entre dispositivos (fase 3; local-first não precisa).
- iOS (fase 3; Tauri não builda iOS no Windows; Capacitor builda, mas exige Mac).

### 4.3 Decisões que ainda dependem do DEV

| # | Decisão | Default proposto |
|---|---|---|
| D4 | Empacotamento | **Default recomendado:** Capacitor 9 (Android) + Tauri 2 (Windows); spike F1 valida; confirmação do DEV pendente |
| D7 | Editar a árvore no app? | **Não na v1**: somente leitura + anotações/tarefas; exportar GEDCOM |
| D8 | Nome do produto | **GenealogIA** |
| D9 | Mercado do anúncio | **Global desde o início** (pt-BR + en) |
| D10 | Código aberto? | **Tudo fechado** — código novo em repo privado; o que já é MIT continua MIT |
| D11 | Preço do plano pago | Proposta em `05`: premium US$ 2,99/mês ou US$ 24,99/ano; créditos US$ 1,99/20; founder US$ 39,90 — decidir |

---

## 5. Fases

> Prazos são estimativas de planejamento, não compromisso. O gate de cada fase é
> técnico, não de calendário.

### F0 — Planejamento (agora)

- Pesquisa, documentos, revisão do DEV.
- **Saída:** este pacote aprovado.

### F1 — Spike técnico (2–3 semanas)

Objetivo: provar os quatro riscos antes de escrever o produto.

1. **Shell:** SvelteKit SPA + Capacitor 9 (Android) + Tauri 2 (Windows) compilando.
2. **Parser:** importar GEDCOM 5.5.1, 7 e GEDZIP; 1k e 10k pessoas; relatório.
3. **Banco:** SQLite nos dois shells; import + consulta; backup.
4. **Árvore:** renderer canvas com 1k a 60 fps e 10k a 30 fps com LOD.
5. **Anúncio:** AdMob 9 com ID de teste, UMP, rewarded e evento de recompensa.
6. **IA:** uma chamada BYOK com streaming e JSON schema; custo medido.

**Gate:** os seis passam, ou o plano muda antes do MVP. Se o anúncio do Tauri for a
aposta, o spike testa também o plugin comunitário; se falhar, Capacitor fica confirmado.

### F2 — MVP (6–8 semanas)

- Importação + diagnóstico + ficha + duplicatas.
- Análises A-01, A-02, A-03, A-09, A-17.
- Máscara de vivos, relatório, exportação.
- Builds Windows e Android; testes; documentação.

### F3 — Beta fechado (3–4 semanas)

- 12 testadores (exigência da Play para conta pessoal).
- Árvores reais de 1k, 5k e 10k.
- Medir: tempo até o primeiro insight, crashes, custo de IA, feedback.
- Corrigir performance e UX.

### F4 — v1.0 (lançamento)

- Play Store + instalador Windows.
- Política de privacidade, Data Safety, termos.
- Anúncio rewarded; plano pago (se definido).
- Página de download e tutorial de exportação por fonte.

### F5 — v1.1

- Mapa de migração, linha do tempo, comparação entre exports.
- A-04, A-05, A-10, A-12, A-14, A-18.
- Melhorias de acessibilidade e i18n (en).

### F6 — v1.2

- A-06/A-07 (hipóteses), A-19 (transcrição), A-13 (livro/PDF).
- Chat com citações.
- Sync opcional (se houver demanda).

---

## 6. Métricas de sucesso (metas, não fatos)

| Métrica | Meta inicial | Como medir |
|---|---|---|
| Importação concluída | ≥ 95% dos arquivos válidos | log local anônimo opcional |
| Primeiro insight | < 5 min após importar | timestamp local |
| Render 1k | 60 fps | benchmark no aparelho |
| Render 10k | 30 fps com LOD | benchmark no aparelho |
| Crash-free | ≥ 99% das sessões | Play Console / relatório local |
| Análise de IA concluída | ≥ 90% sem erro | log local |
| Custo de IA por usuário/mês | dentro do teto definido | contador local |
| Retenção D30 | ≥ 20% (meta a validar) | Play Console |
| Receita de anúncio | cobrir custo de IA do usuário free | AdMob + contador local |

**Nota:** retenção em genealogia é episódica; medir também "tarefas de pesquisa
criadas" e "relatórios exportados", que são sinais de valor real.

---

## 7. Riscos do projeto

| Risco | Prob. | Impacto | Mitigação |
|---|---|---|---|
| Renderização 1k–10k | Alta | Alto | Spike F1; canvas + LOD; WebGL se preciso |
| SQLite Capacitor 8.1.1 × core 9 | Média | Alto | Spike F1; fallback |
| Anúncio/receita não cobrir IA | Média | Alto | Modelo barato, cache, teto, rewarded; números em `05` |
| Exportação FamilySearch sumir | Média | Médio | Múltiplas fontes + tutorial |
| MyHeritage free 250 pessoas | Alta | Médio | Onboarding explica; aceitar arquivo parcial |
| Custo de assinatura Windows | Certa | Baixo | Orçar US$ 9,99/mês; decidir assinatura |
| Dois shells (Capacitor + Tauri) | Média | Médio | Camada nativa fina; reavaliar Tauri-both |
| Escopo crescer | Alta | Alto | MVP fechado; ideias vão para `03`/backlog |

---

## 8. O que o DEV precisa decidir

**Decididas em 06/12:** nome **GenealogIA**; v1 **somente leitura + anotações/tarefas**;
mercado **global** (pt-BR + en); **código fechado** (o repo atual é MIT e o que já foi
publicado continua MIT; o código novo nasce em repo privado).

**Em aberto:**

1. **Empacotamento:** Capacitor (Android) + Tauri (Windows) ou Tauri-both com spike de
   anúncio?
2. **Preço:** plano pago mensal, anual, vitalício ou só doação?
3. **iOS:** entra no roadmap ou fica fora até haver Mac?

---

## 9. Próximo passo

1. DEV revisa este pacote e responde às 7 decisões.
2. Aprovado o plano, o gestor escreve o **brief do spike F1** para o OpenCode, com
   critério de aceite por item (build, parser, banco, render, anúncio, IA).
3. Spike medido e aceito → brief do MVP.
4. Só então o produto começa a ser produzido.
