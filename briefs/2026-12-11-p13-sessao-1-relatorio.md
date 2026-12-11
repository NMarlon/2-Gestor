# Relatório · P-13 · T-P13-002 · 2026-12-11

Projeto / Frente: P-13 · 4-Estudos — regras do DEV, listas, lições e Debate 1
Status: ENTREGUE (1 gate de aceite foi especificado errado pelo gestor; conteúdo correto)
Resumo executivo: as regras do DEV (Funis de Verificação, deduplicação, listas de tarefas)
foram aplicadas em `AGENTS.md` e no fluxo; `docs/01-TAREFAS.md` separa debates em andamento e
futuros; `docs/02-APRENDIZADOS.md` nasceu com 6 lições; e o Debate 1 abriu com a tese da
consciência relacional restituída, cinco fatos matemáticos exatos, três correções de precisão,
a separação F1/F2/F3 da tese funcional, o funil de prior art (James, Peirce, Ashby, Forman,
IIT/GWT/HOT, enativismo) e seis contestações (termostato, consciência sem objeto, problema
difícil, mudança sem consciência, "precisa" versus "pode", IIT contestada).
Limitações / Entraves / Pontos de atenção: um gate do aceite (`Funis de Verificação` ≥ 2 no
Debate 1) era impossível: o bloco literal tem a expressão uma vez. O executor não adaptou o
texto e reportou PARCIAL — comportamento correto. O limiar era erro meu. Ficaram duas
pendências para a próxima rodada: atualizar a "Notas do executor" (Damasio, Clark e Friston
foram confirmados por mim depois do brief) e acrescentar a lição #7 (contagem de linha do
`git grep -c`). Nada foi enviado ao GitHub.
Próximo passo: o DEV responder as quatro perguntas da seção 7 do registro; sem isso a rodada 2
não começa.
Onde está registrado: `docs/2026-12-11-consciencia-relacional.md` (Debate 1),
`docs/01-TAREFAS.md`, `docs/02-APRENDIZADOS.md`, `AGENTS.md`;
workspace: `DOCS/P-13-Estudos/GESTOR.md` § "T-P13-002 entregue", `DOCS/04-TAREFAS.md`
(T-P13-002), `DOCS/02-PROJETOS.md` § P-13.

## Evidência (medida pelo gestor, no repo do projeto)

```
git log -1 --format="%h %an <%ae> | %s"
55efb29 OPENCODE-P13 <p13@2gestor.local> | P-13: debate 1 (consciencia), tarefas, aprendizados e regras do DEV

git ls-files  -> 10 arquivos, sem Planejamento/Principal.md
git status --short -> vazio
git rev-list --count origin/main..HEAD -> 2 (sem push)

git grep -c "Regras do Marlon" -- AGENTS.md -> 1
git grep -c "Em andamento" -- docs/01-TAREFAS.md -> 1
git grep -c "Futuras" -- docs/01-TAREFAS.md -> 1
git grep -c "Funis de Verificação" -- docs/2026-12-11-consciencia-relacional.md -> 1 (gate pedia ≥2: erro do gestor)
git grep -ci "termostato" -- docs/2026-12-11-consciencia-relacional.md -> 4
git grep -c "Perguntas para o Marlon" -- docs/2026-12-11-consciencia-relacional.md -> 1
git grep -c "consciencia-relacional" -- docs/00-INDICE.md -> 1
```

Conteúdo dos arquivos lido e conferido contra os blocos literais do brief; os dois arquivos do
DEV entraram com os mesmos tamanhos de antes (1253 B e 463 B). Log do executor:
`logs/oc-p13-20261211-1456.log` (`status: PARCIAL`, com a contradição do gate explicada).

## Não testado

- Push e renderização no GitHub (fora do escopo).
- As fontes externas não foram reverificadas pelo executor; a lista de prior art foi verificada
  por mim na web em 11/12 (James 1890, Peirce, Ashby, Forman, Doerig et al. 2019) e os três
  nomes que faltavam (Damasio, Clark, Friston) foram confirmados por mim após o brief.
