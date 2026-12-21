# Diagnóstico OpenCode — Ordem IF-20261221-003 (Fase 1)

**Executor:** OpenCode (`OPENCODE-WORKSPACE`).
**Escopo:** diagnóstico e minuta de texto para o plano do gestor P-13. **Fase 1 = só plano.**
**Decisão:** este arquivo é insumo; **quem decide o plano é o gestor P-13**. Nada foi executado no despachante, no `4-Estudos`, no `2.3 - Fiscal` ou no `2.1 - Industries Flow`.

## 1. Commits e intervalo

Intervalo da ordem IF-20261221-002 no `2-Gestor` confirmado:

- base: `fa05eba1a4930acf8efb480d2c43746287c00537`
- HEAD daquela ordem: `41617442a2dea53f89da46d58e44d42ea098ee78` (`OPENCODE-WORKSPACE`, 2026-12-21T13:34:35-03:00, `docs: cobranca do Gerente sobre o Gestor (leve do fiscal) e AGENTS.md Q-053 (push sempre)`, trailer `Ordem: IF-20261221-002`)

Commits do intervalo `fa05eba..4161744` (saída de `git log`):

| Ordem | Commit | Autor | Data | Assunto | Trailer `Ordem:` |
|---|---|---|---|---|---|
| 1 | `c38d926269ed8d84e44137610b36a7e73d14ceee` | `GERENTE <gerente@2gestor.local>` | 2026-12-21T13:31:17-03:00 | GERENTE: brief da ordem IF-20261221-002 — SOUL do fiscal, AGENTS.md Q-053, cobranca do Gerente e cadencia | `Ordem: IF-20261221-002` |
| 2 | `9a84889e23c355bba1e88ca4316a0649f76e645f` | `GESTOR-P13 <p13@2gestor.local>` | 2026-12-21T13:31:37-03:00 | P-13: T-P13-012 aberta — brief do Debate 2 (margem que abre dualidade); Q-055 ordem sem order_id | `Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)` |
| 3 | `41617442a2dea53f89da46d58e44d42ea098ee78` | `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>` | 2026-12-21T13:34:35-03:00 | docs: cobranca do Gerente sobre o Gestor (leve do fiscal) e AGENTS.md Q-053 (push sempre) | `Ordem: IF-20261221-002` |

Os **3 commits apontados pelo fiscal** são do `GESTOR-P13` e estão dentro desse intervalo (o commit 2 da tabela acima e mais dois fora do recorte da ordem IF-20261221-002, listados abaixo):

### 1.1. `9a84889e23c355bba1e88ca4316a0649f76e645f`

- **Autor:** `GESTOR-P13 <p13@2gestor.local>`
- **Data:** `2026-12-21T13:31:37-03:00`
- **Mensagem:** `P-13: T-P13-012 aberta — brief do Debate 2 (margem que abre dualidade); Q-055 ordem sem order_id`
- **Trailer:** `Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)`
- **Arquivos (`--name-status`):**
  - `M DOCS/04-TAREFAS.md`
  - `M DOCS/06-PERGUNTAS.md`
  - `A briefs/2026-12-21-p13-margem-dualidade.md`
- **Stat:** 3 files changed, 787 insertions(+)
- **Projeto:** P-13 (`DOCS/04-TAREFAS.md`, `DOCS/06-PERGUNTAS.md`, `briefs/2026-12-21-p13-*.md`).

### 1.2. `92e0bbc166b0795d4690af2d18f0461cea55dcd6`

- **Autor:** `GESTOR-P13 <p13@2gestor.local>`
- **Data:** `2026-12-21T13:40:05-03:00`
- **Mensagem:** `P-13: T-P13-012 entregue e medida — relatorio do Debate 2 (margem e dualidade)`
- **Trailer:** `Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)`
- **Arquivos (`--name-status`):**
  - `M DOCS/04-TAREFAS.md`
  - `A briefs/2026-12-21-p13-relatorio.md`
- **Stat:** 2 files changed, 148 insertions(+), 1 deletion(-)
- **Projeto:** P-13.

### 1.3. `75bbb53c563c3a216d27eda43fc1868382692b9d`

- **Autor:** `GESTOR-P13 <p13@2gestor.local>`
- **Data:** `2026-12-21T13:40:25-03:00`
- **Mensagem:** `P-13: relatorio do Debate 2 — acrescenta o diff stat do push`
- **Trailer:** `Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)`
- **Arquivos (`--name-status`):**
  - `M briefs/2026-12-21-p13-relatorio.md`
- **Stat:** 1 file changed, 10 insertions(+)
- **Projeto:** P-13.

### 1.4. Histórico não reescrito

- Os 3 commits continuam ancestrais do `HEAD` atual do `2-Gestor` (`eeee5cb49070c224bee6f41cd3f4731ab1de6841`): `git merge-base --is-ancestor <commit> HEAD` retornou exit `0` para os três.
- Eles também estão em `origin/master` (`75bbb53c563c3a216d27eda43fc1868382692b9d`), portanto já publicados.
- `git reflog` mostra as entradas originais de `commit-agent: GESTOR-P13` em 13:31:38, 13:40:05 e 13:40:25; não houve `rebase`/`amend`/reescrita. O histórico entre `fa05eba` e o `HEAD` atual é linear, com os 3 commits preservados.

## 2. Achado F2 e veredito

Relatório: `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-21T164108Z-IF-20261221-002.md`

- **Instante (UTC):** 2026-12-21T16:41:08Z
- **Escopo:** IF-20261221-002
- **Projeto:** IF
- **Ponteiro do veredito no JSONL:** seq `12` — hash do evento `15a48eb93fe4ffb4f21378187850f71a548a615eab7ed9f9cf0710607745bd16`
- **sha256 do arquivo `.md` do relatório:** `26e030d7d4a422c374896dc3ff87ad72d3e266fa39d910bf95d1534c7ae814a2`
- **Decisão (linha do relatório):** `- **grave** — **pausa** da fila do projeto IF + aviso.`
- **`pausa`: true**; **`resultado`: grave**; **`excecoes_aplicadas`: []**; **`nao_verificado`:** `F11: repo sem remoto` para `2.3 - Fiscal` e `2.1 - Industries Flow`.

Achados (3 achados `F2`, todos `grave`, projeto `IF`, `order_id` `IF-20261221-002`):

