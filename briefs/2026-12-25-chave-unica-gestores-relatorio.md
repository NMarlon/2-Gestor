# IF-20261225-001 — chave única (chave-mestra) para todos os gestores Hermes (relato)

## RESULTADO

CONCLUIDO — chave única entregue e provada na fonte, sem restart do gateway. Passo 0 (02:52–02:56 BRT): `em_execucao=[]` e `pausa=false` em IF, P-04, P-09, P-13, P-16, P-17 e P-18; último veredito IF seq 431 `sem_achado`; nenhuma sessão viva além desta (`api_1798177970_3690215c`); sem claim para a ordem; ticks do cron 03:00:38 e 03:15:39 gravaram `skip: ordem-em-andamento IF-20261225-001`; registro+despacho na mesma chamada (seq 433/434) deixou `em_execucao=[IF-20261225-001]`. **Decisão técnica:** chave-mestra = `API_SERVER_KEY` já existente do perfil `default` (a mesma que o MegaMan guarda), nenhuma credencial nova; os 11 perfis de gestor receberam o mesmo valor no `.env` via script `chave_mestra_gestores.py` (substituiu as chaves próprias; `default`, `fiscal`, `manager-developer-hermes`, `p05-painel` intocados). O `.env` é relido por bytes a quente: sem restart. **Novidade medida:** o clone de perfil NÃO herda `API_SERVER_KEY` (`api_server` entra na lista de canais removidos pelo clone; perfil recém-criado deu 401) — o aceite usou a alternativa prevista na ordem: passo script determinístico documentado; ajuste 01 corrigiu doc e registrou E-078. **Aceitação (5 pontos):** (1) GET `/p/<perfil>/v1/models` com a chave-mestra → `200` nos 11 perfis de gestor; (2) sem chave → `401` e chave errada → `401` nos 11; (3) perfil descartável `chave-unica-teste-20261225` (criado por `hermes profile create ... --clone-from painel-p05`): sem chave deu `401`, após `chave_mestra_gestores.py aplicar --perfil` deu `200`/`401`/`401` (sem colagem manual); depois removido (GET → `404`); (4) sessão viva: `ponte_api_perfil.py despachar` criou a sessão persistente `Gestor` (`api_1798179811_e21b8532`) e duas ordens de teste (`IF-TESTE-20261225-A/B`) reusaram a MESMA sessão (message_count 3→5; 1 sessão `Gestor`); (5) cron/painel/fiscal seguem: tick do cron com skip da ordem; `sincronizar_fila_estado.py --dry-run` publicou `em_execucao=[IF-20261225-001]` com a sessão atual; `despachante.py status` e `fiscal.py pre-averiguar` ok.

## status

CONCLUIDO — escopo entregue e medido na fonte; commits `OPENCODE-WORKSPACE` + trailer; `2-Gestor` push 0/0; `2.1` e `2.3 - Fiscal` sem remoto (declarados); `estado/modelos-*` do vigia não commitado.

## arquivos_alterados

- `2-Gestor` (`fc88ffe` brief; `e6f7969` código/testes; `3c2d4b7` docs): `briefs/2026-12-25-chave-unica-gestores.md`, `scripts/chave_mestra_gestores.py` (novo), `scripts/ponte_api_perfil.py`, `scripts/testes/test_chave_mestra_gestores.py` (novo), `scripts/testes/test_ponte_api_perfil.py`, `DOCS/07-GESTORES.md`, `DOCS/03-ERROS-E-APRENDIZADOS.md` (E-078); relato e adendo (GESTOR-IF).
- `2.1 - Industries Flow` (`fe338e3`, `494679b`): `DOCS/PONTE-API-PERFIL.md`.
- Fora de repo: 11 `.env` de perfis de gestor (mesmo valor da mestra; valor nunca impresso), perfil descartável criado e removido.

## comandos_executados

- Gestor/MegaMan: `despachante.py status` (global), `registrar-ordem`/`despachar`, `brief`, `commit-agent.sh`, `oc-brief.ps1 -Detach` (2 execuções: principal + ajuste 01), `chave_mestra_gestores.py verificar/aplicar`, probes HTTP `GET /p/<perfil>/v1/models`, `hermes profile create/delete chave-unica-teste-20261225`, `ponte_api_perfil.py despachar/sincronizar --registro scratch` (2 ordens teste), `fiscal.py teto/pre-averiguar`, `sincronizar_fila_estado.py --dry-run`, `fechar`.
- OpenCode (delegado): `oc-20261225-001-chave-unica.log` (exit 0; `opencode-go/deepseek-v4.1-flash` após free esgotado) e `oc-20261225-001-ajuste01.log` (exit 0; `opencode/deepseek-v4.1-flash-free`): script, dispatcher, testes, docs, commits `e6f7969`, `fe338e3`, `3c2d4b7`, `494679b`.

## evidencia

