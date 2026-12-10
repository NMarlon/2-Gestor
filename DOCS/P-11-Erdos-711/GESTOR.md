# GESTOR — P-11 · Problema Erdős 711

> Caderno do gestor. Papel definido pelo Marlon por sessão (nunca pelo nome do perfil).
> Aberto em 2026-12-09. Este arquivo é o estado do projeto para a próxima sessão de
> gestor — o estado **matemático** vive no repo do projeto (`HANDOFF.md`).

## O que o Marlon pediu

Resolver o problema 711 (`max_m f(n,m) ≤ n^{1+o(1)}`, erdosproblems.com/711).
Antes disso, em 09/12, pediu um **banco de casos**: outros problemas de Erdős já
resolvidos, e **como** foram resolvidos — caminho, meios, princípios — em pasta fora
do 711, dentro de `Problemas-Matem-ticos`, com ponteiro na doc do 711.

## Onde está o quê

| Item | Caminho |
|---|---|
| Repo do projeto | `C:\MarlonScripts\Problemas-Matem-ticos` (GitHub `NMarlon/Problemas-Matem-ticos`) |
| Pasta em uso | `Problema 711 - Fichas nas portas divisiveis\` (existe uma cópia com typo, `portasotiveis` — não mexer) |
| Estado de continuação | `HANDOFF.md` — ler primeiro, sempre |
| Lições | `LEARNINGS.md` (erros M79–M120) |
| Provas | `proofs/pNN_*.md` + `scripts/pNN_*.py` (P25–P56) |
| Painel | `README.md` (mapa de arquivos e comandos) |
| Banco de casos | `Problemas-Matem-ticos\Erdos-Resolvidos\` (criado em T-P11-001) |

## Estado medido (09/12/2026)

- Problema **ABERTO**; 0 proof claims oficiais (verificado em P36/P40 pelos trackers).
- Fronteira: alvo `k=4` (`F(n) ≤ n^{5/4+o(1)}`) só pode cair na **janela** de P41 §5;
  as 3 famílias de construção conhecidas estão **excluídas** dela (P42–P48).
- Rotas **fechadas com prova**: 11 linhas no `HANDOFF.md` §2. Consultar **antes** de
  sugerir qualquer coisa; se fechada, citar a prova, não repetir.
- Fronteira da bateria: `L ≲ 4κ`; acima disso falta Ford/divisor-switching (P54 §6).
- Barreira de fundo: `711 ⟹ Kakeya aritmético` (P15/P36). Não é lacuna de cálculo;
  é uma parede de teoria. Registrar isso em qualquer promessa de prazo.

## Como se trabalha aqui

1. Plano antes de executar; plano registrado em `briefs/` do 2-Gestor e aprovado pelo DEV.
2. **OpenCode escreve** no repo do projeto; gestor não escreve código nem doc de projeto.
3. Evidência = saída real de comando. Relatório do executor é hipótese até eu medir.
4. Commit no repo do projeto ao fim de cada entrega; **sem push** sem pedido do Marlon.
5. Custo: projeto de prioridade baixa em token (só a sobra do mês). Preferir pesquisa
   paralela em subagentes e leitura por trecho.

## Fila

| Tarefa | Estado |
|---|---|
| T-P11-001 · Banco de casos `Erdos-Resolvidos` + ponteiro no 711 | 🟢 entregue 09/12 — commit `7f6362d` |
| T-P11-001b · Verificador de fontes reprodutível (stub curl MSIX) | 🟢 entregue 09/12 — commit `9462f65` |
| T-P11-002b · 18 fichas novas (f13–f30) + 41 fontes | 🟢 entregue 09/12 — commit `8cd2afd`; 73/73 citações |
| T-P11-002c · 30 princípios + `NAO-USADOS.md` | 🟢 entregue 09/12 — commit `bfd2534` |
| T-P11-003 · Ataque P57–P60 com os princípios não usados | 🟢 entregue 09/12 — commit `4d6def3` + `505ac42` |

## T-P11-011 — P66: por que a série cancela (medido por mim, 10/12 01h45)

- **P66-1 REFUTADA:** a mediana de `T4/T3` nos 31 densos é **0,167** (0,247 entre os 18 com
  `T4 > 0`) — eu esperava ≥ 0,50. **A série decai**, não cancela de forma uniforme.
- **P66-2 CONFIRMADA (19/19):** nos esparsos, `T3 = T4 = 0`. A união é de dois termos, mesmo.
- **P66-3 CONFIRMADA mas degenerada:** dispara em `k=1` (`T2/T1 ≥ 0,56`) em 31/31 — a letra
  passa, o conteúdo não mede cancelamento de ordem alta. **Terceira predição mal desenhada da
  noite** (E-056); o dado útil está nos extremos:
  - **cancelam forte (`T4/T3 ≥ 0,50`): 5 densos** — `gran-31`, `gran-34`, `gran-35`,
    `komi-44`, `komi-46`;
  - **decaem:** os outros 26.
- **Consequência:** truncar em ordem 4 serve para o grosso (19/31), **não** serve para 12 (que
  precisam de `k ≥ 5`) e o ninho `gran-31/34/35 + komi-41/44/46` continua exigindo invariante
  global.

## T-P11-008/009 — P63 e P64 (medidos por mim, 10/12 01h)

**P63 — de que o violador perde.**
- `T1/q ≥ 1,00` em **50/50** → densidade nunca é o problema; somando as densidades sempre passa
  de `q`. Predição P63-1 **confirmada**.
- `D = 1` em **50/50** → mas isso é **definição** do `H` crítico, não descoberta (E-056 de novo:
  a predição `D/q ≤ 0,10` media `1/q`, ou seja, tamanho de `q`, não finura). **Refutada.**
- `R/D ≥ 0,15` nos 31 densos, em **31/31**, com `R/D` chegando a **239** (Kominers). Predição
  P63-3 **confirmada**. Tradução: a correção de ordem ≥3 é **muito maior** que o déficit.
  A inclusão-exclusão sofre **cancelamento quase total** — é esse o obstáculo, não a densidade.

**P64 — os 50 contra a janela k=4.**
- **0/50 dentro**, nas duas leituras de constante (conservadora e literal). Predição P64-1
  **confirmada**; P64-2 **refutada** (a cláusula que reprova todos é `C2`, a de densidade, não a
  de `L`/`M`). Margem mediana: C1 1,354 · C2 0,333 · C3 0,901.
- O próprio executor classificou o teste como **quase tautológico** (a caixa é o complementar
  exato das arestas de P41). Vale como consistência, **não** como evidência independente.

**Achado do P64, verificado por mim no `data/p64_janela.json`:** **9 dos 50** violadores
satisfazem `q = 6κ` **exatamente** (todos `κ = 1`, `q = 6`, `u ≈ 1,88–2,5`). A condição R4 da
janela CK é `q ≤ 6κ` (ou `q < 6κ`, conforme a leitura); esses 9 estão **na aresta**. Ou seja: a
fronteira do problema é o **caso de igualdade** da cota conhecida — o único que uma cota estrita
não cobre. É o alvo mais bem definido que a noite produziu.

**Fronteira em uma frase (é o que fica para a próxima sessão):** os violadores têm densidade de
sobra e erram por **uma posição** no `H` crítico; nos casos densos os termos de inclusão-exclusão
são enormes e quase se cancelam (`R` até 239× o déficit). Provar exige controlar esse
cancelamento — não a densidade, não a estrutura dos primos, não o `gcd`.

## T-P11-007 — P62: inclusão-exclusão (medido por mim, 10/12 00h35)

**Predições declaradas antes:** `ρ = T3/T2 ≤ 0,30` em ≥45/50 e erro do truncamento `|U−S3|/U ≤ 5%`
em ≥45/50. **As duas REFUTADAS: 33/50.**

Mas a estratificação por família é o achado da noite:

| Família | n | decaem (ρ≤0,30) | `2T2/D` | leitura |
|---|---|---|---|---|
| extremos | 14 | **14/14** | **1,000** | união = T1 − T2 **exata** (nenhum triplo incide na janela) |
| campeões | 8 | **8/8** | **1,000** | idem |
| grandes | 14 | 6/14 | 0,788 | ordem ≥3 pesa |
| kominers | 14 | 5/14 | 0,879 | ordem ≥3 pesa |

**Consequência para a prova:** no regime esparso (22/50), a união é **exatamente** de dois
termos, logo a desigualdade `|∪A_d| ≥ |S|` reduz-se a

  `Σ_d |A_d| − Σ_{d≠e} |A_d ∩ A_e| ≥ q`  (uma desigualdade de **pares**, sem termos de ordem alta).

No regime denso (28/50) a redução não vale e a ordem ≥3 é essencial. O regime dos violadores
"lisos" (P43, q=26548) é denso — é lá que a prova tem de ser mais forte.

Sanidade: série completa = `U` em 50/50; `2T2/D` mínimo 0,692 reproduz P59 (convenção de pares
ordenados confirmada).

## T-P11-003 — resultado do ataque (medido por mim, 09/12)

Rodei os quatro scripts; os vereditos abaixo são a saída real, não o relatório do executor.

| Ciclo | Predição (declarada antes) | Veredito |
|---|---|---|
| P57 — três vias independentes | 100% de concordância na interseção, interseção ≥ 25, `F(n)` 17/17 | **CONFIRMADA**: concordância 29/29, `F(n)` 17/17 |
| P58 — formalizar o enunciado | — | **COMPILA** (10/12 00h23, verificado por mim): `lake env lean P711b.lean` → exit 0, 11min18s, **1 `sorry` de conteúdo** (`not_violates_above_card_mul_max`), 6 teoremas com axiomas limpos `[propext, Classical.choice, Quot.sound]` |
| P59 — localizar o estágio que satura | pares > 50% do déficit em ≥ 45/50 | **CONFIRMADA**: pares dominam **50/50**, `P/D` mínimo 0,692 |
| P60 — decompor por primos (EGZ) | um primo com ≥ 50% do déficit em ≥ 40/50 | **REFUTADA**: concentra **4/50**, puros 1/50 — a decomposição de EGZ **não transpõe** |

**O que isso muda na fronteira:**

1. **O estágio que satura é o termo de pares**, não o de linhas. É a informação que faltava
   para aplicar o princípio 12 (FGKT): a substituição deve mirar `P = Σ_{d≠e}|A_d∩A_e|`.
2. **A rota EGZ por primos está fechada** — negativo limpo, com 46/50 espalhados. Anotar em
   `NAO-USADOS.md`/Tier 4 para não repetir.
3. **A base de dados é confiável**: três implementações independentes concordam em 29/29 onde
   todas são exatas, e o `F(n)` exato bate em 17/17.

**Pendências abertas:**

- **`G` ancorado × global.** O brief definiu `G` ancorado em `m`; o `core711.G_de_S` calcula o
  máximo global. As três vias novas concordam entre si, mas 3 registros diferem entre as duas
  convenções (`legado n=50 94<95`; `kominers q=2 13681<14111 e 47783<47999`). Nenhuma
  afirmação publicada cai (o global é ≥ ancorado), mas a convenção precisa ser fixada num
  P57b — a redução `F(n) ≥ G(S)+2` usa o **global**.
- **Lean (resolvido).** Toolchain `4.35.0-rc4` + Mathlib instalados em `C:\Users\Marlon\.elan`
  (E-054). `lake build` não serve neste repo (globs `P711`); usar `lake env lean <arquivo>.lean`
  e **nunca** dois compilando ao mesmo tempo — cada um leva ~12–15 min e a concorrência travava
  ambos (custou 40 min de relógio por nada). O `p58_lean_check.py` tem timeout de 900 s, menor
  que o tempo real: subir para 1800 s antes de usá-lo.

## Estado do banco `Erdos-Resolvidos` (09/12, medido)

- **30 casos** (f01–f30), **73 citações** verificadas por HTTP 200 + trecho literal,
  `TOTAL 73 · OK 73 · MUDOU 0 · ERRO 0`, `EXIT=0` em três execuções.
- **30 princípios**, em `PRINCIPIOS.md`; separação em tiers no `NAO-USADOS.md`:
  6 no ataque, 8 já usados com outro nome, 4 sem análogo, 2 já falharam.
- **Correção de número:** a "mediana de 64 anos" da primeira série era viés de seleção.
  Com 29 casos datáveis há duas populações: **22 de longa resistência (≥19 anos), mediana 52**;
  **7 resolvidos de imediato (≤18), mediana 5**. A frase antiga foi substituída em
  `MATRIZ.md`, `PRINCIPIOS.md` e `README.md`.
- **Status honesto:** f27 (#827) é Lean-verificado mas não arbitrado; f28 (#125) tem prova
  formal sem arbitragem; f29 (#1051) e f30 (#1196) são pré-prints anunciados. Não são
  "resolvidos" no mesmo sentido das fichas f01–f26.

## T-P11-001 — o que foi entregue e o que eu medi

Pasta `Erdos-Resolvidos/` no repo do projeto (commit `7f6362d`, autor `OPENCODE-P11`):
`README`, `PRINCIPIOS` (10 princípios + leitura do 711), `MATRIZ` (12 casos),
`APENDICE-ABERTOS`, `FONTES`, `fontes.json` (32 citações) e 12 fichas em `FICHAS/`,
mais `scripts/verificar_fontes.py`. Ponteiro inserido no `README.md` (item `0.`) e no
`HANDOFF.md` (aviso antes do §1) do 711 — +3 e +5 linhas, nada mais.

Medição minha, não relato:

- 17/17 arquivos são cópia literal do brief (similaridade 1,0000); único desvio é a
  derrogação autorizada no apêndice.
- 12/12 fichas com as 8 seções na ordem; todos os greps de conteúdo passam.
- Fontes: **32/32** com HTTP 200 + trecho literal presente, duas execuções seguidas,
  `exit 0` (`curl: C:\WINDOWS\System32\curl.exe`).
- DOIs conferidos no Crossref (título, revista, volume, páginas, ano).
- Branch do repo é `main` (o brief dizia `master` — erro meu, sem efeito).

O que **não** está garantido: as páginas podem mudar (o verificador acusa, mas não
conserta); o caso f12 (girassol) é **preprint de 24/11/2026 sem verificação independente**;
o "como" de quase todos os casos é reconstruído da prova, não relato do autor — está
marcado `[inferido da prova]` nas fichas.

## Próximo passo sugerido (não executar sem ordem)

Depois do banco de casos: confrontar `PRINCIPIOS.md` com o `HANDOFF.md` §2 e produzir
uma lista curta de rotas **não** fechadas que algum princípio sugira. Isso é uma
tarefa separada, com aprovação própria.
