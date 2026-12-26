# IF-20261226-012 — Tech Finder: fale conosco no lado direito em todas as páginas públicas (brief)

**order_id:** IF-20261226-012 · **Projeto:** IF (item do P-04 · Tech Finder, repo `Site TechFinder Servicos`)
**Origem:** fila aprovada pos. 38 (`techfinder-fale-conosco-paginas-publicas`), aprovada por NMarlon 2026-12-23 23:52; registrada pelo vigia em 2026-12-26 17:46:51Z (seq 696) e despachada pelo motor (seq 697) + **despacho complementar seq 698** para `C:\MarlonScripts\Site TechFinder Servicos`.
**Repos do despacho:** `2-Gestor` (78f9201), `2.1 - Industries Flow` (be0d283), `2.3 - Fiscal` (1a6dc07) + `Site TechFinder Servicos` (despacho complementar seq 698; base `1a91574`). **A entrega é só no repo do site.**
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; commit com trailer `Ordem: IF-20261226-012`; sem push (o gestor registra falha_push).

## PALAVRAS DO NMARLON
Não registradas na fila-estado — não inventar citação. Aprovação: NMarlon 2026-12-23 23:52.

## Descrição da ordem (literal do ledger)

"Tech Finder: fale conosco (lado direito, como na pagina principal) em todas as paginas de projetos publicos; Painel privado nao precisa. Limites: nao tocar no Painel privado; no site principal so o necessario para o fale conosco nas paginas publicas de projetos; nenhum prompt/console visivel na tela do NMarlon; segredos fora de brief/relato/commit. Aceitacao: fale conosco no lado direito em todas as paginas publicas de projetos, conferido no ar (nao so no codigo); plano escrito antes de executar; gestor delega ao OpenCode tudo que for delegavel; commit sempre + push sempre (push bloqueado: relatar, nunca forcar outro caminho); relato curto com evidencia e certificacao de delegacao (quem executou o que)."

*Dono: gestor `techfinder-p04` (Tech Finder, repo `Site TechFinder Servicos`).*

## Contexto já verificado (não re-investigue)

- Repo `C:\MarlonScripts\Site TechFinder Servicos`, branch `main`, limpo, HEAD `1a91574`. Site estático, sem build. **32 páginas HTML públicas**: 28 já têm o widget "fale conosco" (bloco `tf-sugestoes`: `404.html`, `index.html`, `FileFuse/`, `FileFuse/privacidade/`, `Pathway/`, `projetos/*` 7, `en/`+`en/projetos/*` 8, `es/`+`es/projetos/*` 8); **4 NÃO têm**:
  - `certificados/index.html` (235 linhas, 13.723 B; head: `site.css`, `certificados.css`, `site.js`, `vendor/pdf.min.js`, `vendor/pdf-lib.min.js`, `certificados.js`; termina `</footer></body></html>` nas linhas 232–235)
  - `privacidade/index.html` (202 linhas; head tem `site.js`, `email.js`, `metricas.js`, `lenis.css`, `lenis.min.js`, `smooth-scroll.js`; linha 34 = `metricas.js`)
  - `en/privacy/index.html` (idem, mesma estrutura)
  - `es/privacidad/index.html` (idem)
