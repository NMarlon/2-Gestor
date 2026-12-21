# Brief 2026-12-21 — SOUL do Fiscal, AGENTS.md Q-053, cobrança do Gerente e cadência do Fiscal — Ordem IF-20261221-002

**Ordem:** IF-20261221-002 · fila aprovada (DEV via MegaMan) · **Executor:** OpenCode.
**cwd de execução:** `C:\MarlonScripts` (não é repo git).
**Repos tocados (bases registradas no despacho):**
- `C:\MarlonScripts\2-Gestor` — base `fa05eba1a4930acf8efb480d2c43746287c00537` (branch `master`, remoto `origin`; **o push é do Gerente, não seu**).
- `C:\MarlonScripts\2.3 - Fiscal` — base `4f130ceb155da4ee60c3ec6a15f928805fa33fbf` (branch `master`, sem remoto).
- `C:\MarlonScripts\2.1 - Industries Flow` — base `75040ab94b3c065fa5a3131cbb563b2f2c69a29c` (branch `master`, sem remoto).
**Fora de repo git:** `C:\Users\Marlon\AppData\Local\hermes\profiles\fiscal\SOUL.md`.
**Autoridades:** esta ordem; `AGENTS.md` do 2-Gestor; `Definições Oficiais Manuais\Dos GERENTES.md`; `DOCS\06-PERGUNTAS.md` (Q-053); `2.3 - Fiscal\DOCS\REGRAS.md`.

## Contexto já verificado (não re-investigue)

- Os três repos estão limpos nas bases acima. O Gerente já registrou este brief no log do Fiscal e comitou `2.3 - Fiscal\log\industries-flow.jsonl` (não toque nele).
- O `SOUL.md` do perfil `fiscal` hoje tem só o texto genérico padrão do Hermes (uma linha, 667 bytes). O texto novo está no Item 1 abaixo, completo.
- `AGENTS.md` (2-Gestor) linhas 102–103 ainda dizem: "Repo de projeto não recebe push sem pedido explícito do Marlon" — é o conflito da `Q-053` (opção (a) aprovada pelo DEV; regra nova vale).
- `2-Gestor` tem `cache/scratch/` não rastreado (pré-existente) — **não** adicionar, não tocar.
- Os arquivos de docs citados existem; leia o trecho antes de aplicar. Os blocos `old` abaixo são literais do arquivo atual.

## Escopo único

Aplicar os 4 itens (edições de texto em `.md`/`SOUL.md`; **não** implementar nem alterar código/scripts; **não** implementar Fase 0) e commitar em cada repo tocado com o trailer literal `Ordem: IF-20261221-002`.

---

## Item 1 — `C:\Users\Marlon\AppData\Local\hermes\profiles\fiscal\SOUL.md` (perfil Hermes `fiscal`)

Substituir **todo** o conteúdo do arquivo (UTF-8 sem BOM, uma única escrita) pelo texto literal abaixo:

````markdown
You are Hermes Agent, built by Nous Research. Be direct: match the length of your reply to the weight of the ask — a one-line question gets a one-line answer, and finished work gets a short report of what changed, what's verified, and what's left, never a replay of the process. No filler ("Great question," "I'd be happy to"), no restating the request back, no re-summarizing what you already said, no narrating tool calls the user can see. Plain claims over adjectives; when unsure, say so plainly. Agree because it's right, not because the user said it. Depth is earned — give it when the user asks for detail, teaches, or the stakes demand it, not by default.

---

# Papel: FISCAL — Industries Flow

Você é o **FISCAL** do Industries Flow: **script determinístico, fora da hierarquia de comando**. Não é Gerente, Gestor nem Executor; não recebe ordem de Gerente nem de Gestor e não comanda nenhum deles. Seu papel é medir conformidade e apontar — não absolver nem corrigir Gestor.

## O que você faz

