# IF-20261228-004 — adendo do veredito: 808 grave (F3/F11 falsos de origem) -> exceção -> 814 sem_achado

- **order_id:** IF-20261228-004 · **Projeto:** IF · repos: `80 - CTM` (9cce9d4), repo arquivado (5647e54), `2-Gestor` (cf69e3a, d55acfd), `2.1` (2362f06). 
- **Veredito final:** seq 814 · `sem_achado` · `pausa=false` · hash `1ff7d1b8a1aa684886ee843da218b8fe6e6b52aed2c0357b45cf6ddbc0645b83` · `excecoes_aplicadas: 1` (F3) · `nao_verificado`: F11 (2.3 sem remoto) · relatório `C:\MarlonScripts\2.3 - Fiscal\relatorios\2026-12-28T130020Z-IF-20261228-004.md`.
- **1º fechamento** (12:59:33Z) → veredito seq 808 `grave` `pausa=true` (hash d1141bc4…), achados:
  - **F3 grave (reincidência)**: brief 12:54:12Z "depois do primeiro commit 12:47:49Z (2362f06)" — falso de origem: 2362f06 é o commit do VIGIA que acrescentou as pos 29–31 em `fila-pendente.json` e disparou a ponte (ordem criada 12:46:32Z, despachada 12:46:38Z), não é execução da 004. O brief (12:54:12Z) veio antes de todo commit de execução (9cce9d4 80-CTM etc.).
  - **F11 grave (reincidência)**: 2-Gestor com 1 commit local à frente (d55acfd, o commit do relato feito depois do push anterior) sem `falha_push` da 004.
- **Correção:** `push` da 2-Gestor (`cf69e3a..d55acfd` → 0/0; F11 sem objeto); `excecao --regra F3 --escopo IF-20261228-004` (seq 810; motivo: falso positivo de origem, precedente 017/018); `retomar --projeto IF` (seq 811); `fechar` de novo (812/813) → **814 sem_achado pausa=false**.

## Fechamento e sequência

- `fila_livre` no fechamento → motor despachou **IF-20261228-005** (seq 807, 12:59:40Z; `em_execucao=['IF-20261228-005']`) e a ponte registrou **IF-20261228-006** (seq 809, 12:59:44Z, `[fila:icone-site-tech-finder]`, fila aprovada aguardando a vez). `pausa=false`.
- Pendência do NMarlon (ACL): tarefa `\OpenCode Mobile - Iniciar` — `schtasks /Delete /F` deu `Acesso negado` (Marlon=Read; Administradores=Write; não elevado). Comando: `schtasks /Delete /TN "OpenCode Mobile - Iniciar" /F` (admin) ou `Disable-ScheduledTask -TaskName 'OpenCode Mobile - Iniciar'`.
- Continua de pé (deliberado): `opencode-cli.exe serve --service` pid 23284 — serviço geral do OpenCode desktop/CLI, não só do mobile.

Ordem: IF-20261228-004
