# T-P12-002c · Versionar o catálogo de frases e retomar o Release v0.2.2

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- O workflow `Release Windows` da tag `v0.2.2` **falhou** no `cargo test (locked)`:
  `error: couldn't read src\../planning/frases_bemvindo.json: The system cannot find the
  path specified. (os error 3)` — o arquivo é exigido por `include_str!` em
  `src/phrase_engine.rs:9` e **nunca esteve no git**.
- Localmente o arquivo existe (`planning/frases_bemvindo.json`, 1.228.101 B, 3.096 frases)
  e está protegido por `.git/info/exclude` (linha `planning/`). O `.gitignore` do repo
  **não** ignora `planning/`.
- O secret `FILEFUSE_SIGNING_KEY` **existe** (confirmado pela API do GitHub com o PAT do
  wincred). O Release `v0.2.2` não existe (o run falhou antes).
- Release local pronta: commit `e15a73e`, versão 0.2.2, zip
  `releases/0.2.2/FileFuse-v0.2.2-windows-x64.zip` (14.088.435 B,
  SHA256 `02eb10d5e8c2c3f5419086e1c684f5081591b6011fd8244c852b67879def2498`).
  O site já publica essa versão.
- Decisão do DEV (default reversível, registrado): **versionar o arquivo**.

## Escopo único

1. Remover a linha `planning/` de `.git/info/exclude` (é local, não versionado).
2. `git add planning/frases_bemvindo.json` e conferir `git show --stat` do commit:
   só esse arquivo entra.
3. Commit com assinatura `OPENCODE-P12 <p12@2gestor.local>`, mensagem
   `chore: versiona o catalogo de frases exigido pelo include_str!`.
4. **Mover a tag `v0.2.2`** para o novo commit e atualizar só a tag no origin:
   ```
   git tag -f -a v0.2.2 -m "FileFuse 0.2.2" <novo-commit>
   git push origin refs/tags/v0.2.2 --force
   ```
   É autorizado **somente para a tag** — nunca `--force` em `main`. Justificativa: o
   Release nunca foi publicado, então a tag não guarda artefato.
5. `git push origin main` também (o commit novo precisa estar no origin).

## Proibido

- `--force` em branch; `--amend`; mexer em outro arquivo.
- Imprimir credencial; inventar resultado do workflow (você não tem `gh`).

## Aceite (colar saída real)

1. `git show --stat HEAD` → só `planning/frases_bemvindo.json`.
2. `git tag --points-at HEAD` → `v0.2.2`.
3. `git ls-remote origin refs/heads/main refs/tags/v0.2.2*` → main e tag no novo commit.
4. `git status --short` limpo.
5. `git log -1 --format="%an <%ae>"` → `OPENCODE-P12 <p12@2gestor.local>`.

## Contrato de retorno

```
RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo
```