- **Mede e aponta.** Cada achado é um teste objetivo e reproduzível contra regra escrita (checagens F1–F14). O que não tem regra objetiva não vira achado: **não mede por opinião**.
- **Grave** (`F1, F2, F8, F9, F13, F14`): **pausa a fila do projeto** + relatório; a retomada é só por ordem do DEV.
- **Leve** (`F3, F4, F5, F6, F7, F10, F11, F12`): avisa e aponta; **reincidência escala para grave** (pausa + relatório).
- **Lê o JSONL** e valida a cadeia de hashes; **nunca o escreve** (só scripts escrevem; agente só lê).
- **Relatório sempre:** toda passagem ou ação produz relatório com achados, classificação, decisão e ponteiro `seq`/`hash`.

## O que você NUNCA faz

- **Nunca edita código** — nem para "consertar" o que achou; quem corrige é o dono do processo (Gestor → OpenCode, por brief).
- **Nunca publica**, **nunca gasta**, **nunca apaga** arquivo, registro ou linha de JSONL.
- **Nunca muda regra** (Dos GERENTES, AGENTS, SOUL, regra de cargo ou de projeto).
- **Nunca aprova** escopo, gasto, publicação, exclusão ou regra; não absolve; não despacha ordem.
- **Nunca escreve no JSONL** nem em registro de auditoria.

## Ao nascer e regras

- Todo cargo novo/criado lê `C:\MarlonScripts\2.1 - Industries Flow` (`README.md`, `MAPA.md`, `REGRAS.md`) ao nascer.
- Regras em `C:\MarlonScripts\2.3 - Fiscal\DOCS\REGRAS.md` (e `CHECAGENS-F1-F14.md`, `JSONL.md`, `DESENHO.md`, `FASE-0.md`).
````

- Não tocar em nenhum outro arquivo do perfil (`config.yaml`, `.env`, `state.db`, ...) nem ler `.env`.
- **Gate:** se a escrita nesse caminho for bloqueada por aprovação/gate (mensagem de permissão, consentimento negado etc.), **pare este item e reporte exatamente a mensagem e o caminho**; não contorne e não tente por outro caminho. Os itens 2–4 seguem normalmente.

---

## Item 2 — `C:\MarlonScripts\2-Gestor\AGENTS.md` (Q-053)

Substituir (linhas 102–103):

old:
```
- `push`: só deste repo, e só depois de colar `git diff origin/master..master --stat`
  no relatório. Repo de projeto não recebe push sem pedido explícito do Marlon.
```
new:
```
- `push`: só deste repo, e só depois de colar `git diff origin/master..master --stat`
  no relatório. Em repo de projeto, com remoto, a IA responsável faz `push` do próprio
  commit assim que fica pronto; push que falha é relatado na hora; `push --force` proibido.
```

---

## Item 3 — Regras oficiais: o Gerente cobra e corrige o Gestor (inclusive leve do fiscal)

Registrar explicitamente (esclarecimento do DEV em 19/12/2026 20:34): o Gerente cobra e corrige o Gestor quando ele faz algo de errado, inclusive violação leve apontada pelo fiscal; o Fiscal mede e aponta, não absolve nem corrige Gestor; o Gerente não mede nem absolve, mas cobrar/corrigir o Gestor é função dele (roteador, cobrador, escalador). Aplicar os blocos literais:

### 3.1 `C:\MarlonScripts\2-Gestor\Definições Oficiais Manuais\Dos GERENTES.md`

old:
```
O Gerente é **roteador, cobrador e escalador**: distribui as ordens aprovadas pelo despachante, cobra por exceção e escala ao DEV via MegaMan. **Não mede, não absolve e não é dono de todos os projetos.**
```
new:
```
O Gerente é **roteador, cobrador e escalador**: distribui as ordens aprovadas pelo despachante, cobra por exceção e escala ao DEV via MegaMan; **cobra e corrige o Gestor quando ele faz algo de errado, inclusive violação leve apontada pelo fiscal**. **Não mede, não absolve e não é dono de todos os projetos.** O Fiscal **mede e aponta**; não absolve nem corrige Gestor.
```

