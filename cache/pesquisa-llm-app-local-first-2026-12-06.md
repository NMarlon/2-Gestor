# Pesquisa — integração de LLM num app local-first de genealogia (SvelteKit + provável Tauri)

Data da pesquisa: 2026-12-06 (todas as URLs acessadas nesta data, salvo indicação em contrário).
Escopo: BYOK, streaming, preços, inferência local em Windows e Android, saída estruturada.
Nenhum benchmark foi inventado; números de terceiros estão marcados como estimativa.

---

## 1. BYOK — chamar a API do provedor direto do cliente

### 1.1 É aceitável?

Sim para o modelo de negócio em que **o usuário traz a própria chave** — é exatamente o caso
citado pelas próprias documentações. A regra que a indústria repete: chave do **dono do app**
nunca vai para o cliente; chave **do usuário** pode, com ressalvas.

- OpenAI (openai-node, `docs/configuration.md`): uso em navegador desabilitado por padrão;
  `dangerouslyAllowBrowser: true` só quando "a credencial é explicitamente segura para aquele
  ambiente". https://github.com/openai/openai-node/blob/main/docs/configuration.md
- Anthropic (issues #248 do SDK TS): o caso "BYOKey" é listado como uso válido; a saída foi
  habilitar CORS no servidor em ago/2024.
  https://github.com/anthropics/anthropic-sdk-typescript/issues/248
- React Native docs: "se você precisa de uma chave no app, o caminho mais seguro é uma camada
  de orquestração"; e "nunca guarde chaves de API no código".
  https://reactnative.dev/docs/security
- OWASP MASWE-0004 (segredos embutidos no pacote) e MASWE-0003 (chaves fora do keystore):
  risco aceito é o de **chave do desenvolvedor** hardcoded; mitigação recomendada é proxy
  server-side ou keystore de plataforma.
  https://mas.owasp.org/MASWE/MASVS-STORAGE/MASWE-0004/ · https://mas.owasp.org/MASWE/MASVS-STORAGE/MASWE-0003/

Consequência de projeto: **não existe chave nossa no binário**. O app é um cliente "burro" que
usa a chave que o usuário digitou. Isso elimina o pior risco (conta do fornecedor sendo drenada
por chave extraída do APK) e deixa só o risco do usuário consigo mesmo (chave dele no aparelho dele).

### 1.2 CORS — medido, não deduzido

Medição feita nesta máquina, 2026-12-06, `curl` 8.x em bash (MSYS), preflight `OPTIONS` com
`Origin: http://localhost:5173`:

| Endpoint | Resultado | Cabeçalhos relevantes |
|---|---|---|
| `https://api.openai.com/v1/models` | 200 | `access-control-allow-origin: *`; `allow-methods: DELETE,GET,HEAD,OPTIONS,PATCH,POST,PUT`; `max-age: 600` |
| `https://api.openai.com/v1/chat/completions` (POST sem auth) | 401 | `access-control-allow-origin: *` |
| `https://api.anthropic.com/v1/messages` | 400 sem o header; **200 com** | só devolve `access-control-allow-origin: *` quando `anthropic-dangerous-direct-browser-access` está na lista de `Access-Control-Request-Headers`; `allow-credentials: true` |
| `https://generativelanguage.googleapis.com/v1beta/models/...:generateContent?key=…` | 200 | `access-control-allow-origin: http://localhost:5173` (reflete a origem), `allow-headers: content-type,x-goog-api-key` |

Leitura:
- **OpenAI aceita CORS** (`*`) nos endpoints de API. Artigos que dizem o contrário estão
  desatualizados/errados — o SDK bloqueia no cliente por política, não por CORS.
- **Anthropic exige o header extra** `anthropic-dangerous-direct-browser-access: true` na
  requisição real; sem ele o preflight não libera a origem. Fonte primária do comportamento:
  https://simonwillison.net/2024/Aug/23/anthropic-dangerous-direct-browser-access/ e
  https://github.com/anthropics/anthropic-sdk-typescript/pull/504. Algumas organizações têm CORS
  desligado por configuração (erro 401 citado no PR), então o app precisa tratar isso.
- **Gemini reflete a origem** e aceita `x-goog-api-key` — funciona de navegador; a chave também
  pode ir na query (`?key=`), o que é pior (vaza em log/histórico). Preferir header.
- Se o app for **Tauri**, CORS deixa de importar para as chamadas feitas pelo plugin HTTP: o
  request sai do processo Rust (`reqwest`), não do webview. Documentação oficial: "The request is
  performed by the Rust backend instead of the webview, so it is not subject to CORS, but the URL
  must be allowed by the plugin scope."
  https://v2.tauri.app/reference/javascript/http/ · https://v2.tauri.app/plugin/http-client/
  Isso também resolve `Origin: tauri://localhost` / `http://tauri.localhost`, que alguns
  provedores tratam como origem nula.
- Custo escondido do Tauri: chamada via plugin HTTP não é `fetch` do webview — o corpo vem por
  IPC. Para streaming token a token, o caminho mais previsível é comando Rust + evento, ou o
  feature `stream` do reqwest (existe: `tauri-plugin-http` reexporta reqwest com feature `stream`).

### 1.3 Onde guardar a chave

| Plataforma | Opção | Situação |
|---|---|---|
| Windows (Tauri) | `tauri-plugin-store` | **Não é cifrado.** É um key-value persistido num arquivo (`store.json`). A doc descreve só persistência; não menciona criptografia. https://v2.tauri.app/plugin/store/ → não usar para chave |
| Windows (Tauri) | Credential Manager via crate `keyring` | Caminho comum. Plugin da comunidade `tauri-plugin-keyring` (crates.io 0.1.0, keyring 3.6.1, features `apple-native`/`windows-native`/`sync-secret-service`). https://crates.io/crates/tauri-plugin-keyring · https://github.com/HuakunShen/tauri-plugin-keyring |
| Windows (Tauri) | `tauri-plugin-stronghold` | **Em descontinuação.** Issue oficial "Stronghold Plugin Deprecation Notice" (FabianLars, 2026-07-16, aberta, milestone 3.0). https://github.com/tauri-apps/plugins-workspace/issues/3494 — existe PR draft de plugin first-party de keychain/secure-storage (#2900), **não mergeado**. https://github.com/tauri-apps/plugins-workspace/pull/2900 |
| Android | Android Keystore (chave AES-256-GCM não exportável) + ciphertext em `noBackupFilesDir` | Recomendação atual. `EncryptedSharedPreferences` e todo o `androidx.security:security-crypto` foram **deprecados** (1.1.0-alpha07, abr/2025); 1.1.0 (30/07/2025) é a última release. https://developer.android.com/jetpack/androidx/releases/security · https://developer.android.com/reference/kotlin/androidx/security/crypto/package-summary |
| iOS (se houver) | Keychain | padrão da plataforma |

Observação de arquitetura: guardar a chave no processo Rust (Tauri) e fazer a chamada **lá** evita
que a chave exista no webview — reduz a superfície (XSS no front, extensão, devtools do usuário).
Não elimina extração: quem controla a máquina lê a memória do processo ou usa a própria
Credential Manager.

### 1.4 Risco de extração — o que é real

- **Chave do usuário no aparelho do usuário**: o "atacante" é o próprio dono. Não há dano
  sistêmico. O dano possível é um malware local ler a Credential Manager/Keystore — que é
  justamente o que essas APIs existem para dificultar, não impedir.
- **Chave do app (nossa) no binário**: extração é trivial em Electron/Tauri (o asar/bundle é
  legível; `strings` no binário acha o literal). OWASP: ofuscação "deter but do not prevent".
- **Android**: se a chave estiver em `SharedPreferences` cru, qualquer backup/root lê. Keystore
  protege o **material da chave**, não impede o app (ou malware com o mesmo UID) de usá-la
  enquanto roda.
- Mitigação que realmente muda o jogo, para chave nossa: proxy/BFF com JWT curto. Para BYOK, o
  ganho é só organizacional — não vale a complexidade de um servidor.

### 1.5 Modelo de custo (preços de 2026-12-06)

Cenário de referência, aritmética feita localmente: **1 resumo = 4.000 tokens de entrada +
600 de saída**; **1 análise de parentesco = 30.000 de entrada + 1.200 de saída**.

| Modelo | US$/1M in | US$/1M out | 1 resumo | 500 resumos | 1 análise 30k |
|---|---:|---:|---:|---:|---:|
| gpt-6.2-astra | 8,00 | 40,00 | 0,0560 | 28,00 | 0,2880 |
| gpt-6.2-sol | 2,00 | 10,00 | 0,0140 | 7,00 | 0,0720 |
| claude-opus-5-5 | 4,00 | 20,00 | 0,0280 | 14,00 | 0,1440 |
| claude-sonnet-5-5 | 2,00 | 10,00 | 0,0140 | 7,00 | 0,0720 |
| claude-haiku-5-5 (≤100k) | 0,10 | 0,50 | 0,0007 | 0,35 | 0,0036 |
| gemini-4-carbon | 4,00 | 20,00 | 0,0280 | 14,00 | 0,1440 |
| gemini-4-hydrogen | 1,50 | 7,50 | 0,0105 | 5,25 | 0,0540 |
| gemini-3.8-flash | 0,75 | 3,75 | 0,0053 | 2,62 | 0,0270 |
| gemini-3.5-flash-lite | 0,30 | 2,50 | 0,0027 | 1,35 | 0,0120 |

Conclusão econômica: para o volume de um app de genealogia (centenas a poucos milhares de
chamadas por usuário/ano), **o custo é irrelevante para o usuário** — fração de dólar. O problema
não é preço, é UX de configurar chave e o risco de rate limit/billing do usuário.

---

## 2. Streaming

| Provedor | Como liga | Formato | Particularidades |
|---|---|---|---|
| OpenAI (Responses) | `stream: true` | SSE com eventos nomeados | `response.output_text.delta` carrega o texto; `response.completed` traz `usage`; deltas têm `sequence_number`. https://developers.openai.com/api/docs/guides/streaming-responses |
| Anthropic | `stream: true` | SSE com `event:` nomeado | Fluxo fixo: `message_start` → (`content_block_start` → `content_block_delta`* → `content_block_stop`)* → `message_delta` → `message_stop`; `ping` pode aparecer; **não tem `data: [DONE]`**; `input_json_delta` traz JSON parcial de tool use; `text_delta` pode cortar no meio da palavra. https://platform.claude.com/docs/en/build-with-claude/streaming |
| Gemini | `:streamGenerateContent?alt=sse` | SSE | sem `alt=sse` a resposta vem como array JSON, não stream de verdade. Cada chunk é um `GenerateContentResponse` com `candidates[0].content.parts[0].text`. https://aistudio.google.com/api-reference/generate-content/stream-generate-content |
| Ollama (local) | `"stream": true` (default) | NDJSON (um objeto JSON por linha) | **não é SSE** — parser diferente. https://docs.ollama.com/api/chat |

Implementação em JS: `fetch` + `response.body.getReader()` + `TextDecoder`, quebrando por
`\n\n` e tratando `event:`/`data:`. `EventSource` nativo **não serve** para POST com header de
autorização — é GET. Bibliotecas que resolvem: `eventsource-parser` (parse incremental),
SDKs oficiais (`openai`, `@anthropic-ai/sdk`, `@google/genai`) que já devolvem async iterators.

Em Tauri, o ponto de atenção: o `fetch` do plugin HTTP entrega a resposta por IPC; streaming
token a token pelo IPC funciona mas tem overhead. Alternativa: comando Rust com `reqwest`
+ `stream` e emitir eventos `app.emit("chunk", …)`.

---

## 3. Preços — fontes oficiais

Acessados em 2026-12-06.

- OpenAI — https://platform.openai.com/docs/pricing (Standard, "Prices per 1M tokens"):
  gpt-6.2-astra US$ 8,00/40,00; gpt-6.2-sol US$ 2,00/10,00; gpt-6-astra 10,00/50,00;
  cached input 0,40 e 0,10 respectivamente. Batch = metade. Fast = 2×; Ultrafast = 3× até
  28/02/2027 e 6× a partir de 01/03/2027.
- Anthropic — https://platform.claude.com/docs/en/about-claude/pricing e a lista oficial
  "Anthropic List Prices — 2026-11-09" (PDF em assets.claude.com):
  Opus 5.5 4,00/20,00; Sonnet 5.5 2,00/10,00; Haiku 5.5 0,10/0,50 até 100k tokens de prompt e
  0,50/2,50 acima disso; Fable 5.2 8,00/40,00. Cache hit 0,1× (0,05× em Opus 5.5/Sonnet 5.5);
  batch −50%; inferência US-only +10%.
- Google — https://ai.google.dev/gemini-api/docs/pricing:
  Gemini 4 Carbon 4,00/20,00; 4 Neon 3,00/15,00; 4 Hydrogen 1,50/7,50 (com tier grátis);
  4 Argon 4,00/20,00; 3.8 Flash 0,75/3,75 (promo até 31/12/2026, depois 1,50/7,50);
  3.5 Flash-Lite 0,30/2,50; 3.1 Flash-Lite 0,25/1,50.
  Ponto de privacidade relevante para genealogia: no **free tier** a página marca
  "Used to improve our products: Yes"; no **paid**, "No".

Ressalvas: preços mudam sem aviso; guardar a data da leitura. O "cached input" muda a conta em
app com histórico longo repetido — no caso de genealogia (contexto grande e reutilizado), cache
de prompt pode cortar 80–90% do custo de entrada.

---

## 4. Inferência local — Windows

| Ferramenta | O que é | Requisito oficial | Observação |
|---|---|---|---|
| **Ollama** | runtime + registry, CLI/API local (`localhost:11434`), formato próprio sobre GGUF | **não publica mínimo** de RAM/VRAM | default de contexto depende da VRAM: 4K abaixo de 24 GB, 32K em 24–48 GB, 256K acima de 48 GB (doc do Ollama, conforme resumida em fontes de terceiros) |
| **llama.cpp** | biblioteca/CLI de referência, GGUF, grammars GBNF | **não publica mínimo**; roda em CPU puro | backends CUDA/HIP/Vulkan/SYCL/Metal compilados por flag |
| **LM Studio** | GUI sobre llama.cpp (+MLX no Mac) | Windows x64 **ou** ARM (Snapdragon X); **AVX2 obrigatório**; **16 GB de RAM recomendados**; **4 GB de VRAM dedicada recomendados** | roda offline; API local compatível com OpenAI. https://lmstudio.ai/docs/app/system-requirements |

Tamanho em disco (GGUF Q4_K_M, o default do Ollama) — valores de registry/Hugging Face:
- 7–8B: ~4,7–5,2 GB (Llama 3.1 8B ≈ 4,9 GB; Qwen3 8B ≈ 5,2 GB)
- 12–14B: ~8,1–9,3 GB
- Q6_K ≈ 6,6 GB e Q8_0 ≈ 8,5 GB para um 8B

Memória real = arquivo + KV cache + ~0,6 GB de runtime. Estimativas de terceiros (não medidas
por mim, não são benchmark): 8B Q4_K_M ≈ 5,7–6,4 GB em contexto 4K; 32K sobe para ~9–10 GB.
Regra prática consolidada: **8 GB de VRAM** roda 7–8B folgado em 4K; **12 GB** roda 12–14B;
**24 GB** roda 27–32B. Sem GPU, 16 GB de RAM roda um 8B em CPU, lento mas funcional (velocidade
é largura de banda de RAM ÷ tamanho do modelo — não citar tok/s sem medir).

Fontes: https://github.com/ggml-org/llama.cpp (build/docs) · https://docs.ollama.com (contexto e
API) · https://lmstudio.ai/docs/app/system-requirements · tamanhos de arquivo:
https://ollama.com/library e repositórios GGUF no Hugging Face.

