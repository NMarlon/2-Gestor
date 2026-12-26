# 01 — Protocolo de operação

## 1. Papéis

Canal normal: `DEV ↔ MegaMan → Gestor do projeto → OpenCode`; o fiscal é script
determinístico, fora da hierarquia (`Dos GERENTES.md`, seção 1, com as emendas
operacionais de 2026-12-22 e 2026-12-23: o Gerente está aposentado e a exceção escala ao
MegaMan).

| Papel | Quem | Faz |
|---|---|---|
| Gerente | **aposentado (2026-12-23)** | Cargo aposentado por decisão do DEV; histórico em `08-GERENTE/REGRAS.md`. Exceção (gestor travado, quebra de regra, conflito entre projetos) escala ao MegaMan |
| MegaMan | canal | Despacha as ordens aprovadas direto ao gestor do projeto; recebe a escalação de exceção; certifica; faz ele mesmo o pedido direto do DEV (só vai ao Hermes pelo Industries Flow) |
| Gestor | Hermes (um por projeto) | Recebe a ordem do MegaMan, registra o `order_id` no Fiscal por script, decide, briefa, verifica, commita, reporta |
| Executor | OpenCode (CLI, via `oc-brief.ps1`) | Escreve código, roda comandos, entrega diff |
| Fiscal | script determinístico | Mede conformidade e aponta; não absolve nem corrige Gestor; pausa a fila do projeto em violação grave; fora da hierarquia |
| Aprovador | DEV (Marlon) | Autoriza escopo, aprova mudanças visíveis, responde dúvidas; ordens chegam via MegaMan |

O gestor **não digita código de projeto**. Ele lê, inspeciona, roda verificação e
escreve brief. Exceção: documentação de gestão deste workspace. Nenhum cargo da
hierarquia escreve código de projeto, ferramenta, medição ou script: tudo vira brief
ao OpenCode (`Dos GERENTES.md`, seções 2 e 3).

**Emenda operacional 2026-12-26 (ordem `IF-20261226-007`):** pedido direto do DEV ao MegaMan é feito pelo próprio MegaMan; só vai ao Hermes quando o pedido vem pelo Industries Flow. Palavras do DEV (2026-12-26 10:42): "no no no no no no cancela isso. eu só quero que você vá lá olha diretamente eu só quando eu pedi pra você mandar o Hermes fazer alguma coisa agora, coloque isso como regra. olhe limpar as outras tarefas que eu falei contra isso. Quando eu mandar você fazer alguma coisa eu quero que você mesmo faça. Não quero que mande o Hermes a não ser que eu mande pelo Industries Flow, ok?" Canônico: `14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md`.

## 2. Canal com o OpenCode

```bash
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/oc-brief.ps1 \
  -Dir "C:\MarlonScripts\1-Mini-Projetos\<Projeto>" \
  -Brief "C:\MarlonScripts\2-Gestor\briefs\AAAA-MM-DD-<slug>.md"
```

