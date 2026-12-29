# Relato IF-20261228-010 — espelho automático (script determinístico, sem IA) do pacote MegaMan

## RESULTADO

COMPLETO. Entregue o espelho automático do pacote de continuidade do MegaMan no PC, 100% script stdlib (sem IA, sem chamada a LLM, zero token depois de pronto):
- Fonte estável desenhada e criada: repositório GitHub PRIVADO `NMarlon/MegaMan-Estado` com GitHub Releases, tag `pacote-AAAA-MM-DD`, assets `pacote-continuidade-megaman-AAAA-MM-DD.zip` + `sha256.txt`. Semeados: README (commit inicial) e release `pacote-2026-12-26` (assets: zip 18.200.389 B, sha256 84da696b2a3996103158e658e0a30febe281105faa1eb845e571a4a8607ebc53; sha256.txt).
- Token de leitura (PAT da conta) fora do git em `C:\Users\Marlon\.config\megaman-estado\token.txt` (ACL só do usuário; nunca impresso/logado).
- Script `scripts\espelho_automatico.py` (459 linhas, stdlib): consulta `/releases`, escolhe a release `pacote-<data>` mais recente com os dois assets, baixa para `.part` e renomeia, confere sha256 contra o `sha256.txt`, extrai/verifica reutilizando `ESPELHO.verificar_pacote()` do `espelhar-pacote-continuidade.py` (refatorado para expor a função; CLI antigo preservado), log local append JSONL + `ultimo.json` (sem token/URL/conteúdo pessoal). Exit 0 = ok/ja_espelhado/sem_token/sem_release; exit 1 = falha (só rastro; NÃO chama IA).
- Tarefa agendada `IndustriesFlow-EspelhoAutomatico` instalada (pythonw, `--once`, WorkingDirectory 2-Gestor, repetição PT6H, sem console); instalador `scripts\instalar_espelho_automatico.ps1` (idempotente, sem admin).
- Prova viva de ciclo completo feita pelo gestor, independente do OpenCode: ciclo `ok` com extração real da release (154 arquivos, 19.431.352 bytes) num tmp curto; execução real → `ja_espelhado`; `Start-ScheduledTask` → `ultimo.json` atualizado.

## status

CONCLUIDO — ordem entregue, verificada e pronta para fechamento.

## arquivos_alterados

2-Gestor (commit 3750cd4, OPENCODE-WORKSPACE, Ordem: IF-20261228-010):
- scripts\espelho_automatico.py (novo, 459 linhas)
- scripts\espelho-automatico.json (novo: repositorio, token_file, espelho_dir, log_dir)
- scripts\instalar_espelho_automatico.ps1 (novo, 149 linhas)
- scripts\testes\test_espelho_automatico.py (novo, 363 linhas, 17 testes)
- scripts\espelhar-pacote-continuidade.py (refatorado: +verificar_pacote(); CLI preservado)
- DOCS\17-ESPELHO-AUTOMATICO.md (novo, canônico) + DOCS\00-INDICE.md (ponteiro)
2-Gestor (GESTOR-IF): briefs\2026-12-29-espelho-automatico-script.md (503df69) e este relato.
2.1 - Industries Flow (GESTOR-IF 10e339a): RESUMO-1-PAGINA.md (ponteiro de 1 linha).
Fora de repo: repo GitHub privado NMarlon/MegaMan-Estado (README + release); token_file; logs em 2-Gestor\logs\espelho-automatico\; tarefa agendada.

## comandos_executados

$ cd "C:/MarlonScripts/2-Gestor" && python scripts/testes/test_espelho_automatico.py  → Ran 17 tests in 0.992s / OK (exit 0)
$ python scripts/espelho_automatico.py --once --config <cfg tmp com espelho_dir curto>  → {"status": "ok", "release": "pacote-2026-12-26", "arquivos": 154, "bytes": 19431352} exit 0
$ python scripts/espelho_automatico.py --once  → {"status": "ja_espelhado", "arquivos": 154, "bytes": 19431352} exit 0
$ powershell -File scripts/instalar_espelho_automatico.ps1  → tarefa criada (State Ready, Action pythonw.exe, Repetition PT6H, LastTaskResult 0)
$ Start-ScheduledTask -TaskName IndustriesFlow-EspelhoAutomatico → logs\espelho-automatico\ultimo.json regravado 04:40:02Z ja_espelhado
$ python scripts/varrer_janelas.py → "\IndustriesFlow-EspelhoAutomatico | Ready | oculto | pythonw.exe (sem console)"; visivel_capaz=1 = só a tarefa antiga OpenCode Mobile - Iniciar (pendência já conhecida de ACL)
$ python scripts/espelhar-pacote-continuidade.py --help → CLI antigo ok (mesmas flags)

## evidencia

