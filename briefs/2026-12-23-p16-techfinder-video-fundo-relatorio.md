RESULTADO: FEITO. A tarefa foi criada na lista existente de nome exato "💹 🧑🏻‍💻 Tech Finder" do MacroHard Todo oficial (HostGator) e lida de volta de forma independente (CLI oficial `todo` 0.4.2 + GET HTTPS direto no data.json). 1 tarefa criada, 0 duplicadas, 0 tarefas/listas preexistentes alteradas, 0 removidas.

status: concluido
order_id: IF-20261223-018

arquivos_alterados:
- C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-techfinder-video-fundo.md (brief, novo; commit 293bc78, GESTOR-P16 <p16@2gestor.local>)
- C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-techfinder-video-fundo-relatorio.md (este relato, novo)
- C:\MarlonScripts\MacroHard-Todo\docs\GESTOR.md (caderno do projeto: secao "Ordem IF-20261223-018"; commit b6a0419, GESTOR-P16 <p16@2gestor.local>, push ok c123f15..b6a0419)
- Nenhum arquivo de codigo alterado; nenhum arquivo do repo do projeto fora do caderno.
- Remoto (HostGator): 1 tarefa nova na lista list_10223478-4cda-4383-8447-9fc7d68c5700; nada mais.

comandos_executados (evidencia em C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\cache\scratch\p16-ev-techfinder-video\, fora de repo):
- Segredos lidos em runtime do p16-hostgator-secrets.txt para TODO_WEBDAV_URL/USER/PASSWORD (nunca impressos; senha com 0 ocorrencias no log do OpenCode). Arquivo em CRLF: sem remover o \r o login devolve AUTH_FAILED (medido).
- todo --version -> 0.4.2
- todo lists --json -> 68 listas antes e 68 depois (identicas, mesma ordem/ids); nome exato localizado: list_10223478-4cda-4383-8447-9fc7d68c5700 ("💹 🧑🏻‍💻 Tech Finder", 18 caracteres, 32 bytes UTF-8, NFC, sha256 do nome 5ae7f75bdc3823e06161357b1e18837fba5a4d11f152cf86ed82e1bf85ea1d11)
- todo tasks --list list_10223478-4cda-4383-8447-9fc7d68c5700 --json -> 44 abertas / 0 concluidas antes; 45 abertas / 0 concluidas depois; nenhuma com o titulo exato antes; 1 (a criada) depois
- todo tasks --json e todo tasks --completed --json -> 687 abertas + 128 concluidas = 815 antes; 688 abertas + 128 concluidas = 816 depois
- todo add "<titulo exato>" --list list_10223478-4cda-4383-8447-9fc7d68c5700 --json -> ok=true, uploaded=true, id task_c8076bcf-1ff9-4580-bc15-9813d63953b4 (rodado pelo OpenCode na sessao delegada)
- Leitura de volta independente do GESTOR: GET HTTPS autenticado em https://techfinder.dev.br/macrohard-dav/mht/MacroHardTodo/data.json (urllib, User-Agent curl/8.0.1 -> HTTP 200; 530.576 bytes; sha256 do corpo registrado no arquivo hostgator-data-depois.json) -> schemaVersion 1, deviceId dev_mxyr1bke-rdfv88vj, 69 listas no arquivo (68 vivas + 1 deletada), 816 tarefas; lista exata presente; task_c8076bcf-... na lista com completed=false e titulo identico ao alvo; 1 ocorrencia do titulo no arquivo.

evidencia:
- id da lista: list_10223478-4cda-4383-8447-9fc7d68c5700 — nome lido byte a byte igual a "💹 🧑🏻‍💻 Tech Finder" (18 caracteres, 32 bytes; NFC; sha256 5ae7f75bdc3823e06161357b1e18837fba5a4d11f152cf86ed82e1bf85ea1d11). Listas parecidas encontradas e NAO tocadas: "🌱🎨 💹 Hobbies" (list_321ca2e8-6c14-4864-a3f7-52c2c4a11cfe) e "💹Ideias para Ganhar Pão" (list_76962238-503f-49f1-8860-9de9183005f2).
- id da tarefa: task_c8076bcf-1ff9-4580-bc15-9813d63953b4 — titulo exato "🎬 Vídeo de plano de fundo para o site Tech Finder: transições mostrando a IA trabalhando, meu trabalho e os projetos; saturação baixa, algumas cores, efeitos interessantes, transição suave; clipes de 5s, transição a cada 3s" (235 bytes UTF-8; sha256 a0f55c4a9790e9560ff16ee2a55585be7ba43eb3f3d3431cad5296e919ec8f54; igual ao alvo lido dos arquivos alvo-lista.txt/alvo-tarefa.txt), completed=false, listId=list_10223478-4cda-4383-8447-9fc7d68c5700, updatedBy=hermes-gestor-p16, createdAt=1798075394802.
- Contagens: listas 68 -> 68 (identicas); tarefas da lista 44 -> 45 (abertas 44 -> 45; concluidas 0 -> 0); globais abertas 687 -> 688; concluidas 128 -> 128; total 815 -> 816. Nenhuma tarefa preexistente removida ou alterada (0 missing, 0 changed; as 44 tarefas da lista identicas campo a campo no JSON).
- Duplicidade: 0 tarefas com o titulo exato na lista antes; depois 1 (a criada), na lista e no data.json inteiro.
- Leitura de volta independente no HostGator: GET HTTPS direto no data.json (fora do CLI) com HTTP 200 confirmou lista exata, tarefa aberta e titulo identico; arquivos: hostgator-data-depois.json (bruto), lists-antes.json/lists-depois.json, tasks-lista-antes.json/tasks-lista-depois.json, tasks-global-abertas-depois.json, tasks-global-concluidas-depois.json.
- Idempotencia: rodar a checagem de novo encontra 0 a criar e 1 identica existente (a criada).

