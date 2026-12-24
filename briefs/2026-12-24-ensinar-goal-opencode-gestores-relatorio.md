# IF-20261224-012 — Ensinar o /goal do OpenCode aos gestores (relato)

## RESULTADO

CONCLUÍDO — documento canônico `2-Gestor/DOCS/09-GOAL-OPENCODE.md` (74 linhas) criado e dois ponteiros mínimos: linha na rota rápida de `2-Gestor/DOCS/00-INDICE.md` e seção curta em `2.1 - Industries Flow/RESUMO-1-PAGINA.md` (sem duplicar a regra). O documento autoriza o uso do `/goal` pelo gestor só depois do plano escrito aprovado, exige meta em inglês, condições de aceitação explícitas extraídas do plano aprovado, teto de tempo/tokens e condição de parada; declara que o `/goal` não substitui o plano escrito (decisão NMarlon 2026-12-24 09:34) nem a auditoria do Fiscal; traz exemplo bem-formado e exemplo malformado (`/goal Fix the deploy bug`) que deve ser recusado/reformulado; e mantém a fronteira de `SOUL.md`/`AGENTS.md` só via OpenCode delegado. Commits `b79887a` (2-Gestor) e `2c0fa7c` (2.1), autor `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261224-012`; push do 2-Gestor `59291bc..b79887a`; 2.1 sem remoto (commit local).

## status

CONCLUIDO — escopo único entregue e verificado na fonte; nada fora do escopo tocado.

## arquivos_alterados

- `2-Gestor/DOCS/09-GOAL-OPENCODE.md` (novo, 74 linhas, 3.624 B) — commit `b79887a`.
- `2-Gestor/DOCS/00-INDICE.md` (+1 linha na rota rápida) — commit `b79887a`.
- `2.1 - Industries Flow/RESUMO-1-PAGINA.md` (+5 linhas de ponteiro) — commit `2c0fa7c`.
- `2-Gestor/briefs/2026-12-24-ensinar-goal-opencode-gestores.md` — brief (commit `20d21da`, GESTOR-IF).
- `2-Gestor/briefs/2026-12-24-ensinar-goal-opencode-gestores-relatorio.md` — este relato (commit GESTOR-IF próprio).
- `2.3 - Fiscal`: log/relatórios desta ordem (commit próprio, após o fechamento).

## comandos_executados

- `python scripts/despachante.py registrar-ordem --projeto IF --origem "DEV via MegaMan" --decisao "NMarlon 2026-12-24 11:36 ..." --descricao "ensinar-goal-opencode-gestores: ..."` → order_id `IF-20261224-012` (seq 377).
- `python scripts/despachante.py despachar --order IF-20261224-012 --repo "C:/MarlonScripts/2-Gestor" --repo "C:/MarlonScripts/2.1 - Industries Flow" --repo "C:/MarlonScripts/2.3 - Fiscal" --gestor GESTOR-IF --ator megaman` → seq 378.
- `python scripts/despachante.py brief --order IF-20261224-012 --arquivo ".../briefs/2026-12-24-ensinar-goal-opencode-gestores.md" --ator gestor` → seq 379, sha256 registrado.
- `bash scripts/commit-agent.sh GESTOR-IF -m "brief: IF-20261224-012 ..." -m "Ordem: IF-20261224-012" -- briefs/2026-12-24-ensinar-goal-opencode-gestores.md` → `20d21da`; push `a69b86b..20d21da`.
- `powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts/oc-brief.ps1 -Dir "C:/MarlonScripts/2-Gestor" -Brief ".../briefs/2026-12-24-ensinar-goal-opencode-gestores.md" -LogPath ".../logs/oc-20261224-if-20261224-012-goal-opencode.log" -Detach -TimeoutSec 900` → pid 35904; log `exit=0`, `tentativas=2`, `modelo_usado=opencode-go/deepseek-v4.1-flash`.
- OpenCode: criou `DOCS/09-GOAL-OPENCODE.md`, editou `DOCS/00-INDICE.md` e `RESUMO-1-PAGINA.md`; commits `b79887a` e `2c0fa7c` com trailer `Ordem: IF-20261224-012`.
- Gestor/MegaMan: `git show`/`git log`/`git status`/`grep` nos dois repos; push do 2-Gestor `59291bc..b79887a`.

## evidencia