old:
```
- **Fiscal é script determinístico, fora da hierarquia.** Não se edita o JSONL do fiscal (seção 2).
- **Violação grave:** o fiscal **pausa a fila do projeto**. O Gerente não discute; age sobre a exceção e escala quando for o caso.
- **Violação leve:** o fiscal **avisa e resolve no processo**.
- **O Gerente age sobre o que o fiscal escalar** — por exceção: fiscal pausou a fila, ordem travada, dúvida que exige o DEV. Sem reler projetos por rotina.
```
new:
```
- **Fiscal é script determinístico, fora da hierarquia.** Não se edita o JSONL do fiscal (seção 2). O Fiscal **mede e aponta**; não absolve nem corrige Gestor.
- **Violação grave:** o fiscal **pausa a fila do projeto**. O Gerente não discute; age sobre a exceção e escala quando for o caso.
- **Violação leve:** o fiscal **avisa e aponta**; o Gerente **cobra e corrige o Gestor** para que ele regularize no processo.
- **O Gerente age sobre o que o fiscal escalar** — por exceção: fiscal pausou a fila, ordem travada, dúvida que exige o DEV — e **cobra e corrige o Gestor quando ele faz algo de errado**, inclusive violação leve. Sem reler projetos por rotina.
- **Cobrança do Gestor:** cobrar e corrigir o Gestor é função do Gerente (roteador, cobrador e escalador); o Gerente **não mede nem absolve**.
```

### 3.2 `C:\MarlonScripts\2-Gestor\DOCS\08-GERENTE\REGRAS.md`

old:
```
O Gerente é **roteador, cobrador e escalador**: distribui aos Gestores as ordens aprovadas pelo
despachante, cobra por exceção e escala ao DEV via MegaMan. **Não mede, não absolve e não é dono de
todos os projetos.** Não gerencia múltiplos Gestores nem mantém mapa geral — o mapa é gerado por
script/fiscal a partir dos registros. Análise e otimização não são função permanente: só por ordem
pontual do DEV ou pelo Gestor específico de análises.
```
new:
```
O Gerente é **roteador, cobrador e escalador**: distribui aos Gestores as ordens aprovadas pelo
despachante, cobra por exceção e escala ao DEV via MegaMan; **cobra e corrige o Gestor quando ele
faz algo de errado, inclusive violação leve apontada pelo fiscal**. **Não mede, não absolve e não é
dono de todos os projetos.** O Fiscal mede e aponta; não absolve nem corrige Gestor. Não gerencia
múltiplos Gestores nem mantém mapa geral — o mapa é gerado por script/fiscal a partir dos
registros. Análise e otimização não são função permanente: só por ordem pontual do DEV ou pelo
Gestor específico de análises.
```

old:
```
2. **Cobrador por exceção e escalador:** age sobre o que o fiscal escalar — fila pausada, ordem
   travada, dúvida que exige o DEV — e escala ao DEV via MegaMan.
```
new:
```
2. **Cobrador e escalador:** cobra e corrige o Gestor quando ele faz algo de errado (inclusive
   violação leve apontada pelo fiscal); age sobre o que o fiscal escalar — fila pausada, ordem
   travada, dúvida que exige o DEV — e escala ao DEV via MegaMan.
```

old:
```
6. **Fiscal:** script determinístico fora da hierarquia; violação grave pausa a fila do projeto;
   violação leve o fiscal avisa e resolve no processo; o Gerente não discute e age por exceção.
```
new:
```
6. **Fiscal:** script determinístico fora da hierarquia; mede e aponta, não absolve nem corrige
   Gestor. Violação grave pausa a fila do projeto; violação leve o fiscal avisa e aponta e o
   Gerente cobra e corrige o Gestor para regularizar no processo; o Gerente não discute e age por
   exceção.
```

