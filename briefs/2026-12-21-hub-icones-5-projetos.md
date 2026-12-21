# T-052/T-P09-009 — TrayProjects: ícones dos 5 projetos existentes em ICO com frames BMP

**Data:** 2026-12-21 · **Executor:** OpenCode (identidade por repo, abaixo) · **Dir de execução:** `C:\MarlonScripts`
**Ordem:** DEV 21/12 via ponte, sem `order_id` (despachante inexistente, `Q-050`; trailer: `Ordem: sem order_id (ordem direta DEV 2026-12-21; Q-050)`).

## RESULTADO ESPERADO

Os 5 projetos já registrados no hub TrayProjects (Painel Hermes, Hermes Mobile, OpenCode Mobile, Vigia CTM (P-06), ScreenShot Monitor) passam a ter os ícones do menu/hub em **ICO com frames BMP/DIB** (não PNG comprimido), de modo que `System.Drawing.Icon` / `ToBitmap()` do hub (PowerShell 5.1) renderize os ícones limpos, e o gerador de cada repo deixa de produzir o formato quebrado. **Mantendo exatamente os desenhos já existentes** (cada ícone continua o do seu projeto).

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- **Causa medida:** todos os `.ico` de `tray\icons\` foram gerados por Pillow com `im.save(path, format="ICO", sizes=SIZES)` — o Pillow grava **todos** os frames (16/32/48/64) como PNG comprimido (`\x89PNG`). O `System.Drawing.Icon` (.NET Framework, PowerShell 5.1) usado no `tray_core.ps1`/`hub.ps1` não lê ICO com frames PNG nesses tamanhos: `(New-Object System.Drawing.Icon($path)).ToBitmap()` devolve **ruído/quadriculado** (é o que o Marlon vê no menu). Extrair o frame PNG com Pillow mostra o desenho correto; `ToBitmap()` = ruído.
- **Correção provada nesta máquina:** `im.save(path, format="ICO", sizes=[(16,16),(32,32),(48,48),(64,64)], bitmap_format="bmp")` (Pillow 13) grava frames DIB (`28 00 00 00`); `(New-Object System.Drawing.Icon($path)).ToBitmap()` sai **limpo**.
- **Python:** `python` do PATH é 3.11 com Pillow 13.0.0 (`python -c "import PIL; print(PIL.__version__)"` → `13.0.0`). Rodar `python` do repo (não `.venv`).
- **Arquivos/geradores por repo (os 5 `gerar_icones.py` são idênticos, md5 `e5a4c4cd0fcaf37086f606ecaf21a6fb`):**

| Repo (raiz) | Pasta `tray\` | Gerador(es) | Símbolo do app | Identidade do commit |
|---|---|---|---|---|
| `C:\MarlonScripts\5-Painel-Hermes` | `tray\` | `gerar_icones.py` | `painel` (barras verdes) | `OPENCODE-P05 <p05@2gestor.local>` |
| `C:\MarlonScripts\1-Mini-Projetos` (Hermes Mobile fica em `1-Mini-Projetos\Hermes-Mobile\tray\`) | `Hermes-Mobile\tray\` | `gerar_icones.py` | `hermes` (H + arco) | `OPENCODE-P01 <p01@2gestor.local>` |
| `C:\MarlonScripts\81 - Alerta Planejamento Missionario CTM` | `tray\` | `gerar_icones.py` | `vigia` (olho dourado) | `OPENCODE-P06 <p06@2gestor.local>` |
| `C:\Users\Marlon\OneDrive\Desktop\Marlon\06 - Caixa de Ferramentas da IA\Projetos de IA\Integração OpenCode CLI Desktop com Mobile` | `tray\` | `gerar_icones.py` | `opencode` (`</>`) | `OPENCODE-TRAY-MOBILE <opencode-tray-mobile@local.invalid>` |
| `C:\Users\Marlon\OneDrive\Desktop\Marlon\04 - 📦 Recursos\🧰 Caixa de Ferramentas (Habilidades)\💻 Ferramentas de PC\ScreenShot MONITOR` | `tray\` | `gerar_icones_monitor.py` (câmera, app/app-off) e `gerar_icones.py` (só o `hub()`) | câmera | `OPENCODE-T053 <opencode-t053@local.invalid>` |

- **`hub.ico`** é o mesmo desenho/bytes em todos os 5 (`md5 89918a81ef27432ddd051c4ed7273332`) — `gerar_icones.py` o grava no `main()` (função `hub()`, grade 2×2). Regenerar em cada repo deve dar o mesmo arquivo; o repo do ScreenShot MONITOR não deve usar o `main()` "all" do `gerar_icones.py` (sobrescreveria o app.ico com o símbolo errado) — ver passo 3.
- **Remotes:** só `1-Mini-Projetos` tem `origin` (`https://github.com/NMarlon/1-Mini-Projetos.git`). Os outros 4 **não têm remote** (não crie um).
- **Limite de escopo:** nos 5 repos só podem mudar `tray\icons\*.ico` e a linha do `save()` nos geradores (`bitmap_format="bmp"`). Nada mais — nem docs, nem manifests, nem `tray_core.ps1`/`hub.ps1`.
- `1-Mini-Projetos` tem arquivos não rastreados de outros projetos (`../Pathway/…`, `../Vision Board/…` etc.) — **não toque nem faça stage deles**.
- Arquivos a regenerar em cada repo: `tray\icons\app.ico`, `tray\icons\app-off.ico`, `tray\icons\hub.ico` (só `app.ico`/`app-off.ico` no ScreenShot + `hub.ico`).

