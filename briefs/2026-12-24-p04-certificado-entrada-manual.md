# Brief · IF-20261224-009 · P-04 — CertificadoEmLote: entrada manual de nomes além do CSV

**order_id:** `IF-20261224-009`
**Projeto:** P-04 · Tech Finder · **Origem:** fila aprovada (decisão NMarlon 2026-12-23 23:48; registro seq 291)
**Repos do despacho:** `C:\MarlonScripts\Site TechFinder Servicos` (com remoto `origin` `main`) · `C:\MarlonScripts\2-Gestor` (com remoto `origin` `master`) · `C:\MarlonScripts\2.3 - Fiscal` (sem remoto)
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; todo commit desta ordem leva, em linha própria, o trailer `Ordem: IF-20261224-009`.
**Você trabalha SÓ no repo `C:\MarlonScripts\Site TechFinder Servicos`.** Os demais repos do despacho são do gestor (brief/relato/fichas/log) e não se tocam.
**Autoridades:** esta ordem + `AGENTS.md` do repo do site. Ordem fora do despacho não existe; o brief não se amplia.

## Contexto já verificado (não re-investigue)

- Site estático sem build, no ar em `https://techfinder.dev.br`. `https://techfinder.dev.br/certificados/` respondeu **HTTP 200, 11.295 B, sha256 `927834b05da82a9f6a2c88beefb255e87c35e2db178c50800c5a68c6447faf56`** em 2 leituras iguais (curl, UA Chrome 131, URL limpa, 24/12/2026). `sitemap.xml` tem 31 `<loc>` e já inclui `https://techfinder.dev.br/certificados/` — **não mexer no sitemap**.
- Repo do site: branch `main`, `git status` limpo, HEAD/base **`569d964a17ee25b9eeee0edcd64eb54db80b7884`**; `origin` `git@github.com:NMarlon/Site-TechFinder-Servicos.git`, sincronizado. Só comece se `git log -1` for esse base; commit novo fora do seu → **pare e reporte**.
- Arquivos atuais: `certificados/index.html` (11.207 B), `certificados/certificados.css` (9.067 B), `certificados/certificados.js` (28.110 B, 872 linhas), `scripts/test_certificados.py` (25.018 B, 584 linhas), fixtures `scripts/fixtures/csv-25.csv`, `csv-virgula.csv`, `csv-31.csv`.
- Como o JS funciona hoje (leia você mesmo antes de editar): `parseCsvText(text)` devolve `{delimiter, headerDetected, total, valid:[{name,line}], invalid:[{line,reason}]}`; `normalizeName` faz trim + colapso de espaços; `duplicateKey` = sem acento + minúsculas; `hasContent` exige letra/número; duplicata vira inválida com motivo `duplicado`; linha vazia/só pontuação vira `linha vazia`; `state.parsed` alimenta `renderSummary()` e `updatePreview()`; `handleGenerate()` usa `state.parsed.valid`, bloqueia `valid.length > LIMITE_GRATUITO` (`LIMITE_GRATUITO = 30`) e gera 1 PDF por nome + ZIP; `updatePreview()` mostra `state.parsed.valid[0].name` ou `"Nome do participante"`. Hoje só `handleFileChange` lê `#csv-file`; não existe estado nem campo manual.
- Textos/ids atuais relevantes: `#csv-file`, `#csv-summary`, `#csv-header-info`, `#stat-total`, `#stat-valid`, `#stat-invalid`, `#stat-invalid-reasons`, `#valid-preview`, `#invalid-list`, `#preview-nome`, `#btn-gerar`, `#mensagem-geracao`, `#resultados`, `#resultados-resumo`, `#baixar-zip`, `#resultados-lista`, `#limite-gratuito`, `#apoio-kofi`.
- Comportamento CSV atual (não pode regredir): `csv-25` → 25 linhas de dados, 23 válidas, 2 inválidas (`Linha 25: duplicado`, `Linha 26: linha vazia`); `csv-virgula` → 3 válidas; `csv-31` → 31 válidas bloqueia com mensagem citando 31 e 30, sem ZIP/download. O teste atual foi medido em 547 PASS / 0 FAIL.
- Teste: `python scripts/test_certificados.py` (Python 3.11.9; `pypdf`, `pymupdf`, `playwright` instalados; sobe `ThreadingHTTPServer` local com o CSP literal do `.htaccess`, abre **1** Edge headless via `channel="msedge"`, contexto novo; hoje imprime `Navegadores lançados: 1` e PASS/FAIL). Rode com calma (leva minutos).
- CSP do `.htaccess` (não alterar): `default-src 'self'; img-src 'self' data:; style-src 'self'; font-src 'self'; script-src 'self' https://static.cloudflareinsights.com; connect-src 'self' https://cloudflareinsights.com; form-action 'self'; frame-ancestors 'none'; base-uri 'self'; object-src 'none'`. O teste estático já proíbe `fetch(`, `XMLHttpRequest`, `sendBeacon`, `WebSocket`, `EventSource`, `<style`, `style=`, `setAttribute('style'`, `eval(`, `new Function`, `http://`, `googleapis`, `metricas.js` nos arquivos da página.
- `scripts/deploy.py` já tem `certificados` em `PUBLISHABLE_DIRS`; **não alterar** `deploy.py` nem `.htaccess` nem `sitemap.xml`. `python scripts/deploy.py --dry-run` deve continuar exit 0. O deploy lê `.env` sozinho — **não leia nem imprima `.env`**.
- Limite gratuito continua **30 por lote** (decisão anterior; não mudar o número nem o texto de destaque). O apoio continua Ko-fi (`https://ko-fi.com/marlonviana`), sem checkout novo.

