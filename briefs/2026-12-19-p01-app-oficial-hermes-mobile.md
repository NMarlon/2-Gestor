# Brief 2026-12-19 — P-01: registrar app oficial Hermes Mobile (docs + commit)

## RESULTADO ESPERADO

Registrar nas docs do P-01 que o app oficial Android Hermes Mobile (Nous Research)
foi configurado em 19/12/2026 para conectar pelo Tailscale em `:8444`, login
`admin`, senha fora do git em `C:\Users\Marlon\hermes-mobile-acesso.txt`, e que o
projeto foi reativado só para este ajuste e volta à manutenção. Fazer os commits
nos dois repos e devolver os hashes. **Só documentação; nenhuma configuração.**

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- O Gerente já configurou o login direto na sessão Hermes: `dashboard.basic_auth`
  do perfil default tem username `admin`, hash scrypt e secret (via
  `hermes -p default webapp password --username admin --password-stdin`).
- A senha forte está em `C:\Users\Marlon\hermes-mobile-acesso.txt` (texto puro,
  fora de repo git). **NÃO abra, não leia, não copie esse arquivo** — a senha não
  pode passar pelo OpenCode. Nas docs entra apenas o caminho.
- URL do webapp: `https://marlon-dell-pc.tail6ded59.ts.net:8444`.
- Repo 1: `C:\MarlonScripts\2-Gestor` (ficha do P-01 em `DOCS/02-PROJETOS.md`).
  HEAD atual `ca57d23`; há `cache/scratch/` e este brief como untracked — não tocar.
- Repo 2: `C:\MarlonScripts\1-Mini-Projetos` (docs do projeto em
  `Hermes-Mobile/DOCS/`). HEAD atual `bc974fd`; há untracked antigos de outros
  projetos (`Pathway/`, `Reconhecedor de Rostos de  Imagens/`, `Vision Board/`) —
  não tocar.
- Nenhum dos dois repos tem alteração rastreada pendente nas nossas docs.

## EDIÇÕES (exatas, preservar UTF-8 e o resto dos arquivos)

### 1. `C:\MarlonScripts\2-Gestor\DOCS\02-PROJETOS.md` (ficha P-01)

No bloco `## P-01 · Hermes-Mobile`, inserir entre o parágrafo que termina em
`(`Q-049`).` e a linha em branco antes da tabela `| Campo | Valor |`:

```
> **Ajuste do GERENTE · 2026-12-19:** app oficial Android Hermes Mobile (Nous
> Research) configurado para conectar via Tailscale em
> `https://marlon-dell-pc.tail6ded59.ts.net:8444` (Direct, Method=Password, username
> `admin`; hash scrypt em `dashboard.basic_auth` do perfil default). Senha forte fora
> do git em `C:\Users\Marlon\hermes-mobile-acesso.txt`. Projeto reativado só para
> este ajuste e de volta à manutenção.
```

Na tabela do P-01, trocar a linha do Estado:

de:
`| Estado | 🔵 **Encerrado, em manutenção** (arquivado por decisão do Marlon em 2026-11-20) |`
para:
`| Estado | 🔵 **Encerrado, em manutenção** (arquivado por decisão do Marlon em 2026-11-20; reativado só para o ajuste do app oficial em 2026-12-19 e de volta à manutenção) |`

Não alterar mais nada na ficha.

### 2. `C:\MarlonScripts\1-Mini-Projetos\Hermes-Mobile\DOCS\GESTOR\GESTOR.md`

Trocar as linhas 3-4:

```
**Estado:** 2026-12-08 · **B aplicado** — STT local nos dois perfis, motor testado no PC.
GPT-Live segue bloqueado na chave OpenAI (Q-049). Docs do P-01 atualizados.
```

por:

```
**Estado:** 2026-12-19 · **em manutenção** — app oficial Android Hermes Mobile (Nous
Research) configurado em `https://marlon-dell-pc.tail6ded59.ts.net:8444` (Direct,
Method=Password, username `admin`; senha fora do git em
`C:\Users\Marlon\hermes-mobile-acesso.txt`); projeto reativado só para este ajuste e
de volta à manutenção. Antes (08/12): **B aplicado** — STT local nos dois perfis,
motor testado no PC; GPT-Live segue bloqueado na chave OpenAI (Q-049).
```

E acrescentar ao final do arquivo a seção:

```

