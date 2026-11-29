# Brief — P-08 · T-P08-004b · estabilizar probe cru + settings fail-closed

**Projeto:** Agendador por IA (P-08)
**Executor:** OpenCode
**Data:** 2026-11-29
**Natureza:** correção de teste intermitente e de segurança de configuração. Sem features novas.

## Contexto medido (não re-investigue)

- T-P08-004 entregue: **37/37** em duas de três execuções; commit `795b022`.
- Numa execução, `test_raw_stdio_one_line_json_no_extra_stdout` falhou com `StopIteration`
  no `id=3`: o teste manda `initialize`, `notifications/initialized` e `tools/list` de uma vez
  e fecha o stdin; o servidor pode sair antes de responder o `tools/list`. O probe SDK passa e
  o app/MCP funcionam. É **flake do teste**, não do runtime.
- `settings.json`: ausente → `allow_write/allow_delete = true` (correto, default do Marlon);
  JSON inválido → também `true` (fail-open). Em corrupção, deve bloquear escrita.

## O que fazer

1. **Probe cru determinístico** em `tests/test_mcp.py`:
   - Trocar o `subprocess.run(input=...)` por `Popen` com stdin/stdout: escrever `initialize`,
     ler a resposta `id=1` com timeout; escrever `notifications/initialized` + `tools/list`,
     ler a resposta `id=3` com timeout; fechar. Preservar a checagem de que **todo stdout é
     JSON** (nada extra).
   - Rodar a suíte **3 vezes**; todas devem dar 37/37. Colar as três saídas no relatório.
2. **Settings fail-closed**:
   - `load_settings()`: arquivo ausente → `{allow_write: true, allow_delete: true}`;
     arquivo existente com JSON inválido → `{allow_write: false, allow_delete: false}` e
     warning no stderr/log; não sobrescrever o arquivo automaticamente.
   - A UI mostra o aviso “Configuração de acesso inválida; escrita bloqueada até corrigir”.
   - Teste: arquivo corrompido → as 4 tools de escrita retornam erro; as de leitura funcionam.
3. **Verificar**: 37/37 × 3; `/health` 200; 7 tools; `opencode mcp list` → `todo connected`;
   commit só da pasta, `EXECUTOR-P08`, sem push.

## Limites

- Sem login real/Graph real; use fake.
- Não alterar o comportamento normal (ausente → full; válido → o que está no arquivo).
- Não tocar no config global do OpenCode; se o app do Marlon estiver na 8791, use 8899 nos testes.
- Se algo do brief contradisser a realidade, pare e reporte.

## Aceite

- Suíte **37/37 em 3 execuções**; corrupção bloqueia escrita; leitura segue; 7 tools; commit.
