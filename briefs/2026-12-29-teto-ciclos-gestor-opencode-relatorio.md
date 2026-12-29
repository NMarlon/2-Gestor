# Relato IF-20261229-001 — Teto de ciclos Gestor↔OpenCode (3 idas e voltas) com chave única on/off

## RESULTADO

COMPLETO. Teto de ciclos entrou determinístico (sem IA): todo `oc-brief.ps1` (uma ida e volta Gestor→OpenCode) é contado por ordem; 3 rodadas sem resolver = bloqueia a 4ª, grava resumo, escala ao NMarlon (`aguardando_decisao` no ledger = libera a vaga) e para. Chave única para desligar: `C:\MarlonScripts\2-Gestor\config\teto-ciclos.json` com `{"ativo": false}` — vale na hora, sem reiniciar; `true` religa. Quem conta é o script (`scripts\ciclos.py`, stdlib), chamado pelo `oc-brief.ps1` antes do `opencode run`.

## status

CONCLUIDO — entregue, provado e pronto para fechamento.

## arquivos_alterados

2-Gestor (commit 3496c04, OPENCODE-WORKSPACE, Ordem: IF-20261229-001):
- config\teto-ciclos.json (novo: {"ativo": true} — a chave única) e config\LEIA-teto-ciclos.txt (novo, instrução ao NMarlon)
- scripts\ciclos.py (novo, 362 linhas: contar/status/zerar; exit 0 permite, exit 3 bloqueia+escala; idempotente por ordem)
- scripts\oc-brief.ps1 (+61: conta antes do opencode run; bloqueia com exit 3; -Check mostra "ciclos: N/3 ativo=..." sem contar)
- scripts\testes\test_ciclos.py (novo, 450 linhas, 13 testes)
- DOCS\18-TETO-CICLOS-GESTOR-OPENCODE.md (novo, canônico) + DOCS\00-INDICE.md (ponteiro)
2-Gestor GESTOR-IF: briefs\2026-12-29-teto-ciclos-gestor-opencode.md (8cf9b81) e este relato.
2.1 - Industries Flow GESTOR-IF 5680a4f: RESUMO-1-PAGINA.md (ponteiro de 1 linha).

## comandos_executados

$ cd "C:/MarlonScripts/2-Gestor" && python scripts/testes/test_ciclos.py → Ran 13 tests in 24.311s / OK (exit 0)
$ python scripts/ciclos.py contar --order IF-20261228-010 --estado-dir <tmp> --ledger <cópia> (4x) → 1/3, 2/3, 3/3 exit 0; 4ª exit 3 "teto de ciclos esgotado (3 idas e voltas sem teste passar)"
$ repetir a 4ª → exit 3 e continua UM só evento aguardando_decisao na cópia do ledger
$ com config tmp {"ativo": false}: 4 chamadas → exit 0 "teto-ciclos DESLIGADO (ativo=false)", estado.json inalterado (cmp igual)
$ powershell oc-brief.ps1 ... -Check (2x, brief IF-20261229-001) → "[oc-brief] ciclos: 0/3 ativo=true" nas duas; contagem continua 0 (não incrementa)

## evidencia

- Testes: `Ran 13 tests in 24.311s` / `OK` exit 0 (com `-v`: 13 testes; OPENCODE registrou também `Ran 1 test in 1.820s OK` no test_oc_brief_identidade.py, sem regressão).
- Contador (estado/ledger cópia em scratch): `ciclos: 1/3` → `2/3` → `3/3` exit 0; 4ª exit 3; resumo gerado em `logs\ciclos\resumo-<order>.md` (no teste tmp: `scratch\cc-test\estado\resumo-IF-20261228-010.md`) com ciclos datados e motivo; cópia do ledger ganhou 1 evento `aguardando_decisao` (seq 876 na cópia, ator gestor, motivo "Teto de ciclos Gestor<->OpenCode: 3 idas e voltas sem teste passar (IF-20261229-001)"); repetição do bloqueio: ainda 1 evento.
- Chave desligando: config off → 4 chamadas exit 0, `teto-ciclos DESLIGADO (ativo=false)`, `estado.json` byte-igual antes/depois.
- -Check do oc-brief: imprime `[oc-brief] ciclos: 0/3 ativo=true` e NÃO incrementa (0 antes e depois das duas chamadas; `scripts\ciclos.py status --order IF-20261229-001` = 0).
- `config\teto-ciclos.json` = `{"ativo": true}` (chave única; `config\LEIA-teto-ciclos.txt` explica o true/false ao NMarlon).
- Commits: `3496c04` OPENCODE-WORKSPACE (trailer `Ordem: IF-20261229-001`), `8cf9b81` brief e `5680a4f` (2.1) GESTOR-IF; push 2-Gestor/2.1 0/0 conferido por `git rev-list --left-right --count origin/master...HEAD`.

