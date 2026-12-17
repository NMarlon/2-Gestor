# Relatório — P-15 · ajuste do Tailscale Serve (API em HTTPS :10000) — 2026-12-17

Projeto / Frente: P-15 Hermes API Server (T-P15-002)
Status: CONCLUIDO
Resumo executivo: 443 (OpenCode `127.0.0.1:28894`) e 8443 (`127.0.0.1:80`) estavam como esperado e não foram tocados; adicionado `tailscale serve --bg --https=10000 http://127.0.0.1:8642` (exit 0). Verificações: `GET http://127.0.0.1:8642/api/sessions` sem chave → 401 `gateway_auth_error`; com `Authorization: Bearer <API_SERVER_KEY do .env>` → 200, 43 sessões (`has_more=false`); `GET https://marlon-dell-pc.tail6ded59.ts.net:10000/api/sessions` sem chave → 401 `application/json` com `type: gateway_auth_error` (não HTML). Status final com 4 rotas, todas `(tailnet only)`; sem Funnel.
Limitações / Entraves / Pontos de atenção: nenhum erro inesperado. A chave não foi impressa nem registrada; só foi lida do `C:\Users\Marlon\AppData\Local\hermes\.env` para montar o header. A API do Hermes segue também acessível localmente em `127.0.0.1:8642`.
Próximo passo: nenhum. A rota `:10000` é a URL a configurar no outro assistente (`https://marlon-dell-pc.tail6ded59.ts.net:10000`).
Onde está registrado: `DOCS/P-15-Hermes-API-Server/GESTOR.md` (seção "Ajuste 17/12"); `DOCS/04-TAREFAS.md` T-P15-002.

## Evidência (comandos)

- `tailscale serve status` inicial: `https://marlon-dell-pc.tail6ded59.ts.net (tailnet only) |-- / proxy http://127.0.0.1:28894`; `:8443 → 127.0.0.1:80`; `:8444 → 127.0.0.1:9120`.
- `tailscale serve --bg --https=10000 http://127.0.0.1:8642` → exit 0; saída `https://marlon-dell-pc.tail6ded59.ts.net:10000/ |-- proxy http://127.0.0.1:8642`.
- `curl` local sem chave → `HTTP 401 ct=application/json`; corpo `{"error": {"message": "Invalid gateway API key (API_SERVER_KEY)", "type": "gateway_auth_error", "code": "gateway_auth_failed"}}`.
- `curl` local com Bearer (chave lida do `.env`, não impressa) → `HTTP 200 ct=application/json; charset=utf-8`; 43 sessões, `has_more: false`.
- `curl https://marlon-dell-pc.tail6ded59.ts.net:10000/api/sessions` sem chave → `HTTP 401 ct=application/json; charset=utf-8`; mesmo corpo `gateway_auth_error` (1 ocorrência, não HTML).
- `tailscale serve status` final: `:10000 → 127.0.0.1:8642`, `443 → 127.0.0.1:28894`, `:8443 → 127.0.0.1:80`, `:8444 → 127.0.0.1:9120` — todos `(tailnet only)`. `tailscale funnel status` idem, sem Funnel.
