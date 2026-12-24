# IF-20261224-015 — plano-pacote-regras-painel-goal-perguntas (brief)

- **order_id:** IF-20261224-015
- **Projeto:** IF
- **Origem:** DEV via MegaMan (posição 20.9205 da fila aprovada, aprovada por NMarlon em 2026-12-24 15:33)
- **Repos do despacho:** `C:\MarlonScripts\2-Gestor`, `C:\MarlonScripts\2.1 - Industries Flow`, `C:\MarlonScripts\2.3 - Fiscal`, `C:\MarlonScripts\Site TechFinder Servicos`
- **Executor:** OpenCode (delegado); gestor/MegaMan registra, verifica na fonte, relata e fecha.

## Plano escrito e reavaliado (aprovado antes de executar)

Regra do NMarlon (2026-12-24 09:34): planejar antes sempre — plano por escrito, reavaliado/aprovado, só então executar; bug ou novidade fora do plano = replanejar antes de mexer.

O pacote tem 3 peças. Em cada uma: o que já fechou hoje **não se refaz** (só confere na fonte); executa-se **só o gap comprovado**, com critérios de aceitação testáveis e pelo menos um caso que deve falhar/avisar.

### Peça 1 — Painel em tempo real (verificação; sem mudança de código se não houver divergência provada)

Já feito hoje (IF-20261224-014, fechada 15:36 BRT, veredito seq 399 `sem_achado`, pausa=false): topo Rodando/Em pausa/Livre, batimento 5 min com última atividade, hook de transição em `despachar`/`fechar`, aviso de dado velho > 10 min.

Gap comprovado: **nenhum até a verificação**. Plano:
1. Rodar as 3 suítes do painel e colar as saídas: `python scripts/test_sincronizar_fila_estado.py`, `php scripts/test_painel_industries_flow.php`, `python scripts/test_hook_painel.py` (cwd `C:\MarlonScripts\Site TechFinder Servicos`; sem `php` no PATH use o portátil `C:\Users\Marlon\AppData\Local\Temp\opencode\php-portatil\php\php.exe`).
2. Conferir o log local `logs/sincronizar-if.log`: última linha `ok ... exec=0` com menos de 5 min.
3. Só se a verificação provar divergência (topo mentindo, idade errada, aviso de dado velho errado, 401 furado): corrigir no repo `Site TechFinder Servicos` **só** em `painel/industries-flow/` (e no script do sync/hook se for a causa), rodar as suítes, e o gestor faz o deploy só do painel (`python scripts/deploy.py --upload --remote-dir / --somente painel/industries-flow`); **nunca** o site principal. Sem divergência provada: zero mudança no repo do site.

Critérios de aceite (P1):
- P1.1: as 3 suítes passam sem FAIL (saídas coladas no retorno: `Ran N tests ... OK` / `PASS=*** FAIL=0` / `9 OK`).
- P1.2: `logs/sincronizar-if.log` com linha nova ≤ 5 min (`ok ... exec=0`).
- P1.3 (gestor, leitura ao vivo): `/painel/industries-flow/` sem auth **401**, com auth **200**, `/` **200**; topo coerente com o status do despachante no instante; `Estado gerado em`/`Recebido neste painel em` ≤ 10 min; sem "possivelmente desatualizados".
- **Caso que deve avisar (P1.FAIL):** fixture PHP com `atualizado_em` **11 min** no passado DEVE mostrar "Dados possivelmente desatualizados" e "último estado conhecido"; com **9 min** NÃO deve mostrar. (Já coberto em `test_painel_industries_flow.php`; rodar e citar as checagens na saída.)

### Peça 2 — Perguntas do OpenCode respondidas pelo gestor + pré-averiguação (fiscal-script)

Já feito hoje (IF-20261224-011, somente leitura): nas 10 ordens recentes houve 4 pedidos objetivos do OpenCode ao gestor (2 ordens); 3 respondidos, 1 **"chutou"** (IF-20261224-006: "Validar com GESTOR/NMarlon se `f369779` é o HEAD aceito..." — o gestor assumiu `f369779` como HEAD e fechou sem responder).

