# 16 — Ponte fila aprovada -> motor (2026-12-28)

**Ordem:** `IF-20261228-003` · **Status:** 🟢 entregue em 2026-12-28
**Regra:** item aprovado na fila entra direto no motor; o motor promove e despacha
a próxima sozinho. MegaMan fica só como vigia de travamento, não despachante.

## O que mudou

- `2.1 - Industries Flow/motor/ponte_fila.py` promove o primeiro item promovível de
  `fila-pendente.json` chamando `despachante.py registrar-ordem` com
  `--origem "fila aprovada (ponte do motor)"`, `--decisao` = `aprovacao` do item
  (palavras do NMarlon anexadas), `--descricao "[fila:<id>] <descricao>"` e
  `--ator megaman`.
- `motor/despachante.py::rodar_loop` chama a ponte a cada ~10 s (`ponte_intervalo`,
  só com `ativo=True`). Depois que a ordem está no ledger, o próprio motor a despacha
  quando a anterior fecha; ninguém precisa "empurrar" a próxima.
- O vigia de 5 min (`2-Gestor/scripts/vigia_despacho.py`) **não promove** com o motor
  ativo (`--motor-flag`, default `motor/estado/ativado.flag`: loga
  `skip: promocao-motor-ativo` e segue com contadores/ociosidade).

## Contrato para o MegaMan/gestor

1. **Só acrescentar o item aprovado** em `2.1 - Industries Flow/fila-pendente.json`:
   `gate` vazio, `projeto`, `aprovacao` **literal** (palavras do NMarlon com data) e
   `descricao` (ou `titulo`) preenchidos, `order_id` vazio.
2. **Não chamar `registrar-ordem` à mão** para item de fila: a ponte registra sozinha,
   na ordem do arquivo, no máximo 1 item a cada ~10 s.
3. **Idempotência:** marcador `[fila:<id>]` na descrição do evento `ordem`; item já
   registrado não é registrado de novo. A ponte também não promove enquanto há ordem
   do mesmo projeto registrada sem `despacho` correspondente e sem `gate`.
4. **Gate/campos:** item com `gate` preenchido ou sem `projeto`/`aprovacao`/`descricao`
   nunca é promovido; despacho manual com gate continua decisão MegaMan/DEV.
5. **Travamento:** MegaMan/gestor vigia travamento e fila (não despacha). Operação
   manual do motor continua proibida (seção 5 do `motor/ESPEC.md`).

## Onde está registrado

- `2.1 - Industries Flow/motor/ponte_fila.py` e `motor/testes/test_fase10_ponte_fila.py`.
- `2.1 - Industries Flow/motor/despachante.py` (`rodar_loop`, `ponte_intervalo`).
- `2.1 - Industries Flow/motor/ESPEC.md` §23; `2.1 - Industries Flow/DOCS/FILA-PENDENTE.md`.
- `2-Gestor/scripts/vigia_despacho.py` (`--motor-flag`) e `scripts/testes/test_vigia_despacho.py`.