---

## 5. Inferência local — Android

Realidade: **dá para rodar, mas o teto é 1B–4B**; 7–8B só em aparelho topo de linha, quente e
lento. RAM é compartilhada com o sistema e o Android mata o processo.

| Caminho | O que é | Estado (2026-12-06) |
|---|---|---|
| **llama.cpp** | build nativo (`examples/llama.android` em Kotlin, CLI via Termux, cross-compile NDK) | Suporta aceleração até SME2 (Arm) e AMX (x86-64), detecção automática de CPU; KleidiAI, OpenCL (Adreno), Vulkan, Hexagon. https://github.com/ggml-org/llama.cpp/blob/master/docs/android.md |
| **MLC-LLM** | TVM compilado, modelo convertido, GPU do celular | APK pronto; doc diz que **não roda em emulador**, precisa de GPU real; testado em S23 (8 Gen 2), Redmi Note 12 Pro, Pixel. https://llm.mlc.ai/docs/deploy/android |
| **MediaPipe LLM Inference** | `com.google.mediapipe:tasks-genai`, Gemma 3 1B / Gemma-3n E2B-E4B | **manutenção apenas** — Google recomenda migrar para **LiteRT-LM**. https://developers.google.com/edge/mediapipe/solutions/genai/llm_inference/android |
| **LiteRT-LM** | sucessor, Kotlin, backends CPU/GPU/NPU, formato `.litertlm` | Caminho atual do Google; modelos em `litert-community` no HF |
| **Gemini Nano (AICore / ML Kit GenAI)** | modelo do sistema, não é seu | Só em aparelhos da lista oficial; **cota por app**, **só em foreground**, versões diferentes (`nano-v2/v3/v4`) respondem diferente ao mesmo prompt. https://developers.google.com/ml-kit/genai |

