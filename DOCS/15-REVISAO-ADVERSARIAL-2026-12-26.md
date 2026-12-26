# 15 — Revisão adversarial das definições oficiais (2026-12-26)

**Ordem:** `IF-20261226-008` · **Status:** 🟢 entregue em 2026-12-26
**Regra:** revisão crítica das definições oficiais e dos docs de regra, com postura de adversário: procura e nomeia **contradição**, **ambiguidade**, **lacuna** e **brecha**; cada achado sai com evidência e correção, e o que não se comprova não é achado.

## Palavras do NMarlon (literal, 2026-12-26 11:17)

> "Wow! Gostei disso! Pode ir pras dos Oficiais dos gestores!"

## O que é

Revisão crítica das definições oficiais e dos docs de regra com postura de adversário — não é releitura de conferência. Procura e nomeia:

- **contradição** — dois trechos que não podem valer juntos, ou trecho contra a realidade medida;
- **ambiguidade** — duas leituras plausíveis que mudam a ação;
- **lacuna** — o que ninguém definiu: quem, quando, prazo, onde registra;
- **brecha** — texto que permite atalho ou abuso contra a intenção.

Cada achado sai com **evidência** (documento + linha + trecho citado) e **correção** proposta ou aplicada. O que não se comprova não é achado; o "sem achado" também se registra (com o que foi tentado).

## Quando fazer

1. Sempre que um doc oficial for criado ou alterado: revisão do que mudou (diff) antes de fechar a ordem que o alterou.
2. Por ordem do DEV: revisão completa do corpus.
3. Por determinação do MegaMan, a qualquer momento.

Não é rotina infinita: revê-se o que mudou, ou o corpus quando pedido.

## Quem faz

Quem **não escreveu** o trecho — não é auto-revisão. Numa ordem do fluxo, o gestor da ordem faz a leitura final antes do relato (ou outro agente que o MegaMan designar); subagente só para leitura (o resumo é hipótese; quem assina verifica). O autor (OpenCode) não valida o próprio texto.

## Como registrar

Lista de achados no registro da revisão (este arquivo, seção "Achados desta revisão") com `id · tipo · documento:linha — trecho · por que é problema · correção`. Contradição/desatualização corrige na hora, na mesma ordem, com commit (registrar antes→depois); o que muda regra de verdade sobe ao DEV via MegaMan; o relato da ordem registra os achados (seção `evidencia`).

## Achados desta revisão (IF-20261226-008)

Corpus lido inteiro em 2026-12-26 (linhas citadas = as da revisão, antes da correção): `Dos GERENTES.md` (152), `Principais Regras e Princípios.md` (97), `Instrução Básicas de Novo Projeto para os Agentes Executores.md` (14), `Específicos/Do uso de Subagentes.md` (14), `2-Gestor/DOCS/01-PROTOCOLO.md` (102), `07-GESTORES.md` (296), `11-REGRAS-NMARLON-2026-12-24.md` (88), `12-REGRAS-OCULTAS-2026-12-26.md` (44), `13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md` (70), `14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md` (34), `2.1 - Industries Flow/REGRAS.md` (48), `RESUMO-1-PAGINA.md` (174). Cada trecho foi conferido no arquivo antes de editar.

