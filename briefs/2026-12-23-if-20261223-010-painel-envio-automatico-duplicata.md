# Brief · IF-20261223-010 · Painel Industries Flow: envio automático contínuo (duplicata da IF-20261223-011 — verificação na fonte e fechamento)

**order_id:** `IF-20261223-010`
**Origem:** DEV via MegaMan — aprovação NMarlon 2026-12-23 12:12; movida às 12:28 para a próxima tarefa depois de "aposentar-gerentes" (posição 20.4 da fila). Evento `ordem` seq 181 em 2026-12-23T20:40:31Z, projeto `IF`, `fila: aprovada`, `ator: megaman`.
**Projeto da entrega:** o código do escopo mora no P-04 (`C:\MarlonScripts\Site TechFinder Servicos`), como na `IF-20261223-011`. Esta ordem corre no projeto `IF` (fluxo).
**Executor:** nenhum — não há trabalho de código nesta ordem. O OpenCode não é acionado (`oc-brief` não é disparado); a verificação é medição do gestor na fonte. Todo commit desta ordem nos repos do despacho é do `GESTOR-IF` (via `commit-agent.sh`), com o trailer em linha própria `Ordem: IF-20261223-010`.
**Repos do despacho:** `C:\MarlonScripts\2-Gestor` (brief, relato, adendo do veredito) e `C:\MarlonScripts\2.3 - Fiscal` (JSONL e relatório do fiscal). O repo do site NÃO entra no despacho: nenhum commit é feito nele nesta ordem.
**Autoridades:** esta ordem; `C:\MarlonScripts\2-Gestor\AGENTS.md`; `C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md` e `RESUMO-1-PAGINA.md`; `C:\MarlonScripts\2.3 - Fiscal\DOCS\REGRAS.md` e `CHECAGENS-F1-F14.md`.

## Contexto já verificado (não re-investigue)

