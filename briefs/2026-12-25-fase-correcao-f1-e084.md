# IF-20261225-008 — Correção F1/E-084: identidade de commit do OpenCode na rodada complementar (brief)

- **order_id:** IF-20261225-008
- **Projeto:** IF · **Origem:** regra permanente do NMarlon (quebra de regra apontada não pausa; correção enfileirada) + achado F1 grave do veredito seq 498 da IF-20261225-007 (reauditado sem_achado seq 503 com exceção F1 e retomada).
- **Repo do despacho:** `C:\MarlonScripts\2-Gestor` (base `347aec4…`, origin/master; push pendente do NMarlon).
- **Executor:** OpenCode (`oc-brief.ps1`; identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; trailer `Ordem: IF-20261225-008`). Sem push.

## Contexto já verificado (NÃO re-investigue)

- Na IF-20261225-007, a 2ª rodada do OpenCode (complemento) commitou `0799441` (1 linha em `motor/ESPEC.md` §14) com identidade do DEV (`Marlon Rebello Viana <marlonrviana@gmail.com>`), porque commitou direto sem `commit-agent.sh`; o F1 grave (seq 498) pausou o projeto e foi tratado com exceção F1 (regra do NMarlon: quebra apontada não pausa; correção enfileirada), retomada e reauditoria sem_achado (seq 503). O conteúdo está correto; o histórico não será reescrito.
- `2-Gestor/scripts/oc-brief.ps1` chama `opencode run`; o filho herda o ambiente do PowerShell. `oc-brief.ps1 -Check` valida caminhos sem chamar o OpenCode.
- Identidade canônica do executor usada por `commit-agent.sh`: `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`.

## Escopo único

1. `2-Gestor/scripts/oc-brief.ps1`: antes de iniciar o `opencode`, exportar para o processo filho as variáveis de ambiente de identidade de commit — `GIT_AUTHOR_NAME=OPENCODE-WORKSPACE`, `GIT_AUTHOR_EMAIL=opencode-workspace@2gestor.local`, `GIT_COMMITTER_NAME=OPENCODE-WORKSPACE`, `GIT_COMMITTER_EMAIL=opencode-workspace@2gestor.local` (via `$env:... = ...`, no mesmo script; nada de mexer no git config global). Comentário curto no cabeçalho: por que (E-084).
2. `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`: acrescentar ao final o verbete `## E-084 — Rodada complementar do OpenCode commitou com identidade do DEV (2026-12-25)`: o que aconteceu (commit `0799441` em 2.1 na 2ª rodada da IF-20261225-007 saiu como Marlon Rebello Viana; F1 grave seq 498; pausa; exceção F1 + retomada + reauditoria sem_achado seq 503), por que dói (F1 é grave e pausa; histórico não se reescreve), regra (rodada complementar também passa por `commit-agent.sh`; `oc-brief.ps1` agora exporta `GIT_AUTHOR_*`/`GIT_COMMITTER_*` para o filho; gestor confere `git log --format='%h %an %s'` no intervalo antes de fechar).
3. Teste novo `2-Gestor/scripts/testes/test_oc_brief_identidade.py` (unittest, sem rede, sem chamar OpenCode de verdade): lê `oc-brief.ps1` e afirma que contém as 4 variáveis com os valores certos; roda `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/oc-brief.ps1 -Check -Dir "C:/MarlonScripts/2.1 - Industries Flow" -Brief <um brief qualquer existente>` e exige exit 0 (se o teste ficar pesado, pode só ler o arquivo e rodar `-Check` uma vez). Rodar: `python scripts/testes/test_oc_brief_identidade.py -v` → OK.

## Proibido

Tocar em `scripts/commit-agent.sh`, `skills`, perfis, `.env`, estado/log do Fiscal; commitar arquivos de `cache/`; push; `git add -A`/`commit -a`; alterar `0799441` ou reescrever histórico; mexer nos outros repos.

## Critério de aceite

1. `oc-brief.ps1` contém as 4 variáveis de ambiente com os valores acima antes da chamada do opencode; `-Check` continua exit 0.
2. Verbete E-084 no arquivo de erros (append no fim).
3. `python scripts/testes/test_oc_brief_identidade.py -v` → `Ran 1 test ... OK`.
4. Commit `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261225-008` em 2-Gestor, só com: `scripts/oc-brief.ps1`, `DOCS/03-ERROS-E-APRENDIZADOS.md`, `scripts/testes/test_oc_brief_identidade.py`. Sem push.
5. Colar `git log -1 --format='%h %an <%ae> %s%n%b'`.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, delegação, bloqueios.

Ordem: IF-20261225-008