- **RA-01 · desatualização · `Dos GERENTES.md:100–102` —** "Um Gerente PODE e DEVE se comunicar diretamente com os Gestores." / "Como o DEV vai estar mais com os Gerentes, ... o Gerente passará ao DEV..." · o cargo de Gerente está aposentado desde 2026-12-23 (§0) e a escalação ao DEV é via MegaMan (§1, linha 103) · **correção aplicada:** nota no início do §10 ("Histórico — o cargo de Gerente está aposentado desde 2026-12-23; a comunicação com o DEV é via MegaMan — §1."), sem apagar o texto histórico.
- **RA-02 · lacuna · `Dos GERENTES.md:107–109` —** "**SOMENTE os GERENTES** têm AUTORIDADE para editar o `SOUL.md` dos GESTORES." · sem Gerente, a autoridade fica sem dono · **correção aplicada:** emenda no §11: "Com o Gerente aposentado (2026-12-23), a autorização é do DEV (via MegaMan); a edição é sempre por brief ao OpenCode (`13` §2)."
- **RA-03 · desatualização · `Dos GERENTES.md:29,40` —** "sem Gestor no projeto, o Gerente briefa o OpenCode diretamente (seção 3)" / "o Gerente ainda NÃO faz por si; delega ao Executor OpenCode" · hoje quem briefa é o MegaMan (§1 linha 19; `01-PROTOCOLO.md` §2; `07-GESTORES.md`) · **correção aplicada:** trocado "Gerente" por "MegaMan" nesses dois pontos (só no caso "sem Gestor").
- **RA-04 · desatualização · `Dos GERENTES.md:117` —** "quando houver edições no `agentes.md`" · o arquivo é `AGENTS.md` · **correção aplicada:** corrigido o nome nas duas ocorrências da linha.
- **RA-05 · ambiguidade · `2.1 - Industries Flow/REGRAS.md:17` —** "Quem executa não se auto-certifica; **a verificação é só do fiscal-script determinístico**" · ao pé da letra tira do gestor o dever de verificar (`01-PROTOCOLO.md` §4 "Verificação (nunca pular)"; `AGENTS.md`: "O Gestor do projeto mede a entrega na fonte...") · **correção aplicada:** "...; o gestor verifica na fonte antes de relatar, e o veredito de conformidade é do fiscal-script determinístico."
- **RA-06 · lacuna de ponteiro · `2.1 - Industries Flow/REGRAS.md:3` —** o cabeçalho "Atualizado" cita as regras 26 e 27 de 2026-12-26, mas não a regra do MegaMan faz direto (ordem `IF-20261226-007`, `2-Gestor/DOCS/14-...`) · **correção aplicada:** incluída a referência à `14` no cabeçalho e em "Canal e papéis", e a regra 28 nova; a ordem `IF-20261226-008` entrou no cabeçalho.
- **RA-07 · contradição aparente · `Principais Regras e Princípios.md:27–28` —** "Os Gestores TEM autoridade pra adicionar SUB-TAREFAS ... adicionar no Industries Flow a tarefa pra ser corrigida" vs `Dos GERENTES.md` §4 ("Nunca entram na fila — sobem ao DEV: ideia nova, publicação, gasto, exclusão e mudança de regra") · o caminho real é a proposta (`motor/propor.py`; `07-GESTORES.md` "Tarefa nova do gestor"), que não vira ordem na fila · **correção aplicada:** nota no item 2: "sub-tarefa/bug do gestor: via `2.1 - Industries Flow/motor/propor.py` (`07-GESTORES.md`, 'Tarefa nova do gestor'); não vira ordem na fila sem aprovação do DEV."

**Sem achado:** o restante do corpus foi conferido (papéis e canal, fiscal, fila aprovada, prazos e escalada, regras ocultas, MegaMan faz direto, brief/relato v1) e não gerou achado comprovado nesta revisão.

## Onde está registrado

- `2-Gestor/Definições Oficiais Manuais/Dos GERENTES.md` — §15 (regra) e correções dos achados de desatualização/lacuna (itens 1 a 4).
- `2-Gestor/Definições Oficiais Manuais/Principais Regras e Princípios.md` — nota do achado 7 (item 2).
- `2-Gestor/DOCS/01-PROTOCOLO.md` — §9 (ponteiro).
- `2-Gestor/DOCS/00-INDICE.md` — Rota rápida (ponteiro).
- `2-Gestor/AGENTS.md` — bloco da regra antes de "Sessão".
- `2.1 - Industries Flow/REGRAS.md` — regra 1 corrigida (achado 5), cabeçalho/Canal e papéis (achado 6) e regra 28.
- `2.1 - Industries Flow/RESUMO-1-PAGINA.md` — bloco "Revisão adversarial (regra 28...)".
