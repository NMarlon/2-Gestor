# Relatório · P-13 · 2026-12-16 — organização do acervo (T-P13-011)

**Projeto / Frente:** P-13 · 4-Estudos — organização do acervo `docs/` (Opção C: livro de verbetes + capítulos + MAPA)
**Status:** CONCLUÍDO
**Resumo executivo:** executada a Opção C autorizada pelo DEV ("Autorizado!"), em 3 commits do `OPENCODE-P13`. Etapa 1 (`20cad0e`): os 10 registros datados foram para `docs/historico/` (renomeação 100%, conteúdo intacto) e `00-INDICE`/`01-TAREFAS` passaram a apontar para os novos caminhos. Etapa 2 (`68e51bc`): nasceu `docs/livro/` — `00-como-ler.md`, `_modelo-verbete.md`, capítulos 1–3 com 12 verbetes (`estado-e-sistema`, `relacao`, `acao-e-tempo`, `fim-e-futuro`, `representacao`, `agente-e-unidade`, `valoracao`, `forca`, `escolha`, `aprendizado-e-memoria`, `instinto-e-microconsciencia`, `habito-e-automatismo`). Etapa 3 (`714da39`): capítulos 4–6 e 99 com 15 verbetes (incluindo `consciencia`, `graus-de-estrutura`, `graus-de-representacao`, `graus-de-proposito`, `vicio`, `bem-e-mal`, `notacao-e-grafo`), `docs/MAPA.md` (200 linhas: busca rápida com 117 linhas de termos, perguntas, trilha, grafo de pré-requisitos, lacunas) e edições em `00-INDICE`, `00-REGRAS`, `AGENTS.md`, `README.md`, `01-TAREFAS`, `02-APRENDIZADOS` (lição 14). Ao fim: 57 arquivos versionados (21 → 57), 35 em `docs/livro`, 27 verbetes com `id`; sem push.
**Limitações / Entraves / Pontos de atenção:** os três logs registraram `status: PARCIAL` por erros meus de contagem no aceite (rev-list esperado 1 a menos em cada etapa; `^id:` 28 vs 27 porque o `_modelo-verbete.md` também casa; no 00-REGRAS o caminho ficou `historico/` sem `docs/`, como eu mandei no bloco); o conteúdo passou em todos os gates e eu medi por conta própria. O executor corrigiu duas atribuições de rodada erradas do meu brief (ação interna × externa é rodada 2, não 5; "câmera gravando" é rodada 6, não 7) usando a rodada real. A leitura de `2-Gestor` como gestor foi feita (AGENTS.md, Dos GERENTES.md, PARA-GESTORES.md, 07-GESTORES.md); retorno passa a seguir os 6 campos e este arquivo. O `02-PROJETOS.md` e o `04-TAREFAS.md` do workspace estavam modificados por terceiros quando li (edição do Gerente/Marlon) — não toquei no que não era meu.
**Próximo passo:** o DEV ler o `docs/MAPA.md` e um verbete; a rodada 8 do debate continua pendente das respostas do DEV (perguntas na rodada 7). Nada ao GitHub (sem push).
**Onde está registrado:** `docs/00-INDICE.md`; `docs/MAPA.md`; `docs/livro/00-como-ler.md`; `docs/00-REGRAS.md` §6; caderno `docs/GESTOR/GESTOR.md` § "16/12 — manual de regras (T-P13-009) e plano de organização (T-P13-010)"; workspace: `DOCS/04-TAREFAS.md` (T-P13-011), `DOCS/02-PROJETOS.md` § P-13; logs `logs/oc-p13-20261216-1112-etapa{1,2,3}.log`.

## Evidência (medida pelo gestor)

```
git log --oneline -3
714da39 OPENCODE-P13 P-13: organizacao etapa 3 — livro cap. 4-6 e anexo, MAPA e indices
68e51bc OPENCODE-P13 P-13: organizacao etapa 2 — livro: guia, modelo e capitulos 1-3
20cad0e OPENCODE-P13 P-13: organizacao etapa 1 — historico datado em docs/historico

git ls-files | wc -l -> 57   |  git ls-files docs/livro | wc -l -> 35
git rev-list --count origin/main..HEAD -> 26 (sem push)
git status --short -> vazio
ls docs/historico | wc -l -> 10 ; ls docs/2026-*.md -> 0
git show --name-status -M HEAD~2 -> 10 x R100 (rename puro)
gates: 04-consciencia/=8, 05=4, 06=5, 99=1; mapa busca/trilha/grafo/lacunas = 1 cada;
       consciencia=1, vicio=1, notacao-e-grafo=1; 00-INDICE "Mapa conceitual"=1;
       01-TAREFAS "organização do acervo executada"=1; 02-APRENDIZADOS ^| 14 |=1
```

## Não testado

- Renderização visual dos links no Obsidian/GitHub; validação semântica automática dos links;
  revisão de conteúdo pelo DEV (os verbetes foram extraídos dos registros pelo executor).
