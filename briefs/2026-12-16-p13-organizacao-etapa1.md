# BRIEF · P-13 · T-P13-011 · Organização do acervo — etapa 1: histórico datado em `docs/historico/`

**Data:** 2026-12-16
**Dir:** `C:\MarlonScripts\4-Estudos`
**Projeto:** P-13 · 4-Estudos
**Aprovação do DEV:** 2026-12-16 — "Autorizado!" ao plano de organização (Opção C: livro de
verbetes + capítulos + MAPA.md + histórico intacto em `docs/historico/`).
Este brief vence qualquer convenção do repositório em caso de conflito.

## PAPEL

Você é o executor (OpenCode) do P-13. Este brief é o contrato: faça o que está aqui e nada
além. Se algo não casar, **pare e reporte** — não adapte.

## ESCOPO (único) — etapa 1 de 3

1. Mover os **10 registros datados** de `docs/` para `docs/historico/` com `git mv`
   (sem mudar nome nem conteúdo):
   - `2026-12-11-consciencia-relacional.md`
   - `2026-12-12-consciencia-rodada-2.md`
   - `2026-12-15-consciencia-rodada-3.md`
   - `2026-12-15-consciencia-rodada-4.md`
   - `2026-12-15-consciencia-rodada-5.md`
   - `2026-12-15-consciencia-rodada-6.md`
   - `2026-12-15-valoracao-por-que-algo-importa.md`
   - `2026-12-15-mapa-matematico-consciencia.md`
   - `2026-12-16-consciencia-rodada-7.md`
   - `2026-12-16-mapa-matematico-consciencia-v2.md`
2. Em `docs/01-TAREFAS.md`, trocar todas as ocorrências de `docs/2026-` por
   `docs/historico/2026-` (só o caminho; o resto do texto fica igual).
3. Em `docs/00-INDICE.md`, na tabela "Registros", prefixar cada caminho da coluna
   "Arquivo" com `historico/` (ex.: `historico/2026-12-11-consciencia-relacional.md`).
4. **Nada mais.** Nenhum registro datado é editado; nenhum outro arquivo muda.
5. Um commit `OPENCODE-P13`. Sem push.

## PROIBIDO

- Editar o conteúdo de qualquer registro datado; editar `Planejamento/`, `docs/GESTOR/`,
  `AGENTS.md`, `docs/00-REGRAS.md`, `README.md`, `docs/02-APRENDIZADOS.md`.
- Criar pasta `livro/` ou `MAPA.md` (etapas 2 e 3, briefs seguintes).
- `git push`, `--amend`, `rebase`, `git add -A`, `git add .`.

## COMMIT

```sh
git add -A -- docs/historico docs/01-TAREFAS.md docs/00-INDICE.md
git -c user.name="OPENCODE-P13" -c user.email="p13@2gestor.local" \
  commit -m "P-13: organizacao etapa 1 — historico datado em docs/historico"
```

(Se `git add -A -- docs/historico` incluir algo além dos 10 arquivos esperados, pare e
reporte.)

## ACEITE (verificável, cole a saída real de cada um)

1. `git log -1 --format="%an <%ae> | %s"` → `OPENCODE-P13 <p13@2gestor.local> | P-13: organizacao etapa 1 ...`
2. `ls docs/historico | wc -l` → **10**; `ls docs/2026-*.md 2>/dev/null | wc -l` → **0**.
3. `git ls-files | wc -l` → **21** (mesmo número de antes; só mudou o caminho).
4. `git status --short` → vazio. Se `Planejamento/` aparecer modificado, é o DEV: não reverta, registre.
5. `git grep -c "docs/historico/2026-" -- docs/01-TAREFAS.md` → ≥ 1;
   `git grep -c "docs/2026-" -- docs/01-TAREFAS.md` → 0 (se o grep sair 1 por não achar, reporte "0").
6. `git grep -c "historico/2026-" -- docs/00-INDICE.md` → ≥ 10.
7. `git show --stat -M --format="" HEAD | head -16` → os 10 arquivos aparecem com `=>` e
   `100%` (renomeação pura); nenhum outro arquivo no commit além dos 3 caminhos esperados
   (10 renames + `docs/00-INDICE.md` + `docs/01-TAREFAS.md`).
8. `git rev-list --count origin/main..HEAD` → 23. Sem push; `git remote -v` inalterado.

## RETORNO (contrato de 8 campos)

```
RESULTADO:
status: OK | PARCIAL | FALHOU
arquivos_alterados:
comandos_executados:
evidencia: (saída real dos 8 itens de aceite)
nao_testado:
riscos:
proximo_passo:
```
