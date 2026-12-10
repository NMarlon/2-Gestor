# PLAN MODE — T-P12-002a · release 0.2.2 (não escrever arquivos)

Leia `C:\MarlonScripts\2-Gestor\briefs\2026-12-10-p12-t002a-release.md`,
`Cargo.toml`, `.github/workflows/release.yml` e `src/bin/filefuse-signer.rs`.

**Não edite nada. Não rode git push. Não crie tag.** Devolva em ≤ 12 linhas:

1. O bump de versão: onde mais `0.2.1` aparece e precisa mudar (fora `Cargo.toml`/`Cargo.lock`).
2. O teste de UI: `slint::testing` existe na 1.17? Se sim, o esqueleto que você vai usar;
   se não, qual caminho prova o binding `<=>` sem rede.
3. O pacote `releases/0.2.2/`: ordem exata (build → zip → SHA) e como o zip será montado
   no Windows.
4. Push: como você vai usar o helper `wincred` sem imprimir credencial.
5. O que você **não** consegue verificar (secret do Actions, Release no GitHub) e como
   vai declarar.
6. Contradições do brief (se nenhuma, "nada") e dúvidas que mudam o resultado.

Depois pare e aguarde aprovação.