Gap comprovado (executar):
- **P2.A — regra canônica para gestores:** criar `2-Gestor/DOCS/10-PERGUNTAS-OPENCODE.md` (pt-BR, ~1 página) e ponteiros de 1 linha em `2-Gestor/DOCS/00-INDICE.md` (rota rápida) e em `2.1 - Industries Flow/RESUMO-1-PAGINA.md` (seção curta), sem duplicar a regra. Conteúdo mínimo:
  1. Regra: pergunta objetiva/pedido de decisão do OpenCode ao gestor deve ser **respondido com evidência** (caminho de arquivo, commit, teste/medição, saída de comando) **ou escalado** (MegaMan/DEV, com registro) — **nunca assumido em silêncio**.
  2. O que conta como pergunta objetiva: pedido de decisão/validação/confirmação dirigido ao gestor — ex.: linha iniciando por `Decidir ...`, `Validar ...`, `Confirmar ...`, `Responder ...`, ou linha que diga `O GESTOR-XX ... decide/valida` — **inclusive sem `?`**. Instrução futura/opcional ("se desejado", "se quiser", "opcional", "se assim decidir") **não** conta.
  3. Registro no relato: seção `## Perguntas do OpenCode` (extra permitida no formato v1, entre `proximo_passo` e `Onde está registrado`) com cada pergunta e a disposição: `respondida com evidencia: <caminho/commit/saida>` ou `escalada: <para quem/quando>`; se não houve pergunta, `nenhuma`.
  4. Pré-averiguação: rodar `python scripts/fiscal.py pre-averiguar --order <order_id>` antes de fechar; o script aponta (aviso) pergunta objetiva sem resposta/escalada registrada. **Sem legalismo:** o achado é leve (`PERGUNTA-OPENCODE`), **não pausa e não reincide**; `excecao`/`precedente` registrado antes (regra `PERGUNTA-OPENCODE` ou `*`) exime; desvio já registrado antes não é violação; a pré-averiguação é heurística determinística que aponta para revisão humana — não absolve nem pune; sem `opencode.db`/sessão legível sai `nao_verificado`, nunca número inventado.
  5. Fronteira: não muda a regra de `SOUL.md`/`AGENTS.md` (só OpenCode delegado pelo gestor) nem o formato v1 do relato (a seção nova é extra permitida).
- **P2.B — fiscal-script (`2.3 - Fiscal/scripts/fiscal.py`):**
  1. Novo subcomando `pre-averiguar --order <id> [--json] [--now ISO]`: **somente leitura** (não escreve no JSONL, não cria relatório), exit 0 sem apontamento / 2 com apontamento / 1 erro de uso. Saída legível + `--json` com `order_id`, `sessoes`, `perguntas[]` (trecho, sessão, disposição: `respondida`/`escalada`/`sem_resposta`), `achados[]` (código `PERGUNTA-OPENCODE`, gravidade `leve`, evidência), `nao_verificado[]`.
  2. Mesma checagem dentro de `auditar` como achado leve `PERGUNTA-OPENCODE` **só quando `--order`**; fora de `LEVE_CODES` (não escala/reincide); exceções/precedentes aplicados pelo fluxo normal de `aplicar_excecoes`; nunca `grave`/`pausa`.
  3. Atribuição determinística das sessões: ler `opencode.db` em `mode=ro`; sessões `session_v2` cuja mensagem `type='user'` contenha o `order_id` nos **primeiros 600 caracteres** (o brief), na janela `ordem.ts − 1h` até `fechamento.ts + 10min` (ou `now` se ainda aberta); textos = `session_part.type='text'` de mensagens `type='assistant'`.
  4. Detecção determinística de pergunta objetiva (linhas, após remover marcador de lista `-`/`*`/`1.`): inicia por `Decidir|Validar|Confirmar|Responder|Escolher|Definir|Autorizar|Aprovar|Esclarecer`; ou contém `GESTOR-XX`/`GESTOR` (maiúsculo, palavra isolada — não `GESTOR.md` nem `2-Gestor`)/`NMarlon` + `decid|valid|confirm`; excluir linhas com "se desejado"/"se quiser"/"opcional"/"se assim decidir"; tamanho mínimo 25 chars; deduplicar.
  5. Resposta: ler o arquivo do evento `relato` da ordem; a pergunta está atendida se houver, em ±300 caracteres de algum token distintivo da pergunta (palavra ≥4 letras fora de stopwords, ou token de código com número/`/`/`-`), um marcador de disposição: `respond*|respost*|decid*|decis*|escal*|encaminh*|aguard*|pendente*|posicion*|para o DEV|DEV respond*|MegaMan|fora do escopo` — ou seção `Perguntas do OpenCode` com a disposição.
  6. Sem `opencode.db` legível ou sem relato registrado: `nao_verificado` (não é achado).
