RESULTADO: PARCIAL COM MUDANCA DE RUMO CUMPRIDA. (1) As 12 tarefas aprovadas foram criadas no HostGator e lidas de volta pelo CLI oficial `todo`; contagens 492 -> 504, Distrito 19 -> 30, lista nova 0 -> 1, nenhuma tarefa preexistente perdida ou com dado alterado. (2) O encerramento do WebDAV local NAO foi efetivado: a ordem mudou o rumo para o HostGator, mas o servidor local continua VIVO (o MegaMan disse que finalizou o `pythonw` PID 23472, mas ha outro processo escutando) e o app deste PC esta apontado para ele, nao para o HostGator. Nada foi revertido no app.

status: parcial (tarefas: concluido e verificado; encerramento do WebDAV local: nao efetivado, pendente de decisao do DEV)
order_id: IF-20261223-003 (a ordem anterior; esta correcao mudou o rumo dela)

arquivos_alterados:
- C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-hostgator-12-tarefas-relatorio.md (este relato, novo)
- C:\MarlonScripts\MacroHard-Todo\docs\GESTOR.md (caderno do projeto: registro desta ordem)
- Nenhum arquivo de codigo. Nenhum dado apagado ou sobrescrito. O data.json do HostGator so recebeu 12 tarefas novas + 1 lista nova (o CLI faz PUT do documento inteiro; ver "preexistentes" abaixo).

comandos_executados (cwd e saida crus em C:\Users\Marlon\AppData\Local\hermes\profiles\macrohard-p16\cache\scratch\p16-ev\raw\, fora de repo):
- Segredos lidos em runtime do p16-hostgator-secrets.txt para TODO_WEBDAV_URL/USER/PASSWORD (nunca impressos; a senha saiu como <REDACTED> em toda saida).
- todo --version -> 0.4.2
- todo lists --json -> 38 listas antes ("📆 Planejamento Semanal (AGENDAR)" list_4e6bf149..., "👨‍🏫 Distrito 48B POR6" list_3233e4c8...), 39 depois (+ "📆 Planejamento Semanal" list_4b98f475-71cf-4097-8fe4-8e466cc4ca8d, titulo byte a byte igual ao pedido: 25 bytes, sha256 009ef19a...)
- todo tasks --json e todo tasks --completed --json -> 364 abertas + 128 concluidas = 492 unicas antes
- todo tasks --list <id> --json (duas listas) -> conferencia de duplicadas por titulo exato: 0 duplicadas das 12
- todo list add "📆 Planejamento Semanal" --confirm --json -> ok
- todo add "<titulo>" --list <id> --json (12 vezes, uma a uma, no loop sobre titulos-12.tsv) -> 12x ok=true
- todo tasks --list list_4b98f475... --json e todo tasks --list list_3233e4c8... --json (leitura de volta)
- todo tasks --json + todo tasks --completed --json (contagens depois)
- curl GET autenticado https://techfinder.dev.br/macrohard-dav/mht/MacroHardTodo/data.json -> HTTP=200 bytes=382380 (antes: 370.942)
- netstat/ss + curl PROPFIND 401 em http://127.0.0.1:8789/mht/ e https://marlon-dell-pc.tail6ded59.ts.net:8445/mht/