- O script resolve o `opencode-cli.exe` mais novo em
  `%APPDATA%\ai.opencode.desktop\cli\` e roda `run --auto --archived`.
- Normaliza `$env:PWD` (vindo do bash/MSYS chega como `/c/...` e o binário nativo
  falha em "change directory").
- Log: `<Dir>\logs\oc-<timestamp>.log` (ou `-LogPath`).
- Exit code ≠ 0 = falha do executor. Nunca presumir sucesso.

O canal normal é Gestor → OpenCode. Projeto sem Gestor: o MegaMan cria gestor ou
manda direto ao OpenCode via sessão do projeto (`Dos GERENTES.md`, seção 3).
Pedido direto do DEV ao MegaMan é feito por ele mesmo; ao Hermes só vai o que vem
pelo Industries Flow (`14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md`).

## 3. Anatomia de um brief que funciona

1. **Contexto**: onde está, o que já foi verificado (com evidência), o que não
   repetir.
2. **Objetivo**: um resultado verificável, não uma lista de desejos.
3. **Restrições**: o que não tocar, o que não instalar, o que não publicar, sem segredo; push
   conforme a regra de 19/12/2026 (commit sempre + push sempre).
4. **Arquivos-alvo**: caminhos exatos.
5. **Critério de aceite**: comando que prova que funcionou.
6. **Commit**: mensagem pedida e escopo do `git add`.
7. **Ordem aprovada:** plano/ordem aprovados pelo DEV entram na fila com `order_id`
   (despachante) e executam sem nova aprovação, dentro das janelas e tetos. Ideia
   nova, publicação, gasto, exclusão e mudança de regra sobem ao DEV.

Brief vago gera retrabalho caro. Brief completo é o produto do gestor.

## 4. Verificação (nunca pular)

| Entrega | Como verificar |
|---|---|
| Código | `git -C <repo> diff --stat` + rodar o teste/comando do critério de aceite |
| Serviço/site | `curl` na URL real, status + corpo; não aceitar "subiu" |
| Doc | abrir o arquivo e conferir que a afirmação está lá, com data |
| Commit | `git log -1 --stat` no repo certo |

Regra: **relatório do executor não é evidência**. Evidência é artefato.

## 5. Commit

- **Commit sempre, sem exceção**, ao fim de cada tarefa, no repositório do projeto —
  inclusive no nascimento do projeto (`Dos GERENTES.md`, seção 6).
- Ordem só fecha com a cadeia: `order_id` → execução → commit com trailer
  `Ordem: <order_id>` → relato (`Dos GERENTES.md`, seções 4 e 6).
- `git add` escopado no projeto trabalhado (os repos têm vários projetos).
- Mensagem em português, imperativo, tipo convencional (`feat:`, `fix:`,
  `docs:`, `chore:`).
- **Commit sempre + push sempre (regra do DEV, 19/12/2026):** com remoto, a IA responsável faz
  `push` por conta própria assim que o commit fica pronto; se falhar, relata na hora. Nunca
  `push --force`. O repo deste workspace segue também o `AGENTS.md`.

## 6. Concorrência

Antes de acionar o OpenCode: confirmar que não há outro agente escrevendo no
mesmo projeto (`opencode-cli.exe serve --service` é só o servidor do app — não
conta). Um escritor por vez, por projeto.

## 7. Orçamento de contexto

- Ler a seção, não o arquivo inteiro.
- Pedir `--stat`/diff, não transcrição.
- Não reler o que já está registrado em `02-PROJETOS.md`.
- Mas: verificação não é onde se economiza.

## 8. Quando parar

Parar e perguntar quando (a) a resposta muda o resultado, (b) há risco
irreversível, (c) a mudança é visível ao cliente. Registrar a pergunta em
`06-PERGUNTAS.md` **e** seguir no que não depende dela.

Não se pergunta de novo o que já foi aprovado: plano/ordem aprovados pelo DEV
executam sem nova aprovação, dentro das janelas e tetos (`Dos GERENTES.md`, seção 8).

## 9. Revisão adversarial (2026-12-26)

Revisão crítica das definições oficiais e dos docs de regra com postura de adversário: procura e nomeia contradição, ambiguidade, lacuna e brecha, com evidência (documento + linha + trecho) e correção; o que não se comprova não é achado. Quando: ao criar ou alterar doc oficial (revisão do diff antes de fechar a ordem que o alterou), por ordem do DEV (corpus completo) ou por determinação do MegaMan. Quem: quem não escreveu o trecho — numa ordem do fluxo, o gestor faz a leitura final antes do relato (ou outro agente designado pelo MegaMan); o autor (OpenCode) não valida o próprio texto. Registro em [`15-REVISAO-ADVERSARIAL-2026-12-26.md`](15-REVISAO-ADVERSARIAL-2026-12-26.md); regra em `Dos GERENTES.md` §15.
