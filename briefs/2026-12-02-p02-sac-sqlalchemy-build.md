# 2026-12-02 · P-02 · BUILD: desativar extensões C do SQLAlchemy bloqueadas pelo Smart App Control

MODO: BUILD. Plano **aprovado pelo gestor** em 02/12, com os três ajustes que você mesmo
propôs (filtro `*.pyd` sem sufixo ABI; renomear só quando existir o irmão `.py`; falhar
alto se o `Move-Item` não puder ser feito). Execute apenas o que está abaixo.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- Causa raiz: Smart App Control do Windows 11 (`VerifiedAndReputablePolicyState = 1`,
  política `VerifiedAndReputableDesktop`) bloqueou intermitentemente o `python.exe` ao
  carregar `sqlalchemy\engine\_result_cy.cp311-win_amd64.pyd` do `.venv` deste projeto
  (log CodeIntegrity 02/12/2026 11:55:40, eventos 3077/3033/3118). Não é defeito do app.
- SQLAlchemy 2.1.8 tem fallback puro-Python (`_result_cy.py` etc.) para os 8 `.pyd`.
  Teste do gestor: com os `.pyd` renomeados, `import app.main` OK e uvicorn `--reload`
  sobe até `Application startup complete`. Os `.pyd` foram restaurados antes deste despacho.

## ESCOPO (seu plano aprovado, §3 e §4)

1. Aplicar na venv atual o passo do `setup.ps1` (renomear os 8
   `.venv\Lib\site-packages\sqlalchemy\**\*.pyd` → `*.pyd.disabled`).
2. Editar `scripts/setup.ps1`: inserir o bloco proposto entre `pip install -r requirements.txt`
   e `Write-Host "Setup concluido..."` — exatamente como no seu plano (§3.1), com os três ajustes.
3. Editar `DOCS/ERRORS_LEARNINGS.md` (nova seção, conteúdo do §3.2) e `DOCS/SETUP.md`
   (nota curta do §3.2).
4. Commit com `git -c user.name="OPENCODE-P02" -c user.email="p02@2gestor.local" commit`,
   caminhos explícitos: `scripts/setup.ps1 DOCS/ERRORS_LEARNINGS.md DOCS/SETUP.md`.

## DECISÃO DO GESTOR SOBRE O R7

`?? .scan_pass2_done` fica **intocado** (opção a: aceitar o resíduo e registrar no retorno).
Não adicione ao `.gitignore`, não delete. O critério de status limpo passa a ser:
"área de trabalho sem alterações além do `?? .scan_pass2_done` pré-existente".

## PROIBIDO

- Tocar em `app/**`, `requirements.txt`, `data/`, `.env`, `.gitignore`.
- `git add -A`, `--amend`, `rebase`, push.
- Mudar política do Windows/SAC.
- Reconstruir a venv.

## CRITÉRIO DE ACEITE (comprove com a saída real)

- `(Get-ChildItem .venv\Lib\site-packages\sqlalchemy -Recurse -Filter *.pyd -File).Count` → **0**;
  `... *.pyd.disabled ...).Count` → **8**.
- Sem `PYTHONPATH` no ambiente: `.venv\Scripts\python.exe -c "import app.main; print('IMPORT OK')"` → `IMPORT OK`.
- `.venv\Scripts\python.exe -c "import sqlalchemy.engine._result_cy as m; print(m.__file__)"` → termina em `_result_cy.py`.
- Prova de idempotência do passo novo (§4.5): devolver um `.pyd.disabled` para `.pyd`, rodar
  `scripts\setup.ps1`, conferir que ele re-renomeia e que o count volta a 0/8.
- Boot real: uvicorn `--reload` na porta 8014, com `FACES_DB` apontando para cópia em `$env:TEMP`,
  até `Application startup complete`; encerrar a árvore depois.
- `git status --short` → só `?? .scan_pass2_done`; `git log -1 --format="%an <%ae> %s"` → `OPENCODE-P02`.

## CONTRATO DE RETORNO

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo`
com as saídas reais dos comandos de aceite. Se algum critério falhar, **pare e reporte** — não
invente saída, não contorne.
