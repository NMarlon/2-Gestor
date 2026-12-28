# IF-20261228-009 — Fase U: unificar gestores + fiscal dentro de "2.1 - Industries Flow" (um GitHub só) — PLANO PRÉVIO (aguarda OK do NMarlon antes de executar)

**order_id:** IF-20261228-009 · **Projeto:** IF · **Repos do despacho:** `2-Gestor` (9927109), `2.1 - Industries Flow` (905922f), `2.3 - Fiscal` (fcc6a03) · **Executor:** GESTOR-IF (git/migração/tarefas) + OpenCode (edições de código/ testes) · **Decisão pendente:** OK do NMarlon para executar o plano (palavras do NMarlon: "Como pode ser feito isso?").

## PALAVRAS DO NMARLON (literal, 2026-12-28 09:58)
"Ah mais uma coisa que você precisa saber eu copiei as pastas dos gestores dentro do Industries Flow somente pra mandar um overview pro Gemini mas está copiado lá. Eu quero que fique daquela forma. Com gestor etc fiscal dentro da pasta Industries Flow e fique um GitHub só. Como pode ser feito isso?" — e reagiu coração à proposta de enfileirar com plano antes.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- **Hoje:** `C:\MarlonScripts\2.1 - Industries Flow` (repo `NMarlon/Industries-Flow`, `master`, remoto GitHub) tem TAMBÉM cópias não versionadas de `2-Gestor/` (snapshot de 25/12, `1ed453e`) e `2.3 - Fiscal/` (snapshot `0f41750`) — foram a cópia para o overview do Gemini; estão um dia atrasadas e não são usadas por ninguém. `2.2 - Gerentes\` existe vazia (em 2.1 e em `C:\MarlonScripts\2.2 - Gerentes` — a aposentada de 23/12), sem conteúdo algum.
- **Vivos:** `C:\MarlonScripts\2-Gestor` (repo `NMarlon/2-Gestor`, `master`, 718 commits, 159 MB) e `C:\MarlonScripts\2.3 - Fiscal` (repo local, SEM remoto, 13 MB). `2-Gestor` tem 3 penduricalhos untracked (cache/) e ignorados (logs) que precisam sobreviver à mudança.
- **Quem usa os caminhos velhos (inventário 12:17-12:25):**
  - `2.1` (código/testes): `motor/config.py` (LOG_FISCAL, FISCAL_PY, DESPACHANTE_PY, PONTE_PY), `motor/checar.py` (LOG_FISCAL, FISCAL_PY), `motor/intake.py` (DIR_APROVACOES_PADRAO), `motor/projetos.json` (repos IF), `motor/ponte_fila.py` (docstring), `motor/ferramentas/replay_ledger.py` (LOG_PADRAO), `motor/testes/test_fase1_contrato.py`.
  - `2-Gestor` (16 scripts + 5 testes): `auditoria_historico_regras.py`, `auto_recuperacao.py`, `certificacao_eficiencia.py`, `cron-disparar.py`, `cron_disparo_industries.py`, `espelhar-pacote-continuidade.py`, `hermes_backup.py`, `oc-brief.ps1`, `push.sh`, `vigia_despacho.py`, `testes/test_*.py` (auto_recuperacao, certificacao_eficiencia, cron_disparar, oc_brief_identidade, trava_atomica_stress, varrer_janelas, vigia_despacho).
  - `2.3`: `scripts/fiscal_lib.py`.
  - `Site TechFinder Servicos`: `scripts/sincronizar_fila_estado.py` (`FISCAL_DIR_PADRAO`, `FILA_PENDENTE_PADRAO`, comentário).
  - Fora de repo (Hermes home): `scripts/cron_disparo_industries.py` (`ALVO = 2-Gestor\scripts\cron-disparar.py`), `scripts/vigia_modelos_free.py` (`ALVO = 2.3 - Fiscal\scripts\vigia_modelos.py`).
  - Tarefas agendadas (4 com caminho velho): `HermesBackupTerabox` (args → 2-Gestor\scripts\hermes_backup.py), `IndustriesFlow-AutoRecuperacao` (wd 2-Gestor, script 2-Gestor\scripts\auto_recuperacao.py), `IndustriesFlow-CertificacaoEficiencia` (wd 2-Gestor, script 2-Gestor\scripts\certificacao_eficiencia.py), `IndustriesFlow-VigiaDespacho` (wd 2-Gestor, script 2-Gestor\scripts\vigia_despacho.py; Disabled). As `IF-Motor*` e `IndustriesFlow-SyncEstadoPainel` já usam 2.1 / Site — não mudam de pasta.
- **Fatos do fiscal que liberam a jogada:** no `auditar`/`pre-averiguar`, repo de despacho com caminho inexistente vira `nao_verificado` ("repo inexistente no despacho"), NÃO é achado (fiscal.py:467); a base (`base..HEAD`) é lida do repo se existir (fiscal_lib.git_commits_interval).

## PLANO (etapas, na ordem; nada destrutivo antes do passo 4)

### 0. Backup e congelamento (gestor)
- Criar `C:\MarlonScripts\Arquivo\Fase-U-20261228\` e salvar: `2-Gestor.zip` e `2.3-Fiscal.zip` (fmtar? zip via python shutil.make_archive), export XML das 4 tarefas (`Export-ScheduledTask`), cópia dos 2 launchers do Hermes e do `sincronizar_fila_estado.py`. Nada é apagado ainda.
- Nenhum processo grava em 2-Gestor/2.3 neste momento (sem ordem ativa em execução além desta; a sessão do gestor está em C:\Users\Marlon).

### 1. Um repo só — juntar históricos no `Industries-Flow` (gestor; git plumbing com identidade própria)
- Confirmar que as cópias 25/12 são o que imagino e **removê-las** de 2.1 (`2-Gestor/`, `2.3 - Fiscal/` untracked; guardadas no zip do passo 0).
- No repo `2.1 - Industries Flow`:
  1. `git fetch` de cada repo vivo (`C:/MarlonScripts/2-Gestor master`; `C:/MarlonScripts/2.3 - Fiscal master`) para uma ref local.
  2. `git merge -s ours --no-commit --allow-unrelated-histories <ref>` e `git read-tree --prefix=2-Gestor/ -u <ref>` → commit "Fase U: histórico do 2-Gestor em 2-Gestor/" (trailer `Ordem: IF-20261228-009`). Idem `--prefix=2.3 - Fiscal/` (com espaço no nome: ok em git). Assim `git log -- 2-Gestor/...` mostra os 718 commits antigos.
  3. **Trocar o working tree pela pasta viva**: mover `C:\MarlonScripts\2-Gestor` para `2-Gestor.live`; remover a pasta materializada pelo merge e renomear a viva para `2-Gestor`, **apagando o `.git` interno** do 2-Gestor movido; conferir `git status` = limpo exceto ignorados/untracked legítimos que vieram (cache/, logs). Idem 2.3 - Fiscal (`.git` interno fora). Conferir `git status --short`.
  4. `C:\MarlonScripts\2.2 - Gerentes` (vazia) e a cópia vazia em 2.1: manter a de dentro (placeholder, nada a versionar); remover a vazia de fora.
  5. **Push** `Industries-Flow` (uma vez; `HEAD:master`, 0/0). O repo `NMarlon/2-Gestor` fica no GitHub como arquivo (NMarlon arquiva depois; não apagamos). 2.3 não tem remoto — o histórico dele agora está no Industries-Flow.

### 2. Atualizar todos os caminhos (OpenCode edita; gestor confere; commits OPENCODE-WORKSPACE + trailer)
- Regra de substituição (texto literal, nas duas formas de barra): `C:\MarlonScripts\2-Gestor` → `C:\MarlonScripts\2.1 - Industries Flow\2-Gestor`; `C:\MarlonScripts\2.3 - Fiscal` → `C:\MarlonScripts\2.1 - Industries Flow\2.3 - Fiscal`. Cuidado com `..\..\2-Gestor` relativos (revisar caso a caso: ex. testes que sobem de `scripts/testes`).
- Alvos: os arquivos do inventário acima (2.1: 7; 2-Gestor 16+5; 2.3: 1; Site: 1) + testes que quebrarem; **docs**: atualizar só as referências operacionais principais (`MAPA.md`, `REGRAS.md`, `README.md`, `AGENTS.md` de 2-Gestor, `RESUMO-1-PAGINA.md`; NÃO reescrever briefs/relatos históricos).
- Rodar os testes para provar equivalência: `python -m unittest discover ...` do motor (`motor/testes`, 41+ OK) e de `2-Gestor/scripts/testes` (~60+ OK) e os do fiscal — suíte pesada (>10 min: rodar em background/`timeout≥600`).
- Tarefas agendadas (gestor): re-registrar as 4 com os caminhos novos (Get-ScheduledTask/Set-ScheduledTask ou Export+Register; toda ação continua `pythonw`/wscript → sem janela) e os 2 launchers do Hermes (edição direta do arquivo, fora de repo). Conferir `Get-ScheduledTask` de novo.
- Site: commit+fila do `sincronizar_fila_estado.py` (despacho complementar do repo do Site antes do commit) e push.

### 3. Provar o fluxo rodando igual (antes de aposentar)
- `python motor/checar.py --order IF-20261228-009`; `python scripts/despachante.py status --projeto IF`; `python scripts/fiscal.py status`/`teto --json` — de dentro do novo layout.
- Motor: daemon continua no ar (pid/heartbeat fresco, `MainWindowHandle=0`); **reiniciar o daemon** para carregar `motor/config.py` e `projetos.json` novos (Stop-Process do pid atual; watchdog sobe outro ≤1 min; conferir `despachante.log` `loop iniciado pid=novo`; conforme regra, evitar antes do fechar: pode ser o último passo antes do fechamento com a lane desta ordem ainda ativa — o desenho de retomada a reivindica pela sessão viva; validar que heartbeat/flow.db seguem com a 009 em execução e que o próximo despacho sai OK).
- Rodar as 4 tarefas uma vez (`Start-ScheduledTask`) e ver o log/exit de cada uma (hermes_backup `--dry-run`? não: a tarefa roda real; esperar só o log; 2-Gestor `logs/`), zero janelas visíveis: `python scripts/varrer_janelas.py` exit 0.
- Se qualquer prova falhar: reverter caminhos (git revert dos commits/zip) antes de seguir.

### 4. Aposentar as pastas velhas (só com as provas do passo 3)
- `C:\MarlonScripts\2-Gestor` e `C:\MarlonScripts\2.3 - Fiscal` → mover para `C:\MarlonScripts\Arquivo\Fase-U-20261228\velhos\` (renomear, não apagar; ou apagar em definitivo só após alguns dias — decisão do NMarlon). 
- Varrer referências residuais (`grep` em 2.1/2-Gestor/site/hermes scripts/tarefas) → 0 fora de docs históricos.
- Docs: nota de conclusão da Fase U (MAPA/RESUMO).

### 5. Fechamento
- Relato (delegacao=nao_delegada + justificativa: gestor fez migração git/estrutural; OpenCode editou código; provas com marcadores), push 2.1/2-Gestor?/Site, pre-averiguar (esperado `nao_verificado` p/ repos antigos), fechar. Auditoria da 009: repos 2-Gestor e 2.3 (caminhos velhos) virarão `nao_verificado`; commits da 009 no 2.1 (base 905922f? verificar no despacho 850) auditados normalmente.

## RISCOS E MITIGAÇÃO
- **Auditoria da própria 009** com repos antigos inexistentes → `nao_verificado` (não é achado, verificado no código do fiscal em 12:25); todo commit com trailer `Ordem: IF-20261228-009` fica no repo 2.1.
- **Daemon do motor/reconcile**: reiniciar só depois de atualizar tudo e com o ledger consistente (retomada pós-restart existe: `motor/retomada.py`).
- **F5/PAPEL-GESTOR**: relato com `--delegacao nao_delegada --justificativa` (gestor commita código na migração) e marcadores de prova de uso (`$ comando`, `exit N`, `Ran N tests`, `PASS`).
- **Suíte fiscal longa** (>600 s) → background.
- **Links/atalhos do NMarlon** para as pastas velhas deixam de existir (as pastas vão para Arquivo) — a nova casa é `2.1 - Industries Flow\2-Gestor` e `...\2.3 - Fiscal`.
- **Se o NMarlon preferir outro layout** (ex.: renomear `2-Gestor` para `gestor/`), ele decide agora — por isso o plano vem antes.

## O QUE ESTÁ PENDENTE DELE
Aprovar o plano (OK) ou pedir ajuste (nomes das subpastas, o que fazer com `2.2 - Gerentes` vazia, apagar ou arquivar as velhas). Sem OK, nada é movido.

Ordem: IF-20261228-009
