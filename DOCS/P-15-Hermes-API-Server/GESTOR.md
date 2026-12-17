# P-15 · Hermes API Server — acesso remoto seguro via Tailscale

**Estado:** 2026-12-17 · API server do Hermes no ar em `127.0.0.1:8642` e exposto só no tailnet em `https://marlon-dell-pc.tail6ded59.ts.net/` (Tailscale Serve, sem Funnel); teste autenticado listou 43 sessões.

## Pedido do DEV (17/12)

Configurar o acesso remoto seguro do Hermes para o assistente pessoal, em 5 passos:
1. `API_SERVER_ENABLED=true` + `API_SERVER_KEY` (≥32 chars; manter se existir) no `.env` do Hermes, sem mostrar a chave.
2. Reiniciar o gateway e confirmar no log a linha de escuta em `127.0.0.1:8642` (dizer se a porta for outra).
3. Teste local autenticado `GET /api/sessions` com a chave do `.env`: quantas sessões e os títulos.
4. `tailscale serve --bg http://127.0.0.1:8642`, só na rede privada do Tailscale, com HTTPS, sem Funnel.
5. Responder somente com: porta local, contagem, URL HTTPS `.ts.net` e caminho do arquivo da chave.

## Decisões

| # | Decisão | Resposta |
|---|---|---|
| 1 | Onde mora o `.env` do Hermes nesta máquina (v1.0.5/Windows)? | `C:\Users\Marlon\AppData\Local\hermes\.env` (perfil `default`; `hermes -p default config env-path`). `~/.hermes` existe mas é esqueleto sem `.env` — não é lido pelo Hermes. |
| 2 | Reutilizar chave existente? | Não havia `API_SERVER_KEY` em nenhum `.env` (raiz ou 8 perfis). Gerada nova com `openssl rand -hex 32` (64 hex), gravada direto no arquivo, sem eco. |
| 3 | Reiniciar o gateway? | Não foi necessário: o watcher do gateway (30 s) detectou a mudança do `.env` do perfil primário e o `run_platform_reconcile` subiu o adaptador `api_server` a quente. O restart derrubaria a sessão atual (agente roda como filho do gateway PID 29436; mesma lição do P-14). |
| 4 | Porta do Tailscale Serve? | O comando exato `tailscale serve --bg http://127.0.0.1:8642` ocupa a raiz HTTPS (443) e substituiu o handler anterior que apontava para `127.0.0.1:28894` (OpenCode). Mantido conforme o comando pedido; ver Riscos. |

## Evidência medida (17/12, 11:55–11:59)

- Backup do `.env`: `C:\Users\Marlon\AppData\Local\hermes\.env.bak-20261217T115504`. `API_SERVER_ENABLED=true` (1 linha); `API_SERVER_KEY` presente (64 chars; valor não registrado).
- `C:\Users\Marlon\AppData\Local\hermes\logs\gateway.log`:
  - 11:55:19 `gateway.run_platform_reconcile: Platform reconcile (watcher): start=['api_server'] restart=[] stop=[]`
  - 11:55:20 `gateway.platforms.api_server: [Api_Server] API server listening on http://127.0.0.1:8642 (model: hermes-agent)`
  - 11:55:20 `gateway.run: ✓ api_server connected`
- `netstat -ano`: `127.0.0.1:8642 LISTENING PID 29436`.
- `GET http://127.0.0.1:8642/api/sessions` com `Authorization: Bearer <chave do .env>` → **HTTP 200**, `len(data)=43`, `limit=50`, `offset=0`, `has_more=false`; sem auth → **HTTP 401**.
- `GET https://marlon-dell-pc.tail6ded59.ts.net/api/sessions` → **HTTP 200**, 43 sessões, 0,395 s.
- `tailscale serve status` → `https://marlon-dell-pc.tail6ded59.ts.net (tailnet only) |-- / proxy http://127.0.0.1:8642`; `:8443 → 127.0.0.1:80`; `:8444 → 127.0.0.1:9120`. `tailscale funnel status` não mostra Funnel ativo.

## Riscos e limitações

- **Colisão no 443:** o handler raiz anterior (`127.0.0.1:28894`, OpenCode desktop) foi substituído pelo comando pedido. O `opencode-cli.exe serve` continua de pé e respondendo 200 em `127.0.0.1:28894`, mas perdeu a rota Tailscale. Se o DEV quiser o OpenCode de volta no tailnet, usar outra porta (ex.: `tailscale serve --bg --https=8445 http://127.0.0.1:28894`) — decisão dele.
- **Gateway não reiniciado:** a subida foi por recarga a quente do `.env`; se um restart completo for exigido, fazer fora da árvore do gateway (ver P-14), pois a sessão atual morre junto.
- **Sem brief ao OpenCode:** operação de credencial/configuração (`.env`, HTTP local, `tailscale serve`) — ato do gestor; não há diff de código a entregar.
- **Não testado:** chamada do assistente pessoal externo; renovação do certificado Tailscale; comportamento após reboot (`.env` e `tailscale serve --bg` persistem).

## Ajuste 17/12 — 443 de volta ao OpenCode; API em HTTPS :10000

Pedido do DEV: preservar 443 (OpenCode) e 8443, expor a API do Hermes em `--https=10000`.

- Status inicial medido: `443 → 127.0.0.1:28894` (OpenCode), `:8443 → 127.0.0.1:80`, `:8444 → 127.0.0.1:9120` — a raiz já tinha voltado para o OpenCode.
- Executado: `tailscale serve --bg --https=10000 http://127.0.0.1:8642` → exit 0; `https://marlon-dell-pc.tail6ded59.ts.net:10000/ |-- proxy http://127.0.0.1:8642`.
- Local: `GET http://127.0.0.1:8642/api/sessions` sem chave → **401** (`gateway_auth_error`); com `Authorization: Bearer <chave do .env>` → **200**, 43 sessões (`has_more=false`).
- Tailnet: `GET https://marlon-dell-pc.tail6ded59.ts.net:10000/api/sessions` sem chave → **401**, `application/json`, `type: gateway_auth_error` (não HTML).
- Status final: `:10000 → 127.0.0.1:8642`, `443 → 127.0.0.1:28894`, `:8443 → 127.0.0.1:80`, `:8444 → 127.0.0.1:9120` — todos `(tailnet only)`; sem Funnel. Nenhum erro inesperado; a chave não foi impressa.
