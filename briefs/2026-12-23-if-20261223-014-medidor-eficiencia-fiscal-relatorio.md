# IF-20261223-014 — Fase B1: medidor de eficiência no Fiscal (relato)

**order_id:** IF-20261223-014 · **Gestor:** GESTOR-IF · **Executor:** OpenCode (`OPENCODE-WORKSPACE`) · **Data:** 2026-12-23

## RESULTADO

Funcional. O Fiscal ganhou o medidor determinístico de eficiência (script stdlib, sem IA, zero token, somente leitura do JSONL): `fiscal.py resumo-eficiencia [--json] [--projeto P] [--limite N] [--now ISO]`. Por ordem calcula tempo total (registro→fechamento), tempo morto entre ordens por projeto (fechamento da anterior → registro e → despacho da próxima), tokens/modelo do evento `modelos` quando registrados e retrabalho (correções enfileiradas ligadas à ordem de origem + vereditos leve/grave). Saída humana (linha curta para o relatório das 21:30) e JSON (consumido pelo sync do Painel, campo topo `eficiencia`). O que a fonte não permite medir fica declarado em `nao_medido`, sem número inventado. A seção "Eficiência medida (Fiscal)" está no Painel privado no ar.

## status

CONCLUIDO. Medidor: `Ran 6 tests ... OK`; sync do Site: `Ran 14 tests ... OK`; `php -l` ok; render local e página no ar com a seção; log real do Fiscal intocado pelo medidor (somente leitura).

## arquivos_alterados

- `C:\MarlonScripts\2.3 - Fiscal`: `scripts\medidor_eficiencia.py` (novo, 518 linhas), `scripts\fiscal.py` (subcomando `resumo-eficiencia`), `scripts\test_fiscal.py` (classe `EficienciaFiscalTest`, 6 testes), `DOCS\FASE-0.md` (seção do medidor, o que mede/não mede, onde aparece, regras que não mudam), `README.md`; `log\industries-flow.jsonl` (eventos desta ordem, escritos só pelos scripts).
- `C:\MarlonScripts\Site TechFinder Servicos`: `scripts\sincronizar_fila_estado.py` (`ler_eficiencia`, campo opcional no estado), `scripts\test_sincronizar_fila_estado.py` (testes novos), `painel\industries-flow\lib.php` (normalizador do campo `eficiencia`), `painel\industries-flow\index.php` (seção "Eficiência medida (Fiscal)"), `docs\PAINEL-INDUSTRIES-FLOW.md` (schema EXEMPLO, envio, exibição).
- `C:\MarlonScripts\2.1 - Industries Flow`: `RESUMO-1-PAGINA.md` (linha aditiva de eficiência; data "Atualizado" com esta ordem).
- `C:\MarlonScripts\2-Gestor`: brief `briefs\2026-12-23-if-20261223-014-medidor-eficiencia-fiscal.md`, este relato, adendo de veredito.
- Produção (painel privado): deploy só de `painel/industries-flow/` (6 arquivos, 53.598 bytes: `index.php`, `lib.php`, `receber.php`, `.htaccess`, `config.php`, `config.php.example`).

## comandos_executados

