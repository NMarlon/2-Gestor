# IF-20261224-003 — Fase B5: auto-recuperação de bloqueios conhecidos (relato)

## RESULTADO

Fase B5 entregue e medida. O playbook determinístico `C:\MarlonScripts\2-Gestor\scripts\auto_recuperacao.py` (sem IA, stdlib) detecta os três bloqueios conhecidos — `sessao_parada` (run não-terminal com inatividade >= limite no `ponte_api_perfil.py status --json` e ordem aberta), `hermes_fora` (`GET /health` do gateway local falha e há fila com trabalho) e `agents_soul` (sinal gravado por `sinalizar --tipo agents_soul --order <id>`) — e executa o playbook: escalação de 1 página ao MegaMan em `logs\auto-recuperacao\`, regra do rio (`cron-disparar.py` no `hermes_fora`; `despachante.py ociosidade --json --limite-min 0` nos demais, sem pausar projeto nem tocar o JSONL do Fiscal) e retomada em sessão nova com inventário (teto 2 por ordem, cooldown 15 min; `ponte_api_perfil.py contingencia` quando há run aberto, senão `hermes -p <perfil> -z <nota>` destacado). GESTOR-IF criou a tarefa agendada `IndustriesFlow-AutoRecuperacao` (Windows Task Scheduler, `pythonw.exe ... executar --json` a cada 5 min), mediu, faz push e fecha. OpenCode implementou código, testes e docs (2 commits com trailer).

## status

CONCLUIDO. 10 testes OK, estado real sem bloqueios (`{"bloqueios": []}`), `executar --dry-run` sem efeitos, tarefa agendada criada e executada com `LastTaskResult 0`.

## arquivos_alterados

- `C:\MarlonScripts\2-Gestor` (`origin` master): `scripts\auto_recuperacao.py` (novo, 1313 linhas), `scripts\testes\test_auto_recuperacao.py` (novo, 591 linhas), `DOCS\00-INDICE.md` — commit `c6ccec9` (`OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261224-003`); brief `24f7386`, este relato e `DOCS\P-IF-Central\GESTOR.md` (`GESTOR-IF`, trailer).
- `C:\MarlonScripts\2.1 - Industries Flow` (sem remoto): `DOCS\AUTO-RECUPERACAO.md` (novo), `RESUMO-1-PAGINA.md` — commit `994f99d` (`OPENCODE-WORKSPACE`, trailer).
- `2.3 - Fiscal`: só leitura; nenhum código/doc alterado por esta ordem (log e relatório do veredito entram no fechamento).

## comandos_executados

- `python scripts\despachante.py despachar --order IF-20261224-003 --repo "C:\MarlonScripts\2-Gestor" --repo "C:\MarlonScripts\2.1 - Industries Flow" --gestor GESTOR-IF --ator megaman` (seq 306) e `brief --arquivo ... --ator gestor` (seq 307).
- `powershell -File scripts\oc-brief.ps1 -Dir 2-Gestor -Brief briefs\2026-12-24-if-20261224-003-auto-recuperacao-bloqueios.md -LogPath logs\oc-if-20261224-003-auto-recuperacao.log -TimeoutSec 3000 -Detach` → `exit=0`, `modelo_usado=opencode/deepseek-v4.1-flash-free`, `tentativas=2`.
- `python scripts\testes\test_auto_recuperacao.py -v` (gestor) → `Ran 10 tests in 24.501s` / `OK`.
- `python scripts\auto_recuperacao.py detectar --json` → `{"bloqueios": []}` exit 0; `executar --dry-run --json` → exit 0 sem arquivos novos.
- `Register-ScheduledTask -TaskName IndustriesFlow-AutoRecuperacao` (PowerShell, padrão da `IndustriesFlow-SyncEstadoPainel`) e `Start-ScheduledTask` de prova.

## evidencia

- Testes (reexecução do gestor): `Ran 10 tests in 24.501s` / `OK` — casos 1–10 (sem bloqueio; hermes_fora detectar/dry-run/executar; sessao_parada inventário+contingência; contingência exit 2 sem retry; teto 2 retomadas; agents_soul sinal/escalação/nota/CLI/cooldown/teto; agents_soul com run na ponte usa contingência; dry-run sem escrita; estado corrompido; JSON e silêncio).
- Estado real: `detectar --json` → `{"bloqueios": []}`, exit 0; `executar --dry-run --json` → exit 0 e `2-Gestor\logs\` sem arquivo `auto-recuperacao*`.
- Tarefa `IndustriesFlow-AutoRecuperacao`: State Ready, `LastRunTime 24/12/2026 02:12:23`, `LastTaskResult 0`, `NextRunTime 02:13:10` (repetição 5 min, `pythonw.exe "C:\MarlonScripts\2-Gestor\scripts\auto_recuperacao.py" executar --json`, WorkingDirectory `C:\MarlonScripts\2-Gestor`).
- `git log` dos 2 commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261224-003`; `git status --short` limpo em 2.1; em 2-Gestor só os untracked pré-existentes `cache/evidencias-IF-20261222-005/` e `cache/scratch/`.

## nao_testado

- `hermes -p <perfil> -z <nota>` real e `ponte_api_perfil.py contingencia` real (os testes usam fakes; a contingência real já foi provada na B3).
- `hermes_fora` com gateway realmente derrubado (o probe foi testado com stub 503; saúde real = 200).
- Ordem com run travado real (não houve ordem aberta na ponte durante esta ordem).
- Push: o de `2-Gestor` é feito antes de fechar (ver adendo); `2.1` e `2.3` são sem remoto.

## riscos

- `sessao_parada` cobre só ordem com run aberto no registro da ponte (B3); ordem disparada por `hermes -p -z` (cron) não tem run registrado — declarado no doc.
- `hermes_fora` prova o gateway local (`/health`), não o CLI nem perfis individualmente.
- Retomada por `hermes -p -z` não para a sessão CLI antiga (não há stop): o teto de 2 e a nota de inventário limitam o risco de dois escritores.
- O playbook não pausa projeto nem despacha ordem de outro projeto; a `proxima` da regra do rio aparece na escalação via `ociosidade`.

## proximo_passo

- Este relato registrado, push do 2-Gestor, `fechar --order IF-20261224-003 --ator megaman`, adendo do veredito e commit de `log\industries-flow.jsonl` + relatório do Fiscal.
- Próxima da fila: `IF-20261224-004` (Fase C: semana de medição e certificação).

## Delegacao

- OpenCode (`OPENCODE-WORKSPACE`, sessão `ses_d59950d84ffepK2iJvoBHZYmJV`): `auto_recuperacao.py`, testes e docs (`c6ccec9`, `994f99d`).
- GESTOR-IF: despacho/brief, medição, tarefa agendada, push, fechamento e adendo. Nenhum SOUL/AGENTS de perfil tocado.

## Onde está registrado

- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` (`IF-20261224-003`, seq 285 ordem, 306 despacho, 307 brief).
- Contrato: `C:\MarlonScripts\2.1 - Industries Flow\DOCS\AUTO-RECUPERACAO.md`.
- Brief: `C:\MarlonScripts\2-Gestor\briefs\2026-12-24-if-20261224-003-auto-recuperacao-bloqueios.md`; este relato; adendo `...-veredito-fiscal.md`.
- Log do OpenCode: `C:\MarlonScripts\2-Gestor\logs\oc-if-20261224-003-auto-recuperacao.log`.

Ordem: IF-20261224-003
