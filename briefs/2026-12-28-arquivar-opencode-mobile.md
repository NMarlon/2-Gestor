# IF-20261228-004 — Arquivar tudo do OpenCode Mobile (pasta/git, tray icon com opção "Arquivados", tarefa agendada)

**order_id:** IF-20261228-004 · **Projeto:** IF · **Repos do despacho:** `2-Gestor` (base 6ef14fc), `2.1 - Industries Flow` (22a5998), `2.3 - Fiscal` (e2cb885) + **`80 - CTM` (P-09, base 976dabd)** que será adicionado por despacho complementar.
**Origem:** fila posição 29 (aprovada NMarlon 2026-12-28 09:19; `[fila:arquivar-opencode-mobile]`, seq 799). **Executor:** OpenCode (`OPENCODE-WORKSPACE`), trailer `Ordem: IF-20261228-004`, sem push.

## PALAVRAS DO NMARLON (letra por letra, 2026-12-28 09:19)
"Vamos começar com OpenCode mobile.. Ok tudo que se relaciona ao Open Code Mobile pode arquivar se tiver um git coloca, cria uma se tiver um git próprio beleza mas se ele estiver dentro da pasta testes ou dessas pastas compartilhadas mini projetos, eu quero que você crie uma pasta ali dentro dessa com arquivados projetos arquivados. E é o seguinte porque o Open Code Mobile é o melhor. O Open Code criou uma versão dele oficial pra celular então eu já vou usar isso, ok? Pode arquivar tudo que se relaciona ao Open Code Mobile inclusive no tray icon eh pode arquivar de lá também, lá tem uma função pode mandar o respectivo gestor que cuida desse tray icon pra ter uma opção lá de arquivados e arquivar esse. esse projeto."

## Contexto já verificado (não re-investigue)

