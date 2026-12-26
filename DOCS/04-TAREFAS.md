# 04 — Tarefas

> **Nota (2026-12-26, IF-20261226-014):** registro histórico — mistura tarefas fechadas
> (🟢/✅) e abertas (🟡/⚪/🔴) em ordem de criação; não é fila. A frente ativa é a fila
> aprovada + ledger do Industries Flow (`C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`,
> motor em `C:\MarlonScripts\2.1 - Industries Flow`); a ordem vem de lá.
> Tarefa antiga sem ordem: siga o "como proceder" do bloco, atualize o status, registre a
> evidência e commite.

Legenda: 🟢 feito e verificado · 🟡 em andamento · 🔴 bloqueado · ⚪ não iniciado

---

## T-052 · Infra: bandeja (tray) por projeto + hub 🟡

- **Aberta:** 2026-12-02.
- **Brief:** `briefs/2026-12-02-t052-tray-projetos-fundo.md` (v2).
- **Escopo:** P-01 Hermes Mobile, P-05 Painel Hermes, P-06 Vigia CTM e OpenCode
  Mobile. P-08 To Do só no ajuste de launcher, se o Marlon aprovar.
- **Problema medido:** `Hermes Mobile - Servidor` e `- Watchdog` repetem a cada 5 min;
  `PainelHermes-Coletor` a cada 15 min; todos com `powershell.exe`/`python.exe` de
  console. É a origem do CMD piscando. `VigiaP06` e `PainelHermes-Painel` já usam
  `pythonw` e não piscam, mas entram no controle por bandeja.
- **Solução v2:** cada projeto tem `tray/` próprio (PowerShell + WinForms, sem
  dependências): `Iniciar-Tray.vbs` para uso sozinho; `Instalar-Tray.ps1` registra
  o projeto num hub em `%LOCALAPPDATA%\TrayProjects`, que mostra um ícone só com a
  lista dos projetos. Tarefas de 5/15 min desabilitadas com backup XML.
- **Diagnóstico OpenCode Mobile (02/12):** serviço no ar em `127.0.0.1:28894`;
  `service.json` com senha; Tailscale Serve na raiz do tailnet. Exit 1 de 25/11:
  **hipótese** de ordem de boot, não defeito — a tarefa não guarda log. O tray
  resolve com retry; script do projeto intocado.
- **Pré-requisito corrigido:** `AGENTS.md` agora diz que o papel (Gerente/Gestor) é
  definido pelo Marlon por sessão, não pelo nome do perfil.
- **Estado:** 🟡 **entregue em 02/12 10:37, com 1 bloqueio.** 4 projetos no hub;
  P-05/P-06/P-01 com tarefas desabilitadas; 8787/8788/80/28894 = 200; 0 consoles
  em 30 min (4 handles WinForms do próprio hub, não consoles). Relatório completo
  no log `C:\MarlonScripts\logs\oc-t052-20261202-0938.log`. **Pendente:** desabilitar
  `OpenCode Mobile - Iniciar` em prompt elevado (ACL), teste visual dos menus e
  reboot para o P-01 assumir.

---

## T-053 · ScreenShot Monitor: tray + janela de eventos + limpeza 🟡

- **Aberta:** 2026-12-02.
- **Brief:** `briefs/2026-12-02-t053-screenshot-tray.md`.
- **Problema medido:** o monitor não está rodando; `C:/ScreenShotsMONITOR` não
  existe; `mss` não está no Python 3.11 usado pelo `.bat`. O script já tem a
  limpeza diária (24 h) e o limite de 7 dias; o CMD só mostra os eventos, sem log.
- **Solução:** venv em `%LOCALAPPDATA%\ScreenShotMonitor` com `mss`/`pillow`; log
  JSONL fora da pasta de prints; janela Tkinter com filtros; tray com o core do
  T-052 (heartbeat, ações Abrir janela/Limpar agora); autostart; 5º projeto no hub.
- **Dependência:** core do T-052 (P-06, `5f03a4d`).
- **Estado:** 🟡 **entregue funcional em 02/12 11:52; medido.** 21 PNGs (monitor
  vivo, último 11:55:09), 76 eventos no JSONL, `viewer-print.png` 1016×689,
  **0 consoles em 15,01 min**, restart 2,3 s / health 3,1 s, `--limpar` apagou o
  fixture de 8 dias e manteve o de 6, hub com 5 projetos, 4 serviços do T-052 em
  200. **Desvio:** o commit `7cb7704` tem autor **Marlon**, não `OPENCODE-T053`
  (o brief proibia); não reescrevi a história — fica registrado. **Não testado:**
  limpeza real de 24 h, autostart com logoff/logon, clique humano no menu,
  `-Remover`.

---

## T-050 · P-04: construir o site de portfólio 🟢

**Brief:** `briefs/2026-11-20-p04-portfolio-v1.md`
**Dir:** `C:\MarlonScripts\Site TechFinder Servicos` (movido de `4-Portfolio` em 2026-11-30)
**Executor:** OpenCode via `scripts/oc-brief.ps1`

**Feito até aqui (gestor):** inventário verificado em
`DOCS/P-04-Portfolio/GESTOR.md`; seis cases escolhidos com números reais; copy
completa e direção de arte no brief; P-04 registrado em `02-PROJETOS.md`.

**Critério de aceite:** sete páginas respondendo `200` em servidor local, nenhum
link interno quebrado, nenhuma imagem inexistente, sem dependência além de Google
Fonts.

**Não autorizado:** publicar, criar repo no GitHub, inventar dado.

**Pendente de terceiro:** leitura do GitHub privado (Q-021), foto (Q-018),
autorização dos clientes (Q-020).

**Histórico:** v1 `84e5a59` (13 arquivos). v2 `dd561fb` — seis correções da
revisão visual (bloco vazio do case, réguas, ficha de números, hero, campo Ano,
fallback do reveal). Ver `Site TechFinder Servicos\docs\GESTOR.md` §7.

**Sessão 14/12 (identidade escura, imagens, camada FileFuse, download):**

- `c60f9a8` + D1b + D1c — paleta do FileFuse no site (escuro permanente,
  `prefers-color-scheme` removido). Aba lateral com tokens próprios; Pathway
  com override claro (widget global caía a 1,08:1).
- `9bdbf50` — `api/cron.php` com `--listar` e `--apagar --confirmar`.
- `4bd484e` + `8abff2d` — `docs/INFRA-CPANEL-E-CACHE.md`: cron, purge, feedback.
  **Cron do cPanel ativo** (via API legada `/json-api/cpanel`, módulo Cron do
  UAPI não existe aqui), `*/15`, confirmado por `cron_ultimo` às 13:00:02.
- `7969369` — imagem real nos seis cartões (IMG1).
- `ded8b2c` — Face The Fake com a arte oficial (recorte da tela de créditos em
  painel claro) + link do itch no case; Reconhecedor refeito com rostos
  desfocados (a versão anterior expunha nomes de pessoas reais).
- `19b9373` + `96e6354` — camada visual estilo FileFuse: grade e brilhos,
  conchas, selo âmbar numerado, título em Inter 800 com trecho ciano, véu na
  grade, raio único 10px nos botões.
- `dc3641d` + `c9973cb` — case do FileFuse com botão **Baixar para Windows**
  (`releases/latest`) e link para `/FileFuse/`, nas três línguas; nota da Ficha
  ajustada ("código-fonte privado; instalador público").

**Pendências do Marlon:** conferir se o e-mail de resumo chegou; decidir se o
cartão do portfólio abre o case ou a página do produto.

**Sessão 16/12 (retrato, contato e arquivo de projetos):**

- `4c098bd` — retrato novo (gravata colorida, corte quadrado 760×760, webp+jpg);
  "Falar comigo" do header e do hero passou a apontar para `#contato` (o
  `email.js` reescrevia para `mailto:` — por isso "não funcionava"); a seção de
  contato ganhou dois botões: e-mail com assunto e WhatsApp com mensagem pronta.
- `93eb6ea` — página `/projetos/` (PT/EN/ES): 21 cartões (13 produto, 3
  ferramenta, 2 conteúdo, 3 pesquisa), filtro sem dependência em `arquivo.js`,
  14 capas SVG para os projetos sem screenshot, link "Ver todos os 21 projetos"
  na home.
- `ff76f64` — capas refeitas como prancha numerada (numeral grande em ciano, sem
  nome no SVG — serve aos três idiomas) e fio na capa do cartão.

**Fora do arquivo (não são projeto):** `Vision Board` (fotos), `Pathway`
(material de curso), `Marlon` (ajustes do PC), `3-Marlon Profissional
Programming` (vazia), `Arquivo`.

**Sessão 17/12 (screenshots e enxugada do arquivo):**

- `f2b88fc` — SS1: 7 screenshots reais no lugar das pranchas (Painel Hermes,
  Calendário CTM, Agendador To Do, Alerta CTM, opencode-cleaner em terminal,
  quadro de vídeo do Alexandre, slide gerado). 7 ficaram com prancha por não
  terem tela: Hermes-Mobile, Árvore Genealógica, PackStickMaker, Hermes Agent
  Fix, Problemas Matemáticos, Matemática Descobertas, 4-Estudos.
- `a444541` — AR3: "Alexandre — Vídeos" → "Cortes de vídeos do YouTube"
  (EN/ES); omitidos Problemas Matemáticos, Matemática — Descobertas e
  4-Estudos (capas SVG continuam no disco); arquivo passa a 18 cartões
  (13/3/2), chip Pesquisa removido; nova seção `#contato` no fim do arquivo
  ("Gostou do que viu? Veja o que podemos fazer com o seu projeto.") com botões
  de e-mail e WhatsApp; "Falar comigo" do header aponta para `#contato`.
- `22590e6` — LU1: clique na imagem do cartão (18 do arquivo, 6 da home)
  abre lightbox full-screen com a imagem inteira (1200×750, `contain`), legenda
  com o nome, × e Esc; clique fora fecha; scroll e foco restaurados; clicar na
  imagem não navega para o case (título/"Ver case" continuam levando).
- GitHub Desktop "Authentication failed": o Desktop força o OpenSSH do Windows,
  que não achava a chave (nome custom `github_techfinder`). Criado
  `C:\Users\Marlon\.ssh\config` (Host github.com). 45 commits empurrados e
  `~/.ssh/config` passou a servir aos dois.
- Limpeza dos prints no repo do site: `prints/` (65 arquivos, 44,6 MB) fora do
  histórico via `git filter-repo --path prints --invert-paths` (97→94 commits,
  `.git` 55 MB → 5,3 MB), push forçado `22590e6 → 0eba225`; `.gitignore` ganhou
  `prints/`, `Planejamento/`, `originais/`; 36 briefs recentes commitados;
  4 exemplos do site em `docs/portfolio/` (home 1440, arquivo 1440, case
  FileFuse 1440, home 390; JPG ~370 KB). Backup do histórico antigo em
  `scratch/TechFinder-pre-limpa.bundle`.

**Sessão 17/12 (noite — SC1, scroll suave no site todo):**

- Pedido do Marlon (via MegaMan, 17/12 noite): scroll suave com inércia como
  `pika.art/pricing` no site todo; respeitar `prefers-reduced-motion`, não quebrar
  o toque no celular, âncoras/links internos e performance; medir antes/depois;
  deploy conforme as regras do projeto. **Quem fez:** Gerente escreveu o brief e
  mediu; OpenCode executou código, commit e deploy.
- Brief `briefs/2026-12-17-p04-sc1-scroll-suave.md` (commit `61bfeae`, GESTOR-P04).
  Pesquisa: pika.art carrega **Lenis** (chunk `1zd323c2jehfa.js`); escolhido Lenis
  **1.3.31** MIT, vendorizado self-hosted (CSP do site só permite `'self'`).
- Commit `7cc1628` (OPENCODE-SC1; trailer na mensagem): 4 arquivos novos + 31 HTML
  com +3 linhas antes de `</head>` (93 inserções, 0 deleções; `site.js` e CSS
  existentes intactos). Novos: `assets/js/vendor/lenis.min.js` 22.315 B, sha256
  `9eed341d…` (bytes exatos do upstream) + `lenis.LICENSE.txt`; `assets/js/smooth-scroll.js`
  2.996 B (só `(hover:hover) and (pointer:fine)`; não inicializa em
  `prefers-reduced-motion`; âncora própria com `preventDefault`+`scrollTo`+`pushState`;
  `prevent` em `#menu-principal` e `dialog`); `assets/css/lenis.css` 513 B.
- Deploy `--upload --remote-dir /`: 132 arquivos, 2.437.470 B. **Medido pelo Gerente
  no ar** (UA Chrome/131, URL limpa): 31/31 páginas **200** com as 3 tags versionadas
  (`lenis.css?v=2f668ae8`, `lenis.min.js?v=9eed341d`, `smooth-scroll.js?v=4d6140a7`);
  sha256 dos 3 no ar = local = upstream. HTML de `/`: 26.759 → **26.970 B** (+211; as
  demais +211 também); JS da home 20.554 → 45.865 B raw (lenis 6.289 + smooth 1.226
  gzip-9 local, estimativa; CSS +252 gzip-9).
- Comportamento medido (OpenCode/Playwright, 1 Chromium; Gerente reconferiu no ar com
  `scripts/medir-cdp.py`, 2 lançamentos): wheel 3×400 → série amortecida até 1200
  (ex. 365→581→825→…→1200), `html.js.lenis`, `scrollWidth==clientWidth`, 0 erro de
  console; `reduce` → sem classe `lenis`, delta nativo 0,400,800,1200, volta ao vivo;
  390 com toque/pointer coarse → sem Lenis, toque nativo, menu ok; âncora `#servicos`
  para em 83,5 px = `scroll-padding-top` real **84 px** (desktop; 76 px no mobile);
  `#contato`/`#download` param no `maxScroll` (estão no fim da página — não é defeito);
  modal do Pathway rola por dentro sem mover o fundo; lightbox e filtro ok.
- **Divergência do brief:** eu estimara 76 px de offset no desktop; o real é 84 px
  (`--header-h` 68 + 16). Critério válido: igual ao `scroll-padding-top` computado.
- **Ressalva de processo:** `7cc1628` saiu com autor `Marlon Rebello Viana` (padrão
  antigo do repo do site; trailer `Agente: OPENCODE-SC1`); o repo não tem hook de
  identidade. História não reescrita.
- **Reversão à mão:** `git revert 7cc1628 && python scripts/deploy.py --upload --remote-dir /`
  (os 4 arquivos novos ficam órfãos no servidor, sem referência). Base: `61bfeae`.
- **Não testado:** celular físico, Safari/iOS, Firefox (toque só emulado em Chromium).
- **Decisão do Marlon:** nenhuma pendente; deploy feito dentro da regra do projeto
  (AGENTS.md do site: pronto = publicado). Ajuste de intensidade, se quiser, é `lerp`
  (hoje 0.1, default do Lenis = o do pika).

---

## T-001 · Estruturar workspace do gestor 🟢

**Feito:** `DOCS/00` a `06`, `.gitignore`, repo git, commit inicial.
**Falta:** `AGENTS.md` na raiz — bloqueado por aprovação (ver `06-PERGUNTAS.md` Q-02).

---

## T-002 · Verificar e fechar P-01 (Hermes-Mobile) 🟢

**Feito:** doc sincronizada com a realidade pelo OpenCode (14 arquivos `.md`,
versão 0.23.1 → 0.23.2, Fase 2 concluída, Fase 5 parkeada).

**Evidência:** commit `79013d5` no repo `1-Mini-Projetos`, escopo `Hermes-Mobile/`.
Verificação independente: `https://<tailnet>:8443/api/status` → `200`, `0.23.2`.

**Pendências:** nenhuma bloqueante. Só backlog (aviso de versão do Mono Hermes,
plugin de push).

---

## T-003 · P-02: acervo real + varredura completa 🟢 CONCLUÍDA (2026-11-20 09:0x)

**Resultado medido:**
- **21.482 imagens varridas** — exatamente o total de arquivos de imagem em disco.
- **51.688 rostos** detectados na passada final; **52.726** no total do banco
  (inclui as 277 imagens já processadas antes, puladas por `--resume`).
- **0 erros**. Tempo da passada: **31.658 s** (8h48), média **0,68 img/s**.
- Banco final: `images=21.482`, `images_processed=21.482`, `faces=52.726`,
  `people=17.470`, `unassigned_faces=0`.
- Clustering: `POST /api/cluster` → 52.726 rostos em **17.470 grupos**, **42,7 s**.

**Feito:**
1. Acervo extraído de `transfer_fotos_videos.tar` (14,7 GB) para
   `C:\AREA DE POUSO\Fotos da Missão`: 30.530 arquivos, sendo **21.482 imagens**;
   conferido contra `tar -tf` (30.530 arquivos) — nada perdido.
2. Banco de teste zerado antes da varredura (backup `data/faces.db.probe.bak`).
3. Duas decisões de performance: remoção dos módulos de landmark/gênero-idade
   (**1,4 s → 0,29 s por rosto**) e clustering vetorizado em blocos.
4. A varredura fechou com cobertura completa, então a segunda passada não foi
   necessária: o total do banco bateu com o disco. Marcador `.scan_pass2_done`
   criado para o cron não repetir.
5. API no ar em `127.0.0.1:8011` durante e depois da varredura (só leitura
   enquanto varria, para não disputar o SQLite com o scanner).

### Qualidade do agrupamento (medido em 2026-11-20)
- Maior grupo: **597 rostos em 596 fotos distintas** (a mesma pessoa em ~600
  fotos, de fontes diferentes: WhatsApp, digitalização, transferências CTM).
- 5 maiores: 597, 385, 365, 355, 340 rostos.
- **687 pessoas com 10+ rostos** e **158 com 50+** — esse é o universo de
  pessoas "reais" do acervo.
- **13.125 grupos têm 1 único rosto (75% do total)** — rostos de passagem, fundo,
  foto ruim. Não são pessoas identificáveis; nomear cada um seria desperdício.
- Nomes são genéricos (`Pessoa 0`, `Pessoa 1`, ...). Nomear é trabalho manual —
  candidato a tela de nomeação (ver T-005).

### Pendencias de performance medidas
- `GET /api/export/people`: **103,7 s** para 17.470 pessoas / 8,3 MB — quase
  certamente N+1 (busca as imagens pessoa por pessoa). Precisa de brief.
- `GET /api/faces/{id}/similar`: **1,4 s** com 52,7k rostos — funcional, mas
  candidato a cache da matriz de embeddings.

**Se precisar reprocessar:** o mesmo comando com `--resume` pula o que já está no
banco por caminho + tamanho + mtime.

---

## T-004 · P-02: escalar clustering e busca 🟢 (código) · 🟢 (validado com dado real)

**Feito pelo OpenCode:** greedy vetorizado em blocos (`numpy` matmul),
`similar`/`propagate` com produto matricial + `argpartition`, `app/embeddings.py`
novo, orientação EXIF corrigida (`app/image_io.py`), `scripts/scan_cli.py`
(headless, `--limit`, `--resume`, `--dry-run`), `scripts/bench_cluster.py`.

**Evidência com dado real (21.482 imagens / 52.726 rostos):**
- Clustering completo via `POST /api/cluster`: **42,7 s** (meta < 120 s). ✅
- Agrupamento coerente: maior grupo com 597 rostos em 596 fotos distintas. ✅
- `GET /api/faces/{id}/similar`: **1,40 s** — **fora da meta de 300 ms**. ❌
- `GET /api/export/people`: **103,7 s** para 17.470 pessoas (8,3 MB) — fora. ❌

**Conclusão:** escala aprovada para clustering; busca unitária e export precisam
de otimização (cache da matriz de embeddings e eliminação de N+1 no export).
Ambos viram brief ao OpenCode (ver T-012).

---

## T-005 · Revisar e commitar as mudanças do OpenCode no Reconhecedor 🟡

**Contexto:** a sessão do OpenCode foi interrompida pelo meu timeout de 600 s e
deixou ~10 arquivos alterados (`app/main.py`, `embeddings.py`, `image_io.py`,
`processor.py`, `services.py`, `models.py`, `db.py`, `config.py`,
`scripts/scan_cli.py`, `scripts/bench_cluster.py`, mais `DOCS/`).

**Falta:**
1. Revisar o `git diff` (atenção em `services.py` e em mudança de schema).
2. Commitar no repo do projeto, escopo próprio.
3. Registrar no `DOCS/ERRORS_LEARNINGS.md` do projeto o que mudou.

---

## T-006 · P-02: documentação no padrão do Marlon ⚪ (rebaixada)

**Reavaliação:** o `DOCS/` do projeto já tem os quatro documentos exigidos
(`TASKS`, `ERRORS_LEARNINGS`, `BACKLOG` e `AGENTS.md` como índice). Renomear para
o padrão numerado quebraria os links do `AGENTS.md` dele sem ganho real.

**Decisão:** não renomear; só manter o conteúdo atualizado. Vai para o backlog.

---

## T-007 · P-02: validar o fluxo completo com dado real ⚪

**Objetivo:** provar os três requisitos do Marlon com o acervo real.
1. Clusterizar e conferir, por amostra visual, se os grupos fazem sentido.
2. Exportar QUEM ↔ CADA foto (`/api/export/people`) e conferir o formato.
3. Clicar num rosto na UI e ver todas as fotos daquela pessoa.

---

## T-008 · P-03: auditoria da doc do projeto — 4 contradições verificadas 🟡

**Feito (gestor, 2026-11-20):** li `AGENTS.md`, `DOCS/12-PLANO-EXECUCAO.md` e
`DOCS/04-TAREFAS.md` do projeto e comparei com o site no ar. A doc tem afirmações
que já não são verdade:

1. `04-TAREFAS.md` (§ "Como retomar" item 3) diz **"hoje 2 FAILs (T8/T17)"**.
   Falso: `node scripts/validate-theme.mjs` → **TUDO OK** nesta data.
2. `04-TAREFAS.md` § "Estado atual (2026-11-09)" — 11 dias velho, e o site mudou
   (1.3.2 → 1.3.4).
3. **T10 se contradiz:** `12-PLANO-EXECUCAO.md` linha 177 diz "concluído: CSS no
   style.css (1.2.4), custom_css zerado"; linha 179 diz "custom_css não pôde ser
   gravado — CSS segue no Customizer". Medição: o `style.css` do child está no ar
   com 53.041 B e tem `jhw-home-v2`/`jhw-hero`/`forminator-module-168`. A linha
   179 é a errada.
4. **T12** diz "falta regenerar o documento de cookies". O `/politica-de-cookies/`
   existe, está no sitemap e é linkado de `/privacy-policy/`. O que a doc diz não
   bate com o site.

**Falta:** o OpenCode corrigir as 4 afirmações (uma passada só, sem tocar em
código) e o gestor reconferir contra a URL pública.

---

## T-009 · P-03: G3-b — eliminar 394 KB de CSS morto em toda página ✅

**Concluído em 2026-11-20, no ar e medido.** O OpenCode removeu o bloco por handle
(`spectra-gs-utility-classes`), condicionado a página sem bloco Spectra, com
filtro de escape `jhw_keep_spectra_utility_css`. Tema em **1.3.5**, 11 arquivos
conferindo por SHA256, cache do WPFC e do proxy limpos.

| Página | Antes | Depois | Δ |
|---|---|---|---|
| `/` | 577.433 B | **183.203 B** | −68% |
| `/privacy-policy/` | 541.533 | 147.303 | −394.230 |
| `/obrigado/` | 533.649 | 139.419 | −394.230 |
| `/politica-de-cookies/` | 528.522 | 134.287 | −394.235 |

Medido **servido** (cache do WPFC, sem query string), 3× por página, idêntico.
Existe também um render dinâmico que é 46 B maior — ver E-015.

**Sobra corrigida no 1.3.6:** a 404 entregava 534.150 B porque a condição
preservava CSS em qualquer página não singular. Com `is_404()`: **139.919 B**
(−394.231, −74%), 3× estável. Verificado no `body` da 404 antes do brief: 0
classes utilitárias, 0 `wp-block-uagb`, 0 `gs-*`.

**Perda zero:** home segue 183.203 B (idêntica antes e depois do 1.3.6), as 3
subpáginas idem, 31 folhas de estilo, mesmo rodapé, validador OK.

Verificação própria antes de publicar: o bloco removido tem **0** seletores
globais (`html`, `body`, `*`, `:root` puro), **0** `@font-face`, 18 `@keyframes`
usados só por utilitários mortos; o preflight é escopado em
`.spectra-is-root-container`. Os 31 `<link rel=stylesheet>` continuam os mesmos e
o `style.css` do child está intacto no ar. Commit de rollback: `723548c`.

**Ressalva:** não fiz diff de pixels — não há navegador headless configurado. A
prova é a análise do CSS removido, não comparação visual.

**Achado do gestor (2026-11-20):** `<style id="spectra-gs-utility-classes-inline-css">`
= **394.171 B**, byte-idêntico nas 4 páginas, com 2.755 seletores utilitários do
Spectra. As 4 páginas têm **zero** classes dessas no `<body>` (match exato de
token) e **nenhum** `wp-block-uagb`. É peso morto em 100% das visitas.

**Brief enviado:** `%TEMP%\opencode\brief-2026-11-20-spectra-css.md` (G3-b).
Exige remoção **condicional** (só em página sem bloco Spectra) via filtro oficial,
bump 1.3.4 → 1.3.5, sem deploy — publicação é decisão do gestor.

**Meta:** HTML da home de 577.745 B para < 200.000 B, visual idêntico.

---

## T-010 · P-03: T5 — órfão `save-probe.css` → deploy sai 0 ✅

**Concluído em 2026-11-20.** Removido de forma reversível (`Fileman::fileop
op=trash`, API 2 — a UAPI não tem `trash_file` nem o módulo `Trash` neste
cPanel; o arquivo foi para `~/.trash/`). Commit `a66557c`, só doc.

**Verificado por mim, independente do relatório:** `node scripts/deploy-theme.mjs
--dry-run` → `11 igual(is), 0 divergente(s), 0 novo(s), 0 orfao(s)`,
`enviaria 0 arquivo(s)`, **EXIT=0**. Validador: TUDO OK, 11 arquivos, 119.647 B.

**No ar, 3 leituras por página (servido):** `/` **183.204** · `/privacy-policy/`
**147.303** · `/obrigado/` **139.419** · `/politica-de-cookies/` **134.292** ·
404 **139.919**. As subpáginas e o 404 estão idênticos ao 1.3.6; a home variou
**+1 B** entre janelas (183.203 → 183.204) — dentro da página é constante, então
é ruído de 1 byte, não conteúdo.

**Ressalva registrada:** a lixeira `~/.trash/` não tem UI nem expurgo neste
cPanel. O arquivo está lá até alguém apagar no File Manager — reversível, mas
não some sozinho.

---

## T-011 · P-03: dados que só a cliente pode dar 🔴

Bloqueado até a cliente responder. Não inventar em hipótese alguma:
CAU/registro, áreas de obra, prazos, faixas de preço, texto da seção "Prova".

**Falta:** o Marlon levar a lista consolidada para a cliente. Enquanto isso, o
site fica com o que está — sem placeholder inventado.

---

