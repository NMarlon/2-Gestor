# Brief — T-053 · ScreenShot Monitor: tray, janela de eventos e limpeza

**Projeto:** ScreenShot Monitor (ferramenta pessoal; hoje **não** é repo git)
**Pasta:** `C:\Users\Marlon\OneDrive\Desktop\Marlon\04 - 📦 Recursos\🧰 Caixa de Ferramentas (Habilidades)\💻 Ferramentas de PC\ScreenShot MONITOR`
**Executor:** OpenCode
**Emitido por:** GESTOR (sessão de 2026-12-02)
**Dependência:** core do tray do **T-052** (P-06, commit `5f03a4d`)
**Estado:** plano apresentado ao Marlon; **execução só depois da aprovação dele**.

## Resultado esperado

1. O monitor roda **sem CMD**, a cada 1 min, com o mesmo pHash 3 e a mesma pasta
   `C:/ScreenShotsMONITOR/`.
2. Um ícone de tray do projeto (câmera) no hub, com:
   `Abrir janela de eventos`, `Limpar agora`, `Abrir pasta de screenshots`,
   `Reiniciar`, `Parar`, `Iniciar com o Windows`, `Sair`.
3. A janela substitui o CMD: mostra **salvos**, **ignorados**, **deletados** e
   **erros**, com filtro, resumo e atualização automática.
4. Log persistente em `%LOCALAPPDATA%\ScreenShotMonitor\eventos.jsonl` (fora da
   pasta de prints, para a limpeza não apagar).
5. A limpeza de **7 dias** continua rodando **a cada 24 h** (já existe no código);
   cada arquivo deletado fica no log; `Limpar agora` permite testar sem esperar.
6. Autostart no logon; o hub passa a listar **5 projetos** (os 4 do T-052 + este).

## Contexto já verificado (não re-investigue)

- `ScreenShot MONITOR.py` tem 166 linhas: `PASTA_DESTINO = C:/ScreenShotsMONITOR/`,
  `DIAS_LIMITE = 7`, `INTERVALO_MINUTOS = 1`, `LIMITAR_MUDANCA = 3`.
- O script **já tem** `rotina_limpeza_diaria()` (chama `limpar_arquivos_antigos()` e
  dorme 24 h) e `main()` roda captura + limpeza juntas. O que faltava era o processo
  ficar no ar; o `.bat` abre o CMD e, ao fechar, o ciclo morre.
- Hoje o monitor **não está rodando**: `C:/ScreenShotsMONITOR` **não existe**.
- `mss` **não está instalado** no Python 3.11, que é o `python` do PATH usado pelo
  `Iniciar Monitor.bat`; rodar o `.bat` hoje falha com `ModuleNotFoundError: mss`.
- Python 3.11.9, Pillow 13.0 (tem `get_flattened_data`), Tkinter 8.6 e `mss 10.2`
  disponível para download. O venv novo fica em
  `%LOCALAPPDATA%\ScreenShotMonitor\venv` (fora do OneDrive).
- O core do T-052 (`81 - ... CTM\tray\tray_core.ps1`, 32 KB) já tem:
  `health` http/command, `abrir` URL, `servico.iniciar` com `{pythonw}`/`{project}`,
  `processo_match`, `pids.json`, `registry.json`, `state.json`, hub, mutex e logs.
  O T-053 **estende** o core de forma retrocompatível: `heartbeat`, `acoes` e tokens
  de venv. Os 4 projetos do T-052 não podem quebrar.
- O hub está vivo com 4 projetos; o `Instalar-Tray.ps1` copia o core para
  `%LOCALAPPDATA%\TrayProjects\app` e registra o projeto.
- A tarefa `OpenCode Mobile - Iniciar` segue habilitada por ACL (pendência do
  T-052, ação elevada do Marlon); não é escopo deste brief.

## Arquitetura

### Arquivos no projeto

```
ScreenShot MONITOR/
  ScreenShot MONITOR.py   # alterado: eventos, --limpar, log
  config.py               # novo: constantes + caminhos do log
  viewer.py               # novo: janela Tkinter
  Iniciar Monitor.bat     # alterado: usa o python do venv
  tray/                   # copiado do P-06 e estendido
    tray_core.ps1
    tray.ps1
    hub.ps1
    Iniciar-Tray.vbs
    Instalar-Tray.ps1
    Remover-Tray.ps1
    manifest.json
    README.md
    icons/{app,app-off}.ico
  .gitignore              # novo, se o repo local for aprovado
```