## O QUE FAZER

### 1. Corrigir o(s) gerador(es) de cada repo

Em cada `tray\tools\gerar_icones.py` (5 repos) e em `...\ScreenShot MONITOR\tray\tools\gerar_icones_monitor.py`: na função `save(im, path)`, trocar
`im.save(path, format="ICO", sizes=SIZES)` por
`im.save(path, format="ICO", sizes=SIZES, bitmap_format="bmp")`
e acrescentar um comentário curto: frames PNG no ICO não são lidos por `System.Drawing.Icon` (GDI+/PowerShell 5.1) em 16–64 px; têm de ser DIB/BMP.

### 2. Regenerar os ícones (com `python`, Pillow 13)

- `5-Painel-Hermes`: `cd` no repo → `python tray\tools\gerar_icones.py tray\icons painel` → grava `tray\icons\app.ico`, `app-off.ico`, `hub.ico`.
- `1-Mini-Projetos\Hermes-Mobile`: `python Hermes-Mobile\tray\tools\gerar_icones.py Hermes-Mobile\tray\icons hermes` (a partir da raiz `C:\MarlonScripts\1-Mini-Projetos`).
- `81 - Alerta Planejamento Missionario CTM`: `python tray\tools\gerar_icones.py tray\icons vigia`.
- `OpenCode Mobile` (pasta do OneDrive): `python tray\tools\gerar_icones.py tray\icons opencode`.
- `ScreenShot MONITOR`: `python tray\tools\gerar_icones_monitor.py tray\icons` (grava `app.ico`/`app-off.ico`, 6 tamanhos 16–256) e copie o `hub.ico` regenerado de um dos outros repos (ex.: `5-Painel-Hermes\tray\icons\hub.ico`) para `...\ScreenShot MONITOR\tray\icons\hub.ico` (é o mesmo asset compartilhado; os bytes devem bater com o dos outros).

### 3. Conferir (ou gera o PNG de prova fora do repo, na pasta scratch)

- Cada `.ico` alterado tem todos os frames como DIB: ler o diretório ICO (cabeçalho `00 00 01 00`, `count`, 16 bytes/entrada, e os bytes do frame em `offset`) → **nenhum** frame começa com `\x89PNG` (deve ser `28 00 00 00`). Contar os frames (app/app-off/hub: 4; ScreenShot app/app-off: 6). Colar a saída no relatório.
- Render: para cada `.ico`, `powershell -NoProfile -Command "Add-Type -AssemblyName System.Drawing; [System.Drawing.Icon]::new('<ico>').ToBitmap().Save('<png na scratch>')"` → abrir/olhar o PNG e confirmar que é o desenho do projeto (não ruído). Pode ser um por repo; no relatório, diga o que viu em cada um.
- Conferir `git status --short` de cada repo: só os arquivos de `tray\icons\` (3 por repo; 2 + hub no ScreenShot) e `tray\tools\gerar_icones*.py`.

### 4. Commit por repo + push onde houver remote

- Em cada repo: `git add` **por caminho explícito** (só os arquivos alterados acima), commit com a identidade da tabela (ex.: `git -c user.name="OPENCODE-P05" -c user.email="p05@2gestor.local" commit -m "..."`) e mensagem no padrão:
  `TrayProjects: icones em ICO com frames BMP (menu do hub sem ruido) — T-P09-009`
  + linha `Ordem: sem order_id (ordem direta DEV 2026-12-21; Q-050)`.
- `1-Mini-Projetos`: depois do commit, `git push origin master` e conferir `git ls-remote origin refs/heads/master` = HEAD local; falha de push = relatar.
- Nos outros 4: **não há remote** — registrar isso no relatório.

## PROIBIDO

- Mudar qualquer desenho/cores/tamanhos (os ícones são os mesmos; só muda a codificação dos frames).
- Tocar em qualquer outro arquivo dos 5 repos (docs, manifests, `tray_core.ps1`, `hub.ps1`, `tray.ps1`), ou em qualquer outro repositório (em especial `C:\MarlonScripts\80 - CTM`, que é o P-09 e está sendo feito em brief próprio).
- `git add -A`, `git add .`, `--amend`, `rebase`, `push --force`; criar remote; tocar nos arquivos não rastreados de `1-Mini-Projetos`.
- Deixar arquivos temporários (PNG de prova) dentro dos repos.

## CONTRATO DE RETORNO

`RESULTADO / status / arquivos_alterados (por repo: caminhos + git log -1 --stat) / comandos_executados (literais) / evidencia (contagem de frames e saída da checagem de assinatura; o que viu em cada PNG) / nao_testado / riscos / proximo_passo`
