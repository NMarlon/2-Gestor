# 05 — Monetização: custo de IA, anúncios e planos

> **Status:** pesquisa de 2026-12-06, com fonte e data. Preços de token e eCPM mudam;
> revalidar antes de publicar. Onde o benchmark é de 2024, está dito — **não é medição
> de dezembro/2026**. Nada foi medido em conta real deste app.

---

## 1. Resumo executivo (a verdade dura)

1. **Anúncio sozinho não sustenta o app no Brasil.** O eCPM de rewarded no BR é
   ~US$ 2,00 por mil visualizações, ou **US$ 0,002 por vídeo**. Um usuário free que vê
   3–5 anúncios/mês gera **US$ 0,006–0,010/mês**. Isso paga o custo de IA de um modelo
   barato, mas não paga desenvolvimento, suporte nem loja.
2. **A margem está na assinatura e no BYOK, não no anúncio.** Uma assinatura de
   US$ 2,99/mês equivale a ~1.500 rewarded videos no Brasil. O anúncio é funil e
   subsídio do plano grátis; o negócio é o plano pago.
3. **Dá para o grátis se pagar com modelo barato + 1–3 rewarded por análise.**
   Gemini 3.1 Flash-Lite custa US$ 0,00125–0,00550 por análise; 1 rewarded cobre a leve
   e quase a média no BR; a pesada pede 2–3. DeepSeek V4.1 Flash custa 9× menos e paga
   3–6 análises com um anúncio, mas erra mais em raciocínio ambíguo.
4. **TWA + AdMob é bloqueio real.** O SDK nativo do AdMob não renderiza dentro de TWA;
   rewarded/banner exigem view nativa. TWA só monetiza com AdSense/Ad Manager web. Para
   rewarded, o app precisa de shell nativo (Capacitor/Tauri com WebView + SDK).
5. **Mercado global melhora a conta, mas não no Brasil.** Rewarded nos EUA é ~US$ 13
   eCPM (US$ 0,013/vídeo), 6,5× o BR. Tráfego brasileiro continua sendo a parte cara;
   não planeje com eCPM americano para usuário brasileiro.

---

## 2. Premissas e método

**Tokens por análise** (entrada / saída), sem cache e sem batch — é o teto:

| Cenário | Entrada | Saída | O que inclui |
|---|---|---|---|
| Leve | 2.000 | 500 | classificação, extração, resumo curto |
| Média | 5.000 | 1.000 | dossiê de pessoa, plano de pesquisa |
| Pesada | 10.000 | 2.000 | árvore/ramo, contexto histórico, hipótese |

**Preços de token** (US$ por milhão, entrada/saída, 06/12/2026):

| Modelo | in / out | Leve | Média | Pesada |
|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 | 0,02 / 0,20 | 0,00014 | 0,00030 | 0,00060 |
| Claude Haiku 5.5 | 0,10 / 0,50 | 0,00045 | 0,00100 | 0,00200 |
| GPT-5 nano | 0,05 / 0,40 | 0,00030 | 0,00065 | 0,00130 |
| GPT-5.4 nano | 0,20 / 1,25 | 0,00103 | 0,00225 | 0,00450 |
| Gemini 3.1 Flash-Lite | 0,25 / 1,50 | 0,00125 | 0,00275 | 0,00550 |
| Gemini 3.5 Flash-Lite | 0,30 / 2,50 | 0,00185 | 0,00400 | 0,00800 |
| GPT-5.4 mini | 0,75 / 4,50 | 0,00375 | 0,00825 | 0,01650 |
| Claude Haiku 4.5 | 1,00 / 5,00 | 0,00450 | 0,01000 | 0,02000 |

**Cache:** cada análise tem prompt diferente (o GEDCOM do usuário); só o system prompt
é cacheável — economia marginal de 3–8%. **Batch** corta mais, mas não serve para
resultado em tempo real.

**eCPM Android** (US$ por mil visualizações; benchmark público mais recente é de
2024 — ver §10):

| Formato | BR | Receita/vídeo BR | EUA | Receita/vídeo EUA |
|---|---|---|---|---|
| Rewarded | 2,00 | **0,0020** | 13,00 | 0,0130 |
| Interstitial | 1,60 | 0,0016 | 9,00 | 0,0090 |
| Banner | 0,12 | 0,00012 | 0,60 | 0,00060 |

Mix global modelado (rewarded/interstitial/banner 5/20/75) → rewarded US$ 2,65;
mix 30/30/40 → US$ 5,66. **Não é medição**; é modelagem da fonte.

---

## 3. Quantos anúncios cobrem uma análise (rewarded, BR)

