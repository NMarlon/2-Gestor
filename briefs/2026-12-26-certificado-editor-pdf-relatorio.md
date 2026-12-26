# IF-20261226-011 — CertificadoEmLote: editor de PDF modelo com caixas mapeadas (relato)

## RESULTADO
CONCLUIDO. A página /certificados/ ganhou o editor: envia o PDF modelo (fica no navegador), mostra o visual renderizado, o usuário clica "Adicionar caixa de texto" e clica sobre o PDF para criar caixas, mapeia cada caixa para uma coluna do CSV/lista ou texto fixo (tamanho, fonte, alinhamento, largura; arrastar; remover), e gera o lote inteiro por cima do PDF modelo — tudo local, publicado e conferido no ar.

- `certificados/index.html`: nova seção 03 "Editor no PDF modelo" (`#passo-pdf-modelo`, `#pdf-modelo-file`, `#btn-add-caixa`, `#btn-limpar-caixas`, `#pdf-paginas`, `#pdf-caixas-lista`, `#pdf-modelo-info`, `#pdf-caixas-info`, `#pdf-mensagem`), scripts locais `vendor/pdf.min.js` e `vendor/pdf-lib.min.js` antes de `certificados.js`; modelo/gerar/prévia renumerados 04/05.
- `certificados/certificados.js` (+796): colunas do CSV (`columns`/`fields`), carregamento/render do PDF com pdf.js (canvas, overlay de caixas), caixas (adicionar por clique, selecionar, arrastar, mapear `__nome`/`col:<i>`/`__fixo`, tamanho/fonte/alinhamento/largura, remover, limpar), geração assíncrona com pdf-lib (quebra de linha por palavra, alinhamento, sanitização WinAnsi), mesma UI de resultados/ZIP; caminho antigo intacto quando não há PDF modelo com caixas.
- `certificados/certificados.css` (+178) e `certificados/vendor/` (pdf.js 3.11.174 UMD + worker, pdf-lib 1.17.1 UMD, VENDOR.md) — bibliotecas locais, sem CDN/rede em runtime.
- `scripts/test_certificados.py` (+120): checagens estáticas novas + `run_pdf_model_flow` (template gerado com pymupdf, CSV de colunas, 2 caixas `col:1` e `__nome`, gera, baixa ZIP, confere PDFs) + fixture `scripts/fixtures/csv-colunas.csv`.
- Testes: `Checagens: 1706 PASS / 0 FAIL` → `RESULTADO: PASS` (eram 1675).
- Publicado: `Upload concluido: 6 arquivos. 2.016.925 bytes.`; no ar: página 200 com `pdf-modelo-file`/`btn-add-caixa`, vendor 200 (320.004 B), faixa alfa intacta (3 ocorrências de `cert-faixa-alfa`), home 200 com 0 "VERSÃO ALFA".
- Fluxo real no ar (executor e gestor, separados): CSV 2 válidos → PDF modelo 1 página → 2 caixas (`col:1`→"Curso de Leitura"; `__nome`→"João da Silva") → 2 certificados, ZIP 3.304 B com `certificado-João-da-Silva.pdf` e `certificado-Maria-Clara-Souza.pdf`, ambos com "CERTIFICADO MODELO" + "Curso de Leitura" + o nome certo; 0 erros de console/página.

## status
CONCLUIDO — aceite da ordem conferido na página real (mapear coluna → caixa, gerar lote, baixar). Push pendente (falha_push).