O venv e o log ficam em `%LOCALAPPDATA%\ScreenShotMonitor` — nunca em
`C:/ScreenShotsMONITOR/`, porque a limpeza apaga tudo que estiver lá com mais de
7 dias.

### Log

`eventos.jsonl`, uma linha JSON por evento:

```json
{"ts":"2026-12-02T10:55:01","tipo":"print_salvo","arquivo":"print_2026-12-02_10-55-01.png","tamanho_kb":245.3,"distancia":12}
{"ts":"2026-12-02T10:56:01","tipo":"print_ignorado","distancia":2}
{"ts":"2026-12-02T10:57:00","tipo":"arquivo_deletado","arquivo":"print_...png","idade_dias":7.4}
{"ts":"...","tipo":"limpeza_concluida","deletados":3,"mantidos":1440}
{"ts":"...","tipo":"erro","detalhe":"Windows bloqueou o acesso à tela"}
```

Tipos: `inicio`, `print_salvo`, `print_ignorado`, `limpeza_iniciada`,
`arquivo_deletado`, `limpeza_concluida`, `proxima_limpeza`, `erro`, `parada`.
O `print()` atual continua; quando o tray sobe o processo, o stdout/stderr vai para
`%LOCALAPPDATA%\ScreenShotMonitor\console.log`.

### Script (`ScreenShot MONITOR.py`)

1. Criar `config.py` com as constantes e `LOG_DIR`, `EVENTOS`, `CONSOLE_LOG`.
2. `registrar_evento(tipo, **campos)`: cria o diretório, faz append JSONL UTF-8 e
   imprime a mesma mensagem no console (para o `console.log`).
3. `calcular_phash`: erro vira evento `erro`.
4. `limpar_arquivos_antigos`: mantém `getctime` e `DIAS_LIMITE=7`; loga cada
   `arquivo_deletado` e um resumo `limpeza_concluida` com `deletados`/`mantidos`.
5. `rotina_limpeza_diaria`: loga `limpeza_iniciada`, executa, loga
   `limpeza_concluida` e `proxima_limpeza` (24 h); mantém o `sleep(24*60*60)`.
6. `tirar_print_async`: loga `print_salvo` (arquivo, tamanho, distância) e
   `print_ignorado` (distância); mantém o pHash 3 e o intervalo de 1 min.
7. `main`: loga `inicio`; `KeyboardInterrupt` loga `parada`.
8. CLI `--limpar`: roda `limpar_arquivos_antigos()` e sai com 0. É o que o tray e a
   janela usam em `Limpar agora`.
9. Não mudar `PASTA_DESTINO`, `DIAS_LIMITE`, `INTERVALO_MINUTOS`, `LIMITAR_MUDANCA`.

### Janela (`viewer.py`)

- Tkinter, ~1000×650, título “ScreenShot Monitor — Eventos”.
- Cabeçalho: último evento, salvos hoje, ignorados hoje, deletados hoje, erros hoje.
- Filtro: Todos / Salvos / Ignorados / Deletados / Erros.
- `ttk.Treeview` com Hora, Tipo, Arquivo/Detalhe; cores por tipo (verde salvo,
  cinza ignorado, vermelho deletado/erro).
- Lê as últimas 20.000 linhas de `eventos.jsonl`; atualiza a cada 5 s; botão
  `Atualizar`.
- Botões: `Abrir pasta de screenshots`, `Abrir pasta de eventos`, `Limpar agora`
  (com confirmação; roda `python.exe "ScreenShot MONITOR.py" --limpar` com
  `CREATE_NO_WINDOW`, espera e atualiza).
- Instância única por `viewer.pid`: se o PID estiver vivo, mostra “A janela já está
  aberta” e sai.
- Roda com `pythonw.exe` (sem console); exceção no topo grava
  `viewer-error.log` e mostra messagebox.

### Tray

Copiar `tray/` do P-06 e ajustar o `manifest.json`:

