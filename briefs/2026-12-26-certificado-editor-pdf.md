# IF-20261226-011 — CertificadoEmLote: editor de PDF modelo com caixas de texto mapeadas (brief)

**order_id:** IF-20261226-011 · **Projeto:** IF (item do P-04 · CertificadoEmLote, repo `Site TechFinder Servicos`)
**Origem:** DEV via MegaMan 2026-12-23 23:51 (fila aprovada pos. 37; `certificado-editor-pdf-colunas`) — palavras literais não registradas na fila-estado (não inventar literal).
**Repos do despacho:** `2-Gestor` (base 78f9201), `2.1 - Industries Flow` (base be0d283), `2.3 - Fiscal` (base 1a6dc07) + **despacho complementar seq 686**: `C:\MarlonScripts\Site TechFinder Servicos` (base 0807c5d). **A entrega é só no `Site TechFinder Servicos`.**
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; commit com trailer `Ordem: IF-20261226-011`; sem push (gestor registra falha_push).

## PALAVRAS DO NMARLON
Não registradas na fila-estado — não inventar citação. Aprovação: NMarlon 2026-12-23 23:51.

## Descrição da ordem (literal do ledger)

"Editor do CertificadoEmLote (pagina publica techfinder.dev.br/certificados): ler um PDF modelo, mostrar o visual dele, o usuario mapeia cada coluna do CSV/lista para uma caixa de texto clicada no PDF, criar/editar caixas de texto sobre o PDF e exportar todos os certificados de uma vez, com processamento local no navegador (sem enviar o PDF/dados para servidor). So a pagina do CertificadoEmLote; nao tocar no site principal Tech Finder nem no Painel sem ordem. Manter o que ja funciona (faixa alfa, entrada manual, limite gratuito vigente) sem regressao. Aceitacao: fluxo conferido na pagina real com PDF modelo + CSV de exemplo (mapear coluna -> caixa, gerar lote, baixar), nao so no codigo; plano escrito antes de executar; gestor delega ao OpenCode tudo que for delegavel; commit sempre + push sempre (push bloqueado: relatar, nunca forcar outro caminho); relato curto com evidencia e certificacao de delegacao (quem executou o que)."

*Dono: gestor `techfinder-p04` (CertificadoEmLote, repo `Site TechFinder Servicos`); esta execução foi despachada pelo fluxo IF ao GESTOR-IF com despacho complementar para o repo do site (seq 686).*

## Contexto já verificado (não re-investigue)

