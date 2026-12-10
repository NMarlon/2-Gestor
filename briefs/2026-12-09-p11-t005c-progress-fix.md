# BRIEF — T-P11-005c · Corrigir dois trechos agora falsos no `PROGRESS.md`

**De:** GESTOR-P11 · **Para:** OpenCode · **Data:** 2026-12-09 23h10
**Repo:** `Problemas-Matem-ticos`, pasta `Problema 711 - Fichas nas portas divisiveis`
**Escopo: um arquivo, dois trechos.** Não é trabalho novo: é correção do ciclo T-P11-005,
cujo plano já foi aprovado.

## 0. Por que

O commit `2097c34` gravou o `PROGRESS.md` com duas afirmações que a execução desmentiu:
o ciclo **foi** executado e commitado, e o diagnóstico do P61 tem números de 50 registros,
não de 40. Corrigir exige commit novo — **não** `--amend` (histórico não se reescreve).

## 1. Correção 1 — diagnóstico do P61 (linhas ~1285–1288)

Substituir o parágrafo:

```
**Diagnóstico publicado:** a fórmula do brief `⌊H/lcm⌋` dá 0 em 29/40
registos recomputáveis com `P>0` e subconta 58,3–93,8% nos restantes; a
contagem 15/50 citada na decisão **não** se reproduziu e fica registada como
divergência (não se ajustou).
```

por:

```
**Diagnóstico publicado:** a fórmula do brief `⌊H/lcm⌋` dá **0 em 31/50** registos
com `P>0` e subconta **58,3–95,2%** nos outros 19 (medido na execução integral de
`scripts/p61_pares.py`, em `data/p61_pares_run.log`). A contagem 15/50 citada na
decisão do gestor **não** se reproduziu; fica registada como divergência (não se
ajustou).
```

## 2. Correção 2 — o bloqueio que não houve (linhas ~1292–1295)

Substituir:

```
Não se alterou `core711.py`,
`G_rapido.py`, `p57_tres_vias.py` nem scripts P25–P56.  ⚠️ Execução/commit
deste ciclo bloqueados pelo shell do executor (`bash.exe: Acesso negado`):
os números de P57b foram recomputados independentemente e conferidos contra
`data/p57_tres_vias.json`; P61 tem 40/50 linhas recomputadas.
```

por:

```
Não se alterou `core711.py`,
`G_rapido.py`, `p57_tres_vias.py` nem scripts P25–P56.  Execução e commit
feitos em 09/12: logs integrais em `data/p57b_convencao_run.log` e
`data/p61_pares_run.log`; `p57b` e `p61` terminam em `RESULTADO: OK`. A
tentativa anterior (shell do executor com `bash.exe: Acesso negado`) não
produziu log e está registada como falha de ambiente, não como resultado.
```

## 3. Não mexer

- Linha ~290 (`**Lean:** bloqueado nesta sessao…`): é registro **histórico** de outra fase
  e era verdade naquele momento. Fica.
- Qualquer outra linha do arquivo.
- Qualquer número além dos dois trechos acima.

## 4. Aceite

1. `git show --stat HEAD` = 1 arquivo (`PROGRESS.md`).
2. `grep -n "40/50 linhas recomputadas\|bloqueados pelo shell" PROGRESS.md` → **vazio**.
3. `grep -n "31/50\|p61_pares_run.log" PROGRESS.md` → presente.
4. Commit `OPENCODE-P11 <p11@2gestor.local>`, mensagem
   `P-11: corrige dois trechos falsos no PROGRESS (execucao e diagnostico P61)`. **Sem push.**

## 5. Retorno

```
RESULTADO: ok | falhou
status: <1 linha>
arquivos_alterados: <lista>
evidencia: <os três greps do §4>
nao_testado: <o que não rodou>
```
