# IF-20261224-018 — regras-sessao-unica-planejar-antes (brief)

- **order_id:** IF-20261224-018
- **Projeto:** IF (fluxo)
- **Origem:** DEV via MegaMan — fila aprovada, posição 20.923, "regras-sessao-unica-planejar-antes"; aprovada por NMarlon em 2026-12-24 09:48 ("quanto antes").
- **Repos do despacho (bases gravadas no despacho seq 426):**
  - `C:\MarlonScripts\2-Gestor` — base `b720279c9481cb9381c6cc98d942e3c19a3fc4aa` (remoto `origin`)
  - `C:\MarlonScripts\2.1 - Industries Flow` — base `c34158ae8161fde435390c3c7651b09a2ee28a0d` (sem remoto)
  - `C:\MarlonScripts\2.3 - Fiscal` — base `9e3499a7d5a06828a9fceecd2e8223155212fe31` (sem remoto)
- **Fora de repo (não commitável):** `C:\Users\Marlon\AppData\Local\hermes\profiles\<perfil>\SOUL.md` (11 perfis de gestor, lista no Escopo C).
- **Executor:** OpenCode (delegado via `oc-brief.ps1`, `OPENCODE-WORKSPACE`); o gestor registra, verifica na fonte, relata e fecha. Push é do gestor (não pedir, não fazer).
- **Teto de consumo (IF):** teto temporário dez/2026 = 110% mensal (exceção `TETO` seq 356, escopo IF, válida até 2027-01-01T02:59:59Z). Leitura 2026-12-25 00:10 BRT (`fiscal.py teto --json`): `percentual_atual=20.0`, `consumo_dia_pp=6.0`, `media_permitida_pp_dia=3.6842`, `projecao_fim=134.0`, `dias_restantes=19`, `gatilho=true` (calculado sobre 90%); a exceção suprime o TETO. Respeitar o Fluxo de Modelos Grátis Primeiro e gastar o mínimo (uma execução OpenCode). Se o fiscal bloquear por teto, parar e relatar sem contornar.

## Plano escrito e reavaliado (aprovado antes de executar)

Regra do NMarlon (2026-12-24): planejar antes sempre — plano por escrito no brief, registrado antes de qualquer commit, reavaliado/aprovado pelo gestor; condições de aceitação testáveis e ao menos um caso que deve falhar; bug/novidade fora do plano = replanejar. Este plano foi reavaliado e aprovado pelo gestor (MegaMan) antes de qualquer commit.

**Decisão de escopo:** gravar as 5 regras do NMarlon de 2026-12-24 onde os agentes realmente leem — os 11 `SOUL.md` de gestor (só via OpenCode delegado, com o texto literal neste brief) e o resumo de regras de 1 página do fluxo (`2.1 - Industries Flow\RESUMO-1-PAGINA.md`) — mais o canônico novo em `2-Gestor\DOCS\11-REGRAS-NMARLON-2026-12-24.md`, ponteiros/contradições nos docs de gestão, e o **gap real da pré-averiguação determinística** (hoje `pre-averiguar` só checa pergunta do OpenCode; passa a conferir mecanicamente o plano registrado antes da execução, com o caso que deve falhar).

## Contexto já verificado na fonte (NÃO re-investigue)