- **Projeto OpenCode Mobile:** `C:\Users\Marlon\OneDrive\Desktop\Marlon\06 - Caixa de Ferramentas da IA\Projetos de IA\Integração OpenCode CLI Desktop com Mobile` — repo git PRÓPRIO (sem remote; último commit `eab7c61`), dentro da pasta compartilhada `Projetos de IA`. Tem `tray\manifest.json` (id `opencode-mobile`) e `scripts\Iniciar-Mobile.ps1`, `scripts\Instalar-Autostart.ps1` etc. **O gestor move a pasta** para `...\Projetos de IA\Projetos Arquivados\Integração OpenCode CLI Desktop com Mobile` (criando `Projetos Arquivados`), cria tag git `arquivado-2026-12-28` e `ARQUIVADO.md` com commit. **NÃO mova nem commite isso** (é do gestor).
- **TrayProjects (P-09):** fonte em `C:\MarlonScripts\80 - CTM\tray\` (`hub.ps1`, `tray_core.ps1`, `Instalar-Tray.ps1`, `manifest.json` P-09…); instância viva em `%LOCALAPPDATA%\TrayProjects\app\hub.ps1` (idêntico à fonte hoje), registro em `%LOCALAPPDATA%\TrayProjects\registry.json` com `{"projetos":[{"nome","id","manifest","instalado"}]}` (6 projetos: painel-hermes, hermes-mobile, opencode-mobile, vigia-p06, screenshot-monitor, p09-ctm-ics); `state.json` tem `autostart`; `pids.json` tem entrada `opencode-mobile`. Hub vivo: `powershell.exe -STA -WindowStyle Hidden -File "...\TrayProjects\app\hub.ps1"` (pid 13112), iniciado por `TrayProjects.vbs` do Startup. `hub.ps1::Update-HubMenu` monta o menu a partir de `Get-TrayRegisteredManifests` (lê os manifests dos paths do `registry.json`; **não** traz campos extras do registry — `Get-TrayRegistry` está em `tray_core.ps1:816`); `Add-TrayProjectMenu -Menu <submenu> -Manifest $p -Status $st` cria o submenu de cada projeto; `$projects.Count` decide 0/1/N.
- **Tarefa `\OpenCode Mobile - Iniciar`** (AtLogOn, `powershell.exe -NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "...\Iniciar-Mobile.ps1" -SoServidor -NoPause`) — ACL só deixa Administradores escreverem (Marlon=Read): `Set-ScheduledTask`/COM/`schtasks /Change /DISABLE` já deram Acesso negado em 28/12. **O gestor tenta `schtasks /Delete` e, se negar, deixa como pendência do NMarlon (não é trabalho do OpenCode).**
- Regra 26: nada de console visível; subprocessos com `CREATE_NO_WINDOW`; nenhum `Start-Process` de janela.
- Último E = E-086. `2-Gestor/DOCS/16-PONTE-FILA-APROVADA-MOTOR.md` existe.

## Escopo do OpenCode (só código/docs; sistema é do gestor)

1. **`C:\MarlonScripts\80 - CTM\tray\hub.ps1` — suporte a arquivados (fonte).**
   - Em `Update-HubMenu` (início): ler `$reg = Get-TrayRegistry`; montar `$idsArq` = ids das entradas com `arquivado = true`; `$todos = @(Get-TrayRegisteredManifests)`; `$projects = @($todos | Where-Object { $idsArq -notcontains [string]$_.id })`; `$arquivados = @($todos | Where-Object { $idsArq -contains [string]$_.id })`. `HubProjectsCount`/texto do ícone contam só ativos.
   - Nos 3 caminhos do menu (0 projetos / 1 projeto / N projetos): acrescentar, quando `$arquivados.Count -gt 0`, um item **`Arquivados (N)`** com submenu: um item por projeto arquivado (`"<nome> - arquivado"`), cada um com DropDown = submenu de `Add-TrayProjectMenu` (para ainda poder ver status/abrir pasta). Ativos continuam como hoje, fora do submenu de arquivados.
   - Nada mais muda em `hub.ps1`/`tray_core.ps1` (contrato do manifesto intacto; `tray_core.ps1` NÃO precisa mudar se o flag vier do registry como acima).
   - **NÃO copie para `%LOCALAPPDATA%` nem mate/religue o hub** — o gestor faz (cópia + restart + prova). **NÃO edite `registry.json`/`manifest.json`/`pids.json`** (gestor).
2. **`80 - CTM/tray/README.md`**: 3–5 linhas documentando: `registry.json` entrada ganha `"arquivado": true` e o projeto sai da lista ativa do hub e aparece em `Arquivados (N)`; nada mais (manifesto segue igual; reinstalar não apaga).
3. **`2-Gestor/DOCS/03-ERROS-E-APRENDIZADOS.md`**: não mexer (sem erro novo).
4. Verificação: `powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "& { $e=$null; $null=[System.Management.Automation.Language.Parser]::ParseFile('C:\MarlonScripts\80 - CTM\tray\hub.ps1',[ref]$null,[ref]$e); if($e){$e|%{$_.Message}; exit 1}else{'parse ok'} }"`; `git -C "C:\MarlonScripts\80 - CTM" diff --stat` = `tray/hub.ps1`, `tray/README.md`.
5. Commit em **`80 - CTM`** (não é o repo de trabalho padrão — use `cd "C:/MarlonScripts/80 - CTM"`):
   ```
   cd "C:/MarlonScripts/80 - CTM" && bash "C:/MarlonScripts/2-Gestor/scripts/commit-agent.sh" OPENCODE-WORKSPACE -m "TrayProjects: opcao Arquivados no hub (registry arquivado=true) + README" -m "Ordem: IF-20261228-004" -- tray/hub.ps1 tray/README.md
   ```
   O commit NÃO toca os outros repos do despacho (2-Gestor/2.1/2.3 só recebem brief/relato/ledger do gestor).

## Proibido

- Mover a pasta do OpenCode Mobile, editar registry/state/pids do TrayProjects, matar/religar o hub, mexer em tarefa agendada, apagar pasta, mexer no `manifest.json` do OpenCode Mobile — **tudo isso é do gestor**.
- Tocar `motor/`, `fiscal`, `2.3`, `2.1` (só leitura); push; `git add -A`/`.`/`--amend`; janela/console visível; segredo em texto; inventar regra.
- Rodar `oc-brief`/`varrer_janelas` de novo.

## Critério de aceite

1. `git -C "C:/MarlonScripts/80 - CTM" show --stat HEAD` = `tray/hub.ps1` (~+25/−3), `tray/README.md` (~+4); autor `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; trailer `Ordem: IF-20261228-004`.
2. Parse ok do `hub.ps1` colado.
3. Diff de `hub.ps1`: `$idsArq`/`$projects`/`$arquivados` + item `Arquivados (N)` nos 3 caminhos; `Add-TrayProjectMenu` reutilizado; nada fora de `Update-HubMenu`.

## Contrato de retorno

`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia` (parse/diff/commit), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`. Sem pergunta aberta; se faltar decisão, UMA linha `Decidir GESTOR-IF: ...`.

Ordem: IF-20261228-004
