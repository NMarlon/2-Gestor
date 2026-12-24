# IF-20261223-019 — cron de disparo: SEM teto diário (relato)

**order_id:** IF-20261223-019 · **Gestor:** GESTOR-IF · **Executor:** OpenCode (`OPENCODE-WORKSPACE`) · **Data:** 2026-12-23

## RESULTADO

Funcional. O `cron-disparar.py` deixou de ter teto diário: foram removidos a função `contar_disparos_do_dia`, o bloco `# 2. teto diario` em `executar` e a flag `--max-por-dia` (default 8). Decisão do NMarlon em 2026-12-23 21:53 ("Deixa sem teto por enquanto, quero trabalhando, certo?"). As demais travas permanecem intactas: domingo nunca (`skip: domingo`), 24h seg–sáb, trava de duplicação (`em_execucao`), pausa/rio, mapa sem Gerente, JSONL por decisão e exit codes (0/2/1). A doc `2.1\DOCS\CRON-DISPARO.md` foi atualizada com a decisão. O launcher instalado segue idêntico ao versionado (diff vazio). OpenCode editou script/doc, rodou os testes e commitou; GESTOR-IF registrou/despachou, verificou na fonte, testou de novo, relata e fecha.

## status

CONCLUIDO. Cenário que antes dava `skip: teto-diario` (8+ disparos no dia) agora segue para `dry-run: dispararia ...`; domingo continua `skip: domingo`; trava de duplicação continua skipando (`skip: ordem-em-andamento IF-20261223-018` com o status global real, que tinha 018 e 019 em execução); launcher instalado idêntico ao versionado.

## arquivos_alterados

- `C:\MarlonScripts\2-Gestor`: `scripts\cron-disparar.py` (remove teto diário: função `contar_disparos_do_dia`, bloco em `executar` e flag `--max-por-dia`; docstring/comentários atualizados; commit `7990fd5`, OPENCODE-WORKSPACE), `briefs\2026-12-23-if-20261223-019-cron-disparo-sem-teto.md` (brief, GESTOR-IF, `2c9c28b`), este relato e o adendo do veredito (GESTOR-IF).
- `C:\MarlonScripts\2.1 - Industries Flow` (SEM remoto): `DOCS\CRON-DISPARO.md` (decisão de 21:53, sem teto diário, riscos e evidência nova; commit `77754e5`, OPENCODE-WORKSPACE).
- `C:\MarlonScripts\2.3 - Fiscal` (SEM remoto): `log\industries-flow.jsonl` e `relatorios\` (escritos pelos scripts no despacho/fechamento).
- Fora de repo: `C:\Users\Marlon\AppData\Local\hermes\scripts\cron_disparo_industries.py` (launcher instalado, inalterado; diff vazio contra o versionado).

## comandos_executados

- `python scripts\despachante.py status --projeto IF` → `pausa:false`, `em_execucao:[]` (após a 017 fechar e a exceção/retomada dela)
- `python scripts\despachante.py registrar-ordem --projeto IF --origem "DEV via MegaMan" --decisao "2026-12-23 21:53 ..." --descricao "..." --ator megaman` → `IF-20261223-019`
- `python scripts\despachante.py despachar --order IF-20261223-019 --repo "C:/MarlonScripts/2-Gestor" --repo "C:/MarlonScripts/2.1 - Industries Flow" --repo "C:/MarlonScripts/2.3 - Fiscal" --gestor GESTOR-IF --ator megaman`
- `python scripts\despachante.py brief --order IF-20261223-019 --arquivo "C:/MarlonScripts/2-Gestor/briefs/2026-12-23-if-20261223-019-cron-disparo-sem-teto.md" --ator gestor`
- `bash scripts\commit-agent.sh GESTOR-IF -m "brief: ..." -m "Ordem: IF-20261223-019" -- briefs/...` → `2c9c28b`
- `powershell -File scripts\oc-brief.ps1 -Dir "C:/MarlonScripts/2-Gestor" -Brief <brief> -LogPath logs/oc-cron-sem-teto.log -TimeoutSec 1800 -Detach` → exit 0; modelo `opencode/deepseek-v4.1-flash-free` (tentativa 2); commits `7990fd5` (2-Gestor) e `77754e5` (2.1)
- Testes (gestor): `python scripts\cron-disparar.py --dry-run ...` (ver evidencia)
- `"C:/Program Files/Git/cmd/git.exe" push origin master` → `a41cc7a..7990fd5`, `rev-list --left-right --count origin/master...master` = `0 0`
- `python scripts\despachante.py relato --order IF-20261223-019 --arquivo <este> --delegacao opencode --ator megaman`; push; `python scripts\despachante.py fechar --order IF-20261223-019 --ator megaman`; commit Fiscal (log+relatório) e adendo do veredito no 2-Gestor/push.

## evidencia

- **Mudança no script (diff `7990fd5`):** removidas a função `contar_disparos_do_dia`, as linhas `# 2. teto diario` (`feitos = ...`, `if feitos >= args.max_por_dia: ... skip teto-diario`) e o argumento `--max-por-dia`; passos renumerados no docstring; `grep -n "teto-diario\|max-por-dia\|max_por_dia\|contar_disparos" scripts/cron-disparar.py` → sem ocorrências; `ast.parse` OK.
- **Testes reais (gestor, 2026-12-23 22:25, Python do sistema; fixture de 9 linhas `acao:disparo` em `logs/tmp-sem-teto.jsonl` do dia simulado e cópia truncada pré-018 em `logs/tmp-despachante-pre-018.jsonl`):**
  - teto (8+ disparos no dia): `python scripts/cron-disparar.py --dry-run --simular-agora 2026-12-24T12:00 --log-arquivo logs/tmp-sem-teto.jsonl --despachante-log logs/tmp-despachante-pre-018.jsonl` → `dry-run: dispararia IF-20261221-001 projeto=IF perfil=default` (exit 0; NÃO é `teto-diario`). A mesma entrada com o script de antes (`7990fd5^`) → `skip: teto-diario` (exit 0).
  - domingo: `--dry-run --simular-agora 2026-12-27T10:00` → `skip: domingo` (exit 0)
  - status real (global com 018/P-16 e 019/IF em execução): `--dry-run --simular-agora 2026-12-24T02:00` → `skip: ordem-em-andamento IF-20261223-018` (exit 0)
  - madrugada seg–sáb com a cópia truncada: `--simular-agora 2026-12-24T02:00 --despachante-log logs/tmp-despachante-pre-018.jsonl` → `dry-run: dispararia IF-20261221-001 projeto=IF perfil=default`
  - log/exit de disparo: `--comando-disparo "cmd /c echo" --aguardar --log-arquivo logs/tmp-verif-gestor-disparo.jsonl --despachante-log logs/tmp-despachante-pre-018.jsonl` → `disparo: IF-20261221-001 projeto=IF perfil=default pid=17472 exit=0` (exit 2); última linha do JSONL com `"acao": "disparo"`.
  - launcher: `diff scripts\cron_disparo_industries.py <HERMES_HOME>\scripts\cron_disparo_industries.py` → vazio (idêntico; sem lógica de teto).
