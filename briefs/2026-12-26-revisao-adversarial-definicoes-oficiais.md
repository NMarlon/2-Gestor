# IF-20261226-008 — Revisão adversarial das Definições Oficiais (brief)

**order_id:** IF-20261226-008 · **Projeto:** IF
**Origem:** DEV via MegaMan 2026-12-26 11:17 (fila aprovada pos. 28).
**Repos do despacho:** `2-Gestor` (base fe8db64), `2.1 - Industries Flow` (base 650e2f9), `2.3 - Fiscal` (base b513bd6 — só log do fechamento). **Entrega: docs no `2-Gestor` (5 arquivos) e `2.1 - Industries Flow` (2 arquivos).**
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; commit com trailer `Ordem: IF-20261226-008` nos dois repos; sem push (falha_push do gestor).

## PALAVRAS DO NMARLON (literal)

"Wow! Gostei disso! Pode ir pras dos Oficiais dos gestores!" (2026-12-26 11:17)

## Contexto já verificado (não re-investigue)

- **Corpus da revisão** (ler inteiros; caminhos relativos a `C:/MarlonScripts/`):
  - `2-Gestor/Definições Oficiais Manuais/Dos GERENTES.md` (152 linhas)
  - `2-Gestor/Definições Oficiais Manuais/Principais Regras e Princípios.md` (97)
  - `2-Gestor/Definições Oficiais Manuais/Instrução Básicas de Novo Projeto para os Agentes Executores.md` (14)
  - `2-Gestor/Definições Oficiais Manuais/Específicos/Do uso de Subagentes.md` (14)
  - `2-Gestor/DOCS/01-PROTOCOLO.md` (102), `07-GESTORES.md` (296), `11-REGRAS-NMARLON-2026-12-24.md` (88), `12-REGRAS-OCULTAS-2026-12-26.md` (44), `13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md` (70), `14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md` (34)
  - `2.1 - Industries Flow/REGRAS.md` (48), `RESUMO-1-PAGINA.md` (174)
- Contexto interno: Gerente aposentado em 2026-12-23 (emenda no §0 do `Dos GERENTES.md`; exceção escala ao MegaMan); canal `DEV ↔ MegaMan → Gestor do projeto → OpenCode`; regras canônicas recentes numeradas em `2-Gestor/DOCS/` (11 a 14); `2.1/REGRAS.md` tem regras numeradas 1–27 e cabeçalho "Atualizado" com as ordens que as criaram; `00-INDICE.md` tem tabela "Rota rápida" com uma linha por doc (linha do 14 é a última); `AGENTS.md` tem blocos de regra antes de "**Sessão.**" (padrão dos 11 a 14).
- O mecanismo de subtarefa do gestor é `2.1/motor/propor.py` (proposta — não vira ordem na fila; contrato em `07-GESTORES.md` "Tarefa nova do gestor", linhas 290–296).
- A entrega é **só documentação** — nenhum `.py`/`.ps1`/JSON.

## Escopo único (3 entregas)

### 1. Novo canônico `2-Gestor/DOCS/15-REVISAO-ADVERSARIAL-2026-12-26.md`

Título `# 15 — Revisão adversarial das definições oficiais (2026-12-26)`; `**Ordem:** IF-20261226-008`; status; citação literal do NMarlon. Seções:
- **O que é:** revisão crítica das definições oficiais/docs de regra com postura de adversário — procurar e nomear: **contradição** (dois trechos que não podem valer juntos, ou trecho contra a realidade medida), **ambiguidade** (duas leituras plausíveis que mudam a ação), **lacuna** (o que ninguém definiu: quem, quando, prazo, onde registra), **brecha** (texto permite atalho/abuso contra a intenção). Não é releitura de conferência. Cada achado sai com **evidência** (documento + linha + trecho citado) e **correção** proposta/aplicada; o que não se comprova não é achado; "sem achado" também se registra (com o que foi tentado).
- **Quando fazer:** (1) sempre que um doc oficial for criado ou alterado — revisão do que mudou (diff) antes de fechar a ordem que o alterou; (2) por ordem do DEV (revisão completa do corpus); (3) por determinação do MegaMan, a qualquer momento. Não é rotina infinita: revê-se o que mudou, ou o corpus quando pedido.
- **Quem faz:** quem **não escreveu** o trecho — não é auto-revisão. Numa ordem do fluxo, o gestor da ordem faz a leitura final antes do relato (ou outro agente que o MegaMan designar); subagente só para leitura (o resumo é hipótese; quem assina verifica). O autor (OpenCode) não valida o próprio texto.
- **Como registrar:** lista de achados no registro da revisão (`DOCS/15-...`, seção "Achados desta revisão") com `id · tipo · documento:linha — trecho · por que é problema · correção`; contradição/desatualização corrige na hora, na mesma ordem, com commit (registrar antes→depois); o que muda regra de verdade sobe ao DEV via MegaMan; o relato da ordem registra os achados (seção `evidencia`).
- **Achados desta revisão (IF-20261226-008):** registrar os 7 achados abaixo (com a correção aplicada) — e conferir cada trecho no arquivo antes de editar.

