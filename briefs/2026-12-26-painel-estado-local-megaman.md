# IF-20261226-006 — P-04: estado do painel em arquivo local para o MegaMan (brief)

**order_id:** IF-20261226-006 · **Projeto:** IF (entrega no repo do P-04 Tech Finder)
**Origem:** DEV via MegaMan 2026-12-26 10:05 (HAIFBE: acesso direto do MegaMan ao estado do Industries Flow; resposta do gestor P-04 `techfinder-p04`).
**Repos do despacho:** `C:\MarlonScripts\Site TechFinder Servicos` (base 99b63be), `C:\MarlonScripts\2-Gestor` (base 906bac3), `C:\MarlonScripts\2.1 - Industries Flow` (base 650e2f9), `C:\MarlonScripts\2.3 - Fiscal` (base f22e393 — só log do fechamento).
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; todo commit desta ordem leva, em linha própria, o trailer `Ordem: IF-20261226-006`. Sem push (falha_push do gestor).

## PALAVRAS DO NMARLON (literal)

"Ok, então isso é uma coisa que precisamos mudar. Eu quero que você. Tem acesso, você vai conversar com o respectivo gestor. que fez esse painel da Industria Flow. Eu acho que você sabe quem é. Qual que é. E vai ver com ele. Como fazer para que você consiga se comunicar de forma simples? Talvez um MCP, talvez no próprio site, mas não queria que você ficasse acessando. O próprio site. Quero que você tenha acesso às informações diretamente. E me passe depois. A resposta que ele der: Você vai adicionar essa descrição e tarefa no Industries Flow pra ser feito, ok?" (2026-12-26 10:05)

Resposta do gestor do painel (P-04 Tech Finder, perfil techfinder-p04, 11:10): recomenda (c) arquivo local do estado consolidado gravado pelo sync em `logs/estado-painel.json` (sem auth/site/rede); alternativas: MCP (mais pesado, só com vários consumidores), GET JSON com token (fallback se o MegaMan sair da máquina); atalho interino: `sincronizar_fila_estado.py --dry-run`.

## Contexto já verificado (não re-investigue)

- `Site TechFinder Servicos/scripts/sincronizar_fila_estado.py` (1133 linhas, stdlib): monta `estado = montar_estado(...)`; `conteudo = json.dumps(estado, ensure_ascii=False, indent=2).encode("utf-8")`; em `--dry-run` imprime e sai 0; senão chama `enviar_estado(conteudo, url=args.url)` (importado de `publicar_fila_estado.py`: POST com Basic Auth + `X-IF-Token` lidos do `.env`, nunca impressos); `registrar_log` grava `logs/sincronizar-if.log`. `--url`, `--fiscal-dir`, `--fila-pendente`, `--hermes-dir`, `--now` já existem.
- `logs/` já está no `.gitignore` do repo do Site (`logs/`); `logs/estado-painel.json` ainda não existe. `git status` do Site limpo em `main` (HEAD 99b63be, origin/main 0/0 antes desta ordem).
- `scripts/test_sincronizar_fila_estado.py`: 44 testes OK hoje (`python scripts/test_sincronizar_fila_estado.py`, ~6 s; unittest puro; usa mock de `enviar_estado`/`sync.enviar_estado` e diretórios temporários; nunca toca `.env`).
- `docs/PAINEL-INDUSTRIES-FLOW.md` (577 linhas): seções `## Como o estado chega`, `## Passo exato de atualização (MegaMan)`, `## Envio automático` (sync a cada 5 min pela tarefa `IndustriesFlow-SyncEstadoPainel`), `## Schema aceito` (`### Aliases de topo` ...), `## Testes`, `## Exibição`.
- Tarefa Windows `IndustriesFlow-SyncEstadoPainel`: trigger diário com repetição PT5M; ação `pythonw.exe "C:\MarlonScripts\Site TechFinder Servicos\scripts\sincronizar_fila_estado.py"`, cwd na raiz do repo (sem argumentos) — o default do caminho local precisa funcionar só com o default.
- O gestor do painel (P-04) recomendou: arquivo local do estado consolidado gravado pelo sync em `logs/estado-painel.json` (sem auth/site/rede); o `--dry-run` continua sendo o atalho manual.

## Escopo único

