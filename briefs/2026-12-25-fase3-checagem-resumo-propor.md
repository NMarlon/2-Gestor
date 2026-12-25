# IF-20261225-011 — Fase 3: checagem barata, resumo primeiro, regras do gestor e `flow propor` (brief)

- **order_id:** IF-20261225-011 · **Projeto:** IF
- **Origem:** DEV via MegaMan 17:40 (Fases 1–6); Fase 2B aceita (veredito 528 sem_achado).
- **Repos do despacho:** 2.1 (`base 206b039…`) e 2-Gestor (`base 321c332…`, se o HEAD atual for outro, o despacho registrou).
- **Executor:** OpenCode, `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261225-011`; sem push.
- **PALAVRAS DO NMARLON (literal):** "Eu mesmo rodo, mas já pode seguir com todas as outras fases né? O que mais falta?" (17:40); "3. ... Essa é uma regra descendente do princípio deles serem autossuficientes ... (Mas ainda dúvidas e ambiguidades, ainda deve me perguntar, para fazer o melhor projeto que possível)" (16:44).

## Contexto verificado (NÃO re-investigue)

- Existem em `2.1/motor/`: `estado.py`, `claim.py`, `ledger.py`, `envelope.py`, `ponte.py`, `despachante.py` (`--uma-vez`, `--loop`, `--simular`), `projetos.json` (`IF → perfil default`), testes 13 OK (4+6+3).
- Ledger: eventos `ordem` (fila, gate, projeto, origem, decisao_em, descricao), `despacho`, `brief` (caminho, sha256), `relato` (caminho, sha256), `fechamento`, `veredito` (gravidade, pausa).
- `2.3 - Fiscal/scripts/fiscal.py teto --json` responde em ~0,2 s com `status`, `teto_pct`, `percentual_atual`, `projecao_fim`, `gatilho`.
- `2-Gestor/AGENTS.md` existe; `2-Gestor/DOCS/07-GESTORES.md` existe (regras dos gestores).

## Escopo único

### A. `2.1/motor/checar.py` (novo) — CLI `python motor/checar.py --order <id> [--log PATH] [--db PATH]`

1. Lê o ledger (e o DB se existir) e imprime em texto ≤ **2048 bytes**, em < 1 s, sempre com estas linhas: `ordem <id> | projeto <P> | estado <ESTADO>` (estado derivado do ledger: sem despacho → `APROVADA` ou `BLOQUEADA` se gate; despacho sem brief → `PLANEJANDO`; brief sem relato → `EXECUTANDO`; relato sem fechamento → `FECHANDO`; fechamento → `CONCLUIDA`; ordem desconhecida → `DESCONHECIDA`); `gate: ... | pausa: sim/nao (seq) | teto: <pct>% <percentual>% (leitura <hora> em <fonte>)` via `fiscal.py teto --json` (se falhar: `teto: desconhecido`); `brief: sim/nao | relato: sim/nao`; `ultimo veredito: seq <n> <gravidade>`; `o que fazer agora: <frase derivada do estado>`; `nao_medido: <lista ou "nada">`. Nunca inventa: campo sem dado vira `desconhecido`/`nao_medido`.
2. Exit 0 (mesmo para ordem desconhecida). Sem rede, sem IA.
3. Teste: `test_checar_formato_e_estado` (ordem com gate → `BLOQUEADA`, ≤2048 bytes; ordem com despacho+brief → `EXECUTANDO`; desconhecida → `DESCONHECIDA`).

### B. `2.1/motor/ver.py` (novo) — CLI `python motor/ver.py <arquivo> [--inteiro] [--faixa A-B]`

1. Sem flags: imprime `arquivo`, `tamanho`, `sha256`, até 20 cabeçalhos markdown (`^#{1,6} `) e as primeiras 40 linhas; se cortar, imprime linha explícita `[truncado: X de Y linhas; use --inteiro ou --faixa A-B]`; saída total ≤ 6 KB. `--inteiro` imprime tudo; `--faixa A-B` imprime o intervalo (1-indexado, inclusivo). Arquivo inexistente → exit 2.
2. Teste: `test_ver_limita_e_avisa` (arquivo grande temporário: saída ≤ 6 KB + contém `truncado`; `--inteiro` traz mais).