evidencia:
A) 12 criadas, com id e titulo (leitura de volta do proprio CLI, campo updatedBy = hermes-gestor-p16):
- task_7b6940fd-10b2-4df8-8c35-174324e8a482 | 👞 Engraxar o sapato  (list_4b98f475-71cf-4097-8fe4-8e466cc4ca8d)
- task_dfd798b5-8388-4894-a744-2c14de04e1f9 | ⛪ Avisar o distrito sobre o Templo de amanhã cedo (cafeteria 07:00)
- task_fc24e2a2-af69-4090-9f63-5592463d7595 | ⏰ Tempo de companheiro é pra modelos de Experiência, SOMENTE nisso
- task_0521e549-eae2-45ba-916e-4d3668db73b9 | 📵 Facebook está proibido, somente Experiencia e família
- task_f48bf43a-798d-43c8-b2be-a1bb14c76ba3 | 🙏 Oração com tu, teu tua!!
- task_73771bbd-a2e0-4e9b-8a5d-50238f3c5f9c | 🙏 Oração é nós em grupo
- task_972b9025-be09-4113-9c0e-e3dad2b0f3c4 | 📢 INFORMAR:
- task_995abbde-5ca2-4e78-bd63-5a892c94dcba | ✝️ em nome de Jesus Crsito, amém, tornar mais sagrado. não usar, à não ser se for oficial
- task_e08ad3c0-60a5-4d7a-ab61-ba20f217d442 | 💍 Não mais que um brinco
- task_08e0c98b-eb81-4477-86f4-74ed1849c5e6 | 🎯 Prática SOMENTE do respectivo necessário na hora
- task_ba0396de-1a48-4eb2-a8cd-be42faa8fc8f | ✏️ Corrija durante a prática
- task_92099a1f-8768-4f64-9640-d8832b771a3b | ⏱️ Defina começo e fim da prática
   (11 na Distrito, 1 na Planejamento Semanal; grafias "Crsito", "Experiencia", "à não ser", "!!" e ":" preservadas; 12/12 conferidas como titulo EXATO)

B) Contagens antes -> depois (CLI, depois tambem no data.json):
- total de tarefas: 492 -> 504 (abertas 364 -> 376, concluidas 128 -> 128)
- Distrito 48B POR6: 19 -> 30 tarefas
- Planejamento Semanal (nova): 0 -> 1
- listas: 38 -> 39 no CLI (o data.json tem 40 listas: 1 listada como deletada que o CLI nao mostra; 39 -> 40 no arquivo)

C) Preexistentes:
- 492/492 ainda presentes (0 sumidas).
- No CLI, 0 alteradas. No arquivo data.json, o campo "kind" das preexistentes foi materializado ("todo") pelo CLI ao regravar o documento: diff de campo = {"kind": 491 tarefas}; nenhum outro campo mudou (titulos, listas, completed, notas, ids, deviceId intactos). E efeito do PUT do documento inteiro pelo CLI, nao uma perda de dado.

D) HostGator data.json: GET autenticado HTTP=200, 382.380 bytes depois (370.942 antes), schemaVersion 1, deviceId dev_mxyr1bke-rdfv88vj preservado, settings.webdavUrl = https://techfinder.dev.br/macrohard-dav/mht preservado, 40 listas (39 vivas + 1 deletada), 504 tarefas. Nada recriado, nada sobrescrito com o todo-data.json local; nao houve seed.

E) Encerramento do WebDAV local (a parte NAO efetivada):
- netstat -ano: TCP 127.0.0.1:8789 LISTENING PID 37336; TCP 100.76.44.54:8445 LISTENING PID 7260 (tailscaled)
- PowerShell Win32_Process PID 37336: pythonw.exe "C:/Users/Marlon/AppData/Local/Programs/MacroHard-Todo-Local/webdav_server.py --env C:/Users/Marlon/AppData/Local/Programs/MacroHard-Todo-Local/webdav.env", criado 23/12 02:16:29
- tailscale serve status: https://...:8445 -> proxy http://127.0.0.1:8789 (mapping presente)
- curl PROPFIND sem auth: 401 tanto em 127.0.0.1:8789/mht/ quanto em ...ts.net:8445/mht/
- sync-data local: C:\Users\Marlon\AppData\Local\Programs\MacroHard-Todo-Local\sync-data so tem mht\MacroHardTodo\attachments\ (attachments vazia, mtime 02:50 de 22/12) e mht com mtime 01:04; find -name data.json -> 0 arquivos. CONFIRMADO: nada foi escrito localmente.
- App deste PC (todo-data.json, mtime 02:22): webdavUrl = https://marlon-dell-pc.tail6ded59.ts.net:8445/mht (NAO o HostGator), webdavUser marlon, lastSyncAt 1798003343116 (02:22:23), lists 40, tasks 504, deviceId dev_846662bc-e625-4206-acee-49e6f50a2db0. O app synchronizou com o servidor LOCAL (por isso ja tem a lista nova e as 12) e o app.log (02:15-02:17) repete webdav_download failed para a URL Tailscale: error sending request.
- Autostart ativo: atalho "MacroHard Todo - Sincronizacao.lnk" em ...\Start Menu\Programs\Startup\ e "MacroHard Todo" em HKCU\...\Run -> o servidor voltou as 02:16 mesmo apos o MegaMan finalizar o PID 23472.

