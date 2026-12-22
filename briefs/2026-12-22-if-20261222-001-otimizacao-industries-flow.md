# Ordem IF-20261222-001 · Otimização do Industries Flow (fila aprovada, origem DEV via MegaMan)

**Data:** 2026-12-22 · **Ordem:** `IF-20261222-001` · **Aprovada:** NMarlon 2026-12-21 23:49, reforçada 23:50; adendos 23:51 e 2026-12-22 00:05 · **Fila:** aprovada · **Projeto:** IF · **Origem:** DEV via MegaMan
**Repos despachados:** `C:\MarlonScripts\2.1 - Industries Flow`, `C:\MarlonScripts\2-Gestor`, `C:\MarlonScripts\2.3 - Fiscal`
**Trailer obrigatório em todo commit desta ordem:** linha própria `Ordem: IF-20261222-001`.

## RESULTADO ESPERADO

O novo fluxo do Industries Flow implementado e pronto, com TODOS os docs atualizados com a nova regra e sem contradição com a antiga:

1. **MegaMan despacha direto ao gestor do projeto.** Projeto sem gestor: criar gestor ou mandar direto ao OpenCode via sessão do projeto.
2. **Gerente sai do caminho normal;** só entra em exceção (gestor travado, quebra de regra, conflito entre projetos).
3. **Brief por referência:** a ordem é o brief; o gestor registra `order_id` no Fiscal por script e executa, sem reescrever a ordem.
4. **Regras em resumo de 1 página** que toda sessão lê, em vez de skills/docs inteiras a cada vez.
5. **Verificação só pelo fiscal-script determinístico;** gestor relata em formato curto e fixo; MegaMan lê só resumo e veredito.
6. **Correção de quebra de regra continua enfileirada para quem faltou,** sem Gerente no meio.
7. **Timeout do oc-brief proporcional à ordem** (não matar em 600 s ordem longa).
8. **Modo Direto registrado nos docs:** urgente supervisionado pelo NMarlon roda em paralelo, sem fila/brief/fiscal e sem pausar o Industries Flow se possível; ele revisa e analisa.

**Adendo 2026-12-21 23:51 — TEMPO MORTO NÃO PODE ACONTECER (NMarlon):** ordem autorizada parada sem trabalhar é tempo morto inaceitável. O fluxo tem que saber a todo momento se a fila está atualizando, se pode receber atualização/despacho, e despachar a próxima pendente assim que liberar, dentro da janela autorizada. Incluir:
- status da fila sempre fresco (concluída/bloqueada atualizada na hora, sem status velho de "rodando");
- detecção de ociosidade com despacho automático da próxima de outro projeto pela **regra do rio** (rio contorna a pedra: projeto travado/pausado não segura a fila; só o NMarlon ou destravamento comprovado retoma o pausado; autorização registrada — NMarlon 2026-12-21 22:25);
- alerta se houver pendente autorizada e nada rodando por mais de poucos minutos.
Registrar nos docs e implementar no despachante/Fiscal o que for verificável por script.

**Adendo 2026-12-22 00:05 — SOUL/AGENTS:** vale a autorização do NMarlon de 2026-12-21 23:45, registrada na fila: **`SOUL.md`/`AGENTS.md` de perfil só via OpenCode delegado pelo gestor (brief, commit, auditoria do fiscal), nunca pela ferramenta do Hermes Agent.** O trecho da ordem que mandava seguir pelo workaround de docs do projeto ficou superado por essa autorização; os docs atualizados devem refletir a regra autorizada, sem contradição.

## DOCS A ATUALIZAR (critério de pronto)

- **Pasta central `2.1 - Industries Flow`:** `README.md`, `MAPA.md`, `REGRAS.md` + criar `RESUMO-1-PAGINA.md` (resumo de 1 página que toda sessão lê).
- **`2-Gestor`:** regras do Gerente e dos gestores: `AGENTS.md`, `DOCS/07-GESTORES.md`, `DOCS/08-GERENTE/REGRAS.md`, `DOCS/08-GERENTE/PARA-GESTORES.md`, `DOCS/08-GERENTE/REGRAS-DE-ESCRITA-AGENTS-E-SOUL.md`, `DOCS/00-INDICE.md`, `DOCS/01-PROTOCOLO.md` e `Definições Oficiais Manuais/Dos GERENTES.md` (emenda operacional autorizada pelo DEV nesta ordem).
- **`2.3 - Fiscal` se afetado:** `DOCS/REGRAS.md`, `DOCS/DESENHO.md`, `README.md`, `DOCS/FASE-0.md`, `DOCS/JSONL.md` (e `DOCS/CHECAGENS-F1-F14.md` se a redação precisar acompanhar).
- **Qualquer outro doc que ainda mande toda ordem passar pelo Gerente** (auditar por grep e corrigir; não deixar contradição com a regra antiga).
- **Não editar** `SOUL.md`/`AGENTS.md` de perfil pela ferramenta do Hermes Agent. Se algum perfil precisar de SOUL/AGENTS, isso vai por brief ao OpenCode (regra autorizada acima); nesta ordem não há alteração de perfil prevista.

