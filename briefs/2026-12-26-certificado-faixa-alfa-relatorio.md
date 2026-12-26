# IF-20261226-010 — CertificadoEmLote: faixa de versão alfa no topo (relato)

## RESULTADO
CONCLUIDO. Faixa grande laranja/vermelha no topo da página pública `/certificados/` — "VERSÃO ALFA — EM CONSTRUÇÃO E DESENVOLVIMENTO" / "Projeto ainda não pronto — recursos e comportamentos podem mudar ou apresentar falhas." — publicada e conferida na página real.

- `certificados/index.html`: `<aside class="cert-faixa-alfa" role="note" …>` como primeiro filho de `<main id="conteudo">`, antes da seção `cert-shell` (topo da página); só nessa página.
- `certificados/certificados.css`: `.cert-faixa-alfa` (gradiente laranja→vermelho, borda quente, texto claro) + `__selo`/`__texto`.
- `scripts/test_certificados.py`: 6 checagens estáticas novas (faixa, textos, CSS, posição antes do h1).
- Testes: `Checagens: 1675 PASS / 0 FAIL` → `RESULTADO: PASS`.
- Publicado: `deploy.py --upload --somente certificados` → `Upload concluido: 3 arquivos. 53.496 bytes.`
- No ar: `/certificados/` 200 com os textos da faixa; CSS com `cert-faixa-alfa`; `/` 200 com 0 ocorrências de "VERSÃO ALFA"; `/painel/` 401 (intocado).
- CDP: 1440×900 → x=130, y=90.39, w=1180, h=118.78, scrollWidth=1440 (=innerWidth), header 0–68; 390×844 → x=12, y=72, w=366, h=145.8, scrollWidth=390 (=innerWidth), header 0–60.

## status
CONCLUIDO — aceite da ordem cumprido (faixa visível no topo na página real); push pendente (falha_push). Detalhe: a faixa fica logo abaixo do header fixo (primeiro filho do `<main>`), não acima dele.

## arquivos_alterados
- Site TechFinder Servicos, commit `0807c5d` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-010`): 3 arquivos, +46 — `certificados/index.html` (+5), `certificados/certificados.css` (+33), `scripts/test_certificados.py` (+8). Publicação FTP.
- 2-Gestor: brief `briefs/2026-12-26-certificado-faixa-alfa.md` (commit `7950f05`, GESTOR-IF) + este relato.
- Despacho complementar (seq 674) para o repo `Site TechFinder Servicos` antes do 1º commit.

## comandos_executados
- `despachante.py despachar --order IF-20261226-010 --repo "C:\MarlonScripts\Site TechFinder Servicos" --gestor GESTOR-IF --ator megaman` (seq 674); `brief` (evento) + commit do brief.
- `oc-brief.ps1 -Dir "C:/MarlonScripts/Site TechFinder Servicos" -Brief .../2026-12-26-certificado-faixa-alfa.md -LogPath .../oc-certificado-faixa-alfa.log` → exit 0, 1 tentativa, `opencode/deepseek-v4.1-flash-free`.
- Verificação do gestor: `git show --stat/diff`; `python scripts/test_certificados.py` (log: 1675 PASS / 0 FAIL); curl no ar; `deploy.py` saída no log.

## evidencia
- `git show --stat 0807c5d` → `certificados/certificados.css +33`, `certificados/index.html +5`, `scripts/test_certificados.py +8`, autor `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`, trailer `Ordem: IF-20261226-010`.
- Log do oc-brief: `Checagens: 1675 PASS / 0 FAIL (total 1675)` e `RESULTADO: PASS`; `Upload concluido: 3 arquivos. 53.496 bytes.`
- No ar (medido pelo gestor): `curl -s -o /dev/null -w "%{http_code}" https://techfinder.dev.br/certificados/` → 200; HTML contém `VERSÃO ALFA — EM CONSTRUÇÃO E DESENVOLVIMENTO` e `Projeto ainda não pronto — recursos e comportamentos podem mudar ou apresentar falhas.`; `certificados.css` → 3 ocorrências de `cert-faixa-alfa`; `https://techfinder.dev.br/` → 200 e `grep -ci "VERSÃO ALFA"` → 0; `/painel/` → 401.
- CDP (Playwright, msedge headless): `{'found': True, 'x': 130, 'y': 90.390625, 'width': 1180, 'height': 118.78125, 'innerWidth': 1440, 'scrollWidth': 1440, 'header': {'bottom': 68}}`; `{'x': 12, 'y': 72, 'width': 366, 'height': 145.796875, 'innerWidth': 390, 'scrollWidth': 390, 'header': {'bottom': 60}}`.
- `grep -c "cert-faixa-alfa"` nos 3 arquivos → ≥1 em cada (confirmado no diff).

## nao_testado
- Só Chromium/msedge headless; não testado em Firefox/Safari nem em aparelho físico.
- A suíte inteira foi rodada pelo executor (1675 PASS / 0 FAIL) e conferida no log do oc-brief; o gestor não repetiu a suíte.

## riscos
- Faixa dentro do `<main>` (abaixo do header fixo) — se o NMarlon quiser acima do header, é outro ajuste.
- Em 390 px o selo quebra em 2 linhas (h=145,8; sem overflow horizontal).
- Push pendente (Site 2 à frente de origin/main; 2-Gestor e 2.1 também à frente).

## proximo_passo
- NMarlon abrir https://techfinder.dev.br/certificados/ e confirmar a faixa; push pendente.

## Perguntas do OpenCode
nenhuma

## Delegacao
- OpenCode (oc-brief, exit 0, 1 tentativa): editou os 3 arquivos, rodou a suíte (1675 PASS / 0 FAIL), commitou `0807c5d`, publicou por FTP (`--somente certificados`) e conferiu por curl + CDP.
- Gestor: despacho complementar (seq 674), brief `7950f05`, disparo do oc-brief, verificação independente (git, log, curl no ar).

## Onde está registrado
`Site TechFinder Servicos` commit `0807c5d` (`certificados/index.html`, `certificados/certificados.css`, `scripts/test_certificados.py`); `2-Gestor/briefs/2026-12-26-certificado-faixa-alfa.md`; log `2-Gestor/logs/oc-certificado-faixa-alfa.log`; ledger seq 672–.

Ordem: IF-20261226-010