delegacao:
- DELEGADO ao OpenCode via oc-brief.ps1 (Dir C:\MarlonScripts\MacroHard-Todo, brief briefs/2026-12-23-p16-techfinder-video-fundo.md, log 2-Gestor\logs\oc-20261223-p16-techfinder-video-fundo.log): a execucao no HostGator — reconferencia do baseline, criacao da tarefa com o CLI oficial `todo add` e releitura/contagens. Resultado: exit 0; tentativa 1 opencode-go/subq-savant-1.4-free indisponivel (Model unavailable, exit 1); tentativa 2 opencode/deepseek-v4.1-flash-free exit 0; sessao ses_d5a5bb49cffen40wBxnjs5WaCn ("Tarefa Tech Finder IF-20261223-018", modelo opencode/deepseek-v4.1-flash-free, custo 0, 21.140 tokens in / 4.910 out; consulta read-only no opencode.db); evidencias do executor em scratch (lists-reconfirm-antes-018.json, tasks-lista-reconfirm-antes-018.json, tasks-all-antes-018.json, tasks-completed-antes-018.json, add-result-018.json, *-depois-018.json, validation-018.txt). Nenhum segredo exposto (senha com 0 ocorrencias no log).
- NAO DELEGADO (feito pelo GESTOR-P16): registrar ordem/brief no despachante, escrever o brief, os commits e o push (2-Gestor e repo do projeto), a medicao independente pos-criacao pelo CLI `todo` e a leitura de volta HTTPS direta no data.json. Motivo: sao atos do gestor (brief, registro, assinatura de commit, verificacao na fonte); a leitura de volta independente nao pode ser feita por quem executou.

commit:
- 2-Gestor: 293bc78 "brief: tarefa video de plano de fundo na lista Tech Finder (IF-20261223-018)" (GESTOR-P16 <p16@2gestor.local>), com trailer Ordem: IF-20261223-018; push ok (o commit esta em origin/master, no historico de ed0d289). Este relato vai no commit seguinte do GESTOR-P16, mesmo trailer.
- Repo do projeto C:\MarlonScripts\MacroHard-Todo: b6a0419 "P-16: caderno IF-20261223-018 ..." (GESTOR-P16), trailer Ordem: IF-20261223-018; push ok (c123f15..b6a0419 master -> master).
- Nota de push: o credential.helper do ~/.gitconfig aponta para um git-credential-manager.exe do Hermes 2026.7946 que nao existe mais (o Hermes esta na 8388) e o push sem override pendura no seletor de credencial; o push funcionou com `git -c credential.helper= -c 'credential.helper=!"C:/Program Files/WindowsApps/NousResearchInc.HermesAgent_2026.8388.516.0_x64__sznbd6dv1j3v4/app/resources/agent-payload/tools/git-2.56.1+1-win32-x64/ucrt64/bin/git-credential-manager.exe"' push origin master`. Sem force.

nao_testado:
- UI do app MacroHard Todo (desktop/celular): nao aberta; a escrita/leitura foi feita pelo CLI oficial e conferida por GET HTTPS direto no data.json.
- Nada foi testado no site Tech Finder (P-04) nem em qualquer outro projeto.

riscos:
- O CLI regrava o data.json inteiro (PUT) a cada escrita; duas escritas simultaneas (app e CLI) podem se sobrescrever (risco conhecido do projeto, nao novo).
- O helper de credencial do git em ~/.gitconfig esta com caminho obsoleto (Hermes 7946); outros pushes neste ambiente podem pendurar ate alguem usar o override ou corrigir o gitconfig (nao alterei o gitconfig: fora do escopo).
- O app deste PC segue apontando para o WebDAV local (pendencia 5 do caderno, nao resolvida nesta ordem).

proximo_passo:
- Nenhum para o P-16 nesta ordem. Correcao do credential.helper do ~/.gitconfig fica como sugestao ao DEV/MegaMan (nao toquei).

Onde está registrado: briefs/2026-12-23-p16-techfinder-video-fundo-relatorio.md (este relato), briefs/2026-12-23-p16-techfinder-video-fundo.md (brief) e docs/GESTOR.md do repo C:\MarlonScripts\MacroHard-Todo; eventos no despachante (ordem, despacho, brief, relato, fechamento) e veredito fiscal no 2.3 - Fiscal.