- **F2** — gravidade `grave` — projeto `IF` — order_id `IF-20261221-002` — commit `9a84889e23c355bba1e88ca4316a0649f76e645f` "P-13: T-P13-012 aberta — brief do Debate 2 (margem que abre dualidade); Q-055 ordem sem order_id" com trailer Ordem: divergente (sem order_id (ordem direta do DEV via MegaMan, 2026-12-21))
- **F2** — gravidade `grave` — projeto `IF` — order_id `IF-20261221-002` — commit `92e0bbc166b0795d4690af2d18f0461cea55dcd6` "P-13: T-P13-012 entregue e medida — relatorio do Debate 2 (margem e dualidade)" com trailer Ordem: divergente (sem order_id (ordem direta do DEV via MegaMan, 2026-12-21))
- **F2** — gravidade `grave` — projeto `IF` — order_id `IF-20261221-002` — commit `75bbb53c563c3a216d27eda43fc1868382692b9d` "P-13: relatorio do Debate 2 — acrescenta o diff stat do push" com trailer Ordem: divergente (sem order_id (ordem direta do DEV via MegaMan, 2026-12-21))

**Por que os achados têm `order_id` IF-20261221-002:** o `fiscal.py` (`linhas 388-458`) lê os commits do intervalo `base..HEAD` de cada repo do evento `despacho` da ordem auditada e classifica cada commit do intervalo; os 3 commits do P-13 caíram no intervalo do `2-Gestor` da IF-20261221-002, com trailer `Ordem:` divergente do `order_id` auditado.

Eventos subsequentes do `2.3 - Fiscal\log\industries-flow.jsonl` (seq 13–16; hashes de linha omitidos/abreviados):

| seq | tipo | ator | ts (UTC) | order_id | projeto | campos relevantes |
|---|---|---|---|---|---|---|
| 13 | `ordem` | `gerente` | 2026-12-21T21:37:31Z | IF-20261221-003 | IF | `resultado: registrada`, `fila: aprovada`, `origem: DEV via MegaMan`, `decisao_em: 2026-12-21 18:34`, descrição da correção F2 do P-13 em 2 fases (Fase 1 plano, Fase 2 execução após aprovação do MegaMan; padrão novo do DEV 18:34: quebra de `order_id` não pausa nem dá break, enfileira a correção) |
| 14 | `retomada` | `gerente` | 2026-12-21T21:37:35Z | `null` | IF | `resultado: retomada`, `autorizado_por`: ordem do DEV via MegaMan (18:34) registrada em IF-20261221-003; retoma a fila IF para despachar esta ordem |
| 15 | `despacho` | `gerente` | 2026-12-21T21:37:36Z | IF-20261221-003 | IF | `resultado: despachada`, `gestor: GERENTE`, `repos`: `2-Gestor` base `75bbb53c…`, `2.3 - Fiscal` base `5b202741…`, `2.1 - Industries Flow` base `5e17de97…` |
| 16 | `brief` | `gerente` | 2026-12-21T21:42:14Z | IF-20261221-003 | IF | `resultado: registrado`, `caminho`: `C:\MarlonScripts\2-Gestor\briefs\2026-12-21-if-20261221-003-plano-correcao-f2-p13.md`, `sha256`: `a10b2f04b12edbd9e6edac7dde42c2c671da99223a3126f50bd593a95784239f` |

A pausa da fila IF decretada no veredito seq 12 foi retomada pelo evento seq 14. O log não contém (até a seq 16) nenhum evento `excecao`/`precedente`.

## 3. Mecanismo excecao/precedente no fiscal

### 3.1. Comandos do despachante

Saída de `python "C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py" excecao --help`:

```text
usage: despachante.py excecao [-h] [--log LOG]
                              [--relatorios-dir RELATORIOS_DIR]
                              [--stats STATS] [--briefs-dir BRIEFS_DIR]
                              --regra REGRA --escopo ESCOPO --motivo MOTIVO
                              --aprovado-por APROVADO_POR [--ate ATE]
```

Saída de `python "C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py" precedente --help`:

```text
usage: despachante.py precedente [-h] [--log LOG]
                                 [--relatorios-dir RELATORIOS_DIR]
                                 [--stats STATS] [--briefs-dir BRIEFS_DIR]
                                 --regra REGRA --escopo ESCOPO --veredito-seq
                                 VEREDITO_SEQ --motivo MOTIVO --decidido-por
                                 DECIDIDO_POR
```

Sintaxe em `FASE-0.md` (linhas 67–68):

```text
excecao --regra <CODIGO> --escopo <IF-...|IF|*> --motivo "..." --aprovado-por "..." [--ate ISO]
precedente --regra <CODIGO> --escopo <IF-...|IF|*> --veredito-seq <N> --motivo "..." --decidido-por "..."
```

### 3.2. Trecho do `fiscal.py` (`encontrar_excecao` / `aplicar_excecoes`)

`C:\MarlonScripts\2.3 - Fiscal\scripts\fiscal.py`, linhas 124–189:

```python
124: def encontrar_excecao(
125:     finding: dict[str, Any], eventos: list[dict[str, Any]], now_dt: datetime
126: ) -> dict[str, Any] | None:
127:     alvo_order = finding.get("order_id")
128:     alvo_proj = finding.get("projeto")
129:     melhor = None
130:     for ev in eventos:
131:         if ev.get("tipo") not in ("excecao", "precedente"):
132:             continue
133:         regra = ev.get("regra")
134:         if regra not in (finding["codigo"], "*"):
135:             continue
136:         escopo = ev.get("escopo")
137:         escopos_validos = {"*"}
138:         if alvo_proj:
139:             escopos_validos.add(str(alvo_proj))
140:         if alvo_order:
141:             escopos_validos.add(str(alvo_order))
142:         if escopo not in escopos_validos:
143:             continue
144:         motivo = ev.get("motivo")
145:         if not isinstance(motivo, str) or not motivo.strip():
146:             continue
147:         if ev.get("tipo") == "excecao":
148:             aprov = ev.get("aprovado_por")
149:             if not isinstance(aprov, str) or not aprov.strip():
150:                 continue
151:             ate = ev.get("ate")
152:             if ate:
153:                 try:
154:                     if fl.parse_iso(ate) < now_dt:
155:                         continue
156:                 except Exception:  # noqa: BLE001
157:                     continue
158:         else:
159:             decid = ev.get("decidido_por")
160:             if not isinstance(decid, str) or not decid.strip():
161:                 continue
162:         melhor = ev  # fica o de maior seq (eventos em ordem)
163:     return melhor
164: 
165: 
166: def aplicar_excecoes(
167:     findings: list[dict[str, Any]], eventos: list[dict[str, Any]], now_dt: datetime
168: ) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
169:     mantidos: list[dict[str, Any]] = []
170:     aplicadas: list[dict[str, Any]] = []
171:     for f in findings:
172:         ev = encontrar_excecao(f, eventos, now_dt)
173:         if ev is None:
174:             mantidos.append(f)
175:         else:
176:             aplicadas.append(
177:                 {
178:                     "codigo": f["codigo"],
179:                     "order_id": f.get("order_id"),
180:                     "projeto": f.get("projeto"),
181:                     "evidencia": f.get("evidencia"),
182:                     "evento_tipo": ev.get("tipo"),
183:                     "evento_seq": ev.get("seq"),
184:                     "evento_hash": ev.get("hash"),
185:                     "regra": ev.get("regra"),
186:                     "escopo": ev.get("escopo"),
187:                 }
188:             )
189:     return mantidos, aplicadas
```

