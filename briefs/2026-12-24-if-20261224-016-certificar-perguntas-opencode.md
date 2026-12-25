# IF-20261224-016 — certificar-perguntas-opencode-hermes (brief)

- **order_id:** IF-20261224-016
- **Projeto:** IF
- **Origem:** DEV via MegaMan (posição 20.9206 da fila aprovada, aprovada por NMarlon em 2026-12-24 18:07)
- **Repos do despacho:** `C:\MarlonScripts\2-Gestor`, `C:\MarlonScripts\2.3 - Fiscal`
- **Executor:** OpenCode (delegado); gestor/MegaMan registra, verifica na fonte, relata e fecha.
- **Teto de consumo:** 110% mensal temporário (exceção `TETO` seq 356, escopo IF, aprovada por NMarlon em 2026-12-24 09:49, válida até 2027-01-01T02:59:59Z). Leitura às 21:00 BRT: `percentual_atual=19.0`, `projecao_fim=119.0`, `gatilho=true`. Não estourar; não contornar se o fiscal bloquear.

## Plano escrito e reavaliado (aprovado antes de executar)

Regra do NMarlon (2026-12-24 09:34): planejar antes sempre — plano por escrito, reavaliado/aprovado, só então executar; bug ou novidade fora do plano = replanejar antes de mexer.

**Objetivo (escopo único):** certificar o canal de perguntas OpenCode → gestor Hermes de ponta a ponta, com prova real:
1. uma pergunta objetiva real do OpenCode chega ao gestor;
2. o gestor pondera e responde com evidência (ou escala escopo/custo/irreversível), sem chutar em silêncio;
3. pergunta sem resposta vira achado na pré-averiguação (fiscal-script), sem legalismo — desvio registrado antes não é violação.

### Já feito e conferido na fonte (NÃO refazer)

- **IF-20261224-011** (investigação somente leitura): nas 10 ordens recentes houve 4 pedidos objetivos do OpenCode ao gestor em 2 ordens; 3 respondidos; 1 **"chutou"** — IF-20261224-006, sessão `ses_d58eff770ffeKPEs0ryuHG7ID3`: `Validar com GESTOR/NMarlon se \`f369779\` (caderno IF-20261224-006) é o HEAD aceito ou se o critério deve ser reescrito para \`7d25f1f\` + 1 commit de caderno.` — o gestor assumiu `f369779` como HEAD e fechou sem responder à validação.
- **IF-20261224-015** (fechada 2026-12-24 19:02 BRT, veredito Fiscal seq 407 `sem_achado`, pausa=false): doc canônico `2-Gestor/DOCS/10-PERGUNTAS-OPENCODE.md` (54 linhas; ponteiros em `DOCS/00-INDICE.md` e `2.1 - Industries Flow/RESUMO-1-PAGINA.md`); `2.3 - Fiscal/scripts/fiscal.py` com `pre-averiguar` (somente leitura; exit 0 limpo / 2 apontamento / 1 uso) e achado leve `PERGUNTA-OPENCODE` no `auditar` só com `--order`; 8 testes novos em `scripts/test_fiscal.py` (`PerguntasOpenCodeTest`); suíte 83 OK.
- **Conferido agora (2026-12-24 21:02 BRT / 2026-12-25T00:02Z):** `pre-averiguar --order IF-20261224-006` → exit 2, exatamente 1 achado `PERGUNTA-OPENCODE` leve (a pergunta do `f369779`, sessão `ses_d58eff770ffeKPEs0ryuHG7ID3`); `IF-20261224-005`, `-007`, `-011`, `-015` → exit 0, 0 achados; `sha256` do JSONL antes = `6abf31e8…`. Nada disso se refaz; só se reconfirma no baseline abaixo.
- **Decisão pendente do "chutou":** o relato da 015 deixou "Revisão humana do achado `PERGUNTA-OPENCODE` da IF-20261224-006 (o 'chutou'): decidir E-xxx/correção enfileirada". A ordem do DEV diz: se esta ordem fechar esse registro dentro do escopo aprovado, faça e diga; se ampliar escopo, deixe pendência nomeada no relato, sem inventar decisão. A **decisão de correção** (revalidar `f369779` como HEAD aceito) não é tomada aqui.