- **Já existe — `/goal` (regra 4):** `2-Gestor\DOCS\09-GOAL-OPENCODE.md` (ordem IF-20261224-012) já tem autorização, condições de aceitação verificáveis, teto de tempo/tokens, condição de parada, acionamento pela API e exemplos; ponteiro em `00-INDICE.md` (linha do `09-GOAL-OPENCODE.md`), `RESUMO-1-PAGINA.md` (seção `/goal do OpenCode (IF-20261224-012)`) e `00-INDICE.md` linha 22. **Não reescrever 09; só apontar.**
- **Já existe — perguntas do OpenCode (regra 3):** `2-Gestor\DOCS\10-PERGUNTAS-OPENCODE.md` (ordem IF-20261224-015): responder com evidência ou escalar; `fiscal.py pre-averiguar --order` e achado leve `PERGUNTA-OPENCODE` no `auditar`; certificação viva de ponta a ponta na ordem IF-20261224-016 (seção `## Certificacao viva` do doc, relato 016) e E-077 em `03-ERROS-E-APRENDIZADOS.md`. **Falta só:** prazo ("na hora") e limite da escalação ("só escopo, custo ou irreversível") e "sem resposta/ignorada/chutada = achado fiscal, nunca suposição silenciosa" — acrescentar 1 parágrafo curto no doc; o resto não se refaz.
- **Já existe — plano antes (regra 2, parcial):** `2.1 - Industries Flow\REGRAS.md` regra 4 ("Plano antes de executar. Escopo = o pedido literal...") e `2-Gestor\AGENTS.md` regra 9 ("Plano antes; fila aprovada. Todo trabalho planeja antes..."); 6 SOUL.md já pedem "Planejar antes de executar" (techfinder-p04, painel-p05, ctm-p06, macrohard-p16, plusplus-p17, curriculos-p18). **Falta:** plano por escrito reavaliado/aprovado pelo gestor antes de executar; OpenCode planeja e o gestor aprova antes da execução; bug/novidade fora do plano = replanejar antes de tocar.
- **NÃO existe — sessão única (regra 1):** nenhum doc/SOUL tem a regra; **contradizem-na** `2-Gestor\AGENTS.md` ("**Sessão e compactação.** Uma tarefa, uma sessão. Ao fechar a tarefa, grave o estado em `DOCS/` e comece sessão nova — compactação é exceção, não rotina.") e `2-Gestor\DOCS\07-GESTORES.md` ("**Sessão por tarefa.** ... tarefa nova pede sessão nova ... A escolha entre continuar a sessão ou abrir nova é avaliada por custo e continuidade — não é automática.") — as duas passam a dizer a regra nova.
- **NÃO existe — pré-averiguação do plano (regra 5):** `2.3 - Fiscal\scripts\fiscal.py` `pre-averiguar` (linhas ~1962-1994) só chama `avaliar_perguntas_ordem` (perguntas do OpenCode). O `auditar` tem F3 (brief depois do primeiro commit, leve) e F5 (prova de uso em ordem de produto), mas não há checagem da cadeia do plano registrado (brief/plano, order_id, sessão OpenCode, commit, relato, prova de uso) no `pre-averiguar`. `LEVE_CODES` atual (linha 35) = `CADEIA-TRAILER, F3, F5, F7, F11, PAPEL-GESTOR, MODELO` (achados de pré-averiguação como `PERGUNTA-OPENCODE` ficam fora dele: leves, sem pausa/reincidência).
- **Perfis de gestor (11) e SOUL.md atuais (bytes, sha256-12, nenhum tem "Regras do NMarlon"):** jessica-p03 3425 `92733ffa6aa9`; techfinder-p04 3611 `a38f6e717626`; painel-p05 5062 `a6897edf3e0c`; ctm-p06 4766 `96f3a5a822aa`; pdf-tts 1868 `731240fbc242`; matematico 542 `b431a538d450`; filefuse 2711 `ed008eac9929`; researcher 2872 `c248a3081785`; macrohard-p16 3717 `f25370d7be8f`; plusplus-p17 4026 `d4b8fcd58190`; curriculos-p18 3671 `4bd9a5efe79d`. NÃO tocar em `fiscal`, `manager-developer-hermes` (aposentado), `default` nem em `p05-painel` (resto).
- **Git:** `2-Gestor` origin/master = HEAD `b720279` (0/0), limpo exceto `cache/` não rastreado; `2.1` limpo; `2.3 - Fiscal` com **modificados não nossos** `estado/modelos-aplicados.json`, `estado/modelos-aviso.md`, `estado/modelos-vigentes.json` (vigia diário — **nunca stage/commit**).
- **Provas de uso / commits:** commit de agente via `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "<assunto>" -m "Ordem: IF-20261224-018" -- <caminhos explícitos>` rodado do cwd do repo (o script usa o repo do cwd). Proibidos `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`.

## Escopo único

### A. `2-Gestor\DOCS\11-REGRAS-NMARLON-2026-12-24.md` — arquivo novo (canônico)

Criar com o conteúdo literal abaixo, trocando só a tabela final pelos valores reais dos 11 SOUL.md depois da aplicação (perfil, bytes, sha256-12):

