# Brief — T-052 · Bandeja (tray) por projeto + hub

**Projetos:** P-01 Hermes Mobile, P-05 Painel Hermes, P-06 Vigia CTM e
OpenCode Mobile. P-08 To Do entra só no ajuste de launcher, se o Marlon aprovar.
**Executor:** OpenCode
**Emitido por:** GESTOR (sessão de 2026-12-02)
**Natureza:** infraestrutura local. Sem deploy, sem cliente, sem mudança visível.
**Estado:** **APROVADO pelo Marlon em 2026-12-02.** Executar F0–F5 e F7.
F6 (P-08 To Do) fica **fora**: o Marlon não disse “inclui”.

> **v2 (02/12, resposta do Marlon):** cada projeto é independente — o tray mora
> dentro do repo do projeto e funciona sozinho se o projeto for baixado sozinho.
> Com dois ou mais projetos instalados, um hub mostra **um ícone só** com a lista
> dos projetos; clicar em um projeto abre o submenu dele. O v1 (uma pasta `_infra`
> central) está supersedido.

## Resultado esperado

1. **Projeto sozinho:** baixar o repo e dar duplo clique em
   `tray\Iniciar-Tray.vbs` → ícone do projeto na bandeja, com menu.
2. **Vários projetos:** rodar `tray\Instalar-Tray.ps1` em cada um → **um** ícone
   de hub na bandeja; o menu lista os projetos; cada projeto abre o submenu com
   estado, abrir, reiniciar, parar, autostart e logs.
3. **Nenhum CMD piscando:** `pythonw`/`CreateNoWindow` + launcher VBS oculto; as
   tarefas repetidas de 5/15 min são desabilitadas, com backup XML.
4. Cada projeto continua funcionando sem o hub; o hub é opcional e não é
   pré-requisito de nenhum serviço.

## Contexto já verificado (não re-investigue)

Medições de 2026-12-02, com `schtasks`, `netstat`, `tasklist`, `Get-ScheduledTask`
e leitura dos scripts:

| Tarefa | Gatilho | Executável | Diagnóstico |
|---|---|---|---|
| `Hermes Mobile - Servidor` | logon + repetição **5 min** | `powershell.exe ... Iniciar-Servidor.ps1 -Porta 80 -Foreground` | console; causa principal do pisca |
| `Hermes Mobile - Watchdog` | repetição **5 min** | o mesmo script, sem `-Foreground` | console; pisca a cada 5 min |
| `PainelHermes-Coletor` | repetição **15 min** | `python.exe ...\coletor.py` | console por alguns segundos; pisca |
| `PainelHermes-Painel` | logon + repetição **5 min** | `pythonw.exe scripts\garantir_painel.py` | sem console, mas repete |
| `VigiaP06` | logon | `pythonw.exe ...\vigia.py` | sem console; já usa `CREATE_NO_WINDOW` |
| `OpenCode Mobile - Iniciar` | logon | `powershell.exe ...\Iniciar-Mobile.ps1 -SoServidor -NoPause` | última execução 25/11, resultado **1**; serviço está no ar hoje |
| `AgendadorToDo-KeepAlive` | semanal | `python.exe ...\keepalive.py --refresh` | console uma vez por semana |

Portas e donos: `127.0.0.1:80` (python do app Hermes, PID 16144),
`127.0.0.1:8787` (pythonw, PID 23716), `127.0.0.1:8788` (pythonw, PID 1400),
`127.0.0.1:9120` (python do app Hermes). O `hermes.exe` resolve em
`C:\Program Files\WindowsApps\NousResearchInc.HermesAgent_...\app\resources\agent-payload\bin\hermes.exe`;
usar `Get-Command hermes` e esse fallback.

**OpenCode Mobile — diagnóstico feito em 02/12:** o serviço está no ar em
`http://127.0.0.1:28894` (`opencode-cli.exe service status`), o `service.json` tem
senha (43 caracteres) e o Tailscale Serve já aponta a raiz do tailnet para 28894
(e 8443 para a porta 80 do Hermes, 8444 para 9120). O CLI está em
`%APPDATA%\ai.opencode.desktop\cli\2.4.2-x64\opencode-cli.exe`; o projeto resolve
a maior versão em `scripts\lib\common.ps1`. O exit 1 da tarefa de 25/11 tem como
**hipótese** falha de ordem de boot (serviço/Tailscale ainda não prontos no logon);
a tarefa não guarda log, então o motivo exato **não foi provado**. A correção é o
tray com retry; **não alterar** `Iniciar-Mobile.ps1`.

