# IF-20261228-006 — relato: thumbnail og:image do Tech Finder trocada pelo cartão tech (sai o rosto do Marlon); bloco OG nos cases pt

## RESULTADO
CONCLUIDO — a thumbnail que aparece ao colar link do site (og:image) deixou de ser o retrato (`marlon-retrato.jpg`) e passou a ser o cartão **`assets/img/og-techfinder.png`** (1200×630, 166.108 B; fundo escuro `#132340→#0b1220` com grade/brilho ciano, lockup branco "Tech Finder" à esquerda, "Software, sites e automação sob medida." à direita, `techfinder.dev.br` no pé — feito pelo gestor em PIL sobre os ativos da marca). Trocado nos **24 HTML** que usavam o retrato (`og:image` + `og:image:width 1200` + `og:image:height 630`) e **completado o bloco OG nas 7 páginas de case pt** (que não tinham nenhum: `og:type/locale/title/description/site_name/url/image/width/height`, com o title/description já existentes de cada página). Ficaram intactos: `Pathway/` (imagem própria), o retrato do "Sobre" (`marlon-retrato.webp`) e o `"image"` do JSON-LD Person (`marlon-retrato.jpg`). Favicons/`icon-512`/`apple-touch-icon` já eram a marca TF (não o rosto) — nada a trocar.

## status
CONCLUIDO. Publicado: `Upload concluido: 102 arquivos. 2.234.694 bytes.`; no ar conferido por curl; push feito (`b457c2e..9c47ecb`, 0/0).

## arquivos_alterados
- `Site TechFinder Servicos` `9c47ecb` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261228-006`): `assets/img/og-techfinder.png` (novo), `index.html`, `privacidade/index.html`, `projetos/index.html`, `FileFuse/index.html`, 7 `projetos/*.html`, `en/index.html`, `en/privacy/index.html`, `en/projetos/*.html` (8), `es/index.html`, `es/privacidad/index.html`, `es/projetos/*.html` (8) — 32 files changed, 135 insertions(+), 72 deletions(-).
- `2-Gestor`: brief `7fc07e2` (seq 824), este relato.

## comandos_executados
- Gestor: geração do `og-techfinder.png` (PIL, 1200×630) + inspeção visual (`vision_analyze`), `despachante.py despachar --repo Site` (seq 823), `brief` (seq 824), `oc-brief.ps1 -Dir Site`, verificação independente (grep no repo, curls no ar, HEAD do PNG), push do site e da 2-Gestor.
- OpenCode (1 rodada, free, exit 0, `logs/oc-icone-site-tech-finder.log`): 24 trocas + 7 blocos OG, commit `9c47ecb`, `deploy.py --upload --somente ...` (102 arquivos), curls.

## evidencia
- `git show --stat 9c47ecb`: `32 files changed, 135 insertions(+), 72 deletions(-)`; `git status --short` limpo; `grep -rl 'og:image" content=".*marlon-retrato' --include=*.html .` (sem deploy-tmp) = **0**.
- Deploy: `Upload concluido: 102 arquivos. 2.234.694 bytes.` (inclui `assets/img/og-techfinder.png (166.108 bytes)` e as páginas en/es/pt).
- No ar (meu curl): `https://techfinder.dev.br/` → `og:image` = `https://techfinder.dev.br/assets/img/og-techfinder.png`, width 1200, height 630; `/projetos/terabox-backuper.html` → 3 tags og:image com a nova; `/projetos/` e `/privacidade/` idem; `/en/projetos/filefuse.html` e `/es/projetos/hues-and-cues.html` idem; `/Pathway/` continua `app-interface.webp`; `HEAD /assets/img/og-techfinder.png` → **200**, `Content-Type: image/png`, `Content-Length: 166108`.
- `git rev-list --left-right --count origin/main...HEAD` = `0 0` (site); 2-Gestor push até `7fc07e2` e este relato em seguida.

## nao_testado
- Preview real em WhatsApp/Discord/LinkedIn/Facebook (não há como postar daqui; conferido HTML + imagem 200/sha-tamanho). Crawlers podem manter cache do card antigo por um tempo em links já compartilhados.
- `og:image:alt` não existe em nenhuma página (não foi inventado).

## riscos
- Cache de preview antigo em chats/redes para links já circulados; para forçar, re-scrape (Facebook Sharing Debugger etc.) é ação do NMarlon.
- O JSON-LD `Person.image` segue marlon-retrato.jpg de propósito (é o dado do Marlon, não a thumbnail). Se o NMarlon quiser, é outra decisão.

## proximo_passo
- NMarlon: colar o link `https://techfinder.dev.br/` (ou uma página) em algum lugar e ver a nova thumbnail (se vier a antiga, é cache).
- Fila: sem próxima aprovada (`proxima=None`) até nova ordem/vigia.

## Delegacao
- OpenCode (1 rodada, free, exit 0): 24 trocas + 7 blocos OG, commit `9c47ecb`, deploy FTP.
- Gestor: criação da imagem OG (PIL) + revisão visual, despacho complementar, brief, verificação independente, push, relato/fechamento.

## Perguntas do OpenCode
nenhuma

## Onde está registrado
Site: `assets/img/og-techfinder.png`, `index.html` etc. (commit `9c47ecb`); `2-Gestor`: `briefs/2026-12-28-icone-site-tech-finder.md`, `logs/oc-icone-site-tech-finder.log`, este relato; `2.3 - Fiscal`: ledger (despacho complementar, brief, este relato).

Ordem: IF-20261228-006