`````markdown
# 11 — Regras do NMarlon de 2026-12-24 (sessão, plano, perguntas, /goal, pré-averiguação)

> Documento canônico (ordem `IF-20261224-018`, posição 20.923 da fila aprovada; decisão do
> NMarlon em 2026-12-24 09:48 — “quanto antes”, via MegaMan). Onde houver dúvida sobre estas
> cinco regras, vale este arquivo; os demais só apontam para cá. `/goal` continua canônico em
> `09-GOAL-OPENCODE.md` e perguntas do OpenCode em `10-PERGUNTAS-OPENCODE.md`.

## 1. Uma sessão viva por gestor/projeto

Uma sessão viva por gestor/projeto. Sessão nova só se a viva quebrar, o contexto ficar enorme
ou ela começar a alucinar — e registre qual sessão carrega qual ordem.

- Substitui a regra antiga “uma tarefa, uma sessão” (`AGENTS.md`, `07-GESTORES.md`).
- Qual sessão carrega qual ordem fica registrado no `ponte-registro.jsonl` (`order_id` →
  `run_id`/`session_id`, quando houver) e no relato/caderno da ordem; a sessão do OpenCode
  (`ses_...`) fica na execução e no relato.

## 2. Planejar antes sempre

Plano por escrito, reavaliado/aprovado pelo gestor antes de executar. Em ordem que passe pelo
OpenCode, o OpenCode planeja e o gestor aprova o plano antes da execução. Bug ou novidade
fora do plano = replanejar antes de tocar.

- O plano registrado é o `brief` (evento `brief` do despachante; arquivo `briefs/AAAA-MM-DD-*.md`
  com a literal `Ordem: <order_id>`), registrado antes do primeiro commit da ordem.
- O `/goal` não substitui o plano aprovado (`09-GOAL-OPENCODE.md`).

## 3. Perguntas do OpenCode ao gestor

O gestor responde **na hora** as perguntas do OpenCode, dentro do escopo aprovado; escala ao
MegaMan/NMarlon **só** para escopo, custo ou decisão irreversível. Pergunta sem resposta,
ignorada ou chutada vira achado fiscal (`PERGUNTA-OPENCODE`, leve) — nunca suposição
silenciosa. O canal foi certificado de ponta a ponta na ordem `IF-20261224-016`
(`10-PERGUNTAS-OPENCODE.md`).

## 4. `/goal` do OpenCode autorizado com coleira

Autorizado com coleira: condição de aceitação verificável, teto de tempo ou tokens e condição
de parada escritos no texto do objetivo (inglês), extraídos do plano aprovado. Canônico:
`09-GOAL-OPENCODE.md` (regras, acionamento pela API, teto vigente e exemplos). Goal sem aceite
ou sem teto não se dispara.

## 5. Pré-averiguação determinística do plano

Antes de fechar a ordem, o gestor roda (somente leitura):

```text
python scripts\fiscal.py pre-averiguar --order <order_id>
```

O script confere mecanicamente o plano registrado antes da execução pelos elementos da cadeia:
brief/plano (evento `brief`, arquivo existente, antes do primeiro commit, com `Ordem: <order_id>`),
order_id (ordem registrada na fila aprovada), sessão OpenCode (sessão em `opencode.db` cujo
brief contém o `order_id`), commit (trailer `Ordem: <order_id>` em repo despachado), relato
(evento/arquivo/sha) e prova de uso (marcadores verificáveis na `evidencia`).

**Caso que deve falhar:** ordem sem plano registrado antes do primeiro commit é apontada como
`PLANO-NAO-REGISTRADO` (leve, fora de `LEVE_CODES` — não pausa nem reincide; `excecao`/`precedente`
eximem; exit 2 na pré-averiguação), nunca passa silenciosa. O fiscal de verdade (julgamento) é
o MegaMan, com checagem inteligente a cada 3h; o script determinístico aponta para revisão
humana e não absolve nem pune. Fonte ilegível sai `nao_verificado`, nunca número inventado.

## Aplicação (ordem IF-20261224-018)

- Gravadas aqui, em `2.1 - Industries Flow\RESUMO-1-PAGINA.md` (resumo de 1 página) e
  `REGRAS.md` (regra 25), `AGENTS.md` (regra 12 e seção de sessão), `07-GESTORES.md` (sessão)
  e `10-PERGUNTAS-OPENCODE.md` (prazo e limite de escalação).
- `SOUL.md` dos 11 perfis de gestor (escrito pelo OpenCode delegado pelo gestor, nunca pela
  ferramenta do Hermes) recebeu o bloco “Regras do NMarlon de 2026-12-24” apontando para este
  arquivo.
- `2.3 - Fiscal\scripts\fiscal.py`: `pre-averiguar` ganhou `avaliar_plano_ordem`; testes em
  `scripts\test_fiscal.py` provam o caso limpo e o caso que deve falhar.

## Registro de aplicação (perfis)

| Perfil | `SOUL.md` bytes | sha256 (12) |
|---|---|---|
| (preencher com os 11 valores reais depois da aplicação) | | |
`````

