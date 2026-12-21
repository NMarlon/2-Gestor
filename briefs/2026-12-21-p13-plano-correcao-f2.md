# P-13 — Plano curto de correção F2 (IF-20261221-003, Fase 1)

**Autores:** GESTOR-P13 (plano); insumo: diagnóstico OpenCode em
`briefs/2026-12-21-if-20261221-003-diagnostico-opencode.md`.
**Data:** 2026-12-21. **Ordem:** IF-20261221-003, fila aprovada (origem DEV via MegaMan).
**Fase 1 = só plano. Nada foi executado:** nenhum `excecao`/`precedente` gravado, nenhum
commit em `4-Estudos`/`2.3 - Fiscal`, nenhuma regra/script alterado.

## 1. Tratamento dos 3 commits já feitos (`9a84889`, `92e0bbc`, `75bbb53`)

**Decisão:** registrar **`excecao`** pelo despachante, com `regra F2`, `escopo
IF-20261221-002` (o `order_id` dos 3 achados), sem `--ate`, na Fase 2 após aprovação do
MegaMan/DEV ao plano; quem grava é o Gerente (`ator: gerente` no JSONL). Não se reescreve
histórico (os 3 commits estão publicados em `origin/master`).

```text
python "C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py" excecao ^
  --regra F2 ^
  --escopo IF-20261221-002 ^
  --motivo "Tres commits do P-13 no 2-Gestor (9a84889, 92e0bbc, 75bbb53), ordem direta do DEV via MegaMan (T-P13-012), trailer Ordem: sem order_id dentro do intervalo da IF-20261221-002; correcao por registro, sem reescrever historico." ^
  --aprovado-por "MegaMan/DEV — aprovacao do plano IF-20261221-003 em <data e hora>"
```

**Por que o fiscal aceita:** `fiscal.py` (linhas 124–189) suprime o F2 quando `regra ==
"F2"` (ou `*`), `escopo` é igual ao `order_id` do achado (`IF-20261221-002`), `motivo` e
`aprovado_por` não vazios e, se houver `ate`, ainda vigente. `precedente` foi descartado:
exige `--veredito-seq 12`, que é o próprio veredito condenatório (grave), não um
precedente anterior — o código aceita, mas o uso seria semanticamente falso, e
`precedente` não tem prazo. Escopo `IF`/`*` foi descartado: eximiria F2 legítimos de
outras ordens do projeto. **Sem `--ate`** porque o escopo é uma ordem já encerrada e um
intervalo histórico fixo (`fa05eba..4161744`); expirar só reabriria o F2 numa reauditoria.
**Depende de aprovação** do MegaMan/DEV ao plano para ser gravado (Fase 2).

## 2. Trabalho fora da fila em repo compartilhado (`2-Gestor`) com `order_id` ou exceção prévia

**Decisão:** opção **2A** — em repo compartilhado, só se commita com `Ordem: <order_id>`
de ordem **registrada e despachada** no despachante antes do primeiro commit. Ordem
direta do DEV via MegaMan também passa por registro prévio: o Gerente registra
(`registrar-ordem --origem "DEV via MegaMan"`) e despacha com `--repo 2-Gestor --base
<sha>` antes de o Gestor commitar; sem isso, o Gestor não commita no `2-Gestor` (aguarda ou
o Gerente registra exceção prévia). Os scripts `registrar-ordem`/`despachar` já existem —
**não há mudança de script.**

**Por que:** preserva o valor do F2 e o rastro `order_id` → execução → trailer → relato
sem exceção permanente. Rejeitadas: 2B (exceção prévia de escopo `IF`/`*` exime demais e
enfraquece o controle), 2C (mudar `fiscal.py` para aceitar trailer textual abre brecha
estrutural, exige código/brief e aprovação, fora de "só registro"), 2D (subsumida por 2A).

**Exige mudança de regra (proposta, não executar agora):** sim — texto em `AGENTS.md`
(regra de commit) e em `DOCS/07-GESTORES.md` ("A camada acima: Gerente") exigindo registro
no despachante antes do primeiro commit em repo compartilhado; e **resolver a Q-055** na
opção **(c)** (`06-PERGUNTAS.md`: ordem direta futura sem `order_id` não se despacha até
registro). A Q-055 está hoje com default (a) (`sem order_id`), que conflita com o F2.
Mudança no `AGENTS.md` depende de aprovação por escrito do DEV/Marlon (precedente Q-053);
quem edita na Fase 2: Gerente (`AGENTS.md`/`07-GESTORES.md`) e GESTOR-P13 (Q-055).

## 3. Onde o erro + aprendizado será registrado (Fase 2)

**Decisão:** três registros, cada um com o dono do arquivo; textos propostos:

**(a) `4-Estudos/docs/02-APRENDIZADOS.md` — lição #17. Quem escreve:** OpenCode
(`OPENCODE-P13`) via brief do Gestor P-13 (o `docs/` do `4-Estudos` é escrito pelo
executor).

