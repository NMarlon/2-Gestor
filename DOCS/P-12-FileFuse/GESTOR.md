# GESTOR — P-12 FileFuse (app desktop)

**Estado:** 2026-12-10 · bug do feedback diagnosticado na fonte; correção desenhada (Supabase), aguardando tabela no Supabase e liberação do DEV para o plano do OpenCode.

> Número **provisório**: este projeto não tinha caderno nem `P-XX` em `02-PROJETOS.md`.
> P-12 é o primeiro livre depois de P-11. O Gerente confirma na próxima auditoria.

## Objetivo do DEV (10/12, palavras dele)

> "Tem um bug no feedback que ele não está enviando feedback. Eu quero que você dê uma
> olhada nisso. No File Fuse."

Comportamento observado por ele: *"Eu clico em enviar e não faz nada."*

## Papel e limites

Sessão declarada **GESTOR** pelo Marlon em 10/12. Repo do projeto:
`C:\MarlonScripts\FileFuse` (Rust + Slint). Escrita é do OpenCode; este caderno e os
briefs são a entrega do gestor.

## Diagnóstico verificado (não re-investigar)

O envio de feedback do app passa por `src/feedback.rs::submit()` e depende de
`telegram_config.json` (token do bot + chat_id) **ou** das variáveis
`FILEFUSE_TELEGRAM_BOT_TOKEN` / `FILEFUSE_TELEGRAM_CHAT_ID`. Medido em 10/12:

| Verificação | Resultado |
|---|---|
| `telegram_config.json` em `%APPDATA%\FileFuse` | **não existe** |
| `telegram_config.json` ao lado do exe e no cwd do repo | **não existe** |
| Env vars `FILEFUSE_TELEGRAM_*` no ambiente | **nenhuma** |
| Conteúdo do zip publicado `releases/0.2.1/FileFuse-v0.2.1-windows-x64.zip` | 5 arquivos (`filefuse.exe`, `filefuse-runner.exe`, `filefuse-updater.exe`, `README.md`, `SHA256SUMS.txt`), **sem** config |
| Binário instalado | `filefuse.exe` de 24/09 16:41, 22.784.512 B — o zip é de `f08c5ae` (v0.2.1); o FeedbackView single-window entrou em `53a5b24` (27/08) e está nele |
| `src/feedback.rs` | última alteração `2b6b610` (25/08); `telegram_config()` em `:76-90`, falha **antes de qualquer HTTP** |

Consequência: sem credencial, `submit()` devolve
`t!("feedback.error_telegram_build")` = *"Não foi possível preparar o envio ao Telegram."*
e nada é enviado — determinístico, em qualquer instalação.

O próprio repo já declara o defeito: `DOCS/01-NOTAS-CERTIFICACAO.md` —
*"'Enviar feedback' usa um token que não acompanha o pacote e vai falhar"*.

**Segundo defeito (explica o "não faz nada"):** ao falhar, o handler em `src/main.rs:1680-1684`
mostra `format!("{}: {error}", t!("feedback.return_error"))`, e `feedback.return_error`
(pt-BR, linha 239) é *"Não foi possível retornar ao aplicativo principal."* — mensagem
sem relação com o envio, renderizada em `Theme.success` (verde, `ui/appwindow.slint`).
O usuário lê como "nada aconteceu".

Caminho que funciona hoje: "Enviar por e-mail" (mailto para
`techfinder.solutions@gmail.com`), dependente de cliente de e-mail no PC.

## Decisão do DEV (10/12)

Destino do feedback: **Supabase** — tabela nova `filefuse_Feedback`, mesma chave
publishable que a telemetria já usa (`src/analytics.rs:14`). Leitura pelo dashboard.

## Plano da T-P12-001

1. **DEV (manual):** colar o SQL da tabela `filefuse_Feedback` (colunas espelhando o
   troubleshooting + `category`, `title`, `sender_email`, `description`) e a policy de
   INSERT-only no SQL Editor do projeto Supabase `xjleifsdjbccepfljhbn`.
2. **OpenCode:** trocar o transporte em `src/feedback.rs` — Telegram → Supabase, mesma
   chave e headers do analytics; `user_id_uuidv4` do `user_identity`; `app_version` do
   `CARGO_PKG_VERSION`; `locale`/`os` do próprio app. Remover o código do Telegram.
3. **OpenCode:** corrigir a mensagem de status — chave nova `feedback.error_send` nos
   locales (18 arquivos), falha em cor de erro, sucesso em verde.
4. **OpenCode:** atualizar `DOCS/01-NOTAS-CERTIFICACAO.md`, `README.md` e `PENDENCIAS.md`
   (o feedback deixa de depender de token).
5. **Aceite:** `cargo test` verde; `POST` real devolve HTTP 201; grep sem
   `telegram_config` no `src/`; mensagem de falha legível; commit no repo do projeto.
6. **Fora de escopo:** publicar release, mudar a Store, mexer na telemetria.

## Riscos

- **Spam na tabela:** chave publishable é pública por desenho; a policy de INSERT-only
  impede leitura, não impede POST em massa. Aceitável para o volume do app; se crescer,
  rate limit no cliente ou endpoint com token.
- **Sem fila offline:** feedback perdido se a rede cair. Registrado como próximo passo,
  não entra nesta tarefa.
- **A build instalada em casa é a 0.2.1 (24/09).** Qualquer teste do executável novo exige
  `cargo build --release` e rodar o binário do `target/`.

## Perguntas abertas

- **Q-050 (DEV):** o Marlon tem acesso ao SQL Editor do Supabase
  `xjleifsdjbccepfljhbn`? Sem isso a tabela não existe e o passo 1 trava.
- Publicar release nova (0.3.0) e atualizar o site: decidir depois do aceite, é ato do DEV.
