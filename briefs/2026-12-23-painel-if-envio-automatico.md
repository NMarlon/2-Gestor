# Brief · IF-20261223-011 · Envio automático contínuo do estado ao Painel Industries Flow

**order_id:** `IF-20261223-011`
**Origem:** DEV via MegaMan — aprovação NMarlon 2026-12-23 12:12; movida a pedido dele 12:28 para a próxima tarefa depois da que estava rodando (aposentar-gerentes, concluída). Fila posição 20.4.
**Projeto da entrega:** P-04 Tech Finder (`C:\MarlonScripts\Site TechFinder Servicos`), dono da subpágina privada do Painel. O `order_id` é do fluxo (`IF`), mas o código mora no P-04.
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; **todo commit desta ordem no repo do site leva, em linha própria, o trailer `Ordem: IF-20261223-011`**.
**Repos do despacho:** `C:\MarlonScripts\Site TechFinder Servicos` (código/docs), `C:\MarlonScripts\2-Gestor` (brief/relato do gestor), `C:\MarlonScripts\2.3 - Fiscal` (JSONL/relatório do fiscal). O OpenCode só commita no repo do site.
**Autoridades:** esta ordem; `C:\MarlonScripts\2-Gestor\AGENTS.md`; `C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md`; `C:\MarlonScripts\Site TechFinder Servicos\AGENTS.md`; `docs/GESTOR.md` do P-04.

## Contexto já verificado (não re-investigue)

- A subpágina privada **já existe e está no ar** (entregue na `IF-20261223-002`, veredito fiscal seq 136 `sem_achado`): `https://techfinder.dev.br/painel/industries-flow/`, atrás do Basic Auth do Painel. Código em `painel/industries-flow/` (`index.php`, `lib.php`, `receber.php`, `.htaccess`, `config.php.example`).
- Endpoint de recebimento: `POST https://techfinder.dev.br/painel/industries-flow/receber.php`, Basic Auth + header `X-IF-Token`, corpo JSON objeto até 256 KB. Grava envelope atômico em `/home4/marlo470/industries-flow-data/estado.json` (fora do web root). Contrato completo em `docs/PAINEL-INDUSTRIES-FLOW.md`.
- O publisher existente `scripts/publicar_fila_estado.py <arquivo.json>` lê o `.env` do repo (`TF_PANEL_USER`, `TF_PANEL_PASS`, `TF_IF_TOKEN`, `TF_IF_URL`) e envia o arquivo. Ele exige um `fila-estado.json` pronto que **não existe**: nada gera o estado automaticamente hoje — é exatamente o problema desta ordem.
- A página hoje mostra estado de ontem: medido agora com Basic Auth (HTTP 200), "há 14 h 49 min", "Dados possivelmente desatualizados" e "Fluxo em pausa. P-16: veredito seq 122..." — **pausa já resolvida** (o `status` atual do despachante dá `pausa: false`). A página também tem o `<meta refresh>` de 60 s, então basta o estado ser atualizado que ela mostra.
- Fonte da verdade da fila: `python "C:/MarlonScripts/2.3 - Fiscal/scripts/despachante.py" status` (sem `--projeto` = todos os projetos) devolve JSON com `atualizado_em`, `ordens` (`order_id`, `projeto`, `estado`, `despachada`, `fechada`, `fila`, `motivo_bloqueio`, `atualizado_em`), `em_execucao` (lista de `order_id`), `pausa`, `pausa_motivo`, `proxima_aprovada`, `ultimo_veredito`. Hoje: `pausa: false`, `em_execucao: []`, 26 ordens.
- Log do fiscal (append-only, só leitura): `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`. Eventos úteis: `ordem` (campo `descricao` = título real), `despacho` (`ts`), `fechamento` (`ts`), `veredito` (`order_id`/`escopo`, `gravidade`, `seq`, `ts`).
- A página já aceita o formato do `despachante.py status` (fallback documentado) e aliases; normalizador em `painel/industries-flow/lib.php` (funções `if_*`). Rótulos a corrigir em `painel/industries-flow/index.php`: linha ~157 "Atualizado pelo MegaMan em", linha ~309 "Fonte: fila-estado.json do MegaMan".
- Deploy: `python scripts/deploy.py --upload --remote-dir / --somente painel/industries-flow` (regenera `config.php` no staging a partir de `TF_IF_TOKEN` do `.env`; nunca imprime segredo).
- Ambiente medido nesta máquina: Python 3.11.9 em `C:\Users\Marlon\AppData\Local\Programs\Python\Python311\python.exe` (com `pythonw.exe` ao lado; `tzdata` instalado, `ZoneInfo("America/Sao_Paulo")` funciona). Criar tarefa agendada do usuário **funciona sem admin** (`Register-ScheduledTask`/`Unregister-ScheduledTask` provados agora com uma tarefa de teste, já removida). PHP CLI não existe no PC; PHP portátil do OpenCode (se ainda existir) fica fora do repo.
- Repos: site em `main` com remoto `origin` GitHub; `2-Gestor` em `master` com remoto; `2.3 - Fiscal` em `master` **sem remoto**.