### B. `2-Gestor` — patches nos docs de gestão

1. `2-Gestor\DOCS\00-INDICE.md`: acrescentar após a linha do `10-PERGUNTAS-OPENCODE.md` na tabela "Rota rápida":
   `| "Sessão única, planejar antes, perguntas, /goal com coleira e pré-averiguação do plano (regras do NMarlon de 2026-12-24)?" | [\`11-REGRAS-NMARLON-2026-12-24.md\`](11-REGRAS-NMARLON-2026-12-24.md) (canônico) |`
2. `2-Gestor\DOCS\07-GESTORES.md`: substituir o bullet `**Sessão por tarefa.** ... — não é automática.` (linhas ~256-259) por:
   `- **Sessão.** Uma sessão viva por gestor/projeto (regra do NMarlon de 2026-12-24; ordem `IF-20261224-018`; canônico `11-REGRAS-NMARLON-2026-12-24.md`): sessão nova só se a viva quebrar, o contexto ficar enorme ou ela começar a alucinar — e registre qual sessão carrega qual ordem. Terminada a ordem inteira, o mesmo gestor segue no projeto na mesma sessão.`
3. `2-Gestor\DOCS\10-PERGUNTAS-OPENCODE.md`: inserir logo após o parágrafo de `## Regra` (antes de `## O que conta como pergunta objetiva`) o parágrafo:
   `**Prazo e limite da escalação (regra do NMarlon de 2026-12-24, ordem `IF-20261224-018`):** o gestor responde **na hora**, dentro do escopo aprovado; escala ao MegaMan/NMarlon **só** para escopo, custo ou decisão irreversível. Pergunta sem resposta, ignorada ou chutada vira achado fiscal (`PERGUNTA-OPENCODE`, leve) — nunca suposição silenciosa. Regra completa: `11-REGRAS-NMARLON-2026-12-24.md`.`
4. `2-Gestor\AGENTS.md`:
   - Trocar o parágrafo `**Sessão e compactação.** ... Não releia o que já está resumido em documento.` por:
     `**Sessão.** Uma sessão viva por gestor/projeto. Sessão nova só se a viva quebrar, o contexto ficar enorme ou ela começar a alucinar — e registre qual sessão carrega qual ordem (regra do NMarlon de 2026-12-24; `DOCS/11-REGRAS-NMARLON-2026-12-24.md`). Ao fechar a ordem, grave o estado em `DOCS/`; não abra sessão nova só porque a ordem terminou. Ordem de leitura para gastar menos contexto: `DOCS/00-INDICE.md` → a seção da tarefa → o arquivo citado. O canal `DOCS/08-GERENTE/PARA-GESTORES.md` foi aposentado junto com o cargo de Gerente (2026-12-23); escalação de exceção vai ao **MegaMan**. Não releia o que já está resumido em documento.`
   - Acrescentar como item 12 em `## Regras permanentes` (após a regra 11):
     `12. **Regras do NMarlon de 2026-12-24 (ordem IF-20261224-018).** (a) Uma sessão viva por gestor/projeto — sessão nova só se a viva quebrar, o contexto ficar enorme ou alucinar, registrando qual sessão carrega qual ordem. (b) Planejar antes sempre: plano por escrito, reavaliado/aprovado pelo gestor antes de executar; OpenCode planeja e o gestor aprova antes da execução; bug ou novidade fora do plano = replanejar antes de tocar. (c) Perguntas do OpenCode respondidas na hora, dentro do escopo aprovado; escalar ao MegaMan/NMarlon só escopo, custo ou irreversível; pergunta sem resposta, ignorada ou chutada vira achado fiscal, nunca suposição silenciosa. (d) `/goal` do OpenCode autorizado com coleira — condição de aceitação verificável, teto de tempo ou tokens e condição de parada (`DOCS/09-GOAL-OPENCODE.md`). (e) Antes de fechar, `python scripts/fiscal.py pre-averiguar --order <order_id>` (em `2.3 - Fiscal`) confere o plano registrado — brief/plano, order_id, sessão OpenCode, commit, relato e prova de uso; ordem sem plano registrado antes do primeiro commit é apontada (`PLANO-NAO-REGISTRADO`, leve). Canônico: `DOCS/11-REGRAS-NMARLON-2026-12-24.md`.`