## Ajuste 2026-12-19 — app oficial Hermes Mobile (login por senha)

- App oficial Android Hermes Mobile (Nous Research) conectado ao Hermes do PC via
  Tailscale em `https://marlon-dell-pc.tail6ded59.ts.net:8444`, Direct, Method=Password,
  username `admin`.
- Login gravado em `dashboard.basic_auth` do perfil default (username `admin`, hash
  scrypt e secret de assinatura), via `hermes -p default webapp password --username
  admin --password-stdin`; gateway reiniciado para aplicar.
- Senha forte fora do git em `C:\Users\Marlon\hermes-mobile-acesso.txt` (não entra em
  doc, chat nem commit).
- Projeto reativado só para este ajuste e de volta à manutenção.
```

### 3. `C:\MarlonScripts\1-Mini-Projetos\Hermes-Mobile\DOCS\07-APPS-MOBILE.md`

Trocar a linha 3 `Última atualização: **2026-11-24**` por
`Última atualização: **2026-12-19**`

Na seção `## 3. Webapp oficial (habilitado em :8444)`, logo depois da linha
`- **URL:** https://marlon-dell-pc.tail6ded59.ts.net:8444`, inserir:

```
- **Login (app oficial Hermes Mobile, 2026-12-19):** Direct, Method=Password, username `admin`; senha forte fora do git em `C:\Users\Marlon\hermes-mobile-acesso.txt`.
```

## COMMITS (obrigatórios, sem push)

1. Repo `1-Mini-Projetos` (só os 2 docs do Hermes-Mobile):

```
git -C "C:/MarlonScripts/1-Mini-Projetos" add -- "Hermes-Mobile/DOCS/GESTOR/GESTOR.md" "Hermes-Mobile/DOCS/07-APPS-MOBILE.md"
git -C "C:/MarlonScripts/1-Mini-Projetos" -c user.name="OPENCODE-P01" -c user.email="p01@2gestor.local" commit -m "P-01: app oficial Hermes Mobile configurado em :8444 (docs)" -m "Ordem: sem order_id (ordem direta DEV via MegaMan 2026-12-19)"
```

2. Repo `2-Gestor` (só `DOCS/02-PROJETOS.md`; usar o script de commit do workspace):

```
cd "C:/MarlonScripts/2-Gestor" && bash scripts/commit-agent.sh OPENCODE-WORKSPACE -m "P-01: ficha registra app oficial Hermes Mobile configurado em :8444" -m "Ordem: sem order_id (ordem direta DEV via MegaMan 2026-12-19)" -- "DOCS/02-PROJETOS.md"
```

Se o `commit-agent.sh` ou o hook recusar, **pare e reporte**; não use `--amend`,
`--force`, `git add -A` nem `git add .`.

## PROIBIDO

- Abrir/ler `C:\Users\Marlon\hermes-mobile-acesso.txt` ou citar a senha.
- Rodar `hermes` (config, password, gateway), mexer em `.env`, `config.yaml`,
  Tailscale Serve, Mono Hermes, OpenCode ou qualquer serviço.
- Editar arquivo fora dos 3 docs citados.
- `push` em qualquer repo.
- `git add -A`, `git add .`, `commit -a`, `--amend`, `--force`.

## ACEITE

- Só os 3 docs mudam; `git status --short` dos dois repos sem arquivo nosso fora
  dos commits (untracked pré-existentes e `cache/scratch/` podem aparecer).
- Dois commits, um por repo; `OpenCode` devolve os hashes completos, `git show
  --stat --oneline` de cada um e o `git status --short` dos dois repos.
- Nenhuma senha em diff, doc, log ou retorno.

## RETORNO

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo`
