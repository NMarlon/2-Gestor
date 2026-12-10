# BRIEF — T-P11-007 · P62: a série de inclusão-exclusão converge?

**De:** GESTOR-P11 · **Para:** OpenCode · **Data:** 2026-12-10 00h00
**Repo:** `Problemas-Matem-ticos`, pasta `Problema 711 - Fichas nas portas divisiveis`
**Base:** commit `de4a16a`
**Escopo:** `scripts/p62_inclusao_exclusao.py` + `proofs/p62_inclusao_exclusao.md`. Só isso.

## 0. Por que esta medição, agora

Três decomposições já morreram como caminho de prova: por primos (P60, 4/50), por `gcd`
(P61, 22/50) e a estrutura "família × genérica" (P42–P48). O que sobrou como ferramenta local
é a inclusão-exclusão, e a pergunta que ninguém mediu é se ela **converge** nos 50 violadores.

- Se **converge** (termos caindo rápido): truncar em ordem 3–4 com erro controlado é uma
  estratégia de prova real, e `L` (mínimo), `M` (máximo) e `κ` já dão as cotas por termo.
- Se **não converge** (termos da mesma ordem): inclusão-exclusão está morta como rota de cota,
  e o caminho tem de ser o de FGKT — abandonar a contagem exata e cobrir os sobreviventes por
  um argumento aleatório de segunda camada.

Uma medição decide entre os dois. É o teste mais barato com maior consequência que sobrou.

## 1. Definições (usar exatamente estas)

Para cada violador, com a janela `(m, m+H]` e o conjunto `S`:

- `κ(t) = #{d ∈ S : d | t}` para `t = 1..H`.
- `T_k = Σ_{t=1..H} C(κ(t), k)` — a soma de ordem `k` da inclusão-exclusão.
  Identidade: `T_k = Σ_{|J|=k} |∩_{d∈J} A_d|`, com `|∩| = ⌊(m+H)/l⌋ − ⌊m/l⌋`,
  `l = lcm(J)`.
- `U = |∪_{d∈S} A_d|` (exato, pelo crivo).
- Série: `S_k = T_1 − T_2 + T_3 − … ± T_k`. Sabe-se `S_k → U`.

**Não** use `⌊H/l⌋` (erro E-053): a janela está ancorada em `m`.

## 2. Predição (declarar no topo do script, antes de rodar)

**Atenção:** `S_2 ≤ U` é sempre verdade (Bonferroni) — não serve como predição. O que se mede
é a **razão de decaimento** e o **erro do truncamento**.

**P62-1 (decaimento):** `ρ = T_3/T_2 ≤ 0,30` em **≥ 45 dos 50** violadores.
**P62-2 (truncamento):** o erro relativo `|U − S_3| / U ≤ 0,05` em **≥ 45 dos 50**.

Se **as duas** se confirmarem → os pares carregam quase toda a correção; a fronteira se
**reduz legitimamente** a uma cota de `T_2` (o termo de pares), que é o objeto de `L`, `M` e
`κ` na cota CK. A fase seguinte passa a atacar `T_2` direto, sem inclusão-exclusão de ordem
alta no caminho.
Se `ρ ≥ 0,30` em ≥ 20/50 → ordens altas pesam, truncar não é legítimo, e a rota viva é a de
FGKT (segunda camada aleatória), não a contagem exata.

## 2.1 Decisões do plano aprovadas (10/12 00h25)

1. **Convenção de `T_2`.** `T_2 = Σ_t C(κ(t),2)` conta pares **não-ordenados**; o `P` do P59 é
   ordenado, logo `P = 2·T_2`. O número comparável a 0,692 é **`2T2/D`**, não `T2/D`. Use
   `2T2/D` e diga a convenção em uma linha no `.md`.
