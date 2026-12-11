# T-P12-003a · Updater apontando para a repo pública de releases (0.2.3)

## APROVADO — 2026-12-11 09:47, com três decisões

1. **`tag_name`/dispatch:** adicione `if: startsWith(github.ref, 'refs/tags/v')` no **job**
   `windows-release`. Assim um `workflow_dispatch` num branch não cria release "main" na
   repo pública. Mantenha o `workflow_dispatch` (é inofensivo com o gate).
2. **`env` no job:** aprovado como você propôs — o secret fica no env de todos os steps do
   job; nenhum outro o consome e o runner é efêmero.
3. **Tag na repo pública aponta para o commit do README**, não para o build. Aceito e
   registrado: a repo pública é só de artefatos. Não invente commit espelho.

## Aceite 1 corrigido

Antes de a release pública existir, rode
`cargo test --locked update_publico -- --ignored` e **cole a falha real**, que será
`Err(...404 Not Found...)` de `fetch_latest_release` — não a asserção de tag. Não force o
teste a passar.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- `NMarlon/FileFuse` é **privado**; `GET https://api.github.com/repos/NMarlon/FileFuse/releases/latest`
  sem token devolve **404** — medido. É por isso que a atualização automática nunca abre a
  janela: `fetch_latest_release` cai em `Err` e o app mostra "Não foi possível procurar
  atualizações agora."
- A repo pública **`NMarlon/FileFuse-Releases` já existe** (criada com README) e o secret
  **`RELEASES_PAT`** já está gravado na repo privada com escopo `repo`, ao lado do
  `FILEFUSE_SIGNING_KEY`. Não mexa em secret.
- `release.yml` hoje publica no próprio repo; o passo `Verify signatures` sai **skipped**
  porque o `if: env.FILEFUSE_SIGNING_KEY != ''` olha o env do **job**, e a variável está
  definida só no `env:` do step de assinatura.
- Versão atual: `0.2.2` em `Cargo.toml`/`Cargo.lock`; release local em `releases/0.2.2/`.
- O fluxo de update funciona assim: `start_check` (24 h de intervalo ou botão manual) →
  `fetch_latest_release` → `is_newer` → `populate_update_window` (janela "Deseja atualizar?")
  → `filefuse-updater.exe` baixa o asset do executável em uso e verifica a assinatura.

## Escopo único

1. **`src/update_client.rs`** — `const REPOSITORY: &str = "FileFuse-Releases";`
   (`OWNER` continua `NMarlon`). Nada mais muda no cliente.
2. **`.github/workflows/release.yml`**:
   - mover `FILEFUSE_SIGNING_KEY: ${{ secrets.FILEFUSE_SIGNING_KEY }}` para o `env:` do
     **job** (assim o `if: env.FILEFUSE_SIGNING_KEY != ''` do `Verify signatures` passa a
     valer e o passo deixa de ser `skipped`);
   - em `Publish GitHub Release`, publicar na repo pública:
     ```yaml
     repository: NMarlon/FileFuse-Releases
     token: ${{ secrets.RELEASES_PAT }}
     target_commitish: main
     body: |
       Binários assinados do FileFuse ${{ github.ref_name }}.
       Código-fonte em repositório privado. Verifique com SHA256SUMS.txt + .sig.
     ```
     mantenha `files:` como está e **desligue** `generate_release_notes` (as notas sairiam
     do histórico da repo pública, que só tem o README).
3. **Versão 0.2.3** em `Cargo.toml`, `Cargo.lock` e no título de `DOCS/01-NOTAS-CERTIFICACAO.md`.
4. **Teste real `#[ignore]`** em `src/update_client.rs`:
   `update_publico_encontra_versao_nova` — chama `fetch_latest_release("0.2.2")` e exige
   `Ok(Some(r))` com `r.tag_name == "v0.2.3"` e os assets `filefuse.exe` e
   `filefuse-updater.exe`. (Ele só passa **depois** que a release pública existir; está
   `#[ignore]` de propósito. O gestor roda.)
5. **Pacote local `releases/0.2.3/`** no mesmo formato da 0.2.2 (pasta extraída com os 3
   exes + `README.md` + `SHA256SUMS.txt`, zip com os 5 arquivos).
6. **Commit** (`OPENCODE-P12`), **tag `v0.2.3`**, push de `main` + tag.

## Proibido

- Publicar qualquer coisa direto na repo pública (só o workflow faz isso).
- `--force`, `--amend`, mexer em secret, imprimir token.
- Tocar em `src/update_flow.rs`, `update_signature.rs`, `filefuse-updater.rs` ou nas locales.

## Aceite (colar saída real)

1. `cargo test --locked --all-targets` verde; `cargo test --locked update_publico -- --ignored`
   falha com a mensagem esperada **antes** do release (não há v0.2.3 pública) — cole a saída.
2. `cargo build --release --locked --bins` ok.
3. `git show --stat HEAD` lista só os arquivos do escopo.
4. `git tag --points-at HEAD` → `v0.2.3`.
5. `sha256sum releases/0.2.3/*.zip` e `unzip -l` do zip (5 arquivos).
6. `git ls-remote origin refs/heads/main refs/tags/v0.2.3^{}` → commit novo.

## Contrato de retorno

```
RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo
```