### C. `SOUL.md` dos 11 perfis de gestor (fora de repo; só OpenCode)

Arquivos `C:\Users\Marlon\AppData\Local\hermes\profiles\<perfil>\SOUL.md` para: `jessica-p03`, `techfinder-p04`, `painel-p05`, `ctm-p06`, `pdf-tts`, `matematico`, `filefuse`, `researcher`, `macrohard-p16`, `plusplus-p17`, `curriculos-p18`. **Acrescentar** (sem remover nem alterar o restante) ao final do arquivo, prefixado por duas linhas em branco, o bloco literal abaixo (UTF-8 sem BOM, newline `\n`):

`````markdown
## Regras do NMarlon de 2026-12-24 (canônico: `2-Gestor\DOCS\11-REGRAS-NMARLON-2026-12-24.md`)

1. **Sessão:** uma sessão viva por gestor/projeto; sessão nova só se a viva quebrar, o contexto ficar enorme ou ela começar a alucinar — registre qual sessão carrega qual ordem.
2. **Plano antes sempre:** plano por escrito, reavaliado/aprovado pelo gestor antes de executar; OpenCode planeja e o gestor aprova antes da execução; bug ou novidade fora do plano = replanejar antes de tocar.
3. **Perguntas do OpenCode:** responder na hora, dentro do escopo aprovado; escalar ao MegaMan/NMarlon só escopo, custo ou irreversível; pergunta sem resposta, ignorada ou chutada vira achado fiscal — nunca suposição silenciosa (`DOCS\10-PERGUNTAS-OPENCODE.md`).
4. **`/goal` com coleira:** autorizado com condição de aceitação verificável, teto de tempo ou tokens e condição de parada (`DOCS\09-GOAL-OPENCODE.md`).
5. **Pré-averiguação:** antes de fechar, `python scripts\fiscal.py pre-averiguar --order <order_id>` (em `C:\MarlonScripts\2.3 - Fiscal`) confere o plano registrado (brief/plano, order_id, sessão OpenCode, commit, relato e prova de uso); ordem sem plano registrado antes do primeiro commit é apontada (`PLANO-NAO-REGISTRADO`), nunca passa silenciosa.
`````

- Gravar evidência em `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\if-20261224-018\soul-evidencias.txt` com, por perfil: bytes antes/depois, sha256 antes/depois, `grep -c` do título do bloco (=1). Não tocar em nenhum outro arquivo do perfil.
- Gate: se a escrita for bloqueada, **pare o item e reporte a mensagem e o caminho**; não contorne.
- A tabela final do doc 11 é preenchida com os bytes/sha256-12 depois da aplicação.

### D. `2.1 - Industries Flow` — resumo de 1 página e regra transversal

