# 02 — Registro de projetos

> Estado **verificado** em 2026-11-20 pelo gestor. Cada linha carrega evidência.
> Fonte de escopo: `../PROJETOS_APROVADOS.md`.

---

## P-01 · Hermes-Mobile

> **Medição do GERENTE · 2026-11-23:** `curl http://127.0.0.1/api/status` **não
> respondeu**. O bloco abaixo é o registro de 2026-11-20, quando a API respondia
> `200`. Estado real: arquivado, API parada. Reabrir só a pedido do Marlon.

> **Reaberto em 2026-12-08 (pedido do DEV):** o "Live" do app mobile não funciona.
> Medição do gestor: GPT-Live `available:false` no perfil `manager-developer-hermes`
> e no default por falta de chave OpenAI; o fallback `chained` também falha porque
> `stt.provider=deepinfra` sem `DEEPINFRA_API_KEY`. Plano A/B/C, evidência e a
> pergunta de custo em `P-01-Hermes-Mobile/GESTOR.md` (`Q-049`).

> **Ajuste do GERENTE · 2026-12-19:** app oficial Android Hermes Mobile (Nous
> Research) configurado para conectar via Tailscale em
> `https://marlon-dell-pc.tail6ded59.ts.net:8444` (Direct, Method=Password, username
> `admin`; hash scrypt em `dashboard.basic_auth` do perfil default). Senha forte fora
> do git em `C:\Users\Marlon\hermes-mobile-acesso.txt`. Projeto reativado só para
> este ajuste e de volta à manutenção.


| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\1-Mini-Projetos\Hermes-Mobile` |
| Repo | `C:\MarlonScripts\1-Mini-Projetos` (pasta filha; não tem `.git` próprio) |
| Objetivo do Marlon | Usar o Hermes do PC no celular (Pomelu / Mono Hermes) via Tailscale |
| Estado | 🔵 **Encerrado, em manutenção** (arquivado por decisão do Marlon em 2026-11-20; reativado só para o ajuste do app oficial em 2026-12-19 e de volta à manutenção) |
| Foco | Fora da fila ativa. Só volta se quebrar ou se o Marlon pedir. Backlog: aviso de versão do Mono Hermes e plugin de push. |
| Documentação | Completa: `DOCS/00` a `DOCS/13` |

**Evidência coletada (2026-11-20):**

- `curl http://127.0.0.1/api/status` → `200`, `version: 0.23.2`,
  `gateway_running: true`, `auth_required` presente.
- `tailscale serve status` → `443 → 127.0.0.1:28894` (OpenCode),
  `8443 → 127.0.0.1:80` (Hermes), `8444 → 127.0.0.1:9120` (Webapp). Os três ativos.
- `git status` em `Hermes-Mobile/` → limpo.

**Pendências reais:** só backlog e upstream — aviso de versão do Mono Hermes
(0.22 × 0.23.x) e plugin de push. Nada bloqueante.

**Doc sincronizada (2026-11-20):** o OpenCode corrigiu a deriva em 14 arquivos
`.md` (versão 0.23.1 → 0.23.2, Fase 2 concluída com evidência, Fase 5 parkeada).
Commit `79013d5`. Verificação independente depois do commit:
`https://<tailnet>:8443/api/status` → `200`, `version: 0.23.2`.

---

## P-02 · Reconhecedor de Rostos de Imagens

> **Medição do GERENTE · 2026-11-23:** o serviço está **de pé** em `:8011`
> (`openapi.json` responde, título "Reconhecedor de Rostos", versão 0.1.0); commits
> novos até `1681d3b` (22/11); `.scan_pass2_done` não rastreado na árvore. **Não
> medido:** jobs em execução e fila. O `07-GESTORES.md` dizia "pausado"; este bloco
> diz "varredura em andamento". Sem dono definido (`Q-024`), vale o mais
> conservador: **nenhuma tarefa nova** aqui.


| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\1-Mini-Projetos\Reconhecedor de Rostos de  Imagens` (dois espaços antes de "Imagens") |
| Repo | Próprio (`git` aninhado; aparece como `??` no repo pai) |
| Objetivo do Marlon | (1) reconhecer/distinguir rostos em dezenas de milhares de imagens; (2) lista QUEM ↔ CADA foto; (3) visual para clicar num rosto e ver todas as fotos daquela pessoa |
| Estado | 🟡 **Rodando com acervo real** — varredura completa em andamento |
| Stack | Python 3.11, FastAPI, InsightFace `buffalo_l` (CPU), SQLAlchemy 2.1.8, SQLite |

**Evidência coletada (2026-11-20):**

- API sobe em `127.0.0.1:8011`; `/api/stats`, `/api/people`, `/api/cluster`,
  `/api/export/people`, `/api/scan/status` respondem `200`.
- Acervo real extraído do tar (14,7 GB) para `C:\AREA DE POUSO\Fotos da Missão`:
  **21.651 imagens**. Varredura completa rodando em background.
- `scripts/scan_cli.py --limit 30` (acervo real): **40 rostos, 0 erros**.
- Custo medido: **0,29 s por rosto** (era 1,4 s antes de remover os modelos de
  landmark e gênero/idade, que o app não usa).
- Banco `data/faces.db` povoado pela varredura em andamento.
- Modelo `buffalo_l` em cache (`~/.insightface/models`, 289 MB).

**Riscos técnicos identificados (leitura de código):**

1. `app/services.py::cluster_embeddings` — greedy é laço Python `O(n·k)` com
   `np.dot` por cluster; com ~50k rostos vira horas de CPU. DBSCAN com
   `metric="cosine"` é `O(n²)` de memória/distância — inviável nessa escala.
2. `app/main.py::similar_faces` e `propagate` carregam **todos** os rostos em
   memória e fazem cosine em Python puro por requisição.
3. `Query.get()` (legado) em `main.py` — funciona hoje, é dívida com SQLAlchemy 2.x.
4. `list_faces` devolve `total` com `q.count()` e depois pagina — ok, mas sem
   índice composto o `count` custa caro em base grande.
5. Nada de teste automatizado; nenhuma medição de tempo/imagem.

**Próximo passo:** ver `04-TAREFAS.md` (T-003 em diante).

---

## P-03 · Site Jessica Haguiwara Arquitetura

> **Medição do GESTOR-P03 · 2026-11-25 (2ª rodada):** **M-011 fechada.** Parte A:
> submenu `Projeto` → **`Projetos`** (`wp_navigation` 6, +1 byte), `h1` intacto; duas
> leituras, md5 `105a167c…` dos 7 rótulos; purge 204. Parte B: auditoria de prontidão
> em `P-03-Jessica-Haguiwara/AUDITORIA-PRONTIDAO-2026-11-25.md` — **deploy oficial
> liberado**; **Google Ads bloqueado** por 4 itens medidos: (1) 0 tag `AW-` e 0 evento
> de conversão, `/obrigado/` sem link; (2) `_ga`/`__hstc`/`hubspotutk` gravados **sem
> consentimento** e 0 `gtag('consent')`; (3) `[INSERIR REGISTRO]` na `/privacy-policy/`;
> (4) LCP mobile home **7,5–8,2 s** (`DIV.jhw-hero__bg`, JPEG 131,3 KB de background).
> Também medido: `/contato/` **404**; meta description em **1 de 8** páginas;
> `/obrigado/` indexável; `/privacy-policy/` sem `h1`; CLS home **0,244**; INP **16 ms**.
> `T-P03-029` (§37/§38 no `DOCS/IA` do projeto) commitado em **`b8cc298`**.

> **Medição do GERENTE · 2026-11-25, 01:25:** publicação **1.3.10** no ar. As 4 páginas
> de serviço respondem `200` com duas leituras iguais cada (UA Chrome, URL limpa):
> `/consultoria/` **149.392 B** (md5 `6bbd90df`), `/projetos/` **149.300 B** (`e8532940`),
> `/gestao-de-obra/` **149.244 B** (`6dfc674c`), `/chave-na-mao/` **149.178 B**
> (`e7a75bf3`). `style.css` servido: `Version: 1.3.10`.
> **Fechado nesta rodada:** `T-P03-025` — o título das páginas internas deixou de ficar
> atrás do header fixo (`padding-top: calc(var(--jhw-header-altura) + 1.5rem)` na seção
> 11 do CSS; repo do projeto em `df38099`). `T-P03-026` — **9 das 10 trocas editoriais
> aprovadas** estão no ar (C1-C4, P1, G1, G2, M1-M3), a **P2 foi vetada** e segue
> intacta; C3 virou `<ul class="wp-block-list">` com 3 `<li>` (markup conferido).
> **Aberto:** `Q-037` (a `og:description` da `/chave-na-mao/` ficou presa no Yoast com o
> texto antigo do M1), `Q-038` (texto pré-preenchido do WhatsApp desalinhado do CTA novo),
> ~~`Q-035`~~ (fechada em 25/11: o rótulo do submenu virou **"Projetos"**, T-P03-028),
> `Q-036` (duas lacunas do questionário da cliente),
> `T-P03-023` (cor do botão do banner de cookies, em `Q-032`) e `T-011` (dados da
> cliente). Detalhe: `08-GERENTE/AUDITORIA-2026-11-23.md`,
> `P-03-Jessica-Haguiwara/REVISAO-EDITORIAL-2026-11-24.md` e `08-GERENTE/PARA-GESTORES.md`
> (`M-004`/`M-006`). Depoimentos fictícios: mantidos como `EXEMPLO` por decisão do
> Marlon (`Q-025`).


| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\Jessica Haguiwara` |
| Repo | Próprio (git), último commit `df38099` — 2026-11-25 (1.3.10, título das páginas internas abaixo do header fixo) |
| Objetivo do Marlon | Site institucional no ar, editorial, sem dado inventado; base técnica que aguente cliente real |
| Estado | 🟢 **No ar e aprovado pela cliente**; faltam dados que dependem dela |
| Site | `https://jessicahaguiwara.arq.br` |
| Peso servido (2026-11-20, 22h) | HTML 178.559 B · CSS 5 folhas 420.591 B · JS 21 scripts 1.275.704 B → **481 KB gzip/visita** em 27 requisições (HTML + CSS + JS) |
| Stack | WordPress + tema pai `extendable` + child `jessica-haguiwara-child` (**1.3.10 no ar**), Spectra, Forminator, Complianz, WP Fastest Cache |
| Papel do gestor | Decide prioridade, aprova publicação, verifica no ar. **Não escreve no repo** — o OpenCode escreve |
| Doc do projeto | `DOCS/00-INDICE.md` → `AGENTS.md` é o contrato; `DOCS/12-PLANO-EXECUCAO.md` é o plano vigente |

**Evidência coletada (2026-11-20, medição própria):**

- 4 páginas do sitemap respondem `200`: `/`, `/privacy-policy/`, `/obrigado/`,
  `/politica-de-cookies/`.
- Home: **577.745 B** de HTML, 39 `<script src>`, 31 `<link rel=stylesheet>`.
- `validate-theme.mjs` → **TUDO OK**; `check-live-footer.mjs` → **rodapé do ar OK**.
- `jessica-haguiwara-child/style.css` = 53.041 B no ar (`?ver=1.3.4`), enfileirado,
  com `jhw-home-v2`, `jhw-hero`, `forminator-module-168`, `jhw-pendente`.
  Ou seja: o T10 está **concluído** — a doc que diz "CSS segue no Customizer" está velha.
- `/politica-de-cookies/` existe, está no sitemap e é linkada de `/privacy-policy/`.
  O banner de cookies oferece "Política de Privacidade" → `/privacy-policy/`;
  os links de gerenciamento usam `#`. O T12 como descrito na doc está **resolvido**,
  mas a doc ainda pede "regenerar o documento de cookies".
