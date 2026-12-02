# Brief — T-052 · Bandeja (tray) para os processos de fundo

**Projetos:** transversal — P-01 Hermes Mobile, P-05 Painel Hermes, P-06 Vigia CTM;
P-08 To Do (ajuste opcional) e OpenCode Mobile (diagnóstico condicional).
**Executor:** OpenCode
**Emitido por:** GESTOR (sessão de 2026-12-02)
**Natureza:** infraestrutura local. Sem deploy, sem cliente, sem mudança visível ao cliente.
**Estado:** plano apresentado ao Marlon; **execução só depois da aprovação dele**.

## Resultado esperado

Nenhuma janela de console (CMD) piscando. Cada serviço de fundo passa a ter um
ícone próprio na bandeja do Windows, com menu para ver o estado, abrir o painel,
reiniciar, parar e desativar a inicialização automática. O tray vira o watchdog;
as tarefas agendadas que repetem a cada 5/15 min são desabilitadas (não apagadas).

## Contexto já verificado (não re-investigue)

Medido nesta máquina em 2026-12-02, com `schtasks`, `netstat`, `tasklist` e leitura
dos scripts:

| Tarefa | Gatilho | Executável | Diagnóstico |
|---|---|---|---|
| `Hermes Mobile - Servidor` | logon + repetição **5 min** | `powershell.exe ... -File Iniciar-Servidor.ps1 -Porta 80 -Foreground` | console; causa principal do pisca |
| `Hermes Mobile - Watchdog` | repetição **5 min** | o mesmo script, sem `-Foreground` | console; pisca a cada 5 min |
| `PainelHermes-Coletor` | repetição **15 min** | `python.exe ...\coletor.py` | console por alguns segundos; pisca |
| `PainelHermes-Painel` | logon + repetição **5 min** | `pythonw.exe scripts\garantir_painel.py` | sem console, mas repete |
| `VigiaP06` | logon | `pythonw.exe ...\vigia.py` | sem console; já usa `CREATE_NO_WINDOW` nos subprocessos |
| `OpenCode Mobile - Iniciar` | logon | `powershell.exe ...\Iniciar-Mobile.ps1 -SoServidor -NoPause` | última execução 25/11, resultado **1**; não há serviço OpenCode escutando |
| `AgendadorToDo-KeepAlive` | semanal | `python.exe ...\keepalive.py --refresh` | console uma vez por semana; P-08 |

Portas e donos agora: `127.0.0.1:80` (python do app Hermes, PID 16144),
`127.0.0.1:8787` (pythonw, PID 23716), `127.0.0.1:8788` (pythonw, PID 1400),
`127.0.0.1:9120` (python do app Hermes, webapp). O `hermes.exe` resolve por
`C:\Program Files\WindowsApps\NousResearchInc.HermesAgent_...\app\resources\agent-payload\bin\hermes.exe`;
usar `shutil.which("hermes")` e esse fallback.

O Startup tem `Hermes_Gateway.vbs` (gateway do **próprio Hermes Agent**, launcher VBS
oculto, não pisca) e `liga-hotspot.ps1` (não é executado pelo Startup). **Nada disso
entra no escopo.** O `hermes_cleanup_conversa.*` da raiz é resíduo de uma limpeza já
concluída; a tarefa `Hermes-Cleanup-Conversa` não existe mais.

Teste de viabilidade feito: `pystray 0.19.5` + `six 1.17` + `Pillow 13.0` importam e
geram `.ico` no Python 3.11 (`C:\Users\Marlon\AppData\Local\Programs\Python\Python311`).
O shell do Hermes injeta um `PYTHONPATH` que quebra o Pillow; **todo comando de teste
do tray deve rodar com `PYTHONPATH=` vazio**, e o processo iniciado pelo VBS não herda
esse `PYTHONPATH` (ele não está no ambiente do usuário).

## Desenho

Pasta nova, fora dos repos de projeto: `C:\MarlonScripts\_infra\tray`.

```
_infra/tray/
  venv/                      pystray, six, pillow (Python 3.11)
  tray_base.py               base comum: ícone, menu, watchdog, log, subprocesso sem janela
  run_hermes_mobile.py       P-01
  run_painel_hermes.py       P-05
  run_vigia_p06.py           P-06
  run_opencode_mobile.py     condicional (só se a fase F5 for aprovada)
  icons/                     .ico por projeto, gerados por tools/gerar_icones.py
  logs/                      um log por tray, rotação 1 MB x 3
  backup/                    XML das tarefas antes de desabilitar
  Iniciar-HermesMobile.vbs   launcher oculto (wscript, sh.Run ..., 0, False)
  Iniciar-PainelHermes.vbs
  Iniciar-VigiaP06.vbs
```

**Um processo `pythonw.exe` por projeto**, iniciado por um VBS no Startup. Vantagem:
`pythonw` não cria console por construção, cada tray cai sozinho e pode ser reiniciado
sem derrubar os outros. `python.exe` é proibido em qualquer caminho de fundo.

