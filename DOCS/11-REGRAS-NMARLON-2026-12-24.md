# 11 — Regras do NMarlon de 2026-12-24 (sessão, plano, perguntas, /goal, pré-averiguação)

> Documento canônico (ordem `IF-20261224-018`, posição 20.923 da fila aprovada; decisão do
> NMarlon em 2026-12-24 09:48 — “quanto antes”, via MegaMan). Onde houver dúvida sobre estas
> cinco regras, vale este arquivo; os demais só apontam para cá. `/goal` continua canônico em
> `09-GOAL-OPENCODE.md` e perguntas do OpenCode em `10-PERGUNTAS-OPENCODE.md`.

## 1. Uma sessão viva por gestor/projeto

Uma sessão viva por gestor/projeto. Sessão nova só se a viva quebrar, o contexto ficar enorme
ou ela começar a alucinar — e registre qual sessão carrega qual ordem.

- Substitui a regra antiga “uma tarefa, uma sessão” (`AGENTS.md`, `07-GESTORES.md`).
- Qual sessão carrega qual ordem fica registrado no `ponte-registro.jsonl` (`order_id` →
  `run_id`/`session_id`, quando houver) e no relato/caderno da ordem; a sessão do OpenCode
  (`ses_...`) fica na execução e no relato.

## 2. Planejar antes sempre

Plano por escrito, reavaliado/aprovado pelo gestor antes de executar. Em ordem que passe pelo
OpenCode, o OpenCode planeja e o gestor aprova o plano antes da execução. Bug ou novidade
fora do plano = replanejar antes de tocar.

- O plano registrado é o `brief` (evento `brief` do despachante; arquivo `briefs/AAAA-MM-DD-*.md`
  com a literal `Ordem: <order_id>`), registrado antes do primeiro commit da ordem.
- O `/goal` não substitui o plano aprovado (`09-GOAL-OPENCODE.md`).

## 3. Perguntas do OpenCode ao gestor

O gestor responde **na hora** as perguntas do OpenCode, dentro do escopo aprovado; escala ao
MegaMan/NMarlon **só** para escopo, custo ou decisão irreversível. Pergunta sem resposta,
ignorada ou chutada vira achado fiscal (`PERGUNTA-OPENCODE`, leve) — nunca suposição
silenciosa. O canal foi certificado de ponta a ponta na ordem `IF-20261224-016`
(`10-PERGUNTAS-OPENCODE.md`).

## 4. `/goal` do OpenCode autorizado com coleira

Autorizado com coleira: condição de aceitação verificável, teto de tempo ou tokens e condição
de parada escritos no texto do objetivo (inglês), extraídos do plano aprovado. Canônico:
`09-GOAL-OPENCODE.md` (regras, acionamento pela API, teto vigente e exemplos). Goal sem aceite
ou sem teto não se dispara.

## 5. Pré-averiguação determinística do plano

Antes de fechar a ordem, o gestor roda (somente leitura):

```text
python scripts\fiscal.py pre-averiguar --order <order_id>
```

O script confere mecanicamente o plano registrado antes da execução pelos elementos da cadeia:
brief/plano (evento `brief`, arquivo existente, antes do primeiro commit, com `Ordem: <order_id>`),
order_id (ordem registrada na fila aprovada), sessão OpenCode (sessão em `opencode.db` cujo
brief contém o `order_id`), commit (trailer `Ordem: <order_id>` em repo despachado), relato
(evento/arquivo/sha) e prova de uso (marcadores verificáveis na `evidencia`).

**Caso que deve falhar:** ordem sem plano registrado antes do primeiro commit é apontada como
`PLANO-NAO-REGISTRADO` (leve, fora de `LEVE_CODES` — não pausa nem reincide; `excecao`/`precedente`
eximem; exit 2 na pré-averiguação), nunca passa silenciosa. O fiscal de verdade (julgamento) é
o MegaMan, com checagem inteligente a cada 3h; o script determinístico aponta para revisão
humana e não absolve nem pune. Fonte ilegível sai `nao_verificado`, nunca número inventado.

## Aplicação (ordem IF-20261224-018)

- Gravadas aqui, em `2.1 - Industries Flow\RESUMO-1-PAGINA.md` (resumo de 1 página) e
  `REGRAS.md` (regra 25), `AGENTS.md` (regra 12 e seção de sessão), `07-GESTORES.md` (sessão)
  e `10-PERGUNTAS-OPENCODE.md` (prazo e limite de escalação).
- `SOUL.md` dos 11 perfis de gestor (escrito pelo OpenCode delegado pelo gestor, nunca pela
  ferramenta do Hermes) recebeu o bloco “Regras do NMarlon de 2026-12-24” apontando para este
  arquivo.
- `2.3 - Fiscal\scripts\fiscal.py`: `pre-averiguar` ganhou `avaliar_plano_ordem`; testes em
  `scripts\test_fiscal.py` provam o caso limpo e o caso que deve falhar.

## Registro de aplicação (perfis)

| Perfil | `SOUL.md` bytes | sha256 (12) |
|---|---|---|
| jessica-p03 | 4708 | 60b2d4c85b5c |
| techfinder-p04 | 4893 | 34a7da514516 |
| painel-p05 | 6345 | 2b5f653c04a4 |
| ctm-p06 | 6048 | 91e795000440 |
| pdf-tts | 3150 | 87ff5e048c9a |
| matematico | 1824 | 5de397e7f493 |
| filefuse | 3994 | 68e7327eb365 |
| researcher | 4154 | 20b6e6729324 |
| macrohard-p16 | 4999 | a9d5a1ba0210 |
| plusplus-p17 | 5308 | 90359483a8d2 |
| curriculos-p18 | 4953 | 0966909bf9be |
