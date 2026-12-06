# 01 — Pesquisa: fontes de dados, mercado e UX

> **Status:** pesquisa concluída em 2026-12-06, com fonte e data de acesso em cada
> afirmação. Onde não foi possível confirmar, está marcado **NÃO VERIFICADO**.
> Nada aqui foi testado em conta real de produto; é leitura de documentação oficial e
> de páginas públicas. Preços e políticas mudam — revalidar antes de decidir de novo.

---

## 1. Resumo executivo

1. **A v1 vive de arquivo, não de API.** FamilySearch e MyHeritage permitem exportar
   GEDCOM; as APIs de árvore são fechadas (FamilySearch exige empresa + certificação;
   MyHeritage não tem API pública). O app deve aceitar **GEDCOM 5.5.1, GEDCOM 7 e
   GEDZIP** e tratar a integração direta como fase posterior.
2. **A exportação do FamilySearch existe e está no ar** em
   `familysearch.org/innovate/export`: GEDCOM 7, até **8 gerações**, só ascendência
   direta, sem fotos. O Help Center diz o contrário — recurso não anunciado/beta.
   Tratar como "pode sumir".
3. **MyHeritage é o caminho mais simples**, mas o plano gratuito limita a **250 pessoas
   e 500 MB**; acima disso o usuário precisa de plano pago para exportar a árvore
   inteira.
4. **O mercado já tem IA, mas não auditoria semântica de evidência.** As grandes
   checam estrutura (data faltando, duplicata) e dão hints; quase ninguém mostra, fato
   a fato, o que a fonte sustenta. Essa é a lacuna central do produto.
5. **Contexto lusófono é diferencial.** As três grandes são EUA/Reino Unido-centradas;
   cartórios brasileiros, imigração, escravidão e narrativa em português são espaço
   real.

---

## 2. Fontes de dados — o que dá para fazer hoje

| Fonte | Mecanismo real | Requisito | Limites | Serve na v1? |
|---|---|---|---|---|
| **FamilySearch** | Exportação GEDCOM 7 na web (`/innovate/export`) | Conta gratuita | 8 gerações, só ascendência direta, sem fotos; página não anunciada | **Sim, como opção** |
| **FamilySearch** | API REST oficial (OAuth 2.0) | App key; produção só via Compatible Solution Program | Empresa registrada, contratos, revisão de segurança; 9 gerações por pedigree; throttling | **Não** — projeto de meses |
| **MyHeritage** | Exportação GEDCOM self-service (Manage Trees) | Conta | Plano free: 250 pessoas / 500 MB; GEDCOM 5.5.1 | **Sim, principal** |
| **MyHeritage** | API | — | Inexistente publicamente | Não |
| **Ancestry** | Download GEDCOM pelo dono da árvore | Conta, sem assinatura | Vem em `.zip`, sem mídia | Sim, secundária |
| **Geni** | Export GEDCOM | Conta logada | Escopo por grupo (Blood/DNA/Forest) | Nicho |
| **WikiTree** | API read-only | Nenhuma chave | Só perfis públicos | Complemento |

### 2.1 FamilySearch — exportação

- A página `https://www.familysearch.org/innovate/export` declara: "saved as a GEDCOM 7
  file", "up to eight generations… starting with you", sem arquivos de foto, e aponta
  ao Solutions Gallery para mais dados (acesso 06/12/2026).
- `https://gedcom.io/tools/` lista a mesma URL como exportador gratuito de "the
  logged-in user and 8 generations of their immediate ancestors" (acesso 06/12/2026).
- **Contradição:** o Help Center, atualizado em 25/04/2026, afirma que o FamilySearch
  "does not currently have features that let you download information from the shared
  Family Tree" e recomenda software de terceiros
  (`https://articles.familysearch.org/hc/en-us/articles/41175105358619`).
- Guias de terceiros (AncestorIQ, 21/09/2026) dizem que a página passou a exibir "no
  longer supported" — **NÃO VERIFICADO** hoje; a página mostra o texto de exportação
  ativo. Conclusão: recurso não anunciado/beta; o app não deve depender só dele.

### 2.2 FamilySearch — API

- **Produção** exige o **Compatible Solution Program**: "Only a legal, registered
  business or non-profit organization will be eligible for verification and listing in
  the Solutions gallery", com Compatible Product Affiliate Agreement, Security
  Assessment e Production App Key Request assinados
  (`https://developers.familysearch.org/main/docs/compatibility-review-process`,
  `https://developers.familysearch.org/main/docs/app-approval-considerations`).
