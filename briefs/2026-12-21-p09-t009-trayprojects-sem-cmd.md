# T-P09-009 — P-09 no TrayProjects + fim do CMD aberto (+ ícone próprio)

**Data:** 2026-12-21 · **Projeto:** P-09 (Calendário CTM → ICS) · **Executor:** OpenCode (`OPENCODE-P09`)
**Dir/repo:** `C:\MarlonScripts\80 - CTM` · **Branch:** `master` · **remoto:** `origin` = `https://github.com/NMarlon/ctm-calendario-ics.git` (privado)
**Ordem:** DEV 21/12 via ponte, **sem `order_id`** (despachante inexistente, `Q-050`; pôr no trailer do commit: `Ordem: sem order_id (ordem direta DEV 2026-12-21; Q-050)`).

## RESULTADO ESPERADO

1. **Sem janela de console/terminal** quando o servidor P-09 sobe — pelos dois caminhos: clique **“Abrir o app”** na extensão (Native Messaging) e **“Abrir o app”** no menu do TrayProjects. O log do app vai para arquivo (`logs\ctm-8790.log`).
2. **P-09 no hub TrayProjects**: o menu mostra `P-09 Calendário CTM → ICS - fora do ar / no ar` (health real: `GET http://127.0.0.1:8790/api/status`) e o submenu no padrão do hub, com **“Abrir o app”** (sobe se estiver parado e abre o navegador), **“Parar serviço”** (quando o processo foi iniciado pelo tray), **“Reiniciar serviço”**, **“Iniciar com o Windows”** e **“Abrir pasta de logs”**.
3. **Núcleo do hub (vendorizado)**: o item de abertura por URL (`Add-TrayProjectMenu`, em `tray_core.ps1`) passa a **subir o serviço pelo próprio tray** (`servico.iniciar`, sem janela) quando o health está fora do ar, esperar o health responder e só então abrir a URL; com o serviço no ar, só abre a URL. Isso dá a posse do processo (`pids.json`) e faz aparecer “Parar serviço”.
4. **Ícone próprio do P-09** (`tray\icons\app.ico`, `app-off.ico`, `hub.ico`) em ICO com **frames BMP/DIB** (não PNG), e `tray\tools\gerar_icones.py` corrigido (`bitmap_format="bmp"`). Causa dos ícones bugados medida (ver contexto).
5. **T-P09-008 preservado**: `extensao/manifest.json` sem `key`, `allowed_origins` só `chrome-extension://njifcmkmbhligolaijbmnfjnfbnonafm/`, host só aceita `{"acao":"abrir"}`, nada move a pasta `extensao/`, fluxo da semana/`.ics`/Google intocado.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- **Projeto/gestor:** P-09 em `C:\MarlonScripts\80 - CTM`; gestor = sessão `manager-developer-hermes` (sem perfil dedicado). `app.py` escuta `127.0.0.1:8790` (`CTM_PORT` sobrescreve). Repo limpo em `d1709e6`, 127/127 testes OK (21/12 08:5x).
- **TrayProjects (fonte):** hub em `%LOCALAPPDATA%\TrayProjects` — `app\hub.ps1`, `app\tray_core.ps1`, `app\icons\hub.ico`, `registry.json` (5 projetos: painel-hermes, hermes-mobile, opencode-mobile, vigia-p06, screenshot-monitor), `state.json`, `pids.json`, `logs\`. **Não é repo git nem projeto P-xx**: é a infra T-052 (02/12) + T-053 (núcleo novo, commit `7cb7704` em `ScreenShot MONITOR\tray`). Hub rodando agora (powershell oculto, `-STA -WindowStyle Hidden -File ...\TrayProjects\app\hub.ps1`).
- **Núcleo mais novo** (o que está rodando no hub) é o de
  `C:\Users\Marlon\OneDrive\Desktop\Marlon\04 - 📦 Recursos\🧰 Caixa de Ferramentas (Habilidades)\💻 Ferramentas de PC\ScreenShot MONITOR\tray\`
  — `tray_core.ps1` (40.610 B, com `heartbeat`, `acoes`, `{venv_python}`/`{venv_pythonw}`/`{localappdata}`, `Get-TrayProcessTree`, `Update-TrayServerPid`) e `hub.ps1` (5.272 B, com `$item.Image = $iconeProjeto.ToBitmap()` nos itens do hub). Os `tray_core.ps1`/`hub.ps1` dos outros 4 projetos são a versão antiga do T-052 — **não os toque**.
- **Contrato do manifesto** (documentado em `5-Painel-Hermes\tray\README.md` §“Contrato do manifest.json” e `ScreenShot MONITOR\tray\README.md` §“Extensoes deste core”): `id`, `nome`, `icone`/`icone_off`, `abrir` (URL ou pasta ou `auto`), `abrir_rotulo`, `health` (`http` | `command` | `heartbeat`), `servico` (`iniciar`, `cwd`, `gerenciar`, `timeout_s`, `processo_match`), `agenda`, `acoes`, `venv`, `autostart_padrao`. Tokens: `{project}`, `{python}`, `{pythonw}`, `{powershell}`, `{hermes-exe}`, `{opencode-cli}`, `{venv_python}`, `{venv_pythonw}`, `{localappdata}`, `%VARS%`.
- **Menu do hub hoje** (`Add-TrayProjectMenu`): cabeçalho `nome - status` (desabilitado) → `acoes` do manifesto → item de abrir (`abrir_rotulo`; rótulo padrão `Abrir no navegador`, ou `Abrir pasta`) → `Reiniciar servico` (habilitado se `Owned`) → `Parar servico` (só se `Owned`) → `Coletar agora` (se `agenda`) → separador → `Iniciar com o Windows` (check) → `Abrir pasta de logs` → (standalone) `Sair`.
- **Defeito do “Abrir” hoje:** `$abrir.Enabled = [bool]($url -and ($st.Up -or $ehPasta))` — com o serviço fora do ar o item fica **desabilitado**; nada no hub sobe o serviço pelo menu (só o watchdog, e só com autostart ligado). No hub, `OnChanged` é nulo para submenu.
- **Posse/“Parar”:** `Start-TrayProjectService` grava entrada em `%LOCALAPPDATA%\TrayProjects\pids.json` (`id, pid, server_pid, exe, started, port`); `Test-TrayProjectOwned` = PID vivo + `processo_match` contra a linha de comando; `Stop-TrayProjectService` mata a árvore (`Get-TrayProcessTree`) e remove a entrada; `Update-TrayServerPid` troca `server_pid` pelo dono da porta quando o `processo_match` casa. `Get-TrayProjectStatus` devolve `Text` = `no ar` | `no ar (externo)` | `fora do ar`.
- **CMD aberto — causa raiz MEDIDA:** `extensao/native_host/ctm_native_host.py` → `iniciar_app()` usa
  `creationflags = CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP | DETACHED_PROCESS`. No Windows, `CREATE_NO_WINDOW` é **ignorado** quando combinado com `DETACHED_PROCESS`; o `python.exe` (app de console) então recebe um console novo e o Windows 11 abre uma janela do **Windows Terminal** (título `C:\MarlonScripts\80 - CTM\.venv\Scripts\python.exe`) que fica aberta enquanto o app roda.
  - Prova nesta máquina: o app que está no ar agora (PIDs 27524 → 19956, criado 09:11:18) foi iniciado pelo clique da extensão (`logs\native-host.log`: `09:11:19 acao=abrir resultado=subiu`), tem `conhost.exe` filho (13980) e janela visível `CASCADIA_HOSTING_WINDOW_CLASS` com o título acima.
  - Experimento controlado (Popen com `.venv\Scripts\python.exe`): `creationflags=0x8` (DETACHED) → **janela nova** do Windows Terminal; `0x08000000` (`CREATE_NO_WINDOW`) → **nenhuma** janela; `0x08000008` (ambos) → janela. (O `GetConsoleWindow()` do filho é 0 só com `CREATE_NO_WINDOW`.)
  - Correção: **remover `DETACHED_PROCESS`** de `iniciar_app()` (manter `CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP`). Não há outro uso de `DETACHED` no repo (grep).
- **Por que log em arquivo próprio:** quando o hub inicia `app.py` (`Start-TrayProjectService`: `CreateNoWindow`, sem redirecionar stdout), `sys.stderr` pode não existir/vir vazio; hoje `app.py` só escreve em `sys.stderr` (linhas ~251 `log_message`, ~521 `/api/link`, ~562 banner do `main`). No caminho do host/bat há redirecionamento para o mesmo `logs\ctm-8790.log`.
- **Ícones bugados — causa raiz MEDIDA:** os `.ico` de todos os projetos (e `hub.ico`) foram gerados por Pillow com `im.save(path, format="ICO", sizes=SIZES)` — o Pillow grava **todos** os frames como PNG comprimido (`16/32/48/64`, assinatura `\x89PNG`). O `System.Drawing.Icon` (.NET Framework) usado em `Get-TrayIcon` **não decodifica** ICO com frames PNG nesses tamanhos: `Icon.ToBitmap()` devolve **ruído/quadriculado** (extraí o frame PNG com Pillow e está limpo; `New-Object System.Drawing.Icon(...).ToBitmap()` = ruído). Regenerar com `bitmap_format="bmp"` (Pillow 13 aceita) grava frames DIB (`28 00 00 00`) e o `ToBitmap()` sai limpo — testado nesta máquina (`test-bmp.ico` → render limpo).
  - Desenhos já existentes (mantê-los, não redesenhar): P-05 barras verdes; Hermes Mobile “H” + arco azul; P-06 olho dourado; OpenCode Mobile `</>` roxo; ScreenShot Monitor câmera azul; `hub.ico` grade 2×2 (azul/verde/âmbar/roxo) — `hub.ico` é idêntico nos 5 repos (`md5 89918a81ef27432ddd051c4ed7273332`).
- **Tokens/versões úteis:** Python 3.11 do PATH tem Pillow 13.0.0 (`python -c "import PIL; print(PIL.__version__)"` → `13.0.0`); `C:\MarlonScripts\80 - CTM\.venv\Scripts\python.exe` = 3.11.9 do app; `.venv\Scripts\pythonw.exe` existe.
- **`Instalar-Tray.ps1` do T-052** (mesmo em P-05/P-06): copia `tray_core.ps1`/`hub.ps1`/`icons\hub.ico` para `%LOCALAPPDATA%\TrayProjects\app`, registra o manifesto em `registry.json` (dedupe por `id`), cria/atualiza `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\TrayProjects.vbs`, e sobe o hub (via `wscript` no VBS) **se** não estiver ativo. O `Instalar-Tray.ps1` do ScreenShot MONITOR é específico do T-053 (cria venv) — **não** use.
- **Hub em execução:** o processo é `powershell.exe` com linha de comando `... -STA -WindowStyle Hidden -File "C:\Users\Marlon\AppData\Local\TrayProjects\app\hub.ps1"`. Ele carrega `tray_core.ps1` no start → **precisa ser reiniciado** para usar o núcleo novo.

## O QUE FAZER (escopo único)

### 1. Fim do CMD — host nativo (`extensao/native_host/ctm_native_host.py`)

- Em `iniciar_app()`: remover `getattr(subprocess, "DETACHED_PROCESS", 0)` de `flags`; manter `CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP`. Comentário curto explicando (CREATE_NO_WINDOW é ignorado com DETACHED_PROCESS → console novo/terminal visível).
- Nada mais muda no host: protocolo, allowlist `{"acao":"abrir"}`, mutex, log `native-host.log`, espera até 20 s, `CTM_PORT=8790`, `stdout/stderr` para `logs\ctm-8790.log` continuam iguais. Não alterar `ctm_native_host.bat`, `com.ctm.abrir.json`, `instalar.ps1`.

### 2. Log do app em arquivo (`app.py`)

- Adicionar log próprio do app em **`logs\ctm-<PORT>.log`** (append, UTF-8, cria `logs` se faltar; `PORT` atual do módulo), uma linha por evento com data/hora e a mesma máscara de token já existente (`_mask_token_in`); nunca imprimir token/URL completa.
- Usar nos 3 pontos que hoje escrevem em `sys.stderr` (`log_message` ~251, `/api/link` ~521, banner do `main` ~562). **Não depender de `sys.stderr`** (se for `None`, não quebrar nem silenciar: o arquivo é a fonte). Não escrever também em stderr para não duplicar quando o host/bat já redireciona para o mesmo arquivo.
- Manter assinaturas e o formato do texto (o mascaramento de token continua). Ajustar/adicionar teste unitário de `log_message` gravando em arquivo (sem abrir porta).
- Não alterar rotas, parser, ICS, Google, UI, `web/`.

### 3. `tray\` novo no repo do P-09

Copiar do núcleo mais novo e adaptar (nomes de arquivo como nos outros projetos):

- `tray\tray_core.ps1` — cópia do `ScreenShot MONITOR\tray\tray_core.ps1` **com a mudança 3.1**;
- `tray\hub.ps1` — cópia do `ScreenShot MONITOR\tray\hub.ps1` (o que já tem `$item.Image = ...ToBitmap()`);
- `tray\tray.ps1`, `tray\Instalar-Tray.ps1`, `tray\Remover-Tray.ps1`, `tray\Iniciar-Tray.vbs` — iguais aos de `5-Painel-Hermes\tray\` (T-052 padrão; não use o Instalar do ScreenShot);
- `tray\manifest.json` — **exatamente** este contrato:
  ```json
  {
    "id": "p09-ctm-ics",
    "nome": "P-09 Calendário CTM → ICS",
    "icone": "icons/app.ico",
    "icone_off": "icons/app-off.ico",
    "abrir": "http://127.0.0.1:8790/",
    "abrir_rotulo": "Abrir o app",
    "health": { "tipo": "http", "url": "http://127.0.0.1:8790/api/status", "timeout_s": 2 },
    "venv": "{project}\\.venv",
    "servico": {
      "iniciar": ["{venv_python}", "-u", "app.py"],
      "cwd": "{project}",
      "gerenciar": true,
      "timeout_s": 25,
      "processo_match": "80 - CTM.*app\\.py"
    },
    "autostart_padrao": false
  }
  ```
  Motivo de cada escolha: `{venv_python}` (não pythonw) porque `app.py` é de console e o `CreateNoWindow` do tray esconde o console; `autostart_padrao:false` para o status ficar “fora do ar” até alguém abrir (e “Parar” ficar parado); `processo_match` restrito à pasta `80 - CTM` porque `app.py` é nome genérico; `abrir_rotulo` = “Abrir o app”.
- `tray\icons\app.ico`, `app-off.ico`, `hub.ico` — gerados no item 4;
- `tray\tools\gerar_icones.py` — gerador com o símbolo novo (item 4);
- `tray\README.md` — instalar/usar/contrato/rollback (item 6).

#### 3.1 Mudança no núcleo (`tray\tray_core.ps1`, função `Add-TrayProjectMenu`): “Abrir” sobe se estiver parado

Hoje:
```powershell
$abrir.Enabled = [bool]($url -and ($st.Up -or $ehPasta))
if ($abrir.Enabled) { $abrir.Add_Click({ param($s, $e) Open-TrayUrl $url }.GetNewClosure()) }
```
Mudar para:
- `$podeIniciar = [bool]($Manifest.servico -and $Manifest.servico.iniciar -and ($Manifest.servico.gerenciar -ne $false))`
- `$abrir.Enabled = [bool]($url -and ($st.Up -or $ehPasta -or $podeIniciar))`
- no clique (closure com `GetNewClosure()`, como os outros itens):
  1. se `$ehPasta` → `Open-TrayUrl $url` e `$OnChanged` (como hoje);
  2. recalcular `$atual = Get-TrayProjectStatus $Manifest`; se `$atual.Up` → só `Open-TrayUrl $url`;
  3. se não `Up` e `$podeIniciar`: se `-not $atual.Owned` → `Start-TrayProjectService $Manifest | Out-Null` (grava `pids.json` → `Parar serviço` e `Reiniciar serviço` passam a valer); esperar em passos de 500 ms até o health subir, limite `[int]$Manifest.servico.timeout_s` (default 20 s), reconsultando `Get-TrayProjectStatus`; quando `Up` → `Open-TrayUrl $url`; se estourar → `Write-TrayLog $Manifest.id ('abrir: servico nao respondeu em {0}s; URL nao aberta' -f $limite)` e **não** abrir a URL (evita página de erro);
  4. chamar `$OnChanged` se houver (no hub é nulo; no standalone atualiza o ícone/texto).
- Nenhuma outra mudança no núcleo. Manter as assinaturas e o comportamento dos itens existentes. (O bloqueio da thread da UI durante a espera é aceitável; máximo = `timeout_s`.)

### 4. Ícone do P-09 e gerador (`tray\tools\gerar_icones.py`)

- `save()` passa a `im.save(path, format="ICO", sizes=SIZES, bitmap_format="bmp")` + comentário: frames PNG (padrão do Pillow) não são lidos por `System.Drawing.Icon`; 16/32/48/64 têm de ser DIB/BMP.
- Novo símbolo `p09()` (256×256 RGBA → sizes 16/32/48/64): quadrado arredondado fundo escuro (ex. `#0B1F3A`, borda sutil como os outros), **página de calendário** branca com faixa de cabeçalho ciano (`#38BDF8`) e grade de pontos escuros (legível em 16 px; sem texto). `off()` padrão (o mesmo dos outros: escurece + anel/barra vermelha). `main()` aceita o símbolo `p09` e grava `app.ico`/`app-off.ico` + `hub.ico` (design `hub()` existente, **não** mude o `hub.ico`).
- Rodar: `python tray\tools\gerar_icones.py tray\icons p09` (roda com o Python 3.11 do PATH, Pillow 13).
- **Conferir** (e colar a saída no relatório): cada `.ico` em `tray\icons` tem 4 frames 16/32/48/64 e **nenhum** frame começa com `\x89PNG` (todos `28 00 00 00`); e `powershell -NoProfile -Command "Add-Type -AssemblyName System.Drawing; [System.Drawing.Icon]::new('<ico>').ToBitmap().Save('<png fora do repo>')"` gera uma imagem **nítida** (não ruído) — inspecione (ex.: `vision_analyze`/olho) e diga o que viu.
- `hub.ico` gerado deve ficar **byte a byte igual** ao dos outros projetos (mesmo `hub()`/sizes/bitmap_format). Se os bytes mudarem, diga no relatório (o hub copia o `hub.ico` do P-09 ao instalar).

