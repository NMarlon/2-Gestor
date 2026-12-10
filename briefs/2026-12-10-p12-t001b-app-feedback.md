# T-P12-001b · App FileFuse: feedback pelo endpoint próprio (sai o Telegram)

## APROVADO — 2026-12-10 10:57, com estas decisões

1. São **5** chaves `error_telegram*` (inclui `feedback.error_telegram_response`): remova as cinco.
2. As 5 classes de status viram **duas** chaves de usuário:
   - `feedback.error_send` — rede, timeout, 400, 413 e 5xx ("Não foi possível enviar. Tente de novo em instantes.");
   - `feedback.error_send_rate` — 429 ("Muitos envios em pouco tempo. Tente de novo mais tarde.").
   O detalhe técnico continua indo para o `troubleshooting.record_error`, como hoje.
3. `feedback.return_error` fica como está (não é escopo).
4. Teste local de 500: assertar `is_err()` apenas, sem casar texto.

## Papel

Você é o executor. Este brief é o contrato; nada fora dele. Repo:
`C:\MarlonScripts\FileFuse` (Rust + Slint, Windows x64).

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- O endpoint **já está no ar e medido** em 10/12 pelo gestor:
  `POST https://techfinder.dev.br/api/feedback.php`
  - `201 {"ok":true}` grava; `400` campo inválido; `413` corpo > 8 KB; `429` acima de
    5 envios/hora por IP; `405` método errado; `500` falha do servidor.
  - JSON aceito: `instalacao` (UUID v4), `versao` (≤20), `sistema` (≤16), `idioma` (≤12),
    `categoria` (obrigatória: `sugestao|elogio|desgosto|bug|ideias|outro`),
    `titulo` (1..100), `contato` (opcional, ≤160, com `@`), `descricao` (1..1500).
  - `GET` só com `X-Token`; o app **não** usa GET.
- `src/feedback.rs::CATEGORIES` tem 6 chaves i18n, na ordem: suggestion, praise, dislike,
  bug, ideas, other — mapeia 1:1 na lista acima.
- `user_identity::get_or_create() -> Uuid`; `rust_i18n::locale()` devolve a locale atual;
  `env!("CARGO_PKG_VERSION")` = `0.2.1`; `std::env::consts::OS` = `windows`.
- `reqwest 0.12` com `blocking`, `json`, `rustls-tls` já é dependência (`src/analytics.rs` usa).
- `Theme.error` existe (`#FCA5A5`) em `ui/appwindow.slint`.
- `telegram_config.json` está no `.gitignore` e não existe em nenhuma máquina; o único
  rastro no repo é `telegram_config.example.json`.
- A build instalada em casa é a 0.2.1 de 24/09; o binário novo sai do `target/`, não do zip.

## Escopo único

1. **`src/feedback.rs` reescrito.** Sai o Telegram inteiro (config, env, endpoint, parse de
   resposta). Entra:
   - `submit(title, category_index, sender_email, description) -> Result<(), String>`
     com as validações atuais (título 1..100, descrição 1..1500, e-mail opcional com `@`).
   - `submit_at(endpoint, ...)` interno, para o teste local — mesmo padrão do
     `flush_phrase_at_endpoint` do `analytics.rs`.
   - POST JSON com `User-Agent: FileFuse/<versão>`, `Content-Type: application/json`,
     timeout de 20 s de conexão e 30 s total.
   - `instalacao` = `user_identity::get_or_create().hyphenated().to_string()`;
     `idioma` = `rust_i18n::locale().to_string()`; `sistema` = `std::env::consts::OS`;
     `versao` = `env!("CARGO_PKG_VERSION")`.
   - mapa de status: `201` → `Ok`; `400` → erro de dados recusados; `413` → mensagem
     grande; `429` → muitos envios; `5xx` → serviço indisponível; erro de rede/timeout →
     mensagem própria. Nenhum texto de erro do servidor é mostrado ao usuário.
   - testes: (a) as 6 categorias mapeiam para os 6 valores; (b) sucesso 201 e falha 500
     com `TcpListener` local (copiar o padrão do `analytics.rs`); (c) `#[ignore]`
     `envio_real_ao_endpoint` que chama `submit()` de verdade com
     `titulo = "[TESTE P12] app"` e espera `Ok`.
2. **`src/main.rs`** — no `on_feedback_send_clicked`, usar `feedback.error_send` na falha e
   setar `feedback-status-is-error` (`true` na falha, `false` no início do envio e no sucesso).
3. **`ui/appwindow.slint`** — no `FeedbackView`: `in-out property <bool> status-is-error: false;`
   e o `Text` de status com `color: root.status-is-error ? Theme.error : Theme.success`.
   Ligar a propriedade em `AppWindow` (`feedback-status-is-error`) ao `FeedbackView`.
   Não mexer nos `status-message` das outras views.
4. **`locales/*.yml` (18 arquivos)** — remover as cinco chaves `feedback.error_telegram*`
   (`feedback.error_telegram`, `..._network`, `..._timeout`, `..._build`, `..._response`);
   adicionar `feedback.error_send` e `feedback.error_send_rate` traduzidas em cada idioma.
   Não tocar nas outras chaves.
5. **`DOCS/01-NOTAS-CERTIFICACAO.md`** — a linha que diz que o feedback "vai falhar" passa a
   descrever o comportamento real: envia ao serviço do autor; sem internet, mostra erro.
6. **Remover `telegram_config.example.json`** do repo.

## Proibido

- Tocar em `analytics.rs`, `troubleshooting.rs`, updater, welcome, donation, temas,
  compilador, ícones.
- `git add -A` / `git add .`. Só caminho explícito.
- Commit com a identidade do Marlon. Use:
  `git -c user.name="OPENCODE-P12" -c user.email="p12@2gestor.local" commit -m "..."`.
- Publicar release, mexer no site, mudar versão no `Cargo.toml`.

## Aceite (verificável)

1. `cargo test` verde (todos os testes, não só os do feedback).
2. `cargo test envio_real_ao_endpoint -- --ignored --nocapture` → `Ok` e a linha entra no
   banco (o gestor confere a contagem depois).
3. `grep -rn "telegram" src/ ui/ | wc -l` → 0.
4. `grep -rn "error_telegram" locales/ | wc -l` → 0.
5. `cargo build --release` termina sem erro (pode demorar; colar o fim da saída).
6. `git log -1 --format="%an <%ae>"` → `OPENCODE-P12 <p12@2gestor.local>`.
7. `git show --stat HEAD` lista apenas: `src/feedback.rs`, `src/main.rs`, `ui/appwindow.slint`,
   `locales/*.yml`, `DOCS/01-NOTAS-CERTIFICACAO.md`, `telegram_config.example.json` (remoção).
8. Colar a saída real de cada comando. O que não foi testado, declarar.

## Contrato de retorno

```
RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo
```