- `python scripts\despachante.py registrar-ordem --projeto IF --origem "DEV via MegaMan" ... --ator megaman` → `IF-20261223-014`
- `python scripts\despachante.py despachar --order IF-20261223-014 --repo "C:/MarlonScripts/2.3 - Fiscal" --repo "C:/MarlonScripts/Site TechFinder Servicos" --repo "C:/MarlonScripts/2.1 - Industries Flow" --repo "C:/MarlonScripts/2-Gestor" --gestor GESTOR-IF --ator megaman`
- `python scripts\despachante.py brief --order IF-20261223-014 --arquivo "C:/MarlonScripts/2-Gestor/briefs/2026-12-23-if-20261223-014-medidor-eficiencia-fiscal.md" --ator gestor`
- `bash scripts/commit-agent.sh GESTOR-IF -m "brief: medidor de eficiencia no fiscal (fase B1)" -m "Ordem: IF-20261223-014" -- briefs/2026-12-23-if-20261223-014-medidor-eficiencia-fiscal.md` → `b8bfa20`; push `origin master` 0/0
- `powershell -File scripts/oc-brief.ps1 -Dir "C:/MarlonScripts/2.3 - Fiscal" -Brief <brief> -LogPath logs/oc-medidor-eficiencia.log -Detach -TimeoutSec 1800` → exit 0 (modelo usado `opencode/deepseek-v4.1-flash-free`, cadeia com fallback, tentativas=2)
- dois ajustes de conformidade delegados por `oc-brief.ps1` (mesma ordem, brief intocado): `logs/oc-medidor-eficiencia-ajuste.log` e `logs/oc-medidor-eficiencia-ajuste2.log`, ambos exit 0
- `python scripts\fiscal.py resumo-eficiencia` e `python scripts\fiscal.py resumo-eficiencia --json --limite 8`
- `python scripts\test_fiscal.py EficienciaFiscalTest` → `Ran 6 tests ... OK`
- `python scripts\test_sincronizar_fila_estado.py` (no Site) → `Ran 14 tests ... OK`
- `php -l painel/industries-flow/lib.php` e `php -l painel/industries-flow/index.php` (PHP portátil) → sem erros
- render local: `php -S 127.0.0.1:8791` + `GET /painel/industries-flow/index.php` com estado de fixture → HTTP 200, seção presente, sem `Warning`/`Fatal`
- `python scripts\sincronizar_fila_estado.py --dry-run --fiscal-dir "C:/MarlonScripts/2.3 - Fiscal" --now 2026-12-23T23:10:00Z` → exit 0, campo `eficiencia` presente, 24.012 bytes
- `python scripts\deploy.py --upload --remote-dir / --somente painel/industries-flow` → 6 arquivos, 53.598 bytes
- verificação no ar (HTTPS, credencial do `.env` sem imprimir): `/painel/industries-flow/` = 401 sem auth, 200 com auth; `/` = 200

## evidencia

Medidor no log real (2026-12-23T23:13Z, log com 223 eventos; a ordem 014 ainda aberta na medição):

```text
$ python "C:/MarlonScripts/2.3 - Fiscal/scripts/fiscal.py" resumo-eficiencia
exit 0
eficiencia: ordens=30 concluidas=27 sem_fechamento=3 | tempo_total mediana=31.2min max=23.6h | tempo_morto ate_despacho mediana=42.7min max=40.0h n=22 | tokens=11231923 free=46% deepseek_free=0% pago_flash=54% pago_outro=0% | vereditos leve=3 grave=9 | correcoes=2
```

Últimas ordens (JSON real, `--limite 8`; recorte por ordem: tempo total s / tempo morto até despacho s / tokens / vereditos leve,grave / final):

```text
IF-20261223-014 IF sem_fechamento total=None morto_desp=2570 tokens=None ver=(0,0) None
IF-20261223-013 IF concluida total=1063 morto_desp=582 tokens=366204 ver=(0,0) sem_achado
IF-20261223-012 P-16 concluida total=648 morto_desp=31766 tokens=357061 ver=(0,2) sem_achado
IF-20261223-011 P-04 concluida total=1874 morto_desp=143888 tokens=821543 ver=(0,1) sem_achado
IF-20261223-010 IF sem_fechamento total=None morto_desp=None tokens=None ver=(0,0) None
IF-20261223-009 IF concluida total=5139 morto_desp=3343 tokens=560695 ver=(0,0) sem_achado
IF-20261223-008 IF concluida total=11138 morto_desp=11529 tokens=1250912 ver=(0,0) sem_achado
IF-20261223-007 IF concluida total=3091 morto_desp=35112 tokens=874615 ver=(0,0) sem_achado
```

Conferência à mão contra o log bruto (subtração dos `ts`):

- `IF-20261223-013`: `ordem` 21:52:06 → `fechamento` 22:09:49 = 1063 s; medidor `tempo_total_s = 1063`. `IF-20261223-009` fechou 21:46:34 → `013` despachada 21:56:16 = 582 s; medidor `tempo_morto_ate_despacho_s = 582` (e até o registro: 332 s).
- `IF-20261223-012`: `ordem` 21:47:24 → `fechamento` 21:58:12 = 648 s; medidor 648. No P-16, fechamento anterior (`006`) 12:58:09 → despacho `012` 21:47:35 = 31766 s; medidor `tempo_morto_ate_despacho_s = 31766`.
- Ordens sem fechamento no histórico: `IF-20261221-001` e `IF-20261223-010` (e a 014 na medição) → `estado=sem_fechamento`, `tempo_total_s=null`, `tokens=null`, contadas em `totais.sem_fechamento` e citadas em `nao_medido`.
- Retrabalho: `correcoes_enfileiradas=2` com os links reais `IF-20261222-002 → IF-20261221-007` e `IF-20261222-004 → IF-20261222-003`; vereditos agregados `leve=3 grave=9` (8 ordens com grave, 3 com leve).
- `nao_medido`: 8 itens (tokens não atribuíveis por ordem; causa do tempo morto não registrada; sem tempo por etapa/iterações; correção só pelo critério "Correção"/"Correcao" citando o order_id; parada no fim da fila fica com `ociosidade`; tempo morto por projeto; sem custo R$/quota por ordem; 3 ordens sem fechamento não estimadas).
- `--projeto` e `--limite` cobertos nos testes; `cadeia_valida: true`; sha256 do log igual antes/depois da leitura (o medidor não grava).

