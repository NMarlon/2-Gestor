# IF-20261226-014 — Higiene documental: corrigir contradições achadas no compilado (brief)

**order_id:** IF-20261226-014 · **Projeto:** IF (docs oficiais) · **Repos do despacho:** `2-Gestor`, `2.1 - Industries Flow`, `2.3 - Fiscal`.
**Origem:** fila aprovada pos. 33 (`higiene-documental-contradicoes`), aprovação NMarlon 2026-12-26 11:09: *"Sim, concordo no final do fluxo atual do Industries Flow, colocar isso"*. Enfileirada pelo vigia em 18:59:52 (seq 718), despachada pelo motor (seq 719, gestor GESTOR-IF).
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`, commits com trailer `Ordem: IF-20261226-014`, sem push.

## PALAVRAS DO NMARLON
"Sim, concordo no final do fluxo atual do Industries Flow, colocar isso" (2026-12-26 11:09, aprovando a posição 33).

## Descrição da ordem (literal do ledger)

"Higiene documental: corrigir contradicoes achadas no compilado (indice fiscal Fase 0, E-038 duplicado, lacuna E-083, rotulos provisorios, tarefas fechadas na fila viva). Escopo: contradicoes apontadas na analise do Gemini e conferidas — 00-INDICE diz fiscal/despachante Fase 0 nao implementados; E-038 duplicado; lacuna E-083; P-12 a P-15 rotulo provisorio apos P-16..P-18; 04-TAREFAS mistura fechadas com frentes ativas. Corrigir na fonte, cada contradicao com evidencia do estado real antes de editar; se algum item ja estiver corrigido, registrar como ja corrigido em vez de reeditar. Regra dele: contradicao atualiza doc na mesma hora. Limites: nenhum prompt/console visivel na tela do NMarlon (processo oculto, status por bandeja/painel). Segredos fora de brief/relato/commit. Teto OpenCode Go 120% em dezembro, 90% em janeiro. Nao ampliar escopo para reescrever docs alem das contradicoes listadas; contradicao nova achada no caminho: corrigir se for do mesmo tipo e registrar, senao relatar. Aceitacao: cada contradicao corrigida ou registrada como ja corrigida com evidencia, plano escrito antes de executar; gestor delega ao OpenCode tudo que for delegavel; commit sempre + push sempre (push bloqueado: relatar, nunca forcar outro caminho); relato curto com evidencia e certificacao de delegacao (quem executou o que)."

## Contradições medidas pelo gestor em 2026-12-26 16:05 (antes de qualquer edição)

Tudo abaixo foi conferido pelo gestor diretamente nos arquivos (número de linha = do arquivo de origem; o arquivo usa UTF-8 e CRLF/LF misto — preservar o resto do texto, só o trecho citado muda).

1. `2-Gestor/DOCS/00-INDICE.md` linha 60: `... (script e despachante são Fase 0, ainda não implementados). |` — FALSO hoje: `2.3 - Fiscal/DOCS/FASE-0.md` diz "Fase 0 do Fiscal — implementado em 21/12/2026" e `2.3 - Fiscal/scripts/fiscal.py` + `scripts/despachante.py` existem e rodam (usados em todas as ordens).
2. `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`: existem DOIS `## E-038` — linha 793 (`## E-038 · O critério de aceite que o próprio gate de versão tornava impossível (2026-11-25)`) e linha 818 (`## E-038 · Um agente commitou com a identidade do Marlon (2026-11-25)`). Contagem do arquivo: 84 cabeçalhos `## E-`, números 1..84 com E-038 duas vezes e E-083 ausente.
3. `2-Gestor/DOCS/02-PROJETOS.md`: P-12..P-15 ainda rotulados provisórios (linha 375 `## P-12 · FileFuse (app desktop) — número provisório`; linhas 406, 424, 441, 457 `*Número provisório: P-N é o primeiro livre; o Gerente confirma no registro.*`), enquanto P-16..P-18 (linhas 477, 495, 515) dizem `*Número P-16 atribuído pelo Gerente em 22/12 (P-01..P-15 são os anteriores).*` etc. — e o Gerente está aposentado desde 2026-12-23 (`DOCS/07-GESTORES.md`).
4. `2-Gestor/DOCS/04-TAREFAS.md` linhas 3-4: `> Para a próxima IA: pegue a primeira 🟡, siga o "como proceder" ...` — manda escolher a primeira 🟡, mas o arquivo mistura fechadas (🟢/✅) e abertas (a primeira 🟡 é T-052, de 02/12) e não é a frente ativa (a frente ativa é a fila aprovada + ledger do Industries Flow); `00-INDICE.md` linha 15 anuncia `"O que eu faço agora?" → 04-TAREFAS.md`. `AGENTS.md` linha 143 já o descreve como "tarefas em andamento e concluídas".
5. **Contradição nova do mesmo tipo, achada no caminho (registrar no relato):** `2.3 - Fiscal/DOCS/CHECAGENS-F1-F14.md` linhas 13-15: `> **Enquanto o despachante não existir (Fase 0):** F2 e F7 não são aplicáveis; ...` — o despachante existe desde 21/12 (Fase 0) e F2/F7 são calculados (o `fiscal.py pre-averiguar` já mede trailer e brief).