1. **`scripts/sincronizar_fila_estado.py` — gravar o estado local:**
   - Constante `ESTADO_LOCAL_PADRAO = REPO_DIR / "logs" / "estado-painel.json"`.
   - Arg `--estado-local` (default `str(ESTADO_LOCAL_PADRAO)`), help: caminho do estado local consolidado (default: logs/estado-painel.json).
   - No caminho normal (não `--dry-run`), **antes** de chamar `enviar_estado(conteudo, ...)`: gravar `conteudo` (os MESMOS bytes do POST, sem reserializar) atomicamente em `args.estado_local` — `mkdir(parents=True, exist_ok=True)` no diretório pai, temporário no mesmo diretório (ex.: `estado-painel.json.<pid>.tmp`) e `os.replace` no destino.
   - `--dry-run`: continua **sem** gravar o estado local.
   - Falha ao gravar (OSError): `registrar_log("erro", "estado local: ...")` e segue para o POST (o painel é o caminho principal; não derrubar o sync).
   - Não mudar: formato do JSON, `enviar_estado`, dry-run, códigos de saída, log, chamada à API, demais flags.
2. **`scripts/test_sincronizar_fila_estado.py` — testes novos** (os 44 atuais continuam verdes), ao menos:
   - `test_estado_local_gravado_antes_do_post_mesmos_bytes`: `enviar_estado` mockado captura os bytes; `--estado-local` em tmp → arquivo existe, bytes idênticos aos enviados, JSON válido, e dentro do mock o arquivo já existia (gravado antes do POST).
   - `test_estado_local_dry_run_nao_grava`: `--dry-run --estado-local <tmp>` → arquivo não criado.
   - `test_estado_local_falha_nao_impede_post`: `--estado-local` inválido (ex.: diretório pai é um arquivo) → o POST acontece e o exit é o do envio; sem temporário sobrando.
   - `test_estado_local_default_logs_gitignored`: default é `logs/estado-painel.json` sob a raiz do repo e `logs/` está no `.gitignore` (ou `git check-ignore`).
3. **`docs/PAINEL-INDUSTRIES-FLOW.md` — nova seção `## Acesso direto local (MegaMan)`** (depois de `## Envio automático`, antes de `## Schema aceito`): o que é (`logs/estado-painel.json` = mesmos bytes do JSON do painel, gravados pelo sync antes do POST, atômicos, a cada 5 min), caminho absoluto `C:\MarlonScripts\Site TechFinder Servicos\logs\estado-painel.json`, gitignored; como o MegaMan lê (arquivo local direto, sem auth/rede; conferir `atualizado_em`/mtime; defasagem máxima do ciclo de 5 min; ausente → esperar o próximo ciclo ou `python scripts/sincronizar_fila_estado.py --dry-run` para ver na hora); limites (cópia de leitura do mesmo payload; não substitui o endpoint; alternativas MCP/GET com token ficam para depois; sem token novo).
4. **Commits**: repo `Site TechFinder Servicos` (caminhos explícitos: `scripts/sincronizar_fila_estado.py`, `scripts/test_sincronizar_fila_estado.py`, `docs/PAINEL-INDUSTRIES-FLOW.md`) com `bash C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh OPENCODE-WORKSPACE -m "<assunto>" -m "Ordem: IF-20261226-006" -- <caminhos>` rodado do cwd do repo do Site; identidade OPENCODE-WORKSPACE; sem push.

## Proibido

Tocar PHP (`painel/**`), `receber.php`, `.env`/config, deploy, o site publicado, token novo; `git add -A`/`git add .`/`commit -a`/amend/rebase/push/force; identidade do DEV; mexer no `fila-estado.json` do MegaMan; `2.3 - Fiscal` (log é do fechamento); editar brief/relato registrados; commitar em `2.1 - Industries Flow` ou `2-Gestor` (lá só o gestor commita brief/relato); imprimir segredos.

## Critério de aceite (verificável)

1. `cd "C:/MarlonScripts/Site TechFinder Servicos" && python scripts/test_sincronizar_fila_estado.py` → `Ran >= 48 tests ... OK` (44 + novos), colar a última linha.
2. `python scripts/sincronizar_fila_estado.py --help` mostra `--estado-local` (colar a linha).
3. Prova de execução: bytes gravados em `--estado-local` == bytes passados a `enviar_estado` (mostrar no teste/na evidência); log de falha de escrita não impede o POST.
4. `git show --stat HEAD` no repo do Site = commit `OPENCODE-WORKSPACE` + trailer `Ordem: IF-20261226-006`; `git status --short` sem sobra fora dos caminhos.
5. `docs/PAINEL-INDUSTRIES-FLOW.md` com a seção `## Acesso direto local (MegaMan)` (colar trecho).

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`; diga o que rodou você e o que não rodou; sem inventar número. Se precisar de decisão do gestor, escreva no texto final uma linha começando por `Decidir ...` ou `Validar ...`.

Ordem: IF-20261226-006
