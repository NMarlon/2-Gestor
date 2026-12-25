# IF-20261225-002 — Remotos privados: repo único PRIVADO AutoTech + remoto privado Plus-Plus 3D (brief)

- **order_id:** IF-20261225-002
- **Projeto:** IF (fluxo)
- **Origem:** DEV via MegaMan — fila aprovada, posição 20.924 "criar-remotos-privados"; aprovada por NMarlon em 2026-12-23 23:54 ("importantíssimo").
- **Repos do despacho (bases gravadas no despacho seq 443):**
  - `C:\MarlonScripts\AutoTech` — base `7fcd356` (repo local novo, branch `master`, 1 commit vazio `GERENTE` com trailer `Ordem: IF-20261225-002`; ainda sem remoto)
  - `C:\MarlonScripts\2-Gestor` — base `0f34575` (remoto `origin` https://github.com/NMarlon/2-Gestor.git, público, branch master)
  - `C:\MarlonScripts\2.1 - Industries Flow` — base `494679b` (sem remoto)
  - `C:\MarlonScripts\2.3 - Fiscal` — base `e896ef9` (sem remoto; `estado/modelos-*` modificados pelo vigia NÃO entram/commitam)
  - `C:\MarlonScripts\Plus-Plus-3D` — base `7d655d5` (sem remoto; 2 commits: `dfb1a9a`, `7d655d5`)
- **Executor:** OpenCode (delegado via `oc-brief.ps1`, identidade `OPENCODE-WORKSPACE`). O gestor/MegaMan cria os repos privados no GitHub (API), adiciona remotos, faz os pushes, confere visibilidade/listagem no provedor, relata e fecha. **Push é do gestor — o OpenCode NÃO faz push.**
- **Teto de consumo (IF):** teto temporário dez/2026 = 110% mensal (exceção `TETO` seq 356, escopo IF, válida até 2027-01-01T02:59:59Z). Leitura 2026-12-25 06:04 BRT (`fiscal.py teto --json`): `percentual_atual=20.0`, `consumo_dia_pp=0.0`, `projecao_fim=20.0`, `gatilho=false`. Respeitar o Fluxo de Modelos Grátis Primeiro; se o fiscal bloquear por teto, parar e relatar sem contornar.

## Plano escrito e reavaliado (aprovado antes de executar)

Regra do NMarlon (2026-12-24): planejar antes sempre — plano por escrito no brief, registrado antes de qualquer commit, reavaliado/aprovado pelo gestor. Este plano foi reavaliado e aprovado pelo gestor (MegaMan) antes de qualquer commit da ordem.

**Desenho aprovado — AutoTech é um snapshot consolidado (não é monorepo destrutivo):** o repo privado `NMarlon/AutoTech` recebe UMA fotografia das 4 pastas do fluxo como diretórios de topo, gerada a partir do commit `HEAD` de cada pasta de origem (`git archive HEAD`), sem importar histórico e **sem tocar em `.git`, remotes ou branches das pastas originais**. Assim:
- `2-Gestor` mantém o fluxo atual intacto: repo local `C:\MarlonScripts\2-Gestor`, `origin` https://github.com/NMarlon/2-Gestor.git (público), push `master` funcionando — nada muda.
- `2.1 - Industries Flow` e `2.3 - Fiscal` continuam locais (sem remoto), exatamente como estão; `2.2 - Gerentes` continua vazia (papel Gerente aposentado em 2026-12-23; histórico em `2-Gestor/DOCS/08-GERENTE`).
- Nenhum histórico é duplicado: o snapshot é um commit único (sem pais copiados); os históricos originais ficam só nos repos originais.
- Atualização futura do snapshot é manual e explícita (receita no README), em nova ordem; nada automático escreve no AutoTech. Não há decisão irreversível: criar repo novo + pastas é reversível e nenhum repo/remote/histórico existente é alterado.

**Plus-Plus 3D:** criar o remoto privado `NMarlon/Plus-Plus-3D` (API) e fazer push do branch `master` existente (2 commits, sem alterar histórico). Antes não havia nenhum remote.

## Contexto já verificado na fonte (NÃO re-investigue)

- **GitHub:** conta `NMarlon` autenticada via credencial do GCM (token usado só em memória pelo gestor; nunca impresso). `GET /repos/NMarlon/2-Gestor` → 200, `private=false` (público), `default_branch=master`. `GET /repos/NMarlon/AutoTech` → 404 e `GET /repos/NMarlon/Plus-Plus-3D` → 404 (nomes livres). O gestor cria os dois repos como **private=true**; o OpenCode não chama a API do GitHub.
- **Estado dos repos de origem (medido 06:04 BRT):**
  - `2.1 - Industries Flow`: HEAD `494679b`, 27 commits, 188 arquivos rastreados, working tree limpo (só zip ignorado do espelho fora do git).
  - `2.2 - Gerentes`: pasta vazia, sem git (0 arquivos).
  - `2.3 - Fiscal`: HEAD `e896ef9`, 82 commits, 85 arquivos rastreados; `estado/modelos-aplicados.json`, `estado/modelos-aviso.md`, `estado/modelos-vigentes.json` modificados pelo vigia (NÃO commitar/levar ao snapshot — `git archive HEAD` já os pega no estado do commit).
  - `2-Gestor`: HEAD `0f34575` (vai avançar com o commit do brief desta ordem antes do OpenCode rodar — capture o HEAD no momento do snapshot), 577 commits, 460 arquivos rastreados; `cache/` e `logs/` não rastreados/ignorados (ficam fora).
  - `Plus-Plus-3D`: HEAD `7d655d5`, 2 commits, 9 arquivos rastreados, working tree limpo.
- **Tamanhos dos archives:** ≈20 MB (2.1, inclui espelho-muse), ≈1,2 MB (2.3), ≈5,5 MB (2-Gestor), ≈82 KB (Plus-Plus-3D). Nenhum arquivo > 3 MB.
- **Pré-varredura de segredos (gestor, 06:05 BRT):** árvores de `2.3`, `2-Gestor` e `Plus-Plus-3D` → 0 achados; histórico completo do `Plus-Plus-3D` (2 commits) → 0 achados; `2.1` → 3 ocorrências benignas em `espelho-muse/**/regras-de-email.md:25` (regra de busca do Gmail `- Senha: subject:{...}`, não é segredo). O scanner novo deve tratar isso como falso positivo (regra de atribuição não deve casar valor com `{`/prefixo `subject:`).
- **Git/identidade:** `commit-agent.sh` exige repo com HEAD existente (o AutoTech já tem o commit base `7fcd356`); commitar com `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "..." -m "Ordem: IF-20261225-002" -- <caminhos>` rodando do cwd do repo. Em Python no Windows, `git` do PATH falha (`PermissionError: [WinError 5]`) — usar `C:/Program Files/Git/cmd/git.exe`. Proibidos `git add -A`/`git add .`/`commit -a`/`--amend`/`rebase`/`push --force`.
- **Regra de segredo:** nada de valor de segredo em brief, relato, commit, log ou stdout/stderr. O scanner imprime só caminho:linha, regra e tamanho mascarado.

## Escopo único

### A. Snapshot AutoTech em `C:\MarlonScripts\AutoTech`

1. Para cada pasta de origem, extrair o tree do `HEAD` para dentro de `C:\MarlonScripts\AutoTech\<nome-da-pasta>` (mesmos nomes exatos):
   - `"C:/Program Files/Git/cmd/git.exe" -C "C:/MarlonScripts/2.1 - Industries Flow" archive HEAD` → extrair em `C:/MarlonScripts/AutoTech/2.1 - Industries Flow`
   - idem `2.3 - Fiscal` → `C:/MarlonScripts/AutoTech/2.3 - Fiscal`
   - idem `2-Gestor` → `C:/MarlonScripts/AutoTech/2-Gestor` (HEAD do momento do snapshot, após o commit do brief)
   - `2.2 - Gerentes` (vazia, sem git): criar a pasta com `LEIA-ME.md` curto (pasta vazia por desenho; papel Gerente aposentado em 2026-12-23; histórico em `2-Gestor/DOCS/08-GERENTE`; nada a migrar).
   Usar `git archive` (não cópia do working tree): pega exatamente o commitado, sem `.git` e sem não-rastreados (cache/, logs/, estado/modelos-* modificados ficam fora).
2. `README.md` na raiz do AutoTech: o que é (snapshot consolidado privado das 4 pastas do fluxo Industries Flow, decidido por NMarlon em 2026-12-23 23:54); tabela origem → pasta no AutoTech → commit capturado → nº de arquivos; data/hora UTC do snapshot; regra de privacidade (nasce privado, sempre privado; tornar público é decisão exclusiva do NMarlon; sem convites/colaboradores); aviso de que os repos originais seguem sendo a fonte e seus fluxos de commit/push não mudaram (2-Gestor mantém origin público e push; 2.1/2.3 locais; 2.2 vazia); receita manual de atualização futura (repetir o `git archive` a partir do novo HEAD de cada pasta e commitar; não há script automático nesta ordem).
3. Commit no AutoTech (branch `master`), autor `OPENCODE-WORKSPACE`, trailer, rodando com cwd `C:/MarlonScripts/AutoTech`:
   `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "OPENCODE-WORKSPACE: snapshot privado AutoTech — 4 pastas do fluxo" -m "Ordem: IF-20261225-002" -- "2.1 - Industries Flow" "2.2 - Gerentes" "2.3 - Fiscal" "2-Gestor" README.md`
   Conferir `git status --short` limpo e `git log -1` com o trailer. **Não fazer push.**

### B. Scanner de segredos reutilizável em `2-Gestor`

- Novo `2-Gestor/scripts/varrer_segredos.py` (stdlib, Python 3.11, sem dependências; docstring curta):
  - CLI: `python scripts/varrer_segredos.py --tree <dir> [--json]` e `python scripts/varrer_segredos.py --git-history <repo> [--json]`.
  - `--tree`: varre a árvore recursivamente, pulando `.git`, `node_modules`, `__pycache__`, `.venv`, `venv`; ignora binários (NUL nos primeiros 4 KB) e arquivos > 3.000.000 bytes (contar pulados no resumo).
  - Detecta por **nome**: `.env`, `.env.*`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*.keystore`, `*.jks`, `id_rsa`, `id_ed25519`, `credentials*`, `secrets.{json,yml,yaml,txt,env}`.
  - Detecta por **conteúdo**: bloco `-----BEGIN ... PRIVATE KEY-----`; AWS access key `AKIA[0-9A-Z]{16}`; GitHub tokens (`ghp_`/`gho_`/`ghu_`/`ghs_`/`ghr_` + 36+ alnum, `github_pat_` + 20+); Slack `xox[baprs]-...`; Google API `AIza...` (35); tokens `sk-...` longos (20+); `Bearer <token 24+>`; URL com basic auth (`https://user:pass@`); e atribuições literais (`password|passwd|senha|secret|token|api_key|apikey|access_key|client_secret` `=`/`:` valor) **só quando o valor parecer segredo** (≥ 12 chars, letra e número, sem espaço, sem `{`/`}`/`$`, e excluindo placeholders tipo `YOUR_`, `xxx`, `***`, `example`, `changeme`, `os.environ`, `getenv`, `${...}`). A regra de atribuição NÃO pode casar regras de busca de e-mail como `Senha: \`subject:{...}\`` (valor contém `{` ou prefixo `subject:`/`from:`).
  - `--git-history`: varre todos os blobs de todos os refs (`git rev-list --all --objects` + `git cat-file`) com as mesmas regras, usando `C:/Program Files/Git/cmd/git.exe` (o `git` do PATH falha em subprocesso Python no Windows).
  - Saída: uma linha por achado com caminho, linha, nome da regra e tamanho mascarado (ex.: `caminho:linha regra (len=N)`) — **nunca o valor nem trecho dele**; linha final `FINDINGS=N`; `--json` com a lista mascarada. Exit `0` sem achados, `2` com achados, `1` erro de uso/ambiente.
- Novo `2-Gestor/scripts/testes/test_varrer_segredos.py` (unittest, tempdirs, valores de fixture obviamente falsos, nunca reais): árvore limpa → exit 0; `.env` + bloco de chave privada + `AKIA...` de fixture → exit 2 e nenhum valor no stdout; `--json`; `--git-history` em repo temporário com blob contendo fixture → exit 2 e repo limpo → 0; binário > 3 MB ignorado. Rodar `python scripts/testes/test_varrer_segredos.py -v` e reportar `Ran N tests ... OK`.
- **Rodar o scanner (antes de qualquer push) e colar a saída resumida no retorno/log:**
  - `python scripts/varrer_segredos.py --tree "C:/MarlonScripts/AutoTech"` → esperado `FINDINGS=0` (exit 0)
  - `python scripts/varrer_segredos.py --tree "C:/MarlonScripts/Plus-Plus-3D"` → esperado `FINDINGS=0`
  - `python scripts/varrer_segredos.py --git-history "C:/MarlonScripts/Plus-Plus-3D"` → esperado `FINDINGS=0`
  - Se qualquer um acusar achado: **PARE** e reporte no retorno (caminho:linha/regra, sem valor); o gestor decide (não contornar).

### C. Commits (por repo, trailer `Ordem: IF-20261225-002`, autor `OPENCODE-WORKSPACE`)

- `AutoTech`: os 4 diretórios + `README.md` (item A.3).
- `2-Gestor`: `scripts/varrer_segredos.py`, `scripts/testes/test_varrer_segredos.py`.
- **Não** commitar em `2.1`, `2.3 - Fiscal`, `Plus-Plus-3D`; **não** commitar brief/relato (é do gestor), `cache/`, `logs/`, `estado/modelos-*`. **Não fazer push.**

## Proibido

- Fazer `git push`, criar/alterar repo no GitHub, usar API/token do GitHub, adicionar remotos, ou qualquer operação fora de `C:\MarlonScripts\AutoTech` e dos dois arquivos novos em `2-Gestor/scripts/`.
- Tocar em `2.1 - Industries Flow`, `2.3 - Fiscal`, `Plus-Plus-3D` (somente leitura: `git archive`/`git rev-list`), no site principal Tech Finder, em `.env`/segredos/perfis Hermes, em `2-Gestor/briefs/` ou em qualquer arquivo de outra ordem.
- Imprimir valor/trecho de segredo em stdout/stderr/log/commit; editar o brief registrado; inventar saída/medição; `git add -A`/`git add .`/`commit -a`/`--amend`/`rebase`/`push --force`; heredoc em sessão unattended (grave scripts em arquivo); rodar a suíte inteira do projeto.
- Se algo falhar (teste, permissão), parar o item e relatar honestamente em vez de improvisar.

## Critério de aceite (verificável)

1. **A1 (snapshot):** em `C:\MarlonScripts\AutoTech`, `git log -1 --format='%h %an <%ae> %s'` mostra `OPENCODE-WORKSPACE` e o corpo tem `Ordem: IF-20261225-002`; `git status --short` limpo; `git ls-tree --name-only HEAD` mostra `2.1 - Industries Flow`, `2.2 - Gerentes`, `2.3 - Fiscal`, `2-Gestor`, `README.md`; contagem de arquivos por pasta = árvore do HEAD de origem no momento do snapshot (`2.1` ≥ 188, `2.3` ≥ 85, `2-Gestor` ≥ 460, `2.2` = 1 com `LEIA-ME.md`); README com origem→commit→contagem, data UTC, regra de privacidade e receita de atualização.
2. **B1 (scanner):** `test_varrer_segredos.py` sai OK; `--tree` no AutoTech e no Plus-Plus-3D e `--git-history` no Plus-Plus-3D saem `FINDINGS=0` (exit 0); nenhum valor de segredo aparece em stdout/stderr.
3. **B2 (commits 2-Gestor):** `git log -1` do commit novo mostra `OPENCODE-WORKSPACE` + trailer, `git diff --name-only <base>..HEAD` só `scripts/varrer_segredos.py` e `scripts/testes/test_varrer_segredos.py`.
4. **C1 (escopo):** `2.1`, `2.3` (só os `estado/modelos-*` já modificados) e `Plus-Plus-3D` sem alteração nova; nenhum push feito pelo OpenCode.
5. **Retorno:** texto final curto com `RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, quem executou o quê e o trailer; nenhum segredo.

## Contrato de retorno

Responder curto, em português: `RESULTADO`, `status`, `arquivos_alterados` (por repo, com hash do commit), `comandos_executados`, `evidencia` (saiu OK/FAIL, `Ran N tests`, `FINDINGS=N`, trechos sem segredo), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, o que foi delegado e qualquer bloqueio (parar e relatar em vez de improvisar). Não emitir pergunta ao gestor se puder decidir dentro deste escopo; se algo for de escopo/custo/irreversível, escrever uma linha começando por `Decidir ...` citando `GESTOR-IF`.

Ordem: IF-20261225-002
