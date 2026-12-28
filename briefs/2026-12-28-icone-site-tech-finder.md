# IF-20261228-006 — Thumbnail do Tech Finder (og:image): sai o rosto do Marlon, entra imagem tech (vibe Tech Finder), pt/en/es

**order_id:** IF-20261228-006 · **Projeto:** IF · **Repos do despacho:** `2-Gestor` (1ec7681), `2.1` (2362f06), `2.3` (7fb5ec0) — **mais `Site TechFinder Servicos` (despacho complementar será registrado pelo gestor antes de qualquer commit; base `b457c2e`)**. **Executor:** OpenCode (`OPENCODE-WORKSPACE`), trailer `Ordem: IF-20261228-006`, sem push (gestor registra falha_push).

## PALAVRAS DO NMARLON (literal, 2026-12-28 09:35)
"Uma coisa que eu reparei também que você pode adicionar aí no fluxo do indústria flow é algo bem simples pra arrumar é que quando o meu site aparece, aparece com o meu rosto quando o o icon. Eu gostaria que aparecesse alguma imagem tecnológica sabe, com a vibe do Tech Finder. Acho que aí o Hermes vai saber que do que que eu estou querendo dizer. ao invés da minha foto tipo a a imagem que aparece pro File é bem melhor do que a do Tech Finder."
Esclarecimento 2026-12-28 09:35: "Sabe quando eu coloco o link em algum lugar e ele aparece uma thumbnail então é disso que eu estou falando só pra ter certeza que estamos na mesma página. E eu falei fale ali mas é o STT que não trasncreveu, é file fuse."

## Contexto verificado (não re-investigue)

- **Hoje** todas as páginas com `og:image` usam `https://techfinder.dev.br/assets/img/marlon-retrato.jpg` (760×760, o rosto dele). `Pathway/index.html` usa a própria imagem (`/Pathway/assets/img/app-interface.webp`, 1200×817) — **não tocar**.
- **Imagem nova já criada pelo gestor:** `assets/img/og-techfinder.png` — 1200×630, 166.108 bytes (fundo escuro `#132340→#0b1220` com grade e brilho ciânicos, lockup branco "Tech Finder" à esquerda, "Software, sites e automação sob medida." à direita e `techfinder.dev.br`). **Não redesenhar nem alterar.**
- **Arquivos com `og:image` = marlon-retrato.jpg (24, trocar nesses):** `en/index.html`, `en/privacy/index.html`, `en/projetos/{face-the-fake,filefuse,hues-and-cues,index,jessica-haguiwara,pdf-tts,reconhecedor-de-rostos,terabox-backuper}.html`, `es/index.html`, `es/privacidad/index.html`, `es/projetos/{mesmos 8}.html`, `FileFuse/index.html`, `index.html`, `privacidade/index.html`, `projetos/index.html`.
- **As 7 páginas de case em pt NÃO têm bloco OG nenhum** (só `og:logo`): `projetos/{face-the-fake,filefuse,hues-and-cues,jessica-haguiwara,pdf-tts,reconhecedor-de-rostos,terabox-backuper}.html`. O equivalente `en/projetos/<mesmo>.html` mostra o bloco modelo (og:type, og:locale, og:title, og:description, og:site_name, og:url, og:image, og:image:width, og:image:height).
- **NÃO mexer:** retrato `<img src="...marlon-retrato.webp"...>` do "Sobre" no index (pt/en/es) e o `"image": "...marlon-retrato.jpg"` do JSON-LD da Person (`index.html`, `en/index.html`, `es/index.html`) — são do conteúdo/Person, não thumbnail.
- `scripts/deploy.py --somente PREFIXO` aceita arquivo ou pasta (prefixo repetível; casa path exato ou pasta). `assets/img/og-techfinder.png` está novo/untracked no working tree — o commit precisa incluí-lo.

## Escopo (só isto)