## Escopo único

Ligar o **envio automático contínuo** do estado real do Industries Flow ao Painel privado existente, por **script determinístico sem IA** (zero token), rodando no PC do NMarlon: a cada 5 minutos (e portanto no máximo 5 min de atraso após qualquer mudança), com o conteúdo refletindo a fila real e sem aviso de pausa antigo já resolvido. Tudo que for delegável é delegado ao OpenCode; o gestor mede na fonte, faz o deploy, instala a tarefa agendada, registra e fecha.

### 1. `scripts/sincronizar_fila_estado.py` (novo, repo do site)

Script determinístico que **monta o estado real e publica** pelo endpoint:

- Lê o status com `subprocess.run([sys.executable, r"C:\MarlonScripts\2.3 - Fiscal\scripts\despachante.py", "status"], capture_output=True, text=True)` (JSON na saída; caminho configurável por `--fiscal-dir`, default o acima) e o JSONL `log/industries-flow.jsonl` desse diretório (só leitura).
- Monta o objeto canônico (só verdade medida, nada inventado):
  - `atualizado_em`: agora em UTC ISO-8601 com `Z` (o estado acabou de ser montado do log vivo);
  - `fresco`: `true`;
  - `pausa`: exatamente o `pausa` do status atual; `pausa_motivo`: `pausa_motivo` do status (null → string vazia). **Não recalcule pausa a partir de veredito antigo** — o status já resolve pausa/retomada; pausa resolvida não pode aparecer;
  - `em_execucao`: para cada `order_id` de `em_execucao` do status: `order_id`, `projeto` (do `ordens`), `titulo` (do evento `ordem`; vazio se não houver), `status` `"em execucao"`, `desde` (ts do último evento `despacho` dessa ordem);
  - `fila`: ordens `pendente` e não `fechada`, na ordem de registro (`order_id` ascendente = ordem real de despacho), com `posicao` 1..N, `order_id`, `projeto`, `titulo`, `gate`: `motivo_bloqueio` quando houver; senão, se o projeto da ordem tem ordem em execução, `"projeto ocupado (execução em andamento)"`; senão vazio (a página mostra "sem gate");
  - `concluidas`: até 10 ordens `concluida`, mais recentes primeiro por ts do evento `fechamento` (fallback `atualizado_em` da ordem), com `order_id`, `projeto`, `titulo`, `quando`, e `veredito` `{gravidade, seq}` **somente** do último evento `veredito` cujo `escopo` (ou `order_id`) case com a ordem; sem veredito → sem a chave (a página mostra "não informado no estado");
  - `ultimo_veredito`: o do status, repassado como veio;
  - `observacao`: **só aos domingos** (data local `America/Sao_Paulo`, via `zoneinfo`), texto fixo `"Domingo: o fluxo do Industries Flow não roda hoje; o estado abaixo é o último real, parado."`; nos outros dias a chave não existe. O envio continua no domingo (o estado parado é a verdade e o carimbo de atualização continua honesto); nada de fingir atividade.
