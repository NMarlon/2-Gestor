# PLAN MODE — T-P12-003a · updater na repo pública (não escrever arquivos)

Leia `C:\MarlonScripts\2-Gestor\briefs\2026-12-10-p12-t003a-updater-publico.md`,
`src/update_client.rs`, `src/update_flow.rs`, `src/bin/filefuse-updater.rs` e
`.github/workflows/release.yml`.

**Não edite nada. Não rode git tag/push. Devolva em ≤ 10 linhas:**

1. Com `REPOSITORY = "FileFuse-Releases"`, o que mais no cliente (URLs de asset,
   `html_url`, `select_windows_asset`) muda de comportamento — se algo muda.
2. O `softprops/action-gh-release` com `repository:` de outra repo: falta algum parâmetro
   (`target_commitish`, permissões) para a tag ser criada na repo pública?
3. O `env` no job conserta o `Verify signatures`? Algum outro passo depende dele?
4. O teste `#[ignore]` novo: como você garante que ele não depende de a release existir no
   CI (`cargo test` normal não roda ignored)?
5. O que você não consegue verificar e como declara.
6. Contradições (se nenhuma, "nada").

Depois pare.