```json
{
  "id": "screenshot-monitor",
  "nome": "ScreenShot Monitor",
  "icone": "icons/app.ico",
  "icone_off": "icons/app-off.ico",
  "abrir": "C:/ScreenShotsMONITOR/",
  "health": {
    "tipo": "heartbeat",
    "arquivo": "{localappdata}/ScreenShotMonitor/eventos.jsonl",
    "max_idade_s": 180
  },
  "servico": {
    "iniciar": ["{venv_python}", "ScreenShot MONITOR.py"],
    "cwd": "{project}",
    "gerenciar": true,
    "timeout_s": 20,
    "processo_match": "ScreenShot MONITOR\\.py"
  },
  "acoes": [
    {
      "nome": "Abrir janela de eventos",
      "comando": ["{venv_pythonw}", "viewer.py"],
      "cwd": "{project}"
    },
    {
      "nome": "Limpar agora",
      "comando": ["{venv_python}", "ScreenShot MONITOR.py", "--limpar"],
      "cwd": "{project}",
      "confirmar": true
    }
  ],
  "autostart_padrao": true
}
```

Extensões no `tray_core.ps1` (retrocompatíveis):

- `health.tipo = "heartbeat"`: lê a última linha do JSONL; se o `ts` estiver dentro
  de `max_idade_s`, estado no ar; detalhe “último evento há N s”. Arquivo ausente =
  fora.
- `acoes`: o construtor de menu adiciona um item por ação; executa o comando com
  `CreateNoWindow`; `confirmar=true` mostra MessageBox Sim/Não; loga o resultado.
- Tokens `{venv_python}`, `{venv_pythonw}` e `{localappdata}`; o `{project}` é a
  pasta pai de `tray/`. O venv é criado pelo `Instalar-Tray.ps1` em
  `%LOCALAPPDATA%\ScreenShotMonitor\venv`.
- O hub e o standalone renderizam as ações; os manifestos antigos (http/command)
  continuam funcionando. Testar os 4 projetos do T-052 depois de trocar o core.

Ícones: câmera/monitor legível a 16×16; `app.ico` e `app-off.ico`; gerar com Pillow
uma vez e commitar. O `hub.ico` já existe no core.

### Instalação

`Instalar-Tray.ps1`:

1. Cria o venv com o Python 3.11 explícito
   (`C:\Users\Marlon\AppData\Local\Programs\Python\Python311\python.exe -m venv`).
2. `pip install mss pillow` no venv.
3. Copia `tray_core.ps1`/`hub.ps1` para `%LOCALAPPDATA%\TrayProjects\app`.
4. Registra o `manifest.json` no `registry.json` (id `screenshot-monitor`).
5. Cria/atualiza o VBS do Startup e sobe o hub.
6. `-Remover` tira o registro e, se o registro ficar vazio, remove o VBS/para o hub.

O `Iniciar Monitor.bat` passa a usar o python do venv (mantém o `pause` para uso
manual). O tray é o caminho normal; o `.bat` é fallback.

### Git

O projeto não é repo. Criar **repo local** (`git init`, sem remote) com `.gitignore`
para `__pycache__/`, `build/`, `dist/`, `*.pyc`; commitar com
`OPENCODE-T053`. Se o Marlon preferir não ter `.git` no OneDrive, pular o commit e
registrar no 2-Gestor — decisão dele na aprovação.

## Fases

### F0 — Backup e inventário

- Copiar `ScreenShot MONITOR.py` e `Iniciar Monitor.bat` originais para
  `tray/backup/` (ou `%LOCALAPPDATA%\ScreenShotMonitor\backup`).
- Registrar `C:/ScreenShotsMONITOR` ausente, `mss` ausente no Python 3.11, versões.
- Nenhuma alteração ainda.

### F1 — Venv + captura de fumaça

- Criar o venv, instalar `mss`/`pillow`.
- Rodar o script **original** por 2 minutos com o python do venv; conferir
  `C:/ScreenShotsMONITOR` criada e pelo menos 1 PNG; parar.
- Se `mss` falhar na sessão do usuário, parar e reportar (não é o script; é a
  sessão/desktop).

### F2 — Log, limpeza e `--limpar`

- Implementar `config.py`, `registrar_evento`, os eventos e o `--limpar`.
- Rodar 2–3 minutos; conferir `print_salvo`/`print_ignorado` no JSONL.
- Teste da limpeza com **fixtures**: dois PNGs na pasta; um com `CreationTime` de
  8 dias, outro de 6 dias; rodar `--limpar`; o de 8 dias é deletado, o de 6 fica;
  remover o fixture restante. Conferir os eventos.
