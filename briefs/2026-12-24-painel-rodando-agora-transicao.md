# IF-20261224-014 — Painel: rodando agora + transição + batimento (brief)

- **order_id:** IF-20261224-014
- **Projeto:** IF
- **Origem:** DEV via MegaMan (posição 20.922, aprovada por NMarlon em 2026-12-24 11:34)
- **Repos do despacho:** `C:\MarlonScripts\Site TechFinder Servicos`, `C:\MarlonScripts\2-Gestor`, `C:\MarlonScripts\2.3 - Fiscal`
- **Executor:** OpenCode (delegado); gestor/MegaMan registra, verifica na fonte e fecha.

## Plano escrito (antes de executar)

Objetivo: o Painel privado do Industries Flow (`painel/industries-flow/`, `https://techfinder.dev.br/painel/industries-flow/`) mostra honestamente o que está rodando agora, sem fingir atualidade.

1. **Transição despacho/fecho (estado escrito na hora, não só no manual):** `C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py` chama, ao final bem-sucedido de `despachar` e de `fechar`, um hook best-effort não-fatal que dispara o sync do painel (`Site TechFinder Servicos/scripts/sincronizar_fila_estado.py`) — timeout curto, erro nunca derruba o despachante, desligável por variável de ambiente (`IF_PAINEL_HOOK=0`), e **não roda** quando o despachante opera em log/dir de teste (caminho não padrão ou `--now`) para não haver rede em teste. Sem duplicar lógica: o hook só chama o script existente.
2. **Batimento a cada 5 min com a última atividade da sessão em execução:** o sync (tarefa `IndustriesFlow-SyncEstadoPainel`, 5 min) passa a ler, em somente-leitura, o `state.db` do perfil Hermes que executa a ordem (mapa projeto→perfil vigente em `2-Gestor/scripts/cron-disparar.py`, dict `PERFIS`: IF→default, P-03→jessica-p03, P-04→techfinder-p04, P-05→painel-p05, P-06→ctm-p06, P-07→pdf-tts, P-11→matematico, P-12→filefuse, P-13→researcher, P-16→macrohard-p16, P-17→plusplus-p17; projeto sem mapa → sem sessão/não informado, nunca inventar; perfil em `C:\Users\Marlon\AppData\Local\hermes\state.db` para default e `...\profiles\<perfil>\state.db` para os demais). Para cada ordem em `em_execucao` (status global, todos os projetos), anexar `perfil`, `sessao_id` (se achada), `sessao_estado` (ativa/parada/encerrada), `ultima_atividade` (ISO UTC) e `ultima_atividade_idade_min`; sessão achada pela mais recente iniciada entre o despacho (com folga) e agora; se não der para ler, `null`/ausente honesto, nunca inventar. O estado publicado deve mostrar isso no card da ordem e no topo.
3. **Topo honesto rodando/pausa/livre + aviso de dado velho > 10 min:** `index.php` mostra no topo um estado explícito: **Rodando** (com ordem/projeto/perfil e última atividade), **Em pausa** (com motivo) ou **Livre**; se o estado tiver mais de **10 min** sem batimento (`IF_ESTADO_VELHO_MINUTOS = 10`), mostra aviso visível de dado velho e qualifica o topo como "último estado conhecido" (não afirma rodando como atual). Campo novo é aditivo/tolerante: estado antigo sem os campos continua abrindo com "não informado no estado".
4. **Repos e docs:** mudanças em `Site TechFinder Servicos` (scripts/sync + `painel/industries-flow/lib.php` e `index.php` + testes + `docs/PAINEL-INDUSTRIES-FLOW.md` + `docs/GESTOR.md` se preciso) e em `2.3 - Fiscal` (hook no `despachante.py`; Fiscal sem remoto). `2-Gestor` só brief/relato/adendo.
5. **Provas:** unit tests (Python e PHP) + fixture PHP local + deploy só do painel (`python scripts/deploy.py --upload --remote-dir / --somente painel/industries-flow`) + leitura no ar com Basic Auth (nunca imprimir credencial).

## Contexto já verificado (não re-investigue)

