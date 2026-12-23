# Adendo ao relato — Ordem IF-20261223-003 — execução paralela da mesma ordem e estado dos dois remotos

**Ordem:** IF-20261223-003 (P-16) · **Gestor:** GESTOR-P16 (perfil `macrohard-p16`, esta sessão) · adendo ao relato `briefs/2026-12-23-p16-sync-webdav-e-tarefas-relatorio.md` (registrado seq 124).

## RESULTADO

O trabalho desta sessão (sync do app no WebDAV local/Tailscale + 12 tarefas via CLI no remoto local) está concluído e medido. **ADENDO medido na conferência (02:29):** outra sessão do GESTOR-P16 (mesmo perfil) executou a mesma ordem com rumo para o HostGator e criou as mesmas 12 tarefas no `data.json` da HostGator; existem agora **duas cópias** (servidor local e HostGator) com IDs diferentes. Nada foi apagado; a decisão de rumo e da duplicata é do DEV via MegaMan.

## status

🟢 concluído nesta sessão · ⚠️ pendência de decisão: duplicidade entre os dois remotos (local × HostGator)

## arquivos_alterados

- Este adendo: `C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-sync-webdav-e-tarefas-adendo.md` (novo).
- `docs/GESTOR.md` (repo `MacroHard-Todo`): bullet "Execução paralela" na seção da ordem.
- Nada mais foi alterado desde o relato principal; nenhum dado apagado.

## comandos_executados

- `GET` autenticado `https://techfinder.dev.br/macrohard-dav/mht/MacroHardTodo/data.json` (02:29, leitura, sem escrita; salvo em `cache/scratch/hostgator-data-after.json`).
- Leitura do relato da outra sessão: `briefs/2026-12-23-p16-hostgator-12-tarefas-relatorio.md` (02:26).
- Leitura do `data.json` local e do `todo-data.json` do app.

## evidencia

- **Servidor local** (`127.0.0.1:8789/mht/MacroHardTodo/data.json`, 02:22-02:23): 40 listas, 504 tarefas; lista nova `📆 Planejamento Semanal` = `list_c5c20e0e-00a1-45e5-a178-dc510ca53f7b`; 12 tarefas novas (`task_32a254a3…`, `task_af07185e…`, `task_bd94d0ca…`, `task_6c69b182…`, `task_c7de8574…`, `task_c0e26d5b…`, `task_c8a5e0ee…`, `task_6e122732…`, `task_54261211…`, `task_5fc02d90…`, `task_1fddfdc5…`, `task_4b776c45…`).
- **HostGator** (`GET` 02:29): 40 listas, 504 tarefas, `deviceId` `dev_mxyr1bke-rdfv88vj`; lista nova `📆 Planejamento Semanal` = `list_4b98f475-71cf-4097-8fe4-8e466cc4ca8d`; 12 tarefas novas (`task_7b6940fd…`, `task_dfd798b5…`, `task_fc24e2a2…`, `task_0521e549…`, `task_f48bf43a…`, `task_73771bbd…`, `task_972b9025…`, `task_995abbde…`, `task_e08ad3c0…`, `task_08e0c98b…`, `task_ba0396de…`, `task_92099a1f…`); a lista `list_c5c20e0e…` (local) não existe lá.
- **App do PC:** `settings.webdavUrl` = `https://marlon-dell-pc.tail6ded59.ts.net:8445/mht` (local), `lastSyncAt` 1798003343116, 40 listas, 504 tarefas.
- **Relato da outra sessão (02:26):** afirma que a ordem mudou o rumo para o HostGator ("oficializar SO o HostGator") e que o MegaMan finalizou o `pythonw` PID 23472. Esta sessão não recebeu essa mudança de rumo — recebeu a ordem com a URL local/Tailscale e, sem saber, reiniciou o servidor local (PID 37336) e restaurou o `tailscale serve :8445` às 02:16-02:17 para destravar o sync do app.

## nao_testado

- O merge entre os dois remotos (apontar o app ao HostGator juntaria duas listas de mesmo nome e 24 tarefas) — não testado e não recomendado sem decisão.
- Idem relato principal: UI do app, celular Android físico.

## riscos

- **Duplicidade:** 2 listas `📆 Planejamento Semanal` (uma em cada remoto, mesmo nome, IDs diferentes) e 24 tarefas (12 em cada remoto) se os remotos forem fundidos; é preciso decidir o remoto oficial e apagar o conjunto duplicado do outro (exige ordem).
- Servidor local e `tailscale serve :8445` estão ativos por ação desta sessão (com autostart); se o rumo for o HostGator, precisam ser desligados.
- Veredito fiscal seq 122 (grave, pausa do P-16): F2 (commit `51fb925` da IF-20261223-002 caiu no intervalo base..HEAD do despacho desta ordem) + F5 (sem relato no momento da auditoria). O relato foi registrado depois (seq 124); o Gerente registrou exceção F2 (seq 123).

## proximo_passo

Decisão do MegaMan/DEV: (1) rumo — servidor local ou HostGator; (2) o que fazer com a duplicata (apagar as 12 tarefas + lista de um dos remotos); (3) fechamento e veredito da ordem.

## Onde está registrado

`C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-sync-webdav-e-tarefas-relatorio.md` (relato principal), este adendo, `C:\MarlonScripts\MacroHard-Todo\docs\GESTOR.md` (seção "Ordem IF-20261223-003") e o relato da outra sessão em `briefs/2026-12-23-p16-hostgator-12-tarefas-relatorio.md`.