- `IF-20261223-010` e `IF-20261223-011` têm a **mesma descrição** (envio automático contínuo do estado real ao Painel privado Industries Flow). A 010 foi registrada primeiro sob `IF` (seq 181, 2026-12-23T20:40:31Z) e **não pôde ser despachada** porque o projeto `IF` executava a `IF-20261223-009` (regra do rio: um projeto, um escritor). O MegaMan registrou a mesma entrega no projeto real do repo, `P-04`, como `IF-20261223-011` (seq 184, 2026-12-23T21:04:07Z) com a nota registrada: "Registrado primeiro como IF-20261223-010 sob IF; nao despachavel porque IF executa IF-20261223-009 (regra do rio: um projeto, um escritor) - o trabalho e do repo do site, entao roda sob esta ordem P-04; IF-20261223-010 fica sem despacho".
- A `IF-20261223-011` foi despachada (seq 185), briefada (seq 186, brief `briefs\2026-12-23-painel-if-envio-automatico.md`), executada pelo OpenCode (`OPENCODE-WORKSPACE`), relatada (seq 187) e fechada (seq 188) em 2026-12-23T21:35:21Z. Veredito seq 190 deu grave F2 (commit `ebf9242`, de outra ordem, no intervalo base..HEAD por sobreposição de repos) → exceção seq 191 → reauditoria seq 194 **sem_achado**, `pausa: false`.
- Commits da entrega no repo do site (`C:\MarlonScripts\Site TechFinder Servicos`, branch `main`, HEAD = `origin/main` = `b865322c744687cd908b0b5cb2c86eec04087323`, `rev-list --left-right --count origin/main...HEAD` = `0 0`): `de1c4de` (feat(painel): envio automatico continuo do estado — `scripts/sincronizar_fila_estado.py`, `scripts/instalar_sync_estado.ps1`, `scripts/publicar_fila_estado.py`, `scripts/test_sincronizar_fila_estado.py`, ajustes em `painel/industries-flow/index.php` e `lib.php`, `docs/PAINEL-INDUSTRIES-FLOW.md`, `docs/GESTOR.md`) e `b8ba527` (fix(scripts): gatilho diario com repeticao no instalador do sync), ambos `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261223-011`. Depois deles, `2db03ed`, `933b5ed` e `b865322` (seção de eficiência medida, ordem `IF-20261223-014`), também com trailer próprio.
- Entrega viva medida em 2026-12-23 ~23:17 local: tarefa agendada `IndustriesFlow-SyncEstadoPainel` com `State: Ready`, `LastRunTime 23/12/2026 23:17:33`, `LastTaskResult 0`, `NextRunTime 23/12/2026 23:22:33`; `logs/sincronizar-if.log` com linha `ok bytes=23054 fila=1 exec=0 domingo=0 eficiencia=1` a cada 5 min (`2026-12-24T02:07:35Z`, `02:12:35Z`, `02:17:35Z`).
- Página `https://techfinder.dev.br/painel/industries-flow/` (Basic Auth do `.env`, nunca impresso): HTTP 200, "Estado gerado em 23/12/2026 23:17", "Recebido neste painel em 23/12/2026 23:17", "há 1 min", **sem** "possivelmente desatualizados" e **sem** "Fluxo em pausa"; fila pendente `#1 IF-20261223-010 · IF · sem gate`; "Em execução agora: Nenhuma ordem em execução neste momento."; sem auth HTTP 401; site principal (`https://techfinder.dev.br/`) HTTP 200.
- Testes unitários do sync (gestor, `python scripts/test_sincronizar_fila_estado.py` no repo do site): `Ran 14 tests in 2.944s` / `OK`.
- `docs/PAINEL-INDUSTRIES-FLOW.md` tem a seção "Envio automático" (linha 79) e o comportamento de domingo (linhas 102–103: estado real parado é enviado normalmente com a nota fixa).
- Por que a 010 ainda está pendente: é registro duplicado que ficou sem despacho. O fechamento da `IF-20261221-001` (seq 272, 2026-12-24T02:07:18Z) emitiu `fila_livre` com `proxima = IF-20261223-010`; o cron `cron-disparar.py` fez `disparo` da 010 em `2026-12-23T23:15:33-03:00` para a sessão do perfil `default` (pid 37528). É a única pendente do sistema: `status` mostra `pausa:false`, `em_execucao:[]`, `proxima_aprovada: IF-20261223-010`.

## Escopo único

Verificar na fonte que o escopo registrado nesta ordem (envio automático contínuo do estado real ao Painel privado Industries Flow, script determinístico sem IA, a cada ≤ 30 min, fila real com gates/execução/concluídas com veredito, sem aviso de pausa antiga, domingo decidido e registrado, aceitação na página real, sem tocar no site principal) **já está entregue e vivo sob a `IF-20261223-011`**, e **fechar o registro duplicado `IF-20261223-010`** no fluxo normal — sem refazer a entrega, sem tocar no repo do site e sem acionar o OpenCode.

## O que o gestor mede (critério de aceite verificável)

1. `despachante.py status --projeto IF`: `pausa:false`, `em_execucao:[]` antes de despachar; a ordem `IF-20261223-010` existe (seq 181) — **não** chamar `registrar-ordem` de novo.
2. Tarefa `IndustriesFlow-SyncEstadoPainel`: `State=Ready`, `LastTaskResult=0`, `LastRunTime` recente e `NextRunTime` à frente.
3. `logs/sincronizar-if.log`: linha nova a cada ~5 min; duas leituras com ≥ 5 min de intervalo mostram o carimbo avançando sozinho.
4. Página no ar (Basic Auth, UA de navegador): HTTP 200; "Estado gerado em" e "Recebido neste painel em" com ≤ 30 min; "há N min" pequeno; sem "possivelmente desatualizados"; sem "Fluxo em pausa"; seção de fila com `IF-20261223-010` e `sem gate`; sem auth HTTP 401; `https://techfinder.dev.br/` HTTP 200.
5. `python scripts/test_sincronizar_fila_estado.py` (repo do site): suíte OK.
6. Repo do site: `git status --short` vazio, HEAD = `origin/main`, commits da 011 com trailer `Ordem: IF-20261223-011`.
7. Registro da ordem: `despachar` (2-Gestor, 2.3 - Fiscal) → `brief` → commit do brief (`GESTOR-IF`, trailer) → medições → relato (9 campos, `--delegacao nao_delegada` com justificativa) → commit do relato → **push do 2-Gestor antes do `fechar`** → `fechar --order IF-20261223-010` → adendo do veredito em arquivo próprio → commit do adendo + push → commit do `log/industries-flow.jsonl` e dos relatórios do fiscal em `2.3 - Fiscal` (`GESTOR-IF`, trailer).