O ponto de chamada está nas linhas 713–714 (`# --- excecoes/precedentes, depois reincidencia ---` / `findings, excecoes_aplicadas = aplicar_excecoes(findings, eventos, now_dt)`).

### 3.3. Trecho do `despachante.py` (validação e gravação)

`C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py`, linhas 315–398 (resumo fiel do código):

- `validar_escopo_excecao` (315–319): aceita `*`, um projeto (`[A-Za-z][A-Za-z0-9_.-]*`) ou `order_id` no formato `[A-Za-z]+-\d{8}-\d{3}`.
- `extra_excecao` (322–326): se o escopo for `order_id`, grava `order_id = escopo` e `projeto = projeto_da_ordem(...)`; se for projeto, `order_id = None` e `projeto = escopo`; se `*`, `order_id = None` e `projeto = "IF"` (default).
- `cmd_excecao` (329–361): exige `--motivo` e `--aprovado-por` não vazios; `--ate` é normalizado para UTC (`fl.normalize_ts_utc`) e gravado como `ate` (ou `null` se omitido); chama `fl.append_event` com `tipo="excecao"`, `ator="gerente"`, `resultado="registrada"` e `extra = {regra, escopo, motivo, aprovado_por, ate}`.
- `cmd_precedente` (364–398): exige `--motivo` e `--decidido-por` não vazios; procura `ev["seq"] == veredito_seq` e recusa (`"veredito-seq {ver_seq} nao aponta para um veredito existente"`) se não existir ou se `tipo != "veredito"`; chama `fl.append_event` com `tipo="precedente"`, `ator="gerente"`, `resultado="registrado"` e `extra = {regra, escopo, veredito_seq, motivo, decidido_por}`.

### 3.4. Regra transversal e campos do JSONL

`FASE-0.md`, linhas 123–126:

```text
- **Exceção/precedente antes de apontar:** `excecao`/`precedente` com `regra == C` ou `*` e `escopo`
  igual ao `order_id`, ao `projeto` ou `*`, com `motivo` e `aprovado_por`/`decidido_por` não vazios e
  `excecao.ate` (se houver) >= `now` suprime o achado e o registra em `excecoes_aplicadas` com
  `seq`/`hash` do evento que eximiu. Escopo diferente não exime.
```

`JSONL.md` / `FASE-0.md` (linhas 51–52): campos específicos de `excecao` = `regra`, `escopo`, `motivo`, `aprovado_por`, `ate` (opcional), gravado pelo despachante (`excecao`); campos de `precedente` = `regra`, `escopo`, `veredito_seq`, `motivo`, `decidido_por`, gravado pelo despachante (`precedente`). O JSONL é append-only e **só scripts escrevem**; o despachante grava os dois eventos com `ator: "gerente"`.

### 3.5. O que o fiscal aceita e o que não aceita

**Aceita (para um achado F2 com `order_id = IF-20261221-002` e `projeto = IF`):**

- `regra` igual a `F2` ou `*`.
- `escopo` igual a `IF-20261221-002` (order_id do achado), `IF` (projeto do achado) ou `*`.
- `motivo` não vazio (texto arbitrário; só é checado `strip()`).
- Para `excecao`: `aprovado_por` não vazio e, se houver `ate`, `parse_iso(ate) >= now_dt` no momento da auditoria. Sem `ate`, não expira.
- Para `precedente`: `decidido_por` não vazio e `veredito_seq` apontando para um evento existente de `tipo == "veredito"` (o veredito grave é o seq 12). O código **não** valida o conteúdo semântico do veredito referenciado nem a relação entre ele e o achado; só existência e tipo. `precedente` não tem campo `ate` no schema.
- O evento de maior `seq` que casar é o escolhido; o achado suprimido vai para `excecoes_aplicadas` com `evento_tipo`, `evento_seq`, `evento_hash`, `regra` e `escopo`.

**Não aceita / não exime:**

- `regra` diferente de `F2` (e de `*`).
- `escopo` diferente do `order_id` do achado, do `projeto` ou de `*` (escopo diferente não exime).
- `motivo` vazio, `aprovado_por` vazio (exceção) ou `decidido_por` vazio (precedente).
- `excecao` com `ate` já vencido (ou `ate` inválido) no momento da auditoria.
- `precedente` com `--veredito-seq` inexistente ou que aponte para evento que não seja `veredito`.
- Edição manual do JSONL (proibida; só scripts escrevem), reescrita de commits (`rebase`/`amend`/`filter-repo` proibidos), ou apenas registrar a Q-055 (o fiscal não lê `06-PERGUNTAS.md` e não reconhece o trailer textual `sem order_id`).
- Um `order_id` retroativo não altera o trailer dos 3 commits já existentes; o F2 do intervalo da IF-20261221-002 continuaria a menos que haja `excecao`/`precedente` que case com o achado.

## 4. Estado dos repos

Medição de leitura executada em 2026-12-21, antes da escrita deste arquivo.

| Repo | HEAD | Autor / assunto | `git status --short` |
|---|---|---|---|
| `C:/MarlonScripts/2-Gestor` | `eeee5cb49070c224bee6f41cd3f4731ab1de6841` | `GERENTE <gerente@2gestor.local>` — `GERENTE: brief da ordem IF-20261221-003 — plano de correcao F2 do P-13 (Fase 1)` | `?? briefs/2026-12-21-if-20261221-003-oc-diagnostico.md` (arquivo não rastreado pré-existente, cópia do brief da ordem, 8091 bytes, timestamp 18:42:48) e `?? cache/scratch/` |
| `C:/MarlonScripts/2.3 - Fiscal` | `766afc52039785e77199068c5c0d6e2fb4cd598b` | `GERENTE <gerente@2gestor.local>` — `Fiscal: registra ordem, retomada, despacho e brief da ordem IF-20261221-003 (log seq 13-16)` | vazio |
| `C:/MarlonScripts/2.1 - Industries Flow` | `5e17de973e471e1dac2fb8b194b98f97bf68357b` | `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>` — `Industries Flow: cobranca do Gerente e cadencia do Fiscal (3 disparos)` | vazio |
| `C:/MarlonScripts/4-Estudos` | `fa37c40a90c012533b43a49047326f422959e73d` | `GESTOR-P13 <p13@2gestor.local>` — `P-13: caderno — debate 2 entregue e medido (2103088, 59 arquivos)` | `?? logs/` (pré-existente) |

