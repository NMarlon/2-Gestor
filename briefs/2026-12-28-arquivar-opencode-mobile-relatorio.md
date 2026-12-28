# IF-20261228-004 — relato: arquivar tudo do OpenCode Mobile (pasta/git, tray "Arquivados", tarefa bloqueada por ACL)

## RESULTADO
CONCLUIDO COM PENDENCIA EXTERNA — (1) **Pasta/repo do projeto movida** para `Projetos de IA\Projetos Arquivados\Integração OpenCode CLI Desktop com Mobile`; repo git próprio preservado (tag `arquivado-2026-12-28`; commit `5647e54` com `ARQUIVADO.md`). (2) **Tray Icon (TrayProjects/P-09):** opção **`Arquivados (N)`** no hub implementada na fonte (`80 - CTM` `9cce9d4`), `registry.json` do TrayProjects com `"arquivado": true` + manifest no novo caminho, `hub.ps1` vivo atualizado e hub religado (pid 12744, `hub iniciado ... 6 projeto(s)`). (3) **Tarefa agendada `\OpenCode Mobile - Iniciar`**: remoção/desativação NEGADA por ACL (ver bloqueio) — pendência do NMarlon. (4) Atalhos `.lnk` do OpenCode Mobile (Desktop e Start Menu) removidos (apontei para o script movido). Também conferido: o serviço `opencode-cli.exe serve --service` (pid 23284) segue de pé porque é o serviço geral do OpenCode desktop/CLI, não só do mobile (não matei).

## status
CONCLUIDO PARCIAL — só a tarefa agendada ficou bloqueada (ACL: Marlon=Read; Administradores=Write; sessão não elevada; UAC seria janela visível).

## arquivos_alterados
- `80 - CTM` `9cce9d4` (OPENCODE-WORKSPACE, trailer): `tray/hub.ps1` (+36/−1: lê `registry`, separa `$projects`/`$arquivados`, item `Arquivados (N)` com submenu `Add-TrayProjectMenu` nos 3 caminhos — 0/1/N projetos), `tray/README.md` (+9). Push feito (`976dabd..9cce9d4`).
- Projeto arquivado (repo próprio, sem remote): `...\Projetos Arquivados\Integração OpenCode CLI Desktop com Mobile` — `ARQUIVADO.md` novo, commit `5647e54` (GESTOR-IF), tag `arquivado-2026-12-28`.
- `%LOCALAPPDATA%\TrayProjects\registry.json`: entrada `opencode-mobile` com `"arquivado": true` e `manifest` no novo caminho; `app\hub.ps1` = cópia do fonte novo; hub religado (pid 12744).
- Removidos: `Desktop\Desktop\OpenCode Mobile.lnk`, `Start Menu\Programs\OpenCode Mobile.lnk` (apontavam para o script no caminho antigo).
- `2-Gestor`: brief `cf69e3a`; este relato. `2.1`/`2.3`: só ledger/relatórios do gestor (sem código).

## comandos_executados
- OpenCode (1 rodada, exit 0, free): editou `80-CTM/tray/hub.ps1`+README, commit `9cce9d4`.
- Gestor: `os.rename` da pasta; commit/tag no repo arquivado; edição do `registry.json`; `schtasks /Delete /TN 'OpenCode Mobile - Iniciar' /F` → **Acesso negado**; `Set-ScheduledTask`/COM/`schtasks /Change /DISABLE` → negados (já em 28/12); `Remove-Item` dos 2 `.lnk`; `Stop-Process` do hub 13112 + relançar via `TrayProjects.vbs` (Startup) → pid 12744; `git push` (80-CTM, 2-Gestor) OK.

## evidencia
- Pasta: `src existe: True` → movida → `src existe agora: False | dst existe: True` (`Projetos Arquivados` criado).
- Git do arquivado: `git log --oneline -1` = `5647e54 arquivado: projeto OpenCode Mobile arquivado em 2026-12-28 e movido para Projetos Arquivados ...`; `git tag` = `arquivado-2026-12-28`.
- Tray: `git -C "80 - CTM" show --stat 9cce9d4` = `tray/README.md +9`, `tray/hub.ps1 +36/−1`; push `976dabd..9cce9d4 HEAD -> master` (0/0). Hub: `hub.log` `2026-12-28 09:57:17 [hub] hub iniciado (pid 12744, 6 projeto(s))`; processo vivo pid 12744; `registry.json`: `"arquivado": true`.
- Tarefa: `ERRO: Acesso negado` (schtasks /Delete /F); ACL `C:\Windows\System32\Tasks\OpenCode Mobile - Iniciar`: `Marlon Read, Synchronize` / `Administradores FullControl`; `admin=False`.
- `git rev-list --left-right --count origin/master...HEAD`: 80-CTM 0/0, 2-Gestor 0/0 (pushed), 2.1 0/0; 2.3 sem remoto.

## nao_testado
- Clique físico no menu do tray (não há como; provado por código + hub religado sem erro no log; se o hub antigo ficasse em memória o menu não mudaria — foi morto e relançado, pid novo).
- Logon real para a tarefa agendada (segue ativa até o NMarlon remover — pisca PowerShell no próximo logon).
- Matar/limpar `opencode-cli serve --service` (pid 23284) e `tailscale serve` — deliberadamente não: serviço geral do OpenCode desktop; decidir com NMarlon.

## riscos
- No próximo logon a tarefa `OpenCode Mobile - Iniciar` ainda roda (janela oculta de powershell visível) e o script aponta para a pasta movida → falha no arranque (erro no log dela). A remoção precisa do admin (comando pronto abaixo).
- `hub.ps1` novo: se algo no menu falhar, o hub erra ao abrir o menu; rollback = `git checkout 976dabd -- tray/hub.ps1` e recopiar p/ `%LOCALAPPDATA%`; registro permanece.

## proximo_passo
- NMarlon (PowerShell elevado): `schtasks /Delete /TN "OpenCode Mobile - Iniciar" /F` (ou `Disable-ScheduledTask -TaskName 'OpenCode Mobile - Iniciar'`).
- Confirmar visualmente o menu do ícone (Arquivados (1) → OpenCode Mobile - arquivado).
- Depois: `pagina-hues-and-cues-download` (próxima, já registrada como IF-20261228-005).

## Delegacao
- OpenCode (1 rodada, free, exit 0): `80-CTM/tray/hub.ps1` + README (`9cce9d4`, push).
- Gestor: moving da pasta + tag/commit/ARQUIVADO, registry, cópia do hub + restart, atalhos, tentativa da tarefa (negada), pushes, relato/fechamento.

## Perguntas do OpenCode
nenhuma

## Onde está registrado
`2-Gestor`: `briefs/2026-12-28-arquivar-opencode-mobile.md` (`cf69e3a`), este relato; `80 - CTM`: `9cce9d4`; repo arquivado: `5647e54` + tag; `LocalAppData\TrayProjects\registry.json`; `2.3 - Fiscal`: ledger seq 799 (ordem), 800 (despacho), 802 (brief), 803 (despacho do 80-CTM), este relato.

Ordem: IF-20261228-004