| Modelo | Leve | Média | Pesada |
|---|---|---|---|
| DeepSeek V4.1 Flash | 0,07 | 0,15 | 0,30 |
| GPT-5 nano | 0,15 | 0,32 | 0,65 |
| Claude Haiku 5.5 | 0,22 | 0,50 | 1,00 |
| GPT-5.4 nano | 0,51 | 1,12 | 2,25 |
| **Gemini 3.1 Flash-Lite** | **0,62** | **1,38** | **2,75** |
| Gemini 3.5 Flash-Lite | 0,93 | 2,00 | 4,00 |
| Claude Haiku 4.5 | 2,25 | 5,00 | 10,00 |

**Leitura prática:** com Gemini 3.1 Flash-Lite, **1 rewarded cobre a análise leve**,
1–2 cobrem a média e 2–3 cobrem a pesada. Com DeepSeek, 1 anúncio paga 3–6 análises.
Banner nunca fecha a conta sozinho: **23 banners por análise média** no BR.

---

## 4. Cenário mensal (BR, análise média, 1 rewarded por análise)

| Uso/mês | Custo IA (Gemini 3.1) | Receita 1 rewarded/análise | Resultado |
|---|---|---|---|
| Leve (8 análises) | 0,022 | 0,016 | **–0,006** |
| Médio (30) | 0,0825 | 0,060 | **–0,023** |
| Pesado (100) | 0,275 | 0,200 | **–0,075** |

Com **DeepSeek V4.1 Flash**, o mesmo uso vira margem: +0,014 / +0,051 / +0,170.
Com **2 rewarded por análise**, o cenário Gemini vira positivo no médio e no pesado.

**Conclusão:** o grátis fecha com **modelo barato + 1–3 rewarded por análise**. O
eCPM brasileiro é ~R$ 0,011 por vídeo (a US$ 0,002); a alavanca de margem é o preço do
token, não o formato do anúncio.

---

## 5. Plano gratuito proposto

| Item | Regra | Custo/impacto |
|---|---|---|
| Diagnóstico local | **Ilimitado e grátis** — não usa LLM | zero |
| Análises com IA fornecida | **3 por mês** (modelo barato) | US$ 0,008–0,014/mês |
| Análises extras | **1–3 rewarded por análise** (peso define) | receita US$ 0,006–0,030 |
| BYOK | **Ilimitado** com a chave do usuário | zero para o app |
| Modelo local (Windows) | Opcional, ilimitado | zero para o app |
| Anúncio | Só em telas de espera/resultado e no "ganhar crédito"; **nunca** na árvore, ficha ou análise | — |
| Privacidade | Sem anúncio personalizado sem consentimento (UMP) | — |

**Por que 3 e não 10:** 3 análises/mês custam ~US$ 0,008; 10 custam ~US$ 0,028 e o
anúncio não cobre no BR. O limite é econômico, não generosidade.

**Por que BYOK:** é a válvula de escape do usuário técnico e o argumento de privacidade.
Quem traz a chave não custa token; pode continuar vendo anúncio (ou comprar o plano sem
anúncio, se houver).

---

## 6. Planos pagos propostos (a decidir)

| Plano | Preço proposto | O que inclui | Custo de IA (100 análises médias) | Margem bruta |
|---|---|---|---|---|
| **Premium mensal** | US$ 2,99/mês (R$ 14,90) | sem anúncio, 100 análises/mês, modelo premium, PDF/livro | US$ 0,275 (Gemini) a 0,825 (GPT-5.4 mini) | 72–91% |
| **Premium anual** | US$ 24,99/ano (R$ 99) | idem, 2 meses grátis | idem | 67–89% |
| **Créditos** | US$ 1,99 por 20 análises | para quem não quer assinatura | US$ 0,055 | ~97% |
| **Founder (vitalício)** | US$ 39,90, limitado | sem anúncio, 100 análises/mês por 2 anos, badge | US$ 6,60 em 2 anos (Gemini) | ~83% |
| **Afiliado** | comissão | kits de DNA, assinaturas de acervo | zero | variável |

**Equivalência que mostra o problema do anúncio:** US$ 2,99/mês = **~1.500 rewarded
no BR** ou **~230 nos EUA**. Uma assinatura vale 10–100× um usuário só-anúncio.
**Conclusão:** o anúncio é aquisição/subsídio; a assinatura é o negócio.

**Recomendação de combinação:**
1. **Grátis + rewarded + BYOK** como base.
2. **Premium anual** como oferta principal (menor churn, melhor caixa).
3. **Créditos** para quem resiste a assinatura.
4. **Founder** só no lançamento, com limite e prazo.
5. **Afiliado** depois, com transparência (nunca misturar com análise).