- **394 KB mortos removidos (1.3.5, 2026-11-20):** o Spectra injetava
  `<style id="spectra-gs-utility-classes-inline-css">` = 394.171 B, idêntico nas
  4 páginas, com 2.755 seletores utilitários e **zero classes usadas** em
  qualquer página. Removido por handle, condicional a página sem bloco Spectra.
  Home: **577.433 → 183.203 B (−68%)**; as outras 3 páginas caíram ~394 KB cada.
  O bloco tinha 0 seletores globais (`html`/`body`/`:root` puro) e 0 `@font-face`
  — por isso a remoção não custa pixel. Rollback: commit `723548c`.
- `deploy-theme.mjs` **sai 0** desde 2026-11-20: o órfão `assets/css/save-probe.css`
  foi para `~/.trash/` via `fileop op=trash`. Estado atual: 11 iguais, 0
  divergentes, 0 órfãos.

**Riscos/armadilhas registradas:**

- O canal com o OpenCode é `scripts/oc-brief.ps1`; para deploy real exigir
  revisão do diff antes (`-NoAuto` disponível desde 2026-11-20).
- Não confiar no MCP de WordPress para dizer o que está no ar: medir a URL pública.
- Cache do WP Fastest Cache mascara medição — limpar antes de medir.
- Nunca inventar CAU, preço, prazo, obra ou área.

**Próximo passo:** ver `04-TAREFAS.md` (T-004 em diante).

---

## P-04 · Portfólio Profissional Marlon Viana

> **Mudança de casa · 2026-11-30:** o projeto saiu de `2-Gestor\DOCS` e de
> `4-Portfolio`. Agora vive inteiro em **`C:\MarlonScripts\Site TechFinder Servicos`**
> — código, caderno (`docs/GESTOR.md`), plano de deploy (`docs/DEPLOY.md`),
> briefs, prints e original do retrato, tudo num repo git só, com o histórico dos
> 4 commits anteriores preservado. `2-Gestor` guarda apenas o registro (esta
> ficha, T-050 e as perguntas).

**Atualização 2026-12-21 (Ordem IF-20261221-007) — estado verificado pelo Gerente:**

| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\Site TechFinder Servicos` (branch `main`) |
| Repo | Próprio, remoto `git@github.com:NMarlon/Site-TechFinder-Servicos.git` |
| Estado | 🟢 no ar em `https://techfinder.dev.br` (HTTPS; `curl` 200 em 22/12 00:00 -03, duas leituras) |
| Stack | HTML + CSS + JS estáticos, sem build; CSP estrita (`script-src 'self'`, `style-src 'self'`) |
| Publicação | HostGator; `python scripts/deploy.py --upload --remote-dir /` (whitelist `PUBLISHABLE_DIRS` em `scripts/deploy.py`; sitemap por `scripts/gen-sitemap.py`) |
| Gestor | Perfil Hermes dedicado **`techfinder-p04`** (criado 21/12 21:36, clone de `painel-p05`; `SOUL.md` P-04 escrito pelo OpenCode na IF-20261221-007) |
| Caderno do gestor | `C:\MarlonScripts\Site TechFinder Servicos\docs\GESTOR.md` (desatualizado desde 26/11: ainda diz que não há gestor dedicado) |
| Frente ativa | Ordem **IF-20261221-007** — CertificadoEmLote **concluída**: no ar em `https://techfinder.dev.br/certificados/` (HTTP 200; veredito fiscal seq 53, leve F3, sem pausa) |
| Git no despacho | HEAD `7cc1628` (Marlon, Lenis), `git status` limpo, **2 commits à frente de `origin/main`** (`61bfeae` + `7cc1628`), push pendente |

**Atualização 2026-12-24 (Ordem IF-20261224-009) — medido pelo gestor:** CertificadoEmLote em
`https://techfinder.dev.br/certificados/` ganhou **entrada manual de nomes** (`#nomes-manuais`,
um por linha, somada ao CSV no mesmo lote; validação/deduplicação entre fontes; limite de 30
sobre o total). Commit `658d5b8` (OPENCODE-WORKSPACE, 4 arquivos: `certificados/index.html`,
`certificados/certificados.css`, `certificados/certificados.js`, `scripts/test_certificados.py`;
trailer `Ordem: IF-20261224-009`), push `569d964..658d5b8` em `origin/main`; `/certificados/` HTTP 200,
11.889 B, sha256 `13d5884d…` (2 leituras iguais); `python scripts/test_certificados.py`
1669 PASS / 0 FAIL; `origin/main == HEAD == 8280b18` após o caderno; veredito fiscal fica para o MegaMan.


| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\4-Portfolio` |
| Repo | Próprio (git), sem remote ainda — **não publicar sem aprovação** |
| Objetivo do Marlon | Site próprio para divulgar trabalho e atrair contratação: software, jogos, sites |
| Estado | 🟢 Construído e revisado — **não publicado**; alvo mudou para HostGator |
| Stack | HTML + CSS + JS estáticos, sem build |
| Publicação | **HostGator + `www.techfinder.dev.br`** — DNS não resolve em 2026-11-30. Ver `Site TechFinder Servicos\docs\DEPLOY.md` |
| Papel do gestor | Inventário, copy, direção de arte, verificação. **Não escreve o código** — o OpenCode escreve |
| Caderno do gestor | `C:\MarlonScripts\Site TechFinder Servicos\docs\GESTOR.md` |
| Plano de publicação | `C:\MarlonScripts\Site TechFinder Servicos\docs\DEPLOY.md` |
| Briefs | `C:\MarlonScripts\Site TechFinder Servicos\briefs\` |

**Levantamento (2026-11-20, verificado):**

- GitHub público `NMarlon`: 42 repos, **31 próprios** e 11 forks. Forks excluídos.
- Projetos locais mapeados em `1-Mini-Projetos` (7 com README próprio) e no
  currículo canônico em `Currículos/INFO/`.
- Seis cases escolhidos para o site: FileFuse, Reconhecedor de Rostos,
  Jessica Haguiwara, PDF TTS, Terabox Auto-Backuper, Face The Fake.
- Números reais que sustentam o site: 21.651 fotos / 0,29 s por rosto / −68% de
  HTML na home da Jessica / desde 2019 no GitHub.

**Bloqueio:** `FileFuse` e `Bot-Creator` (e os demais privados) não foram lidos —
o device flow do `gh` expirou sem autorização do Marlon. O case do FileFuse está
descrito por evidência indireta (`filefuse-estado.json`); o de Bot-Creator não
existe ainda e **não deve ser escrito** até o repo ser lido.

---

## P-05 · Painel Hermes

| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\5-Painel-Hermes` |
| Repo | próprio, git local — **sem remote** (`Q-034` bloqueia credencial) |
| Objetivo do Marlon | Painel local, ao vivo, do ambiente de trabalho: Hermes vivo, uso do OpenCode Go, desempenho dos gestores |
| Estado | 🟢 T-P05-001 (coletor) medida 24/11 21:27 · 🟢 T-P05-002 (agendador) medida 25/11 01:26, coleta a cada 15 min · 🟢 T-P05-003 (UI local + export diário) medida 25/11 02:12, `http://127.0.0.1:8787` responde 200 e só no loopback · 🟢 T-P05-008 medida 25/11 10:36 (grade 1440) · 🟢 T-P05-010 medida 25/11 10:31 (**cota oficial ao vivo**: 10% / 21% / 37%) · 🟢 T-P05-009 medida 25/11 10:55 (autostart por Agendador, volta sozinho em ≤5 min) |
| Stack | Python stdlib (ou Node sem `node_modules`); série em arquivo append-only |
| Papel do gestor | Decide, briefa, mede. **Não escreve** — o OpenCode escreve |
| Caderno do gestor | `DOCS/P-05-Painel-Hermes/GESTOR.md` |
| Brief | `briefs/2026-11-25-p05-t003-ui-local.md` (T-003) · `briefs/2026-11-25-p05-t002-agendador-serie.md` (T-002) |