Números de referência **citados de terceiros** (não medidos por mim):
- Card do Gemma 4 E2B no HF, via LiteRT-LM, Galaxy S26 Ultra: CPU prefill 557 tok/s, decode 46,9
  tok/s, 1.733 MB; GPU prefill 3.808 tok/s, decode 52,1 tok/s, 676 MB (1.024 in / 256 out).
  Reproduzido em https://marcmayol.com/blog/en/gemma-on-android-on-device-llm/ (28/10/2026).
- Relato do mesmo autor: Gemma 3n com foto no Pixel 8 Pro, CPU, "vários minutos" por imagem e
  ~3 GB de RAM. É relato, não benchmark.
- llama.cpp OpenCL em OnePlus 13 (8 Elite): Llama 3.2 3B Q4_0 tg128 ≈ 17,6 tok/s
  (https://github.com/JackZeng0208/llama.cpp-android-tutorial) — medição de terceiro, comando
  `llama-bench` registrado no repo.

Regras práticas: 6 GB de RAM = 1B–1,5B; 8 GB = 1B–3B; 12 GB+ = 3B–8B (com paciência). Manter
`-c 4096`; contexto grande mata o processo. GPU no celular é instável (SIGSEGV de OpenCL
relatado); CPU é o caminho confiável. Modelo **não cabe no APK** — baixar em runtime.

---

## 6. Saída estruturada (extração de dados)

| Provedor | Mecanismo | Garantia |
|---|---|---|
| OpenAI | `text.format = {type:"json_schema", strict:true, schema}` (Responses) / `response_format` (Chat Completions) | Aderência ao schema; exige `additionalProperties:false` e **todos** os campos em `required` (opcional se emula com `["string","null"]`); até 5.000 propriedades, 10 níveis. Ainda pode haver `refusal` ou corte por `max_tokens`. https://developers.openai.com/api/docs/guides/structured-outputs |
| Anthropic | `output_config.format = {type:"json_schema", schema:…}` (GA; `output_format` está deprecado) | Constrained decoding via gramática compilada. Sem `oneOf`, sem `recursive`, sem constraints numéricas; `additionalProperties:false`; limites: 20 strict tools, 24 parâmetros opcionais, 16 unions; primeira chamada com schema novo tem latência de compilação (cache 24 h). https://platform.claude.com/docs/en/build-with-claude/structured-outputs |
| Google | `generationConfig.responseMimeType="application/json"` + `responseJsonSchema` (ou `responseSchema`, subconjunto OpenAPI) | Schema validado; `responseJsonSchema` é o campo recomendado (o outro virou "internal detail"). https://aistudio.google.com/api-reference/generate-content/generate-content |
| Ollama (local) | `format` = `"json"` ou objeto JSON Schema | Gramática local; doc recomenda **repetir o schema no prompt** e `temperature: 0`. Funciona também via API compatível com OpenAI (`response_format`). https://docs.ollama.com/capabilities/structured-outputs |
| llama.cpp | GBNF grammars / `json_schema` → gramática | Base de tudo que é local; mais frágil quanto menor o modelo |

Para genealogia, o schema típico (pessoa, evento, data, local, relação, fonte, confiança) cai
bem dentro do que os três provedores suportam. O que quebra na prática: modelos pequenos
locais repetindo JSON ou inventando campos — relato consistente em fontes de terceiros.

---

## 7. Recomendação técnica (curta)

1. **BYOK + Tauri**: chamada no processo Rust (plugin `http` com escopo por domínio, ou comando
   próprio), chave na Credential Manager do Windows via crate `keyring` (plugin da comunidade
   até o first-party de secure-storage sair). Nunca em `plugin-store`.
2. **Fallback navegador puro** (se houver build web): CORS já está liberado nos três provedores —
   Anthropic exige `anthropic-dangerous-direct-browser-access`; Gemini exige key no header.
   Ainda assim, no navegador a chave fica em `localStorage` e é legível por XSS; Tauri é melhor.
3. **Streaming**: um adaptador por provedor, três formatos (SSE nomeado OpenAI, SSE nomeado
   Anthropic sem `[DONE]`, SSE Gemini com `alt=sse`, NDJSON Ollama). Não usar `EventSource`.
4. **Custo**: irrelevante por chamada; implementar cache de prompt quando o contexto for repetido.
5. **Local é opcional, não padrão**: Windows com 8 GB de VRAM roda 8B; Android só 1–4B de forma
   confiável. Vender "funciona offline" no celular com 8B é promessa que não se cumpre.

---

## 8. Não verificado / incerto

- Preços: lidos hoje nas páginas oficiais; mudam sem aviso. Não reconferi cada linha das tabelas
  de batch/cache além do que está citado.
- Mínimos de hardware do **Ollama** e do **llama.cpp**: as docs não publicam número. Todos os
  "6 GB para 8B" vêm de sites de terceiros que calculam a partir do tamanho do arquivo — são
  estimativas, não medições. Não tratei como fato.
- Velocidades em tok/s: só citei as que têm comando/dispositivo registrado na fonte. Não medi
  nada localmente (não há GPU nesta máquina nem celular conectado).
- **Tauri stronghold**: a descontinuação está confirmada por issue oficial aberta; a data de
  remoção (v3) não está anunciada. O plugin first-party de keychain é PR draft, pode mudar.
- `keyring` no **Android**: o plugin `tauri-plugin-keyring` só habilita backends
  apple/windows/secret-service no Cargo.toml — não cobre Android. Se o app for para Android,
  essa camada precisa ser escrita à mão sobre o Keystore.
- SvelteKit: variáveis `PUBLIC_*` / `$env/static/public` vão para o bundle do cliente — comportamento
  documentado, mas não reconferi a página nesta sessão.
- Lista de aparelhos com Gemini Nano muda por versão de AICore e por RAM; a lista citada é a de
  2026-12-06 e já estava diferente da de outubro.
