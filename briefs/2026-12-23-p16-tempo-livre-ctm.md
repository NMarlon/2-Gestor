# Brief IF-20261223-012 — lista "⏳ Tempo livre do CTM" e 2 tarefas no MacroHard Todo (HostGator)

order_id: IF-20261223-012

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- Servidor OFICIAL: WebDAV HostGator `https://techfinder.dev.br/macrohard-dav/mht`, usuário `marlon`.
- A senha está em `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\p16-hostgator-secrets.txt`
  (chaves `MHT_WEBDAV_URL`, `MHT_WEBDAV_USER`, `MHT_WEBDAV_PASS`). Leia em runtime.
  NUNCA imprima a senha (nem em log, relato, chat ou commit).
- A CLI oficial `todo` 0.4.2 está no PATH (node do Hermes). Ela usa as variáveis
  `TODO_WEBDAV_URL`, `TODO_WEBDAV_USER`, `TODO_WEBDAV_PASSWORD` e opcionalmente `TODO_AGENT_ID`.
- O WebDAV local (127.0.0.1:8789 / Tailscale :8445) está ENCERRADO por ordem do NMarlon:
  NÃO use, NÃO toque, NÃO leia nem escreva nele.
- Este PC está em sessão unattended: `execute_code` e heredoc no terminal são bloqueados;
  escreva scripts com a ferramenta de escrita de arquivo e rode `python <script>.py`.
- Baseline reconferido pelo gestor agora: ler o estado com
  `todo lists --json` e `todo tasks --json` (+ `--completed`) ANTES de qualquer escrita
  e salvar as saídas em arquivos no scratch.

## Escopo único

No MacroHard Todo do HostGator, via CLI oficial `todo`:

1. Criar uma lista nova com o nome EXATO: `⏳ Tempo livre do CTM`
   (emoji, espaço, acentuação; nenhum caractere a mais nem a menos).
2. Adicionar nela EXATAMENTE estas duas tarefas, com os títulos LITERAIS:

   a) `🎁 Fazer presentinho para a supervisora (juntar: José R. Oliveira, Henrique Berman, Arthur Moraes, Irmã Farah, Henrique Zennaro, Lívia Alves, Jaymille Dourado, Luan Calado, João Pedro Brito, Ana Cláudia Álvares, Yasmin Messias)`

   b) `📧 Mandar e-mail para os missionários do Distrito 44A POR3 (agendado p/ segunda 28/12 às 8h)`

3. Reler do servidor (CLI) a lista e as duas tarefas e guardar a saída (IDs + títulos).

## Idempotência

- Antes de criar, procure no HostGator a lista com o nome exato e, nela, as tarefas por
  título exato. Se já existirem (ex.: ordem duplicada), NÃO crie de novo: só verifique e
  relate o que achou.
- Se houver lista com nome parecido mas diferente (ex.: sem o emoji), NÃO reaproveite e
  NÃO renomeie: crie a lista com o nome exato pedido e cite a parecida no relato.

## Proibido

- Tocar em qualquer outra lista ou tarefa (nada de renomear, concluir, apagar, mover).
- Usar o WebDAV local.
- Expor a senha em qualquer saída.
- `POST/PUT` cru no WebDAV: use a CLI oficial.
- `git add -A`, `commit -a`, `--amend`, `rebase`, `push --force`.

## Critério de aceite

- `todo lists --json` mostra a lista com o nome byte a byte igual ao pedido (diga o ID e o sha256/tamanho do nome).
- `todo tasks --list <id> --json` mostra exatamente 2 tarefas, com os títulos exatos
  (diga os IDs).
- Contagens antes/depois (listas e tarefas) e nenhuma tarefa preexistente perdida/alterada.
- Segunda rodada da checagem de idempotência: 0 a criar.

## Contrato de retorno

Ao terminar, devolva um resumo com: lista (ID, título lido), tarefas (IDs e títulos lidos),
contagens antes/depois, o que foi testado e o que não foi, riscos, e o caminho dos arquivos
de evidência no scratch. Se falhar algo, diga exatamente o quê e com qual saída.

Ordem: IF-20261223-012