**Aprovação:** Marlon, 2026-11-24 21:15 — *"Então pode fazer P05 Painel Hermes."*

**Regra de cadência:** sem cron de IA. Agendador do Windows roda o script (não gasta
token de LLM) e só se instala quando o Marlon pedir — pedido feito na M-005 do Gerente.

**Agendador instalado em 2026-11-25 01:26:** tarefa `\PainelHermes-Coletor`, a cada
15 min, modo **interativo** (S4U exige elevação; não coleta com o usuário deslogado).
Prova: `schtasks` com `Último resultado: 0`, 11 → 12 linhas em `dados/stats.jsonl`
(a 12ª gravada 3 s depois do disparo, sem execução manual) e a 13ª entrando sozinha
15 min depois, às 01:40:50.

**UI medida em 2026-11-25 02:12:** commit `3ce9186` (`P05-EXECUTOR`); `scripts/painel.py`
serve `http://127.0.0.1:8787` e responde **200**, só no loopback — `192.168.0.17:8787` e
`[::1]:8787` recusam (exit 7). `amostras` da API bate com `wc -l`, última coleta com
`tail -1`; a amostra 17 veio da tarefa agendada (02:10:47, resultado 0) e a tela a exibiu
sem reiniciar. Cota continua `indisponivel` com motivo, sem percentual inventado.

**Export diário:** `scripts/backup_serie.py`, chamado pelo coletor, grava
`backups/stats-AAAA-MM-DD.jsonl` uma vez por dia (15 linhas hoje; sha256 idêntico ao
prefixo da série). `--forcar` reescreve. `backups/` está no `.gitignore`.

**Próxima tarefa:** `T-P05-004` (relatório semanal em `.md`, manual) está no backlog e
**não** foi autorizada. Antes dela, o backlog do projeto pede rotação/compactação da
série e revisão do crescimento de `backups/` (~0,5 MB/dia, sem expurgo). Autostart da UI
e `push` (Q-034) só com ordem escrita do Marlon.


**Autostart entregue em 2026-11-25 (M-015, item 3):** tarefa `\PainelHermes-Painel`
com **dois** gatilhos — AtLogOn +30 s (boot) e relógio a cada 5 min, duração `P3650D`
(queda do processo). Ação: `pythonw.exe scripts\garantir_painel.py`, que só sobe o painel
se `GET http://127.0.0.1:8787/` não responder 200 (idempotente, trava em
`logs/painel-auto.lock`). Medido pelo gestor: PID 8016 morto às 10:52:27, painel de volta
às 10:55:19 (PID 23716), `LastTaskResult 0`, `NextRunTime 11:00:14`, nenhum navegador
aberto. **Limite:** tarefa `InteractiveToken` — não roda com o usuário deslogado.
Remover: `powershell -File scripts\instalar-painel-auto.ps1 -Remover`.

**Cota oficial ao vivo (M-013) medida em 2026-11-25 10:31:** o cartão deixou de ser
`INDISPONIVEL`. Fonte: `GET https://opencode.ai/zen/go/v1/usage` (HTTP 200 em 0,48 s),
lida a cada rodada do coletor com a chave do `.env` do Hermes; grava `cota_oficial` em
`stats.jsonl` e o bloco `oficial` do `grafico.json` deriva dela. Duas coletas seguidas
deram **5 h 10% · semanal 21% · mensal 37%**; falha vira motivo legível (testado com
chave inválida → `HTTP 401`), nunca zero. O cartão mantém a última leitura válida com a
hora visível se a mais nova falhar. Percentual é **do plano**, não consumo de tokens.

---

## P-06 · Alerta de Planejamento Missionário (CTM)

| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\81 - Alerta Planejamento Missionario CTM` |
| Repo | git local — **sem remote** |
| Objetivo do Marlon | Saber **o que mudou** no planejamento dos missionários a cada semana, e poder apresentar a mudança a eles |
| Fonte | pasta pública do Drive `1-7w0EpMvo8mIWlFcLSjVJEgwaWR5bYdJ`, hoje com `POR6.4.pdf` |
| Estado | 🟡 25/11 — motor em construção (T-P06-001) e **bloqueio externo**: o dono desativou o download (`Q-040`). Pasta lista, preview entrega PNG, `uc?export=download` recusa |
| Stack | Python 3.11 + pymupdf 2.1; diff por página/linha/palavra; snapshot + histórico em JSON |
| Papel do gestor | Ainda não tem perfil próprio; o Gerente briefa o OpenCode direto até o projeto ter rotina |
| Docs do projeto | `DOCS/00-INDICE.md`, `01-ESCOPO.md`, `02-ARQUITETURA.md`, `03-TAREFAS.md` |
| Brief | `briefs/2026-11-25-p06-t001-motor-diff-planejamento.md` |

---

## P-09 · Calendário CTM → ICS

| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\80 - CTM` (existia vazia; o próprio diretório é o repo) |
| Repo | **https://github.com/NMarlon/ctm-calendario-ics** (privado, criado 29/11; `master` em `aeca068`) |
| Objetivo do Marlon | Extrair a semana visível de um calendário colaborativo do Outlook Web (download bloqueado) e gerar um `.ics` para importar na agenda |
| Fonte | link colaborativo do Outlook Web, com login do Marlon no navegador |
| Estado | 🟢 22/12 — **T-P09-012 aceita** (ordem `IF-20261222-005`; repo `20e7628`, caderno `976dabd`): TrayProjects — **ícone do menu** corrigido na raiz (o hub pid 6348 de 21/12 09:44:09 tinha carregado na cache de `Get-TrayIcon`, indexada só pelo caminho, os 5 `.ico` antigos com frames PNG antes de serem regenerados às 09:51:17; a cache agora revalida por caminho + mtime UTC + tamanho e o bitmap por item é clone) e **abertura do menu** (causa raiz: `Update-HubMenu` no `Opening` na thread da UI consultava o status 2× por projeto — 10.091/8.454 ms com P-09 parado; agora snapshot de status em background fora da UI, `Opening` só monta do snapshot, watchdog no mesmo ciclo → 141–160 ms quentes pelo OpenCode, 80–275 ms na medição independente do gestor); hub reiniciado (pid 30764, 6 projetos), suíte **169/169**, P-09 parado; PNGs do menu com 6 projetos e ícones limpos; **passo único do Marlon: clicar no ícone da bandeja e conferir**. Antes: 21/12 — **T-P09-011 aceita** (ordem `IF-20261221-005`; extensão **1.3.0**, repo `dc135b7`): clicar na extensão abre o app automaticamente (host nativo sobe o servidor sem janela e abre/foca a aba; com app no ar só foca, sem duplicar processo/aba); popup ganhou **Desligar servidor** (encerra o `app.py` de verdade por identidade validada — porta 8790 sem listener, não mata não-app; medido com servidor subido pelo host nativo e por `Abrir CTM.bat`, e com árvore equivalente do hub sem tocar no TrayProjects); **Baixar .ics no Dia corrigido** — causa raiz medida: `Profile 2` com manifest 1.1.0 carregado (sem `downloads`; `chrome.downloads === undefined`) e popup lendo arquivos novos do disco; correção blob URL no popup + fallback `<a download>`; **164/164 testes**; medido em Dia isolado e Edge (10.283 B/24 `VEVENT`, auto-download 1×); **passo único do Marlon: Reload em `dia://extensions`**. Antes: T-P09-010 aceita (extensão 1.2.0; 146/146, Edge) e T-P09-009 aceita (TrayProjects, CMD corrigido, ícones BMP; 138/138). Antes (06/12): extensão e `.ics` validados (`e451aa0`); Google implementado e tutorial/upload no app (110 testes; `2233d07`); **falta o Marlon criar o cliente OAuth, carregar o JSON e autorizar**; T-P09-004 adiada |
| Stack proposta | Python 3.11 stdlib (`ThreadingHTTPServer` + `HTMLParser`) + `icalendar`; UI vanilla em `127.0.0.1:8790`; captura por script no console do navegador padrão (sem Playwright) |
| Papel do gestor | esta sessão, nomeada por Marlon em 29/11; sem perfil dedicado |
| Docs do projeto | `AGENTS.md`, `DOCS/00-INDICE.md` … `06-PERGUNTAS.md` (a criar pelo executor) |
| Brief | `briefs/2026-11-29-p09-t001b-app-calendario-ics.md` (v2; o `t001` está supersedido) |
| Risco principal | DOM do OWA varia por tenant/idioma; calibração real na T-P09-002 |

**Regra local:** o link colaborativo é segredo (dá acesso ao calendário). Não vai para
git, log ou relatório; fica em `dados/config.json`, gitignored. O app escuta só
`127.0.0.1`.

---

## P-10 · Minha Árvore Genealógica com IA

| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\Minha-Arvore-Genealogica-Com-IA` |
| Repo | `https://github.com/NMarlon/Minha-Arvore-Genealogica-Com-IA` (MIT) |
| Objetivo do Marlon | App Windows + Android, local-first, que importa a árvore (GEDCOM/GEDZIP) e roda análises de IA: qualidade, erros, duplicatas, lacunas e sugestões de pesquisa |
| Estado | 🟡 06/12 — **só planejamento**; pesquisa de APIs, mercado, stack e monetização em andamento; nenhum código novo |
| Stack proposta | SvelteKit (decidido pelo DEV); empacotamento Windows/Android em aberto (Tauri 2 × PWA+TWA × Capacitor) |
| Papel do gestor | esta sessão, nomeada por Marlon em 06/12 |
| Docs do projeto | `planning/` no repo (`Sobre GenealogIA.md`, `For AI/API do FamilySearch...`); docs novos em `DOCS/P-10-Genealogia/` |
| Caderno | `DOCS/P-10-Genealogia/GESTOR.md` |
| Risco principal | "Extrair do FamilySearch" depende de aprovação/certificação da API; exportação GEDCOM oficial descontinuada |

---

## P-11 · Problema Erdős 711

| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\Problemas-Matem-ticos` |
| Repo | **https://github.com/NMarlon/Problemas-Matem-ticos** (`master`; HEAD em 09/12 = `6f75ef6`) |
| Objetivo do Marlon | Resolver o **problema 711** (Erdős–Pomerance): provar `max_m f(n,m) ≤ n^{1+o(1)}` |
| Estado | 🟡 **ABERTO** (0 proof claims oficiais). 56 fases registradas (P25–P56); 11 rotas fechadas com prova em `HANDOFF.md` §2; barreira: `711 ⟹ Kakeya` (P15/P36) |
| Papel do gestor | esta sessão, nomeada por Marlon em 09/12 |
| Docs do projeto | `README.md` (mapa), `HANDOFF.md` (contrato de continuação — ler primeiro), `PLAN.md`, `PROGRESS.md`, `LEARNINGS.md` (M79–M120), `proofs/pNN_*.md` |
| Caderno | `DOCS/P-11-Erdos-711/GESTOR.md` |
| Banco de casos | `Problemas-Matem-ticos/Erdos-Resolvidos/` — princípios de Erdős resolvidos, para orientar rotas (T-P11-001) |
| Risco principal | O 711 é moralmente equivalente a Kakeya aritmético: não é lacuna de cálculo, é parede de teoria. Não prometer prazo |

---

## P-12 · FileFuse (app desktop)

> **Medição do GESTOR · 2026-12-17:** ficha sincronizada com as T-P12-001 a T-P12-003.
> Supabase descartado pelo Marlon em 10/12; feedback grava no MySQL `marlo470_filefuse`
> da HostGator via `POST https://techfinder.dev.br/api/feedback.php`, validado pela UI
> (clique real → "Feedback enviado", banco de 3 → 4 linhas). Release **0.2.3** publicada
> no repo público `NMarlon/FileFuse-Releases`: `releases/latest` sem token → `200`, 8
> assets (`filefuse.exe`, `filefuse-runner.exe`, `filefuse-updater.exe`, `SHA256SUMS.txt`
> + 4 `.sig` de 129 B). App é executável/zip, não instalável — ok assim.
> **Validação do DEV (17/12):** testou a 0.2.3 da pasta `releases/0.2.3` e aprovou:
> *"parece ok pra mim"*.

| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\FileFuse` |
| Repo | privado (`NMarlon/FileFuse`), branch `main`; HEAD em 17/12 = `120e70c` |
| Objetivo do Marlon | Corrigir o envio do formulário de feedback do app, que não envia nada |
| Estado | ✅ 17/12 — validação do DEV na **0.2.3** (pasta `releases/0.2.3`): *"parece ok pra mim"*; T-P12-001..003 concluídas e T-P12-003 fechada. Feedback PHP/MySQL validado pela UI e release 0.2.3 no repo público + site. **Abertas:** telemetria sem opt-in e Authenticode/SmartScreen (decisão do Marlon) |
| Stack | Rust + Slint (Windows x64), executável/zip, feedback via endpoint próprio PHP/MySQL, telemetria em Supabase, updater Ed25519 |
| Papel do gestor | esta sessão, nomeada por Marlon em 10/12 |
| Docs do projeto | `DOCS/01-NOTAS-CERTIFICACAO.md`, `PENDENCIAS.md`, `README.md` no repo |
| Caderno | `DOCS/GESTOR.md` no repo do projeto (desde 14/12) |
| Risco principal | Endpoint de feedback sem token (limite de 5/hora por hash de IP); telemetria sem opt-in e assinatura/SmartScreen dependem de decisão do Marlon; linha `[TESTE P12]` segue na tabela `feedback` (mais testes do Marlon; ele apaga depois) |

**Evidência (T-P12-001 a T-P12-003, `04-TAREFAS.md`):** commits `aa53caa` (app),
`8407d01` (UI), `e15a73e` (0.2.2), `92ae59e` (catálogo de frases), `3c1da96` (0.2.3),
`9b2809f` (timeout do CI); site `472b262`; docs/caderno `120e70c` (`OPENCODE-P12`).
Release: `https://github.com/NMarlon/FileFuse-Releases/releases/tag/v0.2.3` (publicado
2026-12-11T14:28:07Z; `draft: false`, `prerelease: false`). Validação do DEV (17/12):
0.2.3 testada a partir de `releases/0.2.3` — *"parece ok pra mim"*.

*Número P-12 do registro (não é mais provisório — 2026-12-26, IF-20261226-014): P-16, atribuído pelo Gerente em 22/12, já conta P-01..P-15 como anteriores; o Gerente foi aposentado em 23/12 (`IF-20261223-008`).*

---

## P-13 · 4-Estudos

| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\4-Estudos` |
| Repo | `https://github.com/NMarlon/4-Estudos` (branch `main`) |
| Objetivo do Marlon | Caderno de estudos pessoais com IA: conversas, debates e descobertas sobre inteligência, neurologia, espiritualidade, sociologia, matemática e realidade, documentados e organizados como mapa para IAs e humanos |
| Estado | 🟢 16/12 — organização do acervo entregue (Opção C): 3 commits (20cad0e, 68e51bc, 714da39), 57 arquivos versionados, 35 em docs/livro, MAPA.md; sem push |
| Stack | Markdown puro; OpenCode como escritor |
| Papel do gestor | esta sessão, nomeada por Marlon em 11/12; sem perfil dedicado |
| Docs do projeto | `IDEA.md` (visão, do DEV); regras do DEV em `Planejamento/Principal - IA Rules.md` e `Planejamento/Funis de Verificação.md`; `AGENTS.md`; `docs/00-INDICE.md`, `docs/01-TAREFAS.md`, `docs/02-APRENDIZADOS.md`; registros datados em `docs/` |
| Caderno | `docs/GESTOR/GESTOR.md` (no repo do projeto; regra 14/12) |
| Risco principal | Formato do registro é hipótese até os primeiros estudos reais; a pasta `Planejamento/` é do DEV e a IA não escreve nela |

*Número P-13 do registro (não é mais provisório — 2026-12-26, IF-20261226-014): P-16, atribuído pelo Gerente em 22/12, já conta P-01..P-15 como anteriores; o Gerente foi aposentado em 23/12 (`IF-20261223-008`).*

---

## P-14 · Hermes Agent — Fix — Double sessions fix

| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\1-Mini-Projetos\Hermes Agent\Fix\Double sessions fix` |
| Repo | `1-Mini-Projetos` (git próprio; sem push) |
| Objetivo do Marlon | Descobrir por que o Hermes Agent trava com 2+ sessões simultâneas e entregar a solução (usar todo o poder multi-sessão) |
| Estado | ✅ 16/12 — CONCLUÍDO e medido: config (context_length removido, approvals.timeout 999999), 3 pares `hermes serve` fantasma mortos, update v1.0.5 + gateway 29436 (schema migrado), binding 403 corrigido; `/api/status` 303 ms pós-update; 0 timeouts. Opcional: `sessions optimize` com o app fechado |
| Stack | Hermes Agent v0.23.5 (MSIX Store, Windows), Python 3.14, SQLite WAL, `hermes serve` :80 + gateway :9120 |
| Papel do gestor | esta sessão, nomeada por Marlon em 16/12; sem perfil dedicado |
| Docs do projeto | `GESTOR.md` (caderno) e `evidencias/` na pasta do projeto |
| Risco principal | Correção mexe em config/bancos vivos do Hermes — exige backup e rollback; atualização do MSIX depende do DEV |

*Número P-14 do registro (não é mais provisório — 2026-12-26, IF-20261226-014): P-16, atribuído pelo Gerente em 22/12, já conta P-01..P-15 como anteriores; o Gerente foi aposentado em 23/12 (`IF-20261223-008`).*

---

## P-15 · Hermes API Server — acesso remoto seguro via Tailscale

| Campo | Valor |
|---|---|
| Caminho | config do host: `C:\Users\Marlon\AppData\Local\hermes\.env` (sem repo próprio) |
| Objetivo do Marlon | Dar ao assistente pessoal acesso remoto autenticado ao Hermes, só no tailnet, via API server + Tailscale Serve |
| Estado | ✅ 17/12 — API server em `127.0.0.1:8642`; `https://marlon-dell-pc.tail6ded59.ts.net/` (tailnet only); `GET /api/sessions` 200 com 43 sessões; chave (64 hex) no `.env` do perfil default |
| Stack | Hermes Agent 1.0.5 (gateway PID 29436), Tailscale Serve 1.104.6 |
| Papel do gestor | esta sessão, nomeada por Marlon em 17/12; sem perfil dedicado |
| Caderno | `DOCS/P-15-Hermes-API-Server/GESTOR.md` |
| Risco principal | O comando pedido de Tailscale Serve substituiu a raiz 443 que apontava para o OpenCode (`127.0.0.1:28894`); OpenCode local segue de pé, sem rota tailnet |

*Número P-15 do registro (não é mais provisório — 2026-12-26, IF-20261226-014): P-16, atribuído pelo Gerente em 22/12, já conta P-01..P-15 como anteriores; o Gerente foi aposentado em 23/12 (`IF-20261223-008`).*

---

## P-16 · MacroHard Todo

| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\MacroHard-Todo` (pasta nova criada em 22/12; clone do fork, branch `master`) |
| Repo | **`https://github.com/NMarlon/MacroHard-Todo`** (público; remoto `origin`; fork `https://github.com/NMarlon/MacroHardTodo`; upstream oficial `https://github.com/lei-ctyh/MacroHardTodo` só leitura — nunca push) |
| Objetivo do Marlon | MacroHard Todo rodando na máquina dele pelo caminho mais simples (portable e instalador), acessível pelo celular, com documentação das 3 features no repo para enviar aos autores oficiais; WebDAV também na HostGator para sincronizar com o PC desligado |
| Estado | 🟢 22/12 — instalado e medido na máquina do Marlon: app abre pelo atalho/instalador e pelo portátil (MainWindowTitle `MacroHard Todo`, Responding); servidor WebDAV local em `127.0.0.1:8789` + HTTPS Tailscale `:8445`; `e2e` 28/28 nas duas URLs e unit 19/19 (medido pelo Gerente 03:14); commits `03d7982` (IF-20261222-003) e `39b2bf2` (correção IF-20261222-004); **endpoint WebDAV público na HostGator `https://techfinder.dev.br/macrohard-dav/mht` no ar e testado (IF-20261222-008, commits `5675352`/`1f03dbc`; e2e 28/28 e ciclo MKCOL/PUT/GET/304/412/204 medidos pelo Gerente 16:12Z; sincroniza com o PC desligado)**; tarefas reais do Microsoft To Do não migradas |
| Stack | App oficial MacroHard Todo v0.4.2 (Tauri/React + Expo/Android); servidor WebDAV local em Python 3.11 stdlib (porta 8789); Tailscale Serve (HTTPS tailnet 8445); instalador WinForms C# compilado com `csc` .NET Framework 4.x |
| Gestor | perfil Hermes dedicado **`macrohard-p16`** (criado 22/12 02:40, clone de `painel-p05`; `SOUL.md` P-16 escrito pelo OpenCode na `IF-20261222-003`, 3.679 B, sha256 `fa0f92d4…`; primeira sessão leu as regras — `logs/nascimento-macrohard-p16-20261222.txt`) |
| Docs do projeto | `local/docs/FEATURE-1-ABRIR-E-RODAR.md`, `FEATURE-2-CELULAR.md`, `FEATURE-3-SERVIDOR-PAGO.md`, `local/README.md`, `local/docs/GUIA-RAPIDO-PT-BR.md` |
| Caderno | `docs/GESTOR.md` no repo do projeto (regra 14/12) |
| Brief | `briefs/2026-12-22-p16-macrohard-todo.md` (ordem `IF-20261222-003`) |
| Risco principal | Sync local depende do Tailscale ativo no celular e do PC ligado 24 h (o endpoint HostGator já cobre o PC desligado); a configuração sensível do endpoint fica em `macrohard-dav/config/` protegida só por `.htaccess`; o Cloudflare remove o `ETag` do `201`; importar as tarefas reais do Microsoft To Do exige aprovação nova |
| Evidência (22/12) | `test_webdav_server.py` 19/19 PASS; `e2e_installed_service.py` 28/28 PASS em `127.0.0.1:8789` e `https://marlon-dell-pc.tail6ded59.ts.net:8445` (medido pelo Gerente 03:14); `curl` PROPFIND sem auth 401 local e Tailscale; `tailscale serve status` 8445→8789; portátil `5.252.365 B` sha256 `f49093a9…`; instalador `15.629.312 B` sha256 `10a3dd1d…`; app instalado abriu (PID/título) |

