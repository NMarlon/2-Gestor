# IF-20261228-008 — adendo do veredito (852 grave F5 → exceção → 857 sem_achado) e estado da fila

- **order_id:** IF-20261228-008 · **Projeto:** IF · **Repos do despacho:** 2-Gestor (0610521), 2.1 (905922f), 2.3 (e534f1b) + complementar **`1-Mini-Projetos`** (0c05ced, seq 846).
- **Veredito 852:** `grave` · `pausa=true` · achado **F5(grave, reincidência)** — "sem prova de uso na evidência": a heurística procura `$ comando`, `exit N`, `Ran N tests`, `N tests`, `PASS`, URL ou caminho existente no campo `evidencia`; o relato (seq 850) trazia os números/saídas literais (PUT mapping, preview 3, run 99 completed, git show --stat, rev-list 0 0) mas sem esses tokens. `pre-averiguar` já marcava `prova_de_uso=0` (exit 0).
- **Conserto:** `excecao` seq **854** (regra F5, escopo IF-20261228-008, motivo: falta de marcador textual, prova material existe e foi conferida na fonte — app.db 3 linhas uploaded com remote_md5, manifesto global, HKCU Run) → `retomada` seq **855** → `fiscal.py auditar --order IF-20261228-008` → **veredito 857 `sem_achado`** (`excecoes_aplicadas: 1`, `fora_de_escopo: 2`), hash `c7d57e21722e46d361…`; relatório `relatorios\2026-12-28T151445Z-IF-20261228-008.md`.
- **Efeito colateral da corrida:** o motor despachou **IF-20261228-009** (`fase-u-unificacao-industries-flow`) às 15:13:51Z (seq 850, no mesmo instante do veredito grave) e a ponte registrou **IF-20261228-010** (`espelho-automatico-script`, seq 853). Depois da retomada o status é `em_execucao=['IF-20261228-009']`, `pausa=false`, `proxima=IF-20261228-010`.

## Lição (evitar F5 de novo)

No campo `## evidencia` do relato de ordem de produto, além dos números, escrever sempre pelo menos um marcador reconhecido: uma linha `$ <comando>`, `exit 0`, `Ran N tests`, `N tests OK`, `PASS`, ou uma URL — e conferir `prova_de_uso>0` no `pre-averiguar` antes do `fechar` (se 0, reescrever a evidência antes de registrar).

Ordem: IF-20261228-008
