# Brief · IF-20261223-007 · Fases 1–3 do plano de aperfeiçoamento do Industries Flow

**order_id:** `IF-20261223-007`
**Origem:** DEV via MegaMan (ordem aprovada pelo NMarlon em 2026-12-23 11:50, posição 21.5 da fila)
**Executor:** OpenCode
**Gestor:** GESTOR-IF (central do Industries Flow, workspace `2-Gestor`)
**Repos despachados:** `C:\MarlonScripts\2.1 - Industries Flow` (docs centrais), `C:\MarlonScripts\2.3 - Fiscal` (fiscal + vigia), `C:\MarlonScripts\2-Gestor` (briefs, relato, caderno)
**Plano do DEV:** `plano-aperfeicoamento-industries-flow-2026-12-23.md` não existe nesta máquina (fica do lado do MegaMan). O conteúdo essencial da ordem está reproduzido no contexto abaixo.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- A "página única de regras" é `2.1 - Industries Flow/RESUMO-1-PAGINA.md` (leitura obrigatória de toda sessão) e as regras transversais em `2.1 - Industries Flow/REGRAS.md`. Regra de cargo mora na pasta do cargo; a central aponta, não duplica.
- O Fiscal (`2.3 - Fiscal/scripts/fiscal.py`) já tem a checagem F5: exige o *campo* `evidencia` (entre outros) no relato registrado pelo despachante. Hoje ela só verifica a presença do campo (`RELATO_CAMPOS`, linhas ~40-50 e ~1077-1131), não o conteúdo. Exceção/precedente já suprime achado (`encontrar_excecao`), e achado leve nunca pausa.
- O JSONL é escrito só por scripts (`fiscal_lib.append_event`); o Fiscal lê.
- O "vigia" desta máquina hoje é o `scripts/vigia_modelos.py` (detector de modelos free, sem IA) — ele NÃO faz handover de sessão travada. Este brief cria o vigia de sessão separado.
- Suíte existente: `python scripts/test_fiscal.py` (unittest, ~5-6 min, 38+ testes). Não altere testes existentes.
- Identidades de agente: `OPENCODE-*` para commits do executor; nunca commitar como Marlon/DEV.

## ESCOPO (três fases, um escritor)

### Fase 1 — Regras de 1 página

Arquivo principal: `C:\MarlonScripts\2.1 - Industries Flow\RESUMO-1-PAGINA.md`.
Se algum item for regra *transversal* (vale para a organização inteira), ele vai em `REGRAS.md` como item numerado e o resumo aponta para ele. Não duplique a mesma regra em dois lugares.

Adicione ao resumo (seção própria, curta, no estilo do arquivo) os seis itens:

(a) **Core loop primeiro.** O produto precisa estar utilizável antes de polimento ou meta-trabalho. Se a ordem é de produto, entregue o produto funcionando; polimento/meta depois.
(b) **Prompt translator formal com glossário.** O brief traduz o pedido do DEV em termos técnicos precisos: o que o pedido significa em termos técnicos, com um glossário curto dos termos do cliente que aparecem na ordem (ex.: "WYSIWYG", "GTM", "dequeue", "gzip"). O gestor não reescreve a ordem; ele a traduz.
(c) **Prova de uso obrigatória no relato.** Sem evidência de uso (link, print, saída de teste, arquivo medido), não certifica. Vale para todo relato de entrega.
(d) **Handover ao travar 2x.** A mesma falha repetida 2 vezes numa sessão/ordem travada: handover para sessão nova com nota de contexto de 1 página, em vez de insistir na mesma sessão. Teto de 2 handovers por ordem; depois, escala ao MegaMan.
(e) **Branch de experimento.** Tentativa arriscada roda em branch de experimento (não na linha principal); o resultado medido decide se ela volta.
(f) **Mostrar no brief.** O brief mostra evidência/exemplo (saída, trecho, print, critério verificável) em vez de só descrever o que fazer.

Ao editar, atualize a linha "Atualizado" do topo do resumo com a data e a ordem (`IF-20261223-007`). Não contradiga a otimização sem Gerente já vigente (Gerente só em exceção).

### Fase 2 — Prova de uso no fiscal

Arquivo: `C:\MarlonScripts\2.3 - Fiscal\scripts\fiscal.py` (+ testes em `scripts/test_fiscal.py`, + docs `DOCS/FASE-0.md` e `DOCS/CHECAGENS-F1-F14.md`).

Regra nova, determinística, zero IA, na checagem F5 (ou uma nova checagem leve documentada com o código que o DEV já reconhece):

- Para **ordem de produto**, o relato precisa trazer **prova de uso** no campo `evidencia`: não basta o rótulo `evidencia:` vazio ou genérico ("ok", "feito", "nada"). Precisa de conteúdo verificável: pelo menos uma de
  - URL (`http://`/`https://`),
  - caminho de arquivo existente que o fiscal possa abrir/medir (ex.: `C:\...\.png`, `.log`, `.md`, `.json`, `.txt`) OU trecho com saída de comando (`$ comando` / `exit 0` / linhas de teste tipo `Ran N tests` / `OK`),
  - bloco de saída de teste (`test`, `passou`, `PASS`, `Ran `, `ok`).
- Como decidir se a ordem é "de produto": o critério tem que ser objetivo e auditável a partir do que existe no log. Sugestão: ordem é de produto quando o despacho tem `repos` (execução de código) e há commit no intervalo; ordens puramente documentais (só `.md`/docs no intervalo) não são de produto. Implemente de forma determinística e documente o critério na evidência do achado.
- **Ausência de prova de uso = achado leve (F5)** com correção enfileirada para quem faltou. **Nunca pausa** o fluxo. Exceção/precedente registrado para F5 continua valendo (anti-legalismo): se há `excecao` com motivo e aprovador, o achado é suprimido como hoje.
- Não enfraquecer a F5 atual: relato ausente, sha divergente, campos ausentes, delegação inválida continuam apontando.

