# IF-20261224-009 — P-04 CertificadoEmLote: entrada manual de nomes além do CSV (relato)

## RESULTADO

CONCLUÍDO — `/certificados/` agora aceita nomes digitados manualmente (textarea `#nomes-manuais`, um por linha), somados aos do CSV no mesmo lote: validação e deduplicação entre as duas fontes (acento/caixa ignorados), contagens combinadas, `#manual-info`, inválidas marcadas `Manual N: motivo`, limite gratuito de 30 valendo para o total e a mesma geração de PDF+ZIP. Commit `658d5b8` (OPENCODE-WORKSPACE, 4 arquivos: `certificados/index.html`, `certificados/certificados.css`, `certificados/certificados.js`, `scripts/test_certificados.py`; +581/-31; trailer `Ordem: IF-20261224-009`), push `569d964..658d5b8` em `origin/main`, deploy FTP (`Upload concluido: 141 arquivos. 2.543.561 bytes`). Medido pelo gestor no ar: `https://techfinder.dev.br/certificados/` HTTP 200, 11.889 B, sha256 `13d5884de286aacd2e531cb6916f3d96444d6a18ec5f4ebf8d6fb523a3e092d7` em 2 leituras iguais; HTML servido com `id="nomes-manuais"`, label "Nomes digitados manualmente (opcional)" e dica "Um nome por linha..."; CSP presente.

## status

CONCLUIDO — escopo único entregue, testado (1669 PASS / 0 FAIL), publicado e medido na fonte; nada fora do escopo tocado.

## arquivos_alterados

- `Site TechFinder Servicos` commit `658d5b8` (OPENCODE-WORKSPACE): `certificados/index.html`, `certificados/certificados.css`, `certificados/certificados.js`, `scripts/test_certificados.py` (4 arquivos, +581/-31).
- `2-Gestor`: brief `briefs/2026-12-24-p04-certificado-entrada-manual.md` (commit `1cdb94b`, GESTOR-P04, push `f67fd65..1cdb94b`); relato e fichas em commits GESTOR-P04 próprios desta ordem.
- `Site TechFinder Servicos`: `docs/GESTOR.md` (caderno) em commit GESTOR-P04 desta ordem.
- `2.3 - Fiscal`: log (eventos desta ordem) e relatórios; sem remoto.

## comandos_executados

- `cd "C:\MarlonScripts\2.3 - Fiscal" && python scripts/despachante.py despachar --order IF-20261224-009 --repo "C:/MarlonScripts/Site TechFinder Servicos" --repo "C:/MarlonScripts/2-Gestor" --repo "C:/MarlonScripts/2.3 - Fiscal" --gestor GESTOR-P04 --ator megaman` → exit 0, seq 370.
- `python scripts/despachante.py brief --order IF-20261224-009 --arquivo "C:/MarlonScripts/2-Gestor/briefs/2026-12-24-p04-certificado-entrada-manual.md" --ator gestor` → exit 0, seq 371, sha256 `e974ab28886de1c5804124a91331ce7205615cd0f446fa07ba67cd96acdefa64`.
- `bash scripts/commit-agent.sh GESTOR-P04 -m "brief: IF-20261224-009 — P-04 CertificadoEmLote entrada manual de nomes" -m "Ordem: IF-20261224-009" -- briefs/2026-12-24-p04-certificado-entrada-manual.md` → `1cdb94b`; `"C:/Program Files/Git/cmd/git.exe" push origin master` → `f67fd65..1cdb94b`.
- `powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:\MarlonScripts\2-Gestor\scripts\oc-brief.ps1 -Dir "C:\MarlonScripts\Site TechFinder Servicos" -Brief "C:\MarlonScripts\2-Gestor\briefs\2026-12-24-p04-certificado-entrada-manual.md" -LogPath "C:\MarlonScripts\2-Gestor\logs\oc-20261224-if-20261224-009-certificado-entrada-manual.log" -Detach` → pid 31128; log `[oc-brief] resumo cadeia=opencode/deepseek-v4.1-flash-free|opencode-go/deepseek-v4.1-flash modelo_usado=opencode-go/deepseek-v4.1-flash tentativas=2 exit=0`.
- OpenCode: `python scripts/test_certificados.py` (PASS), `python scripts/deploy.py --dry-run` (exit 0), `python scripts/deploy.py --upload --remote-dir /`, `git push origin main`.
- Gestor: `python scripts/test_certificados.py` (exit 0, 1669 PASS/0 FAIL, 1 navegador, 36,6 s); `python scripts/deploy.py --dry-run` (exit 0, 138 arquivos/2.542.743 B); `curl` 2× `/certificados/` (200/11.889 B/sha256 iguais); `curl` `/` (200/26.970 B); assets `?v=` (200); headers CSP; `git log/status/diff/rev-list`.