```text
| 17 | 2026-12-21 | Ordem direta do DEV via MegaMan ao P-13 (T-P13-012) foi executada e commitada no 2-Gestor com trailer "Ordem: sem order_id (ordem direta do DEV via MegaMan, 2026-12-21)" sem order_id do despachante; os 3 commits (9a84889, 92e0bbc, 75bbb53) caíram no intervalo da ordem IF-20261221-002 no repo compartilhado e o fiscal apontou 3 F2 graves, pausando a fila IF (veredito seq 12). | Em repo compartilhado, trailer "sem order_id" não exime no fiscal e o intervalo de despacho de outra ordem captura commits alheios; a intenção/ordem direta não substitui o registro no despachante. | Antes de commitar no 2-Gestor fora da fila, exigir ordem registrada e despachada no despachante com order_id (ou exceção prévia registrada pelo Gerente); ordem direta do DEV via MegaMan só inicia depois desse registro; nunca usar trailer "sem order_id" em repo compartilhado. |
```

**(b) `4-Estudos/docs/GESTOR/GESTOR.md` — seção de sessão. Quem escreve:** GESTOR-P13.

```text
## 21/12 — correção F2 do P-13 (IF-20261221-003)

- Fiscal (veredito seq 12, 2026-12-21T16:41:08Z): 3 achados F2 graves no 2-Gestor
  (commits 9a84889, 92e0bbc, 75bbb53) por trailer Ordem: sem order_id dentro do
  intervalo da ordem IF-20261221-002; pausa da fila IF; retomada pela ordem
  IF-20261221-003 (log seq 14).
- Plano (gestor P-13): excecao F2 escopo IF-20261221-002 (Gerente, via despachante);
  lição #17 em docs/02-APRENDIZADOS.md e E-063 no 2-Gestor; regra de registro prévio
  em repo compartilhado proposta ao DEV.
- Lição registrada em docs/02-APRENDIZADOS.md (#17) e em
  2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md (E-063).
```

**(c) `2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md` — E-063. Quem escreve:** Gerente
(`DOCS/` do `2-Gestor` é do Gerente; o Gestor só propõe).

```text
## E-063 — Commit fora da fila em repo compartilhado vira F2 grave (2026-12-21)

**O que aconteceu:** o gestor do P-13 executou ordem direta do DEV via MegaMan
(T-P13-012) sem `order_id` do despachante e gravou 3 commits no `2-Gestor`
(`9a84889`, `92e0bbc`, `75bbb53`) com trailer `Ordem: sem order_id (ordem direta
do DEV via MegaMan, 2026-12-21)`. Os commits caíram no intervalo `fa05eba..4161744`
da ordem IF-20261221-002 (repo compartilhado); o fiscal apontou 3 F2 graves e
pausou a fila IF (veredito seq 12), retomada depois pela ordem IF-20261221-003.

**Por que dói:** o trailer `sem order_id` não exime no fiscal; o intervalo do
despacho de outra ordem captura commits alheios no mesmo repo e pausa a fila do
projeto; a autorização direta do DEV não substitui o `order_id` da fila.

**Regra:** em repo compartilhado, só commitar com trailer `Ordem: <order_id>` de
ordem registrada e despachada, ou com `excecao`/`precedente` prévio registrado pelo
Gerente via despachante. Ordem direta do DEV via MegaMan precisa ser registrada no
despachante antes do primeiro commit. Nunca usar `sem order_id` como trailer em repo
compartilhado.
```

**(d) Opcional na Fase 2:** atualizar a Q-055 em `2-Gestor/DOCS/06-PERGUNTAS.md` conforme
a decisão do DEV/MegaMan sobre o ponto 2 — quem escreve: GESTOR-P13 (escopo permitido).

## 4. Fase 2 — nova retomada? A correção é só registro/documentação?

**Decisão:** **não precisa de nova retomada** enquanto a Fase 2 correr dentro da mesma
ordem IF-20261221-003: a retomada já foi registrada (log seq 14) e o despacho é a seq 15.
A correção é **só registro/documentação** — um evento `excecao` gravado pelo Gerente via
despachante (script existente) + registros de texto (lição #17 via brief ao
`OPENCODE-P13`, caderno, E-063, Q-055) e a proposta de regra ao DEV; sem código de
produto, sem alterar `fiscal.py`/`despachante.py`. Se o escopo incluir mudança de
script/regra (2C), deixa de ser só registro e exige brief de código separado e aprovação.

**Ressalva:** se a fila IF for pausada de novo antes de a exceção ser gravada (nova
auditoria), o Gerente registra nova `retomada` (`retomar --projeto IF`) com autorização do
DEV/MegaMan. Após a gravação, uma reauditoria da IF-20261221-002 deve mover os 3 achados
para `excecoes_aplicadas`; o veredito seq 12 permanece no histórico (append-only).

**Próximo passo:** aprovação do plano pelo MegaMan/DEV → Fase 2 (Gerente grava a exceção,
emite o brief da lição #17, registra E-063 e propõe a regra ao DEV; GESTOR-P13 registra o
caderno e a Q-055).