- **P2.C — testes (`2.3 - Fiscal/scripts/test_fiscal.py`):** acrescentar testes dos casos: pergunta sem resposta → aponta `PERGUNTA-OPENCODE` leve; pergunta respondida com evidência → sem achado; ordem sem pergunta → sem achado; `excecao` regra `PERGUNTA-OPENCODE` → exime; `precedente` → exime; `opencode.db` ausente → `nao_verificado`; linha opcional ("se desejado") → não é pergunta. Rodar cada teste novo com um `-k` por vez (é glob, não booleano) ou a suíte inteira se aguentar o tempo.

Critérios de aceite (P2):
- P2.1: `python scripts/fiscal.py pre-averiguar --order IF-20261224-006 --json` → aponta **exatamente** a pergunta "Validar com GESTOR/NMarlon se `f369779` ... HEAD aceito..." (1 achado `PERGUNTA-OPENCODE`, leve; exit 2). É o caso "chutou" da IF-20261224-011.
- P2.2: `pre-averiguar --order IF-20261224-005 --json` → **0 achados** (respondida/encaminhada ao DEV); `--order IF-20261224-007 --json` → **0 achados**; `--order IF-20261224-011 --json` → **0 achados**.
- P2.3: os testes novos passam (`Ran N tests ... OK`) e `pre-averiguar`/`auditar` **não escrevem** no `log/industries-flow.jsonl` (sha256 antes = depois).
- **Caso que deve avisar (P2.FAIL):** IF-20261224-006 aponta a pergunta do `f369779` (o "chutou"); fixture de pergunta sem resposta no relato gera `PERGUNTA-OPENCODE` leve.

### Peça 3 — `/goal` do OpenCode com coleira (provar/complete o acionamento)

Já feito hoje (IF-20261224-012): documento canônico `2-Gestor/DOCS/09-GOAL-OPENCODE.md` (74 linhas; regras de um `/goal` bem-formado, limites de autoridade, exemplos, ponteiros em `00-INDICE.md` e `RESUMO-1-PAGINA.md`). O documento **não** tem o acionamento pelo canal oficial nem prova real.

Gap comprovado (executar):
- **P3.A — completar `09-GOAL-OPENCODE.md`** com a seção "Acionamento com coleira" (sem reescrever o resto):
  1. **Como acionar de verdade (v2.4.2):** o comando é da sessão do OpenCode; pela API do servidor: `opencode-cli.exe api POST /api/session/<session_id>/command` com corpo `{"name":"goal","text":"<objective>"}`; `pause`/`resume`/`clear` pelo mesmo comando com `text` igual a `pause`/`resume`/`clear`. Sessão nova: `opencode-cli.exe api POST /api/session` com `{"title":"...","location":{"directory":"<dir>"}}`. O goal fica no `opencode.db` (`kv`, chave `plugin:...opencode.goal:session:<session_id>`), com `objective`, `status` (`active`/`paused`/`complete`), `maxRounds` (padrão 50); conferir em somente leitura. Objetivo limitado a 4.000 caracteres; texto vazio devolve `Usage: /goal <objective> | pause | resume | clear`.
  2. **Coleira obrigatória (texto do goal em inglês):** objetivo; condições de aceitação verificáveis extraídas do plano aprovado; **teto explícito** de tempo e/ou tokens que **respeite o teto de consumo vigente** — hoje o teto temporário é **110% mensal** (`excecao` TETO seq 356, escopo IF, aprovada por NMarlon em 2026-12-24 09:49, válida até 2027-01-01T02:59:59Z); o gestor lê o consumo antes de disparar (`python scripts/fiscal.py teto --json`) e o cap não pode exceder a margem até o teto; **condição de parada explícita** (aceite cumprido, teto atingido, ou bug/novidade → parar e replanejar).
  3. **Conferência com evidência:** o gestor confere o resultado **na fonte** (commits com trailer `Ordem:`, testes/saídas, arquivos, logs, `kv` do goal) e registra no relato; a palavra do OpenCode (texto final) é hipótese, nunca prova; critério de aceite do goal só vale com evidência medida pelo gestor. O `/goal` não substitui o plano aprovado nem a auditoria do Fiscal.
  4. **Exemplos:** um goal bem-formado com coleira (inglês; objetivo + acceptance criteria + cap citando o teto vigente + stop condition) e um malformado (sem aceite OU sem teto) que deve ser recusado/reformulado — "goal sem aceite ou sem teto não se dispara".
