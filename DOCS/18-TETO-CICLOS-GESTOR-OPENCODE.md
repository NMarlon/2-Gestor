# 18 — Teto de ciclos Gestor↔OpenCode (3 idas e voltas) e chave única on/off

**Ordem:** IF-20261229-001 · **Canônico** · vale para todo `oc-brief.ps1` emitido
a partir de 2026-12-29.

## O que é

Cada execução real do `C:\MarlonScripts\2-Gestor\scripts\oc-brief.ps1` para uma
ordem (um `opencode run`, uma ida e volta Gestor→OpenCode) é **um ciclo**. O teto
é **3 ciclos por ordem** (`IF-AAAAMMDD-NNN`). Quem conta é script determinístico,
sem IA: `C:\MarlonScripts\2-Gestor\scripts\ciclos.py` (stdlib).

Na 4ª chamada o teto **esgota**: o `oc-brief.ps1` **não roda o OpenCode** e sai com
**exit 3**; o script grava um resumo para o NMarlon e registra a escalação no
ledger pelo `despachante.py aguardando-decisao`, que **libera a vaga** e escala ao
NMarlon.

## A chave única (liga/desliga na hora)

Arquivo: `C:\MarlonScripts\2-Gestor\config\teto-ciclos.json`

```json
{
  "ativo": true
}
```

- `"ativo": true` → regra **ligada** (também é o default se a chave ou o arquivo
  faltar/estiver ilegível).
- `"ativo": false` → regra **desligada na hora**, sem reiniciar nada: o `contar`
  imprime `teto-ciclos DESLIGADO (ativo=false)`, sai 0 e **não conta, não grava
  estado e não bloqueia**.
- Para o NMarlon: abra `C:\MarlonScripts\2-Gestor\config\teto-ciclos.json`, troque
  `true` por `false` (ou o contrário) e salve. Texto curto na mesma pasta em
  `config\LEIA-teto-ciclos.txt`.
- Só existe essa chave. Não há variável de ambiente, banco nem tela.

## Como conta e prazo

- Um ciclo = uma execução do `oc-brief.ps1` (no `-Detach`, quem conta é o filho,
  uma única vez, imediatamente antes de lançar o `opencode run`).
- O `-Check` **não conta**: só mostra `[oc-brief] ciclos: <N>/3 ativo=<true|false>`
  lendo `ciclos.py status`.
- Brief sem a linha `Ordem: IF-AAAAMMDD-NNN` → aviso e segue como hoje, sem contar.
- Estado e registro (pasta gitignored `logs\ciclos\`):
  - `logs\ciclos\estado.json` — ciclos por ordem (`ts`, `brief`, `log_oc`) e
    `escalado_em`.
  - `logs\ciclos\ciclos.jsonl` — uma linha por ciclo, escalação, erro de
    escalação ou `zerar`.
- Prazo: **não há prazo em horas/dias**. O teto é por **número de ciclos** por
  ordem; o limite padrão é 3 (configurável por `--limite N` em `ciclos.py`).
- Chave por ordem: a contagem da ordem A não afeta a ordem B.

## No limite (4ª chamada): resumo + escalação + bloqueio

A 4ª chamada **não conta como ciclo** e:

1. imprime e registra `teto de ciclos esgotado (3 idas e voltas sem teste passar)`;
2. grava o resumo `C:\MarlonScripts\2-Gestor\logs\ciclos\resumo-<order>.md` com a
   ordem, o limite, as datas/briefs/logs dos 3 ciclos, o motivo e o que o NMarlon
   decide (**continuar / zerar contagem / encerrar**);
3. registra no ledger, pelo despachante (nunca edição manual do JSONL):

   ```
   python "C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py" aguardando-decisao \
     --order <order> \
     --motivo "Teto de ciclos Gestor<->OpenCode: 3 idas e voltas sem teste passar (IF-20261229-001)" \
     --ref "2-Gestor/logs/ciclos/resumo-<order>.md; DOCS/18-TETO-CICLOS-GESTOR-OPENCODE.md" \
     --ator gestor
   ```

   O evento `aguardando_decisao` **libera a vaga** do projeto no fluxo;
4. sai com **exit 3**; o `oc-brief.ps1` grava no log
   `[oc-brief] TETO DE CICLOS: escalado ao NMarlon, sem nova rodada` e não chama o
   OpenCode.
5. **Idempotente:** com `escalado_em` já gravado para a ordem, chamadas seguintes
   saem com exit 3 sem regravar resumo, evento no ledger ou estado.
6. **Fail-closed:** se o despachante falhar, o erro fica registrado em
   `logs\ciclos\ciclos.jsonl` (`tipo: erro_escalacao`) e o bloqueio continua
   (exit 3).

## `status` e `zerar`

Em `C:\MarlonScripts\2-Gestor`:

```
python scripts\ciclos.py status --order IF-20261229-001
python scripts\ciclos.py zerar  --order IF-20261229-001 --motivo "NMarlon autorizou mais ciclos"
```

- `status` imprime JSON `{order_id, ativo, limite, ciclos, restantes,
  escalado_em}` (sem rede).
- `zerar` zera a contagem e limpa `escalado_em` daquela ordem (para quando o
  DEV decidir e a ordem voltar) e grava um evento `zerar` no `ciclos.jsonl`.
- Caminhos configuráveis por flag (para teste/prova): `--estado-dir` (default
  `C:\MarlonScripts\2-Gestor\logs\ciclos`), `--config` (default
  `C:\MarlonScripts\2-Gestor\config\teto-ciclos.json`), `--despachante` (default
  `C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py`); em `contar`,
  `--ledger` opcional vira `--log <arquivo>` do despachante (em teste, cópia do
  ledger real; nunca o ledger real em teste).

## Limites honestos

- O script **não julga** se o "teste passou": ele só conta as rodadas reais do
  `oc-brief.ps1` por ordem. Quem define o fim da ordem é o fechamento da ordem no
  fluxo (evento de fechamento no ledger); até lá, o teto conta rodadas.
- `-Check` não conta; `-Detach` conta uma vez (no filho que executa o OpenCode).
- Desligar a chave (`"ativo": false`) não apaga estado nem resumo; apenas para de
  contar/bloquear a partir da próxima chamada. Religar retoma a contagem que
  estiver no `estado.json` (use `zerar` se quiser recomeçar do zero).
- Sem IA, sem biblioteca fora da stdlib, sem janela/console novo (o Python é
  chamado pelo `oc-brief.ps1` como os outros scripts; o despachante roda com
  `CREATE_NO_WINDOW`).
- O ledger real (`C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`)
  nunca é editado à mão; só o despachante escreve nele.

## Arquivos e prova

- `config\teto-ciclos.json` e `config\LEIA-teto-ciclos.txt` — chave única e
  instrução curta.
- `scripts\ciclos.py` — `contar`, `status`, `zerar`.
- `scripts\oc-brief.ps1` — integração antes do `opencode run` e linha de ciclos
  no `-Check`.
- `scripts\testes\test_ciclos.py` — testes unittest em diretório temporário
  (cópia do ledger real só quando usa o despachante de verdade).
