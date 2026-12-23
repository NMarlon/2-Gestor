# Relato · IF-20261223-001 · Escopo por ordem no Fiscal

**order_id:** `IF-20261223-001`
**Brief:** `briefs/2026-12-23-escopo-por-ordem-fiscal.md`
**Origem:** DEV via MegaMan (plano aprovado em 2026-12-23; veredito seq 106 da IF-20261222-001)

RESULTADO: sucesso

status: concluido

arquivos_alterados:
- `2.3 - Fiscal/scripts/fiscal.py` (auditar/relatório: lista `fora_de_escopo`, cobertura por ordem)
- `2.3 - Fiscal/scripts/test_fiscal.py` (4 testes novos em `EscopoPorOrdemTest`)
- `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md` (E-069 complementado com “Correção aplicada (IF-20261223-001)”)

comandos_executados:
- `python scripts/despachante.py registrar-ordem --projeto IF ... --ator megaman` → `IF-20261223-001`
- `python scripts/despachante.py despachar --order IF-20261223-001 --repo "C:/MarlonScripts/2.3 - Fiscal" --repo "C:/MarlonScripts/2-Gestor" --gestor GERENTE --ator megaman`
- `python scripts/despachante.py brief --order IF-20261223-001 --arquivo ... --ator gestor`
- `bash scripts/commit-agent.sh GESTOR-IF ... -- briefs/2026-12-23-escopo-por-ordem-fiscal.md` → `92e3eaa`
- `powershell.exe -File scripts/oc-brief.ps1 -Dir "C:/MarlonScripts/2.3 - Fiscal" -Brief ... -LogPath logs/oc-escopo-por-ordem.log -Detach` → pid 15944, exit 0
- `python scripts/test_fiscal.py` → `Ran 42 tests in 394.627s` · `OK`
- `bash scripts/commit-agent.sh OPENCODE-FISCAL ... -- scripts/fiscal.py scripts/test_fiscal.py` → `022e9c3`
- `python scripts/fiscal.py --log <copia> --relatorios-dir <copia> auditar --order IF-20261222-001 --now 2026-12-23T04:30:00Z --json` (cópia do log, log real intocado)

evidencia:
- Escopo por ordem: commit de outra ordem no intervalo `base..HEAD` só deixa de ser F2 quando a cadeia daquela ordem está completa no log (trailer `Ordem:` próprio + evento `ordem` + `fechamento` + `veredito`). Coberto → lista `fora_de_escopo` do evento `veredito` e seção “Fora de escopo (cobertos por veredito próprio)” no relatório `.md`, com `order_id_origem`, `veredito_seq`, `veredito_ts`, `veredito_gravidade`.
- Continua F2 grave: trailer de ordem não registrada, ordem sem fechamento, ordem fechada sem veredito. Commit sem trailer continua `CADEIA-TRAILER` (leve).
- Prova na fonte (cópia do log real, sem escrever no real): auditoria da IF-20261222-001 → 41 commits cobertos em `fora_de_escopo` (IF-20261222-005:9, 007:6, 008:6, 002:5, 003:5, 004:5, 006:5; vereditos seq 62, 68, 74, 80, 86, 94, 102) e F2 caiu de 41 para 2 — os 2 restantes são commits da IF-20261223-001 (brief `92e3eaa`, código `022e9c3`) ainda sem fechamento/veredito, que é o esperado enquanto a ordem está aberta. A IF-20261222-001 não foi reaberta nem teve order_id duplicado; só foi auditada uma cópia.
- Testes novos (4): ordem longeva + commit de ordem fechada com veredito → sem F2, `fora_de_escopo` com origem e seq do veredito, seção no `.md`; commit sem trailer → `CADEIA-TRAILER`, sem F2; trailer de ordem sem veredito → F2; trailer de ordem desconhecida → F2. Os 38 testes antigos seguem verdes.
- Commits: `92e3eaa` (2-Gestor, brief, GESTOR-IF), `022e9c3` (2.3, OPENCODE-FISCAL), ambos com trailer `Ordem: IF-20261223-001`.

nao_testado:
- Suíte completa não rodou pelo executor: no ambiente do OpenCode desta sessão o shell não conseguia iniciar o `bash.exe` (harness inacessível), então ele implementou e escreveu os testes mas não conseguiu rodar. A suíte foi rodada pelo Hermes no repo e passou (42 testes OK).
- Push do 2.3: repo sem remoto (não há o que enviar).

riscos:
- A cobertura depende do evento `veredito` da ordem de origem estar no log; ordem fechada sem veredito continua apontando (comportamento desejado).
- Ordens de projeto diferente que fecharam sem veredito continuam gerando F2 em ordens longevas; é o limite deliberado da regra.

proximo_passo: nenhum obrigatório. Se o MegaMan quiser, o intervalo `despacho..fechamento` pode ser avaliado como refinamento futuro; não foi feito para não enfraquecer a auditoria.

Onde está registrado: `2.3 - Fiscal/log/industries-flow.jsonl` (eventos da ordem `IF-20261223-001`), `briefs/2026-12-23-escopo-por-ordem-fiscal.md`, este relato, `DOCS/03-ERROS-E-APRENDIZADOS.md` (E-069).

## Delegação (certificação)

- Delegado ao OpenCode: a implementação do escopo por ordem em `fiscal.py` e os 4 testes em `test_fiscal.py` (via `oc-brief.ps1`, modelo `opencode-go/subq-savant-1.4-free`, exit 0).
- Não delegado (feito pelo Hermes): registro/despacho/brief no despachante, o brief, a rodada da suíte completa (o executor não tinha shell funcional), o commit do código (o executor não conseguiu commitar no próprio ambiente), a complementação do E-069, este relato e o fechamento. Motivo: o executor não tinha shell; o Hermes mede na fonte e commita o diff por caminho explícito sem tocar no conteúdo.
