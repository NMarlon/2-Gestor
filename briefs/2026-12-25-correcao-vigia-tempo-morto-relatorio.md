# IF-20261225-004 — Por que o vigia não despacha: correção do tempo morto (relato)

## RESULTADO

CONCLUÍDO — diagnóstico com evidência e correção na fonte. **Causa raiz:** o cron do Hermes `39d8e987eb53` (`cron-disparar.py`, `*/15`, `no_agent`) esteve vivo o dia todo (50 execuções `completed`/`error=None`, de 00:00:36 a 12:15:42 BRT; maior lacuna 15,08 min) e registrou `skip: sem-ordem-pendente` nos quatro intervalos (00:35→02:50, 03:37→05:49, 06:26→08:49, 09:58→11:49): não havia ordem pendente aprovada **registrada no despachante** porque a fila aprovada vive fora do PC e cada ordem recente só era registrada na hora do próprio despacho (001 às 02:56, 002 às 06:05, 003 às 09:11); os fechamentos emitiram `fila_livre` com `proxima=None` (seq 432, 441, 462). O vigia de 5 min (`hook industries-flow-vigia`) nunca existiu no PC: `hermes hooks list` vazio, nenhum job de 5 min, nenhuma tarefa Windows; `vigia_sessao.py` é handover de falha e `vigia_modelos.py` é de modelos free. **Não foi** claim (claims só de 24/12; zero `disparo-em-andamento` hoje), pausa (`false` em todos), janela (25/12 é sexta; 24h seg–sáb, sem teto), nem jogo/PC dormindo: Windows ligado desde 24/12 16:02 (sem Kernel-Power 42/107/41/6008), gateway único desde 24/12 16:06, cron sem lacuna de madrugada — a 4ª ocorrência (manhã) tem a mesma causa. **Contraste que prova o mecanismo:** em 24/12 03:03Z o MegaMan registrou 9 ordens de uma vez (seq 283–291) e o cron disparou 25 vezes no dia; ao esvaziar o lote (fechamento 009 às 17:56Z), o tempo morto voltou.

**Correção:** vigia determinístico de 5 min (`vigia_despacho.py`) + tarefa Windows `IndustriesFlow-VigiaDespacho` (instalada 12:39, 1ª execução 12:41:24 `LastTaskResult=0`) que, quando não há pendente despachável registrada, promove no máximo 1 item promovível de `fila-pendente.json` via `registrar-ordem` com marcador `[fila:<id>]` (idempotente pelo log; lock `O_CREAT|O_EXCL`), chama o mesmo `cron-disparar.py` (claim atômico e travas intactos) e grava `2.3 - Fiscal/estado/ociosidade.json`; alerta de ociosidade com X=20 min no estado, no payload do sync e em banner do painel. Na 1ª execução real promoveu a posição 20.9247 `correcao-sessao-unica-cron` → **IF-20261225-005** (ordem seq 466), com a ordem atual em execução. A prova viva (fechamento → despacho automático em ≤15 min, sem rede de segurança nem MegaMan) e o veredito fiscal ficam no adendo do veredito (o relato é anterior ao fechamento).

## status

CONCLUÍDO — diagnóstico, correção, testes, deploy só do painel e tarefa Windows; prova viva no adendo.

## arquivos_alterados

- `2-Gestor`: `7612556` brief (GESTOR-IF); `b09f698` (OPENCODE-WORKSPACE): `scripts/vigia_despacho.py` (novo), `scripts/instalar_vigia_despacho.ps1` (novo), `scripts/testes/test_vigia_despacho.py` (novo), `DOCS/03-ERROS-E-APRENDIZADOS.md` (E-082); este relato e o adendo.
- `2.1 - Industries Flow`: `ddcbc5e`: `fila-pendente.json` (itens 20.9246/20.9247), `DOCS/FILA-PENDENTE.md`, `DOCS/CRON-DISPARO.md`.
- `2.3 - Fiscal`: `41f5a6c`: `.gitignore` (`estado/ociosidade.json`); log/relatórios do fechamento em commit próprio depois.
- `Site TechFinder Servicos`: `99b63be`: `scripts/sincronizar_fila_estado.py`, `painel/industries-flow/lib.php` e `index.php`, `scripts/test_sincronizar_fila_estado.py`, `scripts/test_painel_industries_flow.php`, `docs/PAINEL-INDUSTRIES-FLOW.md`; deploy só de `painel/industries-flow`.

## comandos_executados

