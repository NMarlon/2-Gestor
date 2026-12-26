# IF-20261226-007 — Regra do NMarlon: pedido direto do DEV ao MegaMan, o MegaMan faz direto (brief)

**order_id:** IF-20261226-007 · **Projeto:** IF
**Origem:** DEV via MegaMan 2026-12-26 10:42 (regra: MegaMan faz direto; Hermes só via Industries Flow).
**Repos do despacho:** `C:\MarlonScripts\2-Gestor` (base 23ed926), `C:\MarlonScripts\2.1 - Industries Flow` (base 650e2f9 — sem mudança nesta ordem), `C:\MarlonScripts\2.3 - Fiscal` (base f22e393 — só log do fechamento). **Toda a entrega é no `2-Gestor` (documentação).**
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; commit com trailer `Ordem: IF-20261226-007`; sem push (falha_push do gestor).

## PALAVRAS DO NMARLON (literal)

"no no no no no no cancela isso. eu só quero que você vá lá olha diretamente eu só quando eu pedi pra você mandar o Hermes fazer alguma coisa agora, coloque isso como regra. olhe limpar as outras tarefas que eu falei contra isso. Quando eu mandar você fazer alguma coisa eu quero que você mesmo faça. Não quero que mande o Hermes a não ser que eu mande pelo Industries Flow, ok?" (2026-12-26 10:42)

## Contexto já verificado (não re-investigue)

- A regra: **pedido direto do DEV ao MegaMan é feito pelo próprio MegaMan; só vai ao Hermes quando o pedido vem pelo Industries Flow.** Vale para pedidos diretos (fora do fluxo); o fluxo normal `DEV ↔ MegaMan → Gestor → OpenCode` continua igual para ordens do Industries Flow (com `order_id` e despacho).
- `2-Gestor/Definições Oficiais Manuais/Dos GERENTES.md` (150 linhas): §0 tem as emendas operacionais de 2026-12-22/23; §1 "Hierarquia e canal real" diz "O canal normal é: `DEV ↔ MegaMan → Gestor do projeto → OpenCode`", "O **MegaMan** despacha as ordens aprovadas direto ao gestor do projeto...", "Quem cuida dos Gestores são **as sessões do Hermes**; o gestor delega ao OpenCode tudo que for delegável." — é aqui que a emenda nova entra (com as palavras literais).
- `2-Gestor/DOCS/01-PROTOCOLO.md` (102 linhas): §1 "Papéis" tem a tabela (linha do MegaMan: "Despacha as ordens aprovadas direto ao gestor do projeto; recebe a escalação de exceção; certifica") e §2 "Canal com o OpenCode" (Gestor → OpenCode; projeto sem Gestor: MegaMan manda direto ao OpenCode).
- `2-Gestor/DOCS/00-INDICE.md` (67 linhas): tabela "Rota rápida" com uma linha por documento; a linha do 13 (`13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md`) está logo antes de "Como está o andamento". Convenção: documento novo = próximo número livre (14).
- `2-Gestor/AGENTS.md` (224 linhas): logo após "**Esperas com prazo e escalada...**" (`DOCS/13-...`) e antes de "**Sessão.**" é onde entram os blocos de regra do DEV com ponteiro para o canônico (padrão dos docs 12 e 13).
- `2-Gestor/DOCS/13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md` é o exemplo de estilo de doc canônico recente (título, ordem/status, origem, regras numeradas, onde está implementado).
- Nada de código muda nesta ordem. A "limpeza das outras tarefas" que o DEV citou é ação do MegaMan, fora desta entrega (só pode ser mencionada no doc novo como consequência).

## Escopo único