## arquivos_alterados
- Site, commit `1a91574` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-011`): 9 arquivos, +1154/−38 — `certificados/index.html` (+24), `certificados/certificados.css` (+178), `certificados/certificados.js` (+796), `certificados/vendor/{pdf.min.js,pdf.worker.min.js,pdf-lib.min.js,VENDOR.md}`, `scripts/test_certificados.py` (+120), `scripts/fixtures/csv-colunas.csv` (+3). Publicação FTP.
- 2-Gestor: brief `briefs/2026-12-26-certificado-editor-pdf.md` (commit `25da098`, GESTOR-IF) + este relato. Despacho complementar seq 686.

## comandos_executados
- `despachante.py despachar ... --repo "C:\MarlonScripts\Site TechFinder Servicos" --gestor GESTOR-IF --ator megaman` (seq 686) antes do 1º commit; `brief` (evento seq 687) + commit do brief.
- `oc-brief.ps1 -Dir "C:/MarlonScripts/Site TechFinder Servicos" -Brief .../2026-12-26-certificado-editor-pdf.md -LogPath .../oc-certificado-editor-pdf.log` → exit 0, 1 tentativa, `opencode/deepseek-v4.1-flash-free`.
- Verificação do gestor: `git show --stat`; sha256 dos vendor; `python scripts/test_certificados.py` (log: 1706 PASS / 0 FAIL); curl no ar; script próprio `check_live_editor.py` (Playwright/msedge) contra a URL viva.

## evidencia
- `sha256sum certificados/vendor/*.js` → `5b5799e6…6946` (pdf.min.js), `feabdf30…527b` (pdf.worker.min.js), `0f9a5cad…694f` (pdf-lib.min.js) — iguais aos do scratch.
- Log do oc-brief: `Checagens: 1706 PASS / 0 FAIL (total 1706)` / `RESULTADO: PASS`; deploy `Upload concluido: 6 arquivos. 2.016.925 bytes.`
- `curl` no ar: `/certificados/` 200 e HTML com `pdf-modelo-file`/`btn-add-caixa`/`pdf-paginas` (4 ocorrências do grep); `vendor/pdf.min.js` 200 e 320.004 B; `cert-faixa-alfa` 3; `/` 200 e 0 "VERSÃO ALFA".
- Verificação independente do gestor (`check_live_editor.py`): `http 200 | pdfjs True | pdflib True`; `csv valid 2`; `info: PDF modelo carregado: 1 página(s)…`; `caixas: 2 caixa(s) em 1 página(s)`; `resultados: 2 | 2 certificados gerados.`; ZIP entries `['certificado-João-da-Silva.pdf','certificado-Maria-Clara-Souza.pdf']`; texto de cada PDF: `CERTIFICADO MODELO | Curso: | Curso de Leitura | João da Silva` / `… Maria Clara Souza`; `console errors: 0 | page errors: 0`.
- Saída do executor (mesmo fluxo, antes): `download: certificados.zip 3304 bytes`, `all CERTIFICADO MODELO: True`, `all Curso de Leitura: True`, `console errors: 0 []`.

## nao_testado
- Só Chromium/msedge headless; não em Firefox/Safari/aparelho físico.
- Só template de 1 página nos testes; multi-página, páginas rotacionadas e PDFs protegidos/criptografados não testados.
- Arrastar caixa com o mouse só pela implementação (o teste automatizado usa clique + mapeamento; não mediu o drag).
- Fonte alternativa (Times) / texto fixo não exercitados no teste E2E.

## riscos
- ~2 MB de vendor na pasta certificados (pdf.js + pdf-lib) — deploy e repositório cresceram; só carregam na página do CertificadoEmLote.
- Sem dependência externa em runtime; se o HTML/JS mudar, os testes estáticos e o E2E protegem a regressão.
- PDFs com fontes embutidas/senha podem falhar ao carregar (mostra mensagem de erro).
- Push pendente (Site 3 à frente de origin/main; 2-Gestor 65; 2.1 15).

## proximo_passo
- NMarlon testar em https://techfinder.dev.br/certificados/ com um PDF modelo real; push pendente.

## Perguntas do OpenCode
nenhuma

## Delegacao
- OpenCode (oc-brief, exit 0, 1 tentativa): vendou as libs (copiadas do scratch), editou HTML/CSS/JS/testes/fixture, rodou a suíte (1706 PASS / 0 FAIL), commitou `1a91574`, publicou por FTP (`--somente certificados`, 6 arquivos) e rodou o fluxo real no ar com Playwright (CSV + PDF modelo, 2 caixas, ZIP, textos).
- Gestor: despacho complementar seq 686, brief `25da098`, disparo do oc-brief, verificação independente (sha256, curl, leitura do log) e repetição própria do fluxo real no ar (`check_live_editor.py`).

## Onde está registrado
Site commit `1a91574`; `certificados/index.html`, `certificados.css`, `certificados.js`, `certificados/vendor/`, `scripts/test_certificados.py`, `scripts/fixtures/csv-colunas.csv`; brief e relato em `2-Gestor/briefs/`; log `2-Gestor/logs/oc-certificado-editor-pdf.log`; ledger seq 684–.

Ordem: IF-20261226-011
