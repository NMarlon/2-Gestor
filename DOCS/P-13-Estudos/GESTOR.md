# P-13 · 4-Estudos — caderno do gestor

**Estado:** 2026-12-11 · projeto aberto hoje; estrutura mínima registrada e em brief, aguardando aprovação do DEV para despachar ao OpenCode. Nada ainda commitado no repo do projeto além do `Initial commit` e dos arquivos soltos do Marlon.

## Objetivo do DEV (palavras dele, 11/12)

> "Eu quero criar uma pasta com projetos meus, estudos meus, onde vão ter — eu vou
> conversando com a IA, e vamos criando coisas para essas pesquisas. Será alguns debates
> e eles vão estar salvos."

- Repo: `C:\MarlonScripts\4-Estudos` · GitHub `NMarlon/4-Estudos` · branch `main`.
- Duas pastas, e só elas por enquanto: `docs/` (uso específico da IA) e
  `Planejamento/` (o que ele escreveu à mão e coisas dele).
- Temas: inteligência, neurologia, espiritualidade, sociologia, matemática, "a realidade
  entre outras coisas assim".

## Decisões

| # | Decisão | Resposta |
|---|---|---|
| 1 | Número do projeto | **P-13** (provisório até o Gerente confirmar no registro) |
| 2 | Papel do gestor | esta sessão, nomeada pelo DEV em 11/12; sem perfil Hermes dedicado por enquanto |
| 3 | Escritor do repo | OpenCode, um por vez; brief `briefs/2026-12-11-p13-estrutura-inicial.md` |
| 4 | Nome da pasta do DEV | **`Planejamento/`** — como ele já criou no disco; não renomear, não converter para minúsculas |
| 5 | Convenção de registro | um arquivo por registro em `docs/`, `AAAA-MM-DD-<slug>.md`, cabeçalho `Data / Tipo / Temas`; índice em `docs/00-INDICE.md` |
| 6 | `AGENTS.md` no repo | sim — é o que faz a IA que abrir o repo trabalhar certo sem depender desta conversa |
| 7 | Push | **não** nesta tarefa; repo de projeto não recebe push sem pedido explícito do DEV |

## Contexto já verificado (não re-investigue)

- `git log`: commit único `1046196` "Initial commit" (`README.md`, `.gitattributes`),
  autor Marlon, 11/12 12:27.
- `IDEA.md` — untracked, escrito pelo Marlon (11/12 13:49). É a visão do projeto.
- `Planejamento/Principal.md` — untracked, criado pelo Marlon por volta de 13:55;
  começou a lista "Alguns passos" (item 1: "ligar uma coisa na outra, só um universo…";
  item 2 em branco). **Documento em escrita** — não editar.
- Não existe `docs/`, `AGENTS.md` nem `.gitignore` no repo.
- `origin` = `https://github.com/NMarlon/4-Estudos.git`; `main` em sincronia com
  `origin/main` (medido com `git branch -vv`).
- OpenCode CLI: `2.4.2-x64` em `%APPDATA%\ai.opencode.desktop\cli`.
- Sem colisão: nenhum registro de "4-Estudos" em `DOCS/`, `briefs/`, `02-PROJETOS.md`
  ou `04-TAREFAS.md` (grep em 11/12).

## Plano desta fase (T-P13-001)

Estrutura mínima; nada além dela:

1. `README.md` — mapa das duas pastas e por onde começar.
2. `AGENTS.md` — regras para a IA: `docs/` é escrita dela; `Planejamento/` é do Marlon;
   nome `AAAA-MM-DD-slug.md`; cabeçalho `Data/Tipo/Temas`; índice atualizado; relações
   entre registros citadas; honestidade de fonte; português.
3. `docs/00-INDICE.md` — índice vazio, pronto para crescer.
4. Commit único `OPENCODE-P13` levando também, **sem editá-los**, `IDEA.md` e
   `Planejamento/Principal.md`.
5. Sem push.

Fora desta fase: subpastas por tema, templates, scripts, qualquer estudo de conteúdo.

## Perguntas abertas e riscos

- **Formato do registro é hipótese.** Revisar o `AGENTS.md` depois dos 2–3 primeiros
  registros reais, não antes.
- **`Planejamento/Principal.md` muda sob nós**: o DEV está escrevendo nele. O commit
  pega o retrato do momento; edição dele posterior não é erro do executor e não se
  reverte.
- **Pasta com maiúscula** (`Planejamento/`) foge do padrão minúsculo de `docs/`. Fica
  como o DEV criou; se ele preferir minúsculo, ele decide.
- Sem perfil Hermes dedicado ao P-13; se o projeto crescer, decidir com o Gerente.
