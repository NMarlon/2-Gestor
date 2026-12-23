# Brief · IF-20261223-013 · Espelhar o pacote de continuidade do MegaMan na central (PC do NMarlon)

**order_id:** `IF-20261223-013`
**Origem:** DEV via MegaMan (ordem aprovada pelo NMarlon em 2026-12-23 11:19, áudio; posição 20.8 da fila). Pacote reverificado pelo MegaMan em 2026-12-23 ~14:05 America/Sao_Paulo (substitui o zip das 11:50).
**Executor:** OpenCode
**Gestor:** GESTOR-IF (central do Industries Flow, workspace `2-Gestor`)
**Repos despachados:** `C:\MarlonScripts\2.1 - Industries Flow` (central, espelho + MAPA), `C:\MarlonScripts\2-Gestor` (briefs, relato, caderno)
**Onde a URL assinada fica:** arquivo local FORA do repo, `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\muse-pacote-continuidade-url.txt` (uma linha, só a URL). Nunca copiar a URL para log, commit, relato ou saída do chat.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- `C:\MarlonScripts\2.1 - Industries Flow\espelho-muse\` é o espelho local dos documentos do NMarlon que moram do lado MegaMan/Muse; hoje tem o pacote Muse 2026-12-21 (51 arquivos) e é rastreado pelo git (repo sem remoto).
- O pacote de continuidade é OUTRO pacote (raiz `pacote-continuidade-megaman/`), com estrutura própria (01-identidade … 10-documentos-importantes). Ele vai em pasta própria e datada, NÃO mesclado dentro de `espelho-muse\goals\...`: `C:\MarlonScripts\2.1 - Industries Flow\espelho-muse\pacote-continuidade-megaman-2026-12-23\`. Espelhos anteriores não são apagados nem sobrescritos.
- Números oficiais do pacote (do MegaMan): zip 18.044.431 bytes, sha256 `b2573eda376b9eecf7d82448ffecd95eb717cea61853f2ee892fd9f62d46847a`; 124 arquivos, 19.026.183 bytes descompactados; MANIFESTO.md com sha256 por arquivo.
- Link expira em 2026-12-25T17:28:30+00:00. Se estiver expirado (HTTP 403/404 no download), PARE e relate — não invente outro caminho; o MegaMan renova.
- Extração no Windows: usar Python `zipfile` (não `unzip` do MSYS). Política de nome inválido do NTFS (já usada no espelho Muse): `:` → `_` no componente afetado; checar `< > " | ? *`, nomes reservados, componente terminando em ponto/espaço e caminho final < 260 caracteres. Se a contagem em disco for diferente de 124 por causa disso, registre a troca no retorno (a contagem tem de continuar 124).
- O ZIP é dado pessoal (memória, pessoas, finanças): não imprimir conteúdo dos arquivos no log, não abrir além de conferir que COMECE-AQUI.md e EXPERIENCIA-E-APRENDIZADOS.md são legíveis.

## ESCOPO (um escritor)

### A. Download e verificação ANTES de extrair

1. Escreva um script `C:\MarlonScripts\2-Gestor\scripts\espelhar-pacote-continuidade.py` (stdlib: `urllib.request`, `zipfile`, `hashlib`, `json`; nada de imprimir a URL).
2. Baixe o zip para `C:\MarlonScripts\2.1 - Industries Flow\espelho-muse\pacote-continuidade-megaman-2026-12-23.zip` (ou scratch e mova depois) e calcule tamanho + sha256. Divergência de sha256 ou tamanho = PARAR e retornar os dois hashes (esperado × obtido) sem extrair.
3. Só com sha256 igual, extraia em `C:\MarlonScripts\2.1 - Industries Flow\espelho-muse\pacote-continuidade-megaman-2026-12-23\` preservando a estrutura interna (a raiz do zip é `pacote-continuidade-megaman/`; a pasta datada é o invólucro local, como combinado com o NMarlon).

### B. Verificação depois de extrair

O script confere e imprime um resumo JSON:
- contagem de arquivos em disco = 124;
- soma dos bytes em disco = 19.026.183;
- para CADA arquivo: sha256 em disco == sha256 da entrada no zip (0 divergências, 0 faltando, 0 extras);
- se `MANIFESTO.md` existir, conferir os hashes dele também e reportar qualquer divergência;
- `COMECE-AQUI.md` e `EXPERIENCIA-E-APRENDIZADOS.md` abrem como UTF-8 (legíveis; mostre só a primeira linha);
- pelo menos um arquivo de `07-avatar` presente com tamanho > 0 (liste caminho e tamanho).
- Se a pasta de destino já existir com conteúdo, NÃO apague: relate o que havia antes (contagem e bytes) e extraia numa subpasta nova datada se necessário.

### C. Registro no MAPA (índice da central)

Atualize a seção "Espelho Muse — documentos do NMarlon no PC dele" de `C:\MarlonScripts\2.1 - Industries Flow\MAPA.md`: onde o pacote ficou, data, origem (MegaMan; aprovação do NMarlon 2026-12-23 11:19) e a regra de atualização (pacote novo a cada mudança importante). O MAPA é documentação: pode ser editado pelo executor neste brief; mantenha o estilo do arquivo.

### D. Commits

- `2.1 - Industries Flow` (repo sem remoto): commit do espelho + MAPA com `bash scripts/commit-agent.sh` é do workspace `2-Gestor`; no repo da central use a identidade `OPENCODE-WORKSPACE` conforme a prática do repo (consulte o AGENTS.md do repo e o último commit `43508dd OPENCODE-WORKSPACE: espelho-muse ...` como precedente). Trailer `Ordem: IF-20261223-013` em linha própria.
- Nada de `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`.
- O zip baixado NÃO deve ficar commitado (arquivo grande e dado pessoal): ponha `.zip` no `.gitignore` do repo ou commite só a pasta extraída; se preferir, deixe o zip fora da árvore (scratch) e copie só o extraído.

## PROIBIDO

- Publicar, subir o pacote a qualquer serviço, compartilhar link ou conteúdo pessoal.
- Alterar o site Tech Finder ou outro projeto.
- Imprimir a URL assinada ou conteúdo dos arquivos pessoais no log/commit/relato.
- Editar este brief depois de registrado (F7).
- Commitar como Marlon/DEV.

## CRITÉRIO DE ACEITE

- sha256 conferido = `b2573eda376b9eecf7d82448ffecd95eb717cea61853f2ee892fd9f62d46847a` antes da extração.
- 124 arquivos, 19.026.183 bytes em disco, 0 divergência de hash, COMECE-AQUI.md e EXPERIENCIA-E-APRENDIZADOS.md legíveis, 07-avatar com arquivo > 0.
- MAPA.md atualizado com caminho, data, origem e regra de atualização.
- Commit(s) com trailer `Ordem: IF-20261223-013`.
- Retorno com o resumo JSON da verificação e o caminho final completo.

## CONTRATO DE RETORNO

No fim responda: `RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (shas/contagens/bytes), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`.

Todo commit desta ordem leva em linha própria:

```
Ordem: IF-20261223-013
```