Nada disso está corrigido ainda (o `contexto_compilado.md` em 2.1 é derivado e gitignored — NÃO editar; a correção é na fonte).

## Escopo único — edits exatos

### Repo `2-Gestor` (5 arquivos: `DOCS/00-INDICE.md`, `DOCS/03-ERROS-E-APRENDIZADOS.md`, `DOCS/02-PROJETOS.md`, `DOCS/04-TAREFAS.md`, `DOCS/08-GERENTE/SESSAO-2026-11-26.md`)

**A. `DOCS/00-INDICE.md`**

- Linha 60, trocar o parêntese final:
  - de: `(script e despachante são Fase 0, ainda não implementados). |`
  - para: `(script, despachante e JSONL são a Fase 0, implementada em 21/12/2026 — \`DOCS/FASE-0.md\` no próprio 2.3). |`
- Linha 15, trocar a linha inteira:
  - de: `| "O que eu faço agora?" | [\`04-TAREFAS.md\`](04-TAREFAS.md) |`
  - para: `| "Qual o histórico de tarefas (fechadas e abertas)?" | [\`04-TAREFAS.md\`](04-TAREFAS.md) — registro histórico, não a fila ativa; a frente ativa é a fila aprovada + ledger do Industries Flow (\`C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl\`, motor em \`C:\MarlonScripts\2.1 - Industries Flow\`) |`

**B. `DOCS/03-ERROS-E-APRENDIZADOS.md` — renumerar o 2º E-038 para E-083 (fecha a lacuna) e reordenar**

- Recortar o bloco inteiro que começa em `## E-038 · Um agente commitou com a identidade do Marlon (2026-11-25)` (linha 818) e vai até a linha anterior a `## E-039 · Matar o wrapper não mata o executor (2026-11-26)` (linha 846) — inclui `**O que aconteceu.** ...`, `**Por que importa.** ...`, `**Como aconteceu sem ninguém notar.** ...`, `**O que fiz.** ...`, `**Lição.** ...`, `**Nota honesta.** O commit 578b4b9 ... não acontece de novo.` (linhas 818-844 + linha em branco).
- Colar esse bloco (sem alterar o corpo) DEPOIS do fim do bloco do E-082 e ANTES de `## E-084 — Rodada complementar do OpenCode commitou com identidade do DEV (2026-12-25)` (linha 1542), mudando apenas o cabeçalho para:
  `## E-083 · Um agente commitou com a identidade do Marlon (2026-11-25)`
  e inserindo logo abaixo do cabeçalho (com linha em branco depois):
  `> **Numeração (2026-12-26, IF-20261226-014):** este erro nasceu como E-038, duplicado do E-038 anterior (dois E-038 de 2026-11-25); renumerado para E-083 para fechar a lacuna, sem mexer em E-039..E-084.`