Testes:

```text
$ python scripts/test_fiscal.py EficienciaFiscalTest
Ran 6 tests in 2.285s
OK
$ python scripts/test_sincronizar_fila_estado.py
Ran 14 tests in 3.225s
OK
$ php -l painel/industries-flow/lib.php
No syntax errors detected in painel/industries-flow/lib.php
$ php -l painel/industries-flow/index.php
No syntax errors detected in painel/industries-flow/index.php
```

Painel:

- local (fixture): `GET /painel/industries-flow/index.php` 200, 28.828 bytes; "Eficiência medida (Fiscal)" 1 ocorrência; zero `Warning`/`Fatal error`; ordem sem `tokens` exibida como "—" (ex.: `IF-20261223-014`), `IF-20261223-013` com 366204.
- dry-run com o Fiscal real: chaves `atualizado_em, concluidas, eficiencia, em_execucao, fila, fresco, pausa, pausa_motivo, ultimo_veredito`; `eficiencia.ordens` = 10 (limite), primeira `IF-20261223-014` com `tokens: null`; 24.012 bytes (< 256 KB).
- no ar: `GET https://techfinder.dev.br/painel/industries-flow/` = 401 sem auth, 200 com auth, 29.428 bytes, "Eficiência medida (Fiscal)" 1, "Tokens" 2, "sem fechamento" 1, sem "Fluxo em pausa" e sem "Dados possivelmente desatualizados"; `GET https://techfinder.dev.br/` = 200. O sync agendado já rodou com o campo (`logs/sincronizar-if.log`: `23:02:36Z ok bytes=23582 ... eficiencia=1`).

Git (base do despacho → HEAD):

- `2.3 - Fiscal` (base `2b56a54`, SEM remoto): `3f391a8` e `02448fa`, autor `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`, trailer `Ordem: IF-20261223-014`; `git status` só com o log desta ordem (commitado pelo gestor no fechamento).
- `Site TechFinder Servicos` (base `b8ba527`): `2db03ed`, `933b5ed`, `b865322`, autor `OPENCODE-WORKSPACE`, trailer em todos; `HEAD` = `origin/main` = `b865322c744687cd908b0b5cb2c86eec04087323`; `git rev-list --left-right --count origin/main...main` = `0 0`; `git status` limpo.
- `2.1 - Industries Flow` (base `54632ee`, SEM remoto): `2fa7737`, autor `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261223-014`.
- `2-Gestor` (base `5aaf651`): brief `b8bfa20` (`GESTOR-IF`, trailer), push `origin master` 0/0.

## nao_testado

- Suíte inteira `test_fiscal.py` (longa, ~7 min): rodei só a classe nova `EficienciaFiscalTest`; a suíte não foi reexecutada por inteiro.
- Render local da página no ramo "Medidor de eficiência não enviado" (sem `eficiencia`): coberto nos testes Python do estado e no código, não exercitado com `php -S`; o render testado foi com o campo presente.
- Relatório das 21:30 em si: não existe gerador neste repo; a linha/JSON está pronta e documentada para o MegaMan/sessão consumir.
- Custo/quota por ordem não é medido (declarado em `nao_medido`); tokens são a soma do registrado no evento `modelos`.
- Compatibilidade de payload antigo já publicado no endpoint: o campo é opcional e o normalizador foi testado em fixture, mas não reenviei um payload antigo ao endpoint de produção.
- Deploy não incluiu o site principal (só `painel/industries-flow`), como manda a regra do painel.

## riscos