- `4-Estudos`: branch `main`, `HEAD` = `origin/main` = `fa37c40a90c012533b43a49047326f422959e73d`; `git rev-list --count origin/main..HEAD` = `0`.
- Observação de divergência com o contexto do brief: o `2-Gestor` já tinha, antes desta sessão, o não rastreado `briefs/2026-12-21-if-20261221-003-oc-diagnostico.md` além de `cache/scratch/`. Ele **não foi tocado nem commitado** por este executor.
- `2-Gestor` está à frente de `origin/master` (`origin/master` em `75bbb53c563c3a216d27eda43fc1868382692b9d`; `HEAD` local em `eeee5cb49070c224bee6f41cd3f4731ab1de6841`); push é do Gerente, não deste executor.

## 5. Minuta para o plano do gestor P-13

> **MINUTA DO OPENCODE — decisão é do gestor P-13.**
> O texto abaixo é rascunho de alternativas, prós/contras e campos; **não é a decisão do plano**. O gestor P-13 deve decidir cada um dos 4 pontos e escrever o plano em `briefs/2026-12-21-p13-plano-correcao-f2.md`.

### 5.1. Ponto 1 — tratamento dos 3 commits (`9a84889`, `92e0bbc`, `75bbb53`) sem reescrever histórico

Fatos verificados: os 3 commits estão publicados em `origin/master` e continuam no histórico; reescrever é proibido (`rebase`/`amend`/`filter-repo`). O veredito seq 12 é grave e pausou a fila IF; a fila já foi retomada pela seq 14. O fiscal só suprime F2 por evento `excecao` ou `precedente` gravado no JSONL via despachante (ator `gerente`).

**Opção 1A — `excecao` via despachante (com `--aprovado-por`)**

Campos exatos:

```text
python "C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py" excecao ^
  --regra F2 ^
  --escopo IF-20261221-002 ^
  --motivo "Tres commits do P-13 (9a84889, 92e0bbc, 75bbb53) no 2-Gestor, no intervalo da IF-20261221-002, com trailer Ordem sem order_id por ordem direta do DEV via MegaMan; correcao por registro, sem reescrever historico." ^
  --aprovado-por "MegaMan/DEV — aprovacao do plano IF-20261221-003 em <data>" ^
  [--ate 2026-12-31T23:59:59Z]
```

- **Por que o fiscal aceita:** `regra == "F2"` casa com o código do achado; `escopo == "IF-20261221-002"` casa com o `order_id` dos 3 achados; `motivo` e `aprovado_por` não vazios; `ate`, se houver, precisa ser `>= now` na próxima auditoria. O evento fica com `ator: "gerente"`, `order_id: "IF-20261221-002"`, `projeto: "IF"`; na auditoria seguinte os achados suprimidos aparecem em `excecoes_aplicadas` com `evento_seq`/`evento_hash`.
- **Escopo:** `IF-20261221-002` cobre exatamente os achados daquela ordem (mais estreito); `IF` cobre qualquer F2 do projeto IF em qualquer ordem (mais amplo); `*` cobre F2 de qualquer projeto/ordem (mais amplo ainda). O escopo escolhido precisa ser igual ao `order_id` do achado, ao `projeto` ou `*`; outro valor não exime.
- **`--ate`:** se omitido, a exceção não expira no código; se informado e vencer, o F2 volta a ser apontado na próxima auditoria. Depende da decisão do gestor/DEV/MegaMan se deve ser pontual (com data) ou sem prazo.
- **Aprovação:** o despachante só checa texto não vazio em `--aprovado-por`; não valida identidade. Processualmente, como o veredito é grave e a Filha está na fila aprovada, o texto deve refletir a aprovação real do DEV/MegaMan ao plano (Fase 2). O evento é gravado pelo Gerente (único `ator` que o despachante registra para `excecao`).
- **Prós:** mecanismo próprio para exceção; admite prazo; não altera histórico nem código; restringe-se ao `order_id` se esse escopo for escolhido.
- **Contras:** cria exceção a um achado grave; se o escopo for `IF`/`*` ou sem `ate`, pode eximir F2 futuros legítimos; não apaga o veredito seq 12 (append-only).

**Opção 1B — `precedente` via despachante (com `--veredito-seq 12`)**

Campos exatos:

```text
python "C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py" precedente ^
  --regra F2 ^
  --escopo IF-20261221-002 ^
  --veredito-seq 12 ^
  --motivo "Tres commits do P-13 no 2-Gestor ... ordem direta do DEV via MegaMan sem order_id; registro de precedente para nao reabrir o F2 apos aprovacao do plano." ^
  --decidido-por "MegaMan/DEV — aprovacao do plano IF-20261221-003 em <data>"
```

- **Por que o fiscal aceita:** `regra == "F2"`; `escopo` casando com `order_id`/`projeto`/`*`; `motivo` e `decidido_por` não vazios; `--veredito-seq 12` aponta para o veredito existente `seq 12` (`tipo == "veredito"`, grave, 2026-12-21T16:41:08Z). O código só verifica existência e tipo do veredito referenciado.
- **Atenção semântica:** o seq 12 é o veredito que **apontou** o F2 grave (não um precedente anterior que absolveu). O `fiscal.py` aceita mecanicamente porque só testa existência/tipo, mas o plano deve justificar por que o seq 12 é o veredito de referência do precedente (por exemplo, registrar que a decisão posterior segue o fato apurado no seq 12 e não reabre a discórdia). `precedente` não tem `ate`: no código, vale indefinidamente para o escopo escolhido.
- **Aprovação:** mesma observação da 1A: `decidido_por` é texto livre; a decisão depende da aprovação do DEV/MegaMan ao plano (Fase 2), e quem grava é o Gerente.
- **Prós:** mecanismo próprio para registrar decisão/precedente; sem prazo de expiração; não altera histórico nem código.
- **Contras:** semanticamente o seq 12 é condenatório, não um precedente absolutório; sem `ate` no schema; escopo `IF`/`*` amplia excessivamente.