- Resultado: `## E-038 · O critério de aceite...` continua no lugar (linha 793); `## E-039` sobe para o lugar do antigo 2º E-038; a sequência no arquivo fica E-082 → E-083 → E-084 no fim. Cuidar de 1 linha em branco entre blocos e `---`/fim de arquivo intactos (o arquivo termina no E-084).

**C. `DOCS/02-PROJETOS.md` — P-12..P-15 não são mais "provisórios"**

- Linha 375: `## P-12 · FileFuse (app desktop) — número provisório` → `## P-12 · FileFuse (app desktop)`
- Linha 406: `*Número provisório: P-12 é o primeiro livre; o Gerente confirma no registro.*` → `*Número P-12 do registro (não é mais provisório — 2026-12-26, IF-20261226-014): P-16, atribuído pelo Gerente em 22/12, já conta P-01..P-15 como anteriores; o Gerente foi aposentado em 23/12 (\`IF-20261223-008\`).*`
- Linha 424: idem com `P-13` → `*Número P-13 do registro (não é mais provisório — 2026-12-26, IF-20261226-014): P-16, atribuído pelo Gerente em 22/12, já conta P-01..P-15 como anteriores; o Gerente foi aposentado em 23/12 (\`IF-20261223-008\`).*`
- Linha 441: idem `P-14`; linha 457: idem `P-15`. (Mesma frase, só o número muda.)

**D. `DOCS/04-TAREFAS.md` — deixar claro que é registro histórico, não fila**

Trocar as duas linhas do topo (linhas 3-4):
```
> Para a próxima IA: pegue a primeira 🟡, siga o "como proceder", ao terminar
> atualize o status, registre a evidência e commite.
```
por:
```
> **Nota (2026-12-26, IF-20261226-014):** registro histórico — mistura tarefas fechadas
> (🟢/✅) e abertas (🟡/⚪/🔴) em ordem de criação; não é fila. A frente ativa é a fila
> aprovada + ledger do Industries Flow (`C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`,
> motor em `C:\MarlonScripts\2.1 - Industries Flow`); a ordem vem de lá.
> Tarefa antiga sem ordem: siga o "como proceder" do bloco, atualize o status, registre a
> evidência e commite.
```
(Não mexer nos 90 blocos `## T-...` nem nos status deles.)

**E. `DOCS/08-GERENTE/SESSAO-2026-11-26.md` linha 92** — só o ponteiro do E-038 renumerado:
- de: `- Commit com identidade de agente; hook \`pre-commit\` recusa a identidade do Marlon (E-038).`
- para: `- Commit com identidade de agente; hook \`pre-commit\` recusa a identidade do Marlon (E-083, antes E-038 duplicado).`

### Repo `2.3 - Fiscal` (1 arquivo: `DOCS/CHECAGENS-F1-F14.md`, caminho absoluto `C:\MarlonScripts\2.3 - Fiscal\DOCS\CHECAGENS-F1-F14.md`)

**F.** Linhas 13-15, trocar:
```
> **Enquanto o despachante não existir (Fase 0):** F2 e F7 não são aplicáveis; o trailer dos
> commits é `Ordem: sem order_id (ordem direta DEV via MegaMan ...)` e o relato diz isso
> (`Q-050`).
```
por:
```
> **Nota histórica — antes da Fase 0 (até 20/12/2026):** enquanto o despachante não existia,
> F2 e F7 não eram aplicáveis; o trailer dos commits era `Ordem: sem order_id (ordem direta
> DEV via MegaMan ...)` e o relato dizia isso (`Q-050`). Desde a Fase 0 (21/12/2026,
> `FASE-0.md`), despachante e log existem e F2/F7 valem.
```

## Verificação (rodar e colar a saída no relato)