- Repo `C:\MarlonScripts\Site TechFinder Servicos`, branch `main`, limpo, HEAD `0807c5d` (faixa alfa). Entrega só em `certificados/`, `scripts/test_certificados.py`, `scripts/fixtures/`.
- `certificados/index.html` (~220 linhas): passos `01 #passo-csv`, `02 #passo-modelo`, `03 #passo-gerar` (`#btn-gerar`) e na coluna lateral `04 #passo-preview`. IDs que os testes usam e **não podem sumir nem mudar de comportamento**: `#csv-file #nomes-manuais #csv-summary #csv-header-info #manual-info #stat-total #stat-valid #stat-invalid #stat-invalid-reasons #valid-preview #invalid-list #campo-curso #campo-data #campo-carga #campo-instrutor #campo-texto #contador-texto #btn-gerar #mensagem-geracao #resultados #resultados-resumo #baixar-zip #resultados-lista #preview-nome #preview-curso #preview-data #preview-carga #preview-instrutor #preview-texto #limite-gratuito #apoio-kofi`.
- `certificados/certificados.js` (974 linhas, IIFE, `var`/`function`, sem build): `parseCsvText` devolve `{delimiter, headerDetected, total, valid:[{name,line}], invalid}`; `buildCombined` devolve `valid:[{name,line,source}]`; `getModel`, `updatePreview`, `handleGenerate` (hoje **síncrono**: `buildCertificatePDF` por nome → `buildZip` → `#resultados`), `buildZip`, `makeUniqueFilename`, `sanitizeFileBase`, `showMessage`, `clearGenerated`; `state = {csvParsed, combined, generatedUrls}`.
- `certificados/certificados.css` (550 linhas, classes `.cert-*`, tokens de `/assets/css/site.css`).
- `scripts/test_certificados.py`: servidor 127.0.0.1 com **CSP** `default-src 'self'; img-src 'self' data:; style-src 'self'; font-src 'self'; script-src 'self' https://static.cloudflareinsights.com; connect-src 'self' https://cloudflareinsights.com; form-action 'self'; frame-ancestors 'none'; base-uri 'self'; object-src 'none'`; Playwright `chromium.launch(channel="msedge", headless=True)`; 1675 PASS / 0 FAIL. `static_checks()` lê SÓ `certificados/index.html`, `certificados.css`, `certificados.js` e proíbe neles: `<style`, `style=` inline, `setAttribute('style'`, `http://`, `fetch(`, `XMLHttpRequest`, `sendBeacon`, `WebSocket`, `EventSource`, `eval(`, `new Function`, `googletagmanager/googleapis`; `src`/`href` externos só hosts permitidos. Testes clicam `#btn-gerar` e esperam `#resultados:not([hidden])`; também medem layout 1440×900 e 390×844 (sem overflow), "zero erros de console/CSP" e "zero requisição depois do load".
- **PROVADO pelo gestor em scratch** (`C:\Users\Marlon\AppData\Local\hermes\cache\scratch\poc-pdf\` — leia se quiser): pdf.js renderiza em canvas e pdf-lib escreve texto **sob a CSP acima**, com acentos (WinAnsi) e coordenadas por `viewport.convertToPdfPoint`; worker same-origin funciona sem `unsafe-eval`. Bibliotecas **já baixadas** (copiar, não baixar de novo):
  - `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\pdfvendor\pdf.min.js` — pdf.js 3.11.174 UMD (320.004 B; sha256 `5b5799e6f8c680663207ac5b42ee14eed2a406fa7af48f50c154f0c0b1566946`); expõe `window.pdfjsLib`; setar `pdfjsLib.GlobalWorkerOptions.workerSrc = "vendor/pdf.worker.min.js"`.
  - `…\pdf.worker.min.js` — 1.087.212 B; sha256 `feabdf309770ed24bba31a5467836cdc8cf639c705af27d52b585b041bb8527b`.
  - `…\pdf-lib.min.js` — pdf-lib 1.17.1 UMD (525.099 B; sha256 `0f9a5cad07941f0826586c94e089d89b918c46e5c17cf2d5a3c6f666e3bc694f`); expõe `window.PDFLib` (`PDFDocument.load/save`, `embedFont(PDFLib.StandardFonts.Helvetica)`, `page.drawText(txt,{x,y,size,font,color})`, `font.widthOfTextAtSize`, `font.getCharacterSet()`).
  Licenças: pdf.js Apache-2.0; pdf-lib MIT.
- Site principal (`https://techfinder.dev.br/`) e Painel não podem mudar.

## Escopo único (repo do site)

### A. Vendor — novo `certificados/vendor/`

- copiar os 3 `.js` do scratch (bytes idênticos; conferir sha256) → `certificados/vendor/pdf.min.js`, `pdf.worker.min.js`, `pdf-lib.min.js`.
- criar `certificados/vendor/VENDOR.md` curto: nome, versão, licença e função de cada um (sem URLs).

### B. `certificados/index.html`

1) Antes de `<script src="certificados.js" defer></script>`, acrescentar (nesta ordem, com `defer`):
```html
  <script src="vendor/pdf.min.js" defer></script>
  <script src="vendor/pdf-lib.min.js" defer></script>
```
2) Renumerar só os rótulos: `passo-gerar` vira `<span>04</span>`; `passo-preview` vira `<span>05</span>`.
3) Inserir a nova seção **entre** a seção `passo-modelo` e a `passo-gerar` (ids/classes exatos; o texto pode ser ajustado de leve):