## ESCOPO OPENCODE (executar — código, testes e docs técnicos do Fiscal)

Delegado pelo gestor do fluxo ao OpenCode (`OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`). **Não tocar** nos docs de governança/regra (2.1 README/MAPA/REGRAS/RESUMO; 2-Gestor AGENTS/DOCS; 2.3 Fiscal DOCS/REGRAS.md/DESENHO.md/README.md) — o gestor do fluxo escreve. **Não tocar** `log/industries-flow.jsonl` nem `relatorios/`. **Não rodar** despachante/fiscal contra o log real (só a suíte de testes, com logs temporários). **Não fazer push** (o gestor faz o push do 2-Gestor).

### 1. `C:\MarlonScripts\2-Gestor\scripts\oc-brief.ps1` — timeout proporcional, não matar ordem longa em 600 s

- Adicionar parâmetro `-TimeoutSec` (int; `0`/ausente = automático proporcional ao tamanho do brief): `timeout = min(7200, max(900, 300 + [int]($prompt.Length / 20)))` segundos. Ex.: brief de 28.000 chars → ~1.700 s (~28 min); 100.000 chars → ~2 h (teto 7200 s).
- Adicionar `-Detach`: em vez de esperar no processo chamador, inicia o trabalho (`opencode run`, mesmo brief/log) num processo filho oculto e retorna imediatamente, gravando o PID em `<LogPath>.pid`; o filho grava o exit code em `<LogPath>.exit` ao terminar. O timeout proporcional continua valendo no filho, que em timeout encerra a árvore do `opencode-cli` (taskkill /T /F) e grava exit 124.
- Adicionar `-Check`: valida caminhos e parâmetros, calcula e imprime `[oc-brief] check ok timeout=<segundos> chars=<n>` e sai 0 **sem** chamar o OpenCode (serve para provar o timeout proporcional sem gastar execução).
- Manter o comportamento atual (prompt por stdin, `--auto`, `--archived`, log UTF-8 sem BOM, `-Dir`, `-Brief`, `-LogPath`, `-Agent`, `-NoAuto`, `-Standalone`, `-PrintLogs`) e o caminho feliz sem `-Detach`/`-Check` compatível.
- Atualizar o comentário de uso no topo do script com os parâmetros novos e a regra: ordem longa usa timeout proporcional/background, não é morta aos 600 s.

### 2. `C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py` (+ `fiscal.py` se necessário) — fluxo novo e tempo morto

Manter compatibilidade com os eventos já gravados e com a suíte atual. Mudanças aditivas:

a) **Ator `megaman` e despacho direto do MegaMan ao gestor.** Aceitar `--ator megaman` em `registrar-ordem`, `despachar`, `brief`, `relato`, `falha-push`, `fechar`, `retomar` (default continua `gerente` para não quebrar chamadas antigas; `brief`/`relato` mantêm `gerente|gestor` e ganham `megaman`). O evento passa a gravar o ator escolhido. A contagem de cadência do Fiscal (3 despachos desde o último veredito) e o `despachos_desde_ultimo_veredito` do `status` passam a contar `despacho` de `ator` em (`gerente`, `megaman`).

b) **Brief por referência.** `registrar-ordem` aceita `--arquivo-ordem <caminho>` e grava `arquivo_ordem` no evento `ordem` (e seu sha256). `brief` aceita `--da-ordem` (mutuamente exclusivo com `--arquivo`): resolve o `arquivo_ordem` da ordem e registra o evento `brief` com o caminho/sha desse arquivo — o gestor registra o `order_id` no Fiscal e executa sem reescrever a ordem. Validações claras quando `--da-ordem` não tem `arquivo_ordem` na ordem.

c) **`status` sempre fresco.** Manter as chaves atuais e acrescentar, por ordem, `estado` (`pendente` | `em_execucao` | `concluida` | `bloqueada`), `atualizado_em` (ISO do último evento que toca a ordem) e `motivo_bloqueio` quando houver; acrescentar no topo `atualizado_em` (ISO do último evento do log), `fresco: true` e `proxima_aprovada` (próxima ordem aprovada não despachada de projeto não pausado, ou `null`). Regra do estado: `fechada` → `concluida`; projeto pausado e ordem despachada não fechada → `bloqueada` (não contar como `em_execucao`); despachada não fechada e projeto não pausado → `em_execucao`; senão `pendente`. `em_execucao` deixa de listar ordem de projeto pausado (bloqueada). Nunca retornar "rodando"/em execução para ordem fechada ou bloqueada.