## Proibido

- Refazer a entrega (editar `scripts/sincronizar_fila_estado.py`, `instalar_sync_estado.ps1`, `painel/industries-flow/*`, `docs/*` do site) ou disparar `oc-brief`/OpenCode nesta ordem — o escopo já foi entregue e verificado na `IF-20261223-011`; duplicar é retrabalho pago e risco de dois escritores.
- Chamar `registrar-ordem` de novo para `IF-20261223-010` (seria ordem duplicada).
- Tocar em `C:\MarlonScripts\2.1 - Industries Flow` (nenhuma regra muda nesta ordem) ou em qualquer repo de outro projeto.
- Editar brief ou relato depois de registrados (F7/F5); `git add -A`/`.`, `commit -a`, `--amend`, `rebase`, `push --force`; commitar como identidade do DEV (F1).
- Gravar ou imprimir segredo (`.env`, token, senha) em brief, relato, commit ou log (F13); o `.env` do site só é lido pelo script, nunca ecoado.
- Registrar relato sem os 9 campos literais do contrato (`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`) — o projeto `IF` levou F5 leve na seq 274; reincidência no projeto escala para grave/pausa.

## Critério de aceite (resumo)

1. Brief registrado (`brief --order IF-20261223-010 --arquivo ... --ator gestor`) antes de qualquer commit da ordem, sha estável.
2. Despacho nos dois repos (`2-Gestor`, `2.3 - Fiscal`) antes do primeiro commit.
3. Relato com os 9 campos, evidência medida na fonte (números e saídas reais), `--delegacao nao_delegada --justificativa "..."`.
4. Push do 2-Gestor `0 0` antes do `fechar`.
5. `fechar --order IF-20261223-010` impresso com veredito; adendo do veredito em arquivo próprio (commit + push); commit do log + relatórios do fiscal no repo `2.3 - Fiscal` com trailer.

## Contrato de retorno (9 campos)

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo / Onde está registrado` + `Ordem: IF-20261223-010` no corpo. `evidencia`: saídas cruas medidas (tarefa, log do sync, página antes/depois, testes, git/push). `nao_testado`: o que não foi exercitado fisicamente. Nenhum segredo.

## Glossário (regra 19)

- **Duplicata/órfão de registro:** ordem registrada no despachante que ficou sem despacho; aqui a `IF-20261223-010` é a duplicata da mesma entrega da `IF-20261223-011` (projeto `P-04`).
- **Heartbeat:** envio periódico do estado mesmo sem mudança (a cada 5 min), para a página nunca parecer parada.
- **Staleness (desatualização):** idade do último estado recebido; a página avisa acima de 30 min.
- **Gate:** motivo pelo qual uma ordem da fila ainda não roda (pausa do projeto, projeto ocupado).
- **Scheduler (tarefa agendada):** agendador do Windows que roda o script mesmo com o Hermes desligado (`IndustriesFlow-SyncEstadoPainel`).
- **Regra do rio:** projeto ocupado não recebe segunda ordem; a entrega roda no projeto real do repo (aqui, `P-04`).

## Se algo travar

Se a medição viva divergir do que a `IF-20261223-011` entregou (página velha, tarefa parada, teste falhando), não conserte por conta própria nesta ordem: registre a divergência medida no relato (com `RESULTADO`/`status` parciais e o que falta) e escale ao MegaMan com o plano de ordem de correção no projeto real do repo.
