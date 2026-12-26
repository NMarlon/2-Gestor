# IF-20261226-010 — CertificadoEmLote: faixa grande de versão alfa no topo da página pública (brief)

**order_id:** IF-20261226-010 · **Projeto:** IF (item do P-04 · CertificadoEmLote, repo `Site TechFinder Servicos`)
**Origem:** DEV via MegaMan 2026-12-23 23:51 (fila aprovada pos. 35.5; `certificado-faixa-alfa`) — palavras literais não registradas na fila-estado (não inventar literal).
**Repos do despacho:** `2-Gestor` (base e813847), `2.1 - Industries Flow` (base be0d283), `2.3 - Fiscal` (base 1d42640) + **despacho complementar (seq 674)**: `C:\MarlonScripts\Site TechFinder Servicos` (base 7b5bd93). **A entrega é só no `Site TechFinder Servicos`.**
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; commit com trailer `Ordem: IF-20261226-010`; sem push (gestor registra falha_push).

## PALAVRAS DO NMARLON
Não registradas na fila-estado — não inventar citação. Aprovação: NMarlon 2026-12-23 23:51.

## Descrição da ordem (literal do ledger)

"CertificadoEmLote (pagina publica techfinder.dev.br/certificados) ganha faixa grande no topo, laranja/vermelha, avisando versao alfa em construcao/desenvolvimento, projeto ainda nao pronto. So a pagina do CertificadoEmLote; nao tocar no site principal Tech Finder nem no Painel sem ordem. Aceitacao: faixa visivel no topo da pagina publica, conferida na pagina real (nao so no codigo); plano escrito antes de executar; gestor delega ao OpenCode tudo que for delegavel; commit sempre + push sempre (push bloqueado: relatar, nunca forcar outro caminho); relato curto com evidencia e certificacao de delegacao (quem executou o que)."

*Nota de dono (decisão do MegaMan):* dono é o gestor `techfinder-p04` (CertificadoEmLote, repo `Site TechFinder Servicos`); esta execução foi despachada pelo fluxo IF ao GESTOR-IF (seq 673) com despacho complementar para o repo do site (seq 674).

## Contexto já verificado (não re-investigue)

- Repo `C:\MarlonScripts\Site TechFinder Servicos`: branch `main`, limpo, HEAD **`7b5bd93b2e36243dd68513c28b86df966196ac5a`** ("sync: grava estado local consolidado…"). `origin` `github.com/NMarlon/Site-TechFinder-Servicos`; remoto pode estar atrás (push bloqueado) — o deploy é por FTP e publica o seu working tree local.
- Site estático sem build: `certificados/index.html` (11.801 B), `certificados/certificados.css` (9.107 B), `certificados/certificados.js` (31.263 B). Página no ar: `https://techfinder.dev.br/certificados/`.
- **`AGENTS.md` do repo (regras permanentes — leia):** "a tarefa não termina no commit: termina quando o site publicado mostra o resultado" → editar → `git commit` → **publicar** (`python scripts/deploy.py --upload ...`) → **verificar no ar** (curl + texto novo no HTML real) → para mudança visual medir por CDP (`getBoundingClientRect`, `document.documentElement.scrollWidth`). Nunca inventar versão/prazo; PT-BR; não recriar/recolorir a marca.
- `certificados/index.html`: `<main id="conteudo">` é a linha 56 e logo em seguida (linha 57) começa `<section class="section cert-shell" aria-labelledby="titulo-certificados">`; o `<h1 id="titulo-certificados">` está por volta da linha 62. O site-header é `position: fixed` com `height: var(--header-h)` e o `body` tem `padding-top: var(--header-h)` (assets/css/site.css, linhas 79–81) — então o primeiro filho de `<main>` aparece imediatamente abaixo do header fixo, no topo visível da página.
- `certificados/certificados.css`: CSS próprio da página (começa com comentário; usa tokens de `assets/css/site.css`: `--ink`, `--soft`, `--muted`, `--accent`, `--accent-2`, `--rule`, `--wrap`, `--mono`). Tema escuro (`--paper: #0b1120`).
- `scripts/test_certificados.py`: suíte com checagens estáticas (lê `certificados/index.html`, `certificados.css`, `certificados.js`; proíbe `<style>`, `style=` inline, `http://`, `fetch(`, etc.) + Playwright (Chromium) contra `http://127.0.0.1:<porta>/certificados/`; imprime `PASS` por checagem e `RESULTADO: PASS` no fim. Rode com o `python` do PATH (3.11, tem playwright). Leva alguns minutos.
- `scripts/deploy.py`: `--upload` publica por FTP (credenciais do `.env`, nunca imprimir); `--somente PREFIXO` (repetível) envia só arquivos iguais ao prefixo; versiona CSS/JS com `?v=<hash>` no staging; `--noindex` é só para `/beta` (**não usar**). Exclui `docs/`, `scripts/`, `logs/`, `.env` etc.
- Site principal (`https://techfinder.dev.br/`) e Painel (`/painel/...`) NÃO podem mudar.

## Escopo único (3 arquivos no repo do site + publicar)

### 1. `certificados/index.html` — faixa no topo da página

Inserir, logo **depois de `<main id="conteudo">`** e **antes** do `<section class="section cert-shell" ...>` (primeiro filho do `<main>`), exatamente este bloco (recuos a gosto; sem `style=` inline, sem `<style>`):

```html
    <aside class="cert-faixa-alfa" role="note" aria-label="Versão alfa em construção e desenvolvimento">
      <p class="cert-faixa-alfa__selo">VERSÃO ALFA — EM CONSTRUÇÃO E DESENVOLVIMENTO</p>
      <p class="cert-faixa-alfa__texto">Projeto ainda não pronto — recursos e comportamentos podem mudar ou apresentar falhas.</p>
    </aside>
```

