# 10 — Perguntas do OpenCode ao gestor (responder com evidência ou escalar)

> Documento canônico (ordem `IF-20261224-015`). Onde houver dúvida sobre pergunta
> objetiva do OpenCode ao gestor, vale este arquivo; os demais só apontam para cá.

## Regra

Pergunta objetiva ou pedido de decisão do OpenCode ao gestor deve ser **respondido
com evidência** (caminho de arquivo, commit, teste/medição, saída de comando) **ou
escalado** (MegaMan/DEV, com registro). **Nunca assumido em silêncio.**

## O que conta como pergunta objetiva

Pedido de decisão/validação/confirmação dirigido ao gestor, por exemplo:

- linha iniciando por `Decidir ...`, `Validar ...`, `Confirmar ...`, `Responder ...`
  (também `Escolher ...`, `Definir ...`, `Autorizar ...`, `Aprovar ...`, `Esclarecer ...`);
- linha que diga `O GESTOR-XX ... decide/valida/confirma ...` ou cite `GESTOR`/`NMarlon`
  com decidir/validar/confirmar.

Vale **inclusive sem `?`**. Instrução futura ou opcional ("se desejado", "se quiser",
"opcional", "se assim decidir") **não** conta como pergunta.

## Registro no relato

O relato (`briefs/AAAA-MM-DD-*-relatorio.md`) leva a seção extra permitida
`## Perguntas do OpenCode`, entre `proximo_passo` e `Onde está registrado` (o
formato v1 continua o mesmo), com cada pergunta e a disposição:

- `respondida com evidencia: <caminho/commit/saida>`
- `escalada: <para quem/quando>`

Se não houve pergunta, escrever `nenhuma`.

## Pré-averiguação

Antes de fechar a ordem, o gestor roda:

```text
python scripts/fiscal.py pre-averiguar --order <order_id>
```

O script (somente leitura no JSONL do Fiscal) aponta como aviso a pergunta objetiva
sem resposta/escalada registrada no relato. **Sem legalismo:** o achado é leve
(`PERGUNTA-OPENCODE`), **não pausa e não reincide**; `excecao`/`precedente` registrado
antes (regra `PERGUNTA-OPENCODE` ou `*`) exime; desvio já registrado antes não é
violação. A pré-averiguação é heurística determinística que aponta para revisão
humana — não absolve nem pune. Sem `opencode.db` ou sessão legível sai
`nao_verificado`, nunca número inventado.

## Fronteira

Esta regra não muda `SOUL.md`/`AGENTS.md` de perfil (continuam só via OpenCode
delegado pelo gestor) nem o formato v1 do relato (a seção nova é extra permitida).