d) **Detecção de ociosidade + regra do rio.** Novo subcomando `ociosidade [--limite-min N] [--json] [--now ISO] [--auto-despachar --repo <caminho> ... --gestor <nome>]`:
   - Considera "pendente autorizada" a ordem `fila: aprovada` sem `despacho` cujo projeto não está pausado.
   - `ocioso = true` quando há pendente autorizada, não há ordem em execução (em projeto não pausado) e o tempo desde a última atividade relevante (último evento da fila/ordem/despacho/fechamento/veredito) até agora > `--limite-min` (default 5).
   - Saída JSON: `ocioso`, `alerta`, `limite_min`, `minutos_ocioso`, `pendentes` (order_id/projeto), `proxima` (a próxima aprovada de **outro projeto** — pela regra do rio, pulando projeto pausado/bloqueado — ou a primeira pendente se não houver de outro), `em_execucao`, `pausa`.
   - Exit code: `4` quando `alerta` verdadeiro (há pendente autorizada e nada rodando além do limite), `0` caso contrário (sem pendente/vazio ou dentro do limite). Documentar o exit 4.
   - `--auto-despachar` (com `--repo` e `--gestor` obrigatórios nesse modo): despacha automaticamente `proxima` usando os repos informados (base = HEAD atual), respeitando pausa e um-por-projeto, imprime o resultado e sai 0; sem `--repo` imprime a linha de comando sugerida e sai 4.
   - Atualizar/estender `scripts/test_fiscal.py`: testes novos para (i) status estado/fresco, ordem fechada não em execução, pausa vira bloqueada; (ii) ociosidade com alerta/exit 4 e sem alerta/exit 0; (iii) auto-despacho pela regra do rio pula projeto pausado e escolhe a próxima de outro projeto; (iv) brief `--da-ordem` e `--arquivo-ordem`; (v) ator `megaman` em registrar/despachar/brief/relato/fechar e contagem de cadência. Manter TODOS os testes atuais passando.

### 3. Docs técnicos do Fiscal (delegados junto com o código)

- `2.3 - Fiscal\DOCS\FASE-0.md`: comandos novos (`--arquivo-ordem`, `brief --da-ordem`, `ociosidade`, `--ator megaman`), campos novos do `status`, exit codes (incluir 4), cadência contando `megaman`.
- `2.3 - Fiscal\DOCS\JSONL.md`: `ator` passa a poder ser `megaman`; `ordem.arquivo_ordem`; nota de que o brief pode ser a própria ordem por referência.
- `2.3 - Fiscal\DOCS\CHECAGENS-F1-F14.md`: só se alguma redação precisar acompanhar (F1 já aceita `MEGAMAN`; F3/F7 não mudam: o brief continua sendo arquivo em `briefs/AAAA-MM-DD-*.md`, registrado antes do primeiro commit, com sha estável).

### 4. Commits OpenCode

- Primeiro `git status --short` nos dois repos; `git add` por caminho explícito; proibido `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`.
- Identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; toda mensagem com trailer em linha própria `Ordem: IF-20261222-001`.
- Commits separados por assunto (ex.: `feat(despachante): status fresco, ociosidade/regra do rio, brief por referencia e ator megaman` em 2.3 Fiscal; `feat(scripts): oc-brief com timeout proporcional e modo detach` em 2-Gestor; commits de docs técnicas se aplicável). Working tree deve terminar limpo (fora ignorados).
- **Não fazer push** em nenhum repo nesta etapa.

## FORA DO ESCOPO OPENCODE (o gestor do fluxo escreve e commita)

- `2.1 - Industries Flow\README.md`, `MAPA.md`, `REGRAS.md`, novo `RESUMO-1-PAGINA.md`.
- `2-Gestor\AGENTS.md`, `DOCS\07-GESTORES.md`, `DOCS\08-GERENTE\REGRAS.md`, `DOCS\08-GERENTE\PARA-GESTORES.md`, `DOCS\08-GERENTE\REGRAS-DE-ESCRITA-AGENTS-E-SOUL.md`, `DOCS\00-INDICE.md`, `DOCS\01-PROTOCOLO.md`, `Definições Oficiais Manuais\Dos GERENTES.md`, e qualquer outro doc de governança que ainda mande toda ordem passar pelo Gerente.
- `2.3 - Fiscal\DOCS\REGRAS.md`, `DOCS\DESENHO.md`, `README.md` (regra/cargo), exceto o que estiver na seção 3 acima.
- `brief`/`relato`/log/veredito.