1. `cd "C:/MarlonScripts/2-Gestor"` — `git diff --stat` → só os 5 arquivos do repo 2-Gestor.
2. Contagem dos E- em `DOCS/03-ERROS-E-APRENDIZADOS.md` (python3, uma linha): ler os cabeçalhos `^## E-(\d+)`, imprimir total, duplicados e faltando em 1..max → esperado: `total 84`, `dup {}`, `missing []`, `max 84`; e mostrar que `## E-083 · Um agente commitou` aparece entre E-082 e E-084 (`grep -n "^## E-08[0-9]" DOCS/03-ERROS-E-APRENDIZADOS.md`).
3. `grep -n "ainda não implementados\|número provisório\|Número provisório\|primeiro livre\|Enquanto o despachante" DOCS/00-INDICE.md DOCS/02-PROJETOS.md DOCS/03-ERROS-E-APRENDIZADOS.md DOCS/04-TAREFAS.md` → **nenhuma linha** (exit 1).
4. `grep -n "primeira 🟡\|Nota (2026-12-26, IF-20261226-014)" DOCS/04-TAREFAS.md` → só a nota nova.
5. `grep -n "E-083\|E-038" DOCS/08-GERENTE/SESSAO-2026-11-26.md` → `(E-083, antes E-038 duplicado)`.
6. `grep -n "Nota histórica — antes da Fase 0" "C:/MarlonScripts/2.3 - Fiscal/DOCS/CHECAGENS-F1-F14.md"` → 1 linha; `git -C "C:/MarlonScripts/2.3 - Fiscal" diff --stat` → só `DOCS/CHECAGENS-F1-F14.md` (mais os arquivos já sujos de estado/log que NÃO são desta ordem).
7. `git diff --check` nos dois repos (só avisos de CRLF pré-existentes são aceitáveis; não introduzir espaço em branco no fim de linha).

## Commit (sem push; push é do gestor — falha_push se bloqueado)

```
cd "C:/MarlonScripts/2-Gestor"
bash scripts/commit-agent.sh OPENCODE-WORKSPACE -m "docs(higiene): corrige contradicoes do compilado (Fase 0 do Fiscal implementada, E-038 duplicado -> E-083, P-12..P-15 sem provisorio, 04-TAREFAS x fila ativa)" -m "Ordem: IF-20261226-014" -- DOCS/00-INDICE.md DOCS/03-ERROS-E-APRENDIZADOS.md DOCS/02-PROJETOS.md DOCS/04-TAREFAS.md DOCS/08-GERENTE/SESSAO-2026-11-26.md

cd "C:/MarlonScripts/2.3 - Fiscal"
bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "docs(fiscal): nota historica da Fase 0 — despachante existe desde 21/12; F2/F7 valem" -m "Ordem: IF-20261226-014" -- DOCS/CHECAGENS-F1-F14.md
```
Conferir `git log -1 --format='%h %an <%ae>%n%B'` nos dois (autor `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>` + trailer `Ordem: IF-20261226-014`) e `git status --short` sem sobras suas (no 2.3 os `estado/modelos-*.json|md`, `log/industries-flow.jsonl` e `relatorios/` sujos são de outros fluxos — NÃO commitar).

## Proibido

- Tocar em `contexto_compilado.md`, em qualquer outro doc, em código (`scripts/`, `motor/`), em briefs/relatos/ledger, em 2.1 (nada a editar lá; o repo 2.1 está só no despacho por causa do motor).
- `git add -A`/`.`/`commit -a`/amend/rebase/force; `git push` (bloqueado — gestor registra falha_push); `git cherry-pick`; mexer no `.git/hooks`.
- Janela/console visível; imprimir segredo; inventar número/data/regra. Só o que está escrito acima.
- Se algum arquivo não bater com o texto citado (linha mudou), PARE esse item e relate; não adivinhe.

## Critério de aceite

1. Commit 2-Gestor (5 arquivos, `OPENCODE-WORKSPACE`, trailer) e commit 2.3 (1 arquivo, `OPENCODE-WORKSPACE`, trailer).
2. Verificações 2, 3, 4, 5, 6 com a saída colada: `total 84 / dup {} / missing []`; greps vazios; E-083 entre E-082 e E-084.
3. Nenhum outro arquivo alterado por você nos dois repos (`git show --stat HEAD` = exatamente os arquivos listados).
4. `04-TAREFAS.md` sem nenhum status de tarefa alterado (só o topo).

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou. Se precisar de decisão, linha final começando por `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-014