## Escopo único

Acrescentar **entrada manual de nomes (além do CSV)** na ferramenta `/certificados/`, somando-a ao mesmo lote — nada mais. Só estes arquivos podem ser alterados/criados:

- `certificados/index.html`
- `certificados/certificados.js`
- `certificados/certificados.css`
- `scripts/test_certificados.py` (e fixtures em `scripts/fixtures/`, se criar, com nomes claros)

### 1. Campo de nomes manuais (UI)

- No passo 01 (Lista de participantes), acrescentar `<textarea id="nomes-manuais">` com `<label for="nomes-manuais">` em pt-BR (ex.: "Nomes digitados manualmente (opcional)") e dica visível: **um nome por linha**, que se soma aos nomes do CSV na mesma lista, e que **o limite de 30 certificados por lote vale para o total**.
- Atualizar a copy de abertura/meta description/og:description para citar também a digitação manual (ex.: "Carregue um CSV com os nomes ou digite-os manualmente...") — sem inventar recurso, preço ou prazo. Manter `#limite-gratuito` com "Grátis: até 30 certificados por lote" e o restante da página como está (header, nav, footer, Ko-fi).
- Sem `style=` inline, sem `<style>`, sem `<script>` inline, sem recurso externo. CSS novo só em `certificados.css`.

### 2. Regra de combinação e validação (obrigatória)

- **CSV:** exatamente o comportamento de hoje (vírgula/ponto e vírgula, aspas RFC 4180 básico, BOM, detecção de cabeçalho, normalização, duplicata, linha vazia).
- **Manual:** dividir o texto do textarea em linhas por `\r\n`, `\n` ou `\r`. Linhas **vazias ou só espaços no textarea são ignoradas** (não entram em total nem em inválidas). Linha não vazia: normalizar como nome (trim + colapsar espaços internos).
  - Sem `[\p{L}\p{N}]` → inválida, motivo `linha vazia`.
  - Duplicata (comparação `duplicateKey`, sem acento e minúsculas) contra os válidos do CSV **e** contra os válidos manuais anteriores → inválida, motivo `duplicado`. A primeira ocorrência válida prevalece.
  - Caso contrário → válida.
- **Ordem do lote combinado:** válidos do CSV (na ordem do arquivo) primeiro, depois válidos manuais (na ordem do textarea). Inválidos: os do CSV primeiro, depois os manuais.
- **Total combinado:** `#stat-total` = linhas de dados do CSV + linhas não vazias do textarea; `#stat-valid` = válidos combinados; `#stat-invalid` = inválidos combinados. Sempre `total = valid + invalid`.
- **Resumo:** `#csv-summary` visível quando houver CSV lido **ou** pelo menos uma linha não vazia no textarea. Com só manual e sem CSV, `#csv-header-info` deve dizer claramente que não há CSV (ex.: "Nenhum CSV carregado: valendo apenas os nomes digitados."). Acrescentar dentro do resumo um elemento **`id="manual-info"`** com as contagens do manual (ex.: `Nomes digitados: 1 válido, 3 inválidos.`; 0/0 quando não houver manual).
- **`#stat-invalid-reasons`:** motivo combinado com pluralização correta (ex.: `2 linhas vazias, 3 duplicados`; quando não houver inválidas, como hoje).
- **Listas:** `#valid-preview` mostra os primeiros válidos combinados (até 10 + "e mais N"); `#invalid-list` mostra os inválidos combinados, mantendo o formato atual para CSV (`Linha N: motivo`) e identificando os manuais como **`Manual N: motivo`** (N = número da linha no textarea, 1-based, contando as linhas do texto).
- **Prévia:** `#preview-nome` = primeiro válido combinado (ou "Nome do participante" se não houver). Como CSV vem primeiro, com CSV + manual a prévia continua sendo o primeiro nome válido do CSV.
- **Ao digitar no textarea:** atualizar resumo/prévia/contadores em tempo real (evento `input`) e limpar resultados/ZIP já gerados (como já ocorre ao trocar o CSV/modelo). Limpar o texto manual mantendo o CSV volta às contagens só do CSV; limpar o CSV mantendo o texto manual mantém as contagens só do manual.
- **Gerar (`#btn-gerar`):** usa os válidos combinados (1 PDF por nome, ZIP com todos, mesma sanitização de nome de arquivo e desambiguação `-2` etc. de hoje). Se `valid.length > 30`: mesma recusa clara citando o total e 30, **sem** gerar PDF/ZIP/download e sem exibir resultados. Se não houver nome válido (nem CSV nem manual): mensagem clara citando as duas entradas (ex.: "Nenhum nome para gerar: carregue um CSV ou digite os nomes manualmente."), sem arquivos e sem resultados.
- Nada de rede, nada de upload: os nomes digitados nunca saem do navegador (mesmas garantias de hoje).

