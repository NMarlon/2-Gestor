# Brief IF-20261223-018 — 1 tarefa nova na lista "💹 🧑🏻‍💻 Tech Finder" (MacroHard Todo HostGator)

order_id: IF-20261223-018

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- Servidor OFICIAL: WebDAV HostGator `https://techfinder.dev.br/macrohard-dav/mht`, usuário `marlon`.
- Segredos em `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\p16-hostgator-secrets.txt`
  (linhas `MHT_WEBDAV_URL`, `MHT_WEBDAV_USER`, `MHT_WEBDAV_PASS`). Leia em runtime.
  **Atenção medida pelo gestor:** o arquivo está em CRLF (`\r\n`). Ao carregar em bash, remova o
  `\r` do valor (`v="${v%$'\r'}"`), senão o login dá `AUTH_FAILED`. NUNCA imprima a senha
  (nem em log, relato, chat, brief ou commit); mascare como `<REDACTED>`.
- CLI oficial `todo` 0.4.2 já está no PATH (node do Hermes). Variáveis:
  `TODO_WEBDAV_URL`, `TODO_WEBDAV_USER`, `TODO_WEBDAV_PASSWORD`, `TODO_AGENT_ID` (use `hermes-gestor-p16`).
- O WebDAV local (127.0.0.1:8789 / Tailscale :8445) NÃO é o alvo: NÃO use, NÃO toque, NÃO leia nem escreva nele.
- Baseline medida pelo GESTOR agora (22:14 local, arquivos em
  `C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\cache\scratch\p16-ev-techfinder-video\`):
  - `todo lists --json` → **68 listas**; a lista com o nome EXATO pedido existe:
    **`list_10223478-4cda-4383-8447-9fc7d68c5700`** — nome `💹 🧑🏻‍💻 Tech Finder`
    (18 caracteres, 32 bytes UTF-8, NFC; sha256 do nome `5ae7f75bdc3823e0…`).
    Listas parecidas (NÃO são o alvo, não tocar): `🌱🎨 💹 Hobbies` (`list_321ca2e8-6c14-4864-a3f7-52c2c4a11cfe`)
    e `💹Ideias para Ganhar Pão` (`list_76962238-503f-49f1-8860-9de9183005f2`).
  - `todo tasks --list list_10223478-4cda-4383-8447-9fc7d68c5700 --json` → **44 tarefas abertas, 0 concluídas**;
    **nenhuma** com o título exato pedido (0 duplicadas). Parecidas por assunto (não são iguais, não duplicar por elas):
    `Vídeos de opinião: emprego sem feedback ao candidato`, `Implementar outras IAs de vídeo para a IA poder editar`,
    `E Encontrar IA para criação de vídeo e imagem.`, `Fazer vídeo informativo do Pathway`.
- Este PC está em sessão unattended: `execute_code` e heredoc no terminal podem estar bloqueados;
  use o terminal (bash) e arquivos em scratch para evidência.

## Escopo único

No MacroHard Todo do HostGator, via CLI oficial `todo`, adicionar **UMA** tarefa na lista
`list_10223478-4cda-4383-8447-9fc7d68c5700` com o título EXATO (235 bytes UTF-8, copie daqui byte a byte;
atenção às aspas, acentos, maiúsculas, dois-pontos e ponto-e-vírgula):

```
🎬 Vídeo de plano de fundo para o site Tech Finder: transições mostrando a IA trabalhando, meu trabalho e os projetos; saturação baixa, algumas cores, efeitos interessantes, transição suave; clipes de 5s, transição a cada 3s
```

Passos:
1. Reconfirmar o baseline: `todo lists --json` (achar a lista pelo nome EXATO, comparando caractere a
   caractere) e `todo tasks --list list_10223478-4cda-4383-8447-9fc7d68c5700 --json` (procurar tarefa
   com título IDÊNTICO ao alvo). Salvar as saídas em arquivos de evidência no scratch.
2. Se a lista exata NÃO existir: PARE, não crie lista nenhuma, reporte os nomes das listas parecidas.
3. Se já existir tarefa idêntica aberta nessa lista: NÃO crie; reporte a existente (id e título).
4. Senão, criar a tarefa com `todo add "<titulo>" --list list_10223478-4cda-4383-8447-9fc7d68c5700 --json`
   (se o CLI exigir, use `--notes` vazio ou o formato documentado do CLI; não altere o título).
5. Reler: `todo tasks --list list_10223478-4cda-4383-8447-9fc7d68c5700 --json` e confirmar 45 tarefas
   abertas (44 → 45), com a nova tarefa aberta (`completed=false`) e título idêntico ao alvo (diga o ID).
6. Contar antes/depois global: `todo tasks --json` e `todo tasks --completed --json` (tarefas) e
   `todo lists --json` (68 listas, sem lista nova).

## Proibido

- Criar lista nova, renomear/apagar/concluir/mover qualquer lista ou tarefa; tocar em qualquer outra
  lista/tarefa (incluindo `🌱🎨 💹 Hobbies` e `💹Ideias para Ganhar Pão`).
- Usar o WebDAV local.
- Expor a senha em qualquer saída/log/arquivo.
- `POST/PUT` cru no WebDAV: use a CLI oficial `todo`.
- Editar arquivos de código, docs ou `.env`. Não commitar (o commit/registro é do GESTOR-P16).
- Se o spawn de processos externos falhar (EPERM/`Acesso negado`): PARAR, registrar o erro exato e
  não alterar nada; o gestor decide o mínimo não delegável.

## Critério de aceite

- `todo tasks --list list_10223478-4cda-4383-8447-9fc7d68c5700 --json` mostra a nova tarefa com ID
  (`task_…`), `completed=false` e título lido igual ao alvo (diga ID, tamanho em bytes e sha256 do título).
- Contagens: lista 44 → 45; total de tarefas antes → depois; nenhuma tarefa preexistente perdida ou
  com conteúdo alterado.
- Segunda rodada da checagem de idempotência: 0 a criar, 1 idêntica encontrada (a criada).

## Contrato de retorno

Ao terminar, devolva um resumo com: `RESULTADO / status / arquivos_alterados / comandos_executados /
evidencia / nao_testado / riscos / proximo_passo`, incluindo: id da lista, id da tarefa criada e título
lido de volta, contagens antes/depois, 0 duplicadas, e o caminho dos arquivos de evidência no scratch.
Se falhar algo, diga exatamente o quê e com qual saída.

Ordem: IF-20261223-018