- `2-Gestor/DOCS/09-GOAL-OPENCODE.md` (3.624 B, 74 linhas): seções Autorização, Sintaxe real verificada (OpenCode v2.4.2: `/goal <objective> | pause | resume | clear`, texto único limitado a 4.000 caracteres, padrão de 50 rodadas, sem flag nativa de tempo/tokens), Regras de um `/goal` bem-formado (meta em inglês; condições de aceitação explícitas do plano aprovado; teto explícito de tempo e/ou tokens; condição de parada), Limites de autoridade (não substitui plano escrito aprovado nem auditoria do Fiscal; não amplia escopo), Exemplo bem-formado (bloco literal em inglês com acceptance criteria, cap 30 min/120k tokens e stop condition), Exemplo malformado (`/goal Fix the deploy bug`, recusar/reformular por faltar aceite/teto/parada e meta em inglês), Onde mora e Nota de fronteira SOUL/AGENTS.
- `git log -3` do 2-Gestor: `b79887a OPENCODE-WORKSPACE docs: ensinar /goal ...` (trailer `Ordem: IF-20261224-012`), `59291bc GESTOR-IF adendo ... 009`, `20d21da GESTOR-IF brief IF-20261224-012`; `git status --short DOCS` vazio.
- `git log` do 2.1: `2c0fa7c OPENCODE-WORKSPACE docs: ponteiro para o canonico do /goal ...` (trailer `Ordem: IF-20261224-012`); `git status --short` vazio; repo sem remoto.
- Log do executor `2-Gestor/logs/oc-20261224-if-20261224-012-goal-opencode.log`: `[oc-brief] modelo_usado=opencode-go/deepseek-v4.1-flash exit=0` e `[oc-brief] resumo ... exit=0`; `.exit` presente.
- Ponteiros: `00-INDICE.md` linha 22 (`"Posso usar o /goal do OpenCode e como se escreve?"` → `09-GOAL-OPENCODE.md`); `RESUMO-1-PAGINA.md` seção `## /goal do OpenCode (IF-20261224-012)` apontando para o canônico.

## nao_testado

- Não disparei um `/goal` real no TUI do OpenCode nesta ordem: a sintaxe foi conferida por `--version` e strings do binário v2.4.2, não por execução interativa; o comportamento de pausa/retomada não foi exercitado.
- Não testei em outra versão do OpenCode; os limites (4.000 caracteres, 50 rodadas) são os do binário instalado em 2026-12-24.

## riscos

- O modelo free `opencode/deepseek-v4.1-flash-free` respondeu "Free usage limit reached" na 1ª tentativa e o `oc-brief` caiu para `opencode-go/deepseek-v4.1-flash` (tentativas=2, exit 0) — consumo pago mínimo registrado.
- O documento afirma a sintaxe com base nas strings do binário; se o OpenCode mudar o `/goal`, a seção "Sintaxe real verificada" precisa ser reconferida (data e versão estão declaradas no texto).

## proximo_passo

- MegaMan/Fiscal: auditar esta ordem (seqs 377–379, commits `b79887a`/`2c0fa7c`) e fechar; o veredito vai no adendo `briefs/2026-12-24-ensinar-goal-opencode-gestores-veredito-fiscal.md`.

## Delegacao

- **OpenCode (delegado):** redigiu o documento canônico e os dois ponteiros e fez os commits `b79887a` (2-Gestor) e `2c0fa7c` (2.1), ambos `OPENCODE-WORKSPACE` com trailer — provado pelo log `exit=0` e pelo `git log`.
- **Gestor/MegaMan (não delegado):** registro/despacho/brief no despachante, verificação na fonte, commit do relato e fechamento — são atos de contrato e conferência do gestor, não executáveis pelo OpenCode; o brief e o relato são do papel do gestor.

## Onde está registrado

- Brief: `2-Gestor/briefs/2026-12-24-ensinar-goal-opencode-gestores.md` (evento brief seq 379).
- Documento canônico: `2-Gestor/DOCS/09-GOAL-OPENCODE.md` (commit `b79887a`).
- Ponteiros: `2-Gestor/DOCS/00-INDICE.md` (commit `b79887a`) e `2.1 - Industries Flow/RESUMO-1-PAGINA.md` (commit `2c0fa7c`).
- Log do executor: `2-Gestor/logs/oc-20261224-if-20261224-012-goal-opencode.log` (exit 0).

Ordem: IF-20261224-012
