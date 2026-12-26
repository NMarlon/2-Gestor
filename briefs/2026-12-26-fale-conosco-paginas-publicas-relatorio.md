# IF-20261226-012 — Tech Finder: fale conosco nas páginas públicas (relato)

## RESULTADO
CONCLUIDO. O widget "fale conosco" (aba fixa no lado direito `tf-sugestoes`, igual ao da página principal) entrou nas 4 páginas públicas que ainda não tinham: `/certificados/`, `/privacidade/`, `/en/privacy/`, `/es/privacidad/`. Agora **32/32 páginas públicas** (31 do sitemap + `404.html`) têm o widget; o Painel privado ficou intocado (401, sem widget).

- 4 HTML: `<link sugestoes.css>` + `<script sugestoes.js defer>` no head (na posição padrão das demais) e o bloco canônico de 15 linhas (`<div class="tf-sugestoes" id="tf-sugestoes">` …) após `</footer>` antes de `</body>`.
- `scripts/test_certificados.py`: 4 checagens ajustadas ao conflito (namespace SVG `http://`, `mailto:` do fale conosco, `wa.me` na allowlist; trocou "sem sugestoes.js" por exigir o widget e manter proibidos metricas.js/email.js) — resto intocado.
- `scripts/test_fale_conosco.py` (novo): guarda de regressão — cada página pública tem ids/assets do widget + bloco normalizado igual ao `index.html`; `painel/` sem `tf-sugestoes`.
- Testes: `test_certificados.py` 1708 PASS / 0 FAIL; `test_fale_conosco.py` 234 PASS / 0 FAIL.
- Publicado: `Upload concluido: 9 arquivos. 2.057.609 bytes.`; no ar: 4 páginas 200 com `tf-sugestoes-tab` e `sugestoes.js`; `/` e `/projetos/` 200 com widget intacto; `/painel/` 401.
- Playwright (executor e gestor, separados): aba visível à direita (x=1396 em 1440), painel abre com mailto=1 e wa.me=1, Escape fecha, 390 sem overflow (scrollWidth=390, tab y=776), 0 erro de console/página nas 4.

## status
CONCLUIDO — aceite conferido no ar (4 páginas + demais sem regressão); push pendente (falha_push).

## arquivos_alterados
- Site, commit `9e1667a` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-012`): 6 arquivos, +198/−5 — `certificados/index.html`, `privacidade/index.html`, `en/privacy/index.html`, `es/privacidad/index.html` (+17 cada), `scripts/test_certificados.py` (+17/−5), `scripts/test_fale_conosco.py` (+118).
- 2-Gestor: brief `briefs/2026-12-26-fale-conosco-paginas-publicas.md` (commit `65fda1d`, GESTOR-IF) + este relato. Despacho complementar seq 698.

## comandos_executados
- `despachante.py despachar --order IF-20261226-012 --repo "C:\MarlonScripts\Site TechFinder Servicos" --gestor GESTOR-IF --ator megaman` (seq 698); `brief` (seq 699) + commit do brief.
- `oc-brief.ps1 -Dir "C:/MarlonScripts/Site TechFinder Servicos" -Brief .../2026-12-26-fale-conosco-paginas-publicas.md -LogPath .../oc-fale-conosco.log` → exit 0, 1 tentativa, `opencode/deepseek-v4.1-flash-free`.
- Verificação do gestor: `git show --stat/diff`; `python scripts/test_fale_conosco.py` (234/0); curl; `check_live_fale_conosco.py` (Playwright msedge) nas 4 URLs.

## evidencia
- `git show --stat 9e1667a` → 6 files, +198/−5; autor `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; trailer `Ordem: IF-20261226-012`.
- Log do oc-brief: `Checagens: 1708 PASS / 0 FAIL` e `RESULTADO: PASS` (test_certificados); `Checagens: 234 PASS / 0 FAIL` e `RESULTADO: PASS` (test_fale_conosco); `Upload concluido: 9 arquivos. 2.057.609 bytes.`
- Nota honesta: a 1ª rodada do `test_fale_conosco.py` deu 232/2 FAIL em `FileFuse/index.html` e `FileFuse/privacidade/index.html` porque essas duas páginas usam a variante do link de e-mail com `data-email-*` (email.js) em vez do `href="mailto:…"`; o teste passou a normalizar essa variante ao comparar com o bloco do `index.html` (o resto do bloco é idêntico) — sem isso as 2 páginas antigas falhariam.
- No ar (gestor): `/certificados/`, `/privacidade/`, `/en/privacy/`, `/es/privacidad/` 200, cada uma com 1 `tf-sugestoes-tab` e 1 `sugestoes.js`; `/` 200 com widget; `/painel/` 401.
- Playwright do gestor (4 URLs, 1440×900 → 390×844): `tab visible=True x=1396 right=True y=375 | panel=True mailto=1 wa=1 esc_closed=True | mobile sw=390/390 tab_y=776 | console_errs=0 page_errs=0`.
- `git status --short` limpo após o commit.

## nao_testado
- Só Chromium/msedge headless; não em Firefox/Safari nem aparelho físico.
- `en/privacy` e `es/privacidad` mostram o widget em PT (igual às demais páginas EN/ES do site — o bloco é o mesmo nos 3 idiomas).
- Não testado o link real de WhatsApp/mailto abrindo no cliente de e-mail (só a existência dos hrefs).

## riscos
- O `test_certificados.py` ficou um pouco mais permissivo para o `mailto:` e para `wa.me` (apenas no bloco do fale conosco; `metricas.js`/`email.js` seguem proibidos no /certificados/).
- O widget no /certificados/ sobrepõe a regra antiga "sem sugestões" (decisão da ordem; os assets são locais e não muda a privacidade: nenhum dado é enviado ao abrir a página).
- Push pendente (Site 4 à frente de origin/main; 2-Gestor 68; 2.1 15).

## proximo_passo
- NMarlon abrir https://techfinder.dev.br/certificados/ e conferir a aba "Sugestões" no lado direito.

## Perguntas do OpenCode
nenhuma

## Delegacao
- OpenCode (oc-brief, exit 0, 1 tentativa): editou as 4 páginas, ajustou 4 checagens do teste do CertificadoEmLote, criou `test_fale_conosco.py`, rodou os dois testes, commitou `9e1667a`, publicou por FTP e conferiu por curl + Playwright.
- Gestor: despacho complementar seq 698, brief `65fda1d`, disparo do oc-brief, verificação independente (git, log, curl, Playwright próprio nas 4 URLs).

## Onde está registrado
Site commit `9e1667a` (`certificados/index.html`, `privacidade/index.html`, `en/privacy/index.html`, `es/privacidad/index.html`, `scripts/test_certificados.py`, `scripts/test_fale_conosco.py`); `2-Gestor/briefs/2026-12-26-fale-conosco-paginas-publicas.md`; log `2-Gestor/logs/oc-fale-conosco.log`; ledger seq 696–.

Ordem: IF-20261226-012
