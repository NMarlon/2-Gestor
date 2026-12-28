# IF-20261228-003 — adendo do veredito (sem_achado) e restart do daemon com a ponte

- **order_id:** IF-20261228-003 · **Projeto:** IF · repos: `2.1` (6de6003), `2-Gestor` (91cf95f), `2.3` (ledger).
- **Veredito:** seq 797 · `sem_achado` · `pausa=false` · hash `b4e11dec46fb6f11c71f96587390274758a0407753f319d7bba4a49e2703f837` · `nao_verificado`: F11 (2.3 sem remoto) · relatório `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-28T035921Z-IF-20261228-003.md`.
- **pre-averiguar:** `ordem=true brief=true brief_antes_do_primeiro_commit=true sessao_opencode=1 commits_com_trailer=4 relato=true prova_de_uso=3`; `perguntas=0 achados=0` exit 0. `fila_livre` seq 798 (`proxima: null`).

## Restart do daemon (pós-fechamento) — ponte carregada

Lane livre → `Stop-Process` pid 30100 → watchdog subiu **pid 28628** às 04:02:02Z (`loop iniciado pid=28628 porta=8781 ativo=True`; `retomada: ... lane livre`). Heartbeat `ts 04:02:36Z pid 28628`; 25 s depois do start: `ponte erro` no log = **0** (o bloco da ponte roda a cada ~10 s e, sem item promovível, retorna null em silêncio). `MainWindowHandle` do pid novo = 0.

## Como fica a operação (contrato)

1. Aprovação do NMarlon: MegaMan (ou gestor) acrescenta o item em `2.1 - Industries Flow/fila-pendente.json` com `gate` vazio, `projeto`, `aprovacao` = palavras literais do NMarlon, `descricao` = escopo resumido (`posicao`/`id` próprios). Não precisa avisar o vigia nem chamar `registrar-ordem`.
2. Em ≤10 s o daemon do motor chama `ponte_fila.promover()` → `despachante.py registrar-ordem` com `--decisao` = `aprovacao` literal, `--descricao "[fila:<id>] ..."`, `--ator megaman`; o marcador `[fila:<id>]` impede duplicata em re-tentativas/execuções repetidas.
3. Com a ordem no ledger, o motor despacha quando a lane estiver livre (mecanismo já provado: 003 despachada 5 s após registro às 03:46:46Z, 002 idem).
4. `vigia_despacho.py` (5 min) com `motor/estado/ativado.flag` presente apenas registra contadores/ociosidade e loga `skip: promocao-motor-ativo` — não promove mais.

Pendente único desta ordem: a prova viva positiva com um item NOVO aprovado (não há item aprovado disponível agora: 016/34/35/29 com gate; o único promovível `20.9247` já estava registrado) — acontece na próxima aprovação do NMarlon.

Ordem: IF-20261228-003