- **O "fale conosco" = widget canônico `tf-sugestoes`** (aba fixa no lado direito, meio da tela; abre painel com "Escrever um e-mail" `mailto:faleconosco@techfinder.dev.br?subject=Sugest%C3%A3o%20para%20o%20Tech%20Finder` e "Chamar no WhatsApp" `https://wa.me/5511939211652?text=...`). Recursos: `/assets/css/sugestoes.css` (já existe, 282 linhas) e `/assets/js/sugestoes.js` (já existe; abre/fecha, Escape, clique fora, ajuste mobile). **O bloco HTML é idêntico em todas as páginas e nos 3 idiomas (PT)** — 15 linhas no `index.html`, linhas **499–513** (`<div class="tf-sugestoes" id="tf-sugestoes">` … dois `</div>`; 1.851 caracteres):
```html
  <div class="tf-sugestoes" id="tf-sugestoes">
    <button class="tf-sugestoes__tab" data-track="sugestoes-abrir" type="button" id="tf-sugestoes-tab" aria-expanded="false" aria-controls="tf-sugestoes-panel" aria-label="Abrir sugestões">
      <span class="tf-sugestoes__dot" aria-hidden="true"></span>
      <span class="tf-sugestoes__label">Sugestões</span>
      <svg class="tf-sugestoes__icon" xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a4 4 0 0 1-4 4H8l-5 3V7a4 4 0 0 1 4-4h10a4 4 0 0 1 4 4Z"></path><path d="M8 10h8"></path><path d="M8 14h5"></path></svg>
    </button>
    <div class="tf-sugestoes__panel" id="tf-sugestoes-panel" role="dialog" aria-modal="false" aria-labelledby="tf-sugestoes-title" hidden>
      <button class="tf-sugestoes__close" type="button" data-sugestoes-close aria-label="Fechar sugestões">×</button>
      <h2 class="tf-sugestoes__title" id="tf-sugestoes-title" tabindex="-1">Sugestões</h2>
      <p class="tf-sugestoes__text">Tem uma ideia, achou um bug ou pensou em algo que facilitaria seu dia?</p>
      <p class="tf-sugestoes__text">Eu leio tudo e respondo.</p>
      <a class="tf-sugestoes__btn tf-sugestoes__btn--email" data-track="contato-email" href="mailto:faleconosco@techfinder.dev.br?subject=Sugest%C3%A3o%20para%20o%20Tech%20Finder"><span aria-hidden="true">✉</span> Escrever um e-mail</a>
      <a data-track="contato-whatsapp" class="tf-sugestoes__btn tf-sugestoes__btn--whatsapp" href="https://wa.me/5511939211652?text=Ol%C3%A1!%20Tenho%20uma%20sugest%C3%A3o%20para%20o%20Tech%20Finder." target="_blank" rel="noopener noreferrer"><span class="tf-sugestoes__btn-dot" aria-hidden="true"></span> Chamar no WhatsApp</a>
    </div>
  </div>
```
  Use o do `index.html` como fonte (copie as linhas 499–513; **idênticas, byte a byte**, inclusive `xmlns="http://www.w3.org/2000/svg"` e o `×`).
- O CSS global `assets/css/site.css` já tem `body .tf-sugestoes { --sg-ink: … }` (linhas 2145–2153) — o widget assume o tema escuro nas páginas que carregam `site.css` (todas as 4 carregam).
- `sitemap.xml` tem 31 URLs (todas públicas; `404.html` não está no sitemap) — **não mexer no sitemap**. O Painel é PHP (`painel/`), não tem HTML e **não** deve ser tocado.
- **Regra existente do CertificadoEmLote que conflita** (em `scripts/test_certificados.py`, `static_checks()`):
  - linha 160: `check("metricas.js" not in html and "sugestoes.js" not in html and "email.js" not in html, "página sem metricas.js/sugestoes.js/email.js")` — proibia `sugestoes.js` no `/certificados/`; **o pedido de agora manda ter o fale conosco**;
  - linha 158: `"http://" not in combined` — o bloco do widget tem `xmlns="http://www.w3.org/2000/svg"`;
  - linha 159: `"mailto:" not in combined` — o bloco tem o `mailto:`;
  - linha 173: allowlist de hosts de `href` (`www.linkedin.com, github.com, ko-fi.com, techfinder.dev.br`) — o bloco tem `wa.me`;
  - `docs/GESTOR.md` (linha 246) diz que a página "não carrega `metricas.js` nem recurso externo" — **continua valendo** (não carregamos metricas.js; e-mail/WhatsApp do widget são links, não recursos; nada de rede no carregamento).
  ⇒ Ajuste os checks do teste como abaixo (o resto do teste fica intocado). **`metricas.js` e `email.js` continuam proibidos no `/certificados/`.**
