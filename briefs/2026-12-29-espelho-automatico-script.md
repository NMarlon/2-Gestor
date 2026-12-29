# Brief IF-20261228-010 — espelho automático (script determinístico) do pacote MegaMan

## Contexto já verificado (não re-investigue)

- Ordem `IF-20261228-010` (`[fila:espelho-automatico-script]`), aprovada pelo NMarlon em 2026-12-28 10:00-10:01: espelhar automaticamente os estados/documentos do MegaMan no PC dele com **só script determinístico** (sem IA rodando atrás, zero token depois de pronto); IA só se falhar e precisar diagnóstico.
- Já existem, conferidos: `C:\MarlonScripts\2-Gestor\scripts\espelhar-pacote-continuidade.py` (438 linhas, stdlib: baixa o pacote, confere tamanho+sha256, extrai com política NTFS, confere 154 arquivos / 19.431.352 bytes / sha256 por arquivo / MANIFESTO.md / UTF-8 / 07-avatar) e os dois pacotes espelhados em `C:\MarlonScripts\2.1 - Industries Flow\espelho-muse\` (`pacote-continuidade-megaman-2026-12-23` e `-2026-12-26`, com os zips ao lado, gitignored).
- **Fonte estável (desenho do gestor, já criada na conta GitHub do NMarlon antes deste brief):** repositório **privado** `NMarlon/MegaMan-Estado` com **GitHub Releases**: cada pacote = release com tag `pacote-AAAA-MM-DD` e dois assets: `pacote-continuidade-megaman-AAAA-MM-DD.zip` e `sha256.txt` (linha `<64 hex>  <nome do zip>`). Já existe a release `pacote-2026-12-26` com os assets do pacote atual (154 arquivos, 19.431.352 bytes descompactados; zip 18.200.389 bytes, sha256 `84da696b2a3996103158e658e0a30febe281105faa1eb845e571a4a8607ebc53`).
- **Token** (fine-grained/classic PAT de leitura do repo) fica em `C:\Users\Marlon\.config\megaman-estado\token.txt` (fora do git; NUNCA imprimir nem logar; o script só lê o arquivo). Se faltar o arquivo/config → log `sem_token`, exit 0 (não é falha ruidosa).
- O motor já despachou a ordem; bases do despacho (seq 860): 2-Gestor `1564280`, 2.1 `c8ee55b`, 2.3 `0012508`.
- Regras: nada visível (pythonw / sem console); commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261228-010` só em `C:\MarlonScripts\2-Gestor` (o OpenCode não faz push; o push é do gestor); `2.1 - Industries Flow` NÃO é tocado pelo OpenCode (só leitura do espelho).

## Escopo único

Entregar o espelho automático, 100% script stdlib (sem IA, sem chamada a LLM), em `C:\MarlonScripts\2-Gestor`:

1. `scripts\espelho_automatico.py` — CLI `--once` (padrão) com opcionais `--config <json>`, `--dry-run`:
   - Lê config `scripts\espelho-automatico.json` (sem segredo): `repositorio` = `NMarlon/MegaMan-Estado`, `token_file`, `espelho_dir` = `C:\MarlonScripts\2.1 - Industries Flow\espelho-muse`, `log_dir` = `C:\MarlonScripts\2-Gestor\logs\espelho-automatico`.
   - GitHub API (urllib): `GET https://api.github.com/repos/<repositorio>/releases?per_page=20` com `Authorization: Bearer <token do arquivo>`; escolhe a release mais recente cuja tag case `^pacote-(\d{4}-\d{2}-\d{2})$` e que tenha os dois assets (`pacote-continuidade-megaman-<data>.zip` e `sha256.txt`); ordena por `created_at`/`published_at` desc (faça por data ISO, não pela ordem da lista).
   - Se a pasta destino `espelho_dir\pacote-continuidade-megaman-<data>\` já existir e `espelho_dir\pacote-continuidade-megaman-<data>.zip` existir com o sha256 do asset → `status: ja_espelhado`, exit 0 (idempotente; não re-baixa).
   - Senão: baixa o zip para `espelho_dir\pacote-continuidade-megaman-<data>.zip` e o `sha256.txt` para um tmp, confere sha256 do arquivo baixado == linha do sha256.txt (divergência → `status: falha_hash`, exit 1, sem extrair, sem deixar zip pela metade: baixe em `.part` e renomeie), depois extrai/verifica como o `espelhar-pacote-continuidade.py` já faz (reutilize as funções dele por import ou refatore-o para expor uma função; não duplique a política NTFS/verificação). Critério de extração/verificação = o mesmo de lá (arquivos, bytes, sha por arquivo, MANIFESTO.md, UTF-8, 07-avatar). Nada de apagar/sobrescrever pacote anterior.
   - Log local (append JSONL + `ultimo.json`) em `log_dir`: `{"ts","status","release","data","zip_sha256","arquivos","bytes","motivo"}` — sem URL assinada, sem token, sem conteúdo pessoal, sem listar nomes de arquivos pessoais.
   - Falha (rede/API/hash/verificação): grava `status: falha` no log + `ultimo.json`, exit 1. "IA só se falhar": NÃO chame IA; deixe o rastro para o vigia/gestor ler.
   - Sem credencial/config/release: `status: sem_token|sem_release`, exit 0; log sempre escrito.
2. `scripts\espelho-automatico.json` — a config acima (sem nenhum segredo; só caminhos/repositorio).
3. `scripts\instalar_espelho_automatico.ps1` — registra a tarefa agendada `IndustriesFlow-EspelhoAutomatico` (Register-ScheduledTask sem admin; ação `pythonw.exe` com `scripts\espelho_automatico.py --once`; WorkingDirectory `C:\MarlonScripts\2-Gestor`; repetir a cada 6 horas, duração indefinida; nenhuma janela; `-AtLogOn` opcional). `-WhatIf`/dry-run e idempotente (recria se existir). O gestor vai rodá-lo e disparar uma execução real para a prova viva.
4. `scripts\testes\test_espelho_automatico.py` — testes stdlib (unittest) que NÃO tocam rede: parsing/seleção de release (fixture JSON com 2 releases, uma fora do padrão), asset falta → sem_release, hash mismatch → falha_hash sem extrair, idempotência (pasta+zip já existentes → ja_espelhado), escrita de log/ultimo.json, sem token → sem_token exit 0. Use diretórios temporários; no máximo ~15 testes rápidos (<30 s).
5. `DOCS\17-ESPELHO-AUTOMATICO.md` — doc canônico: desenho da fonte (repo+releases+assets), config, token (onde fica, nunca logar), fluxo, log, tarefa agendada, o que fazer em falha (vigia lê `ultimo.json`; escalar ao MegaMan/NMarlon), como o MegaMan publica o próximo pacote (release nova com os mesmos dois assets), limites (sem IA; sem falsificação). Ponteiro de 1 linha em `DOCS\00-INDICE.md` e em `C:\MarlonScripts\2.1 - Industries Flow\RESUMO-1-PAGINA.md` (pode editar esse arquivo pelo caminho absoluto; é só docs).

## Proibido

- Chamar IA/LLM/API paga em qualquer etapa do script; usar bibliotecas fora da stdlib; imprimir token ou URL com token em stdout/log/arquivo.
- Tocar em `2.1 - Industries Flow` além do ponteiro do RESUMO-1-PAGINA (não escrever no espelho-muse; não apagar nada; nada de `git add -A`).
- Fazer push, `--amend`, `rebase`, `taskkill`, console/janela visível (use `CREATE_NO_WINDOW` se chamar subprocesso).
- Editar `espelhar-pacote-continuidade.py` de forma que quebre o CLI dele (se refatorar, os testes/CLI antigos continuam válidos).

## Critério de aceite (verificável)

- `python scripts\testes\test_espelho_automatico.py` verde (diga quantos testes: `Ran N tests ... OK`).
- Prova viva (rode você mesmo, capture a saída JSON sem token): copie a config para um tmp do scratch com `espelho_dir` no tmp, rode `python scripts\espelho_automatico.py --once --config <tmp>` → saída com `status: ok`, `arquivos: 154`, `bytes: 19431352` (copia integra do pacote da release real, verificação completa passou) e o log correspondente escrito → prove que a pasta tmp tem o pacote.
- Depois rodar com a config real (`python scripts\espelho_automatico.py --once`) → `status: ja_espelhado` exit 0 (idempotente; log escrito em `2-Gestor\logs\espelho-automatico\`).
- `scripts\instalar_espelho_automatico.ps1` roda e a tarefa `IndustriesFlow-EspelhoAutomatico` existe (mostre `Get-ScheduledTask -TaskName IndustriesFlow-EspelhoAutomatico | fl TaskName,State` e a ação `pythonw`).
- `git log --oneline -3` em 2-Gestor mostra commit(s) `OPENCODE-WORKSPACE` com `Ordem: IF-20261228-010`; `git status` limpo; testes antigos do espelho (se houver) ainda verdes.

## Contrato de retorno

- Commits: `OPENCODE-WORKSPACE` via `bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "<assunto>" -m "Ordem: IF-20261228-010" -- <caminhos do repo>`, rodados do cwd `C:\MarlonScripts\2-Gestor`; sem push.
- Resumo final no log da sessão: arquivos criados/alterados, saída dos testes (`Ran N tests`), saída JSON da prova viva (sem token/URL), estado da tarefa agendada, e `git log -N --format='%h %an %s'` dos commits feitos.
- Se algo não fechar, dizer o quê e o que falta; não inventar.

Ordem: IF-20261228-010