```html
          <section class="cert-step" aria-labelledby="passo-pdf-modelo">
            <h2 class="cert-step__title" id="passo-pdf-modelo"><span>03</span> Editor no PDF modelo</h2>
            <p class="cert-hint">Envie um PDF modelo — ele fica no seu navegador. Clique em <strong>Adicionar caixa de texto</strong> e depois clique sobre o PDF para criar uma caixa; cada caixa mostra uma coluna do CSV/lista ou um texto fixo.</p>
            <div class="cert-field">
              <label for="pdf-modelo-file">PDF modelo (opcional)</label>
              <input id="pdf-modelo-file" type="file" accept=".pdf,application/pdf">
              <p class="cert-hint" id="pdf-modelo-info">Sem PDF modelo, os certificados saem no modelo de campos A4 paisagem. Com PDF modelo e ao menos uma caixa, o lote inteiro usa o seu PDF.</p>
            </div>
            <div class="cert-pdf-tools">
              <button id="btn-add-caixa" class="btn" type="button" disabled aria-pressed="false">Adicionar caixa de texto</button>
              <button id="btn-limpar-caixas" class="btn" type="button" disabled>Limpar caixas</button>
              <span id="pdf-caixas-info" class="cert-note"></span>
            </div>
            <div id="pdf-paginas" class="cert-pdf-paginas" hidden></div>
            <ul id="pdf-caixas-lista" class="cert-pdf-caixas-lista"></ul>
            <p id="pdf-mensagem" class="cert-message" role="status" aria-live="polite" hidden></p>
          </section>
```

### C. `certificados/certificados.css` (no fim do arquivo)