O Startup tem `Hermes_Gateway.vbs` (gateway do próprio Hermes Agent, VBS oculto,
não pisca) e `liga-hotspot.ps1` (não é executado pelo Startup). **Fora do escopo.**
`hermes_cleanup_conversa.*` é resíduo de limpeza concluída; a tarefa não existe mais.

Teste de viabilidade: `pystray/Pillow` funcionam, mas **não serão usados** nesta
v2. A exigência “baixar o projeto e funcionar” fez escolher **PowerShell 5.1 +
WinForms `NotifyIcon`**, que não tem dependência externa, não precisa de venv e
roda em qualquer Windows com PowerShell. Os ícones `.ico` são gerados uma vez com
Pillow e **commitados**; o runtime não depende de Python para o tray.

## Arquitetura

### Por projeto — pasta `tray/` no repo

Cada projeto ganha uma pasta autossuficiente (o mesmo núcleo, copiado em cada um):

```
<projeto>/tray/
  Iniciar-Tray.vbs        # standalone: duplo clique, sem instalar nada
  tray.ps1                # modo standalone (um ícone)
  hub.ps1                 # modo hub (lista de projetos)
  tray_core.ps1           # ícone, menu, watchdog, start/stop, log, JSON
  Instalar-Tray.ps1       # registra no hub + cria o VBS de autostart
  Remover-Tray.ps1        # tira do hub; opcional remover autostart
  manifest.json           # contrato de dados do projeto
  icons/app.ico           # ícone do projeto (commitado)
  icons/hub.ico           # ícone do hub (commitado, igual em todos)
  README.md               # standalone, hub, logs, remover
```

O núcleo é **vendorizado**: duplicação é o preço da independência. Atualizar o
núcleo = copiar `tray_core.ps1`/`hub.ps1` para cada repo e commitar em cada um.
Nada no serviço do projeto é alterado; o tray só chama o que já existe.

### Modo standalone (projeto sozinho)

`Iniciar-Tray.vbs` roda `tray.ps1` com caminho relativo ao próprio VBS, via
`wscript` + `sh.Run "...", 0, False` (sem console). O `tray.ps1` lê o
`manifest.json` ao lado, mostra o ícone do projeto, inicia o serviço se a porta
não responder, e roda o watchdog. Se o hub já estiver rodando (mutex
`Local\TrayProjectsHub`), o standalone sai e loga “hub ativo”; evita dois ícones.

### Modo hub (vários projetos)

