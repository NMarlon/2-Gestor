# IF-20261228-007 — Espelhar o pacote de continuidade MegaMan 2026-12-26 na central (PC do NMarlon)

**order_id:** IF-20261228-007 · **Projeto:** IF · **Repos do despacho:** `2-Gestor` (eca22b6), `2.1 - Industries Flow` (2362f06), `2.3 - Fiscal` (49aa488). **Executor:** OpenCode (`OPENCODE-WORKSPACE`), sem push (gestor empurra). **Gestor:** GESTOR-IF.
**URL assinada:** fica só no arquivo local FORA do repo `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\muse-pacote-continuidade-url.txt` (uma linha). **Nunca copiar a URL para log, commit, relato ou chat.**

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- `C:\MarlonScripts\2.1 - Industries Flow\espelho-muse\` é o espelho local; já tem o pacote Muse 2026-12-21 e o pacote de continuidade `pacote-continuidade-megaman-2026-12-23` (não tocar). O zip fica ao lado da pasta e fora do git (`.gitignore` já tem `espelho-muse/*.zip`).
- **O script existe e o gestor já o parametrizou** (CLI `--data --zip-size --sha256 --files --bytes --ordem --url-file`): `C:\MarlonScripts\2-Gestor\scripts\espelhar-pacote-continuidade.py`. Ele baixa sem ecoar a URL, confere tamanho+sha256 ANTES de extrair, extrai com `zipfile` + política de nomes NTFS (`:`→`_` etc.), confere contagem/bytes/sha256 por arquivo, `MANIFESTO.md`, UTF-8 e `07-avatar`, e imprime um JSON de resumo.
- Números oficiais do pacote (do MegaMan/vigia): zip 18.200.389 bytes, sha256 `84da696b2a3996103158e658e0a30febe281105faa1eb845e571a4a8607ebc53`; 154 arquivos, 19.431.352 bytes descompactados; `MANIFESTO.md` com sha256 por arquivo.
- Link renovado pelo MegaMan às 11:34 (expira 2026-12-30T14:34:31+00:00). HEAD conferido pelo gestor às 11:44: HTTP 200. Se o download falhar (403/404), PARE e relate — não inventar outro caminho, o MegaMan renova.
- Destino esperado (não existe ainda): `C:\MarlonScripts\2.1 - Industries Flow\espelho-muse\pacote-continuidade-megaman-2026-12-26\` com a raiz interna `pacote-continuidade-megaman/`.
- Dado pessoal privado (memória, pessoas, finanças): não publicar, não colar conteúdo dos arquivos em log/relato/chat (o resumo do script só traz contagens, caminhos e a 1ª linha dos dois .md de entrada).

## ESCOPO (só isto)

1. **Rodar o script** (cola a saída; se `status != "ok"`, para e relata o JSON):
   ```
   cd "C:\MarlonScripts\2-Gestor" && python scripts/espelhar-pacote-continuidade.py --data 2026-12-26 --zip-size 18200389 --sha256 84da696b2a3996103158e658e0a30febe281105faa1eb845e571a4a8607ebc53 --files 154 --bytes 19431352 --ordem IF-20261228-007 --url-file "C:\Users\Marlon\AppData\Local\hermes\cache\scratch\muse-pacote-continuidade-url.txt"
   ```
   - **Divergência de sha256/tamanho = PARAR sem extrair** e retornar os dois valores (esperado × obtido).
   - Se a pasta de destino já existir com conteúdo, o script relata `pre_existing` — pare, relate o que havia antes e não apague.
2. **Conferir o resumo**: `zip.sha256_match=true`, `extraction.files_on_disk=154`, `bytes_on_disk=19431352`, `divergences=[]`, `extras=[]`, `manifest.found=true` com `divergences=[]`/`unmatched=[]`, `readable_utf8` ambos `utf8=true`, `avatar.at_least_one=true`. Liste os **diretórios de topo** da pasta extraída (só nomes; dizer se há uma pasta `Docs` nova, além de 01-identidade … 10-documentos-importantes e dos .md de entrada).
3. **MAPA.md** (`C:\MarlonScripts\2.1 - Industries Flow\MAPA.md`), na seção "Espelho Muse — documentos do NMarlon no PC dele", depois do bullet do pacote 2026-12-23, acrescentar no mesmo estilo:
   ```
   - **Pacote de continuidade MegaMan (2026-12-26):** em
     `espelho-muse\pacote-continuidade-megaman-2026-12-26\pacote-continuidade-megaman\` — 154
     arquivos, 19.431.352 bytes (zip de 18.200.389 bytes, sha256
     `84da696b2a3996103158e658e0a30febe281105faa1eb845e571a4a8607ebc53`), com estrutura própria
     (`01-identidade` … `10-documentos-importantes`) e `MANIFESTO.md` com sha256 por arquivo.
     Origem: pacote do MegaMan, aprovado pelo NMarlon em 2026-12-28 09:57 (ordem
     `IF-20261228-007`). O zip fica ao lado da pasta e fora do git (`.gitignore`); só a pasta
     extraída é versionada.
   ```
   (se houver pasta `Docs` nova, acrescentar `, incluindo a pasta Docs` na descrição da estrutura; nada mais inventado.)
4. **Commit no repo da central** (um commit; NÃO commitar o zip; não usar `git add -A`):
   ```
   cd "C:\MarlonScripts\2.1 - Industries Flow" && bash "C:\MarlonScripts\2-Gestor\scripts\commit-agent.sh" OPENCODE-WORKSPACE -m "espelho: pacote de continuidade MegaMan 2026-12-26 (154 arquivos) + MAPA" -m "Ordem: IF-20261228-007" -- "espelho-muse/pacote-continuidade-megaman-2026-12-26" MAPA.md
   ```
   Sem push (o gestor empurra). `git status --short` do repo: só deve sobrar o que já era untracked antes (não mexer).
5. **Nada mais**: não alterar nada fora de `espelho-muse/` + `MAPA.md`; não tocar no pacote 2026-12-23 nem no espelho 2026-12-21; não editar script; não publicar; não abrir/conteúdo dos arquivos pessoais além do necessário.

## PROIBIDO

- Copiar a URL assinada ou conteúdo pessoal para log/commit/relato/chat; publicar/subir o pacote a qualquer serviço; `git push`; `git add -A`/`.`/`--amend`; janela/console visível; apagar/sobrescrever pacotes anteriores; editar este brief.

## CRITÉRIO DE ACEITE

- sha256 `84da696b…7ebc53` conferido antes de extrair; 154 arquivos / 19.431.352 bytes; 0 divergência (zip e MANIFESTO); UTF-8 ok; 07-avatar ok.
- MAPA.md com o bullet novo (caminho, data, origem, regra do zip fora do git).
- Commit em 2.1 `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261228-007`, com `espelho-muse/pacote-continuidade-megaman-2026-12-26` (154 arquivos) + `MAPA.md`; zip fora.

## CONTRATO DE RETORNO

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (números: sha256, 154 arquivos, 19.431.352 bytes, manifest entries/divergências, diretórios de topo, caminho final), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`. Sem pergunta aberta; se faltar decisão, UMA linha `Decidir GESTOR-IF: ...`.

Ordem: IF-20261228-007
