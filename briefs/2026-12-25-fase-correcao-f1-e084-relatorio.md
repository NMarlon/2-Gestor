# IF-20261225-008 — Correção F1/E-084: identidade de commit do OpenCode (relato)

## RESULTADO
Correção feita na fonte: `2-Gestor/scripts/oc-brief.ps1` agora exporta para o processo filho `GIT_AUTHOR_NAME`/`GIT_AUTHOR_EMAIL` e `GIT_COMMITTER_NAME`/`GIT_COMMITTER_EMAIL` como `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>` (linhas 207–210, comentário no cabeçalho); `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md` ganhou o verbete E-084 (linha 1542); teste novo `scripts/testes/test_oc_brief_identidade.py` confere as variáveis e o `-Check`. Commit `db1062c` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261225-008`) só com os 3 arquivos.

## status
CONCLUIDO — teste `Ran 1 test in 1.649s / OK`; `-Check` exit 0; E-084 registrado; sem push (guarda do ambiente).

## arquivos_alterados
- 2-Gestor: `95abfa9` (brief, GESTOR-IF), `db1062c` (`scripts/oc-brief.ps1`, `DOCS/03-ERROS-E-APRENDIZADOS.md`, `scripts/testes/test_oc_brief_identidade.py`), relato (este commit).

## comandos_executados
`despachante.py despachar` (008, repo 2-Gestor base `347aec4`), `brief`, `oc-brief.ps1` (exit 0, `deepseek-v4.1-flash-free`), `python scripts/testes/test_oc_brief_identidade.py -v`, `despachante.py falha-push`, `fiscal.py pre-averiguar --order IF-20261225-008`.

## evidencia
- `Ran 1 test in 1.649s / OK`.
- `grep`: `207: $env:GIT_AUTHOR_NAME = 'OPENCODE-WORKSPACE'`, `209: $env:GIT_COMMITTER_NAME = 'OPENCODE-WORKSPACE'`, `1542:## E-084 — Rodada complementar do OpenCode commitou com identidade do DEV (2026-12-25)`.
- `git show --stat db1062c`: 3 arquivos, 95 inserções.
- Reauditoria da 007 com exceção F1 aplicada: veredito seq 503 `sem_achado`, `pausa=false`.

## nao_testado
Não rodei um `git commit` real do OpenCode sob o novo ambiente para ver a identidade sair OPENCODE-WORKSPACE (o teste lê o script e roda `-Check`); o próximo commit de OpenCode é a prova viva. Push continua bloqueado pela guarda do ambiente.

## riscos
O `GIT_AUTHOR_*` vale para o filho do `oc-brief.ps1`; commits feitos por outros caminhos (gestor, scripts) continuam dependendo de `commit-agent.sh`. O commit histórico `0799441` (identidade do DEV, 1 linha de doc) permanece no histórico, documentado no E-084; a exceção F1 (seq 500), a retomada (seq 501) e a reauditoria sem_achado (seq 503) tratam o achado.

## proximo_passo
Fase 2 (daemon, sessão viva por projeto, envelope com palavras literais) como ordem própria; push pendente do NMarlon (2-Gestor e 2.1).

## Onde está registrado
`2-Gestor/scripts/oc-brief.ps1`, `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md` (E-084), `2-Gestor/scripts/testes/test_oc_brief_identidade.py`, ledger seq 499–503, `2-Gestor/logs/oc-correcao-f1-e084.log`.

Ordem: IF-20261225-008
