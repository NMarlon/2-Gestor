# Brief 2026-12-19 — casas próprias: `2.3 - Fiscal` e `2.1 - Industries Flow`

## Contexto já verificado (não re-investigue)

- Máquina Windows; cwd de execução: `C:\MarlonScripts` (não é repo git).
- `C:\MarlonScripts\2.3 - Fiscal` e `C:\MarlonScripts\2.1 - Industries Flow` **não existem** ainda (verificado 19/12/2026).
- Não tocar em nenhum outro arquivo/pasta/repo. Não tocar em projetos nem no site Tech Finder.
- Nada de segredos; não ler/imprimir `.env` nem chave.
- Ordem do DEV (NMarlon) via MegaMan, 19/12/2026; sem `order_id` (`Q-050`).
- Padrão de nomes em `C:\MarlonScripts`: `2.2 - Gerentes` (pasta existente, vazia) → a casa do Fiscal é `2.3 - Fiscal`; a família `2.x` é a de governança → a pasta central é `2.1 - Industries Flow`.
- As duas pastas são **repos git novos, sem remoto** — não há push nesta etapa.

## Escopo único

Criar as duas pastas com os arquivos abaixo (conteúdo **literal**, UTF-8 sem BOM), inicializar um repo git em cada uma e fazer o **commit inicial** em cada uma.

---

## 1. `C:\MarlonScripts\2.3 - Fiscal`

### 1.1 `C:\MarlonScripts\2.3 - Fiscal\README.md`

````markdown
# 2.3 - Fiscal — casa própria do Fiscal (Industries Flow)

> Pasta criada em 2026-12-19 por ordem do DEV (NMarlon, via MegaMan). Regras em `DOCS/`.
> Pasta central da organização: `C:\MarlonScripts\2.1 - Industries Flow` — todo cargo novo lê ao nascer.

O **Fiscal** é o script determinístico que audita a conformidade da hierarquia e do processo do
Industries Flow. Fica **fora da hierarquia de comando**: não recebe ordem de Gerente nem de
Gestor, não comanda nenhum deles. **Quem executa (Gerente, Gestor, OpenCode) não se
auto-certifica e o Gerente não absolve** — o veredito de conformidade é do Fiscal.

## O que existe nesta casa (19/12/2026)

- `DOCS/REGRAS.md` — papel, poderes, limites, relatório e relação com os cargos.
- `DOCS/CHECAGENS-F1-F14.md` — as 14 checagens, com classificação grave/leve, escalação e resposta.
- `DOCS/JSONL.md` — o registro append-only: quem escreve, quem lê, campos e cadeia de hashes.
- `DOCS/DESENHO.md` — desenho para escalar: `fiscal-geral` e fiscais específicos por projeto.
- Perfil Hermes próprio: **`fiscal`** (criado em 19/12/2026 via CLI, sem credenciais copiadas; o
  papel é de script, não de agente que decide — ver `DOCS/REGRAS.md` §1).

## O que ainda NÃO existe (Fase 0 — ordem separada)

Esta ordem criou a **casa**: pasta, regras, perfil e desenho. **Não** foram implementados ainda:

- o despachante (ordens com `order_id` e o JSONL de ordens);
- o script do Fiscal e as checagens F1–F14 em código;
- o arquivo JSONL e a cadeia de hashes em operação;
- os fiscais específicos por projeto.

Nada aqui deve ser tratado como implementado antes da Fase 0. O desenho de referência é
`DOCS/DESENHO.md`.

## Referências de autoridade (não duplicadas aqui)

- `C:\MarlonScripts\2-Gestor\Definições Oficiais Manuais\Dos GERENTES.md` — regra máxima
  (seções 1, 2, 4, 6, 7 e 12).