- Soluções "que apenas copiam dados para fora" podem ser recusadas.
- Um desenvolvedor cita o formulário (25/03/2026): "API access is ONLY available for
  organizations… All personal and academic requests will be denied"
  (`https://community.familysearch.org/en/discussion/186800`) — citação de fórum, não
  documento oficial.
- **Pedigree** limitado a **9 gerações**
  (`https://developers.familysearch.org/main/docs/pedigree`).
- **Throttling por usuário**, em tempo de processamento: HTTP 429 + `Retry-After`,
  header `X-PROCESSING-TIME`
  (`https://developers.familysearch.org/main/docs/throttling`).
- **Private Spaces:** pessoas vivas/sensíveis só com OAuth do próprio usuário; registro
  "sensitive" nunca sai do privado
  (`https://developers.familysearch.org/main/docs/private-spaces-and-data-access-control`).
- **`fs-js-lite`:** repositório ativo (último push 22/09/2026), mas npm parado em
  **2.6.6, de 15/07/2019** (`https://github.com/FamilySearch/fs-js-lite`,
  `https://registry.npmjs.org/fs-js-lite`). Se um dia integrar, usar pelo GitHub.

### 2.3 MyHeritage

- Exportação: "Family tree → Manage Trees → Export to GEDCOM", com opção de incluir
  fotos; o artigo (21/07/2026) **não menciona plano pago**
  (`https://www.myheritage.com/help/en/articles/12851866`).
- Formato **GEDCOM 5.5.1** (`https://www.myheritage.com/wiki/How_to_work_with_GEDCOM_files`).
- Conta gratuita: **250 pessoas / 500 MB**
  (`https://www.myheritage.com/help/en/articles/12852458`).
- **API pública: não existe.** `myheritage.com/api` retorna 404 e
  `developer.myheritage.com` redireciona para a home (testado 06/12/2026). A "Family
  Graph API" é de 2011, sem portal atual; acesso hoje é comercial/parceria —
  **NÃO VERIFICADO** o canal e os prazos.

### 2.4 Outros

- **Ancestry:** GEDCOM só pelo dono da árvore, sem assinatura, entregue em ZIP
  (`https://help.ancestry.com/hc/en-us/articles/53933352542867`); API é
  privada/de parceiros, sem programa público.
- **Geni:** export por "Share Your Tree" ou "Actions → Export GEDCOM", com escopos
  (`https://help.geni.com/hc/en-us/articles/229705167`).
- **WikiTree:** API read-only sem chave, perfis públicos
  (`https://www.wikitree.com/wiki/Help:API_Documentation`).

### 2.5 GEDCOM e GEDZIP

- Spec corrente: **GEDCOM 7.0.18, 17/02/2026** (Apache-2.0)
  (`https://gedcom.io/specifications/FamilySearchGEDCOMv7.html`).
- **GEDZIP** é um ZIP com `gedcom.ged` + mídia; MIME
  `application/vnd.familysearch.gedcom+zip`; **não tem manifest** — a spec diz que
  `MANIFEST.MF` "has no special meaning" (`https://gedcom.io/gedzip/`).
- Conversores 5.5.1↔7 prontos: C e Java (domínio público), `gedcom-tools` TS,
  `gedcomtools` Python (`https://gedcom.io/tools/`).

**Decisão de produto que isso força:** o app precisa de um **assistente de exportação**
que diga ao usuário, por fonte, o caminho exato e o que ele perde (8 gerações no
FamilySearch, 250 pessoas no MyHeritage free, sem mídia no Ancestry). Sem isso, a
primeira experiência é "meu arquivo veio incompleto".

---

## 3. Mercado — o que os concorrentes fazem

