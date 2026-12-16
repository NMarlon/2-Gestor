# Relatório · P-13 · T-P13-009 / T-P13-010 · 2026-12-16

Projeto / Frente: P-13 · 4-Estudos — manual de regras (T-P13-009) + plano de organização (T-P13-010)
Status: manual ENTREGUE E MEDIDO; plano APRESENTADO AO DEV, aguardando autorização
Resumo executivo: `docs/00-REGRAS.md` consolidou todas as regras do Marlon (fontes:
`Planejamento/Principal - IA Rules.md`, `Planejamento/Funis de Verificação.md` e os pedidos
datados das rodadas 1–7), com a regra nova de lista de tarefas antes de executar e um
checklist de rodada; `AGENTS.md` aponta para o manual como fonte; índice, tarefas e
aprendizados atualizados; nota de notação nas rodadas 7 e no mapa v2 (o ABCD é da rodada 1;
"E" tem dois sentidos). O OpenCode em modo planejamento (`-Agent plan`, somente leitura)
produziu o plano de organização do acervo: Opção C (híbrido) — uma nota canônica por
conceito (verbetes), capítulos como trilha de leitura, histórico datado intacto em
`historico/`, `MAPA.md` como portal, `mapa.json` gerado na fase 2; 35–40 arquivos novos na
primeira edição; migração em 2 commits. Nada foi movido: aguarda autorização do DEV.
Limitações / Entraves / Pontos de atenção: o plano é proposta do OpenCode revisada pelo
gestor; o esforço é a compilação inicial (800–1.800 linhas de síntese); riscos mapeados
(duplicação livro×histórico, divergência de status, links) com mitigação.
Próximo passo: o DEV autorizar (ou ajustar) a execução do plano.
Onde está registrado: `docs/00-REGRAS.md`; `AGENTS.md`; `docs/00-INDICE.md`;
`docs/01-TAREFAS.md` (linha 14; futura 28); `docs/02-APRENDIZADOS.md` (lição 13);
`docs/2026-12-16-consciencia-rodada-7.md` e `docs/2026-12-16-mapa-matematico-consciencia-v2.md`
(nota de notação); caderno `docs/GESTOR/GESTOR.md`; workspace: `DOCS/04-TAREFAS.md`
(T-P13-009, T-P13-010), `DOCS/02-PROJETOS.md`; logs `logs/oc-p13-20261216-1038-regras.log`
e `logs/oc-p13-20261216-plan-organizacao.log`.

## Evidência (medida pelo gestor)

```
f74bdcf OPENCODE-P13 | P-13: manual de regras (00-REGRAS.md), apontadores e nota de notacao
git ls-files -> 21; git status --short -> vazio; origin/main..HEAD -> 21 (sem push)
gates: 00-REGRAS "Checklist de toda rodada"=1; 00-REGRAS.md em AGENTS=3, índice=1, tarefas=3;
       lição 13 em 02-APRENDIZADOS=1; "Manual de regras consolidado" nas tarefas=1;
       ^| 28 | nas tarefas=1; "Nota de notação" na rodada 7=1 e no mapa v2=1
log regras: status OK; log do plano: plano completo em markdown (9 seções), repo intacto
```

## Não testado

- O plano de organização não foi executado; o esforço estimado (35–40 arquivos, 800–1.800
  linhas) é estimativa do executor.
