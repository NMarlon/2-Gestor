# IF-20261228-005 — Página do Hues and Cues (Android) no site Tech Finder: apresentação do jogo + download do APK

**order_id:** IF-20261228-005 · **Projeto:** IF · **Repos do despacho:** `2-Gestor` (d55acfd), `2.1` (2362f06), `2.3` (b3b2652), **`Site TechFinder Servicos` (9e1667a, despacho complementar seq 815)**. **Executor:** OpenCode (`OPENCODE-WORKSPACE`), trailer `Ordem: IF-20261228-005`, sem push (o gestor registra falha_push).

## PALAVRAS DO NMARLON (literal, 2026-12-28 09:26)
"A boa ideia adiciona lá no no Industries Flow com o próximo da lista pra colocar criar uma página pro Who's and who's pra que ele possam eles possam baixar esse aplicativo, esse jogo e ver" (Who's and who's = Hues and Cues, transcrição por voz).
**Pedido (fila pos 30):** "Criar pagina pro Hues and Cues Android no site Tech Finder, pra baixar o aplicativo/jogo e ver o que e. Pagina publica, download do APK/app, apresentacao do jogo. Commit+push sempre, sem janela visivel."

## Fatos já verificados (não re-investigue)

- **Site:** `C:\MarlonScripts\Site TechFinder Servicos` — site estático, regras em `AGENTS.md` (ler antes: "pronto" = no ar com curl; nunca inventar número/data; sem build). Páginas de projeto existem em 3 idiomas: `projetos/<slug>.html`, `en/projetos/<slug>.html`, `es/projetos/<slug>.html`. **`projetos/terabox-backuper.html` é o modelo mais simples** (head/header/footer/sugestoes iguais; bloco `case__viz`, `case__sections`, `case__aside`, `case__download`, `case__fim`, `case-nav`); `projetos/filefuse.html` mostra o padrão de botão de download (`case__download` + `case__note`).
- **APK já está no repo do site:** `downloads/HuesAndCues-0.1.0-debug.apk` (59.935.628 bytes, sha256 `3c75f290b5da0b37f61aaa7d61552214a480e7f407c8ecb5e5fcc32666763240`) — compilado pelo gestor nesta ordem do repo privado `NMarlon/Hues-And-Cues` (main `06c10cb`, versionName 0.1.0, versionCode 1, applicationId `com.huesandcues.app`, minSdk 26, targetSdk 34). **Não alterar o arquivo.** O commit do site precisa incluir `downloads/` (usa `git add` explícito).
- **`scripts/deploy.py`**: `PUBLISHABLE_DIRS` (linha ~60) não lista `downloads` → **acrescentar `"downloads"`** (senão o deploy aborta por "pasta fora de PUBLISHABLE_DIRS"). `--somente` aceita repetido (`action="append"`). Scripts não sobem ao servidor (pasta `scripts` é excluída).
- **Capas/svg:** `assets/img/projetos/` tem `capa-*.svg` (gerados por `scripts/gen-capas.py`) e fotos/ilustrações `.webp`. **Não existe imagem do Hues.**
- **`scripts/gen-sitemap.py`** gera `sitemap.xml` pelas `canonical` das páginas.
- Regra de ouro do site: nada inventado; lacuna vira `<!-- PENDENTE -->` e é relatada.

## Escopo (só isto)

1. **`downloads/`**: `scripts/deploy.py` → `PUBLISHABLE_DIRS` += `"downloads"`.
2. **Imagem de capa `assets/img/projetos/hues-and-cues.svg`** (1200×750, SVG): ilustração do tabuleiro — grade **12 × 40** de quadradinhos coloridos (use um script Python descartável para gerar; cores por HSL ao longo do gradiente do tabuleiro, estilo escuro do site `#0b1220`/`#38bdf8`), com o texto "Hues and Cues" e "Cores com Dicas". Não usar marca de terceiros.
3. **Página nova em 3 idiomas**:
   - `projetos/hues-and-cues.html` (pt-BR), `en/projetos/hues-and-cues.html`, `es/projetos/hues-and-cues.html`
   - Copiar a casca (head, header, nav idioma, footer, tf-sugestoes, scripts) do irmão `terabox-backuper.html` do mesmo idioma e ajustar: title, meta description, canonical/hreflang (slug `hues-and-cues.html`), `<p class="eyebrow">` (sem número P — use `<b>Case</b> · Jogo`), `<h1>Hues and Cues — Cores com Dicas</h1>`.
   - Conteúdo (fatos somente — do `planning/Regras da Gameplay (IMPORTANTE).md` e `docs/` do repo do jogo; **não inventar** número de jogadores, duração, preço, loja, data):
     - **Resumo**: "Jogo de tabuleiro de cores em versão Android: uma pessoa dá a dica e as outras tentam achar a cor no tabuleiro."
     - **O jogo**: tabuleiro com 480 cores numa grade de 12 linhas (A a L) × 40 colunas (1 a 40). Em cada rodada uma pessoa escolhe uma das cores da carta e dá uma dica de **1 palavra**; os demais marcam um quadradinho; depois uma **segunda dica, de até 2 palavras**, e um segundo palpite; quem chega mais perto da cor certa pontua mais.
     - **O que tem dentro**: partida local no mesmo aparelho; modo online entre celulares via WebRTC (DataChannel) sem servidor, com a sala combinada por QR Code; bots.
     - **Ficha (meta)**: Projeto "Hues and Cues"; Stack `Kotlin · Jetpack Compose · Android`; Status `Em desenvolvimento · 0.1.0`.
     - **Download (bloco `case__download` no aside e no `case__fim`, como no filefuse.html)**:
       `<a class="btn btn--solid" href="/downloads/HuesAndCues-0.1.0-debug.apk" data-track="case-hues-and-cues-apk">Baixar o APK (Android)</a>` (EN: "Download the APK (Android)"; ES: "Descargar el APK (Android)").
       Nota (`case__note`): "Versão de teste (0.1.0, debug). Android 8.0 ou superior. Instalação fora da Play Store: permita 'instalar apps desconhecidos'." (traduzir EN/ES).
     - Não citar "oficial", "licenciado" nem empresas de terceiros.
   - `case-nav`: Anterior → `terabox-backuper.html` (Terabox Auto-Backuper), Próximo → `filefuse.html` (FileFuse); rótulos "Anterior"/"Próximo" sem número P.