2. **Custo:** medido, `Σ|A_d| ≤ 3 210` e `Σ H/d ≤ 2 729` — **50/50 computáveis** em ~0,1 s cada.
   O corte `H > 3·10⁶` **não se aplica**; rode os 50. (O corte fica no código apenas como
   salvaguarda, e se disparar, o `.md` diz.)
3. **Regra de decisão — declarada agora, antes do resultado final:** as predições do §2
   mantêm-se como estão e serão reportadas **como refutadas** se não atingirem 45/50. O plano
   já mediu `ρ ≤ 0,30` em 33/50 e erro `≤ 5%` em 33/50, então o veredito será
   `P62-1 REFUTADA (33/50) · P62-2 REFUTADA (33/50)`. **Não** se ajusta a predição.
4. **O que fazer com o empate (é o achado, não um problema):** os 17/50 que não decaem rápido
   são a informação. Acrescente ao script e ao `.md` a **estratificação por família** (extremos,
   campeões, grandes, Kominers) com `ρ` mediano, erro mediano e `2T2/D` por família. A conclusão
   passa a ser: *a redução à cota de `T_2` é legítima na família X e não na família Y* — e a
   próxima fase ataca a família em que é legítima.
5. `U = len(Γ)` e `S_3 = T1 − T2 + T3` sem crivo separado: aprovado.

## 3. Método (e o custo, que é o risco)

`κ(t)` por crivo de múltiplos: para cada `d ∈ S`, somar 1 em `t = d, 2d, 3d, … ≤ H`.
Custo `O(Σ_d H/d)`. Se `H` for grande demais (> 3·10⁶), **não invente**: pule o registo,
registre `NAO-COMPUTAVEL` com o motivo (H, Σ H/d) e siga. O veredito vale sobre os computáveis,
e o `.md` diz quantos foram.

`T_k` sai de `κ(t)` numa passada: acumular `C(κ,k)` para `k = 1..6`.

## 4. Saída

1. Tabela por violador: `id | H | q | U | T1 | T2 | T3 | S2 | U-S2 | U-S2/U | ρ=T3/T2`.
2. Resumo: `P62-1 CONFIRMADA/REFUTADA (n/50) · P62-2 CONFIRMADA/REFUTADA (n/50) · computáveis k/50`.
3. `proofs/p62_inclusao_exclusao.md`: predição **antes**, tabela, veredito, e a consequência
   metodológica declarada no §2 — qual das duas rotas fica viva, e por quê.
5. No `.md`, registrar também `T_2` em relação ao déficit: `T_2/D` por violador (é a grandeza
   que P59 mediu como ≥0,692; se ela não reproduzir, o `U` ou o `H` deste script estão errados).
4. `data/p62_inclusao_exclusao.json` + `data/p62_inclusao_exclusao_run.log`.

## 5. Proibido

- Alterar `core711.py`, `G_rapido.py`, `p57_tres_vias.py`, `p57b_convencao.py`, `p61_pares.py`.
- Qualquer coisa em `Erdos-Resolvidos/` ou em `lean/`.
- Declarar veredito sem a linha-resumo da saída.
- `git add -A`, `--amend`, `rebase`, `push`.

## 6. Aceite

1. Script roda e termina em `RESULTADO: OK` (ou `falhou` com motivo).
2. As duas predições aparecem **antes** do resultado no `.md`.
3. Commit `OPENCODE-P11 <p11@2gestor.local>`, mensagem
   `P-11: P62 - convergencia da inclusao-exclusao nos 50 violadores`. **Sem push.**

## 7. Retorno

```
RESULTADO: ok | parcial | falhou
status: <1 linha>
P62-1: <CONFIRMADA/REFUTADA + n/50>
P62-2: <CONFIRMADA/REFUTADA + n/50 + rho mediano>
computaveis: <k/50 + motivo dos pulados>
arquivos_alterados: <lista>
evidencia: <linhas reais>
nao_testado: <o que não rodou>
riscos: <o que pode estar errado>
```