1. `2.1 - Industries Flow\RESUMO-1-PAGINA.md`: inserir logo depois da abertura (antes de `## Canal e papéis`) a seção:
   `## Regras do NMarlon de 2026-12-24 (canônico: `2-Gestor\DOCS\11-REGRAS-NMARLON-2026-12-24.md`)` + os 5 bullets abaixo (texto literal) e atualizar a linha `**Atualizado:**` para citar `IF-20261224-018`:
   - `- **Sessão:** uma sessão viva por gestor/projeto; sessão nova só se a viva quebrar, o contexto ficar enorme ou ela começar a alucinar — registre qual sessão carrega qual ordem.`
   - `- **Plano antes sempre:** plano por escrito, reavaliado/aprovado pelo gestor antes de executar; OpenCode planeja e o gestor aprova antes da execução; bug ou novidade fora do plano = replanejar antes de tocar.`
   - `- **Perguntas do OpenCode:** respondidas na hora, dentro do escopo aprovado; escala ao MegaMan/NMarlon só escopo, custo ou irreversível; pergunta sem resposta, ignorada ou chutada vira achado fiscal (`PERGUNTA-OPENCODE`) — nunca suposição silenciosa.`
   - `- **`/goal` com coleira:** autorizado com condição de aceitação verificável, teto de tempo ou tokens e condição de parada (`DOCS\09-GOAL-OPENCODE.md`).`
   - `- **Pré-averiguação determinística:** antes de fechar, `python scripts\fiscal.py pre-averiguar --order <order_id>` (em `2.3 - Fiscal`) confere o plano registrado — brief/plano, order_id, sessão OpenCode, commit, relato e prova de uso; ordem sem plano registrado antes do primeiro commit é apontada (`PLANO-NAO-REGISTRADO`, leve) e nunca passa silenciosa.`
2. `2.1 - Industries Flow\REGRAS.md`: acrescentar a regra 25 (após a 24) com o texto:
   `25. **Regras do NMarlon de 2026-12-24 (ordem `IF-20261224-018`):** uma sessão viva por gestor/projeto (sessão nova só se a viva quebrar, o contexto ficar enorme ou alucinar, registrando qual sessão carrega qual ordem); planejar antes sempre (plano por escrito reavaliado/aprovado pelo gestor antes de executar; OpenCode planeja e o gestor aprova antes da execução; bug/novidade fora do plano = replanejar antes de tocar); perguntas do OpenCode respondidas na hora no escopo aprovado e escaladas ao MegaMan/NMarlon só em escopo, custo ou irreversível (sem resposta, ignorada ou chutada = achado fiscal, nunca suposição silenciosa; canal certificado em `IF-20261224-016`); `/goal` do OpenCode autorizado com coleira (condição de aceitação verificável, teto de tempo ou tokens e condição de parada; `2-Gestor\DOCS\09-GOAL-OPENCODE.md`); pré-averiguação determinística antes de fechar (`python scripts\fiscal.py pre-averiguar --order <order_id>`, em `2.3 - Fiscal`) confere o plano registrado — brief/plano, order_id, sessão OpenCode, commit, relato e prova de uso — e aponta ordem sem plano registrado antes do primeiro commit (`PLANO-NAO-REGISTRADO`, leve; nunca passa silenciosa). Canônico: `2-Gestor\DOCS\11-REGRAS-NMARLON-2026-12-24.md`.` e citar a ordem na linha `Atualizado:` do cabeçalho.

### E. `2.3 - Fiscal` — pré-averiguação determinística do plano + testes

Implementar em `scripts\fiscal.py` (stdlib, somente leitura; **não** gravar evento, **não** alterar `auditar`):