## CONTEÚDO MÍNIMO QUE OS DOCS DEVEM REFLETIR (para o gestor do fluxo e para consistência do OpenCode)

- Cadeia normal: `DEV ↔ MegaMan → Gestor do projeto → OpenCode`; Fiscal é script determinístico fora da hierarquia. MegaMan despacha direto ao gestor do projeto; projeto sem gestor: criar gestor ou mandar direto ao OpenCode via sessão do projeto.
- Gerente só em exceção: gestor travado, quebra de regra, conflito entre projetos; não é caminho normal, não roteia toda ordem.
- Brief por referência: a ordem é o brief; gestor registra `order_id` no Fiscal por script e executa, sem reescrever a ordem.
- Toda sessão lê o resumo de 1 página (`2.1 - Industries Flow\RESUMO-1-PAGINA.md`) primeiro; docs completas só sob demanda.
- Verificação só pelo fiscal-script determinístico; gestor relata em formato curto e fixo; MegaMan lê só resumo e veredito.
- Correção de quebra de regra enfileirada para quem faltou, sem Gerente no meio.
- Timeout do `oc-brief` proporcional à ordem; ordem longa não é morta em 600 s.
- Modo Direto: urgente supervisionado pelo NMarlon, em paralelo, sem fila/brief/fiscal e sem pausar o Industries Flow se possível; ele revisa e analisa.
- Tempo morto: status da fila sempre fresco; ociosidade detectada e despacho automático da próxima de outro projeto pela regra do rio; alerta quando há pendente autorizada e nada rodando por mais de poucos minutos.
- `SOUL.md`/`AGENTS.md` de perfil: só via OpenCode delegado pelo gestor (brief, commit, auditoria do fiscal), nunca pela ferramenta do Hermes Agent.
- Commit sempre + push sempre onde houver remoto; push falho relatado; repo sem remoto nomeado como tal.

## CRITÉRIO DE ACEITE (verificável)

1. Norma nova vigente em `2.1\README.md`, `2.1\MAPA.md`, `2.1\REGRAS.md`, `2.1\RESUMO-1-PAGINA.md`, `2-Gestor\AGENTS.md`, `2-Gestor\DOCS\07-GESTORES.md`, `2-Gestor\DOCS\08-GERENTE\REGRAS.md`, `Dos GERENTES.md` e docs do Fiscal afetadas; `grep` não acha nenhuma regra vigente mandando toda ordem passar pelo Gerente (menções históricas datadas podem ficar, marcadas como histórico).
2. `2.3 - Fiscal\scripts\despachante.py`: `status` com `estado`/`atualizado_em`/`fresco`/`proxima_aprovada`, `ociosidade` com exit 4 e `--auto-despachar`, `brief --da-ordem`, `--ator megaman`; `python scripts\test_fiscal.py` todo verde (informar contagem).
3. `2-Gestor\scripts\oc-brief.ps1`: `-TimeoutSec` proporcional automático, `-Detach`, `-Check`; provar com `-Check` (ex.: brief de 28k chars → timeout ~1700 s > 600 s) sem chamar o OpenCode; caminho normal preservado.
4. Commits de OpenCode em 2.3 Fiscal e 2-Gestor com trailer `Ordem: IF-20261222-001`, identidade `OPENCODE-WORKSPACE`, `git status --short` limpo.
5. Relato do gestor com `order_id`, campos do contrato (RESULTADO, status, arquivos_alterados, comandos_executados, evidencia, nao_testado, riscos, proximo_passo, Onde está registrado), quem executou o quê (gestor × OpenCode, com evidência: brief, sessão, commits) e o que não foi delegado/por quê; fechamento com veredito do Fiscal.

## CONTRATO DE RETORNO (OpenCode, obrigatório)

```text
RESULTADO:
status:
arquivos_alterados:
comandos_executados:
evidencia:            (testes: contagem/PASS/FAIL; -Check do oc-brief com timeout calculado; git log --stat e git status dos repos)
nao_testado:
riscos:
proximo_passo:
commits:              (hash + autor + trailer em cada repo)
```

## PROIBIDO

- Tocar em `log\industries-flow.jsonl`, `relatorios\`, `SOUL.md`/`AGENTS.md` de perfil, `.env`, chave ou token; imprimir segredo.
- Editar brief/relato do gestor; rodar `despachante.py`/`fiscal.py` no log real; fazer push.
- Alterar qualquer arquivo fora do escopo da seção "ESCOPO OPENCODE".
- Inventar número, teste ou evidência; declarar pronto sem rodar a suíte.