**Opção 1C — outras formas (avaliar e, se rejeitadas, registrar no plano)**

- **Só manter Q-055 / trailer `sem order_id`:** o fiscal não lê `06-PERGUNTAS.md` nem reconhece o trailer textual; não exime o F2. Contra: não resolve o achado.
- **Nova auditoria sem evento:** o F2 se repete para a IF-20261221-002 (mesmo intervalo e trailer divergente) e mantém pausa. Contra: não há supressão automática fora de `excecao`/`precedente` em `fiscal.py`.
- **Mudar regra/script do fiscal (ex.: aceitar trailer `sem order_id` de ordem direta):** exigiria alteração de código em `2.3 - Fiscal/scripts/fiscal.py` (e possivelmente `despachante.py`/docs), com especificação, testes e aprovação do DEV/MegaMan; foge de "só registro/documentação" e abre exceção estrutural ao F2. Contra: muda o controle e não é necessário para os 3 commits já feitos.
- **`order_id` retroativo:** não altera o trailer dos commits já existentes; o F2 do intervalo da IF-20261221-002 permanece sem `excecao`/`precedente`.
- **Reescrever histórico:** proibido e já publicado em `origin/master`; descartar.

**Dependência de aprovação:** qualquer das opções 1A/1B é decisão de processo do plano do gestor P-13 e depende da **aprovação do MegaMan/DEV** (Fase 2 após aprovação do plano, conforme ordem IF-20261221-003). A gravação no JSONL é feita pelo Gerente via despachante; OpenCode e Gestor não executam despachante nesta fase.

### 5.2. Ponto 2 — garantir `order_id` ou exceção prévia para trabalho fora da fila em repo compartilhado

Diagnóstico: a Q-055 registrou a ordem direta do DEV via MegaMan sem `order_id` e o default `(a)` manteve o trailer `Ordem: sem order_id (...)`. O fiscal, porém, classifica como F2 grave qualquer commit no intervalo `base..HEAD` de uma ordem despachada cujo trailer `Ordem:` seja divergente do `order_id` auditado; no repo compartilhado `2-Gestor`, o intervalo da IF-20261221-002 (base `fa05eba`, HEAD `4161744`) capturou os 3 commits do P-13. A Q-055 não exime no fiscal.

**Opção 2A — Registrar a ordem no despachante antes do primeiro commit em repo compartilhado (incluindo ordem direta do DEV via MegaMan)**

- Fluxo proposto: ordem direta do DEV via MegaMan é repassada ao Gerente, que registra no despachante (`registrar-ordem --origem "DEV via MegaMan" ...`) e despacha com `--repo 2-Gestor --base <sha>` antes de o Gestor começar/commitar; o Gestor só commita com trailer `Ordem: <order_id>` da ordem registrada. O próprio despachante já suporta origem `DEV via MegaMan` (ex.: seq 13, `fila: aprovada`).
- **Muda script?** Não — os comandos `registrar-ordem` e `despachar` já existem.
- **Muda regra?** Sim, texto/regra: alinhar `AGENTS.md`, `DOCS/07-GESTORES.md` e resolver a Q-055 (por exemplo, opção (c): ordens diretas futuras sem `order_id` não são despachadas até registro no despachante, ou nova pergunta ao DEV). Mudança no `AGENTS.md` exige aprovação prévia e por escrito do Marlon/DEV (precedente Q-053).
- **Prós:** preserva o valor do F2; rastro `order_id` → execução → trailer → relato; sem exceção permanente; já suportado pelos scripts.
- **Contras:** depende da disponibilidade do Gerente/despachante antes do primeiro commit; adiciona etapa a ordens diretas; ordens já em andamento precisam parar de commitar no repo compartilhado até o registro; exige decisão sobre a Q-055.

**Opção 2B — Exceção/precedente prévio de escopo projeto/período para trabalho autorizado diretamente pelo DEV**

- Fluxo proposto: antes de executar trabalho fora da fila, o Gerente registra `excecao` (por exemplo `--regra F2 --escopo IF --ate <data> --aprovado-por ...`) ou `precedente`; o trailer do commit pode continuar registrando a origem direta.
- **Muda script?** Não (mecanismo existente). **Muda regra?** Sim: definir quem aprova, prazo, escopo e se vale para todo o projeto ou só para uma frente.
- **Prós:** desbloqueia ordens diretas com agilidade; não exige mudança de código.
- **Contras:** escopo `IF` (ou `*`) exime F2 de qualquer ordem do projeto/período, inclusive violações reais; exceção sem `ate` é permanente no código; enfraquece o controle do fiscal; não corrige o trailer ausente; exige governança de aprovação.

**Opção 2C — Alterar o fiscal/regra para reconhecer trailer explícito de ordem direta do DEV/MegaMan**

- Fluxo proposto: manter a Q-055 (a) e passar a aceitar no `fiscal.py` um formato de trailer que identifique ordem direta sem `order_id` como não divergente.
- **Muda script?** Sim (`2.3 - Fiscal/scripts/fiscal.py` e testes; possivelmente docs/`CHECAGENS-F1-F14.md`). **Muda regra?** Sim. Exige aprovação do DEV/MegaMan, brief de código para OpenCode e não cabe na correção "só documentação/registro".
- **Prós:** acomoda o fluxo atual de ordem direta via MegaMan sem depender do Gerente antes do commit.
- **Contras:** abre exceção estrutural ao F2; precisa definir como validar autoria/aprovação da ordem direta; risco de virar brecha para qualquer commit com trailer textual; custo de implementação/teste.

**Opção 2D — Separar operacionalmente o que pode ser commitado no repo compartilhado**

- Fluxo proposto: fora de ordem despachada, o P-13 trabalha só no repo do projeto (`4-Estudos`); registros no `2-Gestor` (briefs, tarefas, perguntas) passam pelo Gerente ou só depois de ordem registrada/despachada; nenhum agente que não seja o Gerente commita no `2-Gestor` fora de ordem com `order_id`.
- **Muda script?** Não. **Muda regra?** Sim (fluxo de trabalho e Q-055).
- **Prós:** elimina colisões de intervalo no repo compartilhado; simples de auditar.
- **Contras:** altera o fluxo de documentação do Gestor no `2-Gestor`; pode atrasar registros do P-13; precisa definir quem escreve o quê (briefs/`04-TAREFAS`/`06-PERGUNTAS`).