## T-012 · P-02: otimizar `similar` e `export/people` 🟢 CONCLUÍDA (2026-11-20)

Medido com o acervo cheio (21.482 imagens / 52.726 rostos):

| endpoint | antes | depois (verificado pelo gestor) | meta |
|---|---|---|---|
| `GET /api/faces/{id}/similar` | 1,40 s | **0,028–0,040 s** | < 300 ms ✅ |
| `GET /api/export/people` | 103,7 s | **1,68 s** (8.366.924 B) | < 10 s ✅ |

**Causa real, medida no profiling** (não é hipótese):
- `similar`: `load_embedding_matrix` relia os 52.726 blobs (0,604 s) e normalizava
  a matriz inteira a cada request (0,129 s).
- `export/people`: **45.238 statements SQL**, dos quais 45.237 lazy loads
  (`Person.faces`, `Person.tags`, `Face.image`).

**Correção pelo OpenCode (commit `644331c` do repo do P-02):** cache da matriz já
normalizada (~108 MB) validado por `(COUNT, MAX(id))` e invalidado em
`POST /api/cluster`; export com 4 consultas em lote.

**Verificação do gestor:** API da 8011 reiniciada no código novo; 3 medições de
`similar` e 1 de export; comparação do JSON antes/depois → **17.470 pessoas,
0 divergências** em `name`/`face_count`/`tags`, mesmos `image_paths`, mesmo
tamanho de resposta.

**Ressalva:** a linha de base registrada pelo OpenCode foi menor (0,74 s / 22,0 s)
porque o banco já estava em cache de página do SO. Os números da tabela "antes"
são os medidos antes de qualquer otimização; a proporção se mantém.

---

## T-016 · P-02: fluxo de pessoas por foto (lista distinta → fotos → rostos) ✅ CONCLUÍDA (2026-11-22)

**Entrega:** commit `190cb4c` no repo do P-02 ("feat: fluxo pessoas -> fotos -> foto").

**Medição do gestor** (2026-11-22 16:0x, API reiniciada em `:8011` no código novo,
script `verif_t016.py`, contra o banco real):

| Critério | Medido | Esperado |
|---|---|---|
| `GET /api/people?page_size=100` | **62 ms**, total 10.416, 100 itens, com `thumb` | < 500 ms |
| total com `min_face_px=48` / `0` | 10.416 / 17.470 | igual ao banco |
| `GET /api/people/116/photos` | 596 fotos, **0 repetidas** (47 ms) | 596 distintas |
| `GET /api/images/14764` | 739 rostos, 0 sem bbox | 739 no banco |
| `GET /api/photo/14764` | 1ª 79 ms · 2ª 16 ms · `mtime` igual · 70.435 B | < 1 s / < 100 ms |
| renomear pessoa 33 | gravou e restaurou | persiste |
| 404 em id inexistente | 404 nos 3 endpoints | 404 |

Miniatura representativa confere: pessoa 116 → `face_4479`, que é de fato o rosto
de maior área do grupo (2.280.380 px²).

Brief: `briefs/2026-11-22-p02-fluxo-pessoas-por-foto.md` · disparado 2026-11-22.

Pedido do Marlon: a aba "Todos" hoje repete a mesma pessoa milhares de vezes —
inservível para procurar e nomear. O fluxo passa a ser:

1. lista de **pessoas distintas**, com miniatura do rosto, busca e renomear inline;
2. clicar numa pessoa → grade de **fotos inteiras** onde ela aparece;
3. clicar numa foto → lightbox com a foto inteira e **todas** as caixas dos rostos
   detectados, cada uma indo para a pessoa correspondente.

Contexto medido antes do brief: 52.726 rostos, 17.470 grupos; **10.416** grupos têm
ao menos um rosto ≥ 48 px e 2.915 têm ≥ 2 rostos com um ≥ 48 px. Daí o filtro
`só rostos ≥ 48 px` ligado por padrão — os outros ~7 mil são fundo de foto
(rosto de 20–30 px não gera assinatura confiável; foi o caso dos rostos 11 e 115,
mesma pessoa com similaridade medida de 0,072 por um dos lados ter 20×24 px).

O que muda no repo do P-02: `person_stats` (tabela derivada), `GET /api/people`
reescrito sem N+1 com miniatura, `GET /api/people/{pid}/photos`,
`GET /api/images/{iid}`, `GET /api/photo/{iid}` (miniatura de foto, cache em
`data/photos/`), `GET /api/image/{iid}/file`, e a UI em três níveis.

Proibido no brief: mexer em detecção/embeddings/clustering, rodar `/api/cluster`,
alterar schema existente ou escrever no acervo.

---

## T-019 · P-02: editar o nome do rosto direto na foto ✅ concluída (2026-11-22)

Brief: `briefs/2026-11-22-p02-renomear-rosto-na-foto.md` · commit `1681d3b`.

No lightbox, o nome dentro da caixa virou `span.lb-name` editável. Clique no nome →
input com o nome atual; `Enter`/blur salva por `PUT /api/people/{pid}`; `Esc` cancela
sem fechar a foto; `409` abre o diálogo de mesclar por cima da imagem; clique na caixa
fora do nome continua abrindo o conjunto. Rosto sem grupo: `pointer-events:none`.

**Medido por mim** no Edge headless via CDP (`cdp_run.py` + `teste_nome.js`) contra o
app real na 8011 — não é screenshot do executor:

| passo | resultado |
|---|---|
| clique no nome | input abre com `Pessoa 10`, foco no campo |
| `Enter` com `Teste Gestor` | rótulo vira `Teste Gestor`, **lightbox segue aberto**, input removido |
| banco | `people.name` = `Teste Gestor` → persistiu; restaurado para `Pessoa 10` (PUT 200) |
| `Esc` com `Nao Deve Salvar` | rótulo intacto, nada gravado |
| nome que já existe (`Elder Viana`) | diálogo "Já existe" com 8 miniaturas e botões Cancelar/Mesclar |
| **Cancelar** | nome, banco e lightbox como estavam |
| clique na caixa de outro rosto (pessoa 116) | lightbox fecha, abre o conjunto (60 fotos na 1ª página) |

0 erro de JS no console. Toast (`#toast`) não exercitado no meu teste — o texto
`Renomeado: X → Y` está no código (linha 874) e aparece nas capturas do executor.

## T-018 · P-02: atrito nas flags e no diálogo de mesclar ✅ concluída (2026-11-22)

Brief: `briefs/2026-11-22-p02-correcoes-flags.md` · commit `3f29393`.

Criar flag com nome já existente passou a **reaproveitar** a existente em vez de
estourar `400 tag exists`; o erro `detail not found` virou mensagem em português
explicando servidor desatualizado; contagem por pessoa no diálogo de mesclar não
devolve mais `0 rostos`; nomes no toast de merge em vez de IDs.

**Verificado por mim:** `/api/people?page_size=100` 50 ms, banco íntegro
(`people=17467`, `faces=52726`, 0 órfão, `tags=1`). **Não testei** o reaproveitamento
da flag pela UI nem o texto novo do erro — só o relatório do executor cobre isso.

## T-017 · P-02: mesclar pessoas + flags coloridas por pessoa ✅ concluída (2026-11-22)

Brief: `briefs/2026-11-22-p02-mesclar-e-flags.md` · disparado 2026-11-22 16:1x.

Dois pedidos do Marlon:

1. **Mesclar**: quando ele renomeia uma pessoa para um nome que já existe, a API
   devolve 409 e a UI oferece juntar as duas, mostrando 6 miniaturas de cada lado.
   `POST /api/people/{pid}/merge {into}` move os rostos, apaga a origem e refaz
   `person_stats`. Teste obrigatório em **cópia** do banco (`data/test_merge.db`,
   porta 8014) — o banco real não é tocado.
2. **Flags**: `tags(id,name,color)` e `person_tag(person_id,tag_id)` já existem no
   banco, vazias e sem uso. Viram flags por pessoa: nome e cor editáveis, fundo da
   linha tingido com a cor, filtro "esconder marcadas". Uso real: marcar os grupos
   que a detecção juntou errado para não gastar tempo com eles.

Sem schema novo, sem cluster, sem tocar no acervo.

---

## T-013 · P-03: G3-c — dashicons fora do front (release 1.3.7) 🟡 publicado, efeito ainda não medido

**Medido antes:** a home tinha 31 `<link>` de CSS no HTML, mas só **6** são
baixados — os outros 25 estão dentro de comentários (sobra do minify do WPFC).
Total real: **494.284 B raw / 94.357 B gzip**. O maior bundle
(`wpfc-minified/lywa7anf/27xaf.css`, 87.052 B) era **76% dashicons**: 350 regras
`.dashicons-*:before` e 42.793 B de fonte em base64. Na página entregue: 0
classes `.dashicons-*`, 0 `#wpadminbar`.

**Feito:** gate `jhw_should_keep_dashicons()` (admin e logado mantêm, filtro
`jhw_keep_dashicons` como escape), dequeue em `wp_enqueue_scripts` 9999 e
`wp_print_styles` 9999. Release **1.3.7**, deploy exit 0, 11 arquivos conferidos,
purge aplicado.

**Não funcionou como esperado — e o motivo importa:** a home carrega o **editor
do WordPress no front** (textarea do Forminator com editor visual), que
enfileira `dashicons` **depois** do tema e imprime em `print_late_styles`. O
dequeue não alcança enfileiramento tardio. As subpáginas, que não têm editor,
ficaram com 0 dashicons. O bundle continua com os 59 KB porque o cache de
minificação do WPFC não foi regenerado — o `jhw-purge.php` publicado limpa só o
HTML.

**Próximo:** T-014.

---

## T-014 · P-03: o editor do WordPress no front custa ~136 KB gzip 🟡 (diagnóstico em curso)

**Medido na home (servida, 1.3.7):** **1.759.286 B de JS / 560.361 B gzip** em 35
scripts únicos — seis vezes o CSS (94 KB gzip). O que se destaca:

| item | raw | gzip | observação |
|---|---|---|---|
| GTM (`js?id=GT-TBVGGKRR`) | 545.320 | 181.289 | container grande; decisão da cliente |
| `tinymce.min.js` | 365.570 | 124.604 | **só para a caixa de mensagem do formulário** |
| editor.min + quicktags + wplink + core.min | 55.658 | 16.639 | idem |
| `editor.min.css` + `dashicons.min.css` | — | ~35.000 | idem |

O editor está no HTML por causa do campo `textarea-1` do formulário `168`
(`class="wp-core-ui wp-editor-wrap tmce-active"`). Só o editor responde por
**~136 KB gzip** por visita.

**Brief T-014 (duas partes):** (1) publicar o `jhw-purge.php` que limpa HTML **e**
minificado — o publicado só limpa HTML; (2) diagnóstico com arquivo e linha de
quem liga o editor, onde a opção é gravada, se há filtro oficial e quanto sai.
**Proibido mexer em configuração de formulário/conteúdo** — desligar o editor
muda o que o visitante vê e depende de aprovação (Q-11).

---

**Resultado (verificado por mim):** o purge melhorado passou a regenerar os bundles
(`27xaf` → `2o3dz`/`2o3dx`/`2o7ec`) — funciona. Mas o dashicons **continua** no
bundle: o editor imprime `editor-buttons`/`dashicons` dentro do próprio markup
(`class-wp-editor.php:213`) e enfileira o resto no footer (`:330`); nenhum dequeue
alcança. E a regeneração **engordou** o site: HTML de 183.203 → **189.427 B** na
home (+6,2 KB de CSS inline em todas as páginas) e CSS externo 94.357 → 95.429 gz.
Diagnóstico do executor correto; a estimativa dele de "201 KB gzip" vale só para a
variante que carrega TinyMCE (render dinâmico). Na página **servida** (html-active,
sem TinyMCE) o pacote do editor é ~22 KB gz de JS + 35,6 KB do dashicons ≈ **58 KB
gzip**. Ordem de grandeza: a decisão da Q-11 vale ~58 KB, não 201.

---

---

## T-015 · P-03: desligar o editor visual do formulário + `.gitignore` ✅ concluída (2026-11-20)

**Brief:** `briefs/2026-11-20-p03-t015-editor-off.md` · **Origem:**
`%TEMP%/opencode/brief-2026-11-20-t015-editor-off.md` · **Agente:** build ·
**Disparo:** 2026-11-20 21:56, exit 0.

Aprovado pelo Marlon na rodada de respostas ("ok, detalhe pequeno, mas pode fazer"
e "Q-08, sim!"). Escopo duplo, mas ambos no mesmo repo e sem código de tema:

1. desmarcar **Rich-Text editor** no campo `textarea-1` do form **168**;
2. `.gitignore` com `logs/`.

**Linha de base a bater:** home 189.427 B; 6 folhas de CSS / 95.429 B gzip;
`dashicons` presente no bundle; `quicktags`, `wplink`, `editor.min.css` carregados;
`wp-editor-wrap` no markup.

**Critério de aceite:** HTML sem `wp-editor-wrap`/`quicktags-toolbar`; nenhum dos
quatro recursos do editor; contador de 120 palavras funcionando; sem entrada de
teste; `.gitignore` aplicado; reversão em uma frase.

**Não delegado ao executor:** desligar o Brand Agent da Clarity (é painel da
cliente) e podar GTM (não há o que podar — um destino GA4 só).

### Medição do gestor (2026-11-20, URL pública, UA Chrome/122, sem cache-bust)

Método: `gzip` local nível 9; HTML servido, 2 leituras idênticas (178.559 B duas
vezes). "Antes" = HTML servido às **10:33** (snapshot `home-now.html`), não às 21h:
entre os dois pontos houve o purge do T-014 e o desligamento do editor, então o
delta **não é atribuível só ao editor**.

| | antes (10:33) | agora | delta |
|---|---|---|---|
| HTML | 189.427 B / 36.965 gz | 178.559 B / 33.987 gz | −10.868 B |
| CSS | 6 folhas · 420.611 / 53.189 gz | 5 folhas · 420.591 / 53.161 gz | −20 B |
| JS | 32 scripts · 1.375.362 / 428.160 gz | 21 scripts · 1.275.704 / 393.832 gz | −99.658 B / **−34.328 gz** |
| **página** | **518.314 gz** | **480.980 gz** | **−37.334 gz (−7,2%)** |

Prova no markup: `wp-editor-wrap`, `quicktags-toolbar`, `dashicons`, `wplink`,
`editor.min.css` → **0 ocorrências** (antes: 1 cada). O textarea passou de
`forminator-wp-editor-required wp-editor-area` para `forminator-textarea` puro.
Saíram 12 scripts do core (`quicktags`, `wplink`, `core.min`, `common.min`,
`dom-ready`, `autocomplete`, `a11y`, `i18n`, `hoverIntent`, `menu`, `utils` e o
bundle `2o3dz.js`).

**Correção de número meu:** eu havia estimado ~58 KB gzip de ganho e citado
1.759.286 B de JS no "antes". As duas coisas estavam erradas: aquele total era da
variante `tmce-active` servida a outro UA, não da página que o visitante recebe.
O ganho real, medido no mesmo método dos dois lados, é **~37 KB gzip/visita e 12
requisições a menos**.

**Achado do executor (premissa desatualizada):** às 22:11 o campo 168 **já estava**
com `editor-type:false`. Quem desligou não ficou documentado — o disparo das 21:55
morreu com `exit=1` e 75 B de log. O executor não editou às cegas: detectou,
purgou e comprovou no HTML público. **Atribuição honesta: o crédito do desligamento
é indeterminado; o crédito da prova é dele.**

**Regressão observada (não bloqueante):** o textarea perdeu `required="true"`,
`do-validate` e `aria-required`. O `*` do rótulo continua. Validação server-side do
Forminator **não testada** pelo executor (admitido no relatório) nem por mim.

**Commits no repo do site:** `3a4cbad` (form + `.gitignore`), `30e6efd` (§26),
`f7ffce7` (§32). Árvore limpa.

---

## T-020 · Governança do conjunto — fechar a deriva de estado

| Campo | Valor |
|---|---|
| Status | 🟡 em andamento — aberta pelo GERENTE em 2026-11-23; migrada ao MegaMan |
| Dono | **MegaMan** (era GERENTE, `DOCS/08-GERENTE/`) — ordem IF-20261223-008: Gerente aposentado; a tarefa não fica órfã |
| Origem | `08-GERENTE/AUDITORIA-2026-11-23.md` §7 |
| Escopo | registro, gate e dono. **Nenhuma linha de código de projeto.** |
| Pendente de | `Q-023` (gate), `Q-024` (donos), `Q-025` (depoimentos) |

**Critério de aceite:** (1) os quatro blocos de `02-PROJETOS.md` com data de 23/11 e
sem "a criar"; (2) `T-P03-016`…`T-P03-020` registradas na fila, ordem por projeto;
(3) `scripts/release.json` do P-03 gravado depois da publicação 1.3.8; (4) a próxima
tarefa do P-03 termina sem compactação intermediária.

**Por que existe:** medido em 23/11 — cinco briefs do P-03 executados fora da fila,
três documentos com estados incompatíveis, API do P-01 parada com o painel dizendo
`200`. Nada disso é código; tudo isso é registro.

### Registro retroativo · T-P03-016 … T-P03-024

Entram na fila pelo que foi medido, não pelo que foi narrado:

| Tarefa | Brief | Estado em 23/11 | Prova |
|---|---|---|---|
| T-P03-016 | `p03-t016-footer-cookies` | 🔵 absorvida pela 018 | link de cookies só apareceu com `cbdf3d0` |
| T-P03-017 | `p03-t017-rodape-origem-e-cache` | 🟢 feita | commit `e59874a`; purge do WPFC via PHP medido |
| T-P03-018 | `p03-t018-resolver-override-rodape` | 🟢 feita e publicada | commit `cbdf3d0`; HTML servido 1.3.8 com o link |
| T-P03-019 | `p03-t019-limpar-php-diagnostico` | 🟢 feita | `GET /jhw-purge.php` e `/jhw-check.php` → **404** |
| T-P03-020 | `p03-t020-paginas-servico-rascunho` | 🟢 feita e verificada pelo gestor | 4 páginas `draft` no WP (IDs 226–229, slugs exatos); as 4 URLs → **404**; home intacta (178.614 B, rodapé `d0a615c449b2`, 1.3.8) |
| T-P03-021 | `p03-t021-webp-home` | 🟢 feita e verificada | 7 fotos trocadas por WebP dedicado; home serve **7/7 `.webp`**, 0 referências a `.jpg`; peso real baixado **864,4 KB → 661,7 KB (−23,5%)**; home 178.621 B, 3 leituras idênticas (md5 `f5439f0a2a1d`) |
| T-P03-022 | `p03-t022-publicar-servicos` | 🟢 **concluída na prática pela T-P03-024** (24/11): as 4 páginas, o submenu e os 4 cartões estão no ar e medidos na URL pública; a escala do H1 entrou na versão 1.3.9 · **CSS candidato validado em navegador** | publicar as 4 páginas, ligar os 4 cartões da home, submenu, Yoast, escala do H1. **Medido:** páginas internas já herdam Marcellus/Inter/`#EDE3D6`; o defeito real é `h1` 31,67 px **menor que** `h2` 40,44 px. **Causa:** `.has-large-font-size{font-size:…!important}` do core vence regra sem `!important`. **Escala da home medida:** display do hero **74,88 px** @1440. **Candidato validado** (`body.page .wp-block-post-title.has-large-font-size`, 6 propriedades com `!important`, `clamp(2.5rem,1.6rem+2.8vw,4rem)`, injetado por CDP em `/obrigado/`): `h1` **64 px/67,84** @1440 e **40 px** @390; `h2` segue 40,8/25,05; corpo intacto 20/32 e **66 chars/linha** (leitura boa — não mexer); `scrollWidth == innerWidth`, **overflow 0** nos dois. Escala resultante 74,88 → 64 → 40,8 → 20. Ver E-022 e E-023 |
| T-P03-023 | `p03-t023-banner-cookies-paleta` | 🟡 brief emitido, bloqueado por aprovação | botão "Aceito" do Complianz em `#3B29FF` (azul elétrico, medido `rgb(59,41,255)`), fora da paleta bege/preto. **Banner medido na home** (@1440): `500×313`, `position:fixed`, canto inferior esquerdo, fundo `rgb(220,216,200)`, `z-index 99999` — **não** cobre o conteúdo (o `h1` do hero fica em `top 316`, livre). O defeito é só a cor. Cor proposta **validada em navegador** (`probe11`, @1440): override de 4 vars em `:root` → botão `rgb(26,26,26)` com texto `rgb(237,227,214)`, geometria intacta `149×45` / banner `500×313` / `fixed` / `scrollWidth 1440 = innerWidth 1440`. Contraste **13,72:1** (era 7,13:1). `--cmplz_hyperlink_color` fica fora: o link do banner já é oliva `rgb(79,91,67)` por regra mais específica. Brief: `briefs/2026-11-23-p03-t023-paleta-banner-cookies.md`. Mudança visível em todo o site → exige "pode" do Marlon (Q-032) |
| T-P03-024 | `p03-t024-publicar-deploy-real` | 🟢 **concluída e verificada pelo gestor** (24/11) | tema **1.3.9** no ar; 5 URLs **200**; 4 páginas com conteúdo real; submenu SOLUÇÕES com **4 filhos**; 4 cartões ligados. Medição no fim desta seção. A 023 **não** entrou neste deploy |

**Verificação do T-P03-020 (feita por mim, via MCP e HTTP, não pelo relatório):**
`wp_get_page` 226–229 → `status: draft`, slugs `consultoria`, `projetos`,
`gestao-de-obra`, `chave-na-mao`, títulos corretos. `GET` das quatro URLs públicas →
404. Home → 200, 178.614 bytes, duas leituras idênticas, rodapé 3.478 caracteres com
`d0a615c449b2`, `style.css?ver=1.3.8`. Nada ligado ao menu.

**Achados que condicionam a publicação (não são do escopo do 020):**
1. O CSS `.jhw-*` é escopado em `.jhw-home-v2`. As páginas internas **não herdam**
   o desenho da home — publicar antes de uma passada de estilo entrega página
   genérica. Tarefa de estilo é pré-requisito da publicação.
2. O submenu SOLUÇÕES é o `wp_navigation` **6**; ligar os 4 itens é passo de
   publicação, não de criação.
3. Rascunhos legados com slug vazio: 164 `CONSULTORIA`, 165 `GESTÃO DE OBRA`,
   166 `PROJETOS` (0 byte) e 96 `Quem Somos`. Invisíveis, não colidem. O "154" que o
   executor descreveu como página inteira **não** é página: `wp_get_page(154)` → null
   e `wp_get_post(154)` → ID inválido. Tratar como não confirmado.

**Verificação do T-P03-024 (feita por mim na URL pública em 24/11, UA Chrome/131,
sem query string, duas leituras por URL — não pelo relatório do executor):**

`/` **200**, **181.139 B**, md5 `8f73a2c0da296d23f9d7cee9eb34a416` nas duas leituras;
`style.css?ver=1.3.9` = `themes/jessica-haguiwara-child/style.css`, arquivo de
**52.632 B** com `Version: 1.3.9`, `Template: extendable` e a seção `PAGINAS INTERNAS`
(14 regras `.jhw-service`). O `themes/extendable/style.css?ver=1.3.9` é o tema **pai**
enfileirado com a versão do filho — não é release errado.
`/consultoria/` **200** 149.338 B · `/projetos/` **200** 149.167 B ·
`/gestao-de-obra/` **200** 149.132 B · `/chave-na-mao/` **200** 149.054 B —
md5 idêntico em duas leituras **por página**, `page-id` 226–229 (os mesmos rascunhos
de 23/11), `h1` com `has-large-font-size` (alvo do CSS do 022) e **157–177 palavras**
dentro do `<main>`.
Submenu SOLUÇÕES: **1** bloco `wp-block-navigation-submenu` dentro do `<nav>`,
**2.448 B** de markup, com **4 links de página** — o 5º `<a>` do bloco é o próprio
SOLUÇÕES em `#solucoes`, e a âncora existe no HTML.
Cartões: **4** `<article class="jhw-service">`, **4** links de título apontando para
as páginas certas, nenhum cartão órfão. Rodapé segue **3.478 caracteres**, com
`/privacy-policy/` e `/politica-de-cookies/` em caminho relativo.
Home **178.621 → 181.139 B** (+2.518), coerente com os 2.448 B de submenu novo.
**A 023 não entrou:** o override `rgb(26,26,26)` do botão do banner não está no CSS
servido — o botão segue azul, como estava.

Ressalva de copy (não é falha técnica): o rótulo do submenu é "Projeto" (singular),
o cartão diz "Projetos" e o `h1` é "Projeto de arquitetura e interiores".

---

## T-P05-001 · P-05: coletor do Painel Hermes — kickoff do projeto 🟡

**Brief:** `briefs/2026-11-24-p05-t001-kickoff-coletor.md`
**Dir:** `C:\MarlonScripts\5-Painel-Hermes` (criado 2026-11-24, vazio, antes do despacho)
**Executor:** OpenCode via `scripts/oc-brief.ps1`
**Gestor:** perfil `p05-painel` (era `p05-gestor`; renomeado em 24/11, commit `587f8f8`) — caderno em `DOCS/P-05-Painel-Hermes/GESTOR.md`

**Escopo:** repo do zero (`git init`, `AGENTS.md` + `DOCS/00`…`05`, `README.md`) e
**só o coletor**. Sem UI, sem agendador instalado, sem remote (GitHub bloqueado por
`Q-034`).

**O coletor entrega:** Hermes vivo/funcional (processo + heartbeat do `state.db`),
tokens/dia por perfil e por sessão do OpenCode lidos em modo somente leitura, cota do
OpenCode Go por três caminhos (CLI → endpoint com UA de navegador → `indisponivel`
com motivo), série append-only em `stats.jsonl`, saída 0 mesmo com cota indisponível.

**Critério de aceite (medido pelo gestor, não pelo relatório):** duas execuções
consecutivas saem 0; a segunda acrescenta **exatamente 1** linha na série; ≥2
registros reais; cota `indisponivel` ou número com fonte provada; `git grep -iE
"sk-|token|secret|password"` limpo; primeiro commit com autoria `P05-EXECUTOR`.

**Não autorizado:** cron do Hermes, serviço do Windows, porta pública, `git push`,
mexer em outro projeto, inventar cota.

**Resolução de escopo desta entrega:** `relatorio-semanal.py` e a UI são tarefas
posteriores (backlog do repo). O brief lista os dois na seção "Cadência" mas fecha o
escopo em "o coletor e nada além dele" — vale o escopo.

**Estado:** 🟢 **concluída em 2026-11-24 21:27**, medida pelo gestor na fonte.
Três commits `P05-EXECUTOR`, árvore limpa, 0 remotes. `python scripts/coletor.py`
duas vezes: exit 0 nas duas, série 5→6→7 (+1 por execução); de outro cwd também
(+1, exit 0). Contagem independente em `mode=ro` bate com o JSON: 336/31/7/2 sessões
por perfil, `conversa` sem `state.db` sai como `null`, `opencode.session_v2=193`.
Cota `indisponivel` com motivo técnico e sem percentual. `git grep` de segredo sem
valor real. Nenhuma tarefa agendada no Windows.