- Passo 0: 7 projetos `em_execucao=[]`, `pausa=false`; 2 ticks do cron com `skip: ordem-em-andamento IF-20261225-001` (03:00:38, 03:15:39); `em_execucao` após despacho = `['IF-20261225-001']`.
- Chave mestra: `sha256-12=33f883b0efe6`, `len=64` nos 11 `.env` (`verificar` exit 0; antes: 10 `diferente`, curriculos-p18 `ausente`).
- HTTP (11 perfis): `com_mestra=200 sem_chave=401 chave_errada=401` em todos; perfil descartável: antes do script `com_mestra=401`, depois `200/401/401`, removido → `404`.
- Sessão: `despacho ok order=IF-TESTE-20261225-A ... session_id=api_1798179811_e21b8532`; `B` com o mesmo `session_id`; `GET /api/sessions?title=Gestor` = 1 sessão (`message_count` 3→5); `status` dos runs = `completed`.
- Testes: `test_chave_mestra_gestores.py` `Ran 7 tests ... OK`; `test_ponte_api_perfil.py` `Ran 14 tests ... OK` (novos: reuso de sessão, perfis distintos, `session_id` no corpo, falha fail-closed).
- `pre-averiguar --order IF-20261225-001`: `ordem=true brief=true brief_antes_do_primeiro_commit=true sessao_opencode=3 commits_com_trailer=5 perguntas=0 achados=0` (antes do relato; relato=false esperado).
- Painel: `sincronizar_fila_estado.py --dry-run` às 06:24:59Z: `em_execucao=[('IF-20261225-001','IF','default','api_1798177970_3690215c',0)]`, `pausa=false`.
- Teto (03:29 BRT): `percentual_atual=20.0`, `consumo_dia_pp=0.0`, `projecao_fim=20.0`, `gatilho=false`, exceção `TETO` seq 356 (IF, até 2027-01-01T02:59:59Z).
- Commits: `2-Gestor` `origin/master` = HEAD após push (0/0); `2.1` sem remoto; `git status` só `cache/` não rastreado no 2-Gestor.

## nao_testado

- `2.1 - Industries Flow` e `2.3 - Fiscal` não têm remoto (declarado, F11 anota `nao_verificado`).
- Gateway não foi reiniciado (não foi necessário; hot reload do `.env` medido por HTTP).
- Perfil novo criado por método diferente do clone padrão: coberto pelo script `aplicar --perfil`, não testado em outro método.

## riscos

- Uma única chave abre todos os `/p/<perfil>/` (perda de isolamento entre perfis aceita pelo NMarlon em 2026-12-25; rede privada Tailscale, sem Funnel, 443 é OpenCode web).
- O clone de perfil novo não herda a chave: sem rodar `chave_mestra_gestores.py aplicar --perfil <nome>` o perfil fica 401 (documentado em PONTE-API-PERFIL.md e 07-GESTORES.md; E-078).
- Duas execuções OpenCode (uma no modelo pago flash por free esgotado) e 2 runs pequenos no perfil descartável consumiram pouco; teto em 20,0%, exceção vigente, sem bloqueio.

## proximo_passo

- MegaMan/DEV: usar a credencial do perfil default (a mesma do cofre) em `/p/<perfil>/...`; veredito do fiscal no adendo `2026-12-25-chave-unica-gestores-veredito-fiscal.md`.
- Ao criar gestor novo: `python scripts\chave_mestra_gestores.py aplicar --perfil <nome>` (e `verificar`).

## Delegacao

- OpenCode (delegado): `chave_mestra_gestores.py`, `ponte_api_perfil.py` (sessão persistente), testes e docs; commits `e6f7969`, `fe338e3`, `3c2d4b7`, `494679b`, logs em `2-Gestor/logs/`.
- Gestor/MegaMan (não delegado): Passo 0, registro/despacho/brief, aplicação da chave-mestra nos 11 `.env` reais (operação com segredo, só hash na saída), probes HTTP, criação/remoção do perfil descartável, verificação, push, relato e fechamento — atos de contrato.

## Perguntas do OpenCode

- Nenhuma: `pre-averiguar` = `perguntas=0`; os textos finais do OpenCode não trouxeram pergunta objetiva ao gestor; a divergência do clone foi tratada no ajuste 01 (mesma ordem, brief original intocado).

## Onde está registrado

- Brief: `2-Gestor/briefs/2026-12-25-chave-unica-gestores.md`; ajuste: `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\if-20261225-001\ajuste-01.md`; relato: este arquivo; adendo do veredito em `2-Gestor/briefs/`.
- Scripts/docs: `2-Gestor/scripts/chave_mestra_gestores.py`, `2-Gestor/scripts/ponte_api_perfil.py`, `2-Gestor/scripts/testes/`, `2-Gestor/DOCS/07-GESTORES.md`, `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md` (E-078), `2.1 - Industries Flow/DOCS/PONTE-API-PERFIL.md`.
- Logs/evidências: `2-Gestor/logs/oc-20261225-001-chave-unica.log`, `oc-20261225-001-ajuste01.log`, `scratch/if-20261225-001/` (`probe_master.py`, `ponte-teste-registro.jsonl`, `painel_dry.json`); `2.3 - Fiscal/log/industries-flow.jsonl` (seq 433+).

Ordem: IF-20261225-001