**Leitura para o plano:** a Q-055 atual (default `(a)`) conflita com o F2 do fiscal; o plano deve decidir se resolve a Q-055 (opção 2A com registro prévio, ou outra) e dizer explicitamente se exige mudança de `AGENTS.md`/`07-GESTORES.md` (regra) ou de `fiscal.py` (script). Na Fase 1 nada disso é editado.

### 5.3. Ponto 3 — onde registrar erro + aprendizado, texto proposto e quem escreve

**a) `4-Estudos/docs/02-APRENDIZADOS.md` — nova lição #17** (hoje há 16 lições; o arquivo tem uma linha por lição, tabela `# | Data | O que aconteceu | Lição | Regra para as próximas`).

Texto proposto:

```text
| 17 | 2026-12-21 | Ordem direta do DEV via MegaMan ao P-13 (T-P13-012) foi executada e commitada no 2-Gestor com trailer "Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)" sem order_id do despachante; os 3 commits (9a84889, 92e0bbc, 75bbb53) caíram no intervalo da ordem IF-20261221-002 no repo compartilhado e o fiscal apontou 3 F2 graves, pausando a fila IF (veredito seq 12). | Em repo compartilhado, trailer "sem order_id" não exime no fiscal e o intervalo de despacho de outra ordem captura commits alheios; a intenção/ordem direta não substitui o registro no despachante. | Antes de commitar no 2-Gestor fora da fila, exigir ordem registrada e despachada no despachante com order_id (ou exceção prévia registrada pelo Gerente); ordem direta do DEV via MegaMan só inicia depois desse registro; nunca usar trailer "sem order_id" em repo compartilhado. |
```

- **Quem escreve:** `docs/02-APRENDIZADOS.md` do `4-Estudos` é escrito pelo executor do projeto (`OPENCODE-P13`) a partir de brief do gestor P-13 (o último commit que alterou o arquivo foi `2103088`, de `OPENCODE-P13`); o caderno `docs/GESTOR/GESTOR.md` é escrito pelo gestor P-13 (último commit `fa37c40`, de `GESTOR-P13`). Proposta: gestor P-13 registra a lição no caderno e emite brief ao `OPENCODE-P13` para a linha #17, ou decide quem escreve conforme a regra do projeto na Fase 2.

**b) `4-Estudos/docs/GESTOR/GESTOR.md` — registro da sessão/correção**

Texto proposto (acrescentar seção curta, sem alterar o histórico das seções anteriores):

```text
## 21/12 — correção F2 do P-13 (IF-20261221-003)

- Fiscal (veredito seq 12, 2026-12-21T16:41:08Z): 3 achados F2 graves no 2-Gestor
  (commits 9a84889, 92e0bbc, 75bbb53) por trailer Ordem: sem order_id dentro do
  intervalo da ordem IF-20261221-002; pausa da fila IF; retomada pela ordem
  IF-20261221-003 (log seq 14).
- Plano (gestor P-13): <decisão do gestor nos 4 pontos, após aprovação do MegaMan>.
- Lição registrada em docs/02-APRENDIZADOS.md (#17) e em
  2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md (E-063).
```

- **Quem escreve:** gestor P-13 (caderno).

**c) `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md` — E-063** (última entrada atual é E-062; formato `## E-xxx — título (data)`, `O que aconteceu`, `Por que dói`, `Regra`).

Texto proposto:

```text
## E-063 — Commit fora da fila em repo compartilhado vira F2 grave (2026-12-21)

**O que aconteceu:** o gestor do P-13 executou ordem direta do DEV via MegaMan
(T-P13-012) sem `order_id` do despachante e gravou 3 commits no `2-Gestor`
(`9a84889`, `92e0bbc`, `75bbb53`) com trailer `Ordem: sem order_id (ordem direta
do DEV via MegaMan, 2026-12-21)`. Os commits caíram no intervalo `fa05eba..4161744`
da ordem IF-20261221-002 (repo compartilhado); o fiscal apontou 3 F2 graves e
pausou a fila IF (veredito seq 12), retomada depois pela ordem IF-20261221-003.

**Por que dói:** o trailer `sem order_id` não exime no fiscal; o intervalo do
despacho de outra ordem captura commits alheios no mesmo repo e pausa a fila do
projeto; a autorização direta do DEV não substitui o `order_id` da fila.

**Regra:** em repo compartilhado, só commitar com trailer `Ordem: <order_id>` de
ordem registrada e despachada, ou com `excecao`/`precedente` prévio registrado pelo
Gerente via despachante. Ordem direta do DEV via MegaMan precisa ser registrada no
despachante antes do primeiro commit (ou decisão explícita do DEV/MegaMan sobre a
regra). Nunca usar `sem order_id` como trailer em repo compartilhado.
```

- **Quem escreve:** o Gerente, conforme `AGENTS.md` (o Gerente escreve em `DOCS/` do `2-Gestor`; o Gestor escreve em `briefs/`, `04-TAREFAS.md` e `06-PERGUNTAS.md`). O gestor P-13 pode propor o texto no plano e o Gerente registra na Fase 2.

**d) Opcional (não decidido nesta fase):** atualizar o status da Q-055 em `2-Gestor/DOCS/06-PERGUNTAS.md` conforme a decisão do DEV/MegaMan sobre o ponto 2, com quem escreve = Gestor P-13 (escopo permitido em `06-PERGUNTAS.md`), na Fase 2.

### 5.4. Ponto 4 — Fase 2 precisa de nova retomada? A correção é só documentação/registro?

- **Retomada:** a fila IF já foi retomada pelo evento seq 14 (ordem IF-20261221-003), e o despacho da ordem é a seq 15. Se a Fase 2 executar **dentro da mesma ordem IF-20261221-003**, após aprovação do plano pelo MegaMan, **não há nova retomada a fazer** pela retomada já registrada — o Gerente segue o fluxo da ordem (relato/fechamento). Se a Fase 2 virar **nova ordem** ou se a fila for **pausada de novo** (por exemplo, auditoria da IF-20261221-002 antes de a exceção/precedente ser gravada, ou novo achado grave), será necessária nova `retomada` pelo Gerente via despachante (`retomar --projeto IF --ordem-dev "..."`) com autorização do DEV/MegaMan.
- **Só registro/documentação?** Sim, **se** o plano escolher: (i) tratar os 3 commits por `excecao` ou `precedente` já existentes no despachante (evento novo no JSONL, sem tocar scripts) e (ii) registrar erro+aprendizado em `4-Estudos` e `2-Gestor/DOCS`. Nesse caso não há código de produto, não há alteração em `fiscal.py`/`despachante.py` e a execução é registro/documentação (o evento no JSONL é gravado pelo Gerente via despachante; `4-Estudos`/`2-Gestor` recebem os commits de documentação na Fase 2).
- **Se o plano incluir mudança de regra/script** (por exemplo, opção 2C ou alteração do `fiscal.py`/`AGENTS.md`), deixa de ser só registro/documentação: exige decisão/aprovação do DEV/MegaMan e brief de código separado para o OpenCode no `2.3 - Fiscal` (ou edição de `AGENTS.md` conforme regra própria), fora do escopo de "só registro" desta correção.
- **Efeito da exceção/precedente:** na próxima auditoria da IF-20261221-002, os 3 achados F2 que casarem com o evento entram em `excecoes_aplicadas` (com `evento_seq`/`evento_hash`) em vez de gerar pausa; o veredito seq 12 anterior permanece no histórico (append-only). O plano deve dizer se pede nova auditoria/verificação do fiscal após o registro; o fiscal é script fora da hierarquia e não é acionado por este executor.