- Confirmar no código que `rotina_limpeza_diaria` roda no início e a cada 24 h.

### F3 — Janela

- Implementar `viewer.py`; abrir com `pythonw.exe`.
- Conferir filtros, resumo, atualização, “Abrir pasta”, “Limpar agora” e instância
  única; nenhum console.
- Deixar um print da janela para o Marlon (o executor anexa o caminho no relatório).

### F4 — Tray + hub

- Copiar `tray/` do P-06; estender o core (`heartbeat`, `acoes`, tokens).
- Gerar os ícones; escrever o `manifest.json`.
- Testar standalone; instalar; conferir o hub com 5 projetos; matar o monitor e
  medir o retorno; conferir `state.json`/autostart.
- Conferir que os 4 projetos do T-052 continuam 200 e o hub não quebrou.

### F5 — Verificação

- Monitor de 15 min, a cada 2 s, contando janelas de console; CSV.
- Pelo menos 10 eventos no JSONL; 1 PNG novo; o viewer lendo.
- Matar o monitor: retorno ≤ 60 s; `health` verde.
- `--limpar` com fixture; o log.
- `git status` limpo; commit local; sem push.

### F6 — Relatório

Contrato fixo, com os caminhos e comandos.

## Critério de aceite

1. `C:/ScreenShotsMONITOR` existe; primeiro PNG em ≤ 2 min; segundo print estático
   ignorado (distância ≤ 3) ou salvo se a tela mudou; o evento corresponde.
2. A janela abre pelo tray; mostra salvos/ignorados/deletados/erros; filtros;
   atualiza; sem console.
3. `--limpar` apaga o fixture de 8 dias e mantém o de 6; loga os dois.
4. A limpeza de 24 h está no código; a execução inicial loga; a de 24 h em tempo
   real fica em `nao_testado` (não esperar 24 h).
5. Matar o monitor: o tray reinicia em ≤ 60 s; o status volta a verde.
6. **0** janelas de console novas em 15 min; o processo do tray tem
   `MainWindowHandle=0`.
7. Hub com 5 projetos; standalone funciona; os 4 projetos do T-052 continuam 200.
8. Commit local `OPENCODE-T053`; `git status` limpo; sem push.
9. O log persiste entre reinícios; sem segredo.

## Proibido tocar

- `PASTA_DESTINO`, `DIAS_LIMITE`, `INTERVALO_MINUTOS`, `LIMITAR_MUDANCA`.
- A pasta `C:/ScreenShotsMONITOR` fora dos fixtures de teste; não apagar arquivos
  do usuário.
- O venv/log dentro de `C:/ScreenShotsMONITOR` (a limpeza apagaria).
- Os scripts de serviço dos 4 projetos do T-052; só o core do tray e o hub estável,
  de forma retrocompatível.
- Tarefas agendadas; admin; deploy; push; `git add -A`; identidade do Marlon.
- Abrir a janela automaticamente no start; só pelo tray.
- `python.exe`/`powershell.exe` visível; usar `pythonw`/`CreateNoWindow`/VBS oculto.

## Riscos

- `mss` na sessão do usuário: com a tela bloqueada, o script loga erro e não captura
  (comportamento atual).
- Caminho com emojis (`04 - 📦 ...`): testar JSON/UTF-8, `Start-Process` e o VBS.
- Tkinter no venv: testado 8.6; se faltar, reportar.
- `pip install` exige internet; se falhar, reportar e não fingir captura.
- O projeto está no OneDrive; o `.git` local sincroniza. Se o Marlon não quiser,
  pular o commit.
- O core do T-052 está vivo; a atualização do hub estável pode afetar os 4 projetos.
  Testar todos depois.
- A pasta de prints está ausente hoje; não há histórico para preservar. O primeiro
  print nasce no teste.

## Rollback

1. `Remover-Tray.ps1`; parar o tray; remover o VBS do Startup se o registro ficar
   vazio.
2. Restaurar `ScreenShot MONITOR.py`/`Iniciar Monitor.bat` do `backup/`.
3. O venv/log podem ficar; não afetam o serviço.
4. O hub volta a 4 projetos; os 4 do T-052 continuam.
5. Sem tarefa agendada para este projeto; nada a reabilitar.

## Contrato de retorno

`RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo`

Cada número com o comando que o produziu. Sem “deve estar funcionando”: ou o comando
respondeu, ou entra em `nao_testado`.