nao_testado:
- Celular/Android fisico (APK): nao testado.
- Test connection / Save & Sync na UI do app apontando para o HostGator: nao clicado; o app deste PC nunca chegou a baixar do HostGator.
- Nao apaguei nem desliguei o servidor local nem o autostart nem o mapping 8445 (ver Q-1).

riscos:
- O app deste PC nao baixa do HostGator ("error sending request" no app.log para a URL configurada); enquanto isso ele sincroniza com o servidor local vivo, que e um segundo servidor de dados nao oficializado.
- O servidor local e o mapping tailscale :8445 continuam ligados e voltam no boot (autostart). Enquanto existirem dois servidores, o app pode escrever no local e o celular pode ler do local.
- O CLI regrava o data.json inteiro a cada escrita (materializou "kind"); duas escritas simultaneas (app e CLI) podem se sobrescrever.
- O custo de abrir a ordem: o veredito seq 122 (IF-20261223-003) pausou o P-16 com F2 grave (commit 51fb925, da IF-20261223-002 ainda aberta, caiu no intervalo base..HEAD do despacho desta) + F5 leve (sem relato no momento da auditoria). Registrei uma excecao F2 escopada em IF-20261223-003 citando a sobreposicao; a decisao final e do DEV. O fechamento formal no despachante nao foi feito.

proximo_passo:
- Q-1 (DEV decide): desligar o servidor local + mapping 8445 + autostart e apontar o app deste PC para o HostGator (Settings -> WebDAV Sync -> https://techfinder.dev.br/macrohard-dav/mht, usuario marlon) ou manter o local como fallback? A ordem diz para oficializar SO o HostGator, mas tambem diz para nao reverter nada no app e nao dar ordem de matar processo.
- Q-2 (DEV decide): a lista pedida "📆 Planejamento Semanal" ja tem irma "📆 Planejamento Semanal (AGENDAR)" (16 tarefas). Criei a lista com o titulo exato pedido e NAO renomeei nem apaguei a (AGENDAR). Renomear, mesclar ou manter as duas?
- Q-3 (DEV decide): como fechar a IF-20261223-003 no despachante dado o F2 da outra ordem e o F5 da falta de relato? Depois deste relato registrado, o F5 se resolve; o F2 depende da IF-20261223-002 fechar ou de um precedente/excecao aprovada.

Onde está registrado: briefs/2026-12-23-p16-hostgator-12-tarefas-relatorio.md (este relato) e docs/GESTOR.md do repo C:\MarlonScripts\MacroHard-Todo.

Quem executou: as 12 tarefas no HostGator foram feitas por MIM (GESTOR-P16) rodando o CLI `todo` localmente, porque o OpenCode esta BLOQUEADO nesta maquina (EPERM ao spawnar processo externo, sessao ses_d5eb82799ffeNwqFozJ6CohoHG, 02:02-02:06, nada alterado). Nada desta ordem foi delegado. O brief antigo briefs/2026-12-23-p16-sync-webdav-e-tarefas.md continua untracked e nao foi commitado (pertence a IF-20261223-003, ordem superada).