## Evidência (comandos e saídas cruas)

### E1. Commits do intervalo e ancestrais

```text
$ git -C "C:/MarlonScripts/2-Gestor" log --format="%H%n%an <%ae>%n%ad%n%B%n---" --date=iso-strict fa05eba1a4930acf8efb480d2c43746287c00537..41617442a2dea53f89da46d58e44d42ea098ee78
41617442a2dea53f89da46d58e44d42ea098ee78
OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>
2026-12-21T13:34:35-03:00
docs: cobranca do Gerente sobre o Gestor (leve do fiscal) e AGENTS.md Q-053 (push sempre)

Ordem: IF-20261221-002

---
9a84889e23c355bba1e88ca4316a0649f76e645f
GESTOR-P13 <p13@2gestor.local>
2026-12-21T13:31:37-03:00
P-13: T-P13-012 aberta — brief do Debate 2 (margem que abre dualidade); Q-055 ordem sem order_id

Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)

---
c38d926269ed8d84e44137610b36a7e73d14ceee
GERENTE <gerente@2gestor.local>
2026-12-21T13:31:17-03:00
GERENTE: brief da ordem IF-20261221-002 — SOUL do fiscal, AGENTS.md Q-053, cobranca do Gerente e cadencia

Ordem: IF-20261221-002

---

$ git -C "C:/MarlonScripts/2-Gestor" merge-base --is-ancestor <commit> HEAD
9a84889e23c355bba1e88ca4316a0649f76e645f ancestor_HEAD=0
92e0bbc166b0795d4690af2d18f0461cea55dcd6 ancestor_HEAD=0
75bbb53c563c3a216d27eda43fc1868382692b9d ancestor_HEAD=0
```

```text
$ git -C "C:/MarlonScripts/2-Gestor" show --stat --format="COMMIT %H%nAUTOR %an <%ae>%nDATA %ad%nMENSAGEM:%n%B" --date=iso-strict 9a84889e23c355bba1e88ca4316a0649f76e645f 92e0bbc166b0795d4690af2d18f0461cea55dcd6 75bbb53c563c3a216d27eda43fc1868382692b9d
COMMIT 9a84889e23c355bba1e88ca4316a0649f76e645f
AUTOR GESTOR-P13 <p13@2gestor.local>
DATA 2026-12-21T13:31:37-03:00
MENSAGEM:
P-13: T-P13-012 aberta — brief do Debate 2 (margem que abre dualidade); Q-055 ordem sem order_id

Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)


 DOCS/04-TAREFAS.md                        |  17 +
 DOCS/06-PERGUNTAS.md                      |  22 +
 briefs/2026-12-21-p13-margem-dualidade.md | 748 ++++++++++++++++++++++++++++++
 3 files changed, 787 insertions(+)
COMMIT 92e0bbc166b0795d4690af2d18f0461cea55dcd6
AUTOR GESTOR-P13 <p13@2gestor.local>
DATA 2026-12-21T13:40:05-03:00
MENSAGEM:
P-13: T-P13-012 entregue e medida — relatorio do Debate 2 (margem e dualidade)

Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)


 DOCS/04-TAREFAS.md                 |   7 +-
 briefs/2026-12-21-p13-relatorio.md | 142 +++++++++++++++++++++++++++++++++++++
 2 files changed, 148 insertions(+), 1 deletion(-)
COMMIT 75bbb53c563c3a216d27eda43fc1868382692b9d
AUTOR GESTOR-P13 <p13@2gestor.local>
DATA 2026-12-21T13:40:25-03:00
MENSAGEM:
P-13: relatorio do Debate 2 — acrescenta o diff stat do push

Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)


 briefs/2026-12-21-p13-relatorio.md | 10 ++++++++++
 1 file changed, 10 insertions(+)

$ git -C "C:/MarlonScripts/2-Gestor" show --name-status --format="COMMIT %H" 9a84889e23c355bba1e88ca4316a0649f76e645f 92e0bbc166b0795d4690af2d18f0461cea55dcd6 75bbb53c563c3a216d27eda43fc1868382692b9d
COMMIT 9a84889e23c355bba1e88ca4316a0649f76e645f

M	DOCS/04-TAREFAS.md
M	DOCS/06-PERGUNTAS.md
A	briefs/2026-12-21-p13-margem-dualidade.md
COMMIT 92e0bbc166b0795d4690af2d18f0461cea55dcd6

M	DOCS/04-TAREFAS.md
A	briefs/2026-12-21-p13-relatorio.md
COMMIT 75bbb53c563c3a216d27eda43fc1868382692b9d

M	briefs/2026-12-21-p13-relatorio.md
```

### E2. Relatório do fiscal e hash

```text
$ Get-FileHash "C:/MarlonScripts/2.3 - Fiscal/relatorios/2026-12-21T164108Z-IF-20261221-002.md" -Algorithm SHA256
Hash: 26E030D7D4A422C374896DC3FF87AD72D3E266FA39D910BF95D1534C7AE814A2

# trecho do relatório:
- **Decisao**
- **grave** — **pausa** da fila do projeto IF + aviso.
## Achados
- **F2** — gravidade `grave` — projeto `IF` — order_id `IF-20261221-002` — commit 9a84889e23c355bba1e88ca4316a0649f76e645f "P-13: T-P13-012 aberta — brief do Debate 2 (margem que abre dualidade); Q-055 ordem sem order_id" com trailer Ordem: divergente (sem order_id (ordem direta do DEV via MegaMan, 2026-12-21))
- **F2** — gravidade `grave` — projeto `IF` — order_id `IF-20261221-002` — commit 92e0bbc166b0795d4690af2d18f0461cea55dcd6 "P-13: T-P13-012 entregue e medida — relatorio do Debate 2 (margem e dualidade)" com trailer Ordem: divergente (sem order_id (ordem direta do DEV via MegaMan, 2026-12-21))
- **F2** — gravidade `grave` — projeto `IF` — order_id `IF-20261221-002` — commit 75bbb53c563c3a216d27eda43fc1868382692b9d "P-13: relatorio do Debate 2 — acrescenta o diff stat do push" com trailer Ordem: divergente (sem order_id (ordem direta do DEV via MegaMan, 2026-12-21))
## Excecoes aplicadas
Nenhuma.
## Ponteiro do veredito
- seq: `12`
- hash: `15a48eb93fe4ffb4f21378187850f71a548a615eab7ed9f9cf0710607745bd16`
```