### 5. Instalar no hub e reiniciar o hub (fazer na máquina, como parte da entrega)

1. `powershell -NoProfile -ExecutionPolicy Bypass -File tray\Instalar-Tray.ps1` (de dentro de `C:\MarlonScripts\80 - CTM`). Confira: `%LOCALAPPDATA%\TrayProjects\registry.json` passa a ter **6** projetos com `p09-ctm-ics`; `app\tray_core.ps1`/`hub.ps1` atualizados; `app\icons\hub.ico` novo.
2. **Reiniciar o hub** (ele guarda o núcleo em memória): achar o `powershell.exe` cujo `CommandLine` contém `TrayProjects\app\hub.ps1` (via `Get-CimInstance Win32_Process`), `Stop-Process -Id` nele, esperar ~1 s e subir de novo com `wscript.exe "<%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\TrayProjects.vbs>"` (oculto). Conferir em `%LOCALAPPDATA%\TrayProjects\logs\hub.log`: `hub iniciado (pid ..., 6 projeto(s))`.
3. **Deixar o servidor P-09 PARADO** ao final (se subir em algum teste, parar; 0 listener em 8790).
4. Não tocar em `registry.json` dos outros projetos, nem nos repos deles, nem em `state.json` além do que o instalador fizer.

### 6. Testes e docs do projeto

