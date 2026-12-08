# GESTOR · P-02 Reconhecedor de Rostos de Imagens

**Estado:** 2026-12-08 · serviço local **no ar** em `http://127.0.0.1:8000` (UVicorn, PID 27956, log `logs/server-20261208.log`); medido por HTTP e pela UI renderizada. Antes: 2026-12-02 — correção do bloqueio do Smart App Control aplicada no repo (commits `e505f44`, `21decca`); decisão sobre o SAC aguarda o DEV (`Q-048`).

## Quem é de quê

- Projeto: `C:\MarlonScripts\1-Mini-Projetos\Reconhecedor de Rostos de  Imagens` (dois espaços antes de "Imagens"). Branch `main`. Repo próprio.
- Executor: OpenCode, assinatura `OPENCODE-P02 <p02@2gestor.local>`.
- O P-02 estava "a designar" (`Q-024`); a sessão de 02/12 assumiu o projeto por ordem direta do DEV.

## Sessão de 2026-12-02 — boot quebrado por DLL bloqueada

O DEV trouxe o erro do CMD: `ImportError: DLL load failed while importing _result_cy: Uma política de Controle de Aplicativo bloqueou este arquivo.`

- **Medição do gestor:** `HKLM\SYSTEM\CurrentControlSet\Control\CI\Policy\VerifiedAndReputablePolicyState = 1` (Smart App Control ligado). `Microsoft-Windows-CodeIntegrity/Operational` registra em 02/12 11:55:40 eventos 3077/3033/3118 bloqueando o `python.exe` do `.venv` ao carregar `sqlalchemy\engine\_result_cy.cp311-win_amd64.pyd` (política `VerifiedAndReputableDesktop`). Bloqueio **intermitente** — no mesmo dia o app voltou a importar sem mudança.
- **Procedimento:** brief de plano (`briefs/2026-12-02-p02-sac-sqlalchemy-plano.md`, OpenCode `--agent plan`), revisão e aprovação com três ajustes (filtro `*.pyd` sem sufixo ABI, renomear só com irmão `.py`, falhar alto se travado), build (`...-build.md`) e correção do cabeçalho perdido (`...-fix-heading.md`).
- **Entrega:** `e505f44` + `21decca`. SQLAlchemy opera em puro-Python; o passo novo do `scripts/setup.ps1` reaplica em venv nova ou após `pip install -U sqlalchemy`.
- **Tarefa:** `T-P02-020` em `DOCS/04-TAREFAS.md`. **Pergunta aberta:** `Q-048` (SAC).
- **Limite conhecido:** a correção cobre só as DLLs do SQLAlchemy. Se o SAC bloquear `.pyd`/DLL de outra dependência (opencv, onnxruntime, numpy, scipy, sklearn), não há fallback — a decisão é do DEV sobre a política da máquina.

## Sessão de 2026-12-08 — leitura do funcionamento e boot do serviço

Ordem do DEV: entender como funciona e ligar o servidor.

**Como funciona (medido no código, não deduzido):** FastAPI + Uvicorn servindo
`app/main.py` (904 linhas, 33 rotas) e `app/static/index.html` (1249 linhas).
Fluxo: `POST /api/scan` → `processor.process_folder` em thread daemon (InsightFace
buffalo_l: SCRFD detecta, ArcFace gera embedding de 512 d) → grava `Face` rows +
thumb → `POST /api/cluster` agrupa por centróide vetorizado em blocos de
`CLUSTER_CHUNK=2048` → `person_stats` materializa contagens. UI em três níveis:
pessoas → fotos da pessoa → foto inteira com caixas. SQLite em `data/faces.db`
(228 MB), thumbs em `data/thumbs/` (1,2 MB por recorte, servidos por
`app.mount("/thumbs", StaticFiles(...))`).

**Boot:** `PYTHONPATH= .venv/Scripts/python.exe -m uvicorn app.main:app --host
127.0.0.1 --port 8000` (o `scripts/run.ps1` usa `--reload`; subi sem reload para
não deixar vigia solto). `import app.main` passou sem bloqueio do SAC desta vez.

**Medição do que está servido:**
- `GET /` → 200, 55.160 B, título `Reconhecedor de Rostos`.
- `GET /api/stats` → `images 21482 / processed 21482 / faces 52726 / people 17467 /
  tags 1 / unassigned 0`.
- `GET /api/people?limit=3` → 200, `total 10414` (pessoas com nome/visíveis), nomes
  reais (Elder Viana, Sister Becegato, Elder Tavares).
- `GET /thumbs/face_4478.jpg` → 200, `image/jpeg`, 1.273.263 B.
- UI aberta no navegador: contadores preenchidos, lista de pessoas com miniatura,
  27 de 29 imagens do primeiro quadro carregadas (`naturalWidth>0`).

**Limite conhecido, não testado:** não existe `~/.insightface` nem nenhum `.onnx`
no perfil do usuário ou no projeto. O acervo antigo (21.482 fotos, 52.726 rostos)
navega inteiro, mas **escanear foto nova vai tentar baixar o buffalo_l (~300 MB)**
na primeira chamada a `face_engine.get_app()`. Não rodei scan para não disparar o
download sem ordem do DEV.

**Observação de dado:** a única tag, "Identificação Quebrada", aparece com
`face_count 0 / people_count 0`. Não investiguei — fora do escopo do boot.

**OpenCode:** não precisou de brief. Não havia código a escrever: o boot passou de
primeira e a correção que faltava (SAC/SQLAlchemy) já estava commitada em
`e505f44`. Briefar o executor para digitar `python -m uvicorn` seria teatro e
colocaria um segundo escritor num repo com servidor vivo. Registrado aqui o
critério; se o DEV quiser o executor em toda partida, o brief é de uma linha.

## Pendências do P-02 fora desta sessão

- `T-006` (documentação no padrão do Marlon) e `T-007` (validar fluxo completo com dado real) continuam abertas em `DOCS/04-TAREFAS.md`.
- `?? .scan_pass2_done` (0 byte, raiz do repo) permanece untracked de propósito; não é escopo desta correção.