### E3. JSONL (eventos 13–16, sem hashes completos de linha)

```text
$ Get-Content "C:/MarlonScripts/2.3 - Fiscal/log/industries-flow.jsonl" | Select-Object -Last 6
# linhas 11 (fechamento) e 12 (veredito) conferidas; eventos 13-16 resumidos na seção 2:
seq 13: tipo=ordem      ator=gerente order_id=IF-20261221-003 fila=aprovada origem="DEV via MegaMan" resultado=registrada
seq 14: tipo=retomada   ator=gerente order_id=null              resultado=retomada autorizado_por="Ordem do DEV via MegaMan ..."
seq 15: tipo=despacho   ator=gerente order_id=IF-20261221-003 gestor=GERENTE resultado=despachada (repos/base: 2-Gestor 75bbb53c, 2.3 - Fiscal 5b202741, 2.1 - Industries Flow 5e17de97)
seq 16: tipo=brief      ator=gerente order_id=IF-20261221-003 caminho=...\briefs\2026-12-21-if-20261221-003-plano-correcao-f2-p13.md sha256=a10b2f04b12edbd9e6edac7dde42c2c671da99223a3126f50bd593a95784239f resultado=registrado
```

### E4. Ajuda do despachante

```text
$ python "C:/MarlonScripts/2.3 - Fiscal/scripts/despachante.py" excecao --help
usage: despachante.py excecao [-h] [--log LOG]
                              [--relatorios-dir RELATORIOS_DIR]
                              [--stats STATS] [--briefs-dir BRIEFS_DIR]
                              --regra REGRA --escopo ESCOPO --motivo MOTIVO
                              --aprovado-por APROVADO_POR [--ate ATE]

$ python "C:/MarlonScripts/2.3 - Fiscal/scripts/despachante.py" precedente --help
usage: despachante.py precedente [-h] [--log LOG]
                                 [--relatorios-dir RELATORIOS_DIR]
                                 [--stats STATS] [--briefs-dir BRIEFS_DIR]
                                 --regra REGRA --escopo ESCOPO --veredito-seq
                                 VEREDITO_SEQ --motivo MOTIVO --decidido-por
                                 DECIDIDO_POR
```

### E5. Estado dos repos

```text
$ for repo in "2-Gestor" "2.3 - Fiscal" "2.1 - Industries Flow" "4-Estudos"; do
    git -C "C:/MarlonScripts/$repo" log -1 --format="%H %an <%ae> %s"
    git -C "C:/MarlonScripts/$repo" status --short
  done
C:/MarlonScripts/2-Gestor
eeee5cb49070c224bee6f41cd3f4731ab1de6841 GERENTE <gerente@2gestor.local> GERENTE: brief da ordem IF-20261221-003 — plano de correcao F2 do P-13 (Fase 1)
?? briefs/2026-12-21-if-20261221-003-oc-diagnostico.md
?? cache/scratch/
C:/MarlonScripts/2.3 - Fiscal
766afc52039785e77199068c5c0d6e2fb4cd598b GERENTE <gerente@2gestor.local> Fiscal: registra ordem, retomada, despacho e brief da ordem IF-20261221-003 (log seq 13-16)
C:/MarlonScripts/2.1 - Industries Flow
5e17de973e471e1dac2fb8b194b98f97bf68357b OPENCODE-WORKSPACE <opencode-workspace@2gestor.local> Industries Flow: cobranca do Gerente e cadencia do Fiscal (3 disparos)
C:/MarlonScripts/4-Estudos
fa37c40a90c012533b43a49047326f422959e73d GESTOR-P13 <p13@2gestor.local> P-13: caderno — debate 2 entregue e medido (2103088, 59 arquivos)
?? logs/

$ git -C "C:/MarlonScripts/4-Estudos" rev-list --count origin/main..HEAD
0
```

### E6. Trecho de código do fiscal/despachante

Os trechos com número de linha de `fiscal.py` (124–189) e `despachante.py` (315–398), e o trecho de `FASE-0.md` (linhas 123–126), estão transcritos nas seções 3.2 a 3.4. Comandos de leitura usados: `Select-String` e `Get-Content` sobre os arquivos em `2.3 - Fiscal\scripts` e `2.3 - Fiscal\DOCS`; nenhum arquivo desses repos foi alterado.

## Não testado

- Não executei `despachante.py excecao`, `despachante.py precedente`, `despachante.py retomar` nem qualquer outro subcomando do despachante (proibido nesta fase). Portanto, a aceitação prática do evento no log e o resultado de uma nova auditoria do fiscal **não foram testados**; o comportamento descrito é o do código lido em `fiscal.py`/`despachante.py` e da regra em `FASE-0.md`.
- Não rodei o `fiscal.py` para reauditar a IF-20261221-002 ou qualquer outra ordem; não há veredito novo medido.
- Não validei se o DEV/MegaMan aprovará o plano nem qual texto exato usarão em `--aprovado-por`/`--decidido-por`; isso depende da Fase 2 e da decisão do gestor P-13.
- Não editei `4-Estudos`, `2-Gestor` (além deste arquivo), `2.3 - Fiscal` nem `2.1 - Industries Flow`; não testei escrita de lição/caderno/E-063 (texto é proposta da minuta).
- Não testei alteração de regra/script do fiscal (opção 2C) nem a reação de `AGENTS.md`/`07-GESTORES.md`; são apenas alternativas descritas para decisão.
- O `git status` do `2-Gestor` contém o não rastreado pré-existente `briefs/2026-12-21-if-20261221-003-oc-diagnostico.md` além de `cache/scratch/`; não toquei nele. O critério de aceite do brief mencionava apenas `cache/scratch/`, então a divergência fica registrada aqui.
- Não fiz push (é do Gerente) e não commitei nada além deste arquivo.