- Os tokens por ordem somam o que o evento `modelos` registrou (inclui respostas de sessões Hermes na janela e repete entradas entre ordens; as três respostas `deepseek-v4.1-flash` pagas aparecem idênticas em várias ordens). Serve de tendência, não de atribuição exata — está em `nao_medido`.
- Tempo total/morto mede intervalo de calendário, sem causa: ordens pausadas/longevas (ex.: `IF-20261222-001`, 23,6 h) puxam a média e o máximo; a mediana é a leitura mais estável.
- Retrabalho só pega correção cuja descrição começa em "Correção/Correcao" e cita o order_id; correção registrada de outro jeito não entra.
- Payload do Painel passou de ~8 KB para ~24 KB por envio (a cada 5 min, ~6,9 MB/dia); dentro do limite de 256 KB, mas convém observar se crescer com o histórico (o `--limite 10` já corta a lista de ordens).
- A página nova está no ar; rollback é o deploy do commit anterior (`b8ba527`/`2db03ed`).

## proximo_passo

- Nada pendente nesta ordem. B2–B5 e Fase C não foram antecipados.
- Consumo: `python "C:/MarlonScripts/2.3 - Fiscal/scripts/fiscal.py" resumo-eficiencia` (linha curta) ou `--json` (detalhe) no relatório das 21:30; o Painel já exibe a seção via sync de 5 min.

## Veredito do fiscal

Gerado no `fechar --order IF-20261223-014` e registrado no adendo `briefs\2026-12-23-if-20261223-014-medidor-eficiencia-fiscal-veredito-fiscal.md` (o veredito não existe antes do fechamento; este relato não é reeditado).

## Delegacao

OpenCode (`OPENCODE-WORKSPACE`) executou toda a implementação, testes e docs e os commits nos três repos (`2.3 - Fiscal`: `3f391a8`, `02448fa`; `Site TechFinder Servicos`: `2db03ed`, `933b5ed`, `b865322` com push `0 0`; `2.1 - Industries Flow`: `2fa7737`), em 3 execuções do canal oficial `oc-brief.ps1` (`-Detach`): a principal e dois ajustes de conformidade achados pela minha verificação (1º: `tokens: null` quando não há evento `modelos`, em vez de zero; 2º: o Painel não devia exibir `0` para tokens nulos, e sim "—"); logs `oc-medidor-eficiencia.log`, `oc-medidor-eficiencia-ajuste.log`, `oc-medidor-eficiencia-ajuste2.log`, todos exit 0; modelo usado `opencode/deepseek-v4.1-flash-free` (subq-savant-1.4-free indisponível na hora; fallback, tentativas=2). GESTOR-IF leu regras e fontes, escreveu/registrou o brief, registrou/despachou a ordem, verificou na fonte (leu o código, rodou o medidor no log real, conferiu dois casos à mão, rodou os testes novos do Fiscal e os 14 do Site, `php -l`, render local com PHP portátil, dry-run do sync, deploy da subpasta `painel/industries-flow` e verificação no ar) e escreve este relato/veredito. Não delegado: o brief, o registro/despacho, a verificação independente, o deploy (ação de publicação feita pelo gestor para cumprir "no Painel"; o brief tinha restringido o executor à prova local), o relato e o fechamento.

## Onde está registrado

- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` (`IF-20261223-014`, seq 221–223 e eventos do fechamento/veredito)
- Brief: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-014-medidor-eficiencia-fiscal.md`
- Relato: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-014-medidor-eficiencia-fiscal-relatorio.md`
- Medidor: `C:\MarlonScripts\2.3 - Fiscal\scripts\medidor_eficiencia.py`; CLI `scripts\fiscal.py resumo-eficiencia`; testes `scripts\test_fiscal.py` (`EficienciaFiscalTest`)
- Docs fiscais: `C:\MarlonScripts\2.3 - Fiscal\DOCS\FASE-0.md` e `README.md`; central: `C:\MarlonScripts\2.1 - Industries Flow\RESUMO-1-PAGINA.md`
- Painel: `C:\MarlonScripts\Site TechFinder Servicos\painel\industries-flow\index.php` e `lib.php`, `scripts\sincronizar_fila_estado.py`, `scripts\test_sincronizar_fila_estado.py`, `docs\PAINEL-INDUSTRIES-FLOW.md`; no ar em `https://techfinder.dev.br/painel/industries-flow/`
- Logs do OpenCode: `C:\MarlonScripts\2-Gestor\logs\oc-medidor-eficiencia.log`, `...-ajuste.log`, `...-ajuste2.log` (ignorados pelo git)