- **P3.B — fiscal-script:** novo subcomando `fiscal.py teto [--json] [--now ISO]` (somente leitura): imprime `calcular_teto` (`percentual_atual`, `consumo_dia_pp`, `media_permitida_pp_dia`, `projecao_fim`, `dias_restantes`, `resets_at`, `gatilho`) + as `excecao` TETO ativas no log (regra, escopo, aprovado_por, ate, motivo) para o gestor escrever o cap do goal. Teste simples em `test_fiscal.py`.
- **P3.C — prova real do acionamento com coleira (executar e medir):** em diretório scratch fora de repo (`C:\Users\Marlon\AppData\Local\hermes\cache\scratch\goal-proof-20261224`, criado por você), com a cadeia de modelos vigente (free primeiro; se o free falhar, registre a tentativa e o fallback `opencode-go/deepseek-v4.1-flash`, como nos logs do `oc-brief`):
  1. Criar sessão nova via `opencode api POST /api/session` (título `goal-proof-20261224`, location = scratch) e anotar o `session_id`.
  2. Disparar o `/goal` com texto em inglês **com coleira** e objetivo mínimo, ex.: "Create the file goal-proof.txt in the session directory containing exactly OK. Acceptance criteria: the file exists and its content is OK. Cap: stop after at most 1 minute of work or 3000 tokens, whichever comes first; this cap respects the current monthly consumption ceiling of 110% (temporary exception, fiscal seq 356). Stop condition: stop and report when the acceptance criteria are met, the cap is reached, or any bug/blocker appears.".
  3. Provar, com leitura somente leitura do `opencode.db` (`kv`) e do arquivo: (i) goal gravado `active` com o `objective` e `maxRounds`; (ii) `goal-proof.txt` criado com `OK`; (iii) estado final do goal (`complete`/`paused`) e `rounds`; (iv) `clear` remove a chave do `kv`; (v) consumo antes/depois (`fiscal.py teto --json`), mostrando que ficou abaixo de 110%.
  4. Registrar `session_id`, trecho/hash do objective, estado do `kv`, conteúdo do arquivo, tempos e consumo no retorno.
- **Caso que deve falhar (P3.FAIL):** (a) `/goal` com texto vazio → erro `Usage: /goal <objective> | pause | resume | clear`, **sem** criar goal; (b) `/goal` com > 4000 caracteres → erro `A goal objective is limited to 4000 characters`, **sem** criar goal; (c) goal sem aceite ou sem teto → recusado/reformulado pela checklist do doc (exemplo malformado). Nenhum dos três pode deixar goal ativo no `kv`.

Critérios de aceite (P3):
- P3.1: `09-GOAL-OPENCODE.md` contém a seção de acionamento (grep: `POST /api/session`, `command`, `110%`, `teto`, `evidência`, exemplo com coleira e malformado).
- P3.2: `python scripts/fiscal.py teto --json` mostra `percentual_atual`, `projecao_fim` e a exceção TETO ativa (seq 356, escopo IF, até 2027-01-01T02:59:59Z).
- P3.3: a prova real (P3.C) com evidências medidas + os 3 casos que devem falhar registrados.