- Constante `PLANO_NAO_REGISTRADO = "PLANO-NAO-REGISTRADO"` (achado **leve**, **fora** de `LEVE_CODES` — não pausa nem reincide; `excecao`/`precedente` eximem).
- Função `avaliar_plano_ordem(paths, eventos, order_id, now_dt) -> dict` com chaves `order_id`, `plano`, `achados`, `nao_verificado`.
- `plano` com: `ordem_registrada` (bool), `brief_registrado` (bool), `brief_ts` (ISO|null), `brief_arquivo_existe` (bool), `brief_com_order_id` (bool), `primeiro_commit_ts` (ISO UTC|null), `primeiro_commit_sha` (str|null), `brief_antes_do_primeiro_commit` (bool|null), `commits_com_trailer` (int), `sessao_opencode` (list[str]), `relato_registrado` (bool), `prova_de_uso` (list[str]).
- Lógica: (1) ordem no log (senão `nao_verificado`); (2) commits `base..HEAD` de cada repo do `despacho` da ordem (`fl.git_commits_interval`), primeiro commit = menor data; `commits_com_trailer` = commits com `order_id` em `fl.trailers_ordem`; (3) evento(s) `brief` da ordem: menor `ts` legível, arquivo existe, contém `Ordem: <order_id>`; (4) `brief_antes_do_primeiro_commit` = `None` se não há commit (acrescentar `nao_verificado`), senão `True` se existe brief legível com `ts <= primeiro commit` e arquivo existe, senão `False` **e** achado `PLANO-NAO-REGISTRADO` (leve, projeto de `projeto_do_order`, `order_id`, evidência citando `brief_ts`/primeiro commit/sha curto ou "nenhum evento brief/plano registrado"; se arquivo do brief sumiu, citar o caminho); (5) `sessao_opencode`: mesma janela/heurística de `avaliar_perguntas_ordem` (`session_message` type=user com `order_id` nos primeiros 600 chars; janela `ordem.ts − 1h` até `fechamento.ts + 10min` ou `now`), `opencode.db` ausente/ilegível → `nao_verificado`, nunca quebrar; (6) último evento `relato` da ordem com arquivo existente e sha256 igual → `relato_registrado`; `prova_de_uso` = `provas_de_uso(extrair_evidencia(texto), [pasta_do_relato, *repos_bases])`; (7) `cmd_pre_averiguar` chama as duas funções, acrescenta `res["plano"]`, `res["achados"]` e `res["nao_verificado"]`, aplica exceções como já faz, mantém exit `2` se houver achado / `0` se não, e imprime na saída texto uma linha `plano: ordem=... brief=... brief_antes_do_primeiro_commit=... sessao_opencode=N commits_com_trailer=N relato=... prova_de_uso=N`.
- Testes em `scripts\test_fiscal.py`, classe nova `PlanoPreAveriguacaoTest` (fixtures temporárias, como as demais; **não** tocar no log real): (a) caso limpo (brief antes do commit, sessão OpenCode com o `order_id` no brief, commit com trailer, relato com prova) → `pre-averiguar --order` exit 0, `achados=[]`, `plano.brief_antes_do_primeiro_commit is True`, `sessao_opencode` não vazio, `commits_com_trailer>=1`, `relato_registrado is True`, `prova_de_uso` não vazio; (b) **caso que deve falhar 1:** commit datado no passado (ex.: `GIT_AUTHOR_DATE`/`GIT_COMMITTER_DATE` ou `git commit --date`) e brief registrado depois → exit 2, exatamente 1 achado `PLANO-NAO-REGISTRADO` leve do `order_id`, `plano.brief_antes_do_primeiro_commit is False`, evidência cita o primeiro commit; `sha256` do JSONL antes = depois; (c) **caso que deve falhar 2:** ordem com commit e sem evento `brief` (`setup_completo(brief=False)`) → exit 2 com `PLANO-NAO-REGISTRADO` leve; (d) `excecao --regra PLANO-NAO-REGISTRADO --escopo <oid>` antes → exit 0, `achados=[]`, `excecoes_aplicadas>=1`; (e) sem `opencode.db`/sessão → `nao_verificado`, sem crash. Rodar `python scripts\test_fiscal.py PlanoPreAveriguacaoTest -v` e `python scripts\test_fiscal.py PerguntasOpenCodeTest -v` (devem passar; `PerguntasOpenCodeTest` não pode quebrar com o campo/código novo).
- Docs: acrescentar em `2.3 - Fiscal\DOCS\CHECAGENS-F1-F14.md` uma seção curta "Achados de pré-averiguação (não são F1–F14)" citando `PERGUNTA-OPENCODE` (IF-20261224-015) e `PLANO-NAO-REGISTRADO` (IF-20261224-018): leves, fora de `LEVE_CODES`, sem pausa/reincidência, eximidos por `excecao`/`precedente`, apontados por `fiscal.py pre-averiguar --order`; e a linha do comando `pre-averiguar` na lista de comandos de `FASE-0.md` (mantendo o resto intacto).

### F. Commits (por repo, trailer `Ordem: IF-20261224-018`, autor `OPENCODE-WORKSPACE`)