**Descoberta registrada em `DOCS/03` do projeto:** `opencode stats` mede token, não
cota; a cota vem de `opencode api GET /api/experimental/usage/limits`, hoje com
`data:null` porque nenhum workspace do OpenCode Console está conectado. A chave
`oc_…` do banco dá 401 — `indisponivel` é o dado correto, não falha do coletor.

**Próxima:** `T-P05-002` (agendador do Windows) — a UI virou `T-P05-003`.

---

## T-P05-002 · P-05: agendador do Windows — a série se preenche sozinha 🟢

**Brief:** `briefs/2026-11-25-p05-t002-agendador-serie.md`
**Dir:** `C:\MarlonScripts\5-Painel-Hermes`
**Executor:** OpenCode via `scripts/oc-brief.ps1`
**Gestor:** perfil `painel-p05` (M-010, 25/11) — caderno em `DOCS/P-05-Painel-Hermes/GESTOR.md`
**Ordem:** M-005 do Gerente (`DOCS/08-GERENTE/PARA-GESTORES.md`), em nome do Marlon —
é o pedido escrito que o `AGENTS.md` do projeto exigia para instalar o agendador.

**Escopo:** só o agendador. `scripts/instalar-agendador.ps1` registra de verdade a
coleta: python **absoluto** + `-WorkingDirectory` na raiz do repo, intervalo validado
em **5 a 15 min**, guarda `-IUnderstand`, `-Remover` e o desfazer escrito nos docs do
projeto. A UI saiu deste escopo e virou `T-P05-003`.

**Não autorizado:** serviço do Windows, cron do Hermes, porta pública, `git push`,
tocar em `scripts/coletor.py` ou em `dados/`, inventar cota, segredo em log ou commit.

**Critério de aceite (medido pelo gestor):** sem `-IUnderstand` sai 1 e não registra;
`-IntervaloMinutos 3` sai 2; `-IUnderstand` sai 0 e a tarefa aparece no `schtasks`;
`-Remover` desregistra; e **uma amostra nova** entra em `dados/stats.jsonl` sem o
gestor rodar o coletor à mão.

**Estado:** 🟢 **concluída em 2026-11-25 01:26**, medida na fonte.
Commit `e5046f4` (`P05-EXECUTOR <p05@2gestor.local>`, 8 arquivos, +397/−73), árvore
limpa, 0 remotes; `scripts/coletor.py` não foi tocado.
Tarefa **`\PainelHermes-Coletor`**: `Status: Pronto`, `Modo de Logon: Interativo
apenas`, `Executar como Usuário: Marlon`, ação
`…\Python311\python.exe "…\scripts\coletor.py"`, `Iniciar em:
C:\MarlonScripts\5-Painel-Hermes`, repetição **15 min**, `Último resultado: 0`,
última execução `01:25:46`, próxima `01:40:46`.
**Prova da série:** 11 → **12 linhas**; a 12ª (`2026-11-25T01:25:49-03:00`,
`dur_ms=1562`, `coletor 1.0.0 (python 3.11.9)`) foi gravada **3 s** depois do disparo
da tarefa, sem execução manual. E a **repetição** foi medida: às 01:40:50 entrou a
amostra 13, no horário previsto `01:40:46` — 15 min depois, sozinha.
Sequência medida pelo gestor: exit 1 (sem `-IUnderstand`), exit 2 (intervalo 3),
exit 0 (instalar, `MODO=INTERATIVO`), exit 0 (remover a sonda
`PainelHermes-SONDA-GESTOR` → `schtasks` passa a não achar); tarefa real intacta
depois do teste de remoção.

**Limitação registrada (não é falha):** S4U foi recusado com “Acesso negado” — a sessão
não é elevada. Em modo interativo a coleta **não roda com o usuário deslogado**; para
isso é preciso registrar elevado com `-LogonType S4U`. Efeito na UI: última coleta com
mais de ~20 min significa tarefa parada ou máquina deslogada, não ausência de uso.

**Pendência menor (resolvida na T-P05-003):** `DOCS/02-ARQUITETURA.md` do projeto ainda
listava os perfis com os nomes velhos (`p03-gestor`, `p05-gestor`, `conversa`) — hoje são
`p03-jessica` e `p05-painel`, e `conversa` existe no diretório de perfis, mas sem
`state.db` e sem papel neste workspace (corrigido em 25/11 02:04; ver `E-029`).

**Próxima:** `T-P05-003` (UI local `http://127.0.0.1:8787`, só lê a série) — entregue em
25/11 02:04; ver bloco abaixo.

---

## T-P05-003 · P-05: UI local + perfis da arquitetura + export diário da série 🟢

**Brief:** `briefs/2026-11-25-p05-t003-ui-local.md`
**Dir:** `C:\MarlonScripts\5-Painel-Hermes`
**Executor:** OpenCode via `scripts/oc-brief.ps1`
**Gestor:** perfil `painel-p05` (M-010, 25/11) — caderno em `DOCS/P-05-Painel-Hermes/GESTOR.md`
**Ordem:** M-007 do Gerente (`DOCS/08-GERENTE/PARA-GESTORES.md`) — autoriza a UI em
`127.0.0.1:8787`, a correção da lista de perfis em `DOCS/02-ARQUITETURA.md` do projeto
e o export diário de `dados/stats.jsonl` para `backups/` com a data no nome.

**Escopo:** `scripts/painel.py` (Python stdlib, escuta **só** em `127.0.0.1:8787`, lê
**só** `dados/stats.jsonl`, dashboard escuro com polling); correção dos nomes de perfil
no doc de arquitetura; export diário da série para `backups/` executado pelo coletor já
agendado (sem agendador novo, sem cron do Hermes).

**Não autorizado:** S4U, serviço do Windows, agendador novo, porta pública, `git push`,
`pip install`, UI lendo banco alheio, número de cota inventado, segredo em log/print/commit.

**Critério de aceite (medido pelo gestor):** `curl` em `http://127.0.0.1:8787/` devolve
**HTTP 200** e o número de amostras/última coleta bate com `wc -l`/`tail -1` de
`dados/stats.jsonl`; `netstat` mostra **127.0.0.1:8787**, nunca `0.0.0.0:8787`; backup do
dia existe em `backups/stats-AAAA-MM-DD.jsonl` e é prefixo exato da série; doc de perfis
corrigido; commit `P05-EXECUTOR` por caminho explícito.

**Estado:** 🟢 entregue em 2026-11-25 02:04 — commit `3ce9186` (`P05-EXECUTOR`), medido
pelo gestor às 02:12: `curl` em `/` e `/api/stats` **200**, `/nao-existe` 404, `POST` 405;
API `amostras=17` = `wc -l` e última `02:10:50` = `tail -1`; `netstat` só
`127.0.0.1:8787` (LAN `192.168.0.17:8787` e `[::1]:8787` recusam, exit 7); backup
`backups/stats-2026-11-25.jsonl` com 15 linhas, sha256 idêntico ao `head -15` da série;
tarefa agendada `PainelHermes-Coletor` rodou 02:10:47 com `LastTaskResult=0` e a UI
refletiu a 17ª amostra sem reiniciar. Detalhe e limites no caderno do gestor.

---

## T-P05-004 · P-05: gráficos das três janelas + cota oficial `INDISPONIVEL` ✅

**Brief:** `briefs/2026-11-25-p05-t004-graficos-tres-janelas.md`
**Dir:** `C:\MarlonScripts\5-Painel-Hermes`
**Executor:** OpenCode via `scripts/oc-brief.ps1`
**Gestor:** perfil `painel-p05` (M-010, 25/11) — caderno em `DOCS/P-05-Painel-Hermes/GESTOR.md`
**Ordem:** M-009 do Gerente (`DOCS/08-GERENTE/PARA-GESTORES.md`), em nome do Marlon,
prazo 25/11 — gráficos das janelas **5 h, 7 d e 30 d** com tokens **medidos localmente**;
cartão oficial do provedor **`INDISPONIVEL`** com motivo e ação; cartão do plano
US$ 10/mês sem inventar preço nem percentual.

**Escopo:** `scripts/coletor.py` (grava `dados/grafico.json` derivado + campos
`total`/`total_por_perfil` na amostra), `scripts/painel.py` (três SVG inline, dois
cartões novos, responsivo 1440/390), `.gitignore` (`dados/*.json`), docs do projeto
(`02-ARQUITETURA`, `04-TAREFAS` — backlog `T-P05-004` renumerado para `T-P05-005` — e
`05-BACKLOG`).

**Não autorizado:** API externa/credencial do Marlon, preço ou câmbio inventado,
percentual de cota estimado, dependência nova, CDN, porta/serviço/agendador novo,
`git push`, segredo em log/print/commit.

**Critério de aceite (medido pelo gestor):** `curl /` **200** com 3 SVGs
(`grafico-5h`, `grafico-7d`, `grafico-30d`), `INDISPONIVEL` e `US$ 10` presentes;
`POST` 405; `/scripts/painel.py` 404; totais de 30 d do `grafico.json` batem com
consulta independente nos bancos; print headless em **1440×900** e **390×844** sem
corte; commit `P05-EXECUTOR` por caminho explícito.

**Estado:** ✅ medida em 2026-11-25. Entrega `94b87f7` (`P05-EXECUTOR`, 08:47:47),
árvore limpa. Medição: `curl /` **200** (27.940 B) com 1× cada `grafico-5h`/`grafico-7d`/
`grafico-30d`, 1× `INDISPONIVEL`, 1× `US$ 10/mês`; `POST` **405**; `/scripts/painel.py`
**404**; `/api/stats` 200 (46 amostras); 0 recurso externo, 0 `fetch(`. CDP Edge:
1440×900 → 3 SVGs 1318×458, 31 textos de 27 px, overflow 0; 390×844 → 3 SVGs 340×118,
textos de 13 px, overflow 0. Números de 5 h batem com o delta das amostras (tolerância 0);
7 d/30 d diferem −0,87 % por duas sessões abertas no instante da amostra (fato medido,
mecanismo não confirmado). Sobraram **3 defeitos de rótulo em 390** → `T-P05-006`.

---

## T-P05-006 · P-05: rótulos de eixo sem colisão e sem corte em 390 px ✅

**Origem:** medição do gestor em 2026-11-25 sobre `94b87f7` (T-P05-004).
**Brief:** `briefs/2026-11-25-p05-t006-rotulos-eixo-390.md`, despachado 08:58.
**Escopo único:** (1) `grafico-5h` — "0" do eixo Y cruza "04:55" em 390 (5×6 px);
(2) `grafico-30d` — "25/11" 2 px além da borda direita do SVG em 390; (3)
`janelas.5h.inicio` deve ser o instante da amostra base (`03:55:49`, não `03:49:17`).
Nada mais muda; 1440 fica idêntico.

**Critério de aceite (medido pelo gestor):** em 390, CDP com **0** sobreposições de texto
e **0** textos fora do SVG; em 1440 os três SVGs continuam 1318×458 com 0 overflow;
`janelas.5h.inicio` = `coletado_em` da amostra base e soma dos buckets = totais da janela;
`py_compile` exit 0; `curl /` 200; commit `P05-EXECUTOR` por caminho explícito.

**Estado:** ✅ medida em 2026-11-25 09:07 sobre `b286467` (árvore limpa). CDP: em
**390×844** os três SVGs com **0 sobreposições de texto** (antes: 1 par de 5×6 px em
`grafico-5h`) e **0 textos fora do SVG** (antes: "25/11" 2 px além da borda em
`grafico-30d`); 28 textos de 13 px, `overflow` vazio. Em **1440×900** idêntico ao
aprovado: 3 SVGs 1318×458, 27 px, 0 overflow, 0 fora. `janelas.5h.inicio` passou a ser
a amostra-base (`05:10:49`) — mas essa correção **expôs** que a janela "5 h" cobre
3 h 50 (bug de corte por contagem) → `T-P05-007`.
Dois commits: `2b1b632` (escopo do brief) e `b286467`, este rotulado pelo executor como
`T-P05-005` para o ajuste do rótulo do topo — número já reservado no backlog ao
`relatorio-semanal.py`; o conteúdo está dentro do escopo da 006, a etiqueta é que saiu
trocada (registrado, não vale reescrever histórico).

---

## T-P05-007 · P-05: janela 5 h real, zero no eixo Y e fim dos cortes ✅

**Origem:** medição do gestor em 2026-11-25 sobre `b286467` (quatro defeitos, todos com
comando).
1. Eixo Y sem o rótulo `0` em todas as larguras (`painel.py:355-356` apagou o zero para
   resolver a colisão em 390 — workaround, não conserto).
2. Janela "5 h" com **3 h 50**: `coletor.py:833-836` corta para os últimos 20 *pares*
   de amostra; com coletas extras o span encolhe e um par descartado com token > 0
   sumiria do total (latente hoje, zero por sorte).
3. Em 1440 a `.rolagem` da tabela por perfil estoura **117 px** (409 contra 292) — único
   elemento cortado da página.
4. Cartão da cota com dump cru (`HTTP 401 … data=null`).

**Brief:** `briefs/2026-11-25-p05-t007-janela-5h-eixo-zero-e-cortes.md`, despachado
09:16.

**Critério de aceite (medido pelo gestor):** `len(fluxo_5h)==20`, span ≥ 4 h 45,
soma dos buckets = janela; 1440 com **0** elementos cortados; 390 com 0 sobreposições e
o `0` presente; `curl /` 200; `py_compile` exit 0; servidor reiniciado com pid novo;
commit `P05-EXECUTOR`.

**Estado:** ✅ medida em 2026-11-25 09:33 sobre `67c4bb2` (`P05-EXECUTOR`, árvore
limpa, servidor pid 53564). Dados (`dados/grafico.json`, amostra 09:26:01): **20
buckets**, `04:30 → 09:15`, `inicio=04:25:49` (12 s antes do corte de 5 h) e
`fim=09:26:01` → **span 5,00 h** (antes: 3,84 h); soma dos buckets = janela em
input/output/cache (`2.276.832 / 212.022 / 22.226.048`); 14 fatias zeradas (madrugada
sem uso). Eixo Y: `<text>0</text>` presente nos três SVGs (1 cada) — antes não existia.
Em 1440: **0 elementos cortados** (antes: `.rolagem` +117 px), 3 SVGs 1318×458, 0
sobreposições, 0 textos fora. Em 390: 31 textos de 13 px, 0 sobreposições, 0 fora,
0 cortados. `curl /` 200 (28.653 B); `py_compile` exit 0. Cota: selo
`OFICIAL · INDISPONIVEL`, motivo em frase e detalhe técnico em `<details>` fechado —
sem chamada ao provedor (0 `src`/`href` externo, 1 `fetch('/api/stats')` de polling
local). Revisão visual independente: **aceitável com ressalva** — sobra a grade de 1440
(linha 2 com `c-opencode` sozinho, 1.026 px vazios) → `T-P05-008`.

---

## T-P05-008 · P-05: equilíbrio da grade em 1440 ✅

**Origem:** medição CDP do gestor em 2026-11-25 (1440×900, container 1.352 px, 4
colunas): `c-opencode` sozinho na segunda linha (1.026 px vazios) e `c-plano` +
`c-oficial` com 700 px vazios na linha seguinte.

**Brief:** `briefs/2026-11-25-p05-t008-grade-1440.md`, despachado 09:36. Escopo de uma
regra: `#c-opencode { grid-column: span 2 }` no `@media (min-width: 1200px)`; mobile
intocado.

**Critério de aceite:** em 1440 `c-opencode` ≥ 650 px e `c-plano`/`c-oficial` na mesma
`y`; em 390 geometria preservada (0 sobreposições, 0 fora, 0 cortados); `curl` 200;
`py_compile` 0; servidor reiniciado; commit `T-P05-008`.

**Estado:** ✅ medido pelo gestor em 2026-11-25 10:36, com
`python scripts/medir-cdp.py http://127.0.0.1:8787/ 1440 900` (1 navegador):
`main.grade` = `326px 326px 326px 326px`, gap 16 px; `#c-opencode` **668 px** de largura
= 2 colunas + gap (antes: 326 px sozinho na linha); `#c-plano` e `#c-oficial` na **mesma
`y` = 491**, ambos 326×352; `scrollWidth` 1.425 ≤ 1.440 (sem overflow horizontal);
0 filhos fora do cartão oficial. Print:
`C:\Users\Marlon\AppData\Local\hermes\profiles\painel-p05\cache\scratch\p05-1440-t008-t010.png`.

---

## T-P05-009 · P-05: autostart do painel ✅ (com correção em T-P05-011)

**Origem:** item 3 da M-015 do Gerente — o painel tem de voltar sozinho no boot e
depois de uma queda, sem navegador e sem console.

**Brief:** `briefs/2026-11-25-p05-t009-autostart-painel.md`, despachado 10:33.
Escopo: supervisor `scripts/garantir_painel.py` (idempotente: se `GET /` responde 200,
sai 0 sem subir segundo processo; senão trava, sobe `pythonw.exe scripts/painel.py`
destacado e confirma em até 20 s) + instalador `scripts/instalar-painel-auto.ps1`
(tarefa `PainelHermes-Painel`, `-IUnderstand`, `-IntervaloMinutos 5`, `-Remover`).

**Primeira medição do gestor (10:39–10:45) reprovou:** matei o PID 13348 e esperei
6 min em poll de 15 s — `http=000` nas 24 leituras, nenhuma linha nova no
`logs/painel-auto.log`. `Get-ScheduledTaskInfo` mostrava `NextRunTime` **vazio** e
`LastTaskResult 267011` (0x41303, "nunca executou"). Causa: a repetição de 5 min estava
pendurada num gatilho **AtLogOn**, que fica ancorado no evento de logon — sem logon
desde o registro, não existe próxima execução. O que o executor provou foi
`Start-ScheduledTask`, que é disparo manual.

**Correção:** T-P05-011 (abaixo). **Aceite final medido pelo gestor (10:52–10:55):**
matei o PID 8016 às 10:52:27 → `http=000` até 10:55:16 → **200 às 10:55:31**, PID novo
**23716**, `netstat` `127.0.0.1:8787 LISTENING 23716`, log
`2026-11-25T10:55:19 inicio pid=23716 ok=sim`, Agendador `LastRunTime 10:55:15`,
`LastTaskResult 0`, `NextRunTime 11:00:14`. Nenhum navegador aberto pela tarefa
(`Get-Process msedge,chrome,firefox` vazio).

**Limite declarado:** a tarefa é `InteractiveToken` — com o Marlon deslogado ela não
roda (nem logon, nem relógio). O gatilho de relógio tem duração `P3650D` (~10 anos)
porque o Agendador recusa `TimeSpan.MaxValue`; o AtLogOn continua valendo depois disso.

---

## T-P05-010 · P-05: cota oficial ao vivo do OpenCode Go (M-013) ✅

**Origem:** M-013 do Gerente (`DOCS/08-GERENTE/API-USAGE-OPENCODE-GO.md`). O cartão
oficial mostrava `INDISPONIVEL` desde a T-P05-004 porque o coletor batia em rotas mortas
(`/api/experimental/usage/limits` → 401/404) e a rota do CLI devolvia `data=null`.

**Brief:** `briefs/2026-11-25-p05-t010-cota-oficial-ao-vivo.md`, despachado 10:29.
Escopo: `medir_cota_oficial()` lendo `GET https://opencode.ai/zen/go/v1/usage` com
`OPENCODE_GO_API_KEY` do `.env` do Hermes (lida sem imprimir), chave nova `cota_oficial`
em `stats.jsonl`, bloco `oficial` do `grafico.json` derivado dela, e o cartão mostrando
as três janelas. Legado (`medir_cota`, chave `cota`) intocado.

**Medição do gestor (independente do relatório):**
- `python scripts/coletor.py` **duas vezes** → `cota oficial: 5h 10% | semanal 21% |
  mensal 37% (lida 10:30)` nas duas; as duas últimas amostras de `stats.jsonl` com
  `cota_oficial.status = "disponivel"` e os três percentuais.
- Falha testada por mim: `OPENCODE_GO_API_KEY=chave_invalida_de_teste python
  scripts/coletor.py` → `cota oficial: indisponivel | motivo: chave inválida ou revogada
  (HTTP 401)`, gravado como motivo, **sem zero**. Rodada seguinte volta a `disponivel`.
- Cartão servido (`curl 127.0.0.1:8787/`, 200): `OFICIAL · AO VIVO`, `5 horas 10% renova
  25/11 13:03`, `Semanal 21% renova 29/11 21:00`, `Mensal 37% renova 12/12 21:45`,
  nota `percentual do plano oficial, lido às 10:30 — não é o consumo de tokens medido
  aqui`, e o endpoint em `<details>`.
- CDP 1440 e 390 (2 lançamentos): cartão 326×352 em 1440 e 366×219 em 390, sem overflow
  horizontal nem vertical, 0 filhos fora; valores `10% / 21% / 37%`.
- `git grep -nE "oc_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}"` → nada; `git ls-files` sem
  `.env`, `auth.json`, `*.db`, `dados/`.

**Commit:** `555d175 T-P05-010: cota oficial ao vivo do OpenCode Go (3 janelas, erro como motivo)`.

**Comportamento conhecido:** se a leitura mais nova falhar, o cartão mantém a **última
leitura válida** e mostra a hora dela (`lido às HH:MM`) — não vira `INDISPONIVEL` por
uma falha isolada. O motivo da falha fica na amostra do `stats.jsonl`.

---

## T-P05-011 · P-05: repetição por relógio no autostart ✅

**Origem:** reprovação da T-P05-009 na medição do gestor.

**Brief:** `briefs/2026-11-25-p05-t011-repeticao-autostart.md`, despachado 10:47.
Escopo: segundo gatilho ancorado no relógio (`MSFT_TaskTimeTrigger`, início no registro,
`Repetition.Interval = PT5M`, duração `P3650D`), mantendo o AtLogOn; e **portão no
instalador** — `exit 5` se `NextRunTime` ficar vazio ou longe demais, para não terminar
"sucesso" com tarefa que nunca roda.

**Medição do gestor:** `Get-ScheduledTask` com **2 gatilhos** — `MSFT_TaskLogonTrigger`
(delay `PT30S`, rep `PT5M`) e `MSFT_TaskTimeTrigger` (start `2026-11-25T10:50:14-03:00`,
rep `PT5M`, dur `P3650D`); `NextRunTime 10:55:14` preenchido; teste do relógio passou
(ver T-P05-009). Instalador idempotente (2ª instalação exit 0, sem duplicar) e
`-Remover` remove de fato.

**Commit:** `9dcdbe8 T-P05-011: repetição por relógio no autostart (portão de NextRunTime + prova real)`.

---

## T-P03-025 · título das páginas internas atrás do header fixo ✅

