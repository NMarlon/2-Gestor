# IF-20261224-002 — Fase B4: brief mínimo por referência + relato curto fixo (relato)

## RESULTADO

Fase B4 entregue e medida. O Fiscal agora reprova relato fora do formato curto fixo v1 a partir de 2026-12-24T04:00:00Z: F5 valida nome `AAAA-MM-DD-*-relatorio.md`, título `# ...`, as 9 seções `## ` na ordem canônica com conteúdo não vazio, última linha `Ordem: <order_id>` e teto de 8.000 caracteres; F3 exige a literal `Ordem: <order_id>` no texto do brief pós-corte; F7 acusa arquivo da ordem alterado depois do registro no brief por referência. A norma v1 (brief mínimo por referência + templates) está em `2.1 - Industries Flow\DOCS\BRIEF-E-RELATO-PADRAO.md`. O corte é por `ts` do evento no JSONL: o histórico anterior não muda (o `auditar --auto` segue seguro; F5 já é reincidente no projeto IF). OpenCode implementou código/testes/docs (3 commits com trailer); GESTOR-IF registrou/despachou, escreveu brief e relato, reexecutou os testes, mediu e fecha.

## status

CONCLUIDO. Código, testes (75 OK) e docs implantados; na sequência: push do 2-Gestor, fechamento e adendo do veredito.

## arquivos_alterados

- `C:\MarlonScripts\2.3 - Fiscal` (sem remoto): `scripts\fiscal.py`, `scripts\test_fiscal.py`, `DOCS\FASE-0.md`, `DOCS\CHECAGENS-F1-F14.md`; commit `d927cfe` (`OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261224-002`).
- `C:\MarlonScripts\2.1 - Industries Flow` (sem remoto): `DOCS\BRIEF-E-RELATO-PADRAO.md` (novo), `RESUMO-1-PAGINA.md`, `REGRAS.md` (regra 24), `README.md`; commit `22d993c` (`OPENCODE-WORKSPACE`, trailer).
- `C:\MarlonScripts\2-Gestor` (`origin` master): `AGENTS.md`, `DOCS\TEMPLATE-BRIEF-MINIMO.md`, `DOCS\TEMPLATE-RELATO-CURTO.md`, `DOCS\00-INDICE.md`; commit `e45c98b` (`OPENCODE-WORKSPACE`, trailer). Brief `93b5381`, este relato, adendo do veredito e caderno `DOCS\P-IF-Central\GESTOR.md` (`GESTOR-IF`, trailer).

## comandos_executados

- `python scripts\despachante.py despachar --order IF-20261224-002 --repo "2.3 - Fiscal" --repo "2.1 - Industries Flow" --repo "2-Gestor" --gestor GESTOR-IF --ator megaman` (seq 299) e `brief --arquivo ...` (seq 300).
- `powershell -File scripts\oc-brief.ps1 ... -TimeoutSec 3000 -Detach` → `exit=0`, `modelo_usado=opencode/deepseek-v4.1-flash-free`, `tentativas=2` (1º modelo free indisponível).
- `python -m unittest test_fiscal.FormatoRelatoV1Test -v` (gestor) → `Ran 12 tests ... OK`.
- `python scripts\test_fiscal.py` (gestor, suíte inteira) → `Ran 75 tests in 664.425s ... OK`, `EXIT=0`.

## evidencia

- `Ran 12 tests in 124.773s` / `OK` — `FormatoRelatoV1Test`: v1 válido, legado, fora de ordem, vazia, sem `Ordem`, ordem errada, >8000, nome fora, pré-corte, brief por referência, arquivo alterado (F7), brief sem trailer (F3).
- `Ran 75 tests in 640.432s` / `OK` (execução do OpenCode, `EXIT=0`) e `Ran 75 tests in 664.425s` / `OK` (reexecução do gestor), em `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\test_fiscal_IF-20261224-002.out`.
- `grep -n "FORMATO_B4_DESDE" scripts\fiscal.py` → `FORMATO_B4_DESDE = "2026-12-24T04:00:00Z"`, `RELATO_MAX_CHARS = 8000`, `problemas_formato_relato`.
- `git log -1` dos 3 commits com `OPENCODE-WORKSPACE` e trailer `Ordem: IF-20261224-002`; `git status --short` dos repos limpo (fora `log/industries-flow.jsonl` do gestor, o relatório solto antigo `2026-12-24T013611Z-IF-20261223-018.md` e os `cache/` ignorados).
- Corte medido: maior `ts` de relato anterior = `2026-12-24T03:29:42Z` (histórico intacto); este relato é posterior a `04:00:00Z`.

## nao_testado

- Push dos repos sem remoto (`2.3 - Fiscal`, `2.1`): declarado.
- Execução do formato v1 numa ordem futura real: ainda não existe outra ordem pós-corte; coberto pelos testes com log temporário.
- `fiscal.py auditar --auto` no log real: não rodado (global); o corte por `ts` cobre o histórico e há teste de pré-corte.

## riscos

- F5 já é reincidente no projeto IF (vereditos 122 e 274): novo relato fora do v1 vira F5 leve → grave/pausa. Os próximos gestores devem seguir `2.1 - Industries Flow\DOCS\BRIEF-E-RELATO-PADRAO.md` (skill do gestor atualizada).
- O corte é constante no código (`2026-12-24T04:00:00Z`): evento com relógio muito fora da ordem pode escapar do check; sem efeito no histórico.
- O formato exige `## Onde está registrado` com acento e `## ` exato; templates e testes cobrem.

## proximo_passo

- `git push` do 2-Gestor, `fechar --order IF-20261224-002 --ator megaman`, adendo do veredito e commit de `log\industries-flow.jsonl` + relatório do Fiscal.
- Próxima da fila: `IF-20261224-003` (auto-recuperação de bloqueios), já registrada e despachável pelo cron.

## Delegacao

- OpenCode (`OPENCODE-WORKSPACE`, sessão `ses_d59cb3200ffeXCR7QDCH19IwJb`): código, testes e docs (`d927cfe`, `22d993c`, `e45c98b`).
- GESTOR-IF: registro/despacho/brief/relato/medição, reexecução da suíte, push, fechamento e adendo. Nenhum `SOUL.md`/`AGENTS.md` de perfil tocado.

## Onde está registrado

- Despachante/Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` (`IF-20261224-002`).
- Norma: `C:\MarlonScripts\2.1 - Industries Flow\DOCS\BRIEF-E-RELATO-PADRAO.md`; templates em `2-Gestor\DOCS\`.
- Brief: `C:\MarlonScripts\2-Gestor\briefs\2026-12-24-brief-minimo-relato-curto.md`; este relato; adendo `2026-12-24-brief-minimo-relato-curto-veredito-fiscal.md`.
- Log do OpenCode: `C:\MarlonScripts\2-Gestor\logs\oc-brief-minimo-relato.log`.

Ordem: IF-20261224-002