## Contexto já verificado (não re-investigue)

- **Passo 0 (MegaMan, 17:53 BRT / 20:53Z):** `despachante.py status` global e por projeto — `pausa: false` e `em_execucao: []` em IF, P-04, P-16, P-13, P-03, P-05, P-06, P-17, P-18. Nada rodando em paralelo.
- **IF-20261224-014** fechou 15:36 BRT (18:36Z), veredito seq 399 `sem_achado`, pausa=false; relato em `2-Gestor/briefs/2026-12-24-painel-rodando-agora-transicao-relatorio.md`. No ar às 17:58 BRT: 401 sem auth / 200 com auth / `/` 200; topo **Livre**; "Estado gerado em 24/12/2026 17:57"; "Recebido neste painel em 24/12/2026 17:57"; "há 2 min"; 0 "possivelmente desatualizados". Sync log 20:57:35Z `ok bytes=22673 fila=5 exec=0 domingo=0 eficiencia=1`.
- **IF-20261224-011:** evidência em `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\if-perguntas-opencode-20261224\` (`evidencia.json`, `varredura.json`, `relatorio.md`, `_apoio\raw\`). As 4 perguntas e a classificação estão no relato `2-Gestor/briefs/2026-12-24-if-20261224-011-perguntas-opencode-gestor-relatorio.md`. As linhas literais: 006 `- Decidir se o cargo fmt --check...` / `1. Validar com GESTOR/NMarlon se f369779 ... é o HEAD aceito...` / `2. Decidir tratamento do cargo fmt --check...`; 005 `- Nenhuma ação técnica pendente para esta ordem. O GESTOR-P16 faz o caderno/commits e decide sobre as duplicatas oficiais no HostGator.`; 007 `- Confirmar com o DEV as pendências de IA/PERFIL/05-PENDENCIAS-A-CONFIRMAR.md...` (instrução futura; o relato 007 já a registra).
- **IF-20261224-012:** `2-Gestor/DOCS/09-GOAL-OPENCODE.md` (commit `b79887a`, OPENCODE-WORKSPACE), ponteiros em `00-INDICE.md` e `RESUMO-1-PAGINA.md` (commit `2c0fa7c`). A sintaxe do `/goal` foi conferida por strings do binário v2.4.2; **nenhum `/goal` real foi disparado**.
- **Teto:** `excecao` TETO seq 356 — escopo IF, aprovado por NMarlon 2026-12-24 09:49 (teto temporário 110% neste mês, contando US$ 5 na DeepSeek e US$ 10 extras no OpenCode Go), até 2027-01-01T02:59:59Z. `calcular_teto` em 21:03Z: `percentual_atual=19.0`, `consumo_dia_pp=5.0`, `media_permitida_pp_dia=3.55`, `projecao_fim=119.0`, `dias_restantes=20`, `resets_at=2027-01-13T00:45:05Z`, `gatilho=true` (o achado TETO é suprimido pela exceção). O cap de qualquer goal deve ser mínimo e o consumo medido antes/depois.
- **OpenCode v2.4.2:** `opencode-cli.exe` em `C:\Users\Marlon\AppData\Local\Programs\ai.opencode.desktop\resources\opencode-cli.exe`; servidor de fundo em `http://127.0.0.1:28894`; `opencode-cli.exe api ...` funciona (testado: `POST /api/session` criou sessão; `DELETE /api/session/<id>` removeu; a sessão de teste foi apagada). O `/goal` grava em `opencode.db` `kv` com prefixo `plugin:...opencode.goal:session:<sid>`; `maxRounds` padrão 50; objetivo ≤ 4000 chars.
- **Nota de ambiente (21:08Z):** o serviço de fundo do OpenCode travou com `SQLiteError: disk I/O error` após criar a sessão de teste; o processo `opencode-cli.exe serve --service` (PID 14240) foi encerrado e `opencode-cli.exe service start` subiu limpo. Se o serviço falhar de novo: `service status` → encerrar o `serve --service` preso → `service start`.
- **Repos:** `2-Gestor` (remoto `origin/master`), `2.1 - Industries Flow` (sem remoto), `2.3 - Fiscal` (sem remoto), `Site TechFinder Servicos` (remoto `origin/main`; só tocar `painel/industries-flow/` se houver divergência provada).
- **Arquivos-chave:** `2.3 - Fiscal/scripts/fiscal.py` (auditar/`aplicar_excecoes`/`LEVE_CODES`), `2.3 - Fiscal/scripts/test_fiscal.py`, `2-Gestor/DOCS/00-INDICE.md`, `2-Gestor/DOCS/09-GOAL-OPENCODE.md`, `2.1 - Industries Flow/RESUMO-1-PAGINA.md`.