- `2-Gestor`: `DOCS/11-REGRAS-NMARLON-2026-12-24.md`, `DOCS/00-INDICE.md`, `DOCS/07-GESTORES.md`, `DOCS/10-PERGUNTAS-OPENCODE.md`, `AGENTS.md`.
- `2.1 - Industries Flow`: `RESUMO-1-PAGINA.md`, `REGRAS.md`.
- `2.3 - Fiscal`: `scripts/fiscal.py`, `scripts/test_fiscal.py`, `DOCS/CHECAGENS-F1-F14.md`, `DOCS/FASE-0.md`.
- **Não** commitar `estado/modelos-*` (modificação do vigia) nem arquivos do brief/relato (o gestor commita depois). **Não** fazer push.

## Proibido

- Tocar no site principal Tech Finder, em repos de projeto, em `2-Gestor/briefs/` (o gestor cuida), em perfis `fiscal`/`manager-developer-hermes`/`default`/`p05-painel` ou em qualquer `.env`/segredo (nem imprimir).
- Reescrever `09-GOAL-OPENCODE.md` ou a parte já feita de `10-PERGUNTAS-OPENCODE.md`; duplicar as 5 regras longas em outros lugares (só o canônico 11 + resumo de 1 página + parcela de AGENTS/SOUL/REGRAS como acima).
- Alterar `auditar` (F1–F14) ou `despachante.py` nesta ordem; mudar `LEVE_CODES`; incluir `PLANO-NAO-REGISTRADO` ou `PERGUNTA-OPENCODE` em `LEVE_CODES`.
- Editar este brief; `git add -A`/`git add .`/`commit -a`, `--amend`, `rebase`, `push --force`; push; tarefa em background sem esperar; heredoc em sessão unattended (grave scripts em arquivo).
- Inventar saída/medição; se algo falhar (gate/permissão/teste), parar o item e relatar.

## Critério de aceite (verificável)

1. **A1 (docs):** `11-REGRAS-NMARLON-2026-12-24.md` existe com as 5 regras + tabela dos 11 perfis preenchida; `grep -n "11-REGRAS-NMARLON-2026-12-24"` acha ponteiros em `00-INDICE.md`, `AGENTS.md`, `07-GESTORES.md`, `10-PERGUNTAS-OPENCODE.md`, `RESUMO-1-PAGINA.md`, `REGRAS.md`; `AGENTS.md` não contém mais "Uma tarefa, uma sessão"; `07-GESTORES.md` não contém mais "**Sessão por tarefa.**".
2. **A2 (SOUL 11):** os 11 `SOUL.md` contêm exatamente uma vez `## Regras do NMarlon de 2026-12-24`; demais linhas originais preservadas (bytes depois > bytes antes); hashes antes/depois em `soul-evidencias.txt`; nenhum outro arquivo de perfil alterado.
3. **A3 (fiscal — caso limpo):** `python scripts\test_fiscal.py PlanoPreAveriguacaoTest -v` OK (inclui o caso limpo); `python scripts\test_fiscal.py PerguntasOpenCodeTest -v` OK.
4. **A4 (fiscal — caso que deve falhar):** o teste do brief-depois-do-commit e o do sem-brief saem exit 2 com exatamente `PLANO-NAO-REGISTRADO` leve; a exceção exime; JSONL real intocado (sha256 antes = depois); `python scripts\fiscal.py pre-averiguar --order IF-20261221-999 --json --opencode-db <inexistente>` não quebra (não inventa número; `nao_verificado`).
5. **A5 (commits):** em cada repo, `git log -1 --format='%h %an | %s'` + corpo com `Ordem: IF-20261224-018`; `git diff --name-only <base>..HEAD` = só os arquivos do Escopo; `git status --short` limpo nos caminhos da ordem; `2.3 - Fiscal` mantém só `estado/modelos-*` modificados (não staged).
6. **A6 (retorno):** texto final curto com RESULTADO/status/arquivos_alterados/comandos_executados/evidencia/nao_testado/riscos/proximo_passo/Onde está registrado + `Ordem: IF-20261224-018`; citar hashes dos commits e saída dos testes.

## Contrato de retorno

Responder curto, em português: `RESULTADO`, `status`, `arquivos_alterados` (por repo, com hash do commit), `comandos_executados`, `evidencia` (saiu OK/FAIL, `Ran N tests`, bytes/shas dos SOUL, greps), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, o que foi delegado e qualquer bloqueio (parar e relatar em vez de improvisar).

Ordem: IF-20261224-018