**Configuração de cada tray** (no topo do `run_*.py`): nome, porta, URL de health,
comando de início, diretório de trabalho, intervalo do watchdog (30 s), comando de
coleta (só P-05). Sem `psutil`: para saber se o serviço é "externo", basta a porta
responder e o tray não ter um `Popen` vivo. Se a porta responde e o tray não iniciou
o processo, o menu mostra **"no ar (externo)"** e **não** oferece "Parar" — isso evita
matar o `hermes serve` que o Hermes Agent já subiu.

**Menu de cada ícone:**

- `Hermes Mobile — no ar (127.0.0.1:80)` (linha de estado, desabilitada)
- `Abrir no navegador`
- `Reiniciar serviço`
- `Parar serviço` (só quando o tray é dono do processo)
- `Iniciar com o Windows` (checkbox; cria/remove o VBS do Startup)
- `Abrir pasta de logs`
- `Sair`

Queda detectada: ícone vermelho, uma notificação de balão, reinício com backoff
(5 s, 15 s, 60 s, depois 5 min). O log registra `inicio`, `queda`, `reinicio`, `parada`
e o motivo. `Sair` encerra o serviço **somente se o tray for o dono**; se for externo,
só encerra o tray.

**Ícones** — gerar com Pillow, sem arte externa, legíveis a 16×16:

| Projeto | Fundo | Símbolo |
|---|---|---|
| Hermes Mobile | `#0B1F3A` | `H` branco com arco azul `#3B82F6` |
| Painel Hermes | `#0B2E1F` | três barras verdes `#22C55E` |
| Vigia P-06 | `#2A1A05` | olho âmbar `#F59E0B` |
| OpenCode Mobile | `#1E1B2E` | `</>` roxo `#8B5CF6` (só se F5 existir) |

## Fases

### F0 — Backup e inventário (antes de qualquer mudança)

1. Criar `_infra/tray/backup/`.
2. Para cada tarefa da tabela acima: `schtasks /query /tn "<nome>" /xml` → arquivo
   `<nome>.xml` em `backup/`. Conferir que os 7 XMLs existem e não estão vazios.
3. Registrar `netstat -ano` e `Get-Process` num `backup/estado-inicial.txt`.

**Aceite:** 7 XMLs + estado inicial; nada alterado ainda.

### F1 — TraySuite base

1. Criar a pasta, o `venv` e instalar `pystray`, `six`, `pillow`.
2. `tools/gerar_icones.py` gera os `.ico` (16/32/48/64) em `icons/`.
3. `tray_base.py` com: `pystray.Icon`, menu, log rotativo, watchdog em thread,
   `subprocess.Popen(..., creationflags=CREATE_NO_WINDOW)`, checagem HTTP com timeout
   de 2 s, notificação, e os helpers de VBS do Startup.
4. Os três (`run_*.py`) em **modo observador**: não iniciam nada; só leem a porta e
   mostram o estado. Rodar com `pythonw.exe` e conferir os três ícones.
5. Criar os três VBS no Startup **só depois** de o modo observador passar; antes,
   deixar os `.vbs` fora do Startup para não duplicar.

**Aceite:** 3 ícones visíveis; log `suite iniciada`; nenhum console; nenhum serviço
iniciado pelo tray ainda.

### F2 — P-01 Hermes Mobile

1. `run_hermes_mobile.py`: health `http://127.0.0.1/api/status`, início
   `hermes.exe serve --host 127.0.0.1 --port 80 --skip-build`, cwd `%LOCALAPPDATA%\hermes`,
   log em `logs/hermes-mobile.log`.
2. Desabilitar `Hermes Mobile - Servidor` e `Hermes Mobile - Watchdog`
   (`schtasks /change /tn "<nome>" /disable`), **não apagar**.
3. O servidor atual continua no ar como "externo" (o tray não mata o processo do app).
   O tray assume a gestão no próximo logon.

**Aceite:** as duas tarefas `Disabled`; tray mostra "no ar (externo)"; log correto.
**Não testar matando o PID 16144** — é o servidor que o celular usa.

### F3 — P-05 Painel Hermes

1. `run_painel_hermes.py`: health `http://127.0.0.1:8787/`; início via
   `pythonw.exe scripts\garantir_painel.py` (reutiliza o lock e a lógica idempotente
   existentes); coletor a cada 15 min com `python.exe scripts\coletor.py`,
   `CREATE_NO_WINDOW`, stdout/stderr em `logs/coletor.log`.
2. Menu `Coletar agora` roda o coletor uma vez e loga o resultado.
3. Desabilitar `PainelHermes-Coletor` e `PainelHermes-Painel`.
4. Teste destrutivo controlado: matar o `pythonw` do painel (PID atual 23716) e medir
   o tempo até `8787` responder 200 de novo.

**Aceite:** as duas tarefas `Disabled`; `8787` volta em **≤ 60 s**; `Coletar agora`
acrescenta uma linha em `dados/stats.jsonl` (timestamp novo); nenhum console.