## nao_testado

- O ramo de bloqueio do `oc-brief.ps1` (exit 3 antes do `opencode run`) não foi disparado contra o OpenCode real (para não rodar OpenCode); a contagem/bloqueio foi provada no `ciclos.py` e o `-Check` provou a leitura no ps1; o trecho do ps1 foi conferido por leitura do diff.
- "teste passar" não é julgado pelo script: o limite conta as rodadas oc-brief da ordem; quem encerra a contagem é o fechamento da ordem (ou o zero manual após decisão do DEV).
- Rodada real de um 4º oc-brief de ordem de verdade (só em cópia).
- Comportamento em outra máquina (só neste PC).

## riscos

- Conta qualquer execução do oc-brief.ps1 com a linha `Ordem:` do brief (inclusive ajustes e --Detach: conta 1x no filho). Se o gestor precisar de mais de 3 rodadas legítimas, bloqueia e escala — é o desenho ("escala pro NMarlon").
- Após o NMarlon decidir retomar, a contagem continua esgotada: o gestor roda `python scripts\ciclos.py zerar --order <id> --motivo "..."` (documentado no DOCS 18) antes de outra rodada.
- `oc-brief.ps1` agora chama `python` (não pythonw) antes do opencode; roda dentro do wrapper oculto (sem janela). Se o `python` do PATH faltar, o script avisa e segue (não bloqueia).
- Bloqueio é fail-closed só no caminho de contagem: se `ciclos.py` der erro (≠0/≠3), o oc-brief avisa e segue sem bloquear (documentado).

## proximo_passo

- Uso normal: ninguém precisa fazer nada (contagem automática a cada oc-brief). No limite, o ledger ganha `aguardando_decisao` (vaga livre) e o NMarlon recebe o resumo em `2-Gestor\logs\ciclos\resumo-<order>.md`; ele decide; o gestor roda `ciclos.py zerar --order <id>` e retoma/`decisao`.
- Desligar a regra: abrir `C:\MarlonScripts\2-Gestor\config\teto-ciclos.json`, trocar `true` por `false`, salvar (vale na hora).

## Delegacao

OpenCode (OPENCODE-WORKSPACE, commit 3496c04; log em 2-Gestor\logs\oc-teto-ciclos.log, exit=0): escreveu ciclos.py, config+LEIA, os 13 testes, a integração no oc-brief.ps1, DOCS 18 + ponteiros (incluindo a edição do RESUMO-1-PAGINA em 2.1) e fez a prova viva em tmp. Gestor: brief/registro, commit do ponteiro 2.1 (5680a4f), verificação independente (13 testes, contar 1–3/4, idempotência, chave off, -Check 2x sem contar), relato, push, fechamento.

## Onde está registrado

- Ledger 2.3 - Fiscal\log\industries-flow.jsonl: ordem seq 861, despacho seq 866, brief seq 875, relato e veredito no adendo.
- Brief: 2-Gestor\briefs\2026-12-29-teto-ciclos-gestor-opencode.md (evento seq 875).
- Doc canônico: 2-Gestor\DOCS\18-TETO-CICLOS-GESTOR-OPENCODE.md; chave: 2-Gestor\config\teto-ciclos.json.

Ordem: IF-20261229-001