- **Doc:** commit `77754e5` (cabeçalho Ordem 019/ATIVO, decisão 21:53 citada, "Como funciona" sem teto e renumerado, riscos atualizados, decisão 2 marcada sem teto/superada, evidência nova; evidência antiga marcada histórica).
- **Git:** `2-Gestor` `7990fd5` (OPENCODE-WORKSPACE, trailer `Ordem: IF-20261223-019`), push `origin/master` 0/0; `2.1 - Industries Flow` `77754e5` (OPENCODE-WORKSPACE, trailer; **sem remoto**); `2.3 - Fiscal` **sem remoto**.

## nao_testado

- Disparo real de uma sessão de gestor pelo cron: não forçado (não rodei `hermes cron run`); a prova é dry-run + comando falso. O job segue ATIVO com `*/15`.
- O job não foi alterado nesta ordem (continua o mesmo `39d8e987eb53`).

## riscos

- Sem teto diário, a trava de duplicação (`em_execucao`) é o único limitador de volume: se a sessão disparada demorar a registrar o despacho, outro tick pode repetir a mesma ordem (registrado na doc).
- `IF-20261223-018` (P-16) estava em execução durante esta ordem; a trava global do `cron-disparar.py` (`em_execucao` de qualquer projeto) faz o cron pular enquanto 018/019 estiverem rodando — é o desenho, não erro.
- Órfãos `IF-20261221-001` e `IF-20261223-010` seguem pendentes na fila para `IF` (decisão separada do MegaMan/NMarlon; não tocados).
- Perfil `IF→default` segue provisório.

## proximo_passo

- Nada obrigatório nesta ordem. MegaMan/NMarlon decidirem o destino dos órfãos `IF-20261221-001`/`IF-20261223-010` (com o job ativo e a fila livre, o cron os escolhe) e se/quando o teto diário volta (basta novo ajuste no script e na doc).

## Delegacao

OpenCode (`OPENCODE-WORKSPACE`) executou a edição do `scripts\cron-disparar.py` e de `DOCS\CRON-DISPARO.md`, rodou os testes e fez os commits `7990fd5` (2-Gestor) e `77754e5` (2.1), em 1 execução do canal oficial `oc-brief.ps1 -Detach` (log `2-Gestor\logs\oc-cron-sem-teto.log`, exit 0, modelo `opencode/deepseek-v4.1-flash-free`). GESTOR-IF leu regras/fontes, escreveu e registrou o brief, registrou/despachou a ordem, verificou na fonte (diff, testes de dry-run, `ast.parse`, `diff` do launcher), escreveu este relato, registra/feche, adendo e commits de registro/push. Não delegado: brief, registro/despacho, verificação independente, relato, fechamento, adendo e commits do gestor/Fiscal. Nenhum `SOUL.md`/`AGENTS.md` tocado.

## Onde está registrado

- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` (`IF-20261223-019`)
- Brief: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-019-cron-disparo-sem-teto.md`
- Relato: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-019-cron-disparo-sem-teto-relatorio.md`
- Script: `C:\MarlonScripts\2-Gestor\scripts\cron-disparar.py`; launcher `scripts\cron_disparo_industries.py`
- Doc: `C:\MarlonScripts\2.1 - Industries Flow\DOCS\CRON-DISPARO.md`
- Job: `39d8e987eb53` (`hermes cron list`) · log do launcher `C:\Users\Marlon\AppData\Local\hermes\cron\output\estado-disparo.jsonl`
- Log do OpenCode: `C:\MarlonScripts\2-Gestor\logs\oc-cron-sem-teto.log` (ignorado pelo git)
