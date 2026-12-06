# 04 — Arquitetura técnica e decisão de empacotamento

> **Status:** avaliação de planejamento, 2026-12-06. Nada compilado neste projeto.
> Fatos de versão/política têm fonte e data; onde não há medição, está dito.
> A decisão final de empacotamento é do DEV — aqui vão prós, contras e recomendação.

---

## 1. Requisitos que mandam na arquitetura

| Requisito | Consequência |
|---|---|
| Windows + Android | Um front (SvelteKit) e uma camada nativa por plataforma |
| Local-first, sem conta/servidor | Dados no aparelho; sync é opcional e posterior |
| Importar GEDCOM 5.5.1, 7 e GEDZIP | Parser próprio ou biblioteca que cubra os três |
| 1.000–10.000 pessoas | Banco local + renderização com virtualização/LOD |
| IA híbrida (BYOK + local opcional) | Camada de provedores, chave segura, streaming, limite de custo |
| Android gratuito com anúncios | SDK de anúncio nativo; política da Play; consentimento |
| Pessoas vivas | Máscara por padrão; nada de nuvem sem consentimento |
| Um dev solo | Minimizar shells e manutenção; automatizar build/teste |

---

## 2. Empacotamento — prós e contras

### 2.1 Tauri 2

**Fatos (06/12/2026):** estável desde 02/10/2024; linha 2.12 (26/09/2026), CLI 2.13
(28/11/2026) — https://tauri.app/blog/tauri-20/ e https://tauri.app/blog/tauri-2.12/.
Build Android **em Windows é suportado**, com Android Studio/JBR, SDK, NDK e
`JAVA_HOME`/`ANDROID_HOME`/`NDK_HOME` — https://tauri.app/start/prerequisites/.
Symlink exigia Developer Mode no Windows, corrigido na CLI 2.13
(https://github.com/tauri-apps/tauri/issues/16087). Plugins: `sql` **full** no Android;
`fs` e `dialog` **parciais** (sem folder picker; SAF devolve `content://`) —
https://tauri.app/plugin/file-system/. O próprio time admite que mobile não é
first-class (https://tauri.app/blog/tauri-2-0-0-release-candidate/). Windows usa
WebView2; Android usa o System WebView do aparelho, versão fora do seu controle —
https://tauri.app/reference/webview-versions/. Tamanho: NSIS ~1,05 MB medido por
terceiro; APK 10–14 MiB por ABI. Assinatura Windows exige HSM desde 06/2023; EV não dá
mais reputação imediata no SmartScreen; Azure Artifact Signing US$ 9,99/mês —
https://tauri.app/distribute/sign/windows/. iOS não sai de Windows.

**Prós:** um código para Windows e Android; binário pequeno; SQLite real; Rust como
camada de dados; sem CORS nas chamadas de IA (plugin HTTP); bom para desktop.

**Contras:** mobile é segunda linha; `fs`/`dialog` parciais no Android; WebView do
Android fora do controle; ecossistema de plugins mobile menor — **e o anúncio é o ponto
frágil**: os plugins de AdMob para Tauri são comunitários e imaturos
(`tauri-plugin-ad2mob`, criado 21/09/2026, ~3 estrelas;
`tauri-plugin-google-admob` 0.1.1). Não são base para receita.

### 2.2 Capacitor 9

**Fatos (06/12/2026):** `@capacitor/core` 9.1.0 (04/12/2026), GA 9.0.0 em 30/11/2026
(https://registry.npmjs.org/@capacitor/core). Exige Android minSdk 26,
`compileSdk`/`targetSdk` 37, AGP 9, JDK 21; iOS 16+, Xcode 27+
(https://capacitorjs.com/docs/updating/9-0). É um contêiner nativo com o WebView do
sistema; o mesmo código roda como PWA
(https://capacitorjs.com/docs/web/progressive-web-apps). Publica como app nativo normal
na Play (https://capacitorjs.com/docs/android/deploying-to-google-play).

**SQLite:** `@capacitor-community/sqlite` 8.1.1 (06/08/2026) — anterior ao GA do core
9; nativo com SQLCipher, mas **compatibilidade com o core 9 não foi medida**. No
web/PWA vira `jeep-sqlite` + `sql.js` (WASM) em IndexedDB, com versões travadas
(https://github.com/capacitor-community/sqlite).

**Filesystem:** `@capacitor/filesystem` 9.0.0 (30/11/2026); o escopo exato de diretórios
no Android 14+/15+ sem SAF não foi verificado.

**Anúncio:** `@capacitor-community/admob` **9.0.0, de 02/12/2026**, alinhado ao
Capacitor 9, Android API 26+, com banner, interstitial, rewarded, rewarded
interstitial, app open, UMP e eventos de receita; ~158 mil downloads semanais
(https://github.com/capacitor-community/admob/releases/tag/v9.0.0,
https://www.npmjs.com/package/@capacitor-community/admob). É o caminho maduro para o
modelo gratuito com anúncio.

**Prós:** ecossistema mobile mais rico (AdMob, SQLite, filesystem, keystore); Play
Store como app normal; um projeto Android simples; a mesma UI vira PWA.

**Contras:** **não tem alvo desktop mantido** — `@capacitor/electron` parou em 2.5.0
(2021); Windows com Capacitor = PWA instalada ou outro shell. O plugin de SQLite está
atrás do core 9 (risco a medir). O WebView também é o do sistema.

### 2.3 PWA + TWA

**Fatos:** TWA publica o PWA na Play via Bubblewrap + Digital Asset Links; AAB e Play
App Signing obrigatórios (https://developer.chrome.com/docs/android/trusted-web-activity/android-for-web-devs).
Sem FS nativo e sem SQLite de arquivo: o conteúdo roda no Chrome e o storage é o do
navegador. Primeiro lançamento offline quebra sem `LauncherActivity` nativa
(https://developer.chrome.com/docs/android/trusted-web-activity/offline-first). A
política de Spam da Play pune app cujo propósito primário é "provide a webview"
(https://support.google.com/googleplay/android-developer/answer/9899034). No Safari, o
storage pode ser apagado após 7 dias sem interação
(https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria).

**Prós:** menor esforço de publicação; um único código web; atualização instantânea.

**Contras:** não atende "arquivo local + SQLite de verdade"; offline de primeiro
lançamento é frágil; anúncio em TWA tende a AdSense (web), não AdMob (app), com risco
de política; dados podem ser evictados. **Não recomendado para o requisito local-first.**

### 2.4 Electron

**Fatos:** 45.6.1 (03/12/2026), Node + Chromium embutidos
(https://github.com/electron/electron). Sem alvo móvel. Tamanho de terceiro: ~244 MiB
e ~409 MB de RAM em demo (N=1, macOS) — ordem de grandeza, não benchmark
(https://www.gethopp.app/blog/tauri-vs-electron).

**Prós:** desktop maduro, acesso total a arquivo, SQLite via `better-sqlite3`, caminho
trivial com SvelteKit.

**Contras:** não resolve a Play Store; pesado; segunda stack para manter.

---

## 3. Matriz de decisão

| Critério | Tauri 2 | Capacitor 9 | PWA+TWA | Electron |
|---|---|---|---|---|
| Windows | **Nativo, ótimo** | PWA ou shell extra | PWA | **Nativo, ótimo** |
| Android | Sim, segunda linha | **Sim, first-class** | Sim, via Chrome | Não |
| SQLite nativo | **Sim (sql full)** | Sim (plugin atrás do core) | Não | Sim |
| Arquivo local | Parcial (SAF) | Sim (plugin FS) | Seletor web | **Total** |
| Anúncio nativo | Comunitário/imaturo | **AdMob 9 alinhado** | AdSense web; rewarded nativo **não** | Não se aplica |
| Play Store | Sim | **Sim, app normal** | Sim, com DAL | Não |
| Tamanho | **~1–3 MB Win / 10–14 MiB APK** | WebView + assets | Mínimo | ~244 MiB |
| Um dev solo | Médio (Rust) | **Médio-baixo** | Baixo para publicar | Médio |
| Risco principal | Plugin de anúncio | SQLite 8.1.1 × core 9 | Offline/storage | Peso, sem mobile |

### 3.1 Recomendação

**SvelteKit (SPA, `adapter-static`) + Capacitor 9 no Android + Tauri 2 no Windows.**

- **Android:** Capacitor 9 + `@capacitor-community/admob` 9 + SQLite/filesystem. É onde
  o anúncio é confiável e onde o app precisa ser "cidadão de primeira classe" da loja.
- **Windows:** Tauri 2 + `rusqlite`/plugin SQL + filesystem nativo. Sem anúncio, o
  ponto fraco do Tauri não aparece; o instalador é pequeno e o acesso a arquivo é real.
- **Web/PWA:** a mesma build SvelteKit pode ser publicada como demo/documentação; não é
  o alvo principal.
- **Duas camadas nativas finas** (banco, arquivo, chave, anúncio) atrás de uma interface
  TypeScript comum. A UI e as regras de análise são 100% compartilhadas.

**Alternativa de um shell só:** Tauri 2 para os dois. Só faz sentido se um **spike**
provar o plugin de AdMob com anúncio de teste, consentimento UMP e receita de evento em
aparelho real. Sem essa prova, o risco de receita é maior que o custo de manter dois
shells.

**O que não recomendo:** PWA+TWA como produto principal (não atende local-first e não
roda rewarded nativo do AdMob) e Electron (não atende mobile). Podem existir como
complemento, nunca como base.

---

## 4. Camadas da aplicação

```
SvelteKit (UI + regras + i18n)
├── core/            # tipos, validação, checks determinísticos, fila, cache
├── data/            # repositórios (interface única)
│   ├── adapter-capacitor-sqlite   (Android)
│   ├── adapter-tauri-sql          (Windows)
│   └── adapter-wasm-sqlite        (web/PWA, opcional)
├── native/          # arquivo, chave, anúncio, share
│   ├── capacitor     (Android)
│   └── tauri         (Windows)
├── ai/              # provedores, prompts, schema, custo, cache
└── ui/              # telas, componentes, visualização
```

**Regra:** nenhuma tela chama SQLite, filesystem ou SDK de anúncio direto; tudo passa
por `data/` e `native/`. Isso permite trocar o shell sem reescrever a UI.

---

## 5. Modelo de dados

| Tabela | Campos principais | Observação |
|---|---|---|
| `imports` | id, arquivo, fonte, versão GEDCOM, hash, importado_em | um import por arquivo; guarda o bruto |
| `persons` | id (TEXT), xref, nome, sexo, vivo, resn, import_id | id = `import_id:xref` |
| `names` | person_id, tipo, given, surname, prefix, suffix | múltiplos nomes/variações |
| `events` | id, person_id, tipo, data, data_qual, place_id, fonte_ids | data como texto + parsed |
| `families` | id, husb_id, wife_id, import_id | |
| `family_children` | family_id, child_id, ordem | |
| `places` | id, nome, hierarquia, lat, lon, histórico | normalizado |
| `sources` | id, título, autor, url, tipo, qualidade | |
| `citations` | id, source_id, person_id/event_id, page, quay | |
| `media` | id, path, tipo, hash | GEDZIP/arquivo local |
| `analyses` | id, tipo, alvo, input_hash, schema_ver, modelo, json, criado_em | cache |
| `tasks` | id, alvo, tipo, status, prioridade, nota | pesquisa |
| `tags` | id, nome, cor | |
| `settings` | chave, valor | chave de IA nunca aqui |

**Decisões:** IDs em TEXT (evita perda de precisão de f64 no plugin SQL); data em texto
+ campos derivados; o GEDCOM bruto é preservado para reimportar e comparar; toda análise
tem `input_hash` e `schema_ver`.

---

## 6. Importação

1. **Selecionar arquivo** (`.ged`, `.gedzip`, `.zip`).
2. **Detectar** versão, charset, fonte provável, contagem de pessoas/famílias.
3. **Parsear** para o modelo interno; guardar o bruto.
4. **Relatório de importação:** o que entrou, o que foi ignorado, o que é ambíguo.
5. **Normalizar** lugares e nomes (com revisão do usuário).
6. **Indexar** e rodar a camada 0/1 (inventário + diagnóstico).
7. **Mostrar o raio-X** e o primeiro plano de ação.

**Parser:** `@treeviz/gedcom-parser` 2.1.46 cobre 5.5/5.5.1/7.0 + GEDZIP nos dois
sentidos, MIT — mas é mantenedor único (~1 estrela). `read-gedcom` 0.3.2 só cobre 5.5 e
corrompeu o `maximal70.ged` no teste. `oxidged` 0.3.8 (Rust, MIT) é o parser atual do
lado Rust. **Plano:** usar o parser TS como base, vendorizar/forkar, e montar um golden
set com arquivos 5.5.1, 7, GEDZIP, 1k e 10k. Se o parser falhar, escrever o subset
necessário — o `gedcom_to_json.py` do repo é a referência de campos e armadilhas.

**Desempenho medido por terceiro:** 10.000 pessoas = 1,18 MB; 132 ms (`read-gedcom`) /
874 ms (`treeviz`). O gargalo não é o parse; é a renderização.

---

## 7. Visualização da árvore

**Fatos:** Topola (SVG/D3) é desenhada para uma pessoa e limita gerações; family-chart
0.9.0 — o autor diz "1000 is a lot. svg cannot handle so many cards"; vis-network
declara "a few thousand nodes"; sigma.js é WebGL, mas grafo genérico. Estudo da TU
Dresden (2018) mede degradação a partir de ~400 nós/~8.000 elementos e conclui que SVG
≈ canvas em FPS; o ganho do canvas é memória
(https://imld.de/cnt/uploads/Horak-2018-Graph-Performance.pdf).

**Decisão:** renderer próprio em **canvas** com:
- layout por gerações (`d3-hierarchy`/`d3-flextree`);
- virtualização por viewport (só desenha o que aparece);
- LOD: card completo → resumo → ponto, conforme zoom;
- minimapa, busca e "modo foco" em uma pessoa;
- meta: 1.000 pessoas a 60 fps; 10.000 a 30 fps com LOD; se não atingir, WebGL
  (PixiJS/regl) na fase 2.

**Por que não comprar a briga com uma lib pronta:** nenhuma cobre a faixa e o layout
genealógico ao mesmo tempo; a tela é o coração do produto e o risco é nosso.

---

## 8. IA

**Provedores:** OpenAI, Anthropic, Gemini, OpenRouter, Ollama (local). BYOK.

**Camada:**
- `ai/providers/*` com interface comum (streaming, JSON mode, custo).
- `ai/prompts/*` versionados; `ai/schema/*` (JSON Schema) para saída estruturada.
- `ai/router` escolhe modelo por tarefa: barato para extração/classificação, médio para
  dossiê/plano, premium para hipótese/livro.
- `ai/cache` por `input_hash`; `ai/budget` com teto por dia/usuário.
- `ai/mask` remove/mascara pessoas vivas antes de enviar.

**Chave:** Windows Credential Manager (`keyring`); Android Keystore AES-256-GCM. Nunca
em SQLite, log, crash report ou GEDCOM.

**Local:** Windows Ollama/llama.cpp 8B Q4 (~4,9 GB, ~6 GB RAM com contexto 4k) é
viável; Android realista 1B–4B; não prometer 8B offline no celular.

**CORS:** no Tauri, o plugin HTTP roda em Rust (sem CORS); no Capacitor, usar o plugin
HTTP nativo para os provedores que não liberam origem. OpenAI devolve
`Access-Control-Allow-Origin: *`; Anthropic exige
`anthropic-dangerous-direct-browser-access`; Gemini reflete a origem — medido por
preflight em 06/12/2026.

---

## 9. Anúncios e monetização (arquitetura)

- **TWA + AdMob não funciona:** o SDK nativo do AdMob exige view nativa; o TWA é uma
  instância do Chrome em tela cheia e só aceita **AdSense/Ad Manager web**. Para
  rewarded, o shell tem de ser nativo (Capacitor/Tauri) com WebView + SDK. Isso elimina
  PWA+TWA como base do plano gratuito com rewarded.
- **AdMob 9** no Capacitor: banner discreto, interstitial em transição natural,
  **rewarded** para créditos de análise, app open opcional.
- **UMP** obrigatório para consentimento; sem consentimento, anúncio não personalizado
  ou não exibido.
- **Nunca** anúncio dentro da árvore, da ficha ou do fluxo de análise; só em telas de
  espera/resultado e no "ganhar crédito".
- **Receita e custo** ficam em `05-MONETIZACAO.md`; a arquitetura só garante que o
  evento de recompensa vem do callback real do SDK, nunca do "fechou".
- **Play:** app normal (não TWA); declarar anúncios no Data Safety; política de famílias
  se houver público infantil (não é o caso).

---

## 10. Segurança, privacidade e LGPD

- **Local-first:** sem conta, sem servidor, sem telemetria por padrão.
- **Pessoas vivas:** detecção por ausência de óbito + idade; mascarar nome/dados em
  listas, exports e envio à IA; opção "incluir vivos" explícita.
- **Consentimento:** para anúncio (UMP) e para IA em nuvem; granular.
- **Exclusão:** apagar árvore/import apaga banco, cache e arquivos; botão "apagar tudo".
- **Backup:** `VACUUM INTO` + export GEDCOM; o usuário escolhe a pasta.
- **Criptografia:** SQLCipher no Android (plugin); no Windows, avaliar DPAPI/BitLocker
  ou SQLCipher; se não houver, declarar que o banco não é cifrado.
- **LGPD:** política de privacidade, base legal, direitos do titular, encarregado
  (contato), registro de operações; dados de falecidos não são dados pessoais, vivos são.

---

## 11. Build, teste e distribuição

**Build:**
- SvelteKit 3.x (config em `vite.config.js`, `adapter-static`, `ssr=false`, fallback).
- Android: Capacitor 9, JDK 21, AGP 9, targetSdk 37 (Play exige 36+ desde 31/08/2026).
- Windows: Tauri 2.12/CLI 2.13, WebView2, NSIS/MSI.
- CI local primeiro; GitHub Actions depois (build Android no Linux é mais barato).

**Testes:**
- Golden set GEDCOM: 5.5.1, 7.0, GEDZIP, 1k, 10k, com erros plantados.
- Unitários dos checks (camada 0/1) e do parser.
- Snapshot das telas principais em 390×844 e 1440×900.
- Performance: parse, abertura, render 1k/10k, memória.
- Anúncio: IDs de teste do Google; reward só do callback.
- Acessibilidade: contraste, foco, leitor de tela.

**Distribuição:**
- Play: conta US$ 25; conta pessoal exige 12 testadores por 14 dias antes de produção.
- Windows: assinatura de código (HSM/Azure ~US$ 9,99/mês); SmartScreen leva tempo para
  reputação; instalador NSIS.
- **Licença:** **código fechado** (decisão de 06/12). O repo atual é MIT e o que já foi
  publicado continua MIT; o código novo nasce em repositório privado.

---

## 12. Riscos técnicos (ordem de gravidade)

1. **Renderização de 1k–10k.** Nenhuma lib pronta cobre; é a tela central. Mitigação:
   canvas + virtualização + LOD; spike com 1k e 10k antes do MVP.
2. **Plugin SQLite do Capacitor 8.1.1 × core 9.** Mitigação: spike de import/consulta
   em aparelho real; fallback para SQLite via plugin alternativo ou SQLCipher nativo.
3. **WebView do Android** fora do controle de versão. Mitigação: testar em Android 8+
   e WebView atualizado; evitar API exótica.
4. **Anúncio/receita** (eCPM, fill, política). Mitigação: rewarded primeiro; medir com
   números reais; não prometer receita no plano.
5. **Custo de IA** acima do previsto. Mitigação: modelo barato por padrão, cache, teto,
   análise sob demanda.
6. **Exportação do FamilySearch sumir.** Mitigação: aceitar múltiplas fontes e explicar
   o caminho alternativo (apps certificados).
7. **Assinatura Windows** (HSM, custo recorrente). Mitigação: orçar antes de publicar;
   versão inicial pode ser instalador não assinado com aviso, mas não é ideal.
8. **Manter dois shells** (Capacitor + Tauri). Mitigação: camada nativa fina, CI e
   testes compartilhados; se doer, reavaliar Tauri-both com o spike de anúncio.

---

## 13. Não verificado

- Compatibilidade binária real do `@capacitor-community/sqlite` 8.1.1 com Capacitor 9.
- Escopo de filesystem do Capacitor no Android 14+/15+ sem SAF.
- Tamanho final de AAB/APK e de instalador Windows deste app.
- Desempenho real de renderização com 1k/10k no aparelho alvo.
- Fill rate e eCPM reais da conta AdMob (só depois de publicar).
- Se o plugin de AdMob do Tauri funciona em produção (por isso o spike, se for o caso).