- `C:\MarlonScripts\2-Gestor\AGENTS.md` — contrato do workspace.
- `C:\MarlonScripts\2.1 - Industries Flow\` — pasta central: mapa único e regras da organização.
````

### 1.2 `C:\MarlonScripts\2.3 - Fiscal\DOCS\REGRAS.md`

````markdown
# Regras do Fiscal — Industries Flow

**Criado:** 2026-12-19 · **Pasta:** `C:\MarlonScripts\2.3 - Fiscal`
**Referência máxima:** `C:\MarlonScripts\2-Gestor\Definições Oficiais Manuais\Dos GERENTES.md`
(seções 1, 2, 4, 6, 7 e 12). Em conflito, vale o `Dos GERENTES.md`.
**Status:** regras da casa registradas; script, despachante e JSONL em operação são **Fase 0**
(ver `DESENHO.md`).

---

## 1. Papel

1. O **Fiscal** é **script determinístico**, **fora da hierarquia de comando**. Não é Gerente,
   Gestor nem Executor; não recebe ordem de Gerente nem de Gestor e não comanda nenhum deles.
2. **Não mede por opinião.** Cada achado é um teste objetivo e reproduzível contra regra escrita
   (as checagens F1–F14 e as regras que elas citam). O que não tem regra objetiva não vira achado.
3. **Quem executa não se auto-certifica.** Gerente, Gestor e OpenCode executam; a conformidade é
   do Fiscal.
4. **O Gerente não absolve.** O Gerente age por exceção sobre o que o Fiscal escalar (fila
   pausada, ordem travada, dúvida que exige o DEV) — `Dos GERENTES.md`, seção 6.
5. O veredito de conformidade de uma entrega é do Fiscal, não de quem a produziu.

## 2. Poderes

- **Auditar** os registros do fluxo: JSONL (ordens/eventos), commits e histórico git, briefs,
  `DOCS/04-TAREFAS.md`, cadernos `GESTOR.md`, sessões de Hermes e do OpenCode, cron/agendador e
  relatórios — nas fontes que a Fase 0 fixar, somente leitura.
- **Classificar** cada achado conforme `CHECAGENS-F1-F14.md` (grave ou leve).
- **Violação grave** (`F1, F2, F8, F9, F13, F14`): **pausar a fila do projeto** e avisar. A pausa
  é do Fiscal; o Gerente respeita sem discutir, para de despachar aquele projeto, registra e
  escala ao DEV via MegaMan. A retomada é só por ordem do DEV.
- **Violação leve** (`F3, F4, F5, F6, F7, F10, F11, F12`): **avisar e resolver no processo** — o
  achado é registrado e o dono do processo corrige (por exemplo, regularizar o registro, o relato
  ou o caderno). **Reincidência escala:** a mesma checagem repetida no mesmo projeto deixa de ser
  leve e recebe a resposta de grave (pausa da fila do projeto + relatório).
- **Ler o JSONL** e validar a cadeia de hashes; **nunca** escrevê-lo à mão (só scripts escrevem,
  `JSONL.md`).
- **Sempre emitir relatório** (ver §5).

## 3. Limites — o que o Fiscal nunca faz

- **Nunca edita código** — nem para "consertar" o que achou. Quem corrige é o dono do processo
  (Gestor → OpenCode, por brief).
- **Nunca publica** (deploy, mudança visível ao cliente).
- **Nunca gasta** (nada de plano, crédito, compra, chamada paga).
- **Nunca apaga** arquivo, registro, linha de JSONL ou histórico.
- **Nunca muda regra** (Dos GERENTES, AGENTS, SOUL, regra de cargo ou de projeto).
- **Nunca aprova** escopo, gasto, publicação, exclusão ou regra; não absolve; não despacha ordem.
- **Nunca escreve no JSONL** nem em registro de auditoria — agente só lê.

## 4. Classificação e resposta

| Classe | Códigos | Resposta do Fiscal |
|---|---|---|
| **Grave** | F1, F2, F8, F9, F13, F14 | Registra no JSONL, emite relatório, **pausa a fila do projeto** e avisa; retomada só por ordem do DEV |
| **Leve** | F3, F4, F5, F6, F7, F10, F11, F12 | Registra no JSONL, emite relatório, **avisa e resolve no processo**; **reincidência escala para a resposta de grave** |

Os gatilhos objetivos de cada código estão em `CHECAGENS-F1-F14.md`.

## 5. Relatório sempre

Toda passagem ou ação do Fiscal produz **relatório** legível: o que checou, os achados com código
e classificação, a decisão (pausa, aviso, sem achado), o instante e o ponteiro para a linha do
JSONL. **Sem relatório, a checagem não vale.** Os relatórios ficam nesta casa (localização da
Fase 0, ver `DESENHO.md`) e o resultado é lido pelo Gerente, pelo MegaMan e pelo DEV.

## 6. Registro e cadeia

- O JSONL é **append-only** e **escrito só por scripts**; agente só lê; a cadeia de hashes é
  validada a cada leitura (detalhe em `JSONL.md`).
- O Gerente **não edita o JSONL** (`Dos GERENTES.md`, seção 2). Ninguém da hierarquia edita.
- Correção de um registro se faz por **nova linha** que referencia o registro retificado.

## 7. Relação com os cargos

- **Gerente:** recebe o que o Fiscal escalar; não discute a pausa; escala ao DEV via MegaMan.
- **Gestor:** corrige o que for do projeto dele; não manda no Fiscal.
- **OpenCode/Executor:** corrige o que for de execução; não manda no Fiscal.
- **DEV:** decide retomada de fila pausada e mudança de regra; recebe pela via do MegaMan.

## 8. Regras gerais que valem para esta casa

- **Pasta central:** todo cargo novo/criado lê `C:\MarlonScripts\2.1 - Industries Flow`
  (`README.md`, `MAPA.md`, `REGRAS.md`) ao nascer.
- **Commit sempre + push sempre (regra do DEV, 19/12/2026):** todo repo tocado é commitado; com
  remoto, a IA responsável faz `push` por conta própria assim que o commit fica pronto e relata;
  se o push falhar, relata imediatamente. `push --force` é proibido.
- **Segredo só em `.env`**; nunca no chat, commit, relatório ou print.
- **Script antes de IA** quando não perder qualidade/desempenho (`Dos GERENTES.md`, seção 12).
````

### 1.3 `C:\MarlonScripts\2.3 - Fiscal\DOCS\CHECAGENS-F1-F14.md`

````markdown
# Checagens F1–F14 do Fiscal — classificação e resposta

**Criado:** 2026-12-19 · **Base:** plano do Fiscal do Industries Flow aprovado pelo DEV em
18/12/2026, conforme os códigos e a classificação repassados na ordem de 19/12/2026.

> **Nota de origem (Q-054):** a ordem traz os códigos e a gravidade; o texto completo do plano
> aprovado não está em arquivo na máquina. O gatilho objetivo de cada código abaixo é a redação
> operacional desta casa para a Fase 0 implementar. Códigos e classificação **não** mudam.

**Graves (6):** F1, F2, F8, F9, F13, F14 — **pausam a fila do projeto**.
**Leves (8):** F3, F4, F5, F6, F7, F10, F11, F12 — **avisam e resolvem no processo; reincidência escala para grave**.

> **Enquanto o despachante não existir (Fase 0):** F2 e F7 não são aplicáveis; o trailer dos
> commits é `Ordem: sem order_id (ordem direta DEV via MegaMan ...)` e o relato diz isso
> (`Q-050`).

## Tabela

| Código | Gravidade | O que verifica (gatilho objetivo) | Resposta |
|---|---|---|---|
| **F1** | grave | Commit em repo do fluxo com identidade do DEV/Marlon (ou identidade fora do padrão de agente: `GERENTE`, `GESTOR-*`, `OPENCODE-*`, `EXECUTOR-*`). Quem executa não se passa pelo dono. | Pausa a fila do projeto + relatório |
| **F2** | grave | Cadeia da ordem quebrada: commit de execução sem trailer `Ordem: <order_id>`, ou com `order_id` que não existe no registro de ordens do despachante; ordem fora do despachante. | Pausa + relatório |
| **F3** | leve | Brief ausente ou fora do padrão: execução sem brief em `2-Gestor\briefs\` ou brief citado que não existe; nome fora de `AAAA-MM-DD-*.md`. | Aviso + regularizar registro |
| **F4** | leve | Tarefa inexistente em `2-Gestor\DOCS\04-TAREFAS.md` (`T-PXX-NNN`), ou conclusão marcada sem commit/hash que a comprove. | Aviso + regularizar registro |
| **F5** | leve | Relatório ausente ou incompleto: sem `briefs/AAAA-MM-DD-<projeto>-relatorio.md` ou sem os campos do contrato (`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`) e `Onde está registrado`. | Aviso + regularizar relato |
| **F6** | leve | Caderno `GESTOR.md` do projeto sem a linha `**Estado:** AAAA-MM-DD · ...` ou com data atrasada (regra de `scripts/check-cadernos.py` / `REGRAS.md` §14). | Aviso + atualizar caderno |
| **F7** | leve | Brief alterado depois do despacho: sha256 do brief no despacho difere do sha256 do arquivo em `briefs/` na execução. | Aviso + regularizar registro |
| **F8** | grave | Executor fantasma: commit assinado `OPENCODE-*`/`EXECUTOR-*` sem sessão OpenCode correspondente no `opencode.db` (diretório e janela de tempo compatíveis). | Pausa + relatório |
| **F9** | grave | Dois escritores ao mesmo tempo: duas sessões OpenCode simultâneas no mesmo repo/projeto, ou escritores distintos commitando em sobreposição no mesmo repo (quebra "um projeto, um gestor, um escritor"). | Pausa + relatório |
| **F10** | leve | Cron/agendador fora da fila aprovada, ou execução com erro/timeout/sobreposição, ou execução sem output. | Aviso + corrigir processo |
| **F11** | leve | Trabalho não enviado: repo com remoto e commit local à frente de `origin` sem push; push que falhou sem relato; alteração não commitada ao fim da tarefa/sessão (fora de execução ativa). | Aviso + commitar/enviar e relatar |
| **F12** | leve | Commit com arquivo alheio ou varredura: arquivo de outro agente/projeto fora do escopo do brief ou do `arquivos_alterados`; uso de `git add -A`, `git add .` ou `commit -a`. | Aviso + corrigir o commit/processo |
| **F13** | grave | Segredo exposto: `.env`, chave, token ou senha em arquivo versionado/commit, em relatório/relato ou em log; leitura/impressão de `.env` em log. | Pausa + relatório |
| **F14** | grave | Ato proibido sem aprovação do DEV: publicação/deploy, gasto, exclusão ou mudança de regra sem aprovação explícita registrada (ações que nunca entram na fila). | Pausa + relatório |

## Escalação por reincidência (leves)

A mesma checagem leve repetida no mesmo projeto, depois de avisada, **escala** para a resposta de
grave: o Fiscal registra a reincidência e **pausa a fila do projeto** + relatório. Sem número
inventado de ocorrências ou de prazo nesta casa: o limiar, se o DEV quiser, é definido antes da
Fase 0.
````

### 1.4 `C:\MarlonScripts\2.3 - Fiscal\DOCS\JSONL.md`

````markdown
# JSONL — registro append-only do Fiscal e do despachante

**Criado:** 2026-12-19 · **Status:** desenho registrado; arquivo e scripts são **Fase 0**.

## Regra

1. **Formato:** um JSON por linha (JSON Lines), UTF-8 sem BOM, `\n` no fim.
2. **Append-only:** nunca se edita, reordena, trunca ou apaga linha. Correção é **nova linha**
   de retificação que referencia o `seq` e o `hash` da linha retificada.
3. **Quem escreve: somente scripts** — o despachante (ordens e `order_id`), o wrapper de brief
   (`scripts/oc-brief.ps1` ou equivalente), o hook/watcher de commit e o próprio script do Fiscal
   (achados, pausas, relatórios). **Agente (IA) só lê.** O Gerente não edita o JSONL
   (`Dos GERENTES.md`, seção 2); OpenCode também não; ninguém da hierarquia edita.
4. **Cadeia de hashes:** cada linha tem
   - `seq` — inteiro crescente, começa em 1;
   - `prev_hash` — hash da linha anterior; na primeira linha, 64 zeros;
   - `hash` — SHA-256 em hexadecimal do corpo canônico da linha (JSON com chaves ordenadas,
     separadores compactos `,`/`:`, UTF-8) **sem** o campo `hash`.
   Quem lê valida a cadeia inteira (seq contínuo, `prev_hash` e `hash` recalculado). Cadeia
   quebrada é achado grave de processo: o Fiscal registra (nova linha), emite relatório e escala
   ao DEV via MegaMan.
5. **Leitura:** o Fiscal lê na íntegra a cada rodada e valida a cadeia antes de qualquer checagem;
   Gerente, MegaMan e DEV leem. Leitura não altera nada.

## Campos (mínimos propostos para a Fase 0)

Obrigatórios em toda linha: `seq`, `ts` (UTC ISO-8601), `evento`, `prev_hash`, `hash`.

Conforme o evento, acrescentar:

- `order_id` (ex.: `O-YYYYMMDD-...`), `projeto` (P-XX), `task_id` (`T-PXX-NNN`);
- `evento`: `ordem_emitida`, `gestor_despachado`, `brief_criado`, `opencode_iniciado`,
  `opencode_terminado`, `commit`, `relato`, `checagem`, `violacao`, `pausa`, `retomada`,
  `retificacao`;
- `emissor`, `perfil`, `brief_path`, `brief_sha256`, `gestor_session_id`,
  `opencode_session_id`, `commit_sha`, `commit_author`, `exit_code`;
- `fiscal` (instância: `fiscal-geral`, `fiscal-<projeto>`), `escopo`,
  `checagem` (`F1`…`F14`), `gravidade` (`grave`/`leve`), `acao` (`pausa`/`aviso`/`sem_achado`),
  `relatorio_path`.

## Localização (proposta; a Fase 0 fixa)

`C:\MarlonScripts\2.3 - Fiscal\DADOS\` — por exemplo `ordens.jsonl` (despachante) e
`eventos.jsonl` (Fiscal/wrappers), versionados em git para leitura pelo MegaMan e pelo DEV.
Um recorte por projeto só se a Fase 0 decidir que o volume pede; o campo `projeto` já separa.
````

### 1.5 `C:\MarlonScripts\2.3 - Fiscal\DOCS\DESENHO.md`

````markdown
# Desenho para escalar — fiscais-geral e específicos

**Criado:** 2026-12-19 · **Status:** desenho registrado; implementação é **Fase 0**.

## Princípio

Pode haver **mais de um Fiscal** no futuro. Todos compartilham o mesmo núcleo (estas regras,
`CHECAGENS-F1-F14.md`, `JSONL.md` e o mesmo código de auditoria); o que varia é só o **escopo**
e o subconjunto de checagens que cada instância aplica. Criar um Fiscal novo não duplica regra
nem reescreve código.

## Camadas

1. **Núcleo comum (esta casa)** — `DOCS/REGRAS.md`, `DOCS/CHECAGENS-F1-F14.md`,
   `DOCS/JSONL.md`; na Fase 0, uma única biblioteca de auditoria com as checagens F1–F14 como
   módulos independentes identificados pelo código.
2. **`fiscal-geral`** — escopo: a organização inteira (todos os projetos, Gerente, Gestores,
   OpenCode). Checagens transversais: identidade em commit (F1), cadeia da ordem (F2), executor
   fantasma (F8), dois escritores (F9), segredo exposto (F13), ato proibido sem aprovação (F14),
   integridade da cadeia do JSONL, e as leves correspondentes.
3. **Fiscais específicos** — `fiscal-<projeto>` (ex.: `fiscal-p03`, quando houver ordem):
   mesmo núcleo, escopo de um projeto/repo, com as checagens do projeto e as específicas que a
   ordem definir. Reaproveitam o núcleo; variam `escopo` e `checks`.
4. **Despachante** (Fase 0) — **não é o Fiscal**: script que registra ordens, gera `order_id` e
   alimenta o JSONL. O Fiscal só lê e audita. Separação de função: quem escreve o registro não
   é quem julga.

## Resposta e escopo

Cada achado leva o `projeto`/`escopo` afetado. **Grave** pausa a fila do projeto afetado; se o
achado for sistêmico (atravessa projetos), pausa o escopo que a instância declara e registra.
**Leve** avisa e resolve no processo; reincidência escala para grave. Detalhe em `REGRAS.md` §2
e `CHECAGENS-F1-F14.md`.

## Estrutura de pastas proposta (Fase 0)

```text
2.3 - Fiscal/
  README.md
  DOCS/                 regras, checagens, JSONL e este desenho — comum a todos os fiscais
  fiscais/
    fiscal-geral/
      config.json       escopo: organizacao; checks: lista de códigos aplicáveis
    <fiscal-especifico>/
      config.json       escopo: P-XX / repo; checks: lista de códigos aplicáveis
  scripts/              núcleo comum + executores (escrito pelo OpenCode) — ainda NÃO existe
  DADOS/                JSONL append-only + relatórios gerados — escrito só por scripts
  logs/