### F4 — P-06 Vigia CTM

1. `run_vigia_p06.py`: health `http://127.0.0.1:8788/`; início
   `pythonw.exe scripts\vigia.py`, cwd do projeto.
2. Desabilitar `VigiaP06`.
3. Teste controlado: matar o `pythonw` do vigia (PID atual 1400) e medir o retorno.

**Aceite:** tarefa `Disabled`; `8788` volta em ≤ 60 s; o painel do vigia responde 200.

### F5 — OpenCode Mobile (condicional; depende do Marlon)

1. **Diagnóstico primeiro**, sem mudar nada: ler `scripts/Iniciar-Mobile.ps1` e
   `lib/common.ps1`; rodar o comando que o script usa para checar o serviço
   (`opencode service status` ou equivalente) e capturar a saída/exit code.
2. Se o problema for caminho/instalação e não exigir credencial: corrigir e criar o
   `run_opencode_mobile.py` + VBS, desabilitando `OpenCode Mobile - Iniciar`.
3. Se o problema for senha/`service.json` vazio ou decisão de conta: **não inventar**;
   desabilitar a tarefa e reportar como bloqueio de terceiro (Marlon).

**Aceite:** decisão registrada; nenhuma tarefa quebrada; se desabilitada, o motivo está
no relatório.

### F6 — P-08 To Do (opcional; depende do Marlon)

Trocar **só a ação** da tarefa `AgendadorToDo-KeepAlive` de `python.exe` para
`pythonw.exe`, mantendo argumentos e diretório. Rodar `schtasks /run` e confirmar que
não abre console. Não tocar no código do P-08.

**Aceite:** ação com `pythonw.exe`; `schtasks /run` sem console; o log do keepalive
continua sendo escrito.

### F7 — Verificação e relatório

1. Monitor de 30 min, a cada 2 s, contando janelas visíveis de console
   (`Get-Process conhost,cmd,powershell,python | Where MainWindowHandle -ne 0`).
   Gravar CSV em `_infra/tray/logs/monitor-janelas.csv`.
2. `schtasks /query` das tarefas: todas `Disabled` (exceto as que o Marlon decidir manter).
3. HTTP 200 nas três portas; matar/voltar uma vez em P-05 e P-06.
4. Conferir que os VBS estão no Startup e que os `pythonw` do tray estão vivos.
5. Commit no repo `_infra` (criar `git init` se não existir), assinatura do executor;
   commit do brief/tarefa no 2-Gestor é do gestor.

**Aceite:** 0 janelas novas no CSV; 3 ícones; serviços no ar; logs sem segredo;
`git status` do `_infra` limpo.

## Proibido tocar

- `Hermes_Gateway.vbs` e o gateway do Hermes Agent; o app em `WindowsApps`.
- `hermes_cleanup_conversa.ps1/.vbs`, `liga-hotspot.ps1`, `Ollama.lnk`, `ShareX.lnk`.
- Código dos projetos P-05, P-06 e P-08 (o tray apenas os invoca).
- Tarefas agendadas: **desabilitar**, nunca apagar; sem `--amend`, sem `push`.
- Não matar processos que o tray não iniciou; não abrir navegador sozinho.
- Não usar `python.exe` em nada que rode em background.
- Não fazer deploy nem tocar em cliente.

## Critério de aceite final

1. **0** janelas de console novas por 30 min (CSV).
2. Tarefas repetidas `Disabled`; backup XML dos 7 existe.
3. 3 ícones na bandeja (ou 4 com OpenCode Mobile), menus abrem e o clique em
   "Parar"/"Iniciar" funciona em P-05/P-06.
4. P-05 e P-06 voltam em ≤ 60 s após queda simulada.
5. P-01 mostra "externo" até o próximo logon; após o reboot, o tray inicia e o
   `api/status` responde 200.
6. `git log` do `_infra` com commit; `git status` limpo.

## Não testado por construção

- O clique real nos menus (fica para o Marlon; o executor entrega o log do menu).
- O comportamento do ícone depois de reiniciar o Explorer (se sumir, reabrir o VBS).
- O P-01 gerenciando o processo (só depois do reboot; o teste destrutivo no PID 16144
  é proibido).
- Notificação de balão no Windows 11 se as notificações estiverem desativadas.

## Rollback

1. `schtasks /change /tn "<nome>" /enable` em cada tarefa desabilitada.
2. Remover os três (ou quatro) VBS do Startup.
3. Encerrar os `pythonw` do tray pelo menu `Sair` ou `taskkill` nos PIDs dos `run_*.py`.
4. Nenhum arquivo de projeto foi alterado; o `_infra` pode ficar sem efeito.
5. Se um XML precisar ser restaurado: `schtasks /create /xml "<arquivo>" /tn "<nome>"`.

## Contrato de retorno

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo`

Cada número com o comando que o produziu. Sem "deve estar funcionando": ou o comando
respondeu, ou entra em `nao_testado`.