- O teste do CertificadoEmLote (`python scripts/test_certificados.py`, Playwright channel msedge) tem 1.706 PASS / 0 FAIL hoje e inclui checagens de layout 1440×900 e 390×844, "zero requisição depois do load", "zero erro de console/CSP". O servidor dele manda CSP `script-src 'self' …; style-src 'self'` — `sugestoes.js`/`sugestoes.css` são same-origin (ok); o JS usa `style.setProperty` (CSSOM, permitido).
- Scripts do repo: `scripts/deploy.py` (FTP; `--upload --somente <prefixo>` envia só arquivos do prefixo; `--noindex` **não usar**).

## Escopo único (repo do site)

### A. As 4 páginas HTML (`certificados/index.html`, `privacidade/index.html`, `en/privacy/index.html`, `es/privacidad/index.html`)

1) No `<head>`, acrescentar (nesta ordem, com `defer`):
```html
  <link rel="stylesheet" href="/assets/css/sugestoes.css">
  <script src="/assets/js/sugestoes.js" defer></script>
```
   - Em `certificados/index.html`: logo **após** a linha do `site.js` (`<script src="/assets/js/site.js" defer></script>`) e antes de `vendor/pdf.min.js`.
   - Nas 3 privacidades: logo **após** `<script src="/assets/js/email.js" defer></script>` e antes de `metricas.js` (mesma ordem das demais páginas do site).
2) No fim do body: inserir o bloco canônico (cópia exata de `index.html` linhas 499–513, com a mesma indentação de 2/4 espaços) **depois de `</footer>` e antes de `</body>`** (nas 4 páginas o `</footer></body>` está nas últimas linhas).
3) Nada mais nessas páginas (não mudar textos, ids, metadados, head, scripts existentes, sitemap).
4) Não tocar em `painel/` (privado — não precisa), nem em nenhuma outra página.

### B. `scripts/test_certificados.py` — ajustar `static_checks()` (só os 4 pontos do conflito)

- linha 158:
```python
    sem_ns_svg = combined.replace('xmlns="http://www.w3.org/2000/svg"', "")
    check("http://" not in sem_ns_svg, "sem http:// nos arquivos da página (exceto o namespace SVG do ícone)")
```
- linha 159:
```python
    MAILTO_FALE = "mailto:faleconosco@techfinder.dev.br?subject=Sugest%C3%A3o%20para%20o%20Tech%20Finder"
    check("mailto:" not in (html.replace(MAILTO_FALE, "") + "\n" + css + "\n" + js),
          "sem mailto: fora do fale conosco")
```
- linhas 160–161:
```python
    check("metricas.js" not in html and "email.js" not in html,
          "página sem metricas.js/email.js")
    check("sugestoes.css" in html and "sugestoes.js" in html
          and 'id="tf-sugestoes"' in html and 'id="tf-sugestoes-panel"' in html
          and 'data-sugestoes-close' in html,
          "página tem o fale conosco (sugestões) no lado direito, como as demais")
```
- linha 173: allowlist passa a incluir `"wa.me"`:
```python
                elif parsed.hostname in {"www.linkedin.com", "github.com", "ko-fi.com", "techfinder.dev.br", "wa.me"}:
```
- **Não** alterar nenhuma outra checagem (segue proibindo `<style`, `style=` inline, `fetch(`, `eval(`, `new Function`, `metricas.js`, `email.js`, `hreflang`, CDN etc.).

### C. Novo `scripts/test_fale_conosco.py` — guarda de regressão "todas as páginas públicas têm o widget"

Python 3 simples (só stdlib), sem servidor:
- `ROOT = Path(__file__).resolve().parent.parent`; ler `sitemap.xml` (regex `<loc>https://techfinder\.dev\.br([^<]*)</loc>`) e montar o arquivo local de cada URL (`/` → `index.html`, `/x/` → `x/index.html`, `/x/y.html` → `x/y.html`); somar `404.html`.
- Para cada página: `PASS`/`FAIL` por checagem: `'id="tf-sugestoes"'`, `'id="tf-sugestoes-tab"'`, `'id="tf-sugestoes-panel"'`, `'data-sugestoes-close'` presentes; `href="/assets/css/sugestoes.css"` e `src="/assets/js/sugestoes.js"` presentes; **bloco `tf-sugestoes` normalizado (colapsar espaços) igual ao do `index.html`**.
- Checar que os arquivos de `painel/` não contêm `tf-sugestoes` (o Painel privado não carrega o widget).
- Imprimir `PASS  <label>` por checagem e, no fim, `Checagens: N PASS / 0 FAIL (total N)` + `RESULTADO: PASS` (exit 0) ou `RESULTADO: FAIL` (exit 1).

