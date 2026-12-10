# T-P12-001a · Site: endpoint público de feedback do FileFuse

## APROVADO — 2026-12-10 10:45, com estes desvios

O plano devolvido está aceito. Decidido sobre as dúvidas:

1. Corpo acima de 8 KB → **413** (além de 201/400/429/500).
2. `GET` com token → **`COUNT(*)` total** da tabela, sem janela.
3. `instalacao` que não for UUID → grava **NULL**; não rejeita.
4. **Sem `?alvo=`** no `setup.php`: bloco do filefuse em `try/catch` separado, como você desenhou.
5. **`api/config.example.php` entra no escopo** — documentar as 4 chaves novas (`ff_db_*`).
6. Rate limit: `COUNT(*)` na própria tabela, janela de 1 h, com `ip_hash()`; a corrida é aceita.
7. `docs/API-FEEDBACK.md`: retenção = **"sem expurgo automático; limpeza manual"**. Nada de prometer cron.
8. **Deploy não é desvio**: é ato do gestor depois do commit. Nesta tarefa você para no commit;
   o `AGENTS.md` não se sobrepõe ao brief aqui.
9. `catch` que devolve 201: proibido, confirmado.

## Papel

Você é o executor. Este brief é o contrato; nada fora dele. Repo:
`C:\MarlonScripts\Site TechFinder Servicos`. Um escritor por vez neste repo.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- O site é estático + PHP em `/api`; o `AGENTS.md` do repo define deploy e verificação.
- `api/bootstrap.php` lê `api/config.php`, que é **gerado pelo `scripts/deploy.py` a partir
  do `.env`** (chaves `TF_DB_*` + `TF_METRICS_TOKEN`). O `config.php` real não entra no git.
- `api/setup.php` é idempotente, protegido por `X-Token` (`TF_METRICS_TOKEN`), e carrega o
  DDL embutido. `sql/schema.sql` é referência e não sobe no deploy.
- Banco das métricas: `marlo470_techfinder`. **Não tocar nele.**
- Banco novo, já criado pelo DEV no cPanel da HostGator: `marlo470_filefuse`,
  usuário `marlo470_hermes-tf-filefuse`, host `localhost`, senha **igual** ao valor de
  `TF_DB_PASS` no `.env` deste repo.
- O app FileFuse é desktop (Rust) e vai chamar este endpoint **sem token** — usuário final
  anônimo. Token secreto no app seria extraível, então não existe.
- PHP **não** está instalado na máquina; `php -l` não é executável aqui. O aceite real é no
  servidor, depois do deploy (fora deste brief).

## Escopo único

1. **`api/feedback.php`** — `POST` público:
   - corpo JSON, limite de 8 KB (`Content-Length`); outro método → `405` com `Allow: POST, GET`.
   - campos aceitos: `instalacao` (UUID opcional), `versao` (obrigatória, ≤20),
     `sistema` (≤16), `idioma` (≤12), `categoria` (obrigatória, uma de
     `sugestao|elogio|desgosto|bug|ideias|outro`), `titulo` (1..100),
     `contato` (opcional, ≤160, precisa conter `@`), `descricao` (1..1500).
   - UTF-8 válido obrigatório; tudo passa por `tf_corta`; nada de HTML.
   - rate limit: **5 envios por hora por `ip_hash()`**; acima disso `429`.
   - respostas: `201 {"ok":true}`; `400 {"ok":false}`; `429 {"ok":false}`; `500 {"ok":false}`.
     Nenhum detalhe de erro vai ao cliente; `error_log` só no servidor.
   - `GET` com `X-Token` válido → `{"ok":true,"linhas":N}` (contagem para verificação);
     `GET` sem token → `404` via `tf_exige_token()`.
2. **`api/bootstrap.php`** — `tf_db_feedback()`: conexão PDO com o banco novo, lendo
   `ff_db_host|ff_db_nome|ff_db_usuario|ff_db_senha` de `config.php`. Não alterar `tf_db()`.
3. **`api/setup.php`** — estender para criar a tabela `feedback` **no banco novo**,
   idempotente, com o DDL embutido (padrão da casa). O DDL também vai em
   **`sql/filefuse-feedback.sql`** (referência, não sobe no deploy):

   ```sql
   CREATE TABLE IF NOT EXISTS feedback (
     id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
     criado_em DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
     instalacao CHAR(36) NULL,
     versao VARCHAR(20) NOT NULL,
     sistema VARCHAR(16) NULL,
     idioma VARCHAR(12) NULL,
     categoria VARCHAR(16) NOT NULL,
     titulo VARCHAR(100) NOT NULL,
     contato VARCHAR(160) NULL,
     descricao TEXT NOT NULL,
     ip_hash CHAR(32) NULL,
     INDEX idx_criado (criado_em),
     INDEX idx_categoria (categoria)
   ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
   ```
4. **`scripts/deploy.py`** — acrescentar `ff_db_host|ff_db_nome|ff_db_usuario|ff_db_senha`
   ao `config.php` gerado, com a mesma validação de chaves faltantes que já existe
   (abortar antes de enviar, com mensagem clara, se faltar).
5. **`.env` (local, gitignored)** — acrescentar:
   ```
   TF_FF_DB_HOST=localhost
   TF_FF_DB_NAME=marlo470_filefuse
   TF_FF_DB_USER=marlo470_hermes-tf-filefuse
   TF_FF_DB_PASS=<copie o valor de TF_DB_PASS, sem imprimir e sem ecoar>
   ```
   Não reescrever o arquivo inteiro; acrescentar no fim. **Nunca** imprimir, logar ou
   commitar o conteúdo.
6. **`docs/API-FEEDBACK.md`** — contrato do endpoint: método, campos, códigos, rate limit,
   retenção e como consultar as linhas.

## Proibido

- Tocar em `collect.php`, `status.php`, `cron.php`, `api/lib/*`, `painel/`, páginas
  públicas, CSS/JS, imagens.
- Usar ou migrar o banco `marlo470_techfinder`.
- Imprimir `.env`, senha ou token em qualquer saída, log ou commit.
- Deploy nesta etapa (`--upload`). Termina no commit.
- `git add -A`/`git add .`. Só caminho explícito.

## Aceite (verificável)

1. `python scripts/deploy.py --dry-run` lista os arquivos novos e termina sem conectar.
2. `git diff --stat` do commit contém **apenas**: `api/feedback.php`, `api/bootstrap.php`,
   `api/setup.php`, `api/config.example.php`, `scripts/deploy.py`, `sql/filefuse-feedback.sql`,
   `docs/API-FEEDBACK.md`.
3. `git log -1 --format="%an <%ae>"` → `OPENCODE-P12 <p12@2gestor.local>`.
4. `git status --short` depois do commit não mostra arquivo do escopo pendente.
5. `grep -c "marlo470_filefuse" .env` → 1; o valor de `TF_FF_DB_PASS` **não** aparece em
   `git show --stat` nem no relatório.
6. Colar a saída real de cada comando acima no relatório. `php -l` não se aplica (PHP
   ausente); declarar isso em `nao_testado`.

## Contrato de retorno

```
RESULTADO / status / arquivos_alterados / comandos_executados / evidencia /
nao_testado / riscos / proximo_passo
```
