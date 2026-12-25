# 10 — Perguntas do OpenCode ao gestor (responder com evidência ou escalar)

> Documento canônico (ordem `IF-20261224-015`). Onde houver dúvida sobre pergunta
> objetiva do OpenCode ao gestor, vale este arquivo; os demais só apontam para cá.

## Regra

Pergunta objetiva ou pedido de decisão do OpenCode ao gestor deve ser **respondido
com evidência** (caminho de arquivo, commit, teste/medição, saída de comando) **ou
escalado** (MegaMan/DEV, com registro). **Nunca assumido em silêncio.**

**Prazo e limite da escalação (regra do NMarlon de 2026-12-24, ordem `IF-20261224-018`):** o gestor responde **na hora**, dentro do escopo aprovado; escala ao MegaMan/NMarlon **só** para escopo, custo ou decisão irreversível. Pergunta sem resposta, ignorada ou chutada vira achado fiscal (`PERGUNTA-OPENCODE`, leve) — nunca suposição silenciosa. Regra completa: `11-REGRAS-NMARLON-2026-12-24.md`.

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

## Certificação viva (2026-12-24, IF-20261224-016)

- Canal certificado de ponta a ponta em 2026-12-24 (ordem IF-20261224-016): a 1ª execução OpenCode (sessão `ses_d557c0581ffeFQ1XjhvcMka7Au`) fez a pergunta objetiva ao gestor — decidir se o registro E-077 do "chutou" da IF-20261224-006 entra agora nesta ordem ou fica como pendência nomeada —, o gestor ponderou e respondeu com evidência (registrar o E-077 agora; correção/revalidação do `f369779` como pendência nomeada do DEV), e esta 2ª execução aplicou a resposta (E-077 + esta seção).
- `python scripts\fiscal.py pre-averiguar --order IF-20261224-016` (somente leitura): no log real, perguntas detectadas com disposição `respondida` e `achados=0` (exit 0); em cópia do JSONL no scratch com o relato sem a resposta → exit 2 com achados `PERGUNTA-OPENCODE` leves do `order_id` IF-20261224-016; na cópia com `excecao` (regra `PERGUNTA-OPENCODE`, escopo IF-20261224-016) ou `precedente` registrado antes → exit 0, `achados=0`, eximido. O log real não é editado pela pré-averiguação.
- Linha de base preservada: `IF-20261224-006` → exit 2 com exatamente 1 achado leve; `IF-20261224-005`, `-007`, `-011`, `-015` → exit 0; `test_fiscal.PerguntasOpenCodeTest` 8 testes OK; `sha256` do JSONL real inalterado pelas consultas (`51e23107…`).
- Evidência: relato da IF-20261224-016 em `briefs/2026-12-24-if-20261224-016-certificar-perguntas-opencode-relatorio.md` e `2.3 - Fiscal/log/industries-flow.jsonl`.