1. **Trocar nos 24 arquivos:** `og:image` → `https://techfinder.dev.br/assets/img/og-techfinder.png`; `og:image:width` 760 → **1200**; `og:image:height` 760 → **630**. Nada mais em cada arquivo.
2. **Completar o bloco OG nas 7 páginas de case pt** (para o link colado mostrar título/descrição/imagem): inserir, logo depois de `<meta name="theme-color" content="#0b1120">`, o bloco padrão do `en` equivalente adaptado a pt-BR:
   ```
   <meta property="og:type" content="website">
   <meta property="og:locale" content="pt_BR">
   <meta property="og:title" content="<o <title> da própria página, sem ' — Tech Finder'>">
   <meta property="og:description" content="<a meta description da própria página>">
   <meta property="og:site_name" content="Tech Finder">
   <meta property="og:url" content="<a canonical da própria página>">
   <meta property="og:image" content="https://techfinder.dev.br/assets/img/og-techfinder.png">
   <meta property="og:image:width" content="1200">
   <meta property="og:image:height" content="630">
   ```
   (usar exatamente o `<title>`/description que já estão no arquivo; nada inventado; deixar o `og:logo` existente onde está.)
3. **Commit (um só, no site):**
   `cd "C:/MarlonScripts/Site TechFinder Servicos" && bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "feat(site): thumbnail og:image com a imagem tech do Tech Finder (sai o rosto) + bloco OG nos cases pt" -m "Ordem: IF-20261228-006" -- assets/img/og-techfinder.png index.html privacidade/index.html projetos/index.html FileFuse/index.html projetos/face-the-fake.html projetos/filefuse.html projetos/hues-and-cues.html projetos/jessica-haguiwara.html projetos/pdf-tts.html projetos/reconhecedor-de-rostos.html projetos/terabox-backuper.html en/index.html en/privacy/index.html en/projetos/index.html en/projetos/face-the-fake.html en/projetos/filefuse.html en/projetos/hues-and-cues.html en/projetos/jessica-haguiwara.html en/projetos/pdf-tts.html en/projetos/reconhecedor-de-rostos.html en/projetos/terabox-backuper.html es/index.html es/privacidad/index.html es/projetos/index.html es/projetos/face-the-fake.html es/projetos/filefuse.html es/projetos/hues-and-cues.html es/projetos/jessica-haguiwara.html es/projetos/pdf-tts.html es/projetos/reconhecedor-de-rostos.html es/projetos/terabox-backuper.html`
   (`git status --short` deve sobrar limpo — não deixar nada fora do commit.)
4. **Publicar:** `python scripts/deploy.py --upload --somente index.html --somente privacidade --somente projetos --somente en --somente es --somente FileFuse --somente assets` (se `--somente` falhar, `python scripts/deploy.py --upload --remote-dir /` e dizer). Colar saída.
5. **Conferir no ar (colar saídas reais):**
   - `curl -s https://techfinder.dev.br/ | grep 'og:image'` → nova URL, width 1200, height 630;
   - `curl -s https://techfinder.dev.br/projetos/filefuse.html | grep -c 'og:image'` = 3 e `grep 'og:image"'` = og-techfinder.png; idem `hues-and-cues.html`, `terabox-backuper.html`;
   - `curl -s https://techfinder.dev.br/en/projetos/filefuse.html | grep '<meta property="og:image"'` → og-techfinder.png;
   - `curl -sI https://techfinder.dev.br/assets/img/og-techfinder.png` → 200, `Content-Length: 166108`;
   - `curl -s https://techfinder.dev.br/Pathway/ | grep 'og:image'` → continua `app-interface.webp`;
   - no repo: `grep -rl 'og:image" content=".*marlon-retrato' --include=*.html . | grep -v deploy-tmp` → vazio.
6. **Nada mais**: sem tocar em CSS/JS/JSON-LD/`sitemap.xml`/`gen-sitemap.py`/outras imagens/`scripts/deploy.py`.

## Proibido

- Redesenhar/alterar `og-techfinder.png`; mexer em `marlon-retrato.*`; tocar `Pathway/`, `certificados/`, `painel/`, `api/`; `--noindex`/`/beta`; `git push`; `git add -A`/`.`/`--amend`; janela/console visível; segredo em texto; inventar texto/URL.

## Critério de aceite

1. `git show --stat HEAD` = `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261228-006`: `assets/img/og-techfinder.png` (novo) + 31 html alterados (24 troca + 7 bloco OG); `git status --short` limpo.
2. Deploy colado; curls acima colados (todos 200/esperados).
3. Nenhum `og:image` restante com `marlon-retrato` no repo nem no ar (home/`projetos/`/case).

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`. Sem pergunta aberta; se faltar decisão, UMA linha `Decidir GESTOR-IF: ...`.

Ordem: IF-20261228-006