- `despachante.py registrar-ordem` + `despachar` (seq 463/464, 4 repos), `brief` (seq 465), `relato`, `fechar`; `pre-averiguar --order IF-20261225-004`; push de `2-Gestor` e do Site antes do fechamento.
- `python scripts/testes/test_vigia_despacho.py`; `python scripts/testes/test_cron_disparar.py`; `python scripts/test_sincronizar_fila_estado.py`; `php -l painel/industries-flow/lib.php` e `index.php`; `php scripts/test_painel_industries_flow.php`.
- `python scripts/deploy.py --upload --remote-dir / --somente painel/industries-flow`.
- `powershell -ExecutionPolicy Bypass -File scripts/instalar_vigia_despacho.ps1`.
- Reprodução do diagnóstico: `cron-disparar.py --dry-run --despachante-log <cópia truncada do log> --simular-agora ...`; `vigia_despacho.py executar --dry-run`; `sincronizar_fila_estado.py --dry-run`.

## evidencia

- Diagnóstico reproduzível: corte 462 em 2026-12-25T10:05 → `skip: sem-ordem-pendente` (exit 0); corte 432 em 01:00 → `skip: sem-ordem-pendente`; corte 433 em 02:56 → `dry-run: dispararia IF-20261225-001 projeto=IF perfil=default`; domingo 2026-12-27T10:00 → `skip: domingo`.
- `test_vigia_despacho.py`: `Ran 8 tests in 25.039s` **OK** (push concorrente → 1 `ordem`; disparo duplo → 1 linha `disparo`, ≥1 `skip: disparo-em-andamento`, 1 claim; domingo; alerta >20 min). `test_cron_disparar.py`: `Ran 8 tests in 11.756s` **OK**. Sync: `Ran 44 tests in 7.656s` **OK**. PHP: `PASS=86 FAIL=0`; `php -l` sem erro.
- Deploy: `Upload concluido: 6 arquivos. 69.493 bytes.` No ar: painel sem auth `401`; com auth `200` (33.902 B); site principal `/` `200`.
- Sync `--dry-run`: payload com `ociosidade` (`alerta=false`, `pendentes=[IF-20261225-005]`, `em_execucao=[IF-20261225-004]`); `fila` mapeia o item sem `order_id` para `IF-20261225-005` via marcador `[fila:correcao-sessao-unica-cron]`.
- Vigia real (tarefa `IndustriesFlow-VigiaDespacho`, 12:41:24, `LastTaskResult=0`): `vigia-despacho.jsonl` → `promovido=correcao-sessao-unica-cron`, `promovido_order_id=IF-20261225-005`, `despacho_exit=0` (`skip: ordem-em-andamento IF-20261225-004`); `C:/MarlonScripts/2.3 - Fiscal/estado/ociosidade.json` gravado.
- Caminhos: `C:/MarlonScripts/2-Gestor/scripts/vigia_despacho.py`; `C:/MarlonScripts/2.1 - Industries Flow/fila-pendente.json`; `https://techfinder.dev.br/painel/industries-flow/`.

## nao_testado

- Prova viva ponta a ponta (fechar esta ordem → despacho automático da IF-20261225-005 pelo vigia/cron em ≤15 min) fica no adendo; nos testes o disparo usou `--comando-disparo "cmd /c echo"` (nenhuma sessão Hermes real aberta por teste).
- Alerta de ociosidade em produção com pendente parado >20 min não ocorreu (correto); provado por fixture (estado `alerta=true`) e PHP (banner).
- Tarefa Windows não exercitada sob jogo pesado (os 3 serviços de 5 min existentes rodaram a madrugada toda sem lacuna).

## riscos

- O vigia promove 1 item por tick enquanto não há pendente despachável; a fila local precisa ser mantida (itens sem `gate` vazio, `projeto`, `aprovacao` e `descricao` não são promovidos).
- O cron segue abrindo sessão oneshot (E-081 / posição 20.9247, escopo separado; não corrigido aqui).
- `estado/ociosidade.json` é runtime (gitignored); o banner do painel só aparece com `alerta=true`.

## proximo_passo

- Conferir no adendo o despacho automático da IF-20261225-005 após o fechamento (vigia/cron ≤15 min) e o veredito fiscal; depois executar a 20.9247 (sessão persistente do cron).

## Delegacao

- OpenCode (OPENCODE-WORKSPACE, `ses_d522e197affeZJFX03giGqdDUS`; tentativa 1 free esgotou cota, tentativa 2 `opencode-go/deepseek-v4.1-flash`, exit 0) executou código, testes, docs e deploy do painel. Gestor/MegaMan: diagnóstico, brief, registro/despacho, verificação independente (suítes reexecutadas, dry-run do sync), instalação/conferência da tarefa Windows, relato, push, fechamento e adendo.

## Perguntas do OpenCode

nenhuma.

## Onde está registrado

- `2.3 - Fiscal/log/industries-flow.jsonl` (seq 463–466+; veredito no adendo) e `relatorios/`; `2-Gestor/briefs/2026-12-25-correcao-vigia-tempo-morto*.md` (brief, relato, adendo); E-082 em `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`; `2.1 - Industries Flow/DOCS/CRON-DISPARO.md` e `FILA-PENDENTE.md`; `Site TechFinder Servicos/docs/PAINEL-INDUSTRIES-FLOW.md`.

Ordem: IF-20261225-004
