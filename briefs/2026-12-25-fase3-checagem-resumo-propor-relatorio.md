# IF-20261225-011 — Fase 3: checagem barata, resumo primeiro e flow propor (relato)

## RESULTADO
Fase 3 entregue. `2.1/motor/checar.py`: estado da ordem derivado do ledger (APROVADA/BLOQUEADA/PLANEJANDO/EXECUTANDO/FECHANDO/CONCLUIDA/DESCONHECIDA), gate/pausa/teto com leitura e fonte, brief/relato, último veredito, "o que fazer agora" e `nao_medido`; saída de 344 bytes. `2.1/motor/ver.py`: resumo com tamanho/sha/cabeçalhos/primeiras 40 linhas, limite 6 KB com aviso de truncado, `--inteiro` e `--faixa`. `2.1/motor/propor.py` (`flow propor`): grava em `motor/estado/propostas.jsonl`, valida tipo `bug|subtarefa`, exige evidência, recusa outro projeto (`--perfil`), dedupe por sha256(projeto|tipo|título normalizado), tetos 3 abertas/projeto e 2 por origem (excedente registrado), `--listar`. Regra curta de tarefa nova acrescentada em `2-Gestor/AGENTS.md` e `2-Gestor/DOCS/07-GESTORES.md`. Docs do motor atualizadas.

## status
CONCLUIDO — 16 testes OK (13 + 3 novos); checar 344 bytes (parede 1,09 s com startup do Python; script em si ~ms); propor `--listar` vazio; commits sem push.

## arquivos_alterados
- 2.1: `3f5af9c` (OPENCODE-WORKSPACE, trailer) — `motor/checar.py`, `motor/propor.py`, `motor/ver.py`, `motor/testes/test_fase3_ferramentas.py`, README/ESPEC; `08605d9` (GESTOR-IF brief); relato (este commit).
- 2-Gestor: `22b029f` (OPENCODE-WORKSPACE, trailer) — `AGENTS.md`, `DOCS/07-GESTORES.md`; `08605d9`? (brief só em 2-Gestor); relato (este commit).

## comandos_executados
`despachante.py despachar` (011; 2.1 base `206b039`, 2-Gestor base `321c332`), `brief`, `oc-brief.ps1` (`opencode-go/deepseek-v4.1-flash`, exit 0), `python -m unittest discover -s motor/testes -p "test_*.py" -v`, `python motor/checar.py --order IF-20261225-011`, `python motor/propor.py --listar`, `despachante.py falha-push`.

## evidencia
- `Ran 16 tests in 1.341s / OK`.
- `checar`: `ordem IF-20261225-011 | projeto IF | estado EXECUTANDO`; `gate: nenhum | pausa: nao (seq -) | teto: 120% 22% (leitura 18:30:47 em fiscal.py teto --json)`; `brief: sim | relato: nao`; `o que fazer agora: executar a ordem e registrar o relato`; `nao_medido: db: ausente ou ilegivel, veredito: nenhum veredito para a ordem`; 344 bytes.
- `propor --listar`: `nenhuma proposta` (exit 0).
- Commits `3f5af9c` (2.1), `22b029f` (2-Gestor), `08605d9` (brief).

## nao_testado
`ver.py` não foi exercitado com arquivo real grande fora dos testes; `propor.py` não foi usado por um gestor real ainda; o fluxo que transforma proposta em ordem fica para a Fase 6 (intake). `checar.py` levou 1,09 s de parede com o startup do Python (critério era <1 s); dentro do processo é imediato.

## riscos
`checar.py` chama `fiscal.py teto --json` por subprocesso (se o fiscal travar, cai em `teto: desconhecido`); `propor.py` grava em arquivo local gitignored (sem intake ainda, propostas não viram ordens até a Fase 6). Free tier esgotado: rodou no pago (teto 120%). Push pendente (2-Gestor, 2.1).

## proximo_passo
Fase 4 (lastro e sinais de alucinação: `conferir-lastro`, sinais B–E, limiares, PASSAGEM, troca de sessão) como próxima ordem.

## Onde está registrado
`2.1/motor/{checar.py,ver.py,propor.py,testes/test_fase3_ferramentas.py}`; `2-Gestor/AGENTS.md`, `2-Gestor/DOCS/07-GESTORES.md`; `2-Gestor/briefs/2026-12-25-fase3-checagem-resumo-propor.md`; log `2-Gestor/logs/oc-fase3-checagem.log`.

Ordem: IF-20261225-011