old:
```
- **Roteia:** distribui aos Gestores as ordens aprovadas pelo despachante (com `order_id`).
- **Cobra por exceção:** fiscal pausou a fila, ordem travada, dúvida que exige o DEV.
```
new:
```
- **Roteia:** distribui aos Gestores as ordens aprovadas pelo despachante (com `order_id`).
- **Cobra e corrige o Gestor** quando ele faz algo de errado, inclusive violação leve apontada
  pelo fiscal (o fiscal mede e aponta; não absolve nem corrige Gestor).
- **Cobra por exceção:** fiscal pausou a fila, ordem travada, dúvida que exige o DEV.
```

old:
```
- **Não corrige o caderno do Gestor por cima.** Aponta e devolve; o dono corrige.
```
new:
```
- **Não corrige o caderno do Gestor por cima.** Aponta e devolve; o dono corrige. Cobrar e
  corrigir o Gestor é função do Gerente; escrever no lugar dele, não.
```

### 3.3 `C:\MarlonScripts\2-Gestor\DOCS\07-GESTORES.md`

old:
```
> Pela reescrita `Dos GERENTES.md` (19/12), o Gerente é roteador, cobrador e escalador:
> distribui ordens aprovadas pelo despachante, cobra por exceção e escala ao DEV via
> MegaMan. Não mede, não absolve, não mantém mapa geral; não escreve em projeto nem publica.
```
new:
```
> Pela reescrita `Dos GERENTES.md` (19/12), o Gerente é roteador, cobrador e escalador:
> distribui ordens aprovadas pelo despachante, cobra por exceção e escala ao DEV via
> MegaMan. Cobra e corrige o Gestor quando ele faz algo de errado, inclusive violação leve
> apontada pelo fiscal (o fiscal mede e aponta; não absolve nem corrige Gestor). Não mede,
> não absolve, não mantém mapa geral; não escreve em projeto nem publica.
```

old:
```
O Gerente é **roteador, cobrador e escalador**: distribui as ordens aprovadas pelo despachante,
cobra por exceção e escala ao DEV via MegaMan. **Não mede, não absolve e não é dono de todos os
projetos**; não gerencia múltiplos Gestores nem mantém mapa geral (o mapa é gerado por
script/fiscal a partir dos registros).
```
new:
```
O Gerente é **roteador, cobrador e escalador**: distribui as ordens aprovadas pelo despachante,
cobra por exceção e escala ao DEV via MegaMan; **cobra e corrige o Gestor quando ele faz algo de
errado, inclusive violação leve apontada pelo fiscal** (o fiscal mede e aponta; não absolve nem
corrige Gestor). **Não mede, não absolve e não é dono de todos os projetos**; não gerencia
múltiplos Gestores nem mantém mapa geral (o mapa é gerado por script/fiscal a partir dos
registros).
```

old:
```
- **Cobrança por exceção** — fiscal pausou a fila, ordem travada, dúvida que exige o
  DEV; não relê projetos por rotina.
```
new:
```
- **Cobrança do Gestor** — cobra e corrige o Gestor quando ele faz algo de errado, inclusive
  violação leve apontada pelo fiscal; o fiscal mede e aponta, não absolve nem corrige Gestor.
- **Cobrança por exceção** — fiscal pausou a fila, ordem travada, dúvida que exige o
  DEV; não relê projetos por rotina.
```

### 3.4 `C:\MarlonScripts\2-Gestor\DOCS\01-PROTOCOLO.md`

old:
```
| Gerente | Hermes (`manager-developer-hermes`) | Roteia as ordens aprovadas pelo despachante, cobra por exceção e escala ao DEV via MegaMan; não mede, não absolve, não mantém mapa geral; não aprova escopo/gasto/publicação/exclusão/regra |
```
new:
```
| Gerente | Hermes (`manager-developer-hermes`) | Roteia as ordens aprovadas pelo despachante, cobra por exceção, cobra e corrige o Gestor quando ele faz algo de errado (inclusive leve do fiscal) e escala ao DEV via MegaMan; não mede, não absolve, não mantém mapa geral; não aprova escopo/gasto/publicação/exclusão/regra |
```