1. **`2-Gestor/Definições Oficiais Manuais/Dos GERENTES.md` §1 — emenda operacional 2026-12-26 (ordem `IF-20261226-007`):** acrescentar, sem reescrever o resto da seção, um bloco começando por "**Emenda operacional 2026-12-26 (ordem `IF-20261226-007`)**" com as palavras do DEV (citação literal) e a regra: pedido direto do DEV ao MegaMan é feito pelo próprio MegaMan; só vai ao Hermes quando o pedido vem pelo Industries Flow. Deixar claro que o canal do fluxo (ordens com `order_id`/despacho: MegaMan → Gestor → OpenCode) não muda.
2. **`2-Gestor/DOCS/01-PROTOCOLO.md`:** registrar a mesma regra no §1 (linha do MegaMan na tabela e/ou parágrafo logo após a tabela) com a citação literal e ponteiro para `14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md`; ajuste mínimo no §2 se necessário (uma frase: pedido direto do DEV ao MegaMan é feito por ele mesmo; ao Hermes só o que vem pelo Industries Flow).
3. **`2-Gestor/DOCS/14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md` (novo, canônico, PT-BR):** título `# 14 — ...`, ordem/status/data, origem (ordem `IF-20261226-007`), citação literal das palavras do NMarlon (10:42), a regra em tópicos numerados: (1) pedido direto do DEV ao MegaMan → MegaMan faz ele mesmo; não manda o Hermes; (2) só vai ao Hermes quando o pedido vem pelo Industries Flow (ordem registrada, `order_id`, despacho) — canal do fluxo inalterado; (3) a limpeza de tarefas/pedidos anteriores contra esta regra é do MegaMan (fora desta ordem); (4) registro (ordem, data, quem registrou). Sem inventar exceção que o DEV não disse.
4. **Ponteiros:** `2-Gestor/DOCS/00-INDICE.md` — nova linha na "Rota rápida" para o 14 (depois da linha do 13, antes de "Como está o andamento"); `2-Gestor/AGENTS.md` — bloco curto após o bloco do 13 e antes de "**Sessão.**", resumindo a regra e apontando `DOCS/14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md` (editar `AGENTS.md` por último).
5. **Commit:** `2-Gestor`, caminhos explícitos (`Definições Oficiais Manuais/Dos GERENTES.md`, `DOCS/01-PROTOCOLO.md`, `DOCS/14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md`, `DOCS/00-INDICE.md`, `AGENTS.md`) via `bash C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh OPENCODE-WORKSPACE -m "docs: regra do MegaMan faz direto (pedido direto do DEV)" -m "Ordem: IF-20261226-007" -- <caminhos>`; identidade OPENCODE-WORKSPACE; sem push.

## Proibido

Mudar código (`.py`, `.ps1`, `.php`, JSON, config) ou qualquer arquivo fora dos 5 caminhos acima; tocar `2.1 - Industries Flow`, `2.3 - Fiscal`, `Site TechFinder Servicos`; reescrever seções existentes de `Dos GERENTES.md` além de acrescentar a emenda; `git add -A`/`git add .`/`commit -a`/amend/rebase/push/force; identidade do DEV; editar brief/relato registrados; imprimir segredos.

## Critério de aceite (verificável)

1. `cd "C:/MarlonScripts/2-Gestor" && git show --stat HEAD` → commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-007`, exatamente os 5 arquivos `.md` (nenhum `.py`/código).
2. `grep -c "no no no no no no cancela isso" "Definições Oficiais Manuais/Dos GERENTES.md" DOCS/01-PROTOCOLO.md DOCS/14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md` → cada um ≥ 1 (citação literal presente); `grep -n "14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26" DOCS/00-INDICE.md AGENTS.md DOCS/01-PROTOCOLO.md "Definições Oficiais Manuais/Dos GERENTES.md"` → ponteiro em cada um.
3. `git status --short` limpo fora dos caminhos; `grep -n "^## 1\." "Definições Oficiais Manuais/Dos GERENTES.md"` e o bloco "Emenda operacional 2026-12-26" presentes na §1.
4. Colar trechos: (a) a emenda do `Dos GERENTES.md`; (b) o início do `14-...md`; (c) a linha nova do `00-INDICE.md`.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou; sem inventar número. Se precisar de decisão do gestor, linha final começando por `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-007