4. **Cards nos índices** de `projetos/index.html`, `en/projetos/index.html`, `es/projetos/index.html`: novo `<article class="pcard reveal" data-cat="produto">` com `<a class="pcard__link" href="hues-and-cues.html" data-track="arquivo-hues-and-cues">`, imagem `../assets/img/projetos/hues-and-cues.svg` (alt "Ilustração do tabuleiro de cores do Hues and Cues: grade de 12 por 40" / traduzir), meta `Produto · Kotlin · Jetpack Compose · Android`, `<h3>Hues and Cues — Cores com Dicas</h3>`, resumo curto, `<span class="link-arrow">Ver case</span>`. **Posição: primeiro card da lista** (antes do FileFuse). **Atualizar os contadores dos chips de filtro** em cada idioma conforme a contagem real (hoje: Todos 18, Produtos 13, Ferramentas 3, Conteúdo 2 → +1 em Todos e Produtos).
5. **Sitemap**: rodar `python scripts/gen-sitemap.py` depois das páginas; conferir que `sitemap.xml` ganhou as 3 URLs novas (e só isso mudou nele).
6. **Commit (um só, no repo do site)**:
   `cd "C:/MarlonScripts/Site TechFinder Servicos" && bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "feat(site): pagina do Hues and Cues Android com download do APK (pt/en/es)" -m "Ordem: IF-20261228-005" -- scripts/deploy.py sitemap.xml projetos/hues-and-cues.html en/projetos/hues-and-cues.html es/projetos/hues-and-cues.html projetos/index.html en/projetos/index.html es/projetos/index.html assets/img/projetos/hues-and-cues.svg downloads/HuesAndCues-0.1.0-debug.apk`
7. **Publicar e conferir no ar** (AGENTS.md):
   - `python scripts/deploy.py --upload --somente downloads --somente projetos --somente en --somente es --somente assets --somente sitemap.xml` (o APK é grande: ~60 MB; se `--somente` falhar, rodar `python scripts/deploy.py --upload --remote-dir /` e dizer). Colar as últimas linhas do deploy.
   - Conferir com `curl` (colar saídas reais): `https://techfinder.dev.br/projetos/hues-and-cues.html` 200 e grep "Baixar o APK"; `.../en/projetos/hues-and-cues.html` e `.../es/projetos/hues-and-cues.html` 200; `curl -sI https://techfinder.dev.br/downloads/HuesAndCues-0.1.0-debug.apk` 200 com Content-Length 59935628; `https://techfinder.dev.br/projetos/` contém `hues-and-cues.html`; `https://techfinder.dev.br/` 200.

## Proibido

- Inventar número, jogador, data, versão, loja, prêmio, parceria; citar terceiros/marca; criar diretório público novo além de `downloads`; mexer no APK; mexer em `painel/`, `certificados/`, `api/`, `en/index.html`/`es/index.html` fora dos cards; `--noindex`; `--remote-dir /beta`; `git push`; `git add -A`/`.`/`--amend`; janela/console visível; imprimir segredo; rodar `test_certificados.py` (não é desta ordem).

## Critério de aceite (verificável)

1. `git show --stat HEAD` = commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261228-005`; lista: `scripts/deploy.py`, `sitemap.xml`, 3 páginas, 3 índices, `assets/img/projetos/hues-and-cues.svg`, `downloads/HuesAndCues-0.1.0-debug.apk`. `git status --short` limpo.
2. `sitemap.xml` com 3 URLs novas; contadores dos chips coerentes (Todos +1, Produtos +1) nos 3 índices.
3. Deploy colado (`Upload concluido: N arquivos, ... bytes.`) e as 7 conferências curl coladas (status 200 + trechos).
4. **Ensaio no ar**: baixar o APK pelo ar em tmp e conferir tamanho 59935628 + sha256 `3c75f290...` (ex.: `curl -s -o /tmp/x.apk https://...apk && sha256sum`).

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (deploy, curls, sha), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`. Sem pergunta aberta; se faltar decisão, UMA linha `Decidir GESTOR-IF: ...`.

Ordem: IF-20261228-005