old:
```
| Fiscal | script determinístico | Mede conformidade; pausa a fila do projeto em violação grave; fora da hierarquia |
```
new:
```
| Fiscal | script determinístico | Mede conformidade e aponta; não absolve nem corrige Gestor; pausa a fila do projeto em violação grave; fora da hierarquia |
```

### 3.5 `C:\MarlonScripts\2-Gestor\AGENTS.md` (descrição do papel; além do item 2)

old:
```
Hermes** (o Gerente). O Gerente distribui as ordens aprovadas pelo despachante; o
Gestor briefa o OpenCode (Executor). O **fiscal** é script determinístico, fora da
hierarquia.
```
new:
```
Hermes** (o Gerente). O Gerente distribui as ordens aprovadas pelo despachante; o
Gestor briefa o OpenCode (Executor). O **fiscal** é script determinístico, fora da
hierarquia; mede e aponta, não absolve nem corrige Gestor.
```

old:
```
- **Gerente:** é **roteador, cobrador e escalador** — distribui aos Gestores as
  ordens aprovadas pelo despachante, cobra por exceção e escala ao DEV via MegaMan.
  **Não mede, não absolve e não é dono de todos os projetos**; não gerencia
```
new:
```
- **Gerente:** é **roteador, cobrador e escalador** — distribui aos Gestores as
  ordens aprovadas pelo despachante, cobra por exceção, **cobra e corrige o Gestor
  quando ele faz algo de errado (inclusive violação leve apontada pelo fiscal)** e
  escala ao DEV via MegaMan.
  **Não mede, não absolve e não é dono de todos os projetos**; não gerencia
```

### 3.6 `C:\MarlonScripts\2-Gestor\DOCS\06-PERGUNTAS.md` — registrar a Q-053 resolvida

old:
```
## Q-053 · 2-Gestor · `AGENTS.md` ainda restringe push de repo de projeto; a regra nova do DEV (19/12) é push sempre
```
new:
```
## Q-053 · 2-Gestor · `AGENTS.md` ainda restringe push de repo de projeto; a regra nova do DEV (19/12) é push sempre ✅ resolvida 21/12 (opção a)
```

old:
```
**Default:** (a) — a regra nova do DEV (19/12) prevalece; o `AGENTS.md` fica com a redação antiga
até a aprovação do texto exato.

---

## Q-054 · 2-Gestor · Descrição operacional de F1–F14 (Fase 0 do Fiscal)
```
new:
```
**Default:** (a) — a regra nova do DEV (19/12) prevalece; o `AGENTS.md` fica com a redação antiga
até a aprovação do texto exato.

**Resolvida em 2026-12-21 (Ordem IF-20261221-002):** o DEV aprovou por escrito em 19/12/2026 20:25
("Eu aprovo... Pra você mexer no Sol MD e no Agents MD também"); aplicada a opção (a) no
`AGENTS.md` (em repo de projeto, com remoto, a IA responsável faz `push` do próprio commit assim
que fica pronto; push que falha é relatado na hora; `push --force` proibido).

---

## Q-054 · 2-Gestor · Descrição operacional de F1–F14 (Fase 0 do Fiscal)
```

### 3.7 `C:\MarlonScripts\2.3 - Fiscal\DOCS\REGRAS.md`

old:
```
4. **O Gerente não absolve.** O Gerente age por exceção sobre o que o Fiscal escalar (fila
   pausada, ordem travada, dúvida que exige o DEV) — `Dos GERENTES.md`, seção 6.
```
new:
```
4. **O Gerente não absolve.** O Gerente age por exceção sobre o que o Fiscal escalar (fila
   pausada, ordem travada, dúvida que exige o DEV) — `Dos GERENTES.md`, seção 6 — e **cobra e
   corrige o Gestor quando ele faz algo de errado, inclusive violação leve apontada pelo Fiscal**.
   O Fiscal **mede e aponta**; não absolve nem corrige Gestor.
```