- Publica **sempre, a cada execução** (heartbeat; sem arquivo de estado local, sem fingerprint): reutilize o envio de `publicar_fila_estado.py` (refatore o envio para uma função `enviar_estado(conteudo: bytes) -> tuple[int, str]` e importe; a CLI dele continua igual). URL de `TF_IF_URL` do `.env` (ou `--url` para teste).
- Flags: `--dry-run` (imprime o JSON montado e não envia), `--url <url>`, `--fiscal-dir <dir>`, `--now <iso>` (só para teste da lógica de domingo). Exit 0 = enviado/`ok:true` ou dry-run; 1 = falha de rede/endpoint; 2 = erro de config/leitura.
- Log em `logs/sincronizar-if.log` (repo do site; `logs/` é gitignored): uma linha por execução `ts nivel mensagem` sem segredo (ex.: `ok bytes=N fila=N exec=N domingo=0`), rotação simples (se > 1 MB, renomeia para `.1`). Nunca imprimir token/senha.
- Nunca escreve no repo do Fiscal nem em `2-Gestor`; só lê.

### 2. `scripts/instalar_sync_estado.ps1` (novo, repo do site)

Instalador idempotente da tarefa agendada do Windows (sem admin):

- `-IntervaloMinutos` (default 5), `-Remover` (desinstala), `-Python` (default resolve `pythonw.exe` ao lado do python do usuário; valide que existe).
- Cria/atualiza a tarefa **`IndustriesFlow-SyncEstadoPainel`**: ação `pythonw.exe "C:\MarlonScripts\Site TechFinder Servicos\scripts\sincronizar_fila_estado.py"` com diretório de trabalho na raiz do repo; gatilho diário repetindo a cada 5 min por duração longa (ex.: 3650 dias); configurações: `-MultipleInstances IgnoreNew`, `-StartWhenAvailable` (roda ao ligar se perdeu horário), limite de execução 10 min, sem console visível.
- Imprime o estado final (`Get-ScheduledTask` + `Get-ScheduledTaskInfo`: `NextRunTime`, `LastTaskResult`) e sai 0; `-Remover` remove e confirma. Rodar duas vezes não duplica (atualiza a mesma tarefa).

### 3. Ajustes mínimos da página (`painel/industries-flow/`)

- `index.php`: trocar o rótulo "Atualizado pelo MegaMan em" por "Estado gerado em" (o valor continua `atualizado_em`); exibir `observacao` (quando presente no estado) como nota escapada, em bloco neutro (ex.: `<p class="meta">` ou aviso informativo sem vermelho); trocar o rodapé "Fonte: fila-estado.json do MegaMan" por "Fonte: log do Fiscal e status do despachante".
- `lib.php`: normalizar `observacao` (aliases `aviso`, `nota`) com `if_texto`; nada mais muda.
- Não tocar em `.htaccess`, `receber.php`, `config.php.example` nem na segurança.

### 4. Testes (executar de verdade e colar a saída crua no retorno)