**Origem:** print do Marlon em 24/11 21:05 (**/gestao-de-obra/**) + brief do Gerente
`briefs/2026-11-24-p03-t025-titulo-atras-do-header.md`.
**Dono:** GESTOR-P03 decide e mede; OpenCode escreve.
**Escopo único:** espaçamento vertical do topo das páginas internas — **uma** regra na
seção 11 de `jessica-haguiwara-child/style.css`. Nada de copy, home, menu, plugins.

**Critério de aceite:** (1) `node scripts/validate-theme.mjs` limpo;
(2) `node scripts/deploy-theme.mjs --dry-run` exit 0, divergentes explicados;
(3) publicado com `style.css?ver=1.3.10` e a regra nova presente no CSS **servido**;
(4) prova visual headless de `/gestao-de-obra/` em 1440×900 e 390×844 com
`deviceScaleFactor` **1**, `<h1>` inteiro abaixo do header com ≥16 px de folga;
(5) as 5 URLs em 200 com bytes registrados antes/depois;
(6) home inalterada (rodapé 3.498 B UTF-8, md5 `d0a615c449b20f2f3fb403056b5a1884`);
(7) rollback escrito: versão 1.3.9 + commit `a2394e0`.

**Medição de abertura (gestor, 24/11 22:xx, Chrome/131, sem query string, 2 leituras):**
`/` 200 **181.138 B**; `/consultoria/` 149.338; `/projetos/` 149.167;
`/gestao-de-obra/` 149.132; `/chave-na-mao/` 149.054 — duas leituras idênticas.
Header `position: fixed`, **80 px** @1440 e **64 px** @390. Primeiro grupo do `<main>`
com `padding-top` **32 px** @1440 e **24 px** @390 (o brief dizia 32 no mobile: é 24).
`<h1>` em `top 32` @1440 → **48 px cobertos**; `top 24` @390 → **40 px cobertos**.
Fonte do `h1`: 64 px @1440 / 40 px @390 (Marcellus).

**Achado que condiciona o ajuste:** a home **também** é `body.page` (classe
`page-template-no-title`, `page-id-38`); as internas usam `page-template-page-with-title`.
Regra em `body.page` + `<main>` sem escopo acerta a home — o escopo tem de ser
`page-template-page-with-title` ou `:has(.wp-block-post-title)`.

**Nota de medição:** a home carrega `<!-- WP Fastest Cache file was created in … -->`
no fim do HTML; esse comentário muda a cada geração de cache e sozinho explica a
diferença de md5/tamanho entre medições (181.138 B agora × 181.139 B na T-P03-024).
O md5 normalizado (comentário removido) é a base de comparação: `/` =
`94cec06703284bafe92293375f640b53`.

**Fechamento (Gerente, 25/11):** 1.3.10 no ar. Confirmado por mim na fonte pública:
`https://jessicahaguiwara.arq.br/wp-content/themes/jessica-haguiwara-child/style.css`
serve `Version: 1.3.10`. A prova de layout (h1 abaixo do header, folga ≥16 px @1440 e @390)
está no relatório da tarefa.

---

## T-P03-026 · revisão editorial das 4 páginas de serviço (Q-033) ✅

**Origem:** M-004 do Gerente (`DOCS/08-GERENTE/PARA-GESTORES.md`) — aplicar **10 das 11** propostas
da revisão de Q-033 (`DOCS/P-03-Jessica-Haguiwara/REVISAO-EDITORIAL-2026-11-24.md`). P2 vetada pelo
dono do projeto.

**Brief:** `briefs/2026-11-25-p03-t026-revisao-editorial-4-paginas.md`.

**O que é:** 10 trocas de texto no `post_content` de 4 páginas — 226 `/consultoria/` (C1, C2, C3, C4),
227 `/projetos/` (P1), 228 `/gestao-de-obra/` (G1, G2), 229 `/chave-na-mao/` (M1, M2, M3) — via MCP
`wp_replace_in_post` (`field: post_content`, `regex: false`, `max_replacements: 1`). C3 é a única
estrutural: parágrafo → `wp:list` de 3 itens. Nada de tema, nada de SEO, nada de deploy: a copy vive
no banco.

**Baseline do gestor (25/11, Chrome/131, sem query string, 2 leituras idênticas por URL):**
`/consultoria/` 200 **149.346 B** · `/projetos/` 149.175 · `/gestao-de-obra/` 149.140 ·
`/chave-na-mao/` 149.062. As 11 citações ANTES conferem **1× cada** dentro do `entry-content`.
`style.css?ver=1.3.10` no ar (T-P03-025 fechada).

**Armadilha medida que muda o aceite:** a frase ANTES do M1 é também o `og:description` da
`/chave-na-mao/`. Depois da troca, ela continua **1× na meta** (Yoast, fora de escopo) e tem de zerar
no corpo — contar ocorrência no HTML inteiro daria falso negativo.

**CA:** 10 chamadas com `replacements_count: 1` e delta compatível; releitura do cru com 10 DEPOIS
1× e 10 ANTES 0×; P2 intacta; C3 como `<ul class="wp-block-list">` de 3 `<li>` irmã do H2 (não dentro
de `<p>`); purge do WPFC; 4 URLs 200 com contagem certa no HTML público; `git status` do repo do
projeto igual antes/depois.

**Execução (25/11, OpenCode):** 10 chamadas `wp_replace_in_post`, todas com
`replacements_count: 1`; deltas medidos batem com os previstos (C1 +26, C2 −3, C3 +176
— molde real com aspas, C4 −3, P1 +4, G1 −48, G2 +31, M1 −2, M2 −4, M3 +1, em bytes).
Purge do WPFC: `cache_all_html_restantes: 0`. Nenhum arquivo do repo do projeto alterado.

**Medição do gestor (25/11, Chrome/131, sem query string, 2 leituras idênticas/URL):**

| página | status | bytes | md5 | entry-content |
|---|---|---|---|---|
| `/consultoria/` | 200 | 149.392 | `6bbd90dfd1c266e32bc1aa94c8ba1ffc` | C1/C2/C4 novos 1×, velhos 0×; C3 `<ul>` 3 `<li>` |
| `/projetos/` | 200 | 149.300 | `e8532940679e0cfcd2a0d54a383aba0e` | P1 novo 1×; **P2 intacta 1×** |
| `/gestao-de-obra/` | 200 | 149.244 | `6dfc674cce34d1218b06f88c97462eae` | G1/G2 novos 1×, velhos 0× |
| `/chave-na-mao/` | 200 | 149.178 | `e7a75bf37c1a54d715973f93b9b9a6dc` | M1/M2/M3 novos 1×; M1 velho **0× no corpo, 1× na meta** |

Diff do texto do `<body>` inteiro antes × depois: exatamente as 10 linhas trocadas, nada
mais (`<title>`, canonical, `og:title`, `og:description` idênticos). CTA: 226 = "Fale
sobre o seu caso"; 227/228/229 seguem "Fale sobre o seu projeto". `style.css` = 1.3.10.

**Não testado:** renderização visual/mobile (mesma classe da lista que já existia) e
validade do bloco no editor Gutenberg. **Risco aberto:** `og:description` da
`/chave-na-mao/` ainda com a frase antiga do M1 (Yoast não grava por MCP).

---

## T-P03-027 · o CTA final das 4 páginas vira botão, com ≥32px de ar embaixo 🟢

**Origem:** M-008 do Gerente (`DOCS/08-GERENTE/PARA-GESTORES.md`) — pedido do Marlon: o link de
WhatsApp no fim das 4 páginas de serviço "não tem margem nenhuma embaixo, está colado com a caixa
de baixo". **Brief:** `briefs/2026-11-25-p03-t027-cta-final-botao.md`, despachado em 25/11.

**O que é:** troca de markup no `post_content` das 4 páginas (226, 227, 228, 229): o `wp:paragraph`
final com o link do WhatsApp sai e entram `wp:buttons` > `wp:button` (botão nativo do tema, oliva,
raio pill — o `theme.json` já estiliza) + `wp:spacer` de 32px. Texto e `href` byte a byte. **Sem
tema, sem CSS, sem deploy** — a copy e a estrutura vivem no banco.

**Medição de abertura (gestor, 25/11 08:10–08:13, Edge headless/CDP, dpr 1, 1440×900 e 390×844,
8 combinações):** o último filho do `.entry-content` é `<p class="wp-block-paragraph">` com
`margin-bottom: 0px`; o topo do `<footer class="jhw-footer--v2">` coincide com a base do parágrafo —
**vão = 0 px nas 8 combinações**. Nenhuma das 4 tem `.wp-block-button__link` no `entry-content`.
Baseline HTML (Chrome/131, sem query string, 2 leituras): `/consultoria/` 149.392 B
(`6bbd90dfd1c266e32bc1aa94c8ba1ffc`), `/projetos/` 149.300 (`e8532940679e0cfcd2a0d54a383aba0e`),
`/gestao-de-obra/` 149.244 (`6dfc674cce34d1218b06f88c97462eae`), `/chave-na-mao/` 149.178
(`e7a75bf37c1a54d715973f93b9b9a6dc`). Prints ANTES: `cache/scratch/t027/antes-*-{1440,390}.png`.

**CA:** 4 releituras cruas com `status=publish`; 1 `.wp-block-button__link` no `entry-content` de
cada URL pública, texto e href idênticos (o `<a>` só muda pela classe); vão base-do-botão → topo do
footer **≥32 px** em 1440 e 390; `scrollWidth == 390`; 4 URLs 200; purge WPFC com
`cache_all_html_restantes: 0`. Item Q-037: **uma** tentativa de `wp_update_post_meta`
(`_yoast_wpseo_metadesc` na 229) — se voltar `ignored_keys`, registrar e parar.

**Estado:** 🟢 **entregue e medido pelo gestor em 25/11** — feito pelo OpenCode por MCP
(`wp_get_cpt_item` → `wp_update_cpt_item`, 4 páginas), purge WPFC com
`cache_all_html_restantes: 0`.

**Medição (gestor, 25/11 08:26–08:36).** HTML: UA Chrome/131, sem query string, **duas
leituras idênticas** por URL; layout: Edge headless/CDP, dpr 1, 1440×900 e 390×844,
8 combinações.

| Página | HTTP | Bytes (antes → depois) | botão/spacer no `entry-content` | vão botão → rodapé |
|---|---|---|---|---|
| `/consultoria/` | 200 | 149.392 → **149.768** (+376) | 1 / 1 · 0 parágrafo antigo | **96 px** @1440 · **72 px** @390 |
| `/projetos/` | 200 | 149.300 → **149.676** (+376) | 1 / 1 · 0 | **96** · **72** |
| `/gestao-de-obra/` | 200 | 149.244 → **149.620** (+376) | 1 / 1 · 0 | **96** · **72** |
| `/chave-na-mao/` | 200 | 149.178 → **149.554** (+376) | 1 / 1 · 0 | **96** · **72** |

Antes o vão era **0 px** nas 8 combinações. Os +376 B são os mesmos nas 4 páginas: é a
mesma troca de bloco. Texto e `href` **byte a byte** iguais (o `<a>` só ganhou
`class="wp-block-button__link wp-element-button"`). Botão: oliva `#4F5B43`, texto branco,
pill, padding 12/28, **58 px** de altura @1440 e **49,09 px** @390; largura 272,17 / 297,88
@1440 e 212,52 / 231,08 @390 — **não** fica pesado no mobile. Sem overflow horizontal
(`scrollWidth` 1440 / 390).

**Print:** `DOCS/P-03-Jessica-Haguiwara/evidencias/t027/print-<slug>-{1440,390}.png`
(8 PNGs recortados), conferidos **pixel a pixel** — a faixa oliva do botão termina
exatamente 96/72 px acima da faixa marrom do rodapé nos 8. JSON da medição:
`evidencias/t027/verify-cta.json` e `print-shots.json`.

**Q-037:** `wp_update_post_meta` (`_yoast_wpseo_metadesc`, 229) → `ignored_keys`, uma
tentativa, parei. No ar, `og:description` da /chave-na-mao/ segue com a frase antiga
(limite da ferramenta, não regressão).

**Não testado:** validade do bloco no editor Gutenberg (não abri o wp-admin) e leitor de
tela; a classe do botão é a nativa do tema, já usada em outras páginas.

## T-P03-028 · M-011 A: rótulo do submenu `Projeto` → `Projetos`, sem tocar no `h1` ✅

**Origem:** M-011 parte A (`DOCS/08-GERENTE/PARA-GESTORES.md`), que fecha a **Q-035**
com a alternativa **(a)**. **Brief:** `briefs/2026-11-25-p03-t028-submenu-projetos.md`,
despachado em 25/11 via `scripts/oc-brief.ps1`.

**O que é:** o menu não vive no tema: é `wp_navigation` **ID 6** no banco. Troca de
**1 byte** no rótulo do item; `href` e `h1` da página não mudam. Sem deploy, sem CSS.

**CA:** pré-contagem `1 /projetos/`, `1 "label":"Projeto"`, `0 "Projetos"`; depois da
edição, `relido_igual_ao_enviado: true` e delta **+1 byte**; purge WPFC; 2 leituras
públicas iguais.

**Estado:** 🟢 **entregue e medido pelo gestor em 25/11.** Executor: `wp_navigation` 6,
`Projeto` → `Projetos`, +1 byte, `cache_all_html_restantes: 0`, purge **204**. Repo do
projeto **sem commit novo** por esta tarefa (o menu é banco; `git status` igual).

**Medição (gestor, `curl` UA Chrome/131, URL limpa, 2 leituras):** md5 dos 7 rótulos
**`105a167c248f7ffc1782000bf261e848`** nas duas; submenu com `Consultoria`, **`Projetos`**,
`Gestão de Obra`, `Chave na Mão`; `h1` de `/projetos/` = `Projeto de arquitetura e
interiores` (**intocado**, como a M-011 exigia).

## T-P03-030 · M-011 B: auditoria de prontidão para deploy oficial + Google Ads ✅

**Origem:** M-011 parte B. **Entrega:** `DOCS/P-03-Jessica-Haguiwara/AUDITORIA-PRONTIDAO-2026-11-25.md`.

**Como foi medido:** HTML servido (UA Chrome/131, sem query string, sem `no-cache`) e
navegador **só** por `scripts/medir-cdp.py` (M-014), uma página por vez (E-032),
`--throttle 4g --wait 15`. Home medida **5×** no dia: CLS 0,244 em todas.

**Veredito:** **deploy oficial liberado**; **Google Ads BLOQUEIA** por 4 itens:
1. **conversão inexistente** — 0 tag `AW-`, 0 `gtag("event")`, `/obrigado/` 200 mas
   **0 link** na home;
2. **consentimento não bloqueia** — `_ga`, `_ga_NGGYW0ZYHP`, `__hstc`, `hubspotutk`,
   `__hssc`, `__hssrc` gravados em navegador limpo **sem clique**; 0 `gtag('consent'`;
3. **placeholder legal no ar** — `/privacy-policy/`: `Registro profissional: CAU/A nº
   [INSERIR REGISTRO]`;
4. **LCP mobile** — home @390/4G **7.496–8.172 ms** (`DIV.jhw-hero__bg`, JPEG 131,3 KB
   como `background-image`), limite bom ≤2.500.

**Outros números medidos:** `/contato/` **404** (corpo 148.270 B, noindex); meta
description em **1 de 8** páginas; `/obrigado/` `index, follow`; `/privacy-policy/`
**0 `h1`**; CLS home **0,244** (0,099 hero + 0,145 QLWAP); TBT 112–396 ms; INP **16 ms**;
home **846,5–850,0 KB**; `/consultoria/` 298,1 KB, LCP 2.316 ms; `/projetos/` LCP
7.672 ms (`DIV.cmplz-message`).

**nao_testado:** envio real do formulário (não criei lead na base da cliente); resposta
humana no WhatsApp; conversão em campo (só laboratório).

**Estado:** 🟢 entregue. Próximas tarefas propostas: T-031 consentimento, T-032
conversão, T-033 hero, T-034 lote de SEO, T-035 CAU.

## T-P03-029 · M-006 item 2: dois aprendizados de MCP no `DOCS/IA` do projeto ✅

**Origem:** M-006 item 2 (`08-GERENTE/PARA-GESTORES.md`) — autoriza o OpenCode a
registrar 2 aprendizados no `DOCS/IA` do **projeto**. **Brief:**
`briefs/2026-11-25-p03-t029-docs-ia-aprendizados.md`.

**O que é:** duas seções de documentação, sem código: **§37** `wp_replace_in_post` exige
o molde HTML **cru com aspas duplas** (`<ul class="wp-block-list">`; variante com aspas
simples devolve `replacements_count: 0` sem erro) e **§38** o marcador de **46 bytes**
do WP Fastest Cache faz byte/md5 da **página inteira** oscilar (comparar bloco
`entry-content` ou normalizar).

**Estado:** 🟢 **entregue e verificado pelo gestor em 25/11.** Commit do executor
**`b8cc298`**, `DOCS/IA/aprendizados-mcp-wordpress.md` **+50 linhas**, nenhum outro
arquivo (`git show --stat`). Cabeçalhos no arquivo: `## 37.` e `## 38.`, arquivo com
1.858 linhas. Sem MCP, sem deploy, sem purge.

---

## T-P03-031 · M-016 B: texto de WhatsApp próprio em cada página de serviço ✅

**Origem:** M-016 parte B. **Brief:** `briefs/2026-11-25-p03-t031-whatsapp-por-pagina.md`.
**Escopo:** só o `text=` do link de WhatsApp dentro do `post_content` das 4 páginas
(226 `/consultoria/`, 227 `/projetos/`, 228 `/gestao-de-obra/`, 229 `/chave-na-mao/`),
via MCP `wp_replace_in_post`. Header/rodapé mantêm o texto genérico antigo — fora do
escopo por instrução.

**Medido antes (25/11, leitura MCP):** exatamente **1** ocorrência do encoded antigo
em cada `post_content` (2.761 / 2.596 / 2.529 / 2.460 caracteres), e **nenhum** outro
valor de `text=` nas 4 páginas. Serve de prova de que a busca do brief é exata.

**Medido depois (25/11, por mim):** `wp_get_cpt_item` (226–229): **0** antigo, **1**
novo próprio e **0** de outra página em cada `post_content`. HTML servido, UA
Chrome/131, sem query string, 2 leituras idênticas por URL: `/consultoria/` **200**
149.741 B `8637a765…` · `/projetos/` **200** 149.709 B `0bc4ac42…` ·
`/gestao-de-obra/` **200** 149.632 B `12153f7a…` · `/chave-na-mao/` **200**
149.598 B `6072af38…`. Na fatia `entry-content` → `</main>`: **0 antigo, 1 novo
próprio, 0 de outra página**; href segue `api.whatsapp.com` com
`phone=5511983236422` e o rótulo do botão inalterado. O **+45 B** de `/projetos/`
sobre a tabela é o marcador do WPFC (§38, **46 B**) que a página ganhou desde o
baseline: 149.709 − 46 = 149.663, **−1 B** do esperado. `/consultoria/` também deu
**−1 B**; as outras duas bateram exatos. Rodapé continua com o texto genérico
antigo (2× por página) — fora de escopo por instrução. Repo do projeto **sem
commit desta tarefa** (nenhum arquivo tocado; `git status` limpo fora do
`DEPOIMENTOS - PROXY.md` pré-existente).

**Estado:** ✅ feita e medida (25/11).

## T-P03-032 · M-016 A: 404 personalizada no child theme (arquivo, termina no dry-run) 🟢

**Origem:** M-016 parte A. **Brief:** `briefs/2026-11-25-p03-t032-404-personalizada.md`.
**Escopo:** criar `jessica-haguiwara-child/templates/404.html` (template de bloco:
header + faixa de título tertiary + h1 + copy + 4 links de serviço + botão WhatsApp +
footer), bump 1.3.10 → 1.3.11 em `style.css`/`functions.php`. **Sem CSS novo** e sem
deploy real — a publicação é do gestor.

**Verificado antes:** `404.php` não resolve neste tema (block template do pai vence);
a pasta `templates/` do child **não existia** em produção e foi criada pelo gestor em
25/11 pela API 2 (`Fileman::mkdir`) — UAPI não tem mkdir/rmdir/unlink. Pasta já no ar,
vazia. `parts/header.html` e `parts/footer.html` presentes no child.

**Executor:** OpenCode, commit `1713758` (3 arquivos, +57/−2: `templates/404.html` novo,
`style.css` e `functions.php` com a versão).

**Medido antes (por mim, antes do deploy):** sonda
`/uma-url-que-nao-existe-p03-m016/` → HTTP **404** real, **148.270 B**, md5
`6f9a53726b8c7bad799d59a325379e87`, h1 **`Page Not Found`** (inglês, tema pai), parágrafo
em inglês + **formulário de busca**, **0 links** dentro do `main`, 2 links de WhatsApp na
página (rodapé), `noindex` presente, `lang="pt-BR"`.

**Backup antes do deploy (obrigatório):** `backups/theme-1.3.10-before-1.3.11/` com os 11
arquivos do commit `1713758^` (`git archive`), `BACKUP.md` com sha256 de cada um e o passo a
passo do rollback. Conferência contra o servidor por UAPI `Fileman/get_file_content`:
`style.css` e `functions.php` line-a-line **0 linhas diferentes** do backup — o backup é
fiel ao que estava no ar.

**Deploy (25/11):** `node scripts/deploy-theme.mjs` → 3 arquivos enviados
(`functions.php`, `style.css`, `templates/404.html`), verificação SHA256 pela URL pública
**12/12 PASS**; purge por `scripts/diagnostics/purge-wpfc-once.mjs` (arquivo de uso único
apagado, 404 confirmado); `validate-theme.mjs --record` → release.json **1.3.11**, 12
arquivos, `templates/404.html` incluído; dry-run final **12 iguais, 0 divergentes,
0 novos, 0 órfãos**.

**Medido depois (por mim, HTML servido, UA Chrome/131, sem query string, 2 leituras
idênticas):** sonda → HTTP **404** real, **146.096 B**, md5 `0d8e5df7c2f4707fe9d2581eeaad9f12`,
`text/html; charset=UTF-8`; h1 **`Página não encontrada`**; **4** links de serviço no `main`
(`/consultoria/`, `/projetos/`, `/gestao-de-obra/`, `/chave-na-mao/`); **1** CTA de WhatsApp no
`main` (texto genérico, `phone=5511983236422`); **0** `<form>` e **0** `type="search"`;
`noindex`; header de bloco e `<footer>` presentes; **3** links de WhatsApp na página inteira
(CTA + rodapé ×2); `lang="pt-BR"`. Segunda URL de sonda `/?p=999999` → **404** também.
Geometria por CDP (`medir-cdp.py`, 2 lançamentos): **1440×900** h1 em 104–141 px, faixa
tertiary `rgb(237,227,214)` até 173 px, `scrollW` = `innerW` = 1425, botão "Fale sobre o seu
projeto →"; **390×844** h1 em 104–130 px, barra do header 64 px, `scrollW` = `innerW` = 390,
botão 231 px, altura do documento 1372 px. Prints em
`AppData/Local/hermes/profiles/jessica-p03/cache/scratch/p03-m016/cdp/404-1440.png` e
`404-390.png`.

**Não testado:** 404 em navegador com JS desligado; leitor de tela.

**Estado:** ✅ feita, publicada e medida (25/11).

---

## T-P03-033 · M-020: texto único do WhatsApp no rodapé e na 404 ✅

**Origem:** M-020 do Gerente (25/11 17:10, depois de aceitar a T-P03-031). **Brief:**
`briefs/2026-11-25-p03-t033-whatsapp-rodape-global.md`. **Executor:** OpenCode, commit
`578b4b9` (4 arquivos, +5/−5).

**Escopo:** só o `text=` de 3 links — `parts/footer.html` **linha 16** (botão
`jhw-footer-button`) e **linha 57** (link do título da coluna de contato), mais
`templates/404.html` linha 46 (botão da 404, incluído por mim para o site não se
contradizer na página de erro). Texto: `Olá! Quero conversar sobre o meu projeto.`
(`Ol%C3%A1!%20Quero%20conversar%20sobre%20o%20meu%20projeto`), `phone=5511983236422`
intacto. Bump 1.3.11 → **1.3.12**.

**Medido antes (por mim, 2 leituras idênticas por URL, HTML inteiro):**

| URL | status | bytes | antigo | universal | próprio |
|---|---|---|---|---|---|
| `/consultoria/` | 200 | 149.602 | **2** | 0 | 1 |
| `/projetos/` | 200 | 149.526 | **2** | 0 | 1 |
| `/gestao-de-obra/` | 200 | 149.444 | **2** | 0 | 1 |
| `/chave-na-mao/` | 200 | 149.417 | **2** | 0 | 1 |
| sonda de 404 | 404 | 145.983 | **3** | 0 | — |

**Backup antes do deploy:** `backups/theme-1.3.11-antes-1.3.12/` (12 arquivos de
`578b4b9^` + `BACKUP.md` com sha256 e rollback).

**Deploy (25/11):** `deploy-theme.mjs` → 4 arquivos, `todos os arquivos conferem`;
purge de uso único (arquivo apagado, 404 confirmado); `validate-theme.mjs --record` →
release.json **1.3.12**; dry-run final **12 iguais, 0 divergentes, 0 novos, 0 órfãos**.

**Medido depois (por mim, mesmas 5 URLs, 2 leituras idênticas):**

| URL | status | bytes | antigo | universal | próprio | links wa |
|---|---|---|---|---|---|---|
| `/consultoria/` | 200 | 149.544 | **0** | **2** | 1 | 3 |
| `/projetos/` | 200 | 149.468 | **0** | **2** | 1 | 3 |
| `/gestao-de-obra/` | 200 | 149.386 | **0** | **2** | 1 | 3 |
| `/chave-na-mao/` | 200 | 149.359 | **0** | **2** | 1 | 3 |
| sonda de 404 | 404 | 145.830 | **0** | **3** | — | 3 |

Zero ocorrências do texto antigo nos **links** (`href`/`text=`) das 5 URLs, inclusive rodapé.
O `%0A` que os dois links do rodapé traziam no fim saiu junto com o texto antigo (o brief
especificava o link sem ele); efeito visível: nenhum. O **−58 B** por página é o rodapé
**−104 B** (2 links de 165 → 113 B) **+46 B** do marcador do WPFC (`need to refresh…`).
`release.json` no repo do site: commit `19c84d3`, assinatura `GESTOR-P03`.

**Re-medido por mim às 15:07** (cache do WPFC regravado, 2 leituras idênticas por URL,
md5 igual par a par): **0 antigo / 2 universal / 1 próprio / 3 links** nas 4 páginas;
bytes 149.683 / 149.605 / 149.528 / 149.494. Fora do rodapé, o diff antigo→novo do HTML
é só `?ver=1.3.11 → 1.3.12`. A home, fora do escopo, mantém **1 texto antigo no CTA do
corpo** (`post_content`, intocado).

**Resta 1 fonte do texto antigo, fora do escopo:** o plugin **qlwapp** (botão flutuante)
embute no HTML um JSON com `message` antigo **2× por página** (variantes desktop/mobile) —
não é `text=` de link, é configuração do plugin no banco. Não tocado (CTA/plugin fora do
brief). Se o Gerente quiser o texto único também no botão flutuante, é tarefa própria:
mexer na opção do plugin, não no tema.

**Não testado:** a mensagem pré-preenchida aberta no app do WhatsApp (só o `href`
codificado); rodapé nas 14 páginas do site (medi as 5 do escopo + a 404).

**Estado:** ✅ feita, publicada e medida (25/11).

---

## T-P06-007 · P-06: histórico local separado do real + HTML legível em 390 ✅

**Origem:** M-017 do Gerente, itens 1 e 3. **Brief:**
`briefs/2026-11-25-p06-t007-historico-local-e-html-390.md`. **Executor:** OpenCode, commit
`79117cc` (6 arquivos, +110/−11).

**Escopo único:** (1) `--fonte local` deixa de gravar no `historico.json` e passa a usar
`historico-local.json` (ignorado pelo git), com `--historico local`; (2) o HTML do relatório
para de estourar a tela do celular — cartões com rótulos até 600 px, tabela de 4 colunas
acima disso. Nada mais.

**Critério de aceite (medido por mim, não pelo executor):** `historico.json` = `[]` com md5
`d751713988987e9331980363e24189ce` antes e depois de todos os testes; `--historico` vazio e
`--historico local` com 1 leitura; `--dry-run` local não cria arquivo; idempotência 1 → 1;
CDP em 390×844 com `innerWidth` e `scrollDoc` **390** e **0** elementos fora da borda; em
1280×900 com **4** cabeçalhos e sem estouro; execução real exit **1** com a frase do Google.

**Estado:** ✅ fechada em 25/11. Medição: 390 → `scrollDoc` **390**, `off` **[]**, tabela
366 px (antes: 544, estouro de 154 px com `<code>` de 515 px); 1280 → tabela 1040 px, 4 `th`,
altura 900. Cartões com rótulos conferidos no print (`@media max-width:600px`). Prints em
`testes/evidencia-20261125/` (ignorado pelo git). Política de commit conferida com
`git check-ignore` — já estava aplicada, nenhum commit extra. Risco anotado: duas execuções
reais caíram em timeout de **listagem** (rede fria, `TIMEOUT = 30`) antes de a terceira
reproduzir a recusa do Google; detalhe no caderno do projeto.

---

## T-P06-008 · P-06: listagem com 60 s e 1 retentativa (código 2) + `agendar.ps1` sem instalar ✅

**Origem:** M-019 do Gerente, itens 1 e 2. **Brief:**
`briefs/2026-11-25-p06-t008-timeout-listagem-e-agendador.md`. **Executor:** OpenCode, commit
`a60414e` (5 arquivos, +227/−14).

**Escopo único:** (1) listagem com `TIMEOUT = 60`, `LISTAGEM_TENTATIVAS = 2` e
`LISTAGEM_ESPERA = 3`, exceção `FalhaListagem` saindo **2** — inclusive listagem vazia e
"nenhum PDF no padrão"; (2) `scripts/agendar.ps1` cria/atualiza a tarefa semanal, provado
com `-WhatIf`, **sem instalar** (Q-040 aberta). Nada mais.

**Medido por mim (não pelo executor), em 25/11:**

| comando | esperado | medido |
|---|---|---|
| `verificar.py --config <pasta inexistente>` | 2, com retentativa | **2** em **3,9 s** (2 tentativas, 1 linha de aviso na stderr, mensagem "não consegui listar a pasta (2 tentativas, 60 s cada, 3 s entre elas)") |
| `verificar.py` (Drive real) | 1 | **1**, recusa do Google por extenso, listagem achou `POR6.4.pdf` |
| `--dry-run --fonte local` | 10 e nada gravado | **10**, sem `historico-local.json`, md5 dos relatórios igual ao HEAD |
| `--fonte local` 1ª / 2ª | 10 / 0 | **10** / **0** |
| `agendar.ps1 -WhatIf` | 0, PLANO, nada instalado | **0**; `What if: … registrar tarefa semanal`; `schtasks /Query` → "O sistema não pode encontrar o arquivo", exit 1 |
| `agendar.ps1 -WhatIf -Dia Friday -Hora 19:30` | PLANO com Friday 19:30 | **0**, PLANO correto |
| `agendar.ps1 -Executar` | roda e loga | exit **1** (recusa real), linha anexada em `logs/agendador-202611.txt` |
| `agendar.ps1 -Remover -WhatIf` | não remove | **0**, só o "What if" |
| `-Hora 25:99` | rejeitado | rejeitado pelo `ValidatePattern` |

`historico.json` md5 `d751713988987e9331980363e24189ce` antes e depois; PowerShell
**5.1.26100.9818**; `agendar.ps1` em UTF-8 **com BOM** (EF BB BF). Os acentos quebrados em
`a��o` na captura são do console cp850, não do arquivo.

**Não testado:** o `Register-ScheduledTask` de verdade e o `-Remover` sem `-WhatIf` (proibido
pelo brief, Q-040 aberta); o estouro real dos 60 s (o caminho de retentativa foi provado por
HTTP 404, que também espera 3 s); execução pelo Agendador.

**Estado:** ✅ fechada em 25/11 (código). T-P06-004 continua aberta só na instalação:
rodar o script sem `-WhatIf` quando a Q-040 liberar.

---

## Registro retroativo · P-06 · T-P06-009 … T-P06-019 (25/11, Gerente)

> Trabalho executado e medido no repo do projeto entre 13:40 e 22:30, com brief em `briefs/`,
> mas sem bloco na fila deste workspace — falha de registro que este bloco corrige em uma
> linha por tarefa (regra §2.1 do `REGRAS.md`). Estado do repo: `7622ebe` (25/11 22:30),
> árvore limpa; caderno `DOCS/P-06-Planejamento-Missionario/GESTOR.md`.

| Tarefa | Entrega | Estado |
|---|---|---|
| T-P06-009 | ler o planejamento **sem baixar** (camada de texto do `viewer/presspage` + sessão em navegador headless) | 🟢 |
| T-P06-010 | linha do tempo legível no relatório | 🟢 |
| T-P06-011 | grade de horários por dia/faixa | 🟢 |
| T-P06-012 | caixas de célula (posição e tamanho) | 🟢 |
| T-P06-013 | buracos de leitura explícitos (não inventar horário) | 🟢 |
| T-P06-014 | teto de 60 min por célula para não inventar horário grande | 🟢 |
| T-P06-015 | vários links, com histórico/snapshots/relatórios separados | 🟢 |
| T-P06-016 | painel local do vigia (`127.0.0.1:8788`, tarefa `VigiaP06`) + migração do legado | 🟢 |
| T-P06-017 | fim de célula lido na borda da tabela (38 células; 2 estimadas com ressalva) | 🟢 |
| T-P06-018 | `Referrer-Policy: same-origin`, CSRF em todo POST, motivo no 403 | 🟢 |
| T-P06-019 | alvo de toque ≥44 px e aviso de remoção condicional | 🟢 |

**Aceite do Gerente:** M-023 e M-024 aceitas por medição independente (ver nota em
`08-GERENTE/PARA-GESTORES.md`); painel do vigia fechado ponta a ponta — 7 itens medidos,
390 px sem estouro, repo limpo. **Sobra conhecida e aceita:** o log do motor ainda escreve
"dados preservados" na remoção sem a condicional da tela (cosmético).

## T-P03-034 … T-P03-038 · P-03: as tarefas da M-018 e da M-022 (abertas 25/11 23:55)

**Ordem:** M-025 (`08-GERENTE/PARA-GESTORES.md`). **Dono:** gestor `jessica-p03`; executor
OpenCode. **Autorização:** M-018 (25/11 15:00) e M-022 item 1 (19:00). **Nenhuma publica:**
deploy é ato do Gerente depois de medir.

| Tarefa | Escopo | Onde | Limite |
|---|---|---|---|
| **T-P03-034** | consentimento: opt-in bloqueia `_ga`/HubSpot antes do clique + Consent Mode v2 | tema | implementar + `--dry-run` + medição local |
| **T-P03-035** | hero com `srcset` WebP/AVIF + `fetchpriority="high"`; alvo LCP mobile < 2,5 s | tema | implementar + medir antes/depois |
| **T-P03-036** | lote SEO: 7 meta descriptions, `noindex` no `/obrigado/`, `h1` na política | banco | aplicar + medir no HTML servido |
| **T-P03-037** | `/obrigado/` + `generate_lead` no GA4 | tema/medição | `AW-` fica pendência (`Q-041`) |
| **T-P03-038** | qlwapp: mensagem do botão flutuante → `Olá! Quero conversar sobre o meu projeto.` | banco | valor antigo salvo, rollback escrito; se não for editável, parar e reportar |
| **T-P03-039** 🟢 | `deploy-theme.mjs` não envia binário: `content=buf.toString('utf8')` corrompe e `.avif` fora de `BINARIOS` | ferramenta/scripts | **feito:** multipart + teste sha256 local × servidor; sem deploy |

**Critério de aceite:** por tarefa, relatório com os 8 campos do contrato, medição no HTML
servido (duas leituras iguais) e, nas de tema, `--dry-run` limpo + print por
`scripts/medir-cdp.py`. O Gerente mede de novo na fonte antes de qualquer deploy.

**Estado medido (26/11, GESTOR-P03):**

- **T-P03-038 🟢** — `qlwapp_contacts[0].message` passou a `Olá! Quero conversar sobre o
  meu projeto.` (a option `qlwapp` do brief não existe no plugin 8.6.5; o contato mora em
  `qlwapp_contacts`). Medido por mim na URL servida: home **200 / 180.963 B / md5
  `814a2f12…`** e 404 **404 / 145.861 B**, cada uma com **2× texto novo, 0× antigo**,
  `Escreva sua mensagem` 1× e telefone `5511983236422` intacto; 2 leituras iguais por URL.
  O tamanho da home varia ±46 B porque o `data-uid` do Forminator nasce por render.
  Rollback: `backups/qlwapp-option-2026-11-26.json` (serializado md5 `be0f49ad…`, commit
  `16e325f`). **Erro de processo meu:** dois executores despachados para o mesmo brief
  (E-041) — o segundo parou sem escrever; o primeiro aplicou.

- **T-P03-036 🟡 parcial** — o **`h1` da política está feito**: `wp_update_page
  { template: "page-with-title" }` no post 3 (o conserto era template, não bloco de
  conteúdo). Medido por mim, 2 leituras na URL servida: body `page-template-page-with-title`
  e **1 `<h1>`** `wp-block-post-title` = `Política de Privacidade`; script
  `scripts/diagnostics/measure-seo-t-p03-036.mjs`, commit `2bcdbd6`. **As 7 descriptions e o
  `noindex` da 219 não foram gravados:** `wp_update_post_meta` devolve
  `ignored_keys: ["_yoast_wpseo_metadesc"]` enquanto a integração Yoast não é ligada em
  `Easy MCP AI → Tools → Plugins`, e ligar exige wp-admin logado — o perfil Edge
  `wp-admin-profile` está **sem sessão** (`reauth=1`, 3 provas, 00:48). Retomada pronta em
  `briefs/2026-11-26-p03-t036b-yoast.md`; **o bloqueio é humano** (Marlon logar no perfil).
- **T-P03-037 🟡 código pronto, dry-run medido, não publicado** — Form 168 passa a
  navegar para `/obrigado/` (`assets/js/form-redirect.js`, 1.708 B) e `/obrigado/`
  dispara `generate_lead` no GA4 por `_googlesitekit.gtagEvent` (`assets/js/lead.js`,
  3.214 B, dedupe de 60 min por sessão, sem `AW-`). `functions.php` para 12.082 B e
  `style.css` em **1.3.13**; commit `eec91a3`. **Medido por mim**, no repo:
  `node scripts/validate-theme.mjs` → `TUDO OK`; `node scripts/deploy-theme.mjs --dry-run`
  → `10 igual(is), 2 divergente(s), 2 novo(s), 0 orfao(s)`, enviaria 4 arquivos e
  `nada foi enviado`. A prova de comportamento (redirect e evento) só existe **depois**
  do deploy — que segue como decisão do gestor.
- **T-P03-034 🟡 código pronto, dry-run medido, não publicado, com 1 risco aberto** —
  `gtag('consent','default')` com os 4 sinais `denied` sai no `wp_head` prioridade 0
  (antes do Site Kit); o handle PHP do HubSpot (`leadin-script-loader-js`) sai da fila e
  `assets/js/consent.js` (4.081 B) injeta `hs-script-loader` só com `marketing`
  autorizado, além de `consent/update` em cada `cmplz_status_change`. Commit `0b6bb24`,
  `functions.php` 14.986 B, tema **1.3.13**, `release.json` 15 arquivos. **Medi eu:**
  validador `TUDO OK`; `--dry-run` `10 igual(is), 2 divergente(s), 3 novo(s), 0 orfao(s)`,
  enviaria 5, `nada foi enviado`. **Risco aberto:** visitante que já consentiu antes não
  recebe evento `cmplz_status_change` no load — o `init()` no `DOMContentLoaded` cobre
  isso *se* `cmplz_has_consent` já estiver disponível; medir no deploy.
- **T-P03-035 🟡 código pronto, dry-run medido, não publicado — e com bloqueio de
  ferramenta** — hero virou `<picture class="jhw-hero__bg">` com AVIF/WebP em
  768/1024/1440 (`hero-*.{avif,webp}`, **22.595/34.069/60.766 B** AVIF e
  **36.746/57.002/101.774 B** WebP), JPEG `-768x512`/`-1024x683` no fallback,
  `fetchpriority="high"`, `width/height`, e `preload` AVIF no `wp_head` prioridade 2.
  Commit `cb90b6c`, `functions.php` 19.525 B, `style.css` +13 linhas (54.806 B),
  `scripts/make-hero-srcset.mjs` (4.809 B), `release.json` 21 arquivos, tema **1.3.13**.
  **Medi eu:** 6 arquivos com as dimensões certas (1024×683, igual ao derivado do WP);
  validador `TUDO OK`; `--dry-run` lista os
  11 arquivos e `nada foi enviado`. **Bloqueio:** `deploy-theme.mjs` manda `content` como
  `buf.toString('utf8')` e não conhece `.avif` — publicar os 6 binários corromperia o
  arquivo. Corrigir antes de qualquer deploy do tema (vira T-P03-039).
- **T-P03-039 🟢 resolvida e medida, sem deploy** — causa raiz confirmada no código
  (linha 231, `content = buf.toString('utf8')`, e `.avif` fora de `BINARIOS`). Correção:
  `enviarBinario(remoteDir, nome, buf)` faz POST **multipart** em `Fileman::upload_files`
  (`file-0` + nome no corpo; `dir`/`overwrite` na query) e valida
  `status`/`failed`/`uploads[0].status`; `enviarUm` despacha binário para ele e mantém
  `save_file_content` para texto; o módulo só roda `main()` quando chamado direto.
  Commit `8683b4b` — só `scripts/deploy-theme.mjs` e `scripts/test-binary-upload.mjs`.
  **Medi eu, refazendo os comandos (26/11 01:5x):** `test-binary-upload.mjs` enviou
  `hero-768.avif` (**22.595 B**) como `__t039-binario.avif`; resposta
  `succeeded:1, failed:0`; sha256 local **e** servidor
  `105454c1f975c6f57a4e7e81ee26237bc4f20538132be106e4405c5bd875aebc` (`IGUAL`);
  `fileop op=trash` + `list_files` → `limpeza: OK`, URL do teste → **404**; `--dry-run` →
  **12 arquivos no servidor**, `10 igual(is), 2 divergente(s), 9 novo(s), 0 orfao(s)`,
  11 arquivos, `nada foi enviado`, exit 0; validador → `TUDO OK`. O commit não toca
  `functions.php`, `style.css` nem `scripts/release.json`. **O deploy da 1.3.13 segue não
  feito.**

**Medição do Gerente (26/11 00:55, independente do relatório):**

- **T-P03-038 aceita.** HTML servido, UA Chrome/131, URL limpa, **duas leituras idênticas por
  URL**: home **180.963 B** md5 `4eba5d7c…`, **0× texto antigo / 2× texto novo**; sonda de
  404 **145.860 B** md5 `ed44b38c…`, **0× antigo / 2× novo**. Telefone `5511983236422`
  presente. Backups e commit `16e325f` conferidos pelo gestor.
- **T-P03-036 aceita na parte feita.** `/privacy-policy/` **157.524 B**, body
  `page-template-page-with-title`, **1** `<h1 class="… wp-block-post-title …">Política de
  Privacidade</h1>`. A parte do Yoast segue bloqueada: `ignored_keys` enquanto a integração
  não for ligada em wp-admin; retomada pronta em `briefs/2026-11-26-p03-t036b-yoast.md`.
- **T-P03-034/035/037** seguem abertas — nova sessão do gestor despachada às 00:56.

**Medição do Gerente (26/11 01:40, independente do relatório):**

- **T-P03-037/034/035 aceitas como código pronto, não publicado.** `validate-theme.mjs` →
  `TUDO OK`; `deploy-theme.mjs --dry-run` → **10 iguais, 2 divergentes, 9 novos, 0 órfãos**,
  11 arquivos, `nada foi enviado`. O deploy segue pendente da `Q-044`.
- **T-P03-039 aceita.** Reexecutei `scripts/test-binary-upload.mjs` às 02:05: `hero-768.avif`
  (22.595 B) subiu como `__t039-binario.avif`; sha256 local = servidor
  `105454c1f975c6f57a4e7e81ee26237bc4f20538132be106e4405c5bd875aebc` (**IGUAL**); limpeza OK,
  URL do teste **404**; commit `8683b4b` (2 arquivos); `BINARIOS` inclui `.avif`; upload por
  multipart em `Fileman::upload_files`.

---

## T-P08-001 · P-08: pesquisa e proposta do MCP Microsoft To Do ✅

- **Aberta:** 2026-11-29 16:00.
- **Brief:** `briefs/2026-11-29-p08-t001-pesquisa-mcp-todo.md`.
- **Escopo:** pesquisa documental + proposta em `DOCS/PROPOSTA-MCP-TODO.md` no repo do projeto.
  **Sem código, sem instalação, sem alterar config do OpenCode.**
- **Aceite:** 9 seções, ≥6 fontes com URL, passo a passo do Entra, formato de config do
  OpenCode com a versão verificada, nenhum arquivo de código.
- **Estado:** entregue em 29/11 16:00 e **aceita**. Proposta com 614 linhas e 30 fontes
  (commit `3d7031d`, EXECUTOR-P08); nenhum código criado. Divergência do brief
  (`enabled` × `mcp.servers` + `disabled`) documentada pelo executor; correção de porta
  (8765 → 8791) anotada no caderno. Próxima fase depende do Client ID do Entra (Marlon).

---

## T-P08-002 · P-08: login + UI + persistência do token (F3) 🟡

- **Aberta:** 2026-11-29 16:10.
- **Brief:** `briefs/2026-11-29-p08-t002-login-ui-keepalive.md`.
- **Escopo:** app local em `127.0.0.1:8791`, OAuth PKCE, token DPAPI com lock, UI com setup do
  Client ID, `keepalive.py` e instalador da tarefa semanal. **MCP fica para a F4.**
- **Aceite:** app 200; setup do Client ID; round-trip DPAPI; refresh proativo com substituição
  do token; keep-alive semanal provado em tarefa de teste; nenhum token no repo; login real
  explicitamente não testado até o Marlon entregar o Client ID.
- **Estado:** ✅ **F3 aceita em 29/11 16:40, com ressalva.** Medição independente:
  `unittest` **8/8 OK**; `/health` **200** e `/` **200** com setup; tarefa de teste
  `LastTaskResult=2` e removida; `keepalive --check` sem token = exit 2. `.venv` corrigido
  (faltavam `markupsafe`/`jinja2`/`click`). Commit da entrega: `2b57b93` (EXECUTOR-P08).
  **Login real não testado — falta o Client ID do Entra.** Próxima: F4 (MCP + wiring).

---

## T-P08-003 · P-08: servidor MCP + wiring no OpenCode (F4) ✅

- **Aberta:** 2026-11-29 16:45.
- **Brief:** `briefs/2026-11-29-p08-t003-mcp-wiring.md`; correção/tutorial em
  `briefs/2026-11-29-p08-t003c-fix-tutorial.md`.
- **Escopo:** 3 tools de leitura (`todo_list_lists`, `todo_list_tasks`, `todo_get_task`),
  `mcp_server.py` stdio, `opencode.json` com `mcp.servers.todo`, testes com Graph fake e
  `opencode mcp list`. Sem escrita no To Do; sem login real.
- **Aceite:** todos os testes OK; `opencode mcp list` mostra `todo`; probe lista 3 tools; sem
  token = erro acionável; nenhum segredo no repo; commit.
- **Estado:** ✅ **F4 aceita em 29/11 18:32.** Medição independente: **25/25 testes**;
  `/health` **200** com `client_id_configured: true`; `/` e `/como-conectar` **200** com o
  tutorial e `Tasks.ReadWrite`; `opencode mcp list` → `✓ todo connected`; probe 3 tools; sem
  token = erro acionável. Commit `03a7ecb` (EXECUTOR-P08). O run corrigiu a medição do brief
  (23/25 era o WIP; o import do `mcp_server` escondia 17 testes) e restaurou funções F4 de
  `be7d8d9`. Login real ainda pendente da permissão `Tasks.ReadWrite` e da ação do Marlon.

---

## T-P08-004 · P-08: escrita no To Do — tools, checkboxes e audit ✅

- **Aberta:** 2026-11-29 18:35.
- **Brief:** `briefs/2026-11-29-p08-t004-write.md`.
- **Escopo:** `Tasks.ReadWrite` (já no app), 4 tools de escrita (`todo_create_task`,
  `todo_update_task`, `todo_complete_task`, `todo_delete_task`), checkboxes de limite no app
  (`allow_write`, `allow_delete`; default true), `audit.jsonl` e testes com Graph fake.
  **Sem login real.**
- **Aceite:** todos os testes; escrita bloqueada no modo leitura; delete bloqueado sem
  `allow_delete`; audit; `opencode mcp list`; nenhum segredo; commit.
- **Estado:** ✅ **T-P08-004 aceita em 29/11 18:47.** Medição independente: **37/37 em 3
  execuções**; probe cru determinístico 10/10 (executor); `/health` 200; 7 tools; checkboxes;
  MCP `✓ todo connected`; settings inválido **fail-closed** (4 escritas bloqueadas, leitura
  mantida, arquivo não sobrescrito). Commits `795b022` + `2d63630` (EXECUTOR-P08). **Login real
  pendente do Marlon** (permissão `Tasks.ReadWrite` + public client flow).
  **Atualização 18:55:** login real concluído — token válido até fev/2027, **39 listas** lidas;
  o painel lento e o `server_error` de segunda tentativa estão na T-P08-005.

---

## T-P08-005 · P-08: painel rápido + User.Read + anti-duplo-clique ✅

- **Aberta:** 2026-11-29 19:00.
- **Brief:** `briefs/2026-11-29-p08-t005-performance.md`.
- **Contexto:** login real OK (token válido, 39 listas); `/` >60 s por contagem N+1; conta vazia
  por falta de `User.Read`; duplo clique gerou `server_error`.
- **Escopo:** listas sem contagem (1 chamada), `User.Read` no escopo, botão desabilitado,
  medição read-only em 8899.
- **Aceite:** `/` <3 s com 39 listas; 37/37; `todo connected`; commit.
- **Estado:** ✅ **T-P08-005 aceita em 29/11 19:12.** Medição independente: **37/37 ×2**;
  `/` com as **39 listas reais** em **1,77 s / 1,61 s** (instância 8899, token real, read-only);
  `/health` `logged_in: true`; `User.Read` no escopo; botão desabilitado no submit; commit
  `0e77f03` (EXECUTOR-P08). **Tarefa semanal `AgendadorToDo-KeepAlive` instalada e rodada:
  `LastTaskResult=0`** (refresh real; domingo 12:00). Pendências: reiniciar o app na 8791 para
  carregar o código novo; re-login opcional para `User.Read` (e-mail); teste real de escrita
  aguardando ok do Marlon.

---

## T-P09-001 · P-09: app local calendário Outlook → .ICS ✅

- **Aberta:** 2026-11-29 16:20.
- **Brief:** `briefs/2026-11-29-p09-t001c-fechamento.md` (retomada) — o `t001b` entregou o
  código; o `t001` original está supersedido. **Despachado.**
- **Escopo:** MVP em `C:\MarlonScripts\80 - CTM`: servidor `127.0.0.1:8790`, captura por
  script no console do navegador padrão já aberto (sem Playwright), parser calibrado
  contra a amostra real `calendar46.txt` (**30 eventos**, semana 29/11–05/12/2026),
  fallback geométrico por `inset`, `.ics` RFC 5545 com fuso configurável (padrão
  `America/Sao_Paulo`), tabela de revisão, token local, docs do projeto, testes e commit.
- **Aceite:** `unittest` verde (57/57); amostra real → **30 eventos** e 0 não
  interpretados; `home=200`; `POST /api/ingest` sem token 403 e com token 200; ICS com
  **30 `VEVENT`** e `VTIMEZONE`; bind só em `127.0.0.1`; commit `OPENCODE-P09`; árvore limpa.
- **Medido pelo gestor (29/11 17:0x):** 56/57 (falha só `test_meses_pt`, dia 30 de
  fevereiro); servidor 200; ingest 403/200; `/api/ics` 12.464 B, 30 `VEVENT`,
  `VTIMEZONE=True`, primeiro `30/11 10:15-03:00`. Corpus real = **30 eventos**, não 22.
- **Estado:** ✅ **entregue e aceita em 29/11 17:10.** Medição independente do gestor:
  `unittest` **57/57 OK**; `home=200`; ingest sem token **403** e com token **200**
  (30 eventos, 0 não interpretados, 7 ignorados); `/api/ics` **12.464 B**, **30 `VEVENT`**,
  `VTIMEZONE` `America/Sao_Paulo`, primeiro `Ir pro CTM` `30/11 10:15–11:30`, 0
  `Fora do horário`/`Meu plano`; `capture.js` 200; bind `127.0.0.1:8790`; commit
  `aeca068` (OPENCODE-P09), árvore limpa, 20 arquivos.
- **Correção da contagem:** são **30 eventos, 30/30 com `aria-label`** (parser medido;
  0 por geometria). A contagem de 22 foi grep incompleto meu; não foi divergência do
  executor.
- **Publicação:** repositório **privado** `https://github.com/NMarlon/ctm-calendario-ics`
  (criado 29/11, branch `master` em `aeca068`); `calendar46.txt`, `dados/` e `.venv`
  ficaram fora do git por privacidade.
- **Fora de escopo:** API interna do Exchange, login programático, deploy.

---

## T-P09-002 · P-09: captura — PNA + fallback por HTML colado 🟡

- **Aberta:** 2026-12-06 18:45.
- **Brief:** `briefs/2026-12-06-p09-t002-captura-fallback.md`.
- **Sintoma medido:** o Marlon tentou o bookmarklet no Outlook e recebeu
  `CTM: falha ao enviar — Failed to fetch`. O CORS do app está correto (OPTIONS 204 +
  `Access-Control-Allow-Origin: *`; POST 200 por `curl`), mas o navegador bloqueia
  `fetch` de página pública para `127.0.0.1` (PNA/CSP). Reproduzido com `example.com` no
  navegador local; o console não é garantia.
- **Escopo:** header `Access-Control-Allow-Private-Network` no ingest; fallback na UI
  (`textarea` + "Converter HTML colado") por POST same-origin; botão "Copiar HTML da
  semana"; docs; testes.
- **Aceite:** 57+ testes OK; OPTIONS com o header; ingest 200; `htmlColado` na UI;
  commit `OPENCODE-P09`.
- **Estado:** ✅ **entregue e aceita em 06/12 19:0x.** Medição independente: **63/63
  testes**; `OPTIONS` com `Access-Control-Allow-Private-Network: true`; `POST` com token
  **200** (30 eventos); sem token **403**; `htmlColado` e "Copiar HTML da semana" na UI;
  commit `37be79a` (push para `ctm-calendario-ics`). **Desvio:** o commit saiu com o autor
  global Marlon, não `OPENCODE-P09` (E-046); não reescrevi.
- **Fora de escopo:** extensão de navegador, Playwright, push.

---

## T-P09-003 · P-09: extensão do Dia — enviar a semana ao app 🟡

- **Aberta:** 2026-12-06 19:0x.
- **Brief:** `briefs/2026-12-06-p09-t003-extensao-navegador.md`.
- **Decisão do Marlon:** extensão de navegador; o navegador dele é o **Dia**
  (`TheBrowserCompany.Dia 1.9.0.292`, Chromium, MV3, `dia://extensions`).
- **Escopo:** pasta `extensao/` com Manifest V3, content script (lê `Surface_Week`),
  botão flutuante "Enviar semana para o CTM", service worker fazendo o POST no
  `/api/ingest` (fora do CSP/PNA da página), popup com estado e botão de envio, README
  de instalação no Dia, secção na UI do app e testes de estrutura do manifest.
- **Aceite:** manifest válido e com os hosts; arquivos presentes; testes do app verdes;
  commit `OPENCODE-P09` com a identidade correta (ver E-046).
- **Estado:** ✅ **entregue e aceita em 06/12 19:05.** Medição independente: **75/75
  testes**; `extensao/manifest.json` MV3 válido (hosts Outlook + `127.0.0.1:8790`); 7
  arquivos na extensão; commit `e451aa0` com a identidade correta
  (`OPENCODE-P09 <p09@2gestor.local>`), push para `ctm-calendario-ics`; app 200.
  **Não testado:** carregar a extensão no Dia e clicar no Outlook real (Marlon).
- **Fora de escopo:** Playwright, publicação na Chrome Web Store.

---

## T-P09-004 · P-09: refinamento — nome da faixa, histórico e seletor de semana ⚪

- **Aberta:** 2026-12-06 (planejada).
- **Depende:** o teste do Marlon na T-P09-003 (carregar a extensão no Dia).
- **Escopo:** salvar o `.ics` em `dados/ics/ctm-AAAA-MM-DD_a_AAAA-MM-DD.ics` (faixa da
  semana); listar o histórico no app com opção de baixar de novo; no popup da extensão,
  adicionar "Semana atual", "Anterior", "Próxima" e, se o DOM do OWA permitir,
  "Escolher data". Se a navegação por data não for viável, documentar a limitação e
  manter "Semana atual".
- **Estado:** ⚪ adiada; o Marlon priorizou o Google (T-P09-005).

---

## T-P09-005 · P-09: Google Agenda (OAuth) ⚪

- **Aberta:** depois de o `.ics` ser validado pelo Marlon.
- **Pré-requisito (Marlon):** criar um OAuth client **Desktop** no Google Cloud, ativar a
  Calendar API e baixar o JSON para `dados/google_client.json` (gitignored).
- **Escopo:** consentimento, escolha da conta/calendário, inserção idempotente dos
  eventos, token em `dados/` e aviso do refresh token em modo Testing (~7 dias).
- **Brief:** `briefs/2026-12-06-p09-t005-google-agenda.md`.
- **Estado:** 🟢 **código entregue e aceito em 06/12.** Medição independente: **92/92
  testes**; `google_agenda` importa; `/api/google/status` responde `configurado:false` sem
  quebrar; UI com "Conectar Google" e "Adicionar esta semana ao Google"; commit
  `75ea433` (OPENCODE-P09), push para `ctm-calendario-ics`. **Falta o OAuth real:** o Marlon
  cria `dados/google_client.json`, autoriza a conta e testa a inserção.

---

## T-P09-006 · P-09: tutorial do Google dentro do app + upload do JSON ✅

- **Aberta:** 2026-12-06 19:4x (pedido do Marlon: o passo a passo tem de estar no app).
- **Brief:** `briefs/2026-12-06-p09-t006-tutorial-google-ui.md`.
- **Escopo:** tutorial de 5 passos com links dentro da seção Google; upload do
  `client_secret.json` pela UI (rota `POST /api/google/client`, validação, gravação atômica);
  testes e docs.
- **Estado:** ✅ **entregue e aceita em 06/12.** Medição independente: **110/110 testes**;
  tutorial “Como configurar o Google (uma vez)” e `googleClientFile` na UI;
  `GET /dados/google_client.json` → **404**; `POST /api/google/client` com JSON sintético
  200 e arquivo removido ao final; commit `2233d07` (OPENCODE-P09), push para
  `ctm-calendario-ics`. **Falta:** o Marlon criar o cliente no Google Cloud, carregar o JSON
  e autorizar.

---

## T-P09-008 · P-09: extensão — "Abrir o app" sobe o servidor local (Native Messaging) ✅

- **Aberta:** 2026-12-21 (ordem direta do DEV via ponte; **sem `order_id`** — despachante ainda não existe, `Q-050`).
- **Brief:** `briefs/2026-12-21-p09-t008-extensao-abrir-app-native-messaging.md`.
- **Projeto/gestor confirmados na fonte:** P-09 Calendário CTM → ICS, `C:\MarlonScripts\80 - CTM`, app em `127.0.0.1:8790` (`2-Gestor\DOCS\02-PROJETOS.md` §P-09; caderno `80 - CTM\DOCS\GESTOR\GESTOR.md`); gestor = esta sessão `manager-developer-hermes`, sem perfil dedicado (nomeação de 29/11). O mapa citado na ordem é de 17/12 e não foi usado como fonte.
- **Problema relatado (NMarlon, 21/12):** no popup da extensão, "Abrir o app" é um link para `http://127.0.0.1:8790`; com o servidor parado, só abre o link e dá erro de conexão.
- **Escopo:** extensão (manifest/background/popup), host Native Messaging `com.ctm.abrir` em `extensao/native_host/`, instalador HKCU idempotente, testes e docs; preservar o envio da semana e o `.ics`.
- **Mecanismo escolhido:** Native Messaging MV3 (host `com.ctm.abrir`, `allowed_origins` só `chrome-extension://njifcmkmbhligolaijbmnfjnfbnonafm/`, host aceita só `{"acao":"abrir"}` e sobe `app.py` pelo `.venv` se a porta estiver livre; cliques repetidos não sobem segunda instância). Motivo: API oficial da extensão, sem confirmação a cada clique, com erro/estado de volta ao popup; protocolo customizado foi descartado (prompt do Chromium a cada clique + acionável por página aberta, sem retorno). Registro HKCU em Chromium, Google\Chrome e Edge (Dia lê as duas primeiras — `ArcCore.dll` medido).
- **Execução:** OpenCode (commit `32c5da8`, `OPENCODE-P09`, trailer `Ordem: sem order_id (ordem direta DEV 2026-12-21; Q-050)`; push OK levando os 3 commits anteriores) + registro/medição do gestor (commit `d1709e6`, `GESTOR-P09`, push OK).
- **Estado:** ✅ **aceita em 21/12/2026.** **127/127 testes OK** (medição do gestor). **Clique real** via CDP no `<button id="abrirApp">` da extensão unpacked do mesmo caminho, sem simular o host:
  - **Dia 1.11.1.2** (perfil temporário isolado, CDP 9348): com 8790 parada (`netstat` vazio, `fetch failed`), clique 1 → `GET /` **200 em 6,3 s**, 1 listener PID **14392**, aba `http://127.0.0.1:8790/` com título/`h1` `P-09 · Calendário CTM → ICS` e `#btnBaixar`, popup “App iniciado e aberto.”, `/api/status` 200; clique 2 → mesmo PID, 1 listener, 1 aba.
  - **Edge 159** (perfil temporário, mesmo caminho/ID): clique 1 → 200 em **4,1 s** (PID 26864), aba OK; clique 2 → mesmo PID, 1 listener, 1 aba.
  - **Segurança:** `{"acao":"executar","cmd":"whoami"}` e `{"acao":"abrir","x":1}` → `{"ok":false,"erro":"acao nao permitida"}` (exit 0), 0 listeners.
  - **Registro:** 3 chaves HKCU `...NativeMessagingHosts\com.ctm.abrir` (Chromium, Google\Chrome, Microsoft\Edge) → `C:\MarlonScripts\80 - CTM\extensao\native_host\com.ctm.abrir.json`; desinstalar = `instalar.ps1 -Desinstalar` (remove só essas três).
  - **Estado final dos testes:** servidor parado (0 listeners, `curl` rc 7), nenhum navegador de teste sobrando, perfis temporários removidos.
- **Pendente único do Marlon:** `dia://extensions` → **Reload** na extensão **CTM — enviar semana ao app** (o manifest virou 1.1.0 com `nativeMessaging`; o registro HKCU já está feito). A partir daí o botão “Abrir o app” sobe o servidor sozinho.

---

## T-P09-009 · P-09: integrar ao TrayProjects (sem CMD aberto) + ícones do hub 🟡

- **Aberta:** 2026-12-21 (ordem direta do DEV via ponte; **sem `order_id`** — `Q-050`).
- **Briefs:** `briefs/2026-12-21-p09-t009-trayprojects-sem-cmd.md` (P-09) e `briefs/2026-12-21-hub-icones-5-projetos.md` (ícones dos outros 5 repos do hub).
- **TrayProjects (fonte):** `%LOCALAPPDATA%\TrayProjects` — hub `app\hub.ps1` + `app\tray_core.ps1` + `registry.json` (5 projetos) + `state.json`/`pids.json`/`logs\`; **não é repo git nem projeto P-xx**: é a infra T-052 (02/12) + T-053 (núcleo novo em `ScreenShot MONITOR\tray`, `7cb7704`). Nenhuma outra sessão/perfil Hermes cuida dele (varridos os 10 perfis/`state.db`): T-052/T-053 foram desta sessão (`manager-developer-hermes`); as duas pontas são a mesma cadeira, com briefs e commits separados por projeto.
- **Causas medidas:** (a) CMD aberto = `ctm_native_host.py::iniciar_app()` usa `CREATE_NO_WINDOW | DETACHED_PROCESS`; `CREATE_NO_WINDOW` é ignorado com `DETACHED_PROCESS` → o `python.exe` do app ganha console novo (janela do Windows Terminal visível enquanto o app roda); (b) ícones bugados = `.ico` com todos os frames em PNG comprimido (Pillow default) — `System.Drawing.Icon.ToBitmap()` devolve ruído; frames BMP/DIB renderizam limpo.
- **Escopo:** (1) host nativo sem `DETACHED_PROCESS`; log do app em `logs\ctm-8790.log` (arquivo próprio, `sys.stderr` pode ser `None`); (2) `tray\` novo no P-09 (manifesto do hub, ícone próprio com frames BMP, `gerar_icones.py` com `bitmap_format="bmp"`, README/contrato) + `Instalar-Tray.ps1` (registro no hub) + reinício do hub; (3) `tray_core.ps1` do P-09 (núcleo mais novo + mudança): item “Abrir” do submenu sobe `servico.iniciar` quando fora do ar, espera o health e abre a URL; “Parar serviço” pelo tray; (4) ícones dos 5 projetos existentes regenerados em BMP (sem redesenhar).
- **Estado:** ✅ **aceita em 21/12 10:10** (medição do gestor). OpenCode `15271b5` (`OPENCODE-P09`, push OK) + ícones nos 5 repos (commits abaixo). **138/138 testes OK**. Menu do hub com 6 projetos e ícones limpos (recorte `hub-menu.png`); P-09 parado → `Abrir o app` pelo hub → `no ar`, `Owned=True` em 3,3 s, aba aberta no Dia, nenhuma janela de console; `Parar serviço` → `fora do ar`, 0 listener; clique real na extensão (Edge 159, perfil temporário, CDP): `subiu:true` em 3,3 s, aba `http://127.0.0.1:8790/` com `h1`, popup "App iniciado e aberto.", 0 janela de console nova. `registry.json` = 6 projetos; hub reiniciado (pid 6348; `hub.log`: `6 projeto(s)`); 8790 sem listener ao final. **Ícones:** P-05 `7f74d53`, P-01 `0c05ced` (push `origin/main`), P-06 `d10aaa7`, OpenCode Mobile `eab7c61`, ScreenShot Monitor `1c459f3` (os 4 últimos sem remote — nomeado no relato). **Risco:** `tray_core.ps1`/`hub.ps1` dos outros 4 repos seguem a versão T-052 (rodar `Instalar-Tray.ps1` deles reverteria o núcleo estável). Relatório: `briefs/2026-12-21-p09-t009-relatorio.md`; contrato em `80 - CTM\tray\README.md`; caderno `80 - CTM\DOCS\GESTOR\GESTOR.md` §"Sessão 21/12/2026 — T-P09-009".

---

## T-P09-010 · P-09: Baixar .ics funcionando no app + download direto pela extensão (automático pós-envio e botão) ✅

- **Aberta:** 2026-12-21 (ordem direta do DEV via ponte, **prioridade máxima**; **sem `order_id`** — `Q-050`). Passa na frente do T-P09-009; o commit `15271b5` do T-P09-009 já está no repo/`origin`, árvore limpa — não tocar em `tray/` nem no trabalho dele.
- **Brief:** `briefs/2026-12-21-p09-t010-baixar-ics-app-extensao.md`.
- **Problema (NMarlon, 21/12):** (1) “Eu clico no botão de baixar e não baixa nada” no app local depois de enviar a semana pela extensão (24 eventos, 21–26/12/2026); print de 09:45 mostra `127.0.0.1:8790/#` na barra de status; (2) adicionar botão “Baixar .ics” na extensão, baixando direto pelo popup sem voltar ao app (envio direto ao Google é tarefa futura).
- **Causas raízes medidas pelo gestor (09:52–09:55, Edge real):** (a) a página do app não se atualiza quando a extensão envia (`refresh()` só no load/ações; sem polling/visibility) → `#btnBaixar` fica `href="#"`/disabled; (b) `_last` é só memória — reiniciar o servidor (tray/“Abrir o app”) zera a captura mesmo com `dados/capturas/20261221T124518_671911.json` (24 eventos) no disco; `/api/status` fica `total:0, tem_captura:false`. Com a página recarregada após ingest, o clique baixou `ctm-2026-12-21.ics` (10.283 B, 24 `VEVENT`).
- **Escopo:** servidor restaura última captura do disco no start e `/api/ics` sem captura → 409 JSON; UI do app atualiza sozinha (poll ~2 s + visibility/focus) e botão ativo; extensão com botão “Baixar .ics” no popup + download automático único pós-envio com retorno visível (arquivo e nº de eventos); offline sobe servidor pelo host nativo `com.ctm.abrir` sem abrir aba; sem captura → mensagem clara, nada de arquivo vazio; permissão `downloads` declarada/justificada; testes, docs e README; commit seletivo + push.
- **Execução (OpenCode):** commit `713a538` (`OPENCODE-P09`, push OK, trailer `Ordem: sem order_id (ordem direta DEV 2026-12-21; Q-050)`), 16 arquivos (app.py, captura_salva.py, web/index.html, extensao/{manifest,background,popup.*,README}, testes, README, DOCS 00/02/03/04); `tray/`, `extensao/native_host/`, `DOCS/GESTOR/GESTOR.md` intocados; suíte 146/146.
- **Aceite (gestor, 21/12 10:10–10:14):** suíte **146/146 OK** + `node --check`; app novo restaura 24 eventos (semana 21–26/12/2026; `/api/ics` 200, 10.283 B, 24 `VEVENT`, `ctm-2026-12-21.ics`, sem CORS); página Edge real aberta atualiza sozinha 24→30→24 sem reload (aba visível; hidden não faz poll, `visibilitychange` atualiza ao trazer à frente) e clique real em `#btnBaixar` baixa arquivo (10.283 B, 24 `VEVENT`); extensão unpacked em Edge (mesmo caminho/ID, service worker carregado, aba Outlook fixture + popup real): popup abriu sem baixar; `#btnEnviar` → `Enviado: 24 eventos...` + `Baixado: ctm-2026-12-21.ics (24 eventos).` com arquivo em `C:\Users\Marlon\Downloads` (10.283 B, 24 `VEVENT`; 0 abas do app); botão `#btnBaixarIcs` manual baixou de novo; app parado + clique → host `com.ctm.abrir` subiu o servidor (`native-host.log 10:13:40 acao=abrir resultado=subiu`, 1 listener) e baixou sem abrir aba; sem captura (capturas fora temporariamente) → `Falha: Nenhuma captura ainda — envie a semana do Outlook primeiro (pela extensão).`, sem download; `logs/ctm-8790.log` mascara `token=***`; 8790 deixado parado.
- **Pendente único do Marlon:** em `dia://extensions` → **Reload** na extensão “CTM — enviar semana ao app” (manifest `1.2.0` com `downloads`). Depois é só usar o popup.
- **Estado:** ✅ **aceita em 21/12/2026** — 146/146; repo `713a538`; pendente do Marlon só o Reload da extensão.

---

## T-P09-011 · P-09: extensão 1.3.0 — auto-open do app, Desligar servidor e Baixar .ics no Dia (ordem `IF-20261221-005`) ✅

- **Aberta:** 2026-12-21 (ordem `IF-20261221-005`, fila aprovada, origem DEV via MegaMan; três pedidos do NMarlon depois de testar no Dia dele: "a extensão ficou muito boa").
- **Brief:** `briefs/2026-12-21-if-20261221-005-p09-extensao-abrir-desligar-baixar-dia.md` (registrado seq 30 antes do primeiro commit do intervalo; F3). Execução OpenCode `ses_d65339457ffeLPRNLfsXXTDLCE`, commit `dc135b7` (`OPENCODE-P09`, trailer `Ordem: IF-20261221-005`, push OK); aceite `GESTOR-P09` no repo do projeto.
- **Problemas pedidos:** (1) clicar na extensão deve abrir o app local (subir servidor se parado e abrir/focar a aba), mantendo o popup funcional para enviar/baixar; (2) botão no popup para desligar o servidor local de verdade (porta 8790 sem listener, sem `app.py` órfão), quem quer que o tenha subido, sem matar processo não-CTM e sem janela de console, com popup mostrando offline; (3) **BUG** "Baixar .ics" do popup não baixava no perfil Dia do DEV (no app local baixava; medição anterior só no Edge) — achar causa raiz Dia vs Edge e corrigir, mantendo auto-download pós-envio e o botão do app.
- **Causa raiz do item 3 (medida):** o `Profile 2` do Dia tinha o manifest **1.1.0** carregado (`active_permissions.api`/`granted_permissions.api` sem `downloads`, `service_worker_registration_info.version = "1.1.0"`, `last_update_time 09:44:57`) enquanto o arquivo em disco já era 1.2.0 (mtime 10:00:55); o popup lia HTML/JS do disco (botão novo aparecia), mas o service worker sem `downloads` tinha `chrome.downloads === undefined` → `Falha: Falha ao salvar o .ics no Downloads.` sem arquivo. No Edge da T-P09-010 o perfil era novo (1.2.0 com `downloads`). Não era bug de engine Dia × Edge. **Correção:** `/api/ics` continua no background (token só no fetch local); o background devolve os bytes em `base64`, o popup cria **blob URL** e salva por `chrome.downloads.download` (`conflictAction:"overwrite"`, `saveAs:false`) com **fallback `<a download>`** quando `downloads` não existe.
- **Entrega:** `extensao/manifest.json` 1.3.0 (permissões/hosts iguais; sem `key`/`tabs`/`cookies`/`<all_urls>`); `popup.js` auto-open no load (`iniciarPopup` guarda a aba Outlook alvo e chama `abrirApp` 1×; `#abrirApp` manual; `#btnDesligar` + `#resultadoDesligar`; offline `App offline: clique no ícone da extensão para abrir o app.`); `background.js` single-flight `abrirAppEmAndamento`, não foca janela na mesma janela do popup, handler `desligarServidor` → host `{acao:"desligar"}`, `baixarIcs` devolve `base64`; host `com.ctm.abrir` aceita exatamente `abrir`/`desligar` (chaves exatas; resto `acao nao permitida`); novos `ctm_desligar.py`/`ctm_processos.py` (GetExtendedTcpTable + Toolhelp32 + PEB/QueryFullProcessImageNameW + TerminateProcess; sem shell/janela; valida Python + `app.py` desta pasta/`.venv` antes de encerrar; porta com não-app → erro sem matar; já parado → `ja_parado`). O caminho "hub" foi medido com árvore de processo equivalente (venv -u app.py, cwd projeto), sem tocar em `%LOCALAPPDATA%\TrayProjects`. Testes 164/164, READMEs e DOCS 00/02/03 (lições r/s/t)/04. Sem tocar em `tray/`, `TrayProjects`, `app.py`, `web/`, `com.ctm.abrir.json`, `instalar.ps1`.
- **Medição independente do gestor (21/12 20:43–20:54; Dia 1.11.1.2 e Edge 159, perfis temporários isolados, extensão unpacked do mesmo caminho/ID):**
  - **Suíte 164/164 OK**; `node --check` OK nos 3 JS; causa raiz confirmada na leitura filtrada do `Profile 2`.
  - **Dia, item 1:** 8790 parada → abrir popup (aba em background com aba Outlook fixture ativa; depois popup ancorado via `chrome.action.openPopup()`) → auto-open em **3,6 s**, 1 listener (PID 30748 na reabertura; 19592 no 1º), 1 aba do app, `/api/status` 200 `total:24` (21–26/12/2026), `App iniciado e aberto.`/`App online`; cadeia listener → launcher `.venv\python.exe`, sem cmd/conhost e sem janela de console nova. Reabrir com app no ar → `App aberto.`, mesmo PID, 1 listener, 1 aba.
  - **Dia, item 3 (clique real de mouse no popup ancorado 340×600):** `#btnBaixarIcs` → `Baixado: ctm-2026-12-21.ics (24 eventos).`; download `complete` em `C:\Users\Marlon\Downloads\ctm-2026-12-21.ics`, 10.283 B, 24 `VEVENT`, URL `blob:chrome-extension://…` sem token, conteúdo igual ao `/api/ics` ignorando `DTSTAMP`; `#btnEnviar` → `Enviado: 24 eventos. Semana 21/12/2026 – 26/12/2026.` + `Baixado: …`, **1** download novo; `#btnBaixar` do app no Dia (JS `userGesture`; janela isolada `innerWidth 0`) → `ctm-2026-12-21 (3).ics` 10.283 B/24 `VEVENT` (artefato removido).
  - **Dia, item 2:** clique real `#btnDesligar` → `Servidor desligado.`, popup `App offline` + texto novo, 8790 sem listener, 0 `app.py` (`native-host.log`: `desligar desligado pid=19592`); reabrir popup → sobe de novo (3,6 s, 1 aba). Host direto: `ja_parado`; ações/chaves inválidas → `acao nao permitida`; dummy Python na 8790 imitando JSON do app → `processo na porta 8790 nao parece ser o app CTM desta pasta`, dummy vivo; servidor subido por `Abrir CTM.bat` → `desligado pid=28752`, porta livre, sem cmd/app.py órfão.
  - **Edge 159 (regressão, perfil temporário, popup ancorado 355×600):** auto-open 3,2 s; `Baixar .ics` → `Baixado…`, item `complete` 10.283 B/24 `VEVENT`, 1 aba; `Enviar` → `Enviado…` + `Baixado…`, **1** download novo.
  - **Estado final:** 0 tokens 32 hex em `logs\native-host.log`/`logs\ctm-8790.log`; 8790 parada (0 listener); 0 `app.py`; árvore limpa; `origin/master` = `dc135b7`; perfis/artefatos de teste removidos; `Profile 2` intocado.
- **Diferença declarada:** Dia em perfil temporário isolado (não `Profile 2`); clique físico na barra não automatizado (popup ancorado por `chrome.action.openPopup()` e como aba com Outlook ativa); `#btnBaixar` do app via JS `userGesture` no Dia isolado (layout 0×0).
- **Pendente único do Marlon:** `dia://extensions` → **Reload** na extensão "CTM — enviar semana ao app" (manifest `1.3.0`).
- **Estado:** ✅ **aceita em 21/12/2026** — 164/164; repo `dc135b7`; fonte: caderno `80 - CTM\DOCS\GESTOR\GESTOR.md` §"Sessão 21/12/2026 — T-P09-011"; relato `briefs/2026-12-21-if-20261221-005-relatorio.md`.

---

## T-P09-012 · P-09: TrayProjects — ícone do menu (cache do hub) e abertura rápida do menu (ordem IF-20261222-005) ✅

- **Aberta:** 2026-12-22 (ordem `IF-20261222-005`, fila aprovada, origem DEV via MegaMan; decisão 2026-12-21, teste físico do NMarlon no menu da bandeja).
- **Brief:** `briefs/2026-12-22-if-20261222-005-trayprojects-icones-velocidade.md` (registrado seq 77 antes do primeiro commit do intervalo; F3).
- **Problemas relatados no teste físico:** (1) ícones do menu continuam bugados na tela dele apesar da correção BMP/DIB da T-P09-009; (2) clicar no ícone da bandeja demora muito para abrir o menu.
- **Causas raízes medidas pelo gestor (22/12 ~03:40–03:45):** (1) o hub em execução (pid 6348, criado 21/12 09:44:09) carregou os ícones na cache de `Get-TrayIcon` (indexada só pelo caminho, sem invalidação) antes de os 5 ícones serem regenerados às 09:51:17 (commits 09:52:39) — o processo segue com os `Icon` antigos (frames PNG → ruído), enquanto `hub.ico` e o ícone do P-09 (09:42) são os novos. (2) `Update-HubMenu` no `Opening` do menu roda na thread da UI: medido em processo novo com as funções reais 10091 ms (frio) / 8454 ms (quente) para os 6 projetos; cada projeto é consultado 2× (`Update-HubMenu` + `Add-TrayProjectMenu`); o P-09 parado custa o timeout inteiro (2 s × 2) porque conexão loopback recusada demora ~2 s neste Windows; WMI (`Win32_Process`) em posse/heartbeat e o `command` health (`opencode-cli service status`) somam centenas de ms; o timer de 10 s também roda `Invoke-TrayWatchdog` na UI (CPU do hub ~4244 s).
- **Escopo:** corrigir a cache de ícone (assinatura caminho + mtime + tamanho); snapshot de status em background fora da UI (menu renderiza do snapshot, sem health/WMI/HTTP no `Opening`, sem checagem duplicada); manter watchdog e ações reais; instalar em `%LOCALAPPDATA%\TrayProjects\app`, reiniciar o hub e medir antes/depois; evidência visual do menu; testes e docs. Reescrita em outra tecnologia só com aprovação nova (não é o caso).
- **Solução implementada (A — baixo risco, mantém PowerShell 5.1/WinForms e o contrato do manifesto):** `Get-TrayIcon` revalida a cache por caminho + `LastWriteTimeUtc.Ticks` + `Length` (recria o `Icon` quando o arquivo muda); `Get-TrayIconBitmap` cacheia o bitmap e devolve clone por item; worker em runspace de background (ciclo ~6 s, single-flight, `command` health com cache de 15 s) publica snapshot sincronizado e roda o watchdog reaproveitando health/status do mesmo ciclo; `Opening` só lê snapshot + ícones (zero HTTP/WMI/CLI na thread da UI); `Add-TrayProjectMenu` aceita `-Status`; ações recalculam real (`-NoCache`) e acordam o worker. B (só cortar timeout/duplicidade) insuficiente; C (reescrever) desnecessária.
- **Entrega (OpenCode):** commit `20e7628` (`OPENCODE-P09`, trailer `Ordem: IF-20261222-005`, push OK), 9 arquivos: `tray/tray_core.ps1`, `tray/hub.ps1`, `tray/tray.ps1`, `testes/test_tray.py` (+80), `tray/README.md`, `DOCS/00-INDICE.md`, `DOCS/02-ARQUITETURA.md`, `DOCS/03-ERROS-E-APRENDIZADOS.md` (lições (u),(v)), `DOCS/04-TAREFAS.md` (bloco T-P09-012 no repo). `Instalar-Tray.ps1` rodado; hub reiniciado (pid 6348 → **30764**; `hub.log`: `2026-12-22 03:55:05 [hub] hub iniciado (pid 30764, 6 projeto(s))`); `app\tray_core.ps1`/`app\hub.ps1` = repo (md5 `fb8c69b0…` / `1e3e02e0…`).
- **Aceite (medição independente do gestor, 22/12 04:0x):** suíte **169/169 OK**; harness do gestor com o núcleo instalado (worker de snapshot real) → **275 ms** (1ª rodada, JIT) / **80 ms** quente (antes: 10.091/8.454 ms; OpenCode mediu 12.320/10.828 → 141–160 ms), 6/6 status conferindo (5 `no ar`, P-09 `fora do ar`); prova de invalidação de ícone no mesmo processo (ICO PNG antigo do P-05 → ruído; sobrescrito por DIB atual → barras verdes limpas; `ReferenceEquals=False`); PNGs do menu renderizado (WinForms equivalente declarado) com 6 projetos e ícones limpos + submenu P-09 (`Abrir o app` habilitado, `Reiniciar serviço` desabilitado, `Iniciar com o Windows`, `Abrir pasta de logs`) conferidos no olho; ações reais pelo OpenCode: `Abrir o app` → 3,9 s, HTTP 200, `pids.json` p09, `Text=no ar`; `Parar serviço` → 0,9 s, `fora do ar`, 0 listener, 0 `app.py`. Estado final: P-09 parado, hub pid 30764 vivo, `git` limpo, `origin/master` = `976dabd` (caderno) / `20e7628` (execução).
- **Estado:** ✅ **aceita em 22/12/2026** — relato `briefs/2026-12-22-if-20261222-005-relatorio.md`; caderno `80 - CTM\DOCS\GESTOR\GESTOR.md` §"Sessão 22/12/2026 — T-P09-012". **Passo único do Marlon:** clicar no ícone da bandeja e conferir os ícones limpos e a abertura rápida do menu.

---

## T-P02-020 · P-02: boot quebrado pelo Smart App Control (DLL do SQLAlchemy) ✅

- **Aberta:** 2026-12-02 (ordem direta do DEV: "verifique esse bug e corrija-o").
- **Sintoma:** uvicorn morria no import com `ImportError: DLL load failed while importing _result_cy: Uma política de Controle de Aplicativo bloqueou este arquivo.`
- **Causa raiz (medida):** Smart App Control ativo (`HKLM\SYSTEM\CurrentControlSet\Control\CI\Policy\VerifiedAndReputablePolicyState = 1`, política `VerifiedAndReputableDesktop`). CodeIntegrity 02/12 11:55:40, eventos 3077/3033/3118, bloqueando o `python.exe` do `.venv` ao carregar `sqlalchemy\engine\_result_cy.cp311-win_amd64.pyd`. Bloqueio intermitente; não era defeito do app. A mesma política já barrou `Pathway PDF TTS.exe` (02/12 11:59), instalador do FileZilla (30/11) e `browse.exe` carregado pelo `opencode-cli` (19/11).
- **Briefs:** `briefs/2026-12-02-p02-sac-sqlalchemy-plano.md` (modo plano), `...-build.md` (build aprovado) e `...-fix-heading.md` (correção de doc).
- **Entrega (OpenCode):** `e505f44` — os 8 `.pyd` do SQLAlchemy renomeados para `.pyd.disabled` na venv, passo idempotente em `scripts/setup.ps1` (filtro `*.pyd`, só com irmão `.py`, falha alto se travado), `DOCS/ERRORS_LEARNINGS.md` e `DOCS/SETUP.md`; `21decca` — restaura cabeçalho perdido na seção de screenshot.
- **Medição independente do gestor:** `pyd=0`, `pyd.disabled=8`; `import app.main` → `IMPORT OK`; `_result_cy` resolvido de `_result_cy.py`; SQLAlchemy 2.1.8; uvicorn `--reload` porta 8015 → `Application startup complete`; `git status --short` só com `?? .scan_pass2_done` (pré-existente, intocado); autor `OPENCODE-P02 <p02@2gestor.local>`.
- **Aberto:** decisão sobre manter/desligar o SAC é do DEV → `Q-048`.
- **Fora de escopo:** reconstruir a venv, mudar política do Windows, DLLs de outras dependências (sem fallback puro-Python).

---

## T-P10-001 · P-10: planejamento completo do app (metodologia, UX, técnica, design, monetização)

- **Aberta:** 2026-12-06.
- **Escopo:** pesquisa com fontes + documentos de planejamento; **nenhum código de produção**.
- **Decisões do DEV (06/12):** app público local-first, sem conta/servidor; importação por GEDCOM/GEDZIP na v1; IA híbrida (BYOK + modelo local opcional), Android gratuito com anúncios (economia a estudar); empacotamento a decidir com prós/contras; MVP = importação + diagnóstico + máximo de análises.
- **Entregável:** `DOCS/P-10-Genealogia/` com plano, pesquisa, experiência/design, catálogo de análises, arquitetura e monetização; revisão do DEV; depois brief ao OpenCode só para copiar docs ao repo do projeto.
- **Aceite:** cada afirmação de mercado/API com fonte e data; custo de IA e receita de anúncio em faixas explícitas, sem número inventado; decisões registradas com prós e contras.
- **Estado:** 🟡 em andamento (pesquisa).

---

## T-P01-001 · P-01: "Live" do Hermes Agent não funciona no app mobile

- **Aberta:** 2026-12-08 (pedido do DEV).
- **Sintoma:** no Mono Hermes via Tailscale, a função "Live" do compositor não inicia.
- **Causa raiz medida:** o "Live" é o **GPT-Live** (voz full-duplex) e exige chave
  OpenAI direta; `resolve_gpt_live_status()` devolve `available:false` com
  `reason="no OpenAI API key"` nos perfis `manager-developer-hermes` e default.
  Não há `OPENAI_API_KEY`/`VOICE_TOOLS_OPENAI_KEY` em `.env` algum nem entrada
  `openai-api` no pool. O fallback `chained` também falha: `stt.provider=deepinfra`
  sem `DEEPINFRA_API_KEY`.
- **Decisão (Q-049):** o formulário expirou; default **B** aplicado em 08/12 —
  `stt.provider=local` nos perfis default e `manager-developer-hermes`; GPT-Live segue
  indisponível (falta chave OpenAI). A opção A segue aberta.
- **Briefs:** `briefs/2026-12-08-p01-t001-voz-local.md` e `...-t001b-correcao-doc.md`.
- **Caderno:** `P-01-Hermes-Mobile/GESTOR.md`.
- **Estado:** 🟡 config + motor local medidos em 08/12 (WAV → "Teste de voz do Hermes.", 2,65 s).
  **Falta:** testar a voz no celular e, se o DEV quiser GPT-Live, a chave OpenAI.

---

## T-P12-001 · P-12: feedback do FileFuse não envia — endpoint próprio + app

- **Aberta:** 2026-12-10 (pedido do DEV: "clico em enviar e não faz nada").
- **Causa raiz medida:** `src/feedback.rs` exige `telegram_config.json` (gitignored, ausente
  na máquina, no zip 0.2.1 e sem env var) e falha antes de qualquer HTTP. Segundo defeito:
  a mensagem de falha usa `feedback.return_error` = "Não foi possível retornar ao aplicativo
  principal.", em verde — o usuário lê como "nada".
- **Decisão do DEV (10/12):** destino = banco MySQL `marlo470_filefuse` da HostGator, via
  endpoint PHP no site (`POST /api/feedback.php`). Telegram descartado (token no binário);
  Supabase descartado pelo DEV depois de ver a opção.
- **T-P12-001a (site) — CONCLUÍDA e publicada:** commit `38212bb` (`OPENCODE-P12`);
  deploy 96 arquivos; setup cria `feedback`; `POST` válido → `201`; `GET` com token →
  `{"ok":true,"linhas":1}`; `POST {}` → `400`; `GET` sem token → `404`.
- **T-P12-001b (app) — CONCLUÍDA em 10/12:** commit `aa53caa` (`OPENCODE-P12`);
  `cargo test` 39 verdes; teste real no endpoint `Ok`; banco em 2 linhas; binário em
  `target/release/filefuse.exe`. Falta o teste visual da UI (clique) e a decisão de release.
- **T-P12-001c (UI) — CONCLUÍDA e validada pelo gestor em 10/12:** commit `8407d01`;
  a FeedbackView usava bindings one-way e o Rust lia os campos vazios (o clique falhava
  na validação sem mostrar nada). Correção: `<=>` nos 5 campos e status em
  `feedback-status-message`. Clique real no binário novo → "Feedback enviado" na barra e
  banco de 3 para 4 linhas.
- **T-P12-002a (release 0.2.2) — CONCLUÍDA em 10/12:** commit `e15a73e`, tag `v0.2.2`
  no origin, zip de 14.088.435 B (`02eb10d5…2498`), teste de UI
  `feedback_ui_envia_pela_janela` verde. O Release no GitHub falhou no CI por falta do
  `planning/frases_bemvindo.json` (nunca versionado) — T-P12-002c corrige.
- **T-P12-002b (site) — CONCLUÍDA e medida:** commit `f8c241b`; página sem `0.2.1`,
  zip no ar com `Content-Length 14088435` e hash idêntico ao local; home `200`.
- **T-P12-002c (catalogo de frases) — CONCLUÍDA:** commit `92ae59e` versiona
  `planning/frases_bemvindo.json` (3.096 frases) e move a tag `v0.2.2`; o `cargo test`
  do CI passou e o **Release `v0.2.2` foi publicado** com os 3 exes + `SHA256SUMS.txt`
  + 4 `.sig`; os hashes baixados do Release batem com o `SHA256SUMS.txt` do Release.
  `Verify signatures` do workflow saiu `skipped` — dívida registrada.
- **T-P12-003 (updater) — CONCLUÍDA e medida em 11/12:** o defeito era o repo privado
  (`404` sem token). Correção: repo pública `NMarlon/FileFuse-Releases` só de artefatos +
  secret `RELEASES_PAT`; app `0.2.3` com `REPOSITORY = "FileFuse-Releases"`; workflow com
  `timeout 60`, `Verify signatures` ativo e publish na repo pública.
  Medido: `/releases/latest` **sem token** → `200` com `v0.2.3` e 8 assets; teste real
  `update_publico_encontra_versao_nova` → `ok`; download anônimo com SHA256 igual ao
  `SHA256SUMS.txt`; site na 0.2.3 com hash idêntico. **Validação do DEV (17/12/2026):**
  testou a 0.2.3 da pasta `releases/0.2.3` e aprovou — *"parece ok pra mim"*. **FECHADA.**
- **Riscos abertos:** Rust/SDK/Build Tools instalados na máquina pelo executor;
  `planning/frases_bemvindo.json` agora versionado (1,2 MB — resolvido em T-P12-002c);
  CI de `fmt`/`clippy` falha por dívida antiga em `src/compiler.rs` e
  `src/bin/filefuse-signer.rs`; `Verify signatures` ativo desde a 0.2.3 (success no run
  `48796765636`).
- **Caderno:** `DOCS/GESTOR.md` no repo do projeto (medições, validação e rollback);
  validação registrada no commit `120e70c` (`OPENCODE-P12`) — também sincronizou
  `PENDENCIAS.md` (saíram os itens 3, 4 e 6, já resolvidos) e a linha do repositório
  de atualização em `DOCS/01-NOTAS-CERTIFICACAO.md`.
- **Estado:** ✅ FECHADA em 17/12 — DEV testou a 0.2.3 (pasta `releases/0.2.3`) e
  aprovou: *"parece ok pra mim"*; T-P12-001/002/003 concluídas. A linha `[TESTE P12]`
  permanece na tabela `feedback` (mais testes do DEV; ele apaga depois).

---

## T-P13-001 · P-13: estrutura inicial do repositório 4-Estudos

- **Aberta:** 2026-12-11 (pedido do DEV: pasta de estudos onde ele conversa com a IA —
  `docs/` para uso da IA, `Planejamento/` para o material dele).
- **Escopo:** `README.md` (mapa das duas pastas), `AGENTS.md` (convenções de escrita da
  IA), `docs/00-INDICE.md`; commit de `IDEA.md` e `Planejamento/Principal.md` como estão,
  sem editá-los. Sem push.
- **Decisões:** um arquivo por registro em `docs/` (`AAAA-MM-DD-<slug>.md`, cabeçalho
  `Data/Tipo/Temas`, índice atualizado); `Planejamento/` (com maiúscula, como o DEV criou)
  é área dele e a IA não toca; relações entre registros citadas no texto.
- **Entregável:** 3 arquivos escritos + 2 arquivos do DEV versionados + commit
  `OPENCODE-P13` no repo do projeto.
- **Aceite:** `git log -1` com identidade `OPENCODE-P13`; nada em `docs/`/`AGENTS.md`/
  `README.md`/`IDEA.md` pendente no `git status`; 6 arquivos em `git ls-files`; conteúdo
  literal do brief.
- **Brief:** `briefs/2026-12-11-p13-estrutura-inicial.md`
- **Caderno:** `DOCS/P-13-Estudos/GESTOR.md`
- **Estado:** 🟢 concluída em 11/12 — commit `3ad2e7e` (`OPENCODE-P13`), 6 arquivos versionados, medido pelo gestor na fonte; sem push.

---

## T-P13-002 · P-13: regras do DEV + listas + lições + Debate 1 (consciência)

- **Aberta:** 2026-12-11 (pedido do DEV: documentar a reflexão sobre consciência, passar
  pelos Funis de Verificação, criar listas de tarefas em andamento/futuras, arquivo de
  aprendizados e erros, e aplicar as regras de `Planejamento/Principal - IA Rules.md`).
- **Escopo:** `AGENTS.md` (+ regras), `README.md` (+ ponteiro), `docs/00-INDICE.md`
  (+ registros), `docs/01-TAREFAS.md`, `docs/02-APRENDIZADOS.md`,
  `docs/2026-12-11-consciencia-relacional.md`; versionar `Planejamento/Principal - IA Rules.md`
  e `Planejamento/Funis de Verificação.md`; registrar a remoção de `Planejamento/Principal.md`.
  Sem push.
- **Decisões:** arquivos fixos numerados (00–02) ≠ registros datados; Debate 1 com funil de
  prior art (James, Peirce, Ashby, Forman, IIT/GWT/HOT) e contestação (termostato,
  consciência sem objeto, problema difícil); dedupe feito antes de criar.
- **Entregável:** 6 arquivos escritos + 2 novos do DEV versionados + 1 remoção + commit
  `OPENCODE-P13`.
- **Aceite:** 10 arquivos em `git ls-files`; `Principal.md` fora do índice; gates de
  conteúdo; `git status` limpo; sem push.
- **Brief:** `briefs/2026-12-11-p13-sessao-1.md`
- **Caderno:** `DOCS/P-13-Estudos/GESTOR.md`
- **Estado:** 🟢 entregue em 11/12 — commit `55efb29` (`OPENCODE-P13`); 1 gate (`Funis de Verificação` ≥ 2) falhou por limiar errado do gestor, não por defeito do conteúdo; sem push.

---

## T-P13-003 · P-13: rodada 2 do Debate 1 (respostas do DEV + ampliação da tese)

- **Aberta:** 2026-12-12 (o DEV respondeu as 4 perguntas e ampliou a tese; pediu registrar
  o progresso, a direção e o ponto atual, seguindo as regras).
- **Escopo:** `docs/2026-12-12-consciencia-rodada-2.md` (novo); nota de estado e atualização
  das "Notas do executor" no Debate 1; `docs/00-INDICE.md`, `docs/01-TAREFAS.md`
  (consciência coletiva entra como futura, pedido explícito do DEV), `docs/02-APRENDIZADOS.md`
  (lições #7 e #8). Sem push.
- **Decisões:** rodada 2 em registro próprio, ligado ao Debate 1; contestação forte da nova
  definição (aprendizado vicário é Bandura, não consciência; autopoiese dá vida, não
  consciência; planta consciente é posição enativista, não consenso); IIT contestada com
  duas fontes verificadas; Mary e 2 Néfi registrados como fonte do DEV, não como prova.
- **Entregável:** 1 registro novo + 4 edições + commit `OPENCODE-P13`.
- **Aceite:** gates de conteúdo; `git status` limpo; sem push; nada editado em Planejamento/.
- **Brief:** `briefs/2026-12-12-p13-rodada-2.md`
- **Caderno:** `DOCS/P-13-Estudos/GESTOR.md`
- **Estado:** 🟢 entregue em 12/12 — commit `12a8951` (`OPENCODE-P13`), 11 gates OK, medido pelo gestor; sem push. Aguarda as 4 respostas do DEV para a rodada 3.

---

## T-P13-004 · P-13: rodada 3 do Debate 1 (RL, célula, simulação, fé, três eixos)

- **Aberta:** 2026-12-15 (respostas do DEV à rodada 2; pediu explicação do controle e as
  tarefas futuras "Entendimento" e "princípios e sistemas da fé").
- **Escopo:** `docs/2026-12-15-consciencia-rodada-3.md` (novo); nota de estado na rodada 2;
  `docs/00-INDICE.md`; `docs/01-TAREFAS.md` (rodada 3 em andamento; futuras 10–12). Caderno
  em `docs/GESTOR/GESTOR.md` (escrito pelo gestor). Sem push.
- **Decisões:** prior art verificada em 15/12 (Chalmers, Searle, von Uexküll, Ryle,
  Hutchins, Clark & Chalmers, Plutarco); 6 perguntas para a rodada 4; explicação do
  controle na seção 2.3 do registro.
- **Entregável:** 1 registro novo + 3 edições + commit `OPENCODE-P13`.
- **Aceite:** gates de conteúdo; `git status` limpo; sem push; nada em Planejamento/.
- **Brief:** `briefs/2026-12-15-p13-rodada-3.md`
- **Caderno:** `C:\MarlonScripts\4-Estudos\docs\GESTOR\GESTOR.md`
- **Estado:** 🟢 entregue em 15/12 — commit `3d111d7` (`OPENCODE-P13`), 10 gates OK, medido pelo gestor; sem push. Aguarda as 6 respostas do DEV para a rodada 4.

---

## T-P13-005 · P-13: rodada 4 do Debate 1 (definição do fim e da ação, valoração, emoções pedidas)

- **Aberta:** 2026-12-15 (respostas do DEV à rodada 3; definição nova; lista de temas futuros
  pedida por ele).
- **Escopo:** `docs/2026-12-15-consciencia-rodada-4.md` (novo); nota de estado na rodada 3;
  `docs/00-INDICE.md`; `docs/01-TAREFAS.md` (rodada 4 em andamento; futuras 13–20).
  Caderno `docs/GESTOR/GESTOR.md` (escrito pelo gestor). Sem push.
- **Decisões:** prior art verificada em 15/12 (Aristóteles, Newell & Simon, Suddendorf &
  Corballis, von Bertalanffy, Anscombe, Hume, Bratman, von Neumann & Morgenstern, Squire,
  Pavlov, LeDoux); 6 perguntas para a rodada 5; esclarecimento da "unidade consciente" na
  seção 2.3 do registro.
- **Entregável:** 1 registro novo + 3 edições + commit `OPENCODE-P13`.
- **Aceite:** gates de conteúdo; `git status` limpo; sem push; nada em Planejamento/.
- **Brief:** `briefs/2026-12-15-p13-rodada-4.md`
- **Caderno:** `C:\MarlonScripts\4-Estudos\docs\GESTOR\GESTOR.md`
- **Estado:** 🟢 entregue em 15/12 — commit `c0fd023` (`OPENCODE-P13`), 10 gates OK, medido pelo gestor; sem push. Aguarda as 6 respostas do DEV para a rodada 5.

---

## T-P13-006 · P-13: rodada 5 do Debate 1 + nota de pesquisa sobre valoração

- **Aberta:** 2026-12-15 (respostas do DEV à rodada 4; adição da eficácia; pedido de
  pesquisa sobre por que algo é negativo/positivo; pedido de guardar a pergunta da unidade;
  pedido de guardar "saber" para depois).
- **Escopo:** `docs/2026-12-15-consciencia-rodada-5.md` (novo);
  `docs/2026-12-15-valoracao-por-que-algo-importa.md` (novo); nota de estado na rodada 4;
  `docs/00-INDICE.md`; `docs/01-TAREFAS.md` (rodada 5 e pesquisa em andamento; futura 21).
  Caderno `docs/GESTOR/GESTOR.md` (gestor). Sem push.
- **Decisões:** prior art verificada em 15/12 (Peirce/James; Huxley; Scherer; Damasio;
  Schultz/Dayan/Montague; Kahneman & Tversky; Parfit; Moore; Bandura; LeDoux); 5 perguntas
  para a rodada 6; a pesquisa virou nota de estudo própria.
- **Entregável:** 2 registros novos + 3 edições + commit `OPENCODE-P13`.
- **Aceite:** gates de conteúdo; `git status` limpo; sem push; nada em Planejamento/.
- **Brief:** `briefs/2026-12-15-p13-rodada-5.md`
- **Caderno:** `C:\MarlonScripts\4-Estudos\docs\GESTOR\GESTOR.md`
- **Estado:** 🟢 entregue em 15/12 — commit `14e2bef` (`OPENCODE-P13`), 11 gates OK, medido pelo gestor; sem push. Aguarda as 5 respostas do DEV para a rodada 6.

---

## T-P13-007 · P-13: rodada 6, mapa matemático e regra do grafo (padrão do projeto)

- **Aberta:** 2026-12-15 (respostas do DEV à rodada 5; anexo sobre arbítrio/valoração/bem
  e mal; pedido de relações entre conceitos; pedido de tradução matemática em grafo,
  variáveis, operações, fórmulas — "IMPORTANTE ISSO... vire seu padrão").
- **Escopo:** `docs/2026-12-15-consciencia-rodada-6.md` (novo);
  `docs/2026-12-15-mapa-matematico-consciencia.md` (novo); `AGENTS.md` (regra do grafo e
  das relações); nota de estado na rodada 5; `docs/00-INDICE.md`; `docs/01-TAREFAS.md`
  (rodada 6, mapa, regra; futuras 22–23); `docs/02-APRENDIZADOS.md` (lições 9 e 10).
  Caderno (gestor). Sem push.
- **Decisões:** o mapa matemático é [hipótese] onde precisou escolher definição; escala
  g0–g5 proposta como leitura do gestor (a validar); 6 perguntas para a rodada 7; nomes
  oficiais: metacognição, meta-aprendizagem, akrasia, realismo×relativismo moral,
  teleonomia.
- **Aceite:** gates de conteúdo; `git status` limpo; `git ls-files` = 18; rev-list 15; sem push.
- **Brief:** `briefs/2026-12-15-p13-rodada-6.md`
- **Caderno:** `C:\MarlonScripts\4-Estudos\docs\GESTOR\GESTOR.md`
- **Estado:** 🟢 entregue em 15/12 — commit `1d4873c` (`OPENCODE-P13`), 13 gates OK, medido pelo gestor; sem push. Aguarda as 6 respostas do DEV para a rodada 7.

---

## T-P13-008 · P-13: rodada 7, mapa matemático v2, graus nomeados, vício e moralidade

- **Aberta:** 2026-12-16 (respostas do DEV à rodada 6 em dois anexos; pedido de nomear as
  categorias de graus; pedido de contexto para cada palavra; pedido de modelo matemático;
  regras: contribuição própria por rodada, contexto, deduzir por si).
- **Escopo:** `docs/2026-12-16-consciencia-rodada-7.md` (novo);
  `docs/2026-12-16-mapa-matematico-consciencia-v2.md` (novo); `AGENTS.md` (3 regras novas);
  nota de estado na rodada 6; `docs/00-INDICE.md`; `docs/01-TAREFAS.md` (rodada 7, mapa v2,
  futuras 24–27); `docs/02-APRENDIZADOS.md` (lições 11 e 12). Caderno (gestor). Sem push.
- **Decisões:** nomes propostos — graus de estrutura, graus de representação, graus de
  propósito; escala = composição; escada L0–L4 [hipótese]; prior art verificada em 16/12
  (Turchin/metassistema, Simon 1962, autarkeia, Berridge & Robinson, Everitt & Robbins,
  Turing/parada, Schrödinger, Cannon, Moore, Benatar); 6 perguntas para a rodada 8.
- **Aceite:** gates de conteúdo; `git status` limpo; `git ls-files` = 20; rev-list 18; sem push.
- **Brief:** `briefs/2026-12-16-p13-rodada-7.md`
- **Caderno:** `C:\MarlonScripts\4-Estudos\docs\GESTOR\GESTOR.md`
- **Estado:** 🟢 entregue em 16/12 — commit `3beb1c9` (`OPENCODE-P13`), 16 gates OK, medido pelo gestor; sem push. Aguarda as 6 respostas do DEV para a rodada 8.

---

## T-P13-009 · P-13: manual de regras (docs/00-REGRAS.md) + apontadores + nota de notação

- **Aberta:** 2026-12-16 (DEV: "crie um arquivo com todas as regras que eu estou passando
  e que eu passei... para que todas as IAs leiam esse arquivo e cumpram"; "faça uma lista
  de tarefas que você, como IA, vai executar... estabeleça isso também como regra"; "dá
  uma relida nos arquivos que você escreveu desse negócio da escada").
- **Escopo:** `docs/00-REGRAS.md` (novo); `AGENTS.md`; `docs/00-INDICE.md`;
  `docs/01-TAREFAS.md` (linha 14 + futura 28); `docs/02-APRENDIZADOS.md` (lição 13); nota
  de notação na rodada 7 e no mapa v2. Caderno (gestor). Sem push.
- **Aceite:** `git ls-files` = 21; rev-list 21; gates de conteúdo; status limpo.
- **Brief:** `briefs/2026-12-16-p13-regras.md`
- **Estado:** 🟢 entregue em 16/12 — commit `f74bdcf` (`OPENCODE-P13`), gates OK, medido pelo gestor; sem push.

---

## T-P13-010 · P-13: plano de organização do acervo (livro didático + mapa) — só plano

- **Aberta:** 2026-12-16 (DEV: "faça um plano de como vão organizar os arquivos... coloque
  ele no modo planejamento, manda ele fazer um plano, depois me apresente, e aí então eu
  autorizando, eu mando você executar").
- **Escopo:** OpenCode com `-Agent plan` (somente leitura) a partir de
  `briefs/2026-12-16-p13-plano-organizacao.md`; gestor apresenta o plano ao DEV; execução
  só depois da autorização.
- **Regra:** não mover, renomear nem criar estrutura antes da autorização.
- **Estado:** 🟢 autorizada pelo DEV em 16/12 ("Autorizado!") — execução em T-P13-011.

---

## T-P13-011 · P-13: organização do acervo (Opção C) — execução em 3 etapas

- **Aberta:** 2026-12-16 (DEV: "Autorizado!" ao plano da T-P13-010; pediu também ler o
  `2-Gestor` como gestor).
- **Etapas:** 1) `git mv` dos 10 registros para `docs/historico/` + refs em índice/tarefas;
  2) livro parte 1 (guia, modelo, cap. 1–3 = 17 arquivos); 3) cap. 4–6 + 99 + `MAPA.md` +
  edições em 00-INDICE, 00-REGRAS, AGENTS, README, 01-TAREFAS, 02-APRENDIZADOS (19 novos).
- **Briefs:** `briefs/2026-12-16-p13-organizacao-etapa1.md`, `-etapa2.md`, `-etapa3.md`
- **Aceite:** `git ls-files` = 57 ao fim; `docs/livro` = 35; 27 verbetes com `id`;
  `MAPA.md` com busca, perguntas, trilha, grafo, lacunas; histórico intacto; sem push.
- **Estado:** 🟢 entregue em 16/12 — commits `20cad0e`, `68e51bc`, `714da39` (`OPENCODE-P13`), conteúdo OK em todos os gates (3 relatos PARCIAL só por contagem errada do gestor no aceite); `git ls-files` = 57; sem push.

---

## T-054 · Transversal: emoji no início do título das sessões do Hermes Agent 🟡

- **Aberta:** 2026-12-14 (pedido do DEV na sessão de gestor: "colocar um emoji equivalente
  no início de cada sessão", para achar a sessão de olho na lista do app).
- **Escopo:** aprovado por ele no formulário de 14/12 — **as 86 sessões que já têm título,
  em todos os perfis que as tiverem**. Não gera título para as 367 sem título (isso é
  decisão de conteúdo, fica para pedido explícito).
- **Medido antes (14/12, leitura):** 9 bancos de sessão, 938 sessões, 455 visíveis no app,
  **86 com título**, **0 com emoji**. Título em `sessions.title`; `hermes sessions rename`
  custa ~18 s de startup por chamada (86 renames ≈ 26 min), então o caminho é SQL direto
  com backup.
- **Decisão editorial:** mapa `cache/emoji-titles.tsv` — 86 linhas, uma decisão por sessão,
  nenhuma no fallback. Formato `emoji + espaço + título original`, resto do título intacto.
- **Entregável:** `scripts/sessao-emoji.py` (stdlib) com `--dry-run` (padrão),
  `--apply` (backup JSON antes de gravar, `title_source='user'`, idempotente, trava de
  deriva) e `--restore`. Executor testa em **cópia** do banco; o `--apply` real é ato do
  gestor.
- **Brief:** `briefs/2026-12-14-t054-emoji-titulos-sessoes.md`
- **Aceite:** `--help` exit 0; dry-run no mapa real com
  `RESUMO  PENDENTE=86` e exit 0; `hermes -p researcher sessions list | grep -c "📚"` = 0
  depois do dry-run; roteiro de cópia (apply/idempotência/restore) colado no relatório;
  commit `OPENCODE-T054`.
- **Estado:** ✅ **concluída em 14/12 09:41**, medida na fonte pelo gestor.
  `--apply` real: `RESUMO PENDENTE=0 APLICADO=86 JA_APLICADO=0 DERIVA=0 NAO_ENCONTRADA=0 ERRO=0`,
  exit 0. Segunda passada: `JA_APLICADO=86` (idempotente). Conferido pelo leitor do próprio
  app: `hermes sessions list` mostra `🗺️`, `📦`, `🧭`, `🐛`, `📚`, `🎨`; `hermes -p researcher`
  mostra `📚`; `hermes -p matematico` mostra `🔬`/`⚙️`. Contagem por banco:
  default 56 · manager 22 · matematico 5 · ctm-p06 1 · pdf-tts 1 · researcher 1 = **86**.
  Backup das 86 linhas originais em `cache/backups/emoji-titles-20261214-094115.json`
  (rollback: `python scripts/sessao-emoji.py --restore <backup>`). Script em `scripts/sessao-emoji.py`
  (commit `b109184`, `OPENCODE-T054`). **Desvio registrado:** o commit do executor varreu 6
  arquivos que estavam staged de outra sessão (índice compartilhado) — conteúdo preservado,
  autoria errada; história não foi reescrita (E-057).

---

## T-P14-001 · P-14: travamento do Hermes Agent com 2+ sessões simultâneas — diagnóstico e solução 🟡

- **Aberta:** 2026-12-16 (pedido do DEV nesta sessão de gestor).
- **Escopo:** descobrir a causa medida do travamento (UI 30 s timeout em `session.resume` /
  `GET /api/sessions/*/messages` / `/api/model/info` enquanto outra sessão roda turno), pesquisar
  upstream e entregar a solução (config, higiene de bancos/processos, atualização).
- **Caderno:** `C:\MarlonScripts\1-Mini-Projetos\Hermes Agent\Fix\Double sessions fix\GESTOR.md`.
- **Contexto já verificado:** gateway único PID 18912 multiplexando 9 perfis (~760 MB, 141 threads,
  ~2,9 núcleos com 2 agentes); web server PID 22084 :80; 3 pares fantasma de `hermes serve`;
  manager state.db 365,6 MB + WAL 67,1 MB (state_meta 54,7 MB de admission results); raiz 422 MB;
  `auxiliary.compression.context_length: 65500` em 6 configs; `tools.approval.timeout: 9999999`
  (warning a cada 1 s); issues #153727, #149903, #159239, #150103, PR #148737; local v0.23.5
  (`a428f534`) vs release v1.0.5 de 16/12.
- **Entregável:** diagnóstico em `DOCS/DIAGNOSTICO.md` + solução em `DOCS/SOLUCAO.md` (na pasta do
  projeto), correções aplicadas com antes/depois medido e rollback escrito.
- **Estado:** ✅ **CONCLUÍDA 16/12 15:25 — medido.** Causa: gateway único multiplexando 9 perfis
  (188 % de um núcleo com 2 agentes; sessão de ~400 mil tokens) ⇒ timeouts de 30 s no Desktop;
  classe de #153727/#149903/#159239/#150103/PR #148737. Aplicado: (1) removido
  `auxiliary.compression.context_length: 65500` (6 configs); (2) `approvals.timeout`
  9999999→999999 (7 perfis); (3) mortos 3 pares fantasma de `hermes serve`; (4) update Store
  v1.0.5 (Marlon) + gateway 18912→29436 (1.0.5, schema migrado, `sessions.project_id`); (5)
  binding antigo da sessão `20260604_125535_55acda` regravado (SID novo) → 403 em loop parou
  (último 15:20:46; 8 491 no total). Medição pós-update (`scripts/medir.py`, OPENCODE-P14):
  `/api/status` 303 ms (era 1 137), serve 313 MB/24 threads (era 478/75), 0 timeouts após o
  restart. Opcional pendente: `sessions optimize` com o app fechado. Relatório:
  `briefs/2026-12-16-p14-relatorio.md`; docs: `1-Mini-Projetos/Hermes Agent/Fix/Double sessions
  fix/DOCS/{DIAGNOSTICO,SOLUCAO}.md`.

## T-P15-001 · P-15: acesso remoto ao Hermes API server via Tailscale 🟢

- **Aberta:** 2026-12-17 (pedido do DEV nesta sessão de gestor).
- **Escopo:** `.env` do Hermes com `API_SERVER_ENABLED=true` + `API_SERVER_KEY` (64 hex, gerada se ausente); API server escutando em `127.0.0.1:8642` com linha no log; teste autenticado `GET /api/sessions`; `tailscale serve --bg http://127.0.0.1:8642` (tailnet only, sem Funnel).
- **Caderno:** `DOCS/P-15-Hermes-API-Server/GESTOR.md`.
- **Contexto já verificado:** gateway default-profile multiplexer PID 29436 (v1.0.5); `hermes -p default config env-path` = `C:\Users\Marlon\AppData\Local\hermes\.env`; nenhum `.env` tinha `API_SERVER_KEY`; Tailscale Serve já ocupava 443 (OpenCode 28894), 8443 (Hermes 80) e 8444 (webapp 9120).
- **Estado:** ✅ **CONCLUÍDA 17/12 11:59 — medido.** `API_SERVER_ENABLED=true` e `API_SERVER_KEY` (64 chars) no `.env` default (backup `.env.bak-20261217T115504`). O gateway recarregou o `.env` a quente (watcher 30 s): `gateway.log` 11:55:20 `[Api_Server] API server listening on http://127.0.0.1:8642 (model: hermes-agent)` e `api_server connected`; `netstat`: `127.0.0.1:8642 LISTENING PID 29436`. `GET /api/sessions` com Bearer → **200**, 43 sessões (`limit 50`, `has_more=false`); sem auth → 401. Via tailnet `https://marlon-dell-pc.tail6ded59.ts.net/api/sessions` → 200, 43, 0,395 s. `tailscale serve status`: 443 → 127.0.0.1:8642 (tailnet only), 8443 → 80, 8444 → 9120; sem Funnel. **Ressalva:** o comando exato substituiu o handler 443 anterior (OpenCode `127.0.0.1:28894`, que segue local 200). Relatório: `briefs/2026-12-17-p15-relatorio.md`.

## T-P15-002 · P-15: expor a API do Hermes em HTTPS :10000 preservando 443/8443 🟢

- **Aberta:** 2026-12-17 (pedido do DEV).
- **Escopo:** não alterar 443 (OpenCode) nem 8443; adicionar `tailscale serve --bg --https=10000 http://127.0.0.1:8642`; validar 401/200 local e 401 `gateway_auth_error` via tailnet; sem Funnel; não mostrar a chave.
- **Estado:** ✅ **CONCLUÍDA — medido.** Status inicial: `443 → 127.0.0.1:28894`, `8443 → 127.0.0.1:80`, `8444 → 127.0.0.1:9120`. Adicionado `:10000 → 127.0.0.1:8642` (exit 0). Local sem chave → 401; com Bearer do `.env` → 200, 43 sessões (`has_more=false`); `https://marlon-dell-pc.tail6ded59.ts.net:10000/api/sessions` sem chave → 401 `application/json`, `type: gateway_auth_error` (não HTML). Status final: 4 rotas, todas `(tailnet only)`; sem Funnel. Relatório: `briefs/2026-12-17-p15-relatorio-ajuste.md`.

## T-P13-012 · P-13: Debate 2 — margem que abre dualidade (registro, pesquisa, verbete, MAPA)

- **Aberta:** 2026-12-21 (ordem direta do DEV via MegaMan, **sem order_id**; trailer
  `Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)`; Q-055).
- **Escopo:** registrar o princípio em registro datado NOVO
  (`docs/historico/2026-12-21-margem-e-dualidade.md`, Tipo debate) com as palavras do DEV
  (áudio de 6min31s, restituição pela ponte), a perspectiva do MegaMan (outra IA) e a da
  IA de estudos (contribuição própria + tradução matemática); Funis de Verificação por
  tópico com contestação; 6 perguntas; verbete novo
  `docs/livro/03-aprendizado-e-instinto/margem-e-dualidade.md`; relações em 5 verbetes
  (`escolha`, `forca` — nota de notação força ativa q ≠ w_f —, `habito-e-automatismo`,
  `aprendizado-e-memoria`, `representacao`); `_capitulo.md` do cap. 3; MAPA (integrar
  sobre a alteração de formatação pendente — não reverter), índice, tarefas, aprendizados.
  **Não é rodada 8 do Debate 1** (consciência segue aguardando as 6 perguntas da rodada 8).
- **Brief:** `briefs/2026-12-21-p13-margem-dualidade.md`
- **Estado:** 🟢 entregue em 21/12 — commit `2103088` (`OPENCODE-P13`), 12 arquivos;
  `git ls-files` = 59; log `logs/oc-20261221-133206.log`; sessão OpenCode
  `ses_d668dd010ffe3haADe0UJ54gMQ`; push `faa55b7..2103088` e caderno `fa37c40` (`main`).
  Medido pelo gestor: todos os gates de conteúdo OK (blocos 1 e 2 idênticos ao brief);
  execução reportada `PARCIAL` só por `?? logs/` (diretório de log do runtime do OpenCode,
  não commitado). Relatório: `briefs/2026-12-21-p13-relatorio.md`.


## T-P16-001 · P-16: MacroHard Todo local (portable + instalador), celular via Tailscale/WebDAV e docs das 3 features 🟢

- **Aberta:** 2026-12-22 (ordem `IF-20261222-003`, origem DEV via MegaMan, decisão 2026-12-21 20:00).
- **Escopo:** criar perfil/gestor P-16 e registrar o projeto; fork + repo novo no GitHub do NMarlon; MacroHard Todo rodando local pelo caminho simples (portable + instalador); acesso pelo celular (Tailscale/WebDAV); docs das 3 features no repo (abrir/rodar, celular, plano HostGator); sem migrar tarefas reais do Microsoft To Do nem nada para a HostGator.
- **Brief:** `briefs/2026-12-22-p16-macrohard-todo.md`.
- **Estado:** 🟢 concluída em 22/12 — `IF-20261222-003` (commit `03d7982`, 13 arquivos em `local/` + `docs/GESTOR.md`, push, veredito sem_achado seq 68) + correção `IF-20261222-004` (commit `39b2bf2`, porta 8789, push) + `IF-20261222-008` (WebDAV na HostGator: commits `5675352`/`1f03dbc`, endpoint `https://techfinder.dev.br/macrohard-dav/mht` no ar). Provas do Gerente: unit 19/19; `e2e` 28/28 em `127.0.0.1:8789` e `https://marlon-dell-pc.tail6ded59.ts.net:8445`; `401` sem auth local, Tailscale e HostGator; `e2e` 28/28 e ciclo MKCOL/PUT/GET/304/412/204 no endpoint HostGator (16:12Z); servidor `pythonw` LISTENING 8789; app instalado abre (`MacroHard Todo`, Responding); portátil `5.252.365 B`, instalador `15.629.312 B`. Pendências fora do escopo: teste no Android físico e clique Test connection/Save & Sync na UI (passo do DEV), migração das tarefas reais do Microsoft To Do (exige aprovação), `ETag` no `201` bloqueado pelo Cloudflare.


## T-P16-002 · P-16: sync do app no WebDAV local/Tailscale e tarefas novas via CLI oficial `todo` 🟢

- **Aberta:** 2026-12-23 (ordem `IF-20261223-003`, origem DEV via MegaMan, decisão 2026-12-23 00:57 — "Sim! Pode atualizar tudo!").
- **Escopo:** configurar no app a URL WebDAV local/Tailscale, usuário `marlon` e a senha do `webdav.env` local; rodar o sync pelo app para criar o `data.json` remoto no servidor local; adicionar via CLI oficial `todo` a lista `📆 Planejamento Semanal` (1 tarefa) e 11 tarefas na lista `👨‍🏫 Distrito 48B POR6`, com leitura de volta. Fora do escopo: HostGator/site Tech Finder, migrar tarefas do Microsoft To Do, UI do celular.
- **Brief:** `briefs/2026-12-23-p16-sync-webdav-e-tarefas.md`.
- **Estado:** 🟢 concluída em 23/12 — OpenCode (log `logs/oc-20261223-p16-sync-webdav-e-tarefas-3.log`, exit 0) fechou o app, trocou só `settings.webdavUrl` para `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht`, regravou a credencial (target `webdav-password.MacroHardTodo`, UTF-16LE sem nulo, `igual: True`) e reabriu o app; o Gestor reiniciou o servidor local 8789 e restaurou o `tailscale serve :8445` (estavam fora do ar) e o app sincronizou (`lastSyncAt` 02:17:53; `GET .../mht/MacroHardTodo/data.json` 200, 378.446 B; `PROPFIND` lista `data.json`). CLI `todo` (0.4.2): lista nova `📆 Planejamento Semanal` = `list_c5c20e0e-00a1-45e5-a178-dc510ca53f7b` (decisão: não é a `📆 Planejamento Semanal (AGENDAR)`, mantida intacta) com `👞 Engraxar o sapato` = `task_32a254a3-cec6-4d86-a6e3-84a77ea5d051`; 11 tarefas na `👨‍🏫 Distrito 48B POR6` (`list_3233e4c8-90ce-49d7-83e5-234864bf7344`, 19 → 29 ativas; títulos exatos conferidos); leitura de volta `todo tasks --list` 1 + 29; app local puxou (40 listas, 504 tarefas). Relato: `briefs/2026-12-23-p16-sync-webdav-e-tarefas-relatorio.md`.
- **Adendo 2026-12-23 01:46 (mudança de rumo do DEV) e correção no HostGator:** o DEV mudou o rumo: oficializar SOMENTE o HostGator (`https://techfinder.dev.br/macrohard-dav/mht`), não o WebDAV local. O Gestor refez a AÇÃO 2 no HostGator pelo CLI `todo` 0.4.2 (OpenCode bloqueado por EPERM nesta máquina; nada delegado): lista nova `📆 Planejamento Semanal` = `list_4b98f475-71cf-4097-8fe4-8e466cc4ca8d` (a `(AGENDAR)` intacta) com `👞 Engraxar o sapato` = `task_7b6940fd-10b2-4df8-8c35-174324e8a482`; 11 tarefas na Distrito 48B POR6 (19 → 30); total 492 → 504; 492/492 preexistentes presentes; `data.json` HostGator 370.942 → 382.380 B com `deviceId`/`settings.webdavUrl` preservados. **Encerramento do WebDAV local NÃO efetivado:** `127.0.0.1:8789` escuta (PID 37336, criado 02:16) e `tailscale serve` mantém `:8445`; autostart ativo (Startup + Run); `sync-data` local sem `data.json` (só `attachments/` vazia). App deste PC aponta para a URL local/Tailscale (`lastSyncAt` 1798003343116) e não baixa do HostGator (`error sending request`). Relato: `briefs/2026-12-23-p16-hostgator-12-tarefas-relatorio.md`; veredito do Fiscal seq 126 (sem_achado, pausa=false, com exceção F2 registrada seq 123).


## T-P16-003 · P-16: app do PC no WebDAV oficial HostGator + sync + remover autostart local 🟢

- **Aberta:** 2026-12-24 (ordem `IF-20261224-005`, origem DEV via MegaMan, decisão 2026-12-23 11:53; fila aprovada pos. 24.5).
- **Escopo:** apontar o app MacroHard Todo do PC para o WebDAV oficial HostGator (`https://techfinder.dev.br/macrohard-dav/mht`), fazer o sync funcionar e remover o autostart local (`MacroHard Todo - Sincronizacao.lnk`). Fora do escopo: apagar duplicatas no HostGator, mexer no servidor local/sync-data, código.
- **Brief:** `briefs/2026-12-24-p16-hostgator-app-sync-autostart.md` (sha256 `6889153901f2…`), registrado antes de qualquer commit.
- **Estado:** 🟢 concluída em 24/12 — OpenCode (`opencode/deepseek-v4.1-flash-free`, log `logs/oc-20261224-p16-hostgator-app-sync-autostart.log`, exit 0): backup do `todo-data.json` (383.017 B, sha256 `41157750…`), `settings.webdavUrl` → HostGator, retirada do DB local da cópia duplicada de 12 tarefas + 1 lista (não enviada ao HostGator), credencial do Windows regravada (target `webdav-password.MacroHardTodo`) e app reaberto (PID 37292). Sync às 06:30:23Z (`lastSyncAt` 1798093823408): app e HostGator com 69 listas/816 tarefas/4 grupos (ETag/sha256 `9ce3f78d…`, 530.812 B); 816 IDs idênticos (0 criadas, 0 removidas); 18 tarefas de `🎒 Coisas pra o CTM` desmarcadas no PC (`completed` true→false) subiram ao HostGator; 4 listas só com `updatedAt`/`updatedBy`; 0 linha nova de falha no `app.log`; `MacroHard Todo - Sincronizacao.lnk` (sha256 `13070cc2…`) fora da pasta Startup; `HKCU\Run\MacroHard Todo` preservado; 8789/8445 sem LISTEN; `tailscale serve` sem `:8445`. Medição independente do gestor: GET HTTPS próprio 200/530.812 B/sha256 = ETag, `todo-data.json` local difere do remoto só em `settings.lastSyncAt`, 0 vazamentos de senha. Falha histórica `error sending request` (23/12 01:52–01:54) não se reproduziu; causa raiz não identificada. Caderno: `MacroHard-Todo` commit `05eb650` (push ok); evidência em `...\profiles\macrohard-p16\cache\scratch\p16-ev-hostgator-sync-20261224\`. Relato: `briefs/2026-12-24-p16-hostgator-app-sync-autostart-relatorio.md`. As 12 cópias oficiais duplicadas seguem no HostGator (decisão do DEV).

## T-P16-004 · P-16: trazer a correção AltGr+W (issue #37, v0.4.3-beta.2) para o fork e testar 🟢

- **Aberta:** 2026-12-24 (ordem `IF-20261224-006`, origem DEV via MegaMan, decisão NMarlon 2026-12-23 11:58; fila aprovada pos. 28).
- **Escopo:** trazer a correção do issue #37 (v0.4.3-beta.2: atalhos globais opt-in, sem `Ctrl+Alt+W` fixo no startup) para o `master` do repo de trabalho por merge do upstream e testar de verdade (npm test, vitest do shortcut, verify.mjs, cargo check/test). Fora do escopo: instalar/atualizar o app do PC, gerar instalador/portátil, release/tag, push em upstream/fork, editar `package-lock.json` ou o código do upstream.
- **Brief:** `briefs/2026-12-24-p16-altgr-w-shortcuts-fix.md` (sha256 `9ad82d04…`), registrado antes de qualquer commit.
- **Estado:** 🟢 concluída em 24/12 — OpenCode (`opencode/deepseek-v4.1-flash-free`; log `logs/oc-20261224-p16-altgr-w-shortcuts-fix.log`, exit 124 por timeout de 2397 s durante o build Rust, após merge/push/testes): merge commit `7d25f1f` (`OPENCODE-WORKSPACE`, pais `05eb650`/`3a90cc98`, trailer `Ordem: IF-20261224-006`), 26 arquivos do upstream, versões `0.4.3-beta.2`, push `05eb650..7d25f1f`; `npm test` 67 arquivos/591 testes passed exit 0 (tentativa 1 com 1 flake de timeout em `tests/mobile-text-input.test.ts`), `shortcut-recording.test.ts` 3/3, `cargo test --lib shortcuts` 3/3, `cargo check` exit 0, `verify.mjs --skip-mobile` parou só no `cargo fmt --check` (77 diffs em 10 arquivos — 7 intocados pelo merge + 3 tocados: `lib.rs`, `shortcuts.rs`, `storage.rs`; rustfmt 1.11.0-stable; nada reformatado; contagem conferida pelo gestor em `gestor-cargo-fmt-check.txt`). Medição do gestor: diffs preservados (`git diff 05eb650..HEAD -- local/ docs/GESTOR.md` vazio; `git diff 3a90cc98..HEAD --stat` só `docs/GESTOR.md` + `local/**`), `git grep KeyW` em `src-tauri/src` = 0, `lib.rs:1302 shortcuts::init(app.handle())`, `docs/shortcuts.md:7` "Global shortcuts are off by default", `cargo test --lib` 30/30, `origin/master` = `HEAD`. Caderno `f369779` (`MacroHard-Todo`, push ok); evidência em `...\profiles\macrohard-p16\cache\scratch\p16-ev-altgr-20261224\`. Relato: `briefs/2026-12-24-p16-altgr-w-shortcuts-fix-relatorio.md`.

## T-P16-005 · P-16: manter a lista `🎒 Coisas pra o CTM` com as 18 tarefas abertas no WebDAV oficial 🟢

- **Aberta:** 2026-12-24 (ordem `IF-20261224-008`, origem DEV via MegaMan, decisão NMarlon 2026-12-23; fila aprovada pos. 33; prazo sábado 2026-12-26 de manhã).
- **Escopo:** garantir que a lista oficial `🎒 Coisas pra o CTM` (`list_56c3f2b3-7316-47fe-809a-0bbc6c396c9e`, grupo `Idas e voltas`) fique com as 18 tarefas abertas (`completed=false`) no WebDAV HostGator, conferindo pelo CLI oficial `todo` 0.4.2 e corrigindo só com `todo uncomplete <id>` se alguma estivesse concluída (faltante só reporta). Fora do escopo: outras listas/tarefas, escrita no Microsoft To Do, criar/apagar/renomear lista/tarefa, app/autostart/código, WebDAV local.
- **Brief:** `briefs/2026-12-24-p16-coisas-ctm.md` (sha256 `0e321569…`), registrado antes de qualquer commit (seq 353, 10:41:57Z).
- **Estado:** 🟢 concluída em 24/12 — OpenCode (`opencode/deepseek-v4.1-flash-free`, log `logs/oc-20261224-p16-coisas-ctm.log`, exit 0): `verificar_coisas_ctm.py` (CLI oficial `todo` 0.4.2, agente `hermes-gestor-p16`; `--dry-run` e normal exit 0, **0 ações**, 18/18 abertas, 0 divergências, idempotente na 2ª execução) e `check.json` em `...\profiles\macrohard-p16\cache\scratch\p16-ev-coisas-ctm-20261224\`. Medição independente do gestor (10:52Z): GET HTTPS 200, 530.829 B, sha256 = ETag `e3090052…`, 69 listas/816 tarefas/4 grupos; lista com 18 tarefas/18 abertas/0 concluídas (`updatedAt` 02:20:40–54Z, `updatedBy` `dev_846662bc…`), `todo tasks --list` 18/18, diff 0 contra o snapshot 10:30Z; sha256 do documento idêntico antes/depois (estado já subira no sync da IF-20261224-005). Espelho Microsoft To Do: 18 abertas, mesmos títulos/`sourceId`. Nada mais tocado; nenhum segredo. Relato: `briefs/2026-12-24-p16-coisas-ctm-relatorio.md`.

## T-P17-001 · P-17: nascimento do projeto/gestor Plus-Plus 3D (perfil, pasta, pacote e validação) 🟢

- **Aberta:** 2026-12-22 (ordem `IF-20261222-006`, origem DEV via MegaMan, decisão 2026-12-19 — aprovação do projeto).
- **Escopo:** criar perfil/gestor `plusplus-p17` e registrar o projeto nas fichas; primeira leitura das regras pelo novo gestor (2-Gestor e central 2.1); criar `C:\MarlonScripts\Plus-Plus-3D`; baixar o pacote Muse e depositar plano/especificação/schema/validador/protótipo/exemplos; validar cadeira e cachorro; commit+push. Fora do escopo: implementar no site Tech Finder, tocar no site, publicar.
- **Brief:** `briefs/2026-12-22-plusplus3d-p17-nascimento-gestor.md`.
- **Estado:** 🟢 concluída em 22/12 — repo `Plus-Plus-3D` commit `7d655d5` (7 arquivos do pacote + `docs/GESTOR.md`; base `dfb1a9a`); `SOUL.md` do perfil `plusplus-p17` 3.988 B sha256 `114afb44…`; validador cadeira ok (12 peças/16 travas, exit 0) e cachorro ok (18/21, exit 0, aviso single-lock); fichas no `2-Gestor`: este commit (hash no relatório da ordem); veredito do Fiscal no adendo do relato.

## T-P18-001 · P-18: nascimento do projeto/gestor Currículos/INFO (perfil, base IA/PERFIL e fichas) 🟢

- **Aberta:** 2026-12-24 (ordem `IF-20261224-007`, origem DEV via MegaMan, decisão NMarlon 2026-12-23 12:26).
- **Escopo:** criar perfil/gestor `curriculos-p18` e registrar o projeto nas fichas; organizar o acervo `Currículos/INFO` e atualizar as informações profissionais (CTM, agentes, projetos) numa base por vaga (`IA/PERFIL/`); caderno `docs/GESTOR.md`. Fora do escopo: publicar, mover/renomear arquivos existentes, gerar PDF novo, alterar `IA/CURRICULO`.
- **Brief:** `briefs/2026-12-24-if-20261224-007-p18-curriculos-info-gestor.md`.
- **Estado:** 🟢 concluída em 24/12 — repo `INFO` commit `9c1f834c1fbc0272d03f886e9ea2412fe7255094` (`IA/PERFIL/` 6 arquivos + `docs/GESTOR.md` + docs); `SOUL.md` do `curriculos-p18` gravado; fichas neste commit; veredito fiscal no adendo do relato.


## T-P04-001 · P-04: CertificadoEmLote — entrada manual de nomes além do CSV 🟢

- **Aberta:** 2026-12-24 (ordem `IF-20261224-009`, origem DEV via MegaMan, decisão NMarlon 2026-12-23 23:48; fila aprovada pos. 36; registro seq 291).
- **Escopo:** acrescentar entrada manual de nomes (textarea `#nomes-manuais`, um por linha) ao CertificadoEmLote em `/certificados/`, somada ao CSV no mesmo lote: validação/deduplicação entre as fontes, contagens combinadas, `#manual-info`, inválidas `Manual N: motivo`, limite de 30 sobre o total; nada além disso.
- **Brief:** `briefs/2026-12-24-p04-certificado-entrada-manual.md` (sha256 `e974ab28…`, evento brief seq 371, registrado antes do primeiro commit).
- **Estado:** 🟢 concluída em 24/12 — OpenCode (log `logs/oc-20261224-if-20261224-009-certificado-entrada-manual.log`, exit 0, fallback `opencode-go/deepseek-v4.1-flash`): commit `658d5b8` (OPENCODE-WORKSPACE, 4 arquivos, +581/-31, trailer da ordem), push `569d964..658d5b8`, deploy 141 arquivos/2.543.561 B; teste do gestor `python scripts/test_certificados.py` 1669 PASS / 0 FAIL (só manual 4/3/1 → 3 PDFs; CSV+manual 29/24/5 → 24 PDFs; 31 bloqueia; 30 → 30 PDFs); no ar `/certificados/` HTTP 200, 11.889 B, sha256 `13d5884d…` (2 leituras iguais); caderno `docs/GESTOR.md`; relato `briefs/2026-12-24-p04-certificado-entrada-manual-relatorio.md` (seq 372).