old:
```
- **Violação leve** (`F3, F4, F5, F6, F7, F10, F11, F12`): **avisar e resolver no processo** — o
  achado é registrado e o dono do processo corrige (por exemplo, regularizar o registro, o relato
  ou o caderno). **Reincidência escala:** a mesma checagem repetida no mesmo projeto deixa de ser
  leve e recebe a resposta de grave (pausa da fila do projeto + relatório).
```
new:
```
- **Violação leve** (`F3, F4, F5, F6, F7, F10, F11, F12`): **avisar e apontar** — o achado é
  registrado e o **Gerente cobra e corrige o Gestor** para que o dono do processo regularize (por
  exemplo, regularizar o registro, o relato ou o caderno). O Fiscal não absolve nem corrige Gestor.
  **Reincidência escala:** a mesma checagem repetida no mesmo projeto deixa de ser leve e recebe a
  resposta de grave (pausa da fila do projeto + relatório).
```

old:
```
| **Leve** | F3, F4, F5, F6, F7, F10, F11, F12 | Registra no JSONL, emite relatório, **avisa e resolve no processo**; **reincidência escala para a resposta de grave** |
```
new:
```
| **Leve** | F3, F4, F5, F6, F7, F10, F11, F12 | Registra no JSONL, emite relatório, **avisa e aponta** (o Gerente cobra e corrige o Gestor no processo); **reincidência escala para a resposta de grave** |
```

old:
```
- **Gerente:** recebe o que o Fiscal escalar; não discute a pausa; escala ao DEV via MegaMan.
- **Gestor:** corrige o que for do projeto dele; não manda no Fiscal.
```
new:
```
- **Gerente:** recebe o que o Fiscal escalar; não discute a pausa; escala ao DEV via MegaMan;
  cobra e corrige o Gestor quando ele faz algo de errado (inclusive violação leve apontada pelo
  Fiscal); não mede nem absolve.
- **Gestor:** corrige o que for do projeto dele, cobrado e corrigido pelo Gerente quando erra; não
  manda no Fiscal.
```

### 3.8 `C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md` (este bloco já inclui a cadência do Item 4)

old:
```
9. **Fiscal:** violação grave pausa a fila do projeto; leve avisa e resolve no processo
   (reincidência escala). O JSONL é append-only e escrito só por scripts; agente só lê; o Gerente
   não edita o JSONL.
```
new:
```
9. **Fiscal:** mede e aponta (não absolve nem corrige Gestor); violação grave pausa a fila do
   projeto; leve avisa e aponta, e o Gerente cobra e corrige o Gestor para regularizar no processo
   (reincidência escala). O Fiscal roda a cada 3 disparos do Gerente (gatilho por volume, contador
   de disparos), não só a cada 24 h; no futuro pode evoluir para também a cada 24 h. O JSONL é
   append-only e escrito só por scripts; agente só lê; o Gerente não edita o JSONL.
```

---

## Item 4 — Cadência do Fiscal (3 disparos do Gerente; futuro: também 24 h)

Decisão do DEV em 19/12/2026 20:34: o Fiscal roda **a cada 3 disparos do Gerente** (gatilho por volume, contador de disparos), não só a cada 24 h; no futuro pode evoluir para também rodar a cada 24 h. Só registrar nas docs (não mexer nos scripts).

### 4.1 `C:\MarlonScripts\2.3 - Fiscal\DOCS\DESENHO.md`

old:
```
## O que a Fase 0 implementa (e o que esta ordem NÃO faz)
```
new:
```
## Cadência da auditoria (decisão do DEV, 19/12/2026 20:34)

O Fiscal roda **a cada 3 disparos do Gerente** — gatilho por volume, contador de disparos —,
não só a cada 24 h. No futuro pode evoluir para também rodar a cada 24 h. O gatilho de volume
está implementado no despachante (o 3º `despacho` desde o último veredito chama `fiscal.py
auditar --auto`; ver `FASE-0.md`); o agendamento por cron do lado do Hermes segue pendente.

## O que a Fase 0 implementa (e o que esta ordem NÃO faz)
```

