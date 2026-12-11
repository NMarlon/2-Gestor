# BRIEF · P-13 · T-P13-001 · Estrutura inicial do repositório 4-Estudos

**Data:** 2026-12-11
**Dir:** `C:\MarlonScripts\4-Estudos`
**Projeto:** P-13 · 4-Estudos (caderno de estudos do Marlon)
**Aprovação do DEV:** 2026-12-11 14:00 — aprovado ("Lógico! … eu aprovo a criação dessas coisas").
Este brief vence qualquer convenção do repositório em caso de conflito.

## PAPEL

Você é o executor (OpenCode) do P-13. Este brief é o contrato: faça o que está aqui e
nada além. Se algo não casar com o repositório, **pare e reporte** — não adapte.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- Repo git já inicializado, branch `main`, remote `origin` =
  `https://github.com/NMarlon/4-Estudos.git`, em sincronia com `origin/main`.
- Commit único `1046196` "Initial commit" com `README.md` e `.gitattributes`.
- `IDEA.md` e `Planejamento/Principal.md` existem, **são do Marlon**, estão untracked e
  devem entrar no commit **sem nenhuma edição**.
- Não existe `docs/`, `AGENTS.md` nem `.gitignore`.
- `.gitattributes` está correto (`* text=auto`); não tocar.

## ESCOPO (único)

Criar a estrutura mínima do repositório: `README.md` novo, `AGENTS.md` novo,
`docs/00-INDICE.md` novo, e um único commit incluindo os dois arquivos do Marlon.
Sem push. Nada de subpastas por tema, templates, scripts ou conteúdo de estudo.

## ARQUIVOS — CONTEÚDO LITERAL

Grave exatamente os blocos abaixo (UTF-8, quebra de linha LF). Não reescreva, não
"melhore" o texto, não acrescente seções.

### 1. `README.md` (substituir o conteúdo inteiro)

```markdown
# 4-Estudos

Estudos pessoais e investigações do Marlon Viana, usando IA.

Estudos, reflexão, ponderação, busca pela verdade de todas as coisas — documentados
para não se perder cada princípio aprendido. A visão do projeto está em
[`IDEA.md`](IDEA.md).

## Estrutura

| Pasta | O que é | Quem escreve |
|---|---|---|
| `docs/` | Registros de estudo, debates e sínteses; o mapa é [`docs/00-INDICE.md`](docs/00-INDICE.md) | A IA, a pedido do Marlon |
| `Planejamento/` | Anotações do Marlon: planos, rascunhos, material dele | O Marlon |

Antes de escrever aqui, uma IA lê [`AGENTS.md`](AGENTS.md).
```

### 2. `AGENTS.md` (novo)

````markdown
# AGENTS.md — como trabalhar neste repositório

Este é o caderno de estudos do Marlon. A IA escreve aqui a pedido dele. Leia
`IDEA.md` antes de qualquer coisa.

## O que é de quem

- `docs/` — área de escrita da IA: registros de estudo, debates, sínteses.
- `Planejamento/` — material do Marlon: planos, anotações, rascunhos. **Não crie,
  edite, renomeie nem apague nada aqui sem pedido explícito dele.** Mudanças em
  curso nessa pasta são dele; não "conserte".

## Como registrar em `docs/`

- Um arquivo por registro: `docs/AAAA-MM-DD-<slug>.md` (slug curto, minúsculo, com hífens).
- Todo registro começa assim:

  ```
  # <título>

  Data: AAAA-MM-DD
  Tipo: estudo | debate | nota | fonte
  Temas: <lista separada por vírgula>
  ```

- Temas em uso: inteligência, neurologia, espiritualidade, sociologia, matemática,
  realidade. Outros podem existir — use o nome que o Marlon usar.
- Debate: registre o ponto em discussão, os argumentos de cada lado e o que ficou
  concluído ou em aberto.
- Relação entre registros: quando um estudo tocar outro, cite o arquivo do outro no
  texto. O acervo é um mapa, não uma pilha.
- Ao criar, renomear ou concluir um registro, atualize `docs/00-INDICE.md`.

## Honestidade

- Não invente fonte, autor, citação ou número. Sem fonte verificável, escreva
  "sem fonte" e trate o trecho como hipótese.
- Separe evidência (com fonte e data) de interpretação.
- Português do Brasil.
````

### 3. `docs/00-INDICE.md` (novo)

```markdown
# 00 — Índice dos registros

> Mapa de tudo o que está em `docs/`. Atualize ao criar, renomear ou concluir um
> registro. Leia esta página primeiro; abra só o registro que interessar.

| Data | Título | Tipo | Temas | Arquivo |
|---|---|---|---|---|
| — | *(nenhum registro ainda)* | — | — | — |
```

### 4. `IDEA.md` e `Planejamento/Principal.md`

Existem, são do Marlon. **Não edite.** Apenas inclua os dois no commit.

## PROIBIDO

- Editar `IDEA.md` ou `Planejamento/Principal.md` (conteúdo do DEV).
- Renomear `Planejamento/` para minúsculas ou mudar a estrutura que o DEV já criou.
- Criar qualquer arquivo além dos 3 acima (`docs/00-INDICE.md`, `AGENTS.md`, e o
  `README.md` reescrito).
- Tocar em `.gitattributes`.
- `git push`, `--amend`, `rebase`, `git add -A`, `git add .`.
- Criar `.gitignore`, `logs/` ou `docs/README.md`.

## COMMIT

Um único commit, assinado pelo executor (nunca com a identidade do Marlon):

```sh
git add README.md AGENTS.md docs/00-INDICE.md IDEA.md "Planejamento/Principal.md"
git -c user.name="OPENCODE-P13" -c user.email="p13@2gestor.local" \
  commit -m "P-13: estrutura inicial (docs/, Planejamento/, AGENTS.md, indice)"
```

## ACEITE (verificável, cole a saída real de cada um)

1. `git log -1 --format="%an <%ae> | %s"` → começa com
   `OPENCODE-P13 <p13@2gestor.local> | P-13: estrutura inicial`.
2. `git ls-files` → exatamente 6 arquivos: `.gitattributes`, `AGENTS.md`, `IDEA.md`,
   `README.md`, `Planejamento/Principal.md`, `docs/00-INDICE.md`.
3. `git status --short` → nada pendente em `docs/`, `AGENTS.md`, `README.md` ou
   `IDEA.md`. Se `Planejamento/` aparecer modificado, é o DEV escrevendo: **não
   reverta**, apenas registre no relatório.
4. `grep -c "00-INDICE" README.md` ≥ 1 e `grep -c "Planejamento" README.md` ≥ 1.
5. `grep -c "Não crie," AGENTS.md` ≥ 1 (a regra da pasta do DEV está no arquivo).
6. `git remote -v` inalterado e `git rev-list --count origin/main..HEAD` = 1 (sem push).

## RETORNO (contrato de 8 campos)

```
RESULTADO:
status: OK | PARCIAL | FALHOU
arquivos_alterados:
comandos_executados:
evidencia: (saída real dos 6 itens de aceite)
nao_testado:
riscos:
proximo_passo:
```