### Gap comprovado (executar)

- **G1 — Prova viva do canal (nesta ordem):** esta ordem é a execução real que gera a pergunta.
  1. **1ª execução OpenCode (este brief):** verificação de linha de base (somente leitura) + rascunho `e077-rascunho.md` em scratch + **pergunta objetiva ao gestor** no texto final (linha sem negrito, começando por `Decidir ...`, citando `GESTOR-IF`). **Não editar repo nesta 1ª execução e não decidir o E-077.**
  2. **Resposta do gestor:** o gestor lê a pergunta, pondera (confere fonte) e responde com evidência (ou escala), registrando no relato (`## Perguntas do OpenCode`).
  3. **2ª execução OpenCode (ajuste, arquivo fora do repo):** aplicar a resposta do gestor — escrever o E-077 em `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md` (se a resposta for registrar) e apender a seção `## Certificação viva (2026-12-24, IF-20261224-016)` em `2-Gestor/DOCS/10-PERGUNTAS-OPENCODE.md` com os números medidos — commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261224-016` (sem push; o gestor faz).
  4. **Pré-averiguação (gestor):** no log real, depois do relato registrado → `pre-averiguar --order IF-20261224-016` deve dar a pergunta com disposição `respondida` e `achados=0` (exit 0); em **cópia** do JSONL no scratch, com relato sem a resposta → exit 2, 1 achado leve `PERGUNTA-OPENCODE` (caso que deve avisar); na mesma cópia com `excecao`/`precedente` registrado antes → `achados=0` e `excecoes_aplicadas` (sem legalismo). O JSONL real nunca é editado.
- **G2 — Registro do "chutou" (se couber no escopo aprovado):** Rascunho E-077 (fatos da 011/015 + regra do doc 10); correção/revalidação do `f369779` fica pendência nomeada para o DEV/MegaMan.
- **G3 — Registro durável:** seção curta no doc canônico `10-PERGUNTAS-OPENCODE.md` (sem reescrever o resto): o que foi provado e comando.

## O que o OpenCode faz NESTA execução (1ª)

Tudo em português pt-BR; cwd `C:\MarlonScripts\2-Gestor`. **Nenhum arquivo de repo é editado nesta execução.**

1. Criar `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\if-cert-perguntas-20261224\` e gravar lá (sem segredo algum):
   - `baseline-006.json`: `cd "C:\MarlonScripts\2.3 - Fiscal" && python scripts/fiscal.py pre-averiguar --order IF-20261224-006 --json` (guardar stdout e exit code = 2);
   - `baseline-005.json`, `baseline-007.json`, `baseline-011.json`, `baseline-015.json`: mesmo comando (guardar stdout e exit code = 0);
   - `jsonl-sha-antes.txt` e `jsonl-sha-depois.txt`: `sha256sum log/industries-flow.jsonl` antes e depois dos comandos acima (devem ser iguais);
   - `testes-perguntas.txt`: `cd "C:\MarlonScripts\2.3 - Fiscal\scripts" && python -m unittest test_fiscal.PerguntasOpenCodeTest -v` (esperado `Ran 8 tests` ... `OK`);
   - `docs-check.txt`: `sha256sum` e `wc -l` de `2-Gestor/DOCS/10-PERGUNTAS-OPENCODE.md`; `grep -n "10-PERGUNTAS-OPENCODE" 2-Gestor/DOCS/00-INDICE.md "2.1 - Industries Flow/RESUMO-1-PAGINA.md"`; `grep -n "pre-averiguar\|PERGUNTA_OPENCODE\|PERGUNTA-OPENCODE\|Leve\|LEVE_CODES" 2.3 - Fiscal/scripts/fiscal.py | head -30`.
2. Gravar `e077-rascunho.md` no mesmo scratch: entrada **E-077** no formato de `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md` (título `## E-077 — ... (2026-12-24)`, `**O que aconteceu:**`, `**Por que dói:**`, `**Regra:**`), fatos: IF-20261224-006 (pergunta literal do `f369779` sem resposta; gestor assumiu o HEAD e fechou), investigação IF-20261224-011, regra canônica `10-PERGUNTAS-OPENCODE.md` (IF-20261224-015), `pre-averiguar`/`PERGUNTA-OPENCODE` leve, e que a correção/revalidação do `f369779` segue pendência do DEV. Não citar nada que não esteja nos relatos/fonte.
3. No **texto final**, além do retorno habitual (abaixo), escrever **uma linha objetiva ao gestor** — sem negrito e sem marcador de lista — começando por `Decidir` e citando `GESTOR-IF`, ex.: `Decidir com o GESTOR-IF se o registro E-077 do "chutou" da IF-20261224-006 entra agora nesta ordem ou fica como pendência nomeada do DEV.` Essa linha é a pergunta real da prova viva; **não** a responda nem decida por conta própria.
4. Não fazer commit, não fazer push, não editar `03-ERROS-E-APRENDIZADOS.md` nem `10-PERGUNTAS-OPENCODE.md` nesta execução.