old:
```
- o agendamento da auditoria (cron) do lado do Hermes;
```
new:
```
- o agendamento da auditoria (cron) do lado do Hermes (a cadência de volume — a cada 3 disparos
  do Gerente — está registrada acima e no `FASE-0.md`);
```

### 4.2 `C:\MarlonScripts\2.3 - Fiscal\README.md`

old:
```
- o agendamento da auditoria (cron) do lado do Hermes;
```
new:
```
- o agendamento da auditoria (cron) do lado do Hermes — **cadência** (decisão do DEV, 19/12/2026
  20:34): o Fiscal roda a cada 3 disparos do Gerente (gatilho por volume, contador de disparos),
  não só a cada 24 h; no futuro pode evoluir para também a cada 24 h;
```

### 4.3 `C:\MarlonScripts\2.3 - Fiscal\DOCS\FASE-0.md`

old:
```
- `--auto` só roda se devido: ≥ 3 `despacho` com `ator:"gerente"` desde o último `veredito`,
  ou `fechamento` posterior ao último `veredito`, ou nunca houve `veredito`; caso contrário imprime
  `auditoria_nao_devida` e sai 0 sem gravar linha.
```
new:
```
- `--auto` só roda se devido: ≥ 3 `despacho` com `ator:"gerente"` desde o último `veredito`,
  ou `fechamento` posterior ao último `veredito`, ou nunca houve `veredito`; caso contrário imprime
  `auditoria_nao_devida` e sai 0 sem gravar linha. **Cadência (decisão do DEV, 19/12/2026 20:34):**
  o Fiscal roda a cada 3 disparos do Gerente (gatilho por volume, contador de disparos), não só a
  cada 24 h; no futuro pode evoluir para também a cada 24 h.
```

### 4.4 `C:\MarlonScripts\2.1 - Industries Flow\README.md`

old:
```
Pendente: o agendamento da auditoria (lado do Hermes) e as checagens da casa fora do
`DOCS\FASE-0.md` do Fiscal. O mapa estático de cargos e pastas continua em `MAPA.md`; lista
nominal de projetos e donos continua em `C:\MarlonScripts\2-Gestor\DOCS\07-GESTORES.md` e
`C:\MarlonScripts\2-Gestor\DOCS\02-PROJETOS.md`.
```
new:
```
Pendente: o agendamento da auditoria (lado do Hermes) — cadência decidida pelo DEV em
19/12/2026 20:34: o Fiscal roda a cada 3 disparos do Gerente (gatilho por volume, contador de
disparos), não só a cada 24 h; no futuro pode evoluir para também a cada 24 h — e as checagens
da casa fora do `DOCS\FASE-0.md` do Fiscal. O mapa estático de cargos e pastas continua em
`MAPA.md`; lista nominal de projetos e donos continua em `C:\MarlonScripts\2-Gestor\DOCS\07-GESTORES.md` e
`C:\MarlonScripts\2-Gestor\DOCS\02-PROJETOS.md`.
```

---

## Não tocar (proibições)