### 3. Teste de aceite (atualizar `scripts/test_certificados.py` e rodar)

Manter **todas** as checagens atuais passando e acrescentar, no mesmo executável (1 navegador só), os cenários abaixo — com as mesmas provas fortes de hoje (PASS/FAIL impresso, ZIP conferido com `zipfile`, PDFs com `pypdf`/`pymupdf` inclusive bbox, zero rede após load, zero erro de console/CSP, 1440×900 e 390×844 sem rolagem horizontal):

1. **Só manual** — textarea: `João da Silva`, linha em branco, `Ação Oliveira`, `José Antônio`, `joao da silva` (duplicado do 1º, sem acento/minúsculo). Esperado: total 4, válidas 3, inválidas 1 (`Manual 5: duplicado` ou marcador equivalente claramente manual); `#manual-info` com 3 válidos/1 inválido; prévia `João da Silva`; Gerar → ZIP com exatamente 3 PDFs (`certificado-João da Silva.pdf`, `certificado-Ação Oliveira.pdf`, `certificado-José Antônio.pdf`), cada um passando `assert_pdf` (nome completo com acentos, bbox dentro da página).
2. **CSV + manual** — `csv-25` (23 válidas, 2 inválidas) + textarea com 4 linhas não vazias: `  Novo Nome   da Silva  `, `Maria Clara Souza`, `novo nome da Silva`, `---`. Esperado: manual = 1 válida, 3 inválidas (2 `duplicado`, 1 `linha vazia`); total 29, válidas 24, inválidas 5; `#stat-invalid-reasons` com `2 linhas vazias` e `3 duplicados`; `#invalid-list` contendo `Manual 2: duplicado`, `Manual 3: duplicado`, `Manual 4: linha vazia` (além das duas do CSV); prévia continua `João da Silva`; Gerar → ZIP com exatamente 24 PDFs, incluindo `certificado-Novo Nome da Silva.pdf` (nome normalizado com espaços colapsados), todos `assert_pdf` OK e o PDF manual também.
3. **Limite combinado** — `csv-25` + 8 nomes manuais únicos → válidas 31 → Gerar bloqueia: mensagem citando 31 e 30, "Nenhum arquivo foi gerado", `#resultados` oculto, zero downloads, sem `href` no ZIP. Depois `csv-25` + 7 nomes manuais únicos (um deles o nome longo `Ana Beatriz de Albuquerque Viana dos Santos Oliveira e Ferreira Nascimento`) → válidas 30 → Gerar produz ZIP com exatamente 30 PDFs, incluindo o PDF do nome longo dentro da página.
4. **Limpeza** — no cenário 2, apagar o texto manual (textarea vazio) → contagens voltam a 25/23/2; com textarea vazia e sem CSV, Gerar mostra mensagem clara de "nenhum nome" e não gera nada; input de CSV vazio mantendo texto manual → contagens só do manual.
5. **Rede/CSP** — em pelo menos um fluxo manual (só manual e CSV+manual): zero requisições depois do load, nenhuma URL/corpo contendo nome manual, zero erro de console/CSP, responsivo em 1440×900 e 390×844 com o textarea e o botão visíveis.
6. **Estáticas** — manter as checagens estáticas atuais e acrescentar que o HTML tem `id="nomes-manuais"` com `label for`, que não há `style=`/`<style` inline etc. Saída final com contagem PASS/FAIL e exit 0 só se tudo passar.

