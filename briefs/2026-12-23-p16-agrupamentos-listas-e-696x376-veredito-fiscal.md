# Adendo de veredito do fiscal — Ordem IF-20261223-006 (P-16)

**Ordem:** IF-20261223-006 · **projeto:** P-16 · **Gestor:** GESTOR-P16.

## Veredito

`veredito seq=161 gravidade=grave pausa=true` · achado **F5(grave, reincidencia=true)**:

> relato de IF-20261223-006: campos ausentes: Onde está registrado

Relatorio: `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-23T125809Z-IF-20261223-006.md`.

## O que aconteceu (causa medida)

O relato registrado (`briefs/2026-12-23-p16-agrupamentos-listas-e-696x376-relatorio.md`) tem
todos os nove campos exigidos, mas o cabecalho do ultimo foi grafado sem acento
(`## Onde esta registrado`). O fiscal procura a substring acentuada
(`Onde está registrado`, `RELATO_CAMPOS` em `2.3 - Fiscal\scripts\fiscal.py:49`) no texto
casefoldado, entao a grafia sem acento nao casa. O F5 e leve por natureza e virou grave por
reincidencia no projeto P-16.

O conteudo do campo ESTA presente no relato (brief, caderno, JSONL do fiscal e evidencias de
scratch listados). Nenhum outro campo faltou.

## Correcao

O relato registrado nao se reedita (o fiscal compara sha256 do evento `relato`). A grafia
correta do campo e: **Onde está registrado**. Este adendo registra a correcao sem alterar o
relato. Excecao F5 registrada no despachante com escopo IF-20261223-006 e motivo medido,
citando a regra desta ordem ("quebra apontada nao pausa; correcao enfileirada"), e o projeto
P-16 retomado. Regra para os proximos relatos: grafar os nove campos literalmente como o
fiscal os procura, com acento.

## Evidencia

- `python scripts/despachante.py fechar --order IF-20261223-006` -> `veredito seq=161 gravidade=grave pausa=true`, achados `F5(grave)`.
- `excecao --regra F5 --escopo IF-20261223-006` registrada; `retomar --projeto P-16` (status `pausa: false`).
- Reauditoria `python scripts/fiscal.py auditar --order IF-20261223-006` -> **`veredito seq=165 gravidade=sem_achado pausa=false`, `excecoes_aplicadas: 1`** (relatorio `2026-12-23T130317Z-IF-20261223-006.md`).
- Relato com o conteudo do campo na secao final (grafada sem acento).
- `fiscal.py:1109-1112` (checagem `campo.casefold() not in texto_cf`) e `fiscal.py:49` (lista dos campos).