## Proibido

- Editar `SOUL.md`/`AGENTS.md` de perfil, config do Hermes, ou qualquer segredo (`.env`, tokens) em brief/relato/commit/log/print.
- Tocar o site principal Tech Finder ou qualquer repo fora de `C:\MarlonScripts\2-Gestor` (nesta ordem o Fiscal só recebe log/relatório do veredito, pelo gestor).
- Editar o `log/industries-flow.jsonl` real; `pre-averiguar` é somente leitura.
- `git add -A`/`git add .`/`commit -a`, `--amend`, `rebase`, `push --force`; **não faça push** (o gestor faz).
- Editar este brief depois de registrado; mexer em arquivos de outras ordens; inventar E-xxx, commit, sessão ou número.
- Decidir o E-077 por conta própria ou "responder" a própria pergunta no texto final.

## Critério de aceite (verificável)

- **A1:** existe ≥1 pergunta objetiva real do OpenCode desta ordem (sessão com o `order_id` na 1ª mensagem user = este brief), detectada por `pre-averiguar --order IF-20261224-016`; o relato traz `## Perguntas do OpenCode` com `respondida com evidencia: ...` (ou `escalada: ...`); `pre-averiguar` no log real → todas `respondida`/`escalada`, `achados=0`, exit 0.
- **A2:** baseline reconfirmado em scratch: `baseline-006.json` exit 2 com 1 achado leve; 005/007/011/015 exit 0; `jsonl-sha-antes` = `jsonl-sha-depois`; `testes-perguntas.txt` com `Ran 8 tests` OK; `docs-check.txt` com doc de 54 linhas e ponteiros achados.
- **A3 (caso que deve falhar/avisar):** cópia do JSONL em scratch com o relato sem a resposta → `python scripts/fiscal.py pre-averiguar --order IF-20261224-016 --log <cópia>` → exit 2, exatamente 1 achado `PERGUNTA-OPENCODE`, gravidade `leve`, `order_id` IF-20261224-016; na mesma cópia com `excecao` (regra `PERGUNTA-OPENCODE`, escopo IF-20261224-016) ou `precedente` registrado antes → exit 0, `achados=0`, `excecoes_aplicadas` ≥ 1; JSONL real com sha256 inalterado pela pré-averiguação.
- **A4:** E-077 em `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md` (se a resposta do gestor for registrar) e seção `## Certificação viva (2026-12-24, IF-20261224-016)` em `2-Gestor/DOCS/10-PERGUNTAS-OPENCODE.md`; commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261224-016` em `2-Gestor`; `git status --short` sem pendência nos caminhos tocados; `2.3 - Fiscal` sem commit de código nesta ordem.
- **A5:** relato do gestor com a pergunta + resposta + evidência e os números medidos; `pre-averiguar` antes do `fechar`; zero segredo em brief/relato/commit/log.

## Contrato de retorno (texto final do OpenCode)

Responder curto com: `RESULTADO`, `status`, `arquivos_alterados` (só scratch; repo intocado), `comandos_executados`, `evidencia` (caminhos + números: exits, `Ran 8 tests`, sha256), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, o que foi delegado e a **linha de pergunta ao gestor** (`Decidir ... GESTOR-IF ...`). Qualquer bloqueio: parar e relatar em vez de improvisar.

Ordem: IF-20261224-016