### C. `2.1/motor/propor.py` (novo) — `flow propor` para o gestor

CLI: `python motor/propor.py --projeto P --tipo bug|subtarefa --titulo ... --descricao ... --evidencia ... --origem <order_id> --autor <perfil> [--perfil <perfil>] [--estado-dir DIR]`, e `--listar [--projeto P]`.
1. Grava em `<estado-dir>/propostas.jsonl` (default `motor/estado`), append-only; campos: `id` (`PROP-AAAAMMDD-NNN`), `projeto`, `tipo`, `titulo`, `descricao`, `evidencia`, `origem`, `autor`, `ts`, `estado` (`aberta` ou `excedente`), `posicao_sugerida` (`proximo` para bug, `fim` para subtarefa).
2. Regras: `tipo` fora de `{bug, subtarefa}` → exit 2, nada gravado (`recusado: tipo`). `--perfil` informado e diferente do perfil do projeto em `projetos.json` → exit 2 `recusado: outro projeto`. Dedupe por `sha256(projeto|tipo|titulo_normalizado)` entre TODAS as propostas do arquivo: existente → imprime o id existente e não grava nova linha (exit 0). Tetos: 3 propostas `aberta` por projeto ou 2 da mesma `origem` → grava com `estado: excedente` e imprime `excedente: <motivo>` (exit 0). Evidência obrigatória (vazia → exit 2).
3. Teste: `test_propor_dedupe_caps_e_recusa` (em estado dir temporário): 1ª bug aberta; repetida devolve mesmo id e arquivo com 1 linha; 4ª aberta vira `excedente`; `--tipo ideia` exit 2; `--perfil` errado exit 2; 3ª da mesma origem vira `excedente`.

### D. Regra curta nas regras dos gestores (`2-Gestor`)

- `2-Gestor/AGENTS.md`: acrescentar seção curta (append, sem reestruturar) com o texto: "**Tarefa nova no seu projeto:** bug ou sub-tarefa → rode `python \"C:/MarlonScripts/2.1 - Industries Flow/motor/propor.py\" --projeto <P> --tipo bug|subtarefa --titulo \"...\" --descricao \"...\" --evidencia \"arquivo:linha|teste|ordem\" --origem <order_id> --autor <perfil> --perfil <perfil>`; NÃO crie ordem nova nem mexa na fila. Ideia nova, escopo maior, gasto ou mudança de regra → escreva em IDEIAS.md e pergunte ao NMarlon (não use o propor). Outro projeto: não. Repetida: o comando devolve a existente. Limites: 2 por ordem e 3 abertas por projeto; excedente fica registrada e aparece no relatório (IF-20261225-011)."
- `2-Gestor/DOCS/07-GESTORES.md`: acrescentar seção "## Tarefa nova do gestor (Fase 3, IF-20261225-011)" com o mesmo conteúdo em 4–5 linhas e ponteiro para `motor/propor.py`.
- `2.1/motor/README.md`/`ESPEC.md`: 2–4 linhas sobre `checar.py`, `ver.py`, `propor.py`.

### E. Rodar e colar

`python -m unittest discover -s motor/testes -p "test_*.py" -v` (de 2.1; esperado 16 testes OK); `python motor/checar.py --order IF-20261225-011 | wc -c` (≤2048; colar conteúdo); `python motor/propor.py --listar`; `git show --stat`.

## Proibido

Alterar `estado.py`/`claim.py`/`envelope.py`/`ponte.py`/`despachante.py` além de nada (não precisam mudar); tocar em `2.3`; rodar API/loop; push; `git add -A`; segredos; mudar os testes existentes.

## Critério de aceite

1. `Ran 16 tests ... OK` (13 + 3 novos).
2. `checar.py` ≤2048 bytes, <1 s, campos acima; com ordem com gate mostra `BLOQUEADA`.
3. `ver.py` respeita limites e avisa truncamento.
4. `propor.py` dedupe/tetos/recusas conforme; `--listar` funciona.
5. `AGENTS.md` e `07-GESTORES.md` com a regra curta; commits `OPENCODE-WORKSPACE` com trailer em 2.1 e 2-Gestor; sem push.

## Contrato de retorno
`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, delegação, bloqueios.

Ordem: IF-20261225-011
