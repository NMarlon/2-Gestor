# Plano — ver as sessões dos gestores no app e falar direto com eles

> **Nota (19/12/2026):** plano histórico (26/11), não aprovado. A reescrita `Dos GERENTES.md`
> (19/12) define o Gerente como roteador, cobrador e escalador: não mede, não absolve e não
> mantém mapa geral. O item 3 da Fase 3 ("o que continua passando por mim") está superado.

**Data:** 26/11/2026 · **Autor:** GERENTE · **Status:** **aguardando aprovação do Marlon**
**Nada foi executado.** Este documento é o plano; a execução só começa com o "pode".

## O problema

O Marlon quer, na barra de sessões do app: (1) ver o que cada gestor fez, (2) clicar e conversar
direto com o gestor — sem passar pelo Gerente, porque isso custa menos token.

Hoje a lista aparece vazia nos perfis de gestor.

## Diagnóstico medido (leitura apenas)

| Campo | Sessão de gestor (`oneshot`) | Sessão do Gerente (`local`) |
|---|---|---|
| `source` | **`oneshot`** | `local` |
| `created_source` | **`oneshot`** | `desktop` |
| `title` | **`null`** | "GERENTE GERAL" |
| `runtime_revision` | 0 | 2 |
| `ended_at` | preenchido (`ws_orphan_reap`) | nulo |
| `transcript_revision` | 0 | 20 |

**Causa:** o despacho `hermes -p <perfil> -z "<missão>"` grava a sessão como `oneshot`, encerrada
(`end_reason=ws_orphan_reap`) e sem título. A lista do app mostra sessão viva, criada pelo desktop.
São **24 sessões** nesse estado, nos 4 perfis.

Não há filtro em `config.yaml` (`display:` não tem chave de sessão) — o filtro está no código do
app, que é empacotado. Não vou engenharia reversa no app; vou testar o comportamento.

## O que já funciona (e resolve metade do pedido)

O seletor de perfis no rodapé da barra (`M`, `ctm-p06`, `J`, `P`) **já permite falar direto com
um gestor**: clicar no perfil e abrir *New session* cria uma sessão `gui/local` **naquele perfil**,
que aparece na lista normalmente.

Ou seja: **para conversar direto, não é preciso mudar nada.** O que falta é só o histórico antigo
aparecer.

## Estratégia: três fases, cada uma com teste e rollback

### Fase 1 — descobrir o comando que gera sessão visível (30 min, ~30 k tokens)

**Objetivo:** achar a forma de despachar que grava `source=local` em vez de `oneshot`.

Testes, na ordem, parando no primeiro que funcionar:

1. `hermes -p ctm-p06 chat -q "responda apenas: ok" -Q`
2. `hermes -p ctm-p06 chat -q "responda apenas: ok"` (sem `-Q`)
3. `hermes -p ctm-p06 -z "..."` com as flags atuais (controle — já sabemos que dá `oneshot`)

**Como medir:** depois de cada teste, ler `select source, created_source, title, ended_at from
sessions order by last_activity_at desc limit 1` no banco do `ctm-p06`.

**Critério de sucesso:** a nova sessão tem `source=local` **e** aparece na lista do app (o Marlon
confirma olhando a tela).

**Se nenhum funcionar:** Fase 1 falha e a conversa direta passa a ser feita pelo caminho da Fase 2
(que continua valendo para o histórico) + app (para o futuro).

### Fase 2 — tornar as 24 antigas visíveis (retroativo, com backup)

**Objetivo:** aparecer o que já existe, sem inventar conteúdo.

Passos, **um perfil por vez**, começando pelo `ctm-p06`:

1. **Backup do banco:** copiar `state.db` + `-wal` + `-shm` para `backups/` com data.
2. `UPDATE sessions SET source='local', created_source='desktop', title=<resumo da 1ª mensagem>
   WHERE source='oneshot' AND profile_name='ctm-p06';`
3. Reiniciar o app (ou recarregar a lista) e **ver na tela**.
4. Se aparecer: repetir nos outros três perfis. Se não aparecer: restaurar o backup e parar.
5. Se aparecer mas sem título legível: título = data + primeira linha da missão (máx. 60 chars).

**Riscos:** (a) o schema tem `runtime_revision`, `transcript_revision` e `ended_at` que podem
fazer o app recusar a sessão; (b) escrever no banco de outro perfil com ele em uso — o certo é
fazer com o app fechado; (c) o app pode ter cache em memória.

**Rollback:** o backup do passo 1; restaurar três arquivos.

### Fase 3 — regra operacional (documentar depois que funcionar)

1. **Despacho passa a usar o comando vencedor da Fase 1** — registrado em `REGRAS.md` e na M-029,
   para que toda sessão futura de gestor nasça visível.
2. **Conversa direta:** o Marlon pode abrir sessão no perfil do gestor e falar com ele. O gestor
   continua obrigado a: atualizar `**Estado:**` no caderno, gravar relatório em `briefs/`, e
   responder no formato de cinco campos quando for entrega.
3. **O que continua passando por mim:** abertura de tarefa em projeto, medição de aceite e
   prioridade entre projetos. Conversa curta de dúvida e ajuste não precisa.

## Ganho de token esperado

| Caminho | Contexto por chamada |
|---|---|
| Marlon → Gerente → Gestor | 172 k + boot do gestor |
| **Marlon → Gestor direto** | **46–52 k** |

Falar direto com o gestor custa ~1/3 do caminho pelo Gerente, e elimina uma sessão inteira
(a minha) por pergunta.

## O que este plano NÃO faz

- Não mexe em `AGENTS.md` sem aprovação separada.
- Não altera o app nem instala nada.
- Não apaga sessão nenhuma: as 24 continuam no banco mesmo que a Fase 2 mude só dois campos.
- Não promete que a Fase 2 funciona — é justamente o teste que vai dizer.

## Custo estimado do plano

- Fase 1: ~30 k tokens (3 despachos curtos).
- Fase 2: quase zero token (SQL + reiniciar app + olhar a tela).
- Fase 3: documentação, ~10 k.

**Total: ~40 k tokens** — menos do que uma única resposta minha nesta sessão.
