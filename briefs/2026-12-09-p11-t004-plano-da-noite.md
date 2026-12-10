# Plano da noite — T-P11-004 · Ciclos com auto-revisão (09→10/12/2026)

**Autorizado por Marlon (09/12, 22h):** instalar o Lean, seguir para o próximo passo e
"planejar mais alguns passos… trabalhando quase a noite inteira, mas de maneira útil,
auto-revisando a tarefa, replanejando, executando, revendo os erros de tempos em tempos".

**Regra de ouro da noite:** nenhum ciclo é declarado pronto sem saída real de comando
rodada por mim. Se um ciclo falhar, ele é registrado como falha e o próximo parte do que
sobrou — não se "conserta" o resultado.

## Estado de partida (medido, 21h53)

- Banco: 30 casos, 73 fontes verificadas, 30 princípios, `NAO-USADOS.md` em 4 tiers.
- Ataque: P57 confirmado (29/29), P59 confirmado (pares dominam 50/50), P60 refutado
  (concentra 4/50), P58 parcial (Lean ausente).
- Pendências: convenção de `G` (ancorado × global), Lean não instalado.

## Ciclo 1 — Lean de pé (P58 completo)

1. `elan` instalado em `C:\Users\Marlon\.elan`; toolchain `leanprover/lean4:v4.35.0-rc4`.
2. `lake exe cache get` para baixar Mathlib pré-compilado (evita horas de build).
3. `lake build` em `lean/` (inclui `P711.lean` e `P711b.lean`).
4. Saída esperada: `exit 0` e contagem de `sorry` do `P711b`.
5. Se o build falhar por erro de sintaxe/tipo no `P711b`, **corrigir** e repetir — é o único
   ciclo em que correção de código é o objetivo.

## Ciclo 2 — P57b: fixar a convenção de `G`

1. `G_global(S) = max_m (maior H com violação em (m, m+H])` — é o objeto do `core711`.
2. Re-rodar as três vias com o objeto global onde `lcm ≤ 4·10⁶` (fora disso, `NAO-EXATO`).
3. Reconciliar os 3 registros que diferem (`legado n=50`, `kominers q=2` ×2) e provar que
   nenhuma afirmação publicada depende da convenção ancorada.
4. Registrar `M-nn` no `LEARNINGS.md` do projeto (convenção ≠ erro de conta).

## Ciclo 3 — P61: onde exatamente está o termo de pares

P59 mostrou que pares dominam o déficit. Antes de substituir o estágio, é preciso saber **de
que** os pares são feitos.

1. Para cada um dos 50 violadores, decompor `P = Σ_{d≠e}|A_d∩A_e|` em:
   - `P_estruturado`: pares com `gcd(d,e) > 1` (compartilham primo — a colisão é explicável);
   - `P_espalhado`: pares com `gcd(d,e) = 1` (colisão por coincidência de janela).
2. **Predição falsificável:** `P_estruturado / P ≥ 0,70` em ≥ 45 dos 50 violadores.
3. Se confirmar: a substituição FGKT deve subtrair o estruturado exatamente e tratar o
   espalhado aleatoriamente (é o análogo direto de "cobrir os sobreviventes por PA").
   Se refutar: a substituição terá de ser outra, e o ciclo 4 muda de alvo.

## Ciclo 4 — P62: a substituição (tentativa de fronteira)

Só roda se P61 confirmar a estrutura.

1. Separar `S = S_estruturado ⊔ S_espalhado` pela decomposição do P61.
2. Cota para a parte estruturada: exata, por fibra de co-divisor (reuso das identidades P35).
3. Cota para a parte espalhada: argumento de segunda camada — amostragem de `d` e cobertura
   dos `t` sobreviventes por um conjunto de moduli sorteado, no espírito de FGKT.
4. **Predição:** a soma das duas cotas fecha `|∪A_d| ≥ |S|` em ≥ 10 dos 50 violadores.
   Qualquer número abaixo disso é resultado, não fracasso — mede o alcance do método.

## Ciclo 5 — Revisão da noite

1. Releio `LEARNINGS.md`, `03-ERROS-E-APRENDIZADOS.md` e o `HANDOFF.md` §2.
2. Confiro se alguma predição nova usou limiar derrubado por fase posterior (lição E-048).
3. Rodo os gates do repo (`verify_claims.py --so docs`) e o `verificar_fontes.py`.
4. Atualizo `HANDOFF.md` §1/§2 com as rotas novas e o caderno do gestor.
5. Relatório final curto para o Marlon, com o que **não** foi testado.

## Limites da noite

- Nada de `push`.
- Nada de mudança visível ao cliente (não há cliente aqui; é pesquisa).
- Se o Lean virar um poço sem fundo (build > 90 min ou erro de ambiente), o ciclo 1 é
  marcado `bloqueado` e a noite segue nos ciclos 2–4.
- Custo: um brief por ciclo; sem re-investigação de literatura nesta noite.
