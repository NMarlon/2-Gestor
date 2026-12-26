# IF-20261226-003 — Correção da ponte: chave do perfil `default` (brief)

- **order_id:** IF-20261226-003 · **Projeto:** IF
- **Origem:** DEV via MegaMan 2026-12-26 02:43 (retomada HAIFBE; prova viva do cutover oculto). Ordem 001 fechou (veredito 586) e a 002 (fumaça) falhou antes do aceite.
- **Repo do despacho:** `2-Gestor` (base no despacho). **Executor:** OpenCode (`OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261226-003`); sem push.

## PALAVRAS DO NMARLON (literal)
"Vejo que suas mensagens são /queued, tem outras formas de mandar mensagem pro Hermes, você consegue?" (2026-12-26 02:43).

Ordem do MegaMan (derivada): "3) prova viva: logon sem janela, motor ativo, heartbeat fresco, ordem despachando pela sessão viva do gestor, painel mostrando".

## Contexto já verificado (NÃO re-investigue)

- Motor ativo (pid 8752, heartbeat fresco), tarefas ocultas instaladas, `IF-20261226-002` (ordem de fumaça) registrada e **APROVADA no `motor/flow.db`** (tentativas=3), sem `despacho` no ledger.
- A cada tick o motor tenta despachar a 002 e cai antes do aceite:
  `perfil default: API_SERVER_KEY ausente (.env nao encontrado em C:\Users\Marlon\AppData\Local\hermes\profiles\default\.env)`.
- Causa: `2-Gestor/scripts/ponte_api_perfil.py` → `ler_chave_perfil(hermes_home, perfil)` monta sempre `hermes_home/profiles/<perfil>/.env`. O perfil `default` mora na raiz: `hermes_home/.env` (é de lá que `chave_mestra_gestores.py` lê a chave mestra, linha ~112, e que o `default` roda).
- Medido em 12:49Z com a chave do `.env` da raiz (sem imprimir): `GET http://127.0.0.1:8642/p/default/api/sessions?title=Gestor&limit=10` → **200** `{"object":"list","data":[],...}`; `/p/default/health` → 200. Ou seja, a rota `/p/default/` funciona; falta só a leitura da chave.
- `motor/projetos.json`: `IF → perfil: "default"`, `sessao_titulo: "Gestor"` (o motor vai criar a sessão `Gestor` persistente no perfil default no primeiro despacho).

## Escopo único

1. **`scripts/ponte_api_perfil.py`** — `ler_chave_perfil`: para `perfil == "default"`, ler `os.path.join(hermes_home, ".env")`; para os demais perfis, manter `profiles/<perfil>/.env`. Manter validações (nome válido, chave >=16 chars, erro claro mencionando o caminho certo, nunca imprimir valor), `_SEGREDOS.append`, e o resto do arquivo intocado. Atualizar o docstring do módulo (1 linha) dizendo que `default` usa `hermes_home/.env`.
2. **`scripts/testes/test_ponte_api_perfil.py`** — adicionar testes (estilo do arquivo, sem rede real, chaves falsas em dir temporário):
   - `ler_chave_perfil` com `perfil="default"` lê `<temp>/.env` e devolve a chave;
   - `perfil="alfa"` continua lendo `<temp>/profiles/alfa/.env` (e não `<temp>/.env`);
   - `default` sem `<temp>/.env` → `Erro` com mensagem que cita `<temp>/.env`.
   Importar o módulo por `importlib` a partir de `SCRIPT` (caminho já existe no teste) ou subprocesso — o que for mais simples e determinístico.
3. **Commit em 2-Gestor** como `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261226-003`, caminhos explícitos (`scripts/ponte_api_perfil.py`, `scripts/testes/test_ponte_api_perfil.py`). Sem push.

## Proibido

Tocar `2.1 - Industries Flow` ou `2.3 - Fiscal`; instalar/iniciar/parar tarefa; rodar o motor; chamar o gateway real ou `ponte_api_perfil.py` em modo despachar; copiar/alterar `API_SERVER_KEY` de qualquer perfil; criar `profiles/default`; push; `git add -A`; alterar testes existentes; imprimir segredo.

## Critério de aceite (verificável)

1. `python scripts/testes/test_ponte_api_perfil.py` → todos os testes OK (colar a linha `Ran N tests ... OK`; N = anterior + novos).
2. Snippet de prova (sem imprimir chave): em `hermes_home` temporário com `.env` contendo `API_SERVER_KEY=chave-falsa-0123456789abcdef`, `ler_chave_perfil(temp,"default")` devolve a chave; sem `.env`, levanta `Erro` citando `temp\.env` (colar saída booleana).
3. `git show --stat HEAD` = commit `OPENCODE-WORKSPACE` + trailer; `git status --short` sem sobras do escopo.

## Contrato de retorno
`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você.

Ordem: IF-20261226-003
