# BRIEF · P-13 · correção F2 (IF-20261221-004) · Lição #17 em `docs/02-APRENDIZADOS.md`

**Data:** 2026-12-21
**Dir:** `C:\MarlonScripts\4-Estudos`
**Projeto:** P-13 · 4-Estudos
**Ordem:** `IF-20261221-004` — fila aprovada, origem DEV via MegaMan. Trailer do commit:
`Ordem: IF-20261221-004`. Não inventar outro order_id.
Este brief vence qualquer convenção do repositório em caso de conflito.

## PAPEL

Você é o executor (OpenCode) do P-13. Este brief é o contrato: faça o que está aqui e nada
além. Se algo não casar, **pare e reporte** — não adapte.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- Repo `C:\MarlonScripts\4-Estudos`, branch `main`. HEAD = `83a4cc2` (commit do gestor no
  caderno), `origin/main` = `83a4cc2` (em dia). `git status --short` → apenas `?? logs/`
  (diretório de log do runtime do OpenCode, pré-existente; **não** commite, **não** apague).
- `docs/02-APRENDIZADOS.md` existe, tem 23 linhas; a tabela termina na lição `| 16 |`
  (2026-12-21). A linha nova entra **imediatamente depois da linha da lição #16**, no fim
  da tabela. O arquivo está em UTF-8 e usa o separador de coluna ` | ` com `|` no início e
  no fim da linha.
- O caderno `docs/GESTOR/GESTOR.md` NÃO é escopo deste brief (o gestor já cuidou dele).
- Nenhum outro arquivo do repo muda.

## ESCOPO (único)

1. Editar **somente** `docs/02-APRENDIZADOS.md`: acrescentar **uma** linha ao final da
   tabela (depois da linha da lição #16), com o texto literal do bloco 1 abaixo.
2. Um único commit `OPENCODE-P13` com o trailer `Ordem: IF-20261221-004`.
3. Push para `origin/main`.
4. Retornar sha e evidência (ver ACEITE e RETORNO).

## BLOCO 1 — CONTEÚDO LITERAL (uma única linha, sem quebra de linha)

Grave exatamente esta linha (UTF-8, LF), sem alterar acentos, aspas ou espaços:

```text
| 17 | 2026-12-21 | Ordem direta do DEV via MegaMan ao P-13 (T-P13-012) foi executada e commitada no 2-Gestor com trailer "Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)" sem order_id do despachante; os 3 commits (9a84889, 92e0bbc, 75bbb53) caíram no intervalo da ordem IF-20261221-002 no repo compartilhado e o fiscal apontou 3 F2 graves, pausando a fila IF (veredito seq 12). | Em repo compartilhado, trailer "sem order_id" não exime no fiscal e o intervalo de despacho de outra ordem captura commits alheios; a intenção/ordem direta não substitui o registro no despachante. | Antes de commitar no 2-Gestor fora da fila, exigir ordem registrada e despachada no despachante com order_id (ou exceção prévia registrada pelo Gerente); ordem direta do DEV via MegaMan só inicia depois desse registro; nunca usar trailer "sem order_id" em repo compartilhado. |
```

## PROIBIDO

- Editar qualquer outro arquivo (inclusive `docs/GESTOR/GESTOR.md`, `Planejamento/`,
  `docs/01-TAREFAS.md`, `docs/00-INDICE.md`, `docs/MAPA.md`, `docs/00-REGRAS.md`,
  `AGENTS.md`, `README.md`).
- Criar arquivo novo, renomear, apagar, reformatar linha da tabela existente.
- Commitar `logs/`; `git add -A`, `git add .`, `commit -a`; `--amend`, `rebase`,
  `push --force`.
- `Planejamento/` é do DEV: não tocar.

## COMMIT E PUSH

```sh
git add docs/02-APRENDIZADOS.md
git -c user.name="OPENCODE-P13" -c user.email="p13@2gestor.local" \
  commit -m "P-13: lição 17 — trailer sem order_id em repo compartilhado vira F2 (IF-20261221-004)" \
  -m "Ordem: IF-20261221-004"
git push origin main
```

Se o push falhar por credencial, tente `git -c credential.helper=wincred push origin main`
e, se ainda falhar, **pare e reporte** o erro — não use `--force`.

## ACEITE (verificável, cole a saída real de cada item)

1. `git log -1 --format="%an <%ae> | %s"` → `OPENCODE-P13 <p13@2gestor.local> | P-13: lição 17 ...`
   e `git log -1 --format=%B | grep -c "^Ordem: IF-20261221-004$"` → **1**.
2. `git show --name-only --format= HEAD` → **somente** `docs/02-APRENDIZADOS.md` (1 linha).
3. `git show --stat --format= HEAD -- docs/02-APRENDIZADOS.md` → 1 file changed, 1 insertion(+)
   e 0 deletions (a linha #16 intacta).
4. `git grep -c "^| 17 |" -- docs/02-APRENDIZADOS.md` → **1**;
   `git grep -c "^| 16 |" -- docs/02-APRENDIZADOS.md` → **1**;
   `git grep -c "nunca usar trailer \"sem order_id\" em repo compartilhado\." -- docs/02-APRENDIZADOS.md` → **1**;
   a linha 24 do arquivo (após a edição) é **idêntica** ao bloco literal (compare byte a byte,
   `wc -l docs/02-APRENDIZADOS.md` → 24).
5. `git status --short` → apenas `?? logs/` (pré-existente).
6. Push: `git rev-list --count origin/main..HEAD` → **0**; `git log -1 --oneline origin/main`
   → o mesmo sha do commit novo.
7. `git show --name-only --format= HEAD | grep -c "^Planejamento/"` → **0**.

## RETORNO (contrato de 8 campos)

```
RESULTADO:
status: OK | PARCIAL | FALHOU
arquivos_alterados:
comandos_executados:
evidencia: (saída real dos 7 itens de aceite, incluindo o sha do commit e o do origin/main)
nao_testado:
riscos:
proximo_passo:
```