---

## 7. O que o anúncio pode e não pode (política)

- **TWA + AdMob: não funciona.** O SDK nativo do AdMob exige view nativa; o TWA é uma
  instância do Chrome em tela cheia. TWA só aceita **AdSense/Ad Manager web**. Para
  rewarded nativo, o app precisa de shell nativo (Capacitor/Tauri) com WebView + SDK.
  **Isso elimina PWA+TWA como base do plano gratuito com rewarded.**
- **Play:** interstitial inesperado é proibido; full-screen que não fecha em 15 s é
  proibido; rewarded é isento por ser opt-in; nada de interstitial na abertura.
- **Famílias:** se o público incluir crianças, só SDKs self-certified, sem AAID, sem
  personalização e age screen neutro. Não é o público-alvo, mas a política vale.
- **UMP/GDPR:** CMP certificado com TCF é obrigatório para anúncio personalizado no
  EEE/UK desde 16/01/2024 e na Suíça desde 31/07/2024. LGPD não exige CMP certificado,
  mas exige base legal e transparência; o **Data safety form** é obrigatório na Play.
- **Gemini free tier:** conteúdo é usado para melhorar produtos Google; EEE/UK/Suíça só
  aceitam tier pago. **Não usar o free tier com dados de clientes.** Usar tier pago ou
  outro provedor.

---

## 8. Riscos e o que medir

| Risco | Impacto | Mitigação |
|---|---|---|
| eCPM BR abaixo de US$ 1,50 | grátis fica deficitário | modelo mais barato, 2–3 rewarded, limite menor |
| Fill rate baixo de rewarded | usuário não consegue crédito | mediação, fallback de interstitial, BYOK |
| Custo de IA acima do previsto | margem some | teto por usuário, cache, modelo barato por padrão |
| Usuário free consome 100 análises | prejuízo | limite mensal + rewarded + detecção de abuso |
| Assinatura com churn alto | receita não cobre | anual, lembretes de valor, PDF/livro |
| Política da Play mudar | anúncio bloqueado | rewarded opt-in, sem interstitial agressivo |
| Câmbio USD/BRL | preço local | preço em moeda local, revisão trimestral |

**Medir antes de prometer:** eCPM real da conta, fill rate, custo médio por análise,
quantas análises o free consome, conversão para premium, churn. Sem esses números, o
modelo é hipótese.

---

## 9. Fontes (acesso 06/12/2026)

- OpenAI pricing: developers.openai.com/api/docs/pricing
- Google AI Studio pricing: aistudio.google.com/docs/pricing
- Anthropic pricing: platform.claude.com/docs/en/about-claude/pricing
- DeepSeek: api-docs.deepseek.com (via openrouter.ai e litellm)
- Groq: console.groq.com/docs/models
- Mistral: mistral.ai/pricing
- eCPM: moonetix.com/academy/monetization/highest-cpm-countries (Appodeal, set/2024);
  appadrevenue.com/guides/mobile-ad-ecpm-by-country (Tenjin/CAS.AI);
  revenuebyadapp.com/guides/mobile-ad-ecpm-benchmarks; okrum.com/guides/geographic-ecpm-benchmarks
- Ad Manager/TWA: support.google.com/admanager/answer/6310245
- Play Ads: support.google.com/googleplay/android-developer/answer/9857753
- Play Families: .../9893335
- Data safety: .../10787469
- UMP/CMP: support.google.com/admob/answer/13554116
- PWA/TWA: web.dev/articles/using-a-pwa-in-your-android-app
- Preços de concorrentes: ancestry.com/c/allproducts; myheritage (via whatisthisbrand, 13/11/2026)

---

## 10. Não verificado

- eCPM de **dezembro/2026**: o benchmark público mais recente e completo por
  país/formato é de set/2024 (Appodeal) e Q2/2024 (Tenjin/CAS.AI); os valores 2026 são
  modelados ou parciais.
- Nenhuma fonte pública de eCPM específica para apps de genealogia/utilitários — os
  benchmarks são de jogos casuais.
- Divergência Groq: console lista GPT-OSS 20B a US$ 0,17/0,36; o site lista
  0,075/0,30. Usei o console.
- Preço DeepSeek V4.1 Flash 1017 vem de agregadores (OpenRouter/LiteLLM), não da página
  oficial.
- Câmbio USD/BRL do dia e custo de infraestrutura (backend, armazenamento, egress) não
  medidos.
- `web_extract` indisponível na sessão de pesquisa; os números vêm de snippets que citam
  a página oficial, com data.