*Número P-16 atribuído pelo Gerente em 22/12 (P-01..P-15 são os anteriores).*

## P-17 · Plus-Plus 3D

| Campo | Valor |
|---|---|
| Caminho | `C:\MarlonScripts\Plus-Plus-3D` |
| Repo | git local — **sem remoto** (nasceu em 22/12; commit base `dfb1a9a` + commit de depósito do pacote) |
| Objetivo do Marlon | Ferramenta web pública no site Tech Finder para gerar, validar e visualizar modelos 3D de peças Plus-Plus a partir de JSON gerado por IA (especificação JSON v1.1, regra da trava obrigatória), com limitador opcional de peças por cor — plano completo em `plano-execucao-gestor.md` |
| Estado | 🟡 **22/12 — projeto/gestor nascidos** (ordem `IF-20261222-006`; perfil `plusplus-p17`): plano, especificação v1.1, schema, validador de referência, visualizador e exemplos cadeira/cachorro depositados e validados; fases B–D (conversa com a sessão do site, implementação e publicação) aguardam aprovação do DEV (nome público e rota) |
| Stack | JSON v1.1 + validador Python (`validar.py`) + protótipo HTML único (`visualizador.html`); ferramenta web futura em HTML/CSS/JS no site Tech Finder (P-04) |
| Gestor | perfil Hermes **`plusplus-p17`** (criado 22/12 04:33, clone de `painel-p05`; SOUL P-17 escrito pelo OpenCode na própria ordem) |
| Docs do projeto | `plano-execucao-gestor.md`, `especificacao-json-v1.md`, `plus-plus.schema.json`, `validar.py`, `visualizador.html`, `exemplo-cadeira.json`, `exemplo-cachorro.json` |
| Caderno | `docs/GESTOR.md` no repo do projeto (regra 14/12) |
| Brief | `briefs/2026-12-22-plusplus3d-p17-nascimento-gestor.md` (ordem `IF-20261222-006`) |
| Risco principal | "Plus-Plus" é marca registrada — nome público a definir (proposta "Bloquinhos 3D"); publicação e qualquer mudança no site Tech Finder dependem de aprovação nova do DEV |
| Evidência (22/12) | 7 arquivos depositados — plano `5.895 B` sha256 `88fca389…`, especificação `14.948 B` sha256 `726ad662…`, schema `4.822 B` sha256 `0aadc249…`, validador `10.266 B` sha256 `a67348e1…`, visualizador `24.586 B` sha256 `b4da0b11…`, cadeira `1.592 B` sha256 `d31ca6ad…`, cachorro `3.830 B` sha256 `44768778…`; validador cadeira ok (12 peças/16 travas, exit 0) e cachorro ok (18/21, exit 0, aviso single-lock); commit do repo `Plus-Plus-3D`: `7d655d5` (`7d655d538d2830d2d68e3708af5a59fd7c39dd03`); commit das fichas no `2-Gestor`: este commit (hash no relatório da ordem). Push: repo do projeto sem remoto; `2-Gestor` push pelo Gerente |

*Número P-17 atribuído em 22/12 (P-01..P-16 são os anteriores).*

---

## P-18 · Currículos/INFO

| Campo | Valor |
|---|---|
| Caminho | `C:\Users\Marlon\OneDrive\Desktop\Marlon\03 - 👤 Pessoal\📜 Documentação\Currículos\INFO` |
| Repo | git local — **sem remoto** (baseline `576e7a4`; última entrega anterior à ordem: `0e48cf6`) |
| Objetivo do Marlon | Acervo profissional do Marlon Viana: pasta `Currículos\INFO` organizada e atualizada (CTM, agentes, projetos recentes) para uma IA montar currículo sob medida para uma vaga específica; contém dados pessoais — nada é publicado |
| Estado | 🟢 **24/12 — projeto/gestor nascidos** (ordem `IF-20261224-007`; perfil `curriculos-p18`): base `IA/PERFIL/` criada, docs atualizados (CTM desde 05/10/2026; agentes; projetos 2026) e caderno `docs/GESTOR.md` |
| Stack | Markdown + git local; currículo em PDF via Python (`IA/CURRICULO`, PyMuPDF); sem site publicado |
| Gestor | perfil Hermes **`curriculos-p18`** (criado 24/12 06:38, clone de `painel-p05`; SOUL P-18 escrito pelo OpenCode na própria ordem) |
| Docs do projeto | `AGENTS.md` (raiz), `IA/DOCS/00-INDICE.md` … `14-CHANGELOG.md`, `IA/PERFIL/` (base por vaga), `IA/CURRICULO/` |
| Caderno | `docs/GESTOR.md` no repo do projeto (regra 14/12) |
| Brief | `briefs/2026-12-24-if-20261224-007-p18-curriculos-info-gestor.md` (ordem `IF-20261224-007`) |
| Risco principal | O repo contém dados pessoais — nunca publicar nem criar remoto sem ordem do DEV; nada inventado (lacuna fica "A confirmar") |
| Evidência (24/12) | `IA/PERFIL/` com 6 arquivos: README 2.674 B sha256 `80058bc6…`, 01 5.219 B `49dc2b9b…`, 02 3.543 B `eb11429b…`, 03 6.290 B `82bccf22…`, 04 5.149 B `56349def…`, 05 3.762 B `cffd1214…`; `docs/GESTOR.md` 2.971 B sha256 `1da3cfbd…`; commit do `INFO`: `9c1f834c1fbc0272d03f886e9ea2412fe7255094`; `SOUL.md` do `curriculos-p18`: 3.671 B, sha256 `4bd9a5efe79d05e781381f326cea6fed696bba95cad79ae47fe05d059274e14f`; commit das fichas: este commit (hash no relato da ordem) |

*Número P-18 atribuído em 24/12 (P-01..P-17 são os anteriores).*