- `testes/test_tray.py` (novo): manifesto (id, nome, `abrir`, `abrir_rotulo`, `health.url` = `.../api/status`, `servico.iniciar` usa `{venv_python}`, `autostart_padrao` false, `processo_match`), arquivos obrigatórios do tray existem, `hub.ps1` com `ToBitmap`, `tray_core.ps1` com o ramo novo (`Start-TrayProjectService` no clique do abrir / `podeIniciar`), `.ico` de `tray\icons` só com frames BMP (ler ICONDIR + entradas e checar assinatura), `gerar_icones.py` com `bitmap_format="bmp"` e símbolo `p09`.
- `testes/test_native_host.py`: acrescentar caso garantindo que `iniciar_app` **não** usa `DETACHED_PROCESS` (ex.: `mock` de `subprocess.Popen` e checar `creationflags & getattr(subprocess,'DETACHED_PROCESS',0) == 0`, e `& CREATE_NO_WINDOW`). Ajustar se algo quebrar.
- `app.py`: teste novo do `log_message` gravando em `logs\ctm-<port>.log` (com `tmp`), token mascarado.
- Rodar `.venv\Scripts\python.exe -m unittest discover -s testes -v` → **todos OK** (informar total) e `node --check` nos JS alterados (não deve haver alteração em JS).
- Docs: `DOCS\00-INDICE.md` (entrada `tray\` + `extensao\native_host\`), `DOCS\02-ARQUITETURA.md` (tray/hub: contrato do manifesto, health, “Abrir sobe”, posse/“Parar”, log do app em arquivo, e por que `CREATE_NO_WINDOW` **sem** `DETACHED_PROCESS`), `DOCS\03-ERROS-E-APRENDIZADOS.md` (2 lições: `DETACHED_PROCESS`+`CREATE_NO_WINDOW` = console visível; ICO com frames PNG = ruído no `System.Drawing.Icon`), `DOCS\04-TAREFAS.md` (bloco **T-P09-009** com o que foi feito + linha no Histórico), `README.md` (menção curta ao tray).
- **Não editar `DOCS\GESTOR\GESTOR.md`** (o caderno é do gestor).

### 7. Commit e push

- `git add` pelos caminhos explícitos (nada de `-A`), commit com identidade **`OPENCODE-P09 <p09@2gestor.local>`** e trailer `Ordem: sem order_id (ordem direta DEV 2026-12-21; Q-050)`.
- `git push origin master` e conferir `git ls-remote origin refs/heads/master` = HEAD local. Se o push falhar, **relatar** (não esconder).
- Não commitar `logs\`, `dados\`, `.venv\`.

## CRITÉRIO DE ACEITE

- `extensao/native_host/ctm_native_host.py` sem `DETACHED_PROCESS`; suíte `unittest` toda OK (informar o total).
- `tray\manifest.json` com o contrato acima; `Instalar-Tray.ps1` rodado; `registry.json` com 6 projetos (`p09-ctm-ics`); hub reiniciado (`hub.log` com 6 projetos); 8790 sem listener ao final.
- Os 3 ícones do P-09 em `tray\icons` com frames BMP (conferido); `ToBitmap()` nítido.
- `logs\ctm-8790.log` cresce quando o app sobe pelo hub (sem stdout/stderr redirecionado) — comprove na sua verificação (subir pelo `Start-TrayProjectService` e ver a linha no log; depois parar).
- Commit `OPENCODE-P09` + push OK (ou falha relatada).

## PROIBIDO / NÃO FAZER

- Não mover `extensao/`, não adicionar `key` ao `extensao/manifest.json`, não afrouxar `allowed_origins` nem a allowlist do host (`{"acao":"abrir"}` apenas). Não mudar `content.js`, `background.js`, `popup.*` (T-P09-008 fica como está).
- Não alterar `/api/ingest`, `/api/ics`, parser, Google, UI (`web/`).
- Não tocar em outros repos (P-05, P-06, P-01/Hermes-Mobile, OpenCode Mobile, ScreenShot MONITOR) nem no `tray_core.ps1`/`hub.ps1` deles; não usar o `Instalar-Tray.ps1` do ScreenShot.
- Não criar `acoes` no manifesto do P-09 nem ação destrutiva fora do padrão.
- Não commitar `logs\`, `dados\`, `.venv\`, `calendar46.txt`.
- Não usar `git add -A`/`.`; não `--amend`/rebase/`push --force`.

## CONTRATO DE RETORNO

`RESULTADO / status / arquivos_alterados (caminho + git log -1 --stat) / comandos_executados (literais) / evidencia (saídas cruas) / nao_testado / riscos / proximo_passo`
