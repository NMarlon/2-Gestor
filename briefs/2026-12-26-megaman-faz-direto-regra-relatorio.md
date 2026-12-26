# IF-20261226-007 — Regra do NMarlon: pedido direto do DEV ao MegaMan é feito pelo MegaMan (relato)

## RESULTADO
CONCLUIDO. Regra registrada em 5 arquivos do 2-Gestor, com as palavras literais do NMarlon (10:42) e ponteiros; nenhum código mudado.
- `Definições Oficiais Manuais/Dos GERENTES.md` §1: emenda operacional 2026-12-26 (ordem IF-20261226-007) — pedido direto do DEV ao MegaMan é feito pelo próprio MegaMan; só vai ao Hermes quando o pedido vem pelo Industries Flow; canal do fluxo não muda; literal citado.
- `DOCS/01-PROTOCOLO.md`: linha do MegaMan na tabela + emenda no §1 + frase no §2; ponteiro para o 14.
- `DOCS/14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md` (novo canônico): origem, literal, 4 regras (MegaMan faz; só vai ao Hermes pelo Industries Flow; limpeza é do MegaMan; registro).
- `DOCS/00-INDICE.md`: linha nova na Rota rápida; `AGENTS.md`: bloco da regra antes de "Sessão".

## status
CONCLUIDO — aceite integral; nenhum código alterado; push pendente (falha_push).

## arquivos_alterados
- 2-Gestor: commit `e50fcaa` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261226-007`): `Definições Oficiais Manuais/Dos GERENTES.md` (+2), `DOCS/01-PROTOCOLO.md` (+6/−1), `DOCS/14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md` (novo, 34 linhas), `DOCS/00-INDICE.md` (+1), `AGENTS.md` (+6) — 5 arquivos, +48/−1.
- Brief: `2-Gestor/briefs/2026-12-26-megaman-faz-direto-regra.md` (commit `06cefcd`, GESTOR-IF; evento brief seq 641) + este relato.

## comandos_executados
- `python scripts/despachante.py brief --order IF-20261226-007 --arquivo ... --ator gestor` (seq 641); `commit-agent.sh GESTOR-IF` (brief).
- `oc-brief.ps1 -Dir "C:/MarlonScripts/2-Gestor" -Brief .../2026-12-26-megaman-faz-direto-regra.md -LogPath .../oc-megaman-faz-direto.log` → exit 0, 1 tentativa, `opencode/deepseek-v4.1-flash-free`.
- Verificação: `git show --stat HEAD`, `grep -c` do literal, `grep` dos ponteiros, `git status --short`.

## evidencia
- `git show --stat e50fcaa`: 5 `.md`, +48/−1; autor OPENCODE-WORKSPACE + trailer; nenhum `.py`.
- `grep -c "no no no no no no cancela isso"` → 1 em `Dos GERENTES.md`, 1 em `DOCS/01-PROTOCOLO.md`, 1 em `DOCS/14-....md`.
- Ponteiro `14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26` presente em `DOCS/00-INDICE.md`, `AGENTS.md`, `DOCS/01-PROTOCOLO.md` e `Dos GERENTES.md`.
- `git status --short` só com os untracked antigos (`briefs/2026-12-25-fase1-complemento.md`, `cache/...`).
- `logs/oc-megaman-faz-direto.log`: `modelo_usado=opencode/deepseek-v4.1-flash-free`, `tentativas=1`, `exit=0`; sem linha Decidir/Validar.

## nao_testado
- Nada de código: não há teste a rodar. A "limpeza das outras tarefas" citada pelo DEV é do MegaMan (fora desta ordem) — não executada.

## riscos
- Locais que ainda dizem só "Quem cuida dos Gestores são as sessões do Hermes" (ex.: `07-GESTORES.md`, `2.1/RESUMO-1-PAGINA.md`) não foram tocados (fora do escopo do brief); a regra vale pelo canônico 14 e pelos §1 alterados.
- Push pendente (2-Gestor ~51 commits à frente; 2.1 e 2.3 também) — falha_push.

## proximo_passo
- MegaMan ler e aplicar a regra; a limpeza das tarefas contrárias é dele. Push pendente do NMarlon.

## Perguntas do OpenCode
nenhuma

## Delegacao
- OpenCode (oc-brief, exit 0): edição dos 5 arquivos + commit e50fcaa.
- Gestor: brief (06cefcd, seq 641), disparo do oc-brief, verificação (git/grep), relato/fechamento.

## Onde está registrado
`2-Gestor/Definições Oficiais Manuais/Dos GERENTES.md` §1; `2-Gestor/DOCS/01-PROTOCOLO.md`; `2-Gestor/DOCS/14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md`; `2-Gestor/DOCS/00-INDICE.md`; `2-Gestor/AGENTS.md`; commit e50fcaa; `2-Gestor/briefs/2026-12-26-megaman-faz-direto-regra.md`; log `2-Gestor/logs/oc-megaman-faz-direto.log`.

Ordem: IF-20261226-007