### 2. Incorporar a regra nas Definições Oficiais (e ponteiros)

- `2-Gestor/Definições Oficiais Manuais/Dos GERENTES.md`: nova seção `## 15. Revisão adversarial (2026-12-26; ordem IF-20261226-008)` no fim do arquivo (depois do §14), com a citação literal, a regra em 4 bullets (o que é / quando / quem / como registrar, resumido) e ponteiro `Canônico: DOCS/15-REVISAO-ADVERSARIAL-2026-12-26.md`.
- `2-Gestor/DOCS/01-PROTOCOLO.md`: nova seção `## 9. Revisão adversarial (2026-12-26)` (curta, 3–4 linhas: o que é, quando, quem, ponteiro para `15-...` e `Dos GERENTES.md` §15).
- `2-Gestor/DOCS/00-INDICE.md`: linha nova na "Rota rápida" (depois da linha do 14): pergunta "Revisão adversarial: o que é, quando fazer, quem faz, como registrar?" → `[15-REVISAO-ADVERSARIAL-2026-12-26.md](15-REVISAO-ADVERSARIAL-2026-12-26.md)` (canônico).
- `2-Gestor/AGENTS.md`: bloco de 3–5 linhas da regra antes de "**Sessão.**" (depois do bloco "Pedido direto do DEV ao MegaMan") com o ponteiro `DOCS/15-REVISAO-ADVERSARIAL-2026-12-26.md` — **editar `AGENTS.md` por último**.
- `2.1 - Industries Flow/REGRAS.md`: nova regra `28. Revisão adversarial ...` (texto curto + canônico `2-Gestor\DOCS\15-...`), e no cabeçalho "Atualizado" acrescentar a ordem `IF-20261226-008`.
- `2.1 - Industries Flow/RESUMO-1-PAGINA.md`: bloco curto "## Revisão adversarial (regra 28, ordem IF-20261226-008)" com 2–3 linhas + canônico.

### 3. Corrigir os 7 achados (aplicar a correção no arquivo citado e registrar em `DOCS/15`)