- Hoje o sync roda a cada 5 min (tarefa `IndustriesFlow-SyncEstadoPainel`, LastTaskResult 0; log `logs/sincronizar-if.log` com linhas `ok ... exec=<n>`), e `despachante.py status` **sem** `--projeto` já devolve `em_execucao` global (todos os projetos) — foi assim que 009/013/014 apareceram como `exec=1` no log. O problema é o topo/idade e a falta de última atividade da sessão e de escrita na transição.
- Motivação: a IF-20261224-009 rodou no perfil `techfinder-p04` (sessão iniciada 12:30, última atividade 13:10, encerrada 13:15 `ws_orphan_reap`), teve relato às 13:06 e só fechou às 14:56; o painel não mostrava a parada da sessão nem distinguia "rodando" de "parado sem fechar".
- Mapa projeto→perfil vigente em `2-Gestor/scripts/cron-disparar.py` (dict `PERFIS`) e na tabela de `2-Gestor/DOCS/07-GESTORES.md`.
- `sessions` do Hermes: colunas `started_at`, `last_activity_at`, `ended_at` (epoch), `end_reason`, `message_count`, `profile_name`, `id` (float epoch; `end_reason='ws_orphan_reap'` = sessão morta).
- Limiar atual de idade na página: `IF_ESTADO_VELHO_MINUTOS = 30` em `painel/industries-flow/lib.php` (linha 14).
- PHP portátil disponível em `C:\Users\Marlon\AppData\Local\Temp\opencode\php-portatil\php\php.exe` (não há `php` no PATH); `php -l` e servidor local `php -S 127.0.0.1:<porta>`.
- Credenciais do painel/endpoint em `C:\MarlonScripts\Site TechFinder Servicos\.env` (`TF_PANEL_USER`, `TF_PANEL_PASS`, `TF_IF_TOKEN`, `TF_IF_URL` — nunca imprimir).
- Testes existentes: `scripts/test_sincronizar_fila_estado.py` (11+ casos) e `2.3 - Fiscal/scripts/test_fiscal.py` (longo; não rodar inteiro sem necessidade).

## Escopo único

Entregar no Painel privado: (1) publicação na transição despacho/fecho via hook no despachante; (2) batimento de 5 min com última atividade da sessão em execução (perfil do projeto); (3) topo Rodando/Em pausa/Livre e aviso de dado velho a 10 min; com testes, deploy só do Painel e provas no ar. Nada fora do Painel privado no site.

## Proibido

- Alterar o site principal Tech Finder ou qualquer página fora de `painel/industries-flow/` no site/deploy.
- Imprimir/gravar segredos em brief, relato, commit, log ou tela; quebrar auth do Painel.
- Quebrar o `despachante.py`/Fiscal: hook é opcional, não-fatal, com timeout curto, sem rede em teste (`IF_PAINEL_HOOK=0` ou log/dir de teste), sem mudar formato de eventos/JSONL.
- Inventar dados: sem sessão legível, campo ausente/null e a página diz "não informado no estado" (nunca 0 ou timestamp falso).
- `git add -A`/`commit -a`, `--amend`, `rebase`, `push --force`; editar este brief depois de registrado.

## Critério de aceite (verificável)

1. **Transição:** teste/execução comprova que `despachante.py despachar` e `despachante.py fechar` (caminho de produção) invocam o sync (marca no log/fixture) e que falha/ausência do sync não altera o resultado do despachante; em log/dir de teste o hook não dispara (teste prova). Prova com timestamp de uma transição simulada (`--now`/fixture) além de teste unitário.
2. **Ordem de gestor aparece como rodando:** com fixture de `status` contendo `em_execucao` de P-04 (perfil `techfinder-p04`) e um `state.db` temporário com sessão e última atividade, o estado montado traz `em_execucao[].perfil=techfinder-p04`, `ultima_atividade` e idade; a página mostra "Rodando", a ordem P-04 e "última atividade há … min". Sem sessão legível: campo null e "não informado", sem quebrar.
3. **Dado velho > 10 min:** fixture PHP com `atualizado_em` há 11 min mostra o aviso visível de dado velho (e topo qualificado como último estado conhecido); há 9 min não mostra; `IF_ESTADO_VELHO_MINUTOS = 10`.
4. **Topo:** HTML do fixture mostra **Rodando** / **Em pausa** (com motivo) / **Livre** nos três casos; estado antigo sem campos novos abre honesto (não quebra).
5. **Suíte:** `python scripts/test_sincronizar_fila_estado.py` passa (casos antigos + novos); `php -l` limpo em `lib.php` e `index.php`; fixture PHP renderiza os estados.
6. **No ar:** deploy só `painel/industries-flow`; `GET https://techfinder.dev.br/painel/industries-flow/` sem auth = 401, com auth = 200 contendo o topo novo e a idade/batimento; `/` = 200; auth do Painel preservada.
7. **Docs:** `docs/PAINEL-INDUSTRIES-FLOW.md` atualizado (novos campos, hook, limiar 10 min) e registrado no caderno se preciso.
8. **Git:** commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261224-014` em todos os repos tocados; push onde há remoto (Site e 2-Gestor); Fiscal sem remoto declarado.

## Contrato de retorno

Resumo curto: o que mudou por arquivo, testes rodados com saída, horários/ids das provas, hashes dos commits, resultado do deploy e das leituras no ar (status HTTP + marcadores, sem segredo), e o que não foi testado. Bloqueio: parar e relatar.

Ordem: IF-20261224-014