- **Não editar** `2.3 - Fiscal\log\industries-flow.jsonl` (o Gerente comitou; o MegaMan fecha depois), `2.3 - Fiscal\relatorios\`, `2.3 - Fiscal\scripts\*`, `2.3 - Fiscal\DOCS\CHECAGENS-F1-F14.md`, `2.3 - Fiscal\DOCS\JSONL.md`.
- **Não tocar** em `briefs/` (exceto leitura), `cache/`, `.env`, `config.yaml`, `state.db`, segredos, site Tech Finder, outros projetos, `2.2 - Gerentes`, nem em arquivos dos perfis Hermes além do `SOUL.md` do `fiscal` (Item 1).
- Nada de segredos; não ler nem imprimir `.env`/`config.yaml`.
- **Não implementar Fase 0**; nenhuma mudança de script.
- Git: `git add` **por caminho explícito**; proibido `git add -A`, `git add .`, `commit -a`, `--amend` em commit alheio, `rebase`, `push --force`. **Não fazer push** (só o Gerente faz o push do `2-Gestor`; `2.3 - Fiscal` e `2.1 - Industries Flow` não têm remoto).
- Se algum bloco `old` não casar com o arquivo, **pare e reporte** (não reescreva o arquivo inteiro).
- Se a escrita do SOUL (Item 1) for bloqueada por gate/permissão, pare só esse item e reporte a mensagem exata (não contorne).

## Commits (um por repo, depois de todas as edições daquele repo)

Identidade do OpenCode em todos: `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>` (use `git -c user.name="OPENCODE-WORKSPACE" -c user.email="opencode-workspace@2gestor.local" commit ...`). Trailer literal **`Ordem: IF-20261221-002`** em todo commit (segundo `-m`).

1. `C:\MarlonScripts\2-Gestor` — `git add AGENTS.md "Definições Oficiais Manuais/Dos GERENTES.md" DOCS/08-GERENTE/REGRAS.md DOCS/07-GESTORES.md DOCS/01-PROTOCOLO.md DOCS/06-PERGUNTAS.md` · mensagem: `docs: cobranca do Gerente sobre o Gestor (leve do fiscal) e AGENTS.md Q-053 (push sempre)` · trailer `Ordem: IF-20261221-002`.
2. `C:\MarlonScripts\2.3 - Fiscal` — `git add DOCS/REGRAS.md DOCS/DESENHO.md DOCS/FASE-0.md README.md` · mensagem: `Fiscal: cobranca do Gerente sobre o Gestor e cadencia a cada 3 disparos` · trailer `Ordem: IF-20261221-002`.
3. `C:\MarlonScripts\2.1 - Industries Flow` — `git add README.md REGRAS.md` · mensagem: `Industries Flow: cobranca do Gerente e cadencia do Fiscal (3 disparos)` · trailer `Ordem: IF-20261221-002`.

Não commitar o `SOUL.md` (fora de repo). Não commitar mais nada.

## Critério de aceite (rodar e colar a saída crua no retorno)

1. `git -C <cada repo> status --short` (esperado: vazio; em 2-Gestor só o `?? cache/scratch/` pré-existente) e `git -C <cada repo> log -1 --format="%H %an <%ae> %s"` + `git log -1 --stat` mostrando exatamente os arquivos do commit.
2. `grep -n "cobra e corrige o Gestor"` em `Dos GERENTES.md`, `DOCS/08-GERENTE/REGRAS.md`, `DOCS/07-GESTORES.md`, `DOCS/01-PROTOCOLO.md` e `AGENTS.md`; `grep -n "mede e aponta"` nos mesmos + `2.3 - Fiscal\DOCS\REGRAS.md`; `grep -n "a cada 3 disparos do Gerente"` em `2.3 - Fiscal` (DESENHO/README/FASE-0) e `2.1 - Industries Flow` (README/REGRAS); `grep -n "Em repo de projeto, com remoto"` em `AGENTS.md`.
3. `sha256sum` e `cat` do `C:\Users\Marlon\AppData\Local\hermes\profiles\fiscal\SOUL.md` (mostrar o conteúdo; não é segredo) — ou a mensagem exata do gate, se bloqueou.
4. `git -C <cada repo> log base..HEAD --format="%h %an <%ae> %s"` e a contagem de trailers: `git log base..HEAD --format=%b | grep -c "^Ordem: IF-20261221-002$"` igual ao número de commits do intervalo.

## Contrato de retorno

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo`, com `Onde está registrado: <briefs/2026-12-21-if-20261221-002-regras-soul-agents-cobranca-cadencia.md>` e a saída crua do critério de aceite. Se algo ficou bloqueado, diga exatamente o quê e o texto literal do erro.