### D. Rodar os testes

1. `python scripts/test_certificados.py` → terminar com `RESULTADO: PASS`, 0 FAIL (checagens novas PASS; colar as linhas finais).
2. `python scripts/test_fale_conosco.py` → `RESULTADO: PASS` (colar resumo: nº de páginas e PASS).

### E. Commit → publicar → conferir no ar (AGENTS.md do site: pronto = publicado)

1. Commit só do escopo:
   `bash C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh OPENCODE-WORKSPACE -m "feat(site): fale conosco no lado direito em todas as paginas publicas" -m "Ordem: IF-20261226-012" -- certificados/index.html privacidade/index.html en/privacy/index.html es/privacidad/index.html scripts/test_certificados.py scripts/test_fale_conosco.py`
2. Publicar: `python scripts/deploy.py --upload --somente certificados --somente privacidade --somente en/privacy --somente es/privacidad` — se o filtro não casar os 4 HTML, use `python scripts/deploy.py --upload --remote-dir /` (deploy completo, como manda o AGENTS.md) e diga qual usou. Colar a saída (sem credenciais).
3. Conferir no ar (colar saídas reais):
   - `curl -s -o /dev/null -w "%{http_code}\n"` para `https://techfinder.dev.br/certificados/`, `/privacidade/`, `/en/privacy/`, `/es/privacidad/` → 200 nas 4; `grep -c "tf-sugestoes-tab"` no HTML das 4 → ≥1; `grep -c "sugestoes.js"` ≥1.
   - `curl -s -o /dev/null -w "%{http_code}\n" https://techfinder.dev.br/` → 200; página principal e `/projetos/` continuam com o widget (não regrediram).
   - `curl -s -o /dev/null -w "%{http_code}\n" https://techfinder.dev.br/painel/` → 401 (intocado, privado).
   - Playwright (python 3.11, channel `msedge`, headless) para cada uma das 4 URLs: `#tf-sugestoes-tab` visível e com `boundingBox().x > innerWidth/2` (lado direito), `y` dentro da viewport; clicar → `#tf-sugestoes-panel` visível (`not hidden`) com link `mailto:` e link `wa.me` presentes; `Escape` → painel hidden; `window.innerWidth=390` → `document.documentElement.scrollWidth <= innerWidth`; 0 erro de console/página. Colar os números das 4.

## Proibido

Tocar em `painel/` (privado), `sitemap.xml`, `index.html` da raiz, `assets/`, qualquer outra página, `docs/`; `--noindex`; `--remote-dir /beta`; `git push` (bloqueado — o gestor registra falha_push; não forçar); `git add -A`/`.`/`commit -a`; amend/rebase/force; imprimir credenciais; inventar número/versão/prazo; CDN/rede em runtime; mudar textos/ids das páginas; carregar `metricas.js`/`email.js` no `/certificados/`; remover o widget de qualquer página que já tem; quebrar a faixa alfa/editor do CertificadoEmLote.

## Critério de aceite (verificável)

1. `git show --stat HEAD` → commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-012`, 6 arquivos (4 HTML + `scripts/test_certificados.py` + `scripts/test_fale_conosco.py`).
2. `python scripts/test_certificados.py` → `RESULTADO: PASS` (0 FAIL); `python scripts/test_fale_conosco.py` → `RESULTADO: PASS` (32 páginas públicas; 31 do sitemap + 404).
3. As 4 URLs no ar: 200; HTML com `tf-sugestoes-tab`/`sugestoes.js`; painel 401; principal 200.
4. Playwright nas 4 (item E3): aba à direita, painel abre com `mailto:` + `wa.me`, Escape fecha, 390 sem overflow, 0 erros — números colados.
5. `git status --short` limpo; saída do deploy colada.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou; sem inventar número. Se precisar de decisão do gestor, linha final começando por `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-012