`Instalar-Tray.ps1`:
1. Cria `%LOCALAPPDATA%\TrayProjects\app\` e copia para lá o núcleo e o hub
   (caminho estável, independente da pasta do projeto).
2. Registra o `manifest.json` do projeto em
   `%LOCALAPPDATA%\TrayProjects\registry.json` (dedupe por `id`).
3. Cria/atualiza `%APPDATA%\...\Startup\TrayProjects.vbs` apontando para o hub
   estável, oculto.
4. Sobe o hub agora (oculto) se ele não estiver rodando.
5. `-Remover` tira o registro; se o registro ficar vazio, remove o VBS e para o
   hub. Não apaga a pasta `tray/` do projeto.

**Um projeto registrado:** o hub usa o ícone e o menu do projeto — a experiência é
a mesma do standalone. **Dois ou mais:** um ícone de hub (grade de 4 cores); o
menu lista os projetos; cada item tem submenu com as ações. O hub relê o registro
ao abrir o menu, então instalar/remover projeto não exige reiniciar o hub.

**Mutex** `Local\TrayProjectsHub` garante um hub só. O hub grava
`pids.json` com os processos que iniciou; ao reiniciar, adota um PID vivo cujo
executável bata com o manifesto (senão, inicia de novo). Serviço que responde e
não tem PID adotado é **“no ar (externo)”**; “Parar” fica oculto. Isso protege o
`hermes serve` do app e qualquer processo que o tray não subiu.

### Manifesto (contrato de dados)

Exemplo (P-05; caminhos absolutos, JSON UTF-8):

```json
{
  "id": "painel-hermes",
  "nome": "Painel Hermes",
  "icone": "icons/app.ico",
  "abrir": "http://127.0.0.1:8787/",
  "health": { "tipo": "http", "url": "http://127.0.0.1:8787/", "timeout_s": 2 },
  "servico": {
    "iniciar": ["pythonw.exe", "scripts\\garantir_painel.py"],
    "cwd": "C:\\MarlonScripts\\5-Painel-Hermes",
    "gerenciar": true
  },
  "agenda": {
    "a_cada_min": 15,
    "comando": ["python.exe", "scripts\\coletor.py"],
    "log": "coletor.log"
  },
  "autostart_padrao": true
}
```

`health.tipo` aceita `http` (URL fixa) e `command` (roda um comando e extrai a
URL por regex — usado pelo OpenCode Mobile, cujo `service status` imprime
`http://127.0.0.1:28894`). `agenda` é opcional; o P-05 usa para o coletor.
`servico.iniciar` é uma lista argv, sem shell, para evitar aspas e injeção.

### Menu (por projeto)

- `Hermes Mobile — no ar (127.0.0.1:80)` (estado, desabilitado)
- `Abrir no navegador`
- `Reiniciar serviço`
- `Parar serviço` (só se o tray for dono)
- `Iniciar com o Windows` (checkbox; grava `state.json`)
- `Abrir pasta de logs`
- `Sair`

P-05 acrescenta `Coletar agora`. Queda: ícone vermelho, notificação única,
reinício com backoff 5 s / 15 s / 60 s / 5 min; cada transição no log. O hub tem
`Atualizar lista` e `Sair do hub` (os serviços continuam; parar é por projeto).

### Ícones (gerar uma vez, commitar)

| Projeto | Fundo | Símbolo |
|---|---|---|
| Hermes Mobile | `#0B1F3A` | `H` branco com arco azul `#3B82F6` |
| Painel Hermes | `#0B2E1F` | três barras verdes `#22C55E` |
| Vigia P-06 | `#2A1A05` | olho âmbar `#F59E0B` |
| OpenCode Mobile | `#1E1B2E` | `</>` roxo `#8B5CF6` |
| Hub | `#111827` | grade 2×2 nas quatro cores |

Gerar 16/32/48/64 com Pillow (já instalado); commitar os `.ico`; o runtime não
gera ícone e não importa Pillow.

## Fases

### F0 — Backup e inventário

1. `tray/backup/` em cada projeto (ou `%LOCALAPPDATA%\TrayProjects\backup`).
2. Para cada uma das 7 tarefas: `schtasks /query /tn "<nome>" /xml` → XML.
   Conferir 7 arquivos não vazios.
3. `netstat -ano` + `Get-Process` → `estado-inicial.txt`.

**Aceite:** 7 XMLs + estado inicial; nada alterado.

### F1 — Núcleo + P-06 (piloto)

1. Implementar `tray_core.ps1`, `tray.ps1`, `hub.ps1`, `Iniciar-Tray.vbs`,
   `Instalar-Tray.ps1`, `Remover-Tray.ps1`, `manifest.json`, ícones e README no
   repo do P-06 (`81 - Alerta Planejamento Missionario CTM`).
2. `manifest.json`: health `http://127.0.0.1:8788/`; iniciar
   `pythonw.exe scripts\vigia.py`; cwd do projeto.
3. Testar **standalone** primeiro: duplo clique em `Iniciar-Tray.vbs`; ícone do
   vigia; menu; log. Sem hub ainda.
4. Desabilitar `VigiaP06` (`schtasks /change /disable`).
5. Matar o vigia atual (PID 1400) e medir o retorno do `8788` sob o tray.
6. Rodar `Instalar-Tray.ps1`; conferir o VBS no Startup e o hub com um projeto
   usando o ícone do vigia.