### Fase 3 — Handover automático no vigia

Arquivo novo: `C:\MarlonScripts\2.3 - Fiscal\scripts\vigia_sessao.py` (+ testes em `scripts/test_fiscal.py` ou arquivo de teste próprio `scripts/test_vigia_sessao.py`; + doc em `2.3 - Fiscal/DOCS`).

Vigia **sem IA**, determinístico, stdlib Python 3.11, sem rede:

- Lê o JSONL do fiscal (`fiscal_lib.ler_eventos`) e o estado do próprio vigia (`estado/vigia-sessao.json`).
- **Detecção de falha repetida:** dentro de uma ordem **em execução** (despacho sem fechamento), conta falhas/erros registrados no log para a mesma ordem (eventos `falha_push`, repetição do mesmo achado em vereditos, ou eventos de erro que o script definir - documente o critério exato). A **mesma falha** (mesmo código/motivo normalizado) ocorrendo **2 vezes** dispara handover.
- **Handover:** grava uma nota de contexto de 1 página (markdown, ex.: `estado/handover-<order>-<n>.md`) com: ordem, repo(s), o que já foi feito (últimos eventos), a falha repetida com evidência (seqs), o que não repetir e o próximo passo. Depois dispara "sessão nova" por um comando configurável (`--comando-handover`, ex. um `.ps1`/`.cmd` que recebe a nota); **no teste, um executor falso** (script que só grava que foi chamado com a nota) prova o disparo sem abrir sessão real.
- **Teto:** máximo **2 handovers por ordem**. No 3º gatilho, não faz handover: registra escalonamento ao MegaMan (arquivo `estado/escalamento-<order>.md` + evento no log via... NÃO: o vigia não escreve no JSONL do fiscal; grava só arquivos de estado próprios e imprime a escalação. Se quiser registrar no JSONL, delegue isso explicitamente ao despachante, nunca à mão).
- **Sem loop de handover:** o vigia não conta como falha nova o próprio handover que ele acabou de disparar (marca a nota/estado como consumido).
- CLI: `python scripts/vigia_sessao.py [--dry-run] [--now ISO] [--comando-handover CMD] [--max-handovers 2] [--order IF-...]`; `--dry-run` só imprime o que faria; código de saída 0 sem ação, 2 quando disparou handover/escalou.

## TESTES (prova de funcionamento)

Adicione testes no padrão do arquivo (`unittest`, `tempfile`, helpers `fazer_paths`/`chamar_despachante`/`chamar_fiscal`/`commit_arquivo`):

1. **Fase 2, caso que passa:** ordem de produto com relato cuja `evidencia` traz saída de teste/URL/caminho existente → sem F5.
2. **Fase 2, caso que falha:** mesma ordem com `evidencia: ok` (ou vazia) → F5 leve presente, `pausa=false`, `gravidade` não grave.
3. **Fase 2, exceção:** com `excecao` registrada para F5 nessa ordem → achado suprimido (anti-legalismo).
4. **Fase 3, handover disparado:** ordem em execução com a mesma falha 2 vezes, executor falso → nota de 1 página gerada e executor chamado com a nota; exit 2.
5. **Fase 3, teto:** 3º gatilho → não dispara handover, gera escalonamento; exit 2.
6. **Fase 3, sem loop:** rodar o vigia de novo logo depois → não dispara outro handover pelo mesmo evento.

A suíte inteira (`test_fiscal.py` + o teste do vigia) tem de passar verde.

## PROIBIDO

- Tocar no site principal Tech Finder ou em outro projeto.
- Paralelismo de ordens: NÃO implementar (não aprovado). Uma ordem por vez continua.
- Credenciais, `.env`, gateway (nada de ler/imprimir/copiar `.env`).
- `SOUL.md`/`AGENTS.md` de perfil (não toque; se precisar, pare e escale).
- Editar `log/industries-flow.jsonl` à mão.
- `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`.
- Editar este brief depois de registrado (F7).
- Commitar como Marlon/DEV; use `OPENCODE-*`.

## CRITÉRIO DE ACEITE

- Fase 1: `RESUMO-1-PAGINA.md` (e `REGRAS.md` se for transversal) com os seis itens, sem duplicar regra, sem contradição com a otimização vigente; linha "Atualizado" com a ordem.
- Fase 2: `python scripts/test_fiscal.py` verde incluindo os 3 testes novos; caso que passa sem F5, caso que falha com F5 leve e `pausa=false`, exceção suprimindo.
- Fase 3: `vigia_sessao.py` roda e prova os 3 cenários (handover, teto, sem loop) com executor falso; doc do critério de detecção.
- Commits em cada repo tocado com trailer `Ordem: IF-20261223-007`; push no `2-Gestor` (tem remoto); `2.1 - Industries Flow` e `2.3 - Fiscal` não têm remoto (nomear assim no relato).
- `2-Gestor/DOCS/P-IF-Central/GESTOR.md` atualizado com `**Estado:** 2026-12-23 · ...` e o resumo das fases.

## CONTRATO DE RETORNO

No fim responda: `RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (números da suíte: quantos testes, ok; saída do vigia por cenário), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`. Diga explicitamente quantos testes novos passaram e qual evidência fez o caso que passa não gerar F5.

Todo commit desta ordem leva em linha própria:

```
Ordem: IF-20261223-007
```
