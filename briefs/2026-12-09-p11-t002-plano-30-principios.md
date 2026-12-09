# Plano — T-P11-002 · Separar o que não foi usado + 20 princípios novos + ataque

**Data:** 2026-12-09 · **Gestor:** GESTOR-P11 · **Executor:** OpenCode
**Pedido do Marlon (09/12, textual):** "separe aqueles que não foram usados ainda e busque
mais 20 princípios que resolveram Erdos. E faça a mesma coisa. Depois vão começar a
implementar aqueles que não foram usados e tentar usá-los para ver se resolve."

## Fase A — separar o que não foi usado

Entregável: `Erdos-Resolvidos/NAO-USADOS.md`, com três listas:

1. **Não usados no 711** — hoje: princípio 5 (estrutura × aleatoriedade) e 6 (absorção).
2. **Usados pela metade** — princípio 3 (subestrutura em escala, só no bloco superior) e
   9 (importação de área distante: só a vizinha, Kakeya).
3. **Barrados** — princípio 1 na forma de bijeção (P40 tautológico) e 2 já no osso (P25).

Cada item: o que o princípio exige, por que o 711 não tem o análogo, e o que teria de
existir para o análogo funcionar. Sem promessa.

## Fase B — 20 princípios novos

Mesma metodologia da T-P11-001, sem atalho:

- **20 casos** de problemas de Erdős **resolvidos** (status conferido em fonte primária;
  "progresso parcial" não entra), com ficha de 8 campos em `FICHAS/f13…f32`.
- **Mix deliberado:** 8 casos de teoria dos números multiplicativa/divisores (o material do
  711 é divisibilidade em intervalos), 5 de combinatória aditiva/zero-soma, 4 de
  combinatória extremal, 3 de geometria discreta ou de casos recentes com IA/computador.
- **Fontes:** cada afirmação histórica com URL + trecho literal, verificado por HTTP 200
  antes de entrar no brief. O `fontes.json` cresce; o verificador tem de continuar 100%.
- `PRINCIPIOS.md` passa a ter 30 princípios (1–10 atuais + 11–30 novos), agrupados por
  família, com a coluna "estado no 711" preenchida — e a lista de não usados destacada.
- `MATRIZ.md` cresce para 32 linhas; `README.md` e `FONTES.md` atualizados.

## Fase C — atacar com os não usados

Definição de "implementar" (para não virar promessa vazia): para cada princípio não usado,
um ciclo no repo do projeto, na convenção que ele já tem (P57 em diante):

1. `proofs/pNN_<principio>.md` — a transposição: qual é o análogo do objeto no 711, qual
   seria o passo análogo ao do caso original, e **o que teria de ser verdade** para fechar.
2. `scripts/pNN_<principio>.py` — sonda computacional que testa uma **predição
   falsificável** nos violadores/dados existentes (50 registros, como as fases anteriores).
3. Rodar, medir, registrar em `PROGRESS.md` + `LEARNINGS.md` (M-nn) — inclusive negativo.
4. Relatório: o que mudou na fronteira, o que não mudou, e por quê.

**Critério de sucesso honesto:** a fase C não promete resolver o 711. Sucesso = cada
princípio não usado vira (a) uma transposição escrita, (b) uma predição testada, (c) um
resultado medido — positivo ou negativo — registrado. Se algum princípio fechar uma aresta
nova da janela, isso é lucro, e o repo já tem o formato para registrá-lo.

## Ordem de execução

A + B juntas (o `NAO-USADOS.md` depende dos 30 princípios para a lista final), depois C.
Cada fase é um brief próprio, com plano do OpenCode aprovado antes do build.

## Custo e limites

B é a fase caríssima (20 casos, ~60 citações). Uso 5 subagentes em paralelo para a
pesquisa e só imprimo falhas na verificação. C é barata por princípio, mas pode render
scripts que demoram — cada sonda tem orçamento de tempo declarado no brief.

## Riscos

- **Caso que não está resolvido** — foi o erro do girassol. Mitigação: status em fonte
  primária + frase explícita "isto prova X" no abstract; sem isso, o caso é descartado.
- **Princípio redundante** — 20 novos podem colapsar em 12 distintos. Aceito: documento o
  colapso em vez de inflar a lista.
- **Transposição forçada** — em C, o risco é inventar analogia onde não há. Cada
  `proofs/pNN` tem de declarar o que **não** transpõe.