`.cert-pdf-tools` (flex, wrap, gap, align-items center), `.cert-pdf-paginas` (display grid, gap, margin-top), `.cert-pdf-pagina` (position relative; border 1px solid var(--rule); border-radius 8px; overflow hidden; background #fff), `.cert-pdf-pagina canvas { display:block; width:100%; height:auto; max-width:100%; }`, `.cert-pdf-caixas` (position absolute; inset 0), `.cert-pdf-caixa` (position absolute; border 1px dashed var(--accent); background rgba(56,189,248,0.10); color var(--ink); white-space: pre; cursor: move; user-select: none; line-height: 1.2; padding: 0 1px; font-family: var(--sans);) + `.cert-pdf-caixa.is-selected` (outline 2px solid var(--accent); background rgba(56,189,248,0.22)) + `.cert-pdf-tools .btn.is-active` (destaque), `.cert-pdf-caixas-lista` (list-style none; padding 0; display grid; gap .6rem; margin-top .8rem) + `.cert-pdf-caixa-item` (border 1px solid var(--rule); border-radius 8px; padding .6rem .7rem; display grid; gap .45rem; background var(--block-sand)) + `.cert-pdf-caixa-item__head` (flex; justify-content space-between; font-family var(--mono); font-size .72rem; color var(--muted)) + `.cert-pdf-caixa-item .cert-field` (margin 0) + `.cert-pdf-caixa-item__row` (display flex; flex-wrap wrap; gap .5rem; align-items end). Usar tokens existentes; **sem `style=` no HTML** (o JS pode usar `el.style.x = ...`, CSP permite; **não** `setAttribute("style", …)`).

### D. `certificados/certificados.js` — editor + geração com PDF modelo

Regras: continuar IIFE ES5-like; sem `fetch(`/XHR/`eval(`/`new Function`/`http://`/`setAttribute("style"`; **nada de rede** (PDF/CSV locais); com `state.pdfModelo` nulo ou sem caixas o caminho atual fica **idêntico** (testes existentes!).

**D1. Colunas do CSV.** Em `parseCsvText`: devolver também `columns` e, em cada item de `valid`, `fields`:
- `columns`: se `headerDetected` → `records[0].fields` normalizados (trim; vazio vira "Coluna N"); senão `"Coluna 1".."Coluna N"` com N = maior `fields.length` entre os registros de dados (mínimo 1).
- `valid.push({ name, line, fields: record.fields.map(f => f.trim()) })`.
- `buildCombined`: propagar `fields` (cópia) nos itens de origem csv; `combined.columns = csv ? csv.columns : []`. Manual segue só com `name`.

**D2. Estado/DOM.** `state.pdfModelo = null` (será `{bytes, doc, pages, boxes}`), `state.caixaSel = null`, `state.modoAdd = false`. Em `init`, refs (byId): `pdfModeloFile, btnAddCaixa, btnLimparCaixas, pdfCaixasInfo, pdfPaginas, pdfCaixasLista, pdfMensagem` — não quebrar se ausentes.

**D3. Carregar PDF modelo** (`change` do `#pdf-modelo-file`):
- `file.arrayBuffer()` → `Uint8Array` original **guardado intacto** em `state.pdfModelo.bytes` (para gerar cada certificado depois).
- `pdfjsLib.GlobalWorkerOptions.workerSrc = "vendor/pdf.worker.min.js"` (uma vez); `pdfjsLib.getDocument({ data: bytes.slice() }).promise` → doc; para cada página 1..numPages: `vp = page.getViewport({scale: 2})`; canvas `width/height = vp`; `page.render({canvasContext, viewport: vp}).promise`; montar `div.cert-pdf-pagina[data-page=N]` contendo `canvas` + `div.cert-pdf-caixas`; empilhar em `#pdf-paginas` (tirar `hidden`); guardar `{num, widthPt: page.getViewport({scale:1}).width, heightPt: … , el: wrapper}`.
- `#btn-add-caixa`/`#btn-limpar-caixas` habilitados; `#pdf-modelo-info` → "PDF modelo carregado: N página(s). Clique em Adicionar caixa de texto e depois no PDF."; carregar outro PDF zera boxes/lista.
- Erro (não-PDF/corrompido): `#pdf-mensagem` com erro visível "Não foi possível ler o PDF modelo: …"; `#pdf-paginas` hidden; `state.pdfModelo = null`.

**D4. Adicionar caixa.** `#btn-add-caixa` alterna `state.modoAdd` (`aria-pressed`, classe `is-active`). Com `modoAdd`, clique na página (wrapper `.cert-pdf-pagina`): converter pelo rect do `canvas`: `x = (ev.clientX - rect.left) * widthPt / rect.width`; `y = heightPt - (ev.clientY - rect.top) * heightPt / rect.height` (clamp 0..widthPt/heightPt); criar `{id:"cx"+(++n), page, x, y, w:240, size:18, fonte:"Helvetica", alinhamento:"left", campo:"__nome", texto:""}`; adicionar; desligar modoAdd; redesenhar.

**D5. Caixas: overlay + lista (editar).**
- Overlay: um `div.cert-pdf-caixa[data-id]` por caixa da página, dentro de `.cert-pdf-caixas`: `left = (x/widthPt*100)+"%"`, `top = ((heightPt - y)/heightPt*100)+"%"`, `width = (w/widthPt*100)+"%"`, `transform: translateY(-100%)` (base do texto na linha de base `y`), `font-size = (size * canvas.clientWidth / widthPt)+"px"`; texto de amostra: `__nome` → 1º nome válido (ou "Nome do participante"); `col:i` → `fields[i]` do 1º válido (ou o nome da coluna); `__fixo` → `texto` (ou "Texto fixo"). Classe `is-selected` na selecionada (`state.caixaSel`). Recalcular em `window resize` (função `posicionarCaixas()`).
- Clicar numa caixa seleciona (sem adicionar). **Arrastar** (mousedown na caixa → mousemove no document → mouseup): `x += dxPx*widthPt/rect.width`, `y -= dyPx*heightPt/rect.height`, mantendo dentro da página; atualiza lista/overlay.
- Lista `#pdf-caixas-lista`: `li.cert-pdf-caixa-item[data-id]` com: `.cert-pdf-caixa-item__head` ("Caixa N · página P" + `button.caixa-remover` "Remover"); `select.caixa-campo` (valores: `__nome` "Nome do participante"; `col:<i>` "Coluna: <columns[i]>"; `__fixo` "Texto fixo"); `input.caixa-texto` (text, maxlength 200, só habilitado quando `__fixo`); `select.caixa-fonte` (valores "Helvetica","Helvetica-Bold","Times-Roman","Times-Bold"); `input.caixa-tamanho` (number 6–96, default 18); `select.caixa-alinhamento` ("left" Esquerda, "center" Centro, "right" Direita); `input.caixa-largura` (number 40–2000, default 240 pt); todas com label/aria. `change`/`input` atualizam a caixa, o overlay e `#pdf-caixas-info` ("N caixa(s) em M página(s)"); remover atualiza tudo.
- `#btn-limpar-caixas`: zera caixas (overlay+lista), atualiza info e estado.

**D6. Gerar.** `handleGenerate` mantém validações e textos atuais. Se `state.pdfModelo && state.pdfModelo.boxes.length > 0` → caminho **assíncrono** (senão o atual, inalterado):
- para cada item válido: `PDFLib.PDFDocument.load(state.pdfModelo.bytes.slice())`; por fonte usada `doc.embedFont(PDFLib.StandardFonts[fonte])`; cada caixa: valor = `__nome`→`item.name`; `col:i`→`(item.fields && item.fields[i]) || ""`; `__fixo`→`box.texto`; vazio (trim) pula; sanitizar caracteres fora de `font.getCharacterSet()` → "?"; quebrar em linhas por palavra medindo `font.widthOfTextAtSize(palavra, size)` até `box.w`; desenhar cada linha na página `box.page-1`: `x` = `left`→box.x / `center`→box.x+(box.w-tw)/2 / `right`→box.x+box.w-tw; `y = box.y - linha*box.size*1.2`; `size`, `font`, `color = PDFLib.rgb(0,0,0)`; `await doc.save()`.
- Reusar `makeUniqueFilename`, `buildZip`, `state.generatedUrls` e a MESMA UI de resultados (`#resultados`, `#resultados-resumo`, `#baixar-zip`, `#resultados-lista`, `#mensagem-geracao`).
- Erro: `#mensagem-geracao` visível "Não foi possível gerar com o PDF modelo: …" e resultados ocultos.

### E. Testes (`scripts/test_certificados.py` + fixture)

- Novo fixture `scripts/fixtures/csv-colunas.csv` (UTF-8, `;`):
```
nome;curso;data
João da Silva;Curso de Leitura;20/12/2026
Maria Clara Souza;Curso de Leitura;20/12/2026
```
- `static_checks()`: checar que `index.html` tem `vendor/pdf.min.js`, `vendor/pdf-lib.min.js`, `pdf-modelo-file`, `btn-add-caixa`, `pdf-paginas`, `pdf-modelo-info`.
- Nova `run_pdf_model_flow(browser, base_url)` chamada no `main`: (1) gerar template em tmp com `pymupdf` (842×595) com "CERTIFICADO MODELO" e "Curso:"; (2) `open_page`, `set_input_files("#csv-file", fixtures/csv-colunas.csv)`, esperar `#stat-valid` == 2; (3) `set_input_files("#pdf-modelo-file", template)`, `wait_for_selector("#pdf-paginas:not([hidden]) canvas")`; (4) clicar `#btn-add-caixa` e clicar no 1º canvas a 30% da largura / 45% da altura → `li.cert-pdf-caixa-item` 1; `select_option` do `.caixa-campo` desse item para `col:1`; (5) repetir: add caixa a 30% / 20%; 2º item; campo `__nome`; (6) `#btn-gerar`, esperar `#resultados:not([hidden])`, `#resultados-lista li` == 2; (7) baixar `#baixar-zip` (`expect_download`), abrir com `zipfile`, extrair os 2 PDFs, `pymupdf` texto: contém "CERTIFICADO MODELO", "Curso de Leitura", "João da Silva" (num) e "Maria Clara Souza" (no outro); (8) `check` zero console/page errors no fluxo.
- Rodar `python scripts/test_certificados.py` → `RESULTADO: PASS`, 0 FAIL (colar as últimas linhas).

### F. Commit → publicar → conferir no ar (AGENTS.md do site)

1. `cd "C:/MarlonScripts/Site TechFinder Servicos"` → teste (E) PASS.
2. `bash C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh OPENCODE-WORKSPACE -m "feat(certificados): editor de PDF modelo com caixas de texto mapeadas por coluna" -m "Ordem: IF-20261226-011" -- certificados/index.html certificados/certificados.css certificados/certificados.js certificados/vendor scripts/test_certificados.py scripts/fixtures/csv-colunas.csv`
3. Publicar: `python scripts/deploy.py --upload --somente certificados` (se `--somente` falhar: `python scripts/deploy.py --upload --remote-dir /` e diga). Colar saída.
4. Conferir no ar: `https://techfinder.dev.br/certificados/` 200; HTML tem `pdf-modelo-file` e `btn-add-caixa`; `https://techfinder.dev.br/certificados/vendor/pdf.min.js` = 320004 B; `https://techfinder.dev.br/` 200 e `grep -ci "VERSÃO ALFA"` = 0; página ainda tem `cert-faixa-alfa` (faixa intacta).
5. **Fluxo real no ar** (script Playwright temporário, não commitar): abrir a URL viva; CSV `scripts/fixtures/csv-colunas.csv`; template de tmp; 2 caixas (`col:1` e `__nome`); `#btn-gerar`; baixar ZIP; pymupdf nos PDFs → "Curso de Leitura" + "João da Silva"/"Maria Clara Souza". Colar números e textos (nº de PDFs, achados, erros de console = 0).

## Proibido

Tocar no site principal (index raiz, `assets/`, outras páginas), `painel/`, `sitemap.xml`, `docs/`; `--noindex`; `--remote-dir /beta`; `git push` (bloqueado — o gestor registra falha_push; não forçar); `git add -A`/`.`/`commit -a`; amend/rebase/force; imprimir credenciais; inventar número/versão/prazo; CDN/rede em runtime; `fetch(`/XHR/`eval(`/`new Function`/`setAttribute("style"`/`<style`/`style=` inline nos 3 arquivos da página; baixar os libs de novo; mudar os IDs/textos/comportamentos testados; quebrar a faixa alfa, a entrada manual ou o limite de 30.

## Critério de aceite (verificável)

1. `git show --stat HEAD` → commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-011`; só os arquivos do escopo.
2. `sha256sum certificados/vendor/*.js` = os 3 sha256 acima.
3. `python scripts/test_certificados.py` → `RESULTADO: PASS`, 0 FAIL, com `run_pdf_model_flow` PASS.
4. No ar: página 200 com `pdf-modelo-file`/`btn-add-caixa`; vendor 200 com 320.004 B; faixa alfa intacta; home 200 sem "VERSÃO ALFA".
5. Fluxo real no ar (F5) colado: 2 PDFs no ZIP, "Curso de Leitura" + os 2 nomes, 0 erro de console/CSP.
6. `git status --short` limpo; saída do deploy colada.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou; sem inventar número. Se precisar de decisão do gestor, linha final começando por `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-011