## evidencia

- Teste do gestor (24/12 13:0x): `python scripts/test_certificados.py` → exit 0; `Checagens: 1669 PASS / 0 FAIL (total 1669)`; `RESULTADO: PASS`; `Navegadores lançados: 1`. Cenários novos: só manual 4/3/1 (`Manual 5: duplicado`), ZIP com 3 PDFs; CSV+manual 29/24/5 (`2 linhas vazias`, `3 duplicados`; `Manual 2: duplicado`, `Manual 3: duplicado`, `Manual 4: linha vazia`), ZIP com 24 PDFs incl. `certificado-Novo Nome da Silva.pdf`; limite combinado 31 bloqueado (31/30 na mensagem, zero download) e 30 gera ZIP com 30 PDFs (inclui nome longo); limpeza volta a 25/23/2; zero requisição após load; zero erro de console/CSP; 1440×900 e 390×844 sem rolagem horizontal.
- CSVs antigos intactos: csv-25 23/2 + ZIP 23; csv-virgula 3/3 + ZIP 3; csv-31 bloqueado.
- `python scripts/deploy.py --dry-run` → exit 0; `Total: 138 arquivos. 2.542.743 bytes`; sem pasta de primeiro nível não reconhecida.
- No ar: `curl -s -A "<Chrome 131>" https://techfinder.dev.br/certificados/` 2× → HTTP 200, 11.889 B, sha256 `13d5884d…` idênticos (antes: 11.295 B, `927834b0…`); HTML servido contém `id="nomes-manuais"`, label, dica e `#manual-info` (difere do local só pelos `?v=`); `/` 200 26.970 B; `/assets/css/site.css?v=698edf26` 200 (42.518 B), `/certificados/certificados.css?v=0942c12a` 200 (9.107 B), `/assets/js/site.js?v=d5d974e4` 200 (3.179 B), `/certificados/certificados.js?v=9ed7e064` 200 (31.263 B); `Content-Security-Policy` presente e igual à do `.htaccess`.
- Git: `git status --short` vazio; `origin/main == HEAD == 658d5b8`; `rev-list --left-right --count origin/main...HEAD` = "0 0"; `git log 569d964..HEAD` = 1 commit OPENCODE-WORKSPACE com trailer `Ordem: IF-20261224-009`.

## nao_testado

- Não testei outros navegadores além do Edge headless (Playwright `msedge`); não usei celular físico (responsividade medida por viewport no Playwright); não imprimi os PDFs em papel (validação por texto/bbox `pypdf`/`pymupdf`). Não reexecutei o upload FTP (medição pós-deploy na fonte confirma a página nova no ar).

## riscos

- A digitação manual compartilha a validação/deduplicação com o CSV; nome manual duplicado de nome do CSV vira inválido `duplicado` (desejado, coberto por teste).
- O modelo free `opencode/deepseek-v4.1-flash-free` retornou "Free usage limit reached" na 1ª tentativa e o `oc-brief` caiu para `opencode-go/deepseek-v4.1-flash` (tentativas=2, exit 0) — consumo pago mínimo registrado no log.
- Sem pendência funcional; QR, contas, histórico etc. continuam fora desta ordem.

## proximo_passo

- MegaMan/Fiscal: auditar esta ordem (eventos 370/371 + relato) e fechar; nada pendente do P-04 nesta ordem.

## Onde está registrado

- Brief: `2-Gestor/briefs/2026-12-24-p04-certificado-entrada-manual.md` (evento brief seq 371, sha256 `e974ab…`).
- Relato: este arquivo (evento relato no despachante); caderno `Site TechFinder Servicos/docs/GESTOR.md` (seção 24/12); fichas `2-Gestor` (`04-TAREFAS.md` T-P04-001; `02-PROJETOS.md` §P-04; `07-GESTORES.md`).
- Log do executor: `2-Gestor/logs/oc-20261224-if-20261224-009-certificado-entrada-manual.log` (exit 0); medição do gestor em `cache/scratch/` (`test-p04-009.log`, `depois-cert-1.html`, `dryrun-p04-009.log`).

Ordem: IF-20261224-009