| Produto | Análise automática | Sugestão de pesquisa | Erros/qualidade | Narrativa | Modelo |
|---|---|---|---|---|---|
| **MyHeritage** | Scribe AI: OCR, tradução, contexto e "notas de raciocínio" (mar/2026) | AI Record Finder foi **encerrado**; hoje hints e Smart Matches | Tree Consistency Checker: dezenas de checagens, com "ignorar" | AI Biographer, Tribute Reels, infográficos | Assinatura; Complete US$ 299/ano (1º ano 199) |
| **Ancestry** | OCR/transcrição, AI Stories, Listen and Explore, AncestryAI em acesso limitado | Hints e "potential parents"; AI coach prometido | Tree Checker: nota 1–10, duplicados, sem fonte, datas | AI Stories em texto + áudio | US$ 24,99–59,99/mês; Pro Tools +US$ 10/mês |
| **FamilySearch** | Full-Text Search (~2,3 bi de imagens até mar/2026), Simple Search conversacional (beta) | AI Research Assistant: chat e hints que estendem a árvore | Data Quality Score: completude, fonte, consistência, conflito (cobertura restrita) | Não gera biografia; contexto histórico no chat | Grátis |
| **Findmypast** | Hints e busca em árvores de membros | Hints de registros | Não documentado | "Advanced AI" para histórias e timelines | £ 9,99–14,16/mês |
| **RootsMagic 12** | **Sem modelo embutido**; AI Prompt Builder monta o prompt e o usuário cola no ChatGPT | WebHints em 4 bases | Checagem estrutural, tarefas e fontes | Prompt para biografia, sem chamar API | US$ 39,95 vitalício; versão grátis |
| **Gramps + Assistant** | Chat integrado, escolhe modelo (inclusive local/Ollama), executa ações na GUI | Consulta à própria base | Não altera dados; só ajuda | Resposta no chat | Grátis, GPL |
| **webtrees** | Módulo API com MCP + chatbot comunitário | Via módulos | Validação GEDCOM | Experimental | Grátis, auto-hospedado (GPL) |
| **Ancestris 13** | Sem IA; validação GEDCOM e timeline | — | Validação estrutural forte | — | Grátis |
| **Famli / Kinship Book / FamyTree / Treemily** | Famli: arquivo com IA; Kinship: GEDCOM→livro; FamyTree: MCP para ChatGPT/Claude criar árvore-rascunho; Treemily: gráficos | FamyTree via assistente | Revisão humana obrigatória no FamyTree | Livro/vídeo/pôster | US$ 9,99–24,99/mês; créditos US$ 0,10; ~US$ 130/ano (review 2023) |

**Método:** documentação oficial e páginas públicas em 06/12/2026; produtos não foram
testados com conta. Preços de terceiros podem estar defasados — usar como ordem de
grandeza, não como benchmark.

### 3.1 Padrões de UX do setor

- **Visualizações:** pedigree e família (RootsMagic), fan chart de 7 gerações e pedigree
  (FamilySearch), layouts horizontal/vertical/fan/mapa (Ancestry). **Hourglass** e
  descendência aparecem em desktop, mas não nas três grandes — lacuna de UX.
- **Ficha de pessoa:** fatos, fontes, timeline e relações; RootsMagic 11 unificou tudo
  num "Life Summary".
- **Qualidade:** nota global, lista filtrável por erro, "ignorar" e correção em um
  clique. É o padrão mais maduro (Tree Checker, Consistency Checker, Data Quality Score).
- **Pesquisa:** hints no perfil e na home, com comparação registro↔árvore antes de
  aceitar (source linker).
- **Importação:** GEDCOM com mapeamento de lugares, duplicados e fontes; é onde os
  fóruns relatam mais dor ("places are a real mess", Gramps).
- **Pessoas vivas:** GEDCOM 7 tem `RESN PRIVACY`; as grandes escondem vivos em árvores
  públicas. Raramente há IA que respeite isso por padrão.

### 3.2 Lacunas reais (inferência a partir do acima)

1. **Auditoria semântica de evidência.** As notas de qualidade são estruturais (data
   faltando, duplicado), não "a fonte diz 1888 e a árvore diz 1890". Ninguém mostra,
   fato a fato, o que a fonte sustenta.
2. **Hints barulhentos.** Relatos de 2025 apontam hints errados; falta confiança
   calibrada, explicação e registro do "por que rejeitei".
3. **IA local e privada.** Gramps Assistant roda local, mas não edita; RootsMagic não
   chama IA. Espaço para write-back com aprovação, offline e pessoas vivas mascaradas.
4. **Reconciliação entre árvores.** Importar GEDCOM de FamilySearch/MyHeritage/Ancestry
   e resolver conflitos, lugares e fontes duplicadas é manual em todo lugar.
5. **Contexto lusófono.** As três grandes são EUA/Reino Unido-centradas; contexto
   histórico brasileiro (cartórios, imigração, escravidão) e narrativa em português são
   diferenciais claros.
6. **Plano de pesquisa, não só hint.** Transformar lacunas em plano priorizado por
   repositório, custo e chance de resposta — Ancestry promete "AI coach", ainda não
   entregue.
7. **Modelo de custo.** "Traga sua chave" + licença única reduz assinatura e resolve
   privacidade; é o oposto do modelo dos grandes.

---

## 4. O que isso significa para o produto