- Testes: `Ran 17 tests in 0.992s` / `OK` (exit 0) — `scripts\testes\test_espelho_automatico.py`.
- Ciclo real pela API/site do GitHub (token do arquivo, nunca impresso): download do zip da release `pacote-2026-12-26`, sha256 conferido contra `sha256.txt` (84da696b2a39…), extração e verificação completas: `154` arquivos, `19431352` bytes, MANIFESTO 153/153, UTF-8 e 07-avatar ok; saída JSON `status: ok` exit 0.
- Idempotência: 2ª execução real `status: ja_espelhado` exit 0; `logs\espelho-automatico\espelho-automatico.jsonl` e `ultimo.json` gravados (sem segredo).
- Tarefa: `Get-ScheduledTask -TaskName IndustriesFlow-EspelhoAutomatico` = Ready; ação `C:\Users\Marlon\AppData\Local\Programs\Python\Python311\pythonw.exe "C:\MarlonScripts\2-Gestor\scripts\espelho_automatico.py" --once`; PT6H; `Start-ScheduledTask` regravou `C:\MarlonScripts\2-Gestor\logs\espelho-automatico\ultimo.json` às 04:40:02Z.
- `varrer_janelas.py` exit 0: tarefa nova classificada `oculto | pythonw.exe (sem console)`.
- Commits: `3750cd4 OPENCODE-WORKSPACE` (trailer `Ordem: IF-20261228-010`) no 2-Gestor; `503df69` (brief) e `10e339a` (ponteiro 2.1) GESTOR-IF; push 2-Gestor/2.1 0/0 conferido com `git rev-list --left-right --count origin/master...HEAD`.
- Segredo: token só em `C:\Users\Marlon\.config\megaman-estado\token.txt` (icacls /inheritance:r); nada de token/URL em log, brief, relato ou commit.

## nao_testado

- O lado do MegaMan: publicar uma release nova (o MegaMan ainda não tem token de escrita; instruções no DOCS 17).
- Um pacote com data futura real vindo do MegaMan (o ciclo real usou a release semeada com o pacote 2026-12-26).
- Falha real de rede/API (coberta por testes unitários com fixtures; sem teste de rede desligada ao vivo).
- Teste em outra máquina (só neste PC).

## riscos

- O token atual é PAT clássico da conta (via credential manager) — lê o repo privado; fica em arquivo com ACL do usuário; se vazar, revogar e gerar outro. Para o MegaMan publicar, precisa de token próprio (de preferência fine-grained, só contents:read/write deste repo), entrega pelo canal seguro.
- O caminho do espelho respeita a política de 260 caracteres do `espelhar` (o tmp de prova longo estourou; o caminho real fica ~230): um pacote futuro com nome de arquivo mais longo pode precisar de ajuste — o script loga `falha`/`verificacao_falhou`, sem corromper.
- Enquanto o MegaMan não publicar release nova, o script fica em `ja_espelhado` (sem erro).

## proximo_passo

- MegaMan: a cada pacote novo, criar release `pacote-<AAAA-MM-DD>` no repo privado NMarlon/MegaMan-Estado com os assets do zip + `sha256.txt` (contrato em 2-Gestor\DOCS\17-ESPELHO-AUTOMATICO.md). NMarlon precisa gerar/dar ao MegaMan um token de escrita (fine-grained, contents deste repo) — pendência dele.
- Vigia/gestor: ler `2-Gestor\logs\espelho-automatico\ultimo.json`; se `status=falha`, diagnosticar (IA só então).

## Delegacao

OpenCode (OPENCODE-WORKSPACE, commit 3750cd4; log em 2-Gestor\logs\oc-espelho-automatico.log, exit=0): escreveu o script, a config, o instalador, os 17 testes, refatorou o espelhar-pacote-continuidade.py e escreveu o DOCS 17 + ponteiro 00-INDICE + edição do RESUMO-1-PAGINA (2.1). Gestor: desenho da fonte (repo/releases), criação do repo privado + release com assets, token_file, brief/registro, ponteiro 2.1 commitado (10e339a), prova viva independente (testes, ciclo ok, ja_espelhado, tarefa via Start-ScheduledTask, varrer_janelas), relato, push, fechamento.

## Perguntas do OpenCode

nenhuma.

## Onde está registrado

- Ledger: 2.3 - Fiscal\log\industries-flow.jsonl — ordem seq 853, despacho seq 860, brief seq 863, relato (registro após este arquivo), veredito no adendo.
- Brief: 2-Gestor\briefs\2026-12-29-espelho-automatico-script.md (evento seq 863).
- Doc canônico: 2-Gestor\DOCS\17-ESPELHO-AUTOMATICO.md.
- Fonte: https://github.com/NMarlon/MegaMan-Estado (privado) — release `pacote-2026-12-26`.
- Logs: 2-Gestor\logs\espelho-automatico\ (ultimo.json, espelho-automatico.jsonl).

Ordem: IF-20261228-010