- **RA-01 · desatualização · `Dos GERENTES.md` §10 (linhas 100–102):** "Um Gerente PODE e DEVE se comunicar diretamente com os Gestores.", "Como o DEV vai estar mais com os Gerentes, ... o Gerente passará ao DEV..." — o Gerente foi aposentado em 2026-12-23 (§0) e a escalação é via MegaMan (§1, linha 103). **Correção:** abrir o §10 com nota "*(Histórico — o cargo de Gerente está aposentado desde 2026-12-23; a comunicação com o DEV é via MegaMan — §1.)*" (sem apagar o texto histórico).
- **RA-02 · lacuna · `Dos GERENTES.md` §11 (linhas 107–109):** "**SOMENTE os GERENTES** têm AUTORIDADE para editar o `SOUL.md` dos GESTORES" — sem Gerente, a autoridade fica sem dono. **Correção:** emenda no §11: "Com o Gerente aposentado (2026-12-23), a autorização é do DEV (via MegaMan); a edição é sempre por brief ao OpenCode (`13` §2)."
- **RA-03 · desatualização · `Dos GERENTES.md` §2 (linha 29) e §3 (linha 40):** "sem Gestor no projeto, o Gerente briefa o OpenCode diretamente (seção 3)" e "o Gerente ainda NÃO faz por si; delega ao Executor OpenCode" — hoje é o **MegaMan** (§1 linha 19; `01-PROTOCOLO.md` §2; `07-GESTORES.md`). **Correção:** trocar "Gerente" por "MegaMan" nesses dois pontos (só no caso "sem Gestor").
- **RA-04 · desatualização · `Dos GERENTES.md` §13.1 (linha 117):** "edições no `agentes.md`" — o arquivo é `AGENTS.md`. **Correção:** corrigir o nome.
- **RA-05 · ambiguidade · `2.1/REGRAS.md` regra 1 (linha 17):** "Quem executa não se auto-certifica; **a verificação é só do fiscal-script determinístico**" — ao pé da letra tira do gestor o dever de verificar (`01-PROTOCOLO.md` §4 "Verificação (nunca pular)"; `AGENTS.md`: "O Gestor do projeto mede a entrega na fonte..."). **Correção:** "…; o gestor verifica na fonte antes de relatar, e o veredito de conformidade é do fiscal-script determinístico."
- **RA-06 · lacuna de ponteiro · `2.1/REGRAS.md`:** o cabeçalho cita as regras 26 e 27 de 2026-12-26 mas não a regra do MegaMan faz direto (ordem 007, `2-Gestor/DOCS/14-...`) e falta a regra 28. **Correção:** incluir a referência à regra 14 no cabeçalho/"Canal e papéis" e a regra 28 nova (item 2).
- **RA-07 · contradição aparente · `Principais Regras e Princípios.md` (nota 2026-12-25, item 2: "Os Gestores TEM autoridade pra adicionar SUB-TAREFAS ... adicionar no Industries Flow a tarefa pra ser corrigida") vs `Dos GERENTES.md` §4 ("Nunca entram na fila — sobem ao DEV: ideia nova, publicação, gasto, exclusão e mudança de regra"):** o caminho real é a **proposta** (`motor/propor.py`; `07-GESTORES.md` "Tarefa nova do gestor"), que não vira ordem na fila. **Correção:** nota curta no item 2: "sub-tarefa/bug do gestor: via `2.1 - Industries Flow/motor/propor.py` (`07-GESTORES.md`, 'Tarefa nova do gestor'); não vira ordem na fila sem aprovação do DEV."

## Proibido

Tocar código (`.py`, `.ps1`, JSON, config) ou arquivo fora dos caminhos citados; `2.3 - Fiscal`; `Site TechFinder Servicos`; reescrever seções além do necessário; `git add -A`/`git add .`/`commit -a`/amend/rebase/push/force; identidade do DEV; editar brief/relato registrados; imprimir segredos; apagar texto histórico (só anotar).

## Critério de aceite (verificável)

1. `cd "C:/MarlonScripts/2-Gestor" && git show --stat HEAD` → commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-008` com: `Definições Oficiais Manuais/Dos GERENTES.md`, `Definições Oficiais Manuais/Principais Regras e Princípios.md`, `DOCS/01-PROTOCOLO.md`, `DOCS/00-INDICE.md`, `DOCS/15-REVISAO-ADVERSARIAL-2026-12-26.md` (novo), `AGENTS.md` (6 arquivos `.md`; nenhum código).
2. `cd "C:/MarlonScripts/2.1 - Industries Flow" && git show --stat HEAD` → commit `OPENCODE-WORKSPACE` + mesmo trailer com `REGRAS.md` e `RESUMO-1-PAGINA.md` (2 arquivos `.md`).
3. `grep -c "Wow! Gostei disso" "Definições Oficiais Manuais/Dos GERENTES.md" DOCS/15-REVISAO-ADVERSARIAL-2026-12-26.md` → ≥1 nos dois; `grep -n "^## 15\." "Definições Oficiais Manuais/Dos GERENTES.md"` e `grep -n "^## 9\." DOCS/01-PROTOCOLO.md` presentes; `grep -n "15-REVISAO-ADVERSARIAL-2026-12-26" DOCS/00-INDICE.md AGENTS.md DOCS/01-PROTOCOLO.md` → linha em cada.
4. Achados: `grep -n "agentes.md" "Definições Oficiais Manuais/Dos GERENTES.md"` → vazio; `grep -n "a verificação é só do fiscal-script" "2.1 - Industries Flow/REGRAS.md"` → vazio (texto corrigido); `grep -n "^28\." "2.1 - Industries Flow/REGRAS.md"` → presente; `grep -n "RA-0" DOCS/15-REVISAO-ADVERSARIAL-2026-12-26.md` → 7 linhas RA-01..RA-07.
5. `git status --short` nos dois repos sem sobra fora dos caminhos; colar trechos: (a) `DOCS/15` (início + lista RA), (b) o §15 novo do `Dos GERENTES.md`, (c) a linha nova do `00-INDICE.md`.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou; sem inventar número. Se precisar de decisão do gestor, linha final começando por `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-008
