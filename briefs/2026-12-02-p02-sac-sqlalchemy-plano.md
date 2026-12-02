# 2026-12-02 · P-02 · PLANO: blindar o app contra bloqueio do Smart App Control nas DLLs do SQLAlchemy

MODO: PLANO. **Não escreva nem altere nenhum arquivo.** Produza o plano para o gestor aprovar.
O gestor lê o seu plano, revisa e só então autoriza o build em um segundo despacho.

## CONTEXTO JÁ VERIFICADO PELO GESTOR (não re-investigue)

- Projeto: `C:\MarlonScripts\1-Mini-Projetos\Reconhecedor de Rostos de  Imagens`
  (Python 3.11.9, `.venv` própria, SQLAlchemy **2.1.8** instalado em 10/11).
- Sintoma que o DEV viu no CMD: uvicorn morre no import com
  `ImportError: DLL load failed while importing _result_cy: Uma política de Controle de Aplicativo bloqueou este arquivo.`
- Causa raiz medida: **Smart App Control** do Windows 11 ligado
  (`HKLM\SYSTEM\CurrentControlSet\Control\CI\Policy\VerifiedAndReputablePolicyState = 1`,
  política `VerifiedAndReputableDesktop`). O log
  `Microsoft-Windows-CodeIntegrity/Operational` registra em **02/12/2026 11:55:40**
  eventos 3077/3033/3118 bloqueando o `python.exe` ao carregar DLL de
  `.venv\Lib\site-packages` deste projeto. A mesma política já bloqueou outros
  binários da máquina (ex.: `Pathway PDF TTS.exe` em 02/12 11:59; `browse.exe` do
  OpenCode em 19/11). É política de máquina, não defeito do código.
- O bloqueio é **intermitente**: agora `import sqlalchemy` e o boot do uvicorn passam.
- SQLAlchemy 2.1.8 é suportado **sem extensões compiladas**: o pacote traz fallback
  puro-Python (`_result_cy.py`, `_row_cy.py`, `_processors_cy.py`, `_util_cy.py`,
  `_cache_key_cy.py`, `_collections_cy.py`, `_immutabledict_cy.py`) ao lado dos 8
  arquivos `*.cp311-win_amd64.pyd`.
- Teste do gestor (já feito, com restauração): renomear os 8 `.pyd` do sqlalchemy para
  `.pyd.disabled` → `import app.main` OK; `sqlalchemy.engine._result_cy` carrega de
  `_result_cy.py`; uvicorn com `--reload` sobe até `Application startup complete`.
  Os `.pyd` **foram restaurados**; o venv está como antes.
- O app usa SQLite local com volume pequeno; não há requisito de desempenho que exija
  a extensão C do SQLAlchemy.

## ESCOPO ÚNICO (o plano deve cobrir exatamente isto)

1. **Venv atual**: desativar as extensões compiladas do SQLAlchemy renomeando
   `sqlalchemy\**\*.cp311-win_amd64.pyd` → `*.pyd.disabled`.
2. **Durabilidade**: em `scripts/setup.ps1`, após `pip install -r requirements.txt`,
   adicionar passo idempotente que faz o mesmo renome se os `.pyd` existirem
   (venv recém-criada ou `pip install -U sqlalchemy` recriam os arquivos).
3. **Registro**: entrada em `DOCS/ERRORS_LEARNINGS.md` (erro, evidência, correção,
   quando repetir) e nota curta em `DOCS/SETUP.md` (por que os `.pyd` ficam
   desativados e o que fazer depois de atualizar o SQLAlchemy).
4. **Commit** no repo do projeto com assinatura própria
   `git -c user.name="OPENCODE-P02" -c user.email="p02@2gestor.local" commit`,
   caminhos explícitos (nunca `git add -A`).

## PROIBIDO

- Alterar código do app (`app/**`), `requirements.txt`, `data/`, `.env`.
- Mexer em política do Windows / Smart App Control — é decisão do DEV, fora do repo.
- Deploy, push, `git add -A`, `--amend`, `rebase`.

## CRITÉRIO DE ACEITE (verificável, o build deve comprovar)

- `Get-ChildItem .venv\Lib\site-packages\sqlalchemy -Recurse -Filter *.pyd` → **0**
  (restam só `.pyd.disabled`).
- `PYTHONPATH= .venv\Scripts\python.exe -c "import app.main; print('IMPORT OK')"` → `IMPORT OK`.
- `PYTHONPATH= .venv\Scripts\python.exe -c "import sqlalchemy.engine._result_cy as m; print(m.__file__)"`
  → termina em `_result_cy.py`.
- uvicorn `--reload` em porta 8014 sobe até `Application startup complete` (encerrar em seguida).
- `git status --short` limpo; commit com autor `OPENCODE-P02`.

## CONTRATO DE RETORNO (plano)

Devolva:
- veredito sobre a abordagem (concorda/discorda e por quê);
- riscos e o que pode sair do escopo;
- lista exata de arquivos a alterar, com o passo do `setup.ps1` proposto (PowerShell);
- o que o build **não** vai conseguir testar.

Não escreva nada em disco neste despacho.