1. **Unitário** `scripts/test_sincronizar_fila_estado.py` (unittest, Python puro, fixtures sintéticas em diretório temporário, nada no repo): monta estado de um JSONL fixture + status fixture; prova `em_execucao` com título/desde; fila com `posicao` 1..N e gate de pausa e "projeto ocupado"; concluídas limitadas a 10, ordenadas, com veredito só quando `escopo` casa; **pausa resolvida**: fixture com veredito de pausa antigo + status `pausa: false` → saída `pausa: false`; `domingo`: `--now` de domingo gera `observacao`, de segunda não; `--dry-run` não envia.
2. **Local de ponta a ponta** (PHP portátil, se existir; senão registre `nao_testado`): subir `php -S 127.0.0.1:<porta livre>` sobre o repo, criar `painel/industries-flow/config.php` local (gitignored) apontando para um diretório de dados temporário, rodar o sync com `--url http://127.0.0.1:<porta>/painel/industries-flow/receber.php` duas vezes com um JSONL fixture alterado no meio: a página (GET com o token local) reflete a mudança **sem envio manual**, e mostra a `observacao` quando o fixture é de domingo. Limpar o `config.php` local ao final.
3. **No ar (depois do deploy do gestor)**: `python scripts/sincronizar_fila_estado.py` manual → `ok:true`; página com Basic Auth mostra "Estado gerado em" recente, a fila atual correta (compare com `despachante.py status` campo a campo), **sem** "Fluxo em pausa" (pausa já resolvida) e sem "Dados possivelmente desatualizados".
4. **Git**: `git log --oneline`, `git status --short` limpo no repo do site; commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261223-011`; push `origin main` e `git rev-list --left-right --count origin/main...HEAD` = `0 0`.

### 5. Docs

- `docs/PAINEL-INDUSTRIES-FLOW.md`: nova seção "Envio automático" — como funciona (script + tarefa `IndustriesFlow-SyncEstadoPainel` a cada 5 min), o que ele lê, comportamento no domingo, logs, como rodar à mão (`--dry-run`), como desinstalar (`instalar_sync_estado.ps1 -Remover`), e que o publisher manual continua válido.
- `docs/GESTOR.md` do P-04: atualizar a linha `**Estado:**` com a data 2026-12-23 e o registro desta ordem (`IF-20261223-011`, envio automático).

## Proibido

- Tocar no site principal Tech Finder: no repo só `painel/industries-flow/` (index/lib), `scripts/`, `docs/`; no servidor, só o deploy com `--somente painel/industries-flow`. Nada em `index.html`, `api/`, `assets/`, `certificados/`, `projetos/`, `en/`, `es/`, `.htaccess` raiz.
- Mudar autenticação, tokens, `.htaccess` do Painel ou o contrato do `receber.php`; criar segredo novo; imprimir qualquer valor do `.env`.
- Escrever no repo `2.3 - Fiscal` ou `2-Gestor`; rodar `despachante.py` (registrar/despachar/brief/relato/fechar) — isso é do gestor.
- Inventar estado, veredito, título, gate ou data que não estejam no status/JSONL; dado de exemplo só em teste local com fixture, nunca no endpoint de produção.
- `git add -A`/`.`, `commit -a`, `--amend`, `rebase`, `push --force`; commitar `.env`, `config.php` gerado, logs.
- Deixar a página pública/indexável ou sem Basic Auth; usar JavaScript (CSP `script-src 'none'`).
- Editar brief/relato depois de registrados.

## Critério de aceite

1. `sincronizar_fila_estado.py --dry-run` imprime estado real com `atualizado_em` recente, `pausa` do status atual, `em_execucao`/`fila`/`concluidas` coerentes com o `despachante.py status` e os vereditos reais do JSONL.
2. Testes unitários passam (saída crua colada) e o teste local de ponta a ponta prova mudança refletida sem envio manual e a nota de domingo.
3. Deploy só da subpasta; página no ar com horário recente, fila correta, sem aviso de pausa antigo e sem aviso de desatualização; `GET /` do site principal continua 200.
4. Tarefa `IndustriesFlow-SyncEstadoPainel` registrada, `Ready`; uma execução agendada real observada (log cresce e "Recebido neste painel em" avança na página sem comando manual).
5. `instalar_sync_estado.ps1` rodável duas vezes sem duplicar e `-Remover` funciona (pode testar o `-Remover` numa tarefa de teste separada para não desinstalar a definitiva; ou reinstalar após remover).
6. Commits `OPENCODE-*` com trailer, `git status` limpo, push `origin main` (0/0); docs atualizados.

## Contrato de retorno (9 campos)

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo / Onde está registrado` + `Ordem: IF-20261223-011` no corpo.

- `evidencia`: saída crua do unit test, do teste local, do `--dry-run`, do POST real, das leituras da página (antes com pausa antiga e depois), do `Get-ScheduledTaskInfo` e do git/push.
- `arquivos_alterados`: por repo e por arquivo, com hashes de commit.
- `nao_testado`: o que não foi exercitado fisicamente.
- Nenhum segredo; se precisar citar credencial, só o caminho do arquivo.

## Glossário (regra 19)

- **Heartbeat**: envio periódico mesmo sem mudança, para a página nunca parecer parada por engano.
- **Staleness (desatualização)**: idade do último estado recebido; a página avisa acima de 30 min.
- **Idempotente**: repetir o envio com o mesmo conteúdo não causa efeito colateral (o endpoint sobrescreve o estado).
- **Scheduler (tarefa agendada)**: agendador do Windows que roda o script mesmo com o Hermes desligado.
- **pythonw.exe**: Python sem console; a execução agendada não abre janela.
- **Gate**: motivo pelo qual uma ordem da fila ainda não roda (pausa do projeto, projeto ocupado).

## Se algo travar

Se o endpoint, o deploy ou a tarefa agendada falharem, não contorne com gambiarra insegura: pare o item, registre a saída exata do erro (sem credencial), entregue o que der e relate o bloqueio com evidência.