## Escopo único

Executar os gaps das peças 1, 2 e 3 descritos acima: (P2) documento `10-PERGUNTAS-OPENCODE.md` + ponteiros, `pre-averiguar` + checagem `PERGUNTA-OPENCODE` no `auditar`, testes e prova nos dados reais (006 aponta; 005/007/011 limpos); (P3) seção "Acionamento com coleira" em `09-GOAL-OPENCODE.md`, `fiscal.py teto`, prova real do `/goal` em scratch e casos que devem falhar; (P1) rodar as 3 suítes do painel e conferir o log do sync (sem mudança no repo do site salvo divergência provada). Nada além disso.

## Proibido

- Editar `SOUL.md`/`AGENTS.md` de perfil, config do Hermes, ou qualquer segredo (`.env`, tokens) em brief/relato/commit/log.
- Tocar o site principal Tech Finder (só o painel privado, e só com divergência provada).
- Editar o `log/industries-flow.jsonl` à mão; escrever no JSONL via `pre-averiguar`/`teto` (são somente leitura).
- `git add -A`/`git add .`/`commit -a`, `--amend`, `rebase`, `push --force`; **não faça push** (o gestor faz).
- Editar este brief depois de registrado; mexer em arquivos de outras ordens.
- Criar goal real em sessão de repo de projeto (a prova do goal é só no scratch `goal-proof-20261224`).

## Critério de aceite (verificável, por peça)

- P1: 3 suítes sem FAIL; log do sync fresco; (gestor) leitura ao vivo 401/200/200, topo honesto, idade ≤ 10 min, sem aviso de dado velho; caso de 11 min avisa e 9 min não avisa.
- P2: `10-PERGUNTAS-OPENCODE.md` + 2 ponteiros; `pre-averiguar` (exit 2 em 006 com 1 achado `PERGUNTA-OPENCODE` leve; exit 0 em 005/007/011); `auditar` inclui o leve só com `--order`; testes novos OK; JSONL com sha256 inalterado pela pré-averiguação; seção `## Perguntas do OpenCode` no relato desta ordem (respondendo o que o OpenCode perguntar, se perguntar).
- P3: `09-GOAL-OPENCODE.md` com "Acionamento com coleira" (API real, teto 110% via `fiscal.py teto`, parada, conferência com evidência, exemplos); `fiscal.py teto --json` mostra a exceção seq 356 ativa; prova real no scratch com `kv`/arquivo/clear/consumo; 3 casos que devem falhar sem criar goal.
- Commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261224-015` em cada repo tocado (`2-Gestor`, `2.1 - Industries Flow`, `2.3 - Fiscal`); `git status` limpo nos caminhos tocados; repo sem remoto é declarado como tal.

## Contrato de retorno

Resposta curta com: (1) arquivos criados/alterados por repo; (2) commits (hash, autor, trailer); (3) saídas das suítes/testes e dos comandos de aceite (P2.1–P2.3, P3.2–P3.3, P1.1–P1.2); (4) evidência da prova do `/goal` (session_id, objective, kv, arquivo, clear, consumo antes/depois) e dos casos que falharam; (5) o que não foi testado; (6) bloco `MATERIAL 21:30` com 3–6 linhas do que mudou por peça + evidência + pendências. Se precisar de decisão do gestor, escreva no texto final uma linha começando por `Decidir ...` ou `Validar ...` (o gestor responde com evidência ou escala no relato). Qualquer bloqueio: parar e relatar em vez de improvisar.

Ordem: IF-20261224-015