### 4. Commits, push, dry-run, deploy e medição (ordem obrigatória)

- `git add` só dos arquivos do escopo (por caminho explícito). Um ou mais commits com identidade `OPENCODE-WORKSPACE` e trailer literal `Ordem: IF-20261224-009` (ex.: `git -c user.name="OPENCODE-WORKSPACE" -c user.email="opencode-workspace@2gestor.local" commit -m "feat(certificados): entrada manual de nomes alem do CSV" -m "Ordem: IF-20261224-009"` — a mensagem pode variar, o trailer não).
- Antes de publicar: `python scripts/test_certificados.py` PASS e `python scripts/deploy.py --dry-run` exit 0. Cole a saída dos dois.
- Publicar (autorizado por esta ordem, como na IF-20261221-007): `python scripts/deploy.py --upload --remote-dir /` (sem `--noindex`). O script lê o `.env` sozinho.
- `git push origin main` (se falhar, cole o erro literal; **não** use `--force`; registre o que ocorreu).
- Medir no ar (UA Chrome, URL limpa, **2 leituras iguais**): `curl` em `https://techfinder.dev.br/certificados/` (HTTP 200, mesmo tamanho/sha256; HTML servido contém `id="nomes-manuais"` e a dica de um nome por linha), `https://techfinder.dev.br/` 200, os assets da página (`?v=...`) 200, cabeçalho `Content-Security-Policy` presente. Cole comandos e saídas.

## Proibido

- Tocar em qualquer arquivo fora da lista do escopo: **não** alterar `scripts/deploy.py`, `sitemap.xml`, `.htaccess`, `assets/`, `index.html` da raiz, `projetos/`, `painel/`, `api/`, `privacidade/`, `en/`, `es/`, `docs/`, `briefs/`, `.env`, `.deploy-tmp/`. Não ler, imprimir nem versionar `.env`, chaves ou senhas.
- Tocar em `C:\MarlonScripts\2-Gestor`, `2.3 - Fiscal`, `2.1 - Industries Flow` ou qualquer outro perfil/pasta. Brief/relato/fichas/log são do gestor.
- Mudar `LIMITE_GRATUITO` (30), preço, Ko-fi, textos de privacidade ou adicionar qualquer recurso além da entrada manual (QR, contas, histórico, e-mail, múltiplos modelos, upload etc.).
- Inventar dado de cliente, nome, prazo, preço ou URL; placeholder que passa por real. O texto de exemplo do teste é exemplo declarado.
- CDN/recurso externo em runtime, chamada de rede com nome do visitante, `eval`/`new Function`, `javascript:`, `style` inline, `<style>`, `<script>` inline, `innerHTML` com `style=`.
- Git: `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`, push para outro remoto/branch.
- Se algo do brief for impossível ou contraditório: **pare e diga literalmente**, sem improvisar.

## Critério de aceite (verificável)

1. `python scripts/test_certificados.py` termina exit 0 com PASS/0 FAIL; saída crua colada, incluindo os cenários novos (só manual 4/3/1 → 3 PDFs; CSV+manual 29/24/5 → 24 PDFs; 31 bloqueado; 30 gera 30 PDFs; limpeza; zero rede; responsivo).
2. `python scripts/deploy.py --dry-run` termina exit 0; saída crua (sem "pasta de primeiro nivel nao reconhecida").
3. `git status --short` limpo; `git log --oneline --format="%h %an %s" 569d964a17ee25b9eeee0edcd64eb54db80b7884..HEAD` + `git show --stat` dos commits; cada commit do intervalo com trailer `Ordem: IF-20261224-009`; `git status -sb` sem ahead.
4. `git push origin main` com saída colada (ou erro literal).
5. Saída crua do `python scripts/deploy.py --upload --remote-dir /` e as medições no ar: 2 `curl` iguais em `/certificados/` (200, mesmo tamanho e sha256), marcador `nomes-manuais` presente no HTML servido, `/` 200, assets `?v=` 200, CSP presente.
6. Arquivos alterados listados (com hashes dos commits), e nada além do escopo.

## Contrato de retorno

Responder no fim com: `RESULTADO`, `status`, `arquivos_alterados` (por repo, com hashes), `comandos_executados`, `evidencia` (saídas cruas, URLs, números medidos), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado` (este brief) e o que foi delegado/executado. Informar quantos navegadores o teste lançou, o modelo usado e o resultado de push/deploy. Sem saída crua, não fecha.

Ordem: IF-20261224-009