**Aceite:** `8788` volta em ≤ 60 s; tarefa `Disabled`; um ícone (vigia) antes do
hub e um ícone (hub = vigia) depois; log sem console; commit no repo do P-06.

### F2 — P-05 Painel Hermes

1. Copiar a pasta `tray/` para o repo do P-05; manifest com:
   `servico.iniciar = ["pythonw.exe", "scripts\\garantir_painel.py"]` e
   `agenda = 15 min / python.exe scripts\\coletor.py`.
2. Desabilitar `PainelHermes-Coletor` e `PainelHermes-Painel`.
3. Matar o painel atual (PID 23716); o tray inicia e assume.
4. Menu `Coletar agora`: rodar o coletor uma vez, sem console; conferir linha nova
   em `dados/stats.jsonl`.
5. `Instalar-Tray.ps1`; o hub agora lista P-06 + P-05 (um ícone só).

**Aceite:** `8787` volta em ≤ 60 s; duas tarefas `Disabled`; coleta grava amostra;
hub lista os dois projetos; nenhum console.

### F3 — P-01 Hermes Mobile

1. Copiar `tray/` para `1-Mini-Projetos\Hermes-Mobile`; manifest:
   health `http://127.0.0.1/api/status`; iniciar
   `hermes.exe serve --host 127.0.0.1 --port 80 --skip-build`; cwd
   `%LOCALAPPDATA%\hermes`; resolver o exe por `Get-Command hermes` + fallback.
2. Desabilitar `Hermes Mobile - Servidor` e `Hermes Mobile - Watchdog`.
3. **Não matar** o PID 16144. O tray mostra “no ar (externo)” até o próximo logon;
   depois do reboot ele inicia e assume.
4. `Instalar-Tray.ps1`; o hub lista os três.

**Aceite:** duas tarefas `Disabled`; `api/status` 200; estado “externo” registrado;
o gerenciamento pelo tray fica documentado como **pendente de reboot** (não testar
matando o servidor do celular).

### F4 — OpenCode Mobile

1. Copiar `tray/` para o projeto em OneDrive; manifest:
   `health.tipo = "command"` com
   `["<exe>", "service", "status"]` e regex `http://127\.0\.0\.1:(\d+)`;
   `servico.iniciar` chama o `Iniciar-Mobile.ps1 -SoServidor -NoPause` existente
   (hidden, `CreateNoWindow`), com retry/backoff; `abrir` = URL local do service.
   O exe é resolvido pela maior versão em `%APPDATA%\ai.opencode.desktop\cli`.
2. Desabilitar `OpenCode Mobile - Iniciar`.
3. Testar: o serviço já está no ar (28894); o tray mostra verde. Matar? **Não** —
   é o serviço que o celular pode usar; testar só o status e o log.
4. `Instalar-Tray.ps1`; o hub lista os quatro.

**Aceite:** tarefa `Disabled`; tray verde em 28894; **nenhuma alteração** em
`Iniciar-Mobile.ps1`; diagnóstico do exit 1 registrado como ordem de boot.

### F5 — Hub: dois projetos, um ícone, lista

1. Com P-06 + P-05 + P-01 + OpenCode registrados, conferir **um** ícone de hub e
   o menu com os quatro.
2. Cada submenu: estado, abrir, reiniciar, parar, autostart, logs; P-05 com
   `Coletar agora`.
3. Remover um projeto (`Remover-Tray.ps1`) sem apagar a pasta; o hub relê e some
   com o item; com um só, o ícone vira o do projeto restante.
4. Conferir `registry.json`/`state.json` e que o autostart desliga/liga o serviço
   no logon (testar com `state.json`, sem reiniciar o PC).

**Aceite:** um ícone, quatro submenus; remoção reflete no menu; com um projeto, o
ícone é o do projeto; nenhum console.

### F6 — P-08 To Do (só se o Marlon aprovar)

Trocar **só a ação** da tarefa `AgendadorToDo-KeepAlive` para `pythonw.exe`,
mantendo argumentos/diretório. Rodar `schtasks /run` e conferir que não há console
e que o keepalive continua logando. Se o `keepalive.py` escrever em `stdout` e
quebrar com `pythonw` (`sys.stdout is None`), usar um VBS oculto que chama
`python.exe` com a janela 0; **não** alterar o código do P-08 sem necessidade.