Nada mais no HTML (sem links, sem imagens externas, sem `http://`, sem mexer no resto da página, sitemap ou metadados).

### 2. `certificados/certificados.css` — faixa grande laranja/vermelha

Regras novas (no fim do arquivo ou junto do topo, à escolha): `.cert-faixa-alfa` como faixa grande de topo — `max-width: var(--wrap)`, margem horizontal `auto` e superior pequena (`clamp(0.75rem, 2vw, 1.4rem)`), padding generoso com `clamp`, fundo em gradiente **laranja→vermelho** (ex.: `linear-gradient(100deg, #a1231a 0%, #c2410c 55%, #e2571e 100%)`), borda clara quente de 1–2 px, raio ~10 px, `text-align: center`, texto claro de alto contraste (ex.: `#fff6ec`), sombra suave avermelhada; `.cert-faixa-alfa__selo` em `var(--mono)`, maiúsculas, negrito, `letter-spacing` e `font-size: clamp(1rem, 2.2vw, 1.55rem)`; `.cert-faixa-alfa__texto` em `clamp(0.9rem, 1.5vw, 1.08rem)`, `line-height` ~1.45. Tem de ser **grande e visível** no topo em 1440×900 e em 390 px de largura, sem estourar a largura horizontal (`scrollWidth <= innerWidth`) e sem cobrir o header fixo.

### 3. `scripts/test_certificados.py` — checagens novas em `static_checks()`

Acrescentar (padrão `check(condição, label)` já usado):
- `"cert-faixa-alfa" in html` — HTML tem a faixa;
- `"VERSÃO ALFA" in html` e `"EM CONSTRUÇÃO E DESENVOLVIMENTO" in html` — aviso de versão alfa em construção/desenvolvimento;
- `"Projeto ainda não pronto" in html` — projeto ainda não pronto;
- `".cert-faixa-alfa" in css` — CSS estiliza a faixa;
- `html.index("cert-faixa-alfa") < html.index('id="titulo-certificados"')` — a faixa vem antes do título (topo).

### 4. Teste → commit → publicar → verificar no ar (nesta ordem, como manda o AGENTS.md do site)

1. `cd "C:/MarlonScripts/Site TechFinder Servicos" && python scripts/test_certificados.py` → `RESULTADO: PASS`, 0 FAIL (colar o final real).
2. Commit só dos 3 arquivos:
   `bash C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh OPENCODE-WORKSPACE -m "feat(certificados): faixa grande de versao alfa em construcao no topo" -m "Ordem: IF-20261226-010" -- certificados/index.html certificados/certificados.css scripts/test_certificados.py`
3. Publicar: `python scripts/deploy.py --upload --somente certificados` (sem `--noindex`; se a flag `--somente` recusar/der erro, use `python scripts/deploy.py --upload --remote-dir /` como manda o AGENTS.md e diga qual usou). Colar a saída real (sem credenciais — o script não imprime).
4. Verificar no ar (colar saídas reais):
   - `curl -s -o /dev/null -w "%{http_code}\n" https://techfinder.dev.br/certificados/` → 200
   - `curl -s https://techfinder.dev.br/certificados/ | grep -o "VERSÃO ALFA[^<]*" | head -2` → aparece
   - `curl -s https://techfinder.dev.br/certificados/certificados.css | grep -c "cert-faixa-alfa"` → ≥1
   - `curl -s -o /dev/null -w "%{http_code}\n" https://techfinder.dev.br/` → 200 e `curl -s https://techfinder.dev.br/ | grep -ci "VERSÃO ALFA"` → 0 (site principal intocado)
   - Medição CDP (Playwright do python 3.11): abrir `https://techfinder.dev.br/certificados/` em 1440×900 e medir `document.querySelector('.cert-faixa-alfa').getBoundingClientRect()` (x, y, width, height), `window.innerWidth`, `document.documentElement.scrollWidth`; repetir em viewport 390×844. Colar os números. Critério: caixa visível com y ≥ 0 e y < 400, height > 40, e `scrollWidth <= innerWidth` nas duas larguras.

## Proibido

Tocar `certificados/certificados.js`, o restante de `index.html`, `painel/`, o site principal (`index.html` raiz e demais páginas), `sitemap.xml`, `assets/`, `docs/`; `--noindex`; `--remote-dir /beta`; `git push` (bloqueado — o gestor registra falha_push; não forçar outro caminho); `git add -A`/`.`/`commit -a`; amend/rebase/force; imprimir credenciais; inventar versão, número ou prazo; mexer em 2-Gestor/2.1/2.3 (brief/relato são do gestor); `<style>` ou `style=` inline.

## Critério de aceite (verificável)

1. `git show --stat HEAD` no repo do site → commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-010`, exatamente `certificados/index.html`, `certificados/certificados.css`, `scripts/test_certificados.py`.
2. `python scripts/test_certificados.py` → `RESULTADO: PASS` (0 FAIL) e as checagens novas PASS.
3. Página real: HTTP 200; HTML contém `VERSÃO ALFA — EM CONSTRUÇÃO E DESENVOLVIMENTO` e `Projeto ainda não pronto`; CSS no ar tem `.cert-faixa-alfa`; site principal com 0 ocorrências de `VERSÃO ALFA`.
4. Medição CDP: caixa da faixa no topo (x/y/w/h) nas duas larguras + `scrollWidth <= innerWidth` (colar números).
5. `grep -c "cert-faixa-alfa" certificados/index.html certificados/certificados.css scripts/test_certificados.py` ≥ 1 em cada.
6. Colar saída do deploy e o `git show --stat`.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou; sem inventar número. Se precisar de decisão do gestor, linha final começando por `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-010