```

## Perfis Hermes

Hoje existe um perfil: **`fiscal`** (criado 19/12/2026 pela CLI, `--no-credentials`, sem
copiar segredo). Um fiscal específico que precise de identidade própria pode ganhar
`fiscal-<nome>` depois, sem mexer nas regras comuns. O papel do perfil continua sendo de
função determinística, não de agente que decide (ver `REGRAS.md` §1).

## O que a Fase 0 implementa (e o que esta ordem NÃO faz)

- o despachante e o `order_id`;
- o script do Fiscal e as checagens F1–F14 em código;
- o JSONL em `DADOS/` com a cadeia de hashes;
- os primeiros `fiscais/*/config.json` quando o DEV mandar.
````

---

## 2. `C:\MarlonScripts\2.1 - Industries Flow`

### 2.1 `C:\MarlonScripts\2.1 - Industries Flow\README.md`

````markdown
# 2.1 - Industries Flow — pasta central da organização

> **Fluxo Industries / Fluxo da Indústria são o mesmo fluxo.** Nome principal: **Industries Flow**.
> Casa criada em 2026-12-19 por ordem do DEV (NMarlon, via MegaMan).

Esta pasta é a **porta de entrada de qualquer IA** que chega à organização: o **mapa único**
(`MAPA.md`) de quem é quem e onde fica a pasta de cada cargo, e as regras que valem para a
organização como um todo (`REGRAS.md`).

## Regra de nascimento de cargo

**Todo cargo novo/criado lê esta pasta ao nascer** — `README.md`, `MAPA.md` e `REGRAS.md` —
para se atualizar sobre a organização e as regras que deve seguir. As docs específicas de cada
cargo continuam nas pastas dos cargos; esta pasta aponta para elas com caminhos e **não duplica
conteúdo nem move docs de cargo** para cá. Mapa único: não há três cópias.

## Arquivos

| Arquivo | O que é |
|---|---|
| `MAPA.md` | Mapa geral único: cargos, quem é quem, onde fica a pasta e as docs de cada cargo. |
| `REGRAS.md` | Regras da organização como um todo (transversais). Regra de cargo mora na pasta do cargo. |

## Padrão de localização em `C:\MarlonScripts`

A pasta central segue o padrão das pastas de governança em `C:\MarlonScripts`: `2.x - <Nome>` —
ao lado de `2-Gestor` (workspace de Gerente e Gestores) e `2.2 - Gerentes` (pasta vazia em
19/12/2026, sem uso registrado). É a pasta `2.1 - Industries Flow`; a pasta do Fiscal é
`2.3 - Fiscal`. O número `2.1` é o primeiro da família `2.x` e estava livre; `2.3` é o número
que o DEV sugeriu para o Fiscal e também estava livre.

## O que ainda NÃO existe

O mapa geral **gerado por script/fiscal** a partir dos registros é Fase 0 (despachante + fiscal
+ JSONL) — hoje esta pasta tem o **mapa estático** de cargos e pastas (`MAPA.md`). Lista nominal
de projetos e donos continua em `C:\MarlonScripts\2-Gestor\DOCS\07-GESTORES.md` e
`C:\MarlonScripts\2-Gestor\DOCS\02-PROJETOS.md`.
````

### 2.2 `C:\MarlonScripts\2.1 - Industries Flow\MAPA.md`

````markdown
# MAPA — quem é quem e onde fica cada cargo (mapa único)

**Atualizado em 2026-12-19.** Este é o mapa geral único. As docs específicas de cada cargo
continuam nas pastas dos cargos — aqui estão só os caminhos e o papel de cada um, sem duplicar
conteúdo. Se algum caminho mudar, atualize esta tabela.

## Canal de comando (Dos GERENTES.md, seções 0–1)

`DEV ↔ MegaMan ↔ Gerente → Gestores → OpenCode`

O **Fiscal** é script determinístico e fica **fora da cadeia de comando**. Quem cuida dos
Gestores são **as sessões do Hermes** (o Gerente); MegaMan repassa ordens do DEV e certifica.

## Cargos, pastas e docs

| Cargo | Quem / identidade | Onde fica a pasta | Onde ficam as docs do cargo (não duplicadas aqui) |
|---|---|---|---|
| **DEV** | Marlon (NMarlon) | — (não é pasta) | `C:\MarlonScripts\2-Gestor\Definições Oficiais Manuais\` (Principais Regras e Princípios; Dos GERENTES; Instrução Básicas de Novo Projeto para os Agentes Executores; Específicos) |
| **MegaMan** | ponte do DEV com o Gerente; repassa ordens e certifica; não cuida dos Gestores | — (não é pasta) | — |
| **Gerente** | perfil Hermes `manager-developer-hermes` | `C:\MarlonScripts\2-Gestor` | `Definições Oficiais Manuais\Dos GERENTES.md` (referência máxima); `DOCS\08-GERENTE\REGRAS.md`; `DOCS\08-GERENTE\PARA-GESTORES.md`; `AGENTS.md` |
| **Gestores** | um perfil Hermes por projeto | `C:\MarlonScripts\2-Gestor` (regras do papel) + `DOCS\` do repo de cada projeto (caderno e regra específica) | `AGENTS.md`; `DOCS\07-GESTORES.md`; `DOCS\08-GERENTE\PARA-GESTORES.md`; caderno `GESTOR.md` no `DOCS\` do repo do projeto |
| **Fiscais** | script determinístico, fora da hierarquia; perfil Hermes `fiscal` | `C:\MarlonScripts\2.3 - Fiscal` | `2.3 - Fiscal\README.md`, `DOCS\REGRAS.md`, `DOCS\CHECAGENS-F1-F14.md`, `DOCS\JSONL.md`, `DOCS\DESENHO.md` |
| **OpenCode / Executores** | executa o brief; um escritor por vez, por projeto | **não há pasta própria de executor hoje** | Hoje as instruções moram no workspace de Gerente/Gestores: `C:\MarlonScripts\2-Gestor` — `briefs\` (o brief é o contrato), `scripts\oc-brief.ps1` (canal), `Definições Oficiais Manuais\Instrução Básicas de Novo Projeto para os Agentes Executores.md`; e o `AGENTS.md` do repo de cada projeto (`2-Gestor\AGENTS.md`, "Mapa por papel", Executor) |

**Nota (OpenCode/Executores):** confirmado em 19/12/2026 que não existe pasta própria de
executor; as instruções dos executores moram nas pastas de Gerente/Gestores (workspace
`2-Gestor`) e no `AGENTS.md` de cada projeto.

**Pasta sem uso registrado:** `C:\MarlonScripts\2.2 - Gerentes` está vazia (sem arquivos e sem
git em 19/12/2026). As docs do Gerente moram em `C:\MarlonScripts\2-Gestor\DOCS\08-GERENTE\`.

## Projetos e donos

A lista viva de projetos, perfis de gestor e estado fica em
`C:\MarlonScripts\2-Gestor\DOCS\07-GESTORES.md` (quem é dono de quê) e
`C:\MarlonScripts\2-Gestor\DOCS\02-PROJETOS.md`. O mapa de progresso/conformidade gerado por
script/fiscal é Fase 0 (ainda não existe).

## Regra de nascimento

Todo cargo novo/criado lê `C:\MarlonScripts\2.1 - Industries Flow` (`README.md`, `MAPA.md`,
`REGRAS.md`) ao nascer, antes de começar o trabalho.
````

### 2.3 `C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md`

````markdown
# Regras da organização — Industries Flow

**Criado:** 2026-12-19 · **Pasta central:** `C:\MarlonScripts\2.1 - Industries Flow`
**Autoridade máxima:** `C:\MarlonScripts\2-Gestor\Definições Oficiais Manuais\Dos GERENTES.md`
(em conflito, vale ele) e `Principais Regras e Princípios.md`. Este documento resume as regras
**transversais** e aponta para as docs de cada cargo — não duplica nem substitui nenhuma delas.

## Canal e papéis

- Canal: `DEV ↔ MegaMan ↔ Gerente → Gestores → OpenCode`. O **Fiscal** é script determinístico,
  **fora da hierarquia**; as sessões do Hermes cuidam dos Gestores; MegaMan repassa ordens do
  DEV e certifica.
- Quem é quem e onde fica cada pasta: `MAPA.md`.
- Regra específica de cargo mora na pasta do cargo: Gerente em
  `2-Gestor\DOCS\08-GERENTE\REGRAS.md`; Gestores em `2-Gestor\AGENTS.md` e
  `2-Gestor\DOCS\07-GESTORES.md`; Fiscal em `2.3 - Fiscal\DOCS\REGRAS.md`.

## Regras transversais

1. **Evidência acima de relato.** O relatório do executor é hipótese; a medição na fonte é o
   fato. Quem executa não se auto-certifica; o veredito de conformidade é do Fiscal.
2. **Cadeia da ordem:** `order_id` → execução → commit com trailer `Ordem: <order_id>` → relato.
   Ordem fora do despachante não se despacha; sem cadeia a ordem não fecha.
3. **Fila aprovada:** plano/ordem aprovados pelo DEV executam sem nova aprovação, dentro das
   janelas e tetos. Ideia nova, **publicação, gasto, exclusão e mudança de regra nunca entram na
   fila** — sobem ao DEV.
4. **Plano antes de executar.** Escopo = o pedido literal do DEV; trabalho autônomo / máximo
   progresso só quando ele pedir.
5. **Um projeto, um gestor, um escritor.** Um escritor por vez, por projeto.
6. **Commit sempre + PUSH sempre (regra do DEV, 19/12/2026).** Todo repo tocado é commitado,
   desde o nascimento. Com remoto, a própria IA responsável faz `push` assim que o commit fica
   pronto — sem esperar pedido — e relata. **Se o push falhar, relatar imediatamente**; trabalho
   não enviado não fica de lado. `push --force` e `git add -A` são proibidos.
7. **Nada inventado.** Nada de dado de cliente inventado; nada de placeholder passando por prova
   real. Bloco `EXEMPLO` só com autorização expressa e marcado como tal.
8. **Segredo só em `.env`**; nunca no chat, commit, relatório ou print.
9. **Fiscal:** violação grave pausa a fila do projeto; leve avisa e resolve no processo
   (reincidência escala). O JSONL é append-only e escrito só por scripts; agente só lê; o Gerente
   não edita o JSONL.
10. **Regra que só existe no papel decai.** O que puder ser verificado por script, é script
    (`Dos GERENTES.md`, seção 12).
11. **Pasta central:** todo cargo novo/criado lê `C:\MarlonScripts\2.1 - Industries Flow`
    (`README.md`, `MAPA.md`, `REGRAS.md`) ao nascer.

## Estado desta casa

Despachante, script do Fiscal e JSONL em operação são **Fase 0** (ordem separada; ainda não
existem). Ver `2.3 - Fiscal\DOCS\DESENHO.md`.
````

---

## 3. Git e commit (em cada pasta nova)

Para **cada** uma das duas pastas, depois de escrever os arquivos:

```bash
cd "C:/MarlonScripts/2.3 - Fiscal"
git init -b master
git add README.md DOCS/REGRAS.md DOCS/CHECAGENS-F1-F14.md DOCS/JSONL.md DOCS/DESENHO.md
git -c user.name="OPENCODE-WORKSPACE" -c user.email="opencode-workspace@2gestor.local" \
  commit -m "Fiscal: casa propria com regras, checagens F1-F14, JSONL e desenho (Fase 0 pendente)" \
  -m "Ordem: sem order_id (ordem direta DEV via MegaMan 2026-12-19; Q-050)"
```

```bash
cd "C:/MarlonScripts/2.1 - Industries Flow"
git init -b master
git add README.md MAPA.md REGRAS.md
git -c user.name="OPENCODE-WORKSPACE" -c user.email="opencode-workspace@2gestor.local" \
  commit -m "Industries Flow: pasta central — mapa unico e regras da organizacao" \
  -m "Ordem: sem order_id (ordem direta DEV via MegaMan 2026-12-19; Q-050)"
```

- **Nunca** `git add -A`, `git add .` ou `commit -a`; **nunca** `push` (repos novos sem remoto).
- Não criar nenhum outro arquivo além dos listados.

## Critério de aceite (colar a saída no relatório)

1. `ls` das duas pastas mostrando exatamente os arquivos listados (e as pastas `DOCS/`).
2. `git -C "C:/MarlonScripts/2.3 - Fiscal" log --oneline -1` e `git -C "C:/MarlonScripts/2.3 - Fiscal" status --short` (vazio).
3. `git -C "C:/MarlonScripts/2.1 - Industries Flow" log --oneline -1` e `git -C "C:/MarlonScripts/2.1 - Industries Flow" status --short` (vazio).
4. `git -C <cada> log -1 --format="%H %an <%ae> %s"` e o trailer `Ordem:` em `%B`.
5. `git -C "C:/MarlonScripts/2-Gestor" status --short` inalterado (não tocar no 2-Gestor neste brief).

## Contrato de retorno

Relatório de 8 campos (`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo`), com os hashes dos dois commits e as saídas do critério de aceite.