**Aceite:** sem console no `schtasks /run`; comportamento do keepalive preservado;
motivo registrado se ficar em VBS.

### F7 — Verificação e relatório

1. Monitor de 30 min a cada 2 s:
   `Get-Process conhost,cmd,powershell,python | Where MainWindowHandle -ne 0`;
   CSV em `%LOCALAPPDATA%\TrayProjects\logs\monitor-janelas.csv`.
2. `schtasks /query` das tarefas: `Disabled` (exceto P-08, se aprovado).
3. HTTP 200 em 80, 8787, 8788 e 28894; queda/retorno em P-05 e P-06.
4. VBS no Startup; hub vivo; ícones (teste visual do Marlon).
5. Commit em cada repo tocado, com `git add` por caminho explícito (nunca
   `git add -A`/`commit -a`) e assinatura própria por repo:
   `OPENCODE-TRAY-P06`, `OPENCODE-TRAY-P05`, `OPENCODE-TRAY-P01`,
   `OPENCODE-TRAY-MOBILE`. Nunca a identidade do Marlon. Sem push.

**Aceite:** 0 janelas novas; serviços no ar; hub com a lista; logs sem segredo;
commits por repo.

## Proibido tocar

- `Hermes_Gateway.vbs`, o gateway do Hermes Agent e o app em `WindowsApps`.
- `hermes_cleanup_conversa.*`, `liga-hotspot.ps1`, `Ollama.lnk`, `ShareX.lnk`.
- Código de serviço dos projetos (só adicionar `tray/`); não alterar
  `Iniciar-Mobile.ps1`, `vigia.py`, `painel.py`, `coletor.py`, `hermes serve`.
- Tarefas agendadas: **desabilitar**, nunca apagar; sem `--amend`/`push`; sem
  `git add -A`; sem commit com a identidade do Marlon.
- Não matar o PID 16144 (Hermes Mobile) nem o serviço OpenCode do celular.
- Não usar `python.exe`/`powershell.exe` visível; nada de `Start-Process` sem
  `CreateNoWindow`/VBS oculto.
- Não abrir navegador sozinho; não fazer deploy; não usar admin.

## Critério de aceite final

1. Projeto sozinho: `Iniciar-Tray.vbs` mostra o ícone do projeto e o menu, sem
   console, sem instalar nada.
2. Vários: **um** ícone de hub com a lista; cada submenu funciona; remover um
   projeto atualiza a lista; com um, o ícone é o do projeto.
3. **0** janelas de console novas por 30 min (CSV).
4. Tarefas repetidas `Disabled`; backup XML dos 7 existe.
5. P-05 e P-06 voltam em ≤ 60 s após queda simulada; P-01 fica “externo” até o
   reboot (documentado).
6. OpenCode Mobile verde em 28894, sem alteração no script do projeto.
7. `git log`/`git status` limpos em cada repo tocado; sem push.

## Não testado por construção

- Clique real nos menus (teste do Marlon; o executor entrega o log).
- Ícone após reiniciar o Explorer (se sumir, reabrir o launcher; não prometer
  persistência que o shell não dá).
- P-01 gerenciando o processo (só após reboot; matar o PID 16144 é proibido).
- Notificação de balão se as notificações do Windows estiverem desativadas.

## Rollback

1. `schtasks /change /tn "<nome>" /enable` em cada tarefa.
2. `Remover-Tray.ps1` em cada projeto; se o registro ficar vazio, o VBS do Startup
   e o hub são removidos.
3. Encerrar o hub pelo menu ou `taskkill` no PID do `powershell.exe` do hub.
4. Nenhum serviço do projeto foi alterado; as pastas `tray/` podem ficar.
5. XML guardado permite recriar tarefa: `schtasks /create /xml ... /tn ...`.

## Contrato de retorno

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo`

Cada número com o comando que o produziu. Sem “deve estar funcionando”: ou o
comando respondeu, ou entra em `nao_testado`.
