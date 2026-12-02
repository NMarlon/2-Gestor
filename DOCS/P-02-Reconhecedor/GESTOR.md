# GESTOR · P-02 Reconhecedor de Rostos de Imagens

**Estado:** 2026-12-02 · serviço local de pé; correção do bloqueio do Smart App Control aplicada no repo (commits `e505f44`, `21decca`); venv com 0 `.pyd` do SQLAlchemy e fallback puro-Python ativo; decisão sobre o SAC aguarda o DEV (`Q-048`).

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

## Pendências do P-02 fora desta sessão

- `T-006` (documentação no padrão do Marlon) e `T-007` (validar fluxo completo com dado real) continuam abertas em `DOCS/04-TAREFAS.md`.
- `?? .scan_pass2_done` (0 byte, raiz do repo) permanece untracked de propósito; não é escopo desta correção.