| Achado | Consequência no plano |
|---|---|
| API FamilySearch é empresa-only | Integração direta sai da v1; fica como fase 3, se o produto virar empresa |
| Exportação FS tem 8 gerações | O app deve avisar o limite e oferecer importar múltiplos arquivos/ramos |
| MyHeritage free tem 250 pessoas | O onboarding precisa detectar arquivo pequeno e explicar o plano pago |
| Ninguém faz auditoria semântica | O diferencial é o "raio-X de evidência", não mais um hint |
| Hints são barulhentos | Confiança calibrada + "por que rejeitei" viram requisito de UX |
| Contexto lusófono é fraco nas grandes | Conteúdo e arquivos brasileiros são parte do produto, não extra |
| Nativos usam WebView (Tauri/Capacitor) | O risco de renderização e de plugin é o mesmo; decidir por ecossistema de anúncio |

---

## 5. Fontes (todas acessadas em 2026-12-06)

**FamilySearch**
- Exportação: https://www.familysearch.org/innovate/export
- Help Center (contradição): https://articles.familysearch.org/hc/en-us/articles/41175105358619
- GEDCOM tools: https://gedcom.io/tools/
- Compatibilidade: https://developers.familysearch.org/main/docs/compatibility-review-process
- Aprovação: https://developers.familysearch.org/main/docs/app-approval-considerations
- Fórum (citação): https://community.familysearch.org/en/discussion/186800
- Pedigree: https://developers.familysearch.org/main/docs/pedigree
- Throttling: https://developers.familysearch.org/main/docs/throttling
- Private Spaces: https://developers.familysearch.org/main/docs/private-spaces-and-data-access-control
- fs-js-lite: https://github.com/FamilySearch/fs-js-lite · https://registry.npmjs.org/fs-js-lite

**MyHeritage / Ancestry / Geni / WikiTree**
- Export MyHeritage: https://www.myheritage.com/help/en/articles/12851866
- GEDCOM MyHeritage: https://www.myheritage.com/wiki/How_to_work_with_GEDCOM_files
- Limites do plano free: https://www.myheritage.com/help/en/articles/12852458
- Export Ancestry: https://help.ancestry.com/hc/en-us/articles/53933352542867
- Export Geni: https://help.geni.com/hc/en-us/articles/229705167
- API WikiTree: https://www.wikitree.com/wiki/Help:API_Documentation

**GEDCOM**
- Spec 7.0.18: https://gedcom.io/specifications/FamilySearchGEDCOMv7.html
- GEDZIP: https://gedcom.io/gedzip/

**Mercado**
- Family Tree Magazine, AI Tools Roundup: familytreemagazine.com/websites/ai-tools-roundup-big-websites/
- MyHeritage, fim do AI Record Finder: magazine.myheritage.com/myheritage-news/introducing-ai-record-finder-the-worlds-first-ai-chat-based-search-engine-for-historical-records/
- MyHeritage, Consistency Checker: myheritage.com/help/en/articles/12852554-what-is-the-online-tree-consistency-checker
- MyHeritage, preços: myheritage.com/pricing/complete
- Ancestry, Tree Checker: help.ancestry.com/hc/en-us/articles/53933315030419
- Ancestry, layouts: redir.ancestry.help/hc/en-us/articles/53933302401299
- Ancestry, preços: ancestry.com/c/allproducts
- FamilySearch, Data Quality Score: familysearch.org/en/blog/data-quality-score
- FamilySearch, hints de IA: familysearch.org/en/blog/ai-research-assistant-home-page-hints
- Findmypast, planos: findmypast.co.uk/subscribe
- RootsMagic 11, Prompt Builder: blog.rootsmagic.com/?p=3992 · preço: rootsmagic.com
- Gramps Assistant: gramps.discourse.group/t/gramps-assistant/9311
- webtrees API/MCP: github.com/Jefferson49/webtrees-API
- Ancestris 13: docs.ancestris.org/books/user-guide/page/release-notes
- GEDCOM 7, RESN: gedcom.io/specifications/FamilySearchGEDCOMv7.pdf
- Famli: tryfamli.com/pricing · Kinship Book: kinshipbook.com/pricing · FamyTree: famytree.net/ai

---

## 6. Não verificado

- Se `familysearch.org/innovate/export` está aberta a todas as contas ou restrita a
  betas/PDEV.
- Se a MyHeritage exporta GEDZIP nativamente.
- Termos e prazos atuais da API do Geni.
- Canal exato de parceria comercial da MyHeritage.
- Taxa de aprovação de apps na Play Store e política de anúncios em TWA (a pesquisa de
  monetização cobre parte; revalidar antes de publicar).
