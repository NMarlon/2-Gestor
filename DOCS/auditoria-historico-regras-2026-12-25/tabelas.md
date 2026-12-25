# Auditoria do historico de regras — IF-20261225-003

- Fonte Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`
- Fonte Hermes: `C:\Users\Marlon\AppData\Local\hermes`
- Fonte OpenCode: `C:\Users\Marlon\.local\share\opencode\opencode.db`
- Corte: `2026-12-24T09:34:00-03:00`
- Periodo auditado: `2026-12-21T00:00:00-03:00` -> `2026-12-25T08:49:00-03:00`
- Ordem da propria auditoria excluida do escopo: `IF-20261225-003`

## 1. Ordens: plano previo

Totais: **55** ordens | antes: 45 (sim 43, nao 2) | depois: 10 (sim 10, nao 0) | plano_previo: sim 53 / nao 2 | plano_previo_evento: sim 54 / nao 1 (antes: sim 44, nao 1; depois: sim 10, nao 0)

Classificacao: ok=53, brief_depois_do_primeiro_commit=1, brief_sem_order_id=1

| order_id | projeto | fase | ordem_ts | brief_ts | brief_arquivo_existe | brief_com_order_id | primeiro_commit_ts | primeiro_commit_sha | plano_previo | motivo | plano_previo_evento | motivo_evento | fonte |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IF-20261221-001 | IF | antes | 2026-12-21T15:07:57Z | 2026-12-21T15:29:17Z | sim | sim | 2026-12-24T02:06:43Z | 9abbdea2a80137b867685dde9d99da5184450350 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-21-if-20261221-001-fiscal-industries-flow.md (seq 3); commit: C:\MarlonScripts\2-Gestor@9abbdea2a80137b867685dde9d99da5184450350 |
| IF-20261221-002 | IF | antes | 2026-12-21T16:19:18Z | 2026-12-21T16:30:58Z | sim | sim | 2026-12-21T16:31:17Z | c38d926269ed8d84e44137610b36a7e73d14ceee | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-21-if-20261221-002-regras-soul-agents-cobranca-cadencia.md (seq 9); commit: C:\MarlonScripts\2-Gestor@c38d926269ed8d84e44137610b36a7e73d14ceee |
| IF-20261221-003 | IF | antes | 2026-12-21T21:37:31Z | 2026-12-21T21:42:14Z | sim | sim | 2026-12-21T21:42:24Z | eeee5cb49070c224bee6f41cd3f4731ab1de6841 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-21-if-20261221-003-plano-correcao-f2-p13.md (seq 16); commit: C:\MarlonScripts\2-Gestor@eeee5cb49070c224bee6f41cd3f4731ab1de6841 |
| IF-20261221-004 | IF | antes | 2026-12-21T22:15:46Z | 2026-12-21T22:18:48Z | sim | sim | 2026-12-21T22:18:58Z | fef43662965602f9fc5e460c61ead2907e3badc4 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-21-if-20261221-004-fase2-correcao-f2.md (seq 22); commit: C:\MarlonScripts\2-Gestor@fef43662965602f9fc5e460c61ead2907e3badc4 |
| IF-20261221-005 | IF | antes | 2026-12-21T22:45:07Z | 2026-12-21T22:49:57Z | sim | sim | 2026-12-21T22:50:05Z | ac16c925a3313918856983f6f7ce41ec619f10c5 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-21-if-20261221-005-p09-extensao-abrir-desligar-baixar-dia.md (seq 30); commit: C:\MarlonScripts\2.3 - Fiscal@ac16c925a3313918856983f6f7ce41ec619f10c5 |
| IF-20261221-006 | IF | antes | 2026-12-22T00:16:20Z | 2026-12-22T00:17:18Z | sim | sim | 2026-12-22T00:17:28Z | ea01d4c17d0f09a1175e5eb135db36a9f160b47e | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-21-if-20261221-006-espelho-muse.md (seq 36); commit: C:\MarlonScripts\2-Gestor@ea01d4c17d0f09a1175e5eb135db36a9f160b47e |
| IF-20261221-007 | IF | antes | 2026-12-22T00:35:50Z | 2026-12-22T03:12:17Z | sim | sim | 2026-12-22T03:00:53Z | ebbff932bded5a1171ff5acd32ed400e2ac4d7d2 | nao | brief_depois_do_primeiro_commit | nao | brief_evento_depois_do_primeiro_commit | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-21-if-20261221-007-certificado-em-lote.md (seq 50); commit: C:\MarlonScripts\2-Gestor@ebbff932bded5a1171ff5acd32ed400e2ac4d7d2 |
| IF-20261221-008 | IF | antes | 2026-12-22T01:46:32Z | 2026-12-22T01:48:28Z | sim | sim | 2026-12-22T01:48:38Z | d278cf0e95441766978053a1301a658c448a4336 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-21-if-20261221-008-curriculo-pdf-nmarlon.md (seq 44); commit: C:\MarlonScripts\2-Gestor@d278cf0e95441766978053a1301a658c448a4336 |
| IF-20261222-001 | IF | antes | 2026-12-22T04:13:39Z | 2026-12-22T04:14:35Z | sim | sim | 2026-12-22T04:14:54Z | 1d21d65b96279baf624be1d650cd48654bfe13b9 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-22-if-20261222-001-otimizacao-industries-flow.md (seq 56); commit: C:\MarlonScripts\2-Gestor@1d21d65b96279baf624be1d650cd48654bfe13b9 |
| IF-20261222-002 | P-04 | antes | 2026-12-22T04:49:20Z | 2026-12-22T04:54:04Z | sim | sim | 2026-12-22T04:54:12Z | 6fd531416296b98ed8cc86d0d53d719dac5f138e | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-22-if-20261222-002-correcao-f3-p04.md (seq 59); commit: C:\MarlonScripts\2-Gestor@6fd531416296b98ed8cc86d0d53d719dac5f138e |
| IF-20261222-003 | P-16 | antes | 2026-12-22T05:36:19Z | 2026-12-22T05:41:18Z | sim | sim | 2026-12-22T05:41:26Z | 086d2ff46422c324c842f55a299b7f6f5bbec6a5 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-22-p16-macrohard-todo.md (seq 65); commit: C:\MarlonScripts\2-Gestor@086d2ff46422c324c842f55a299b7f6f5bbec6a5 |
| IF-20261222-004 | P-16 | antes | 2026-12-22T06:03:46Z | 2026-12-22T06:04:43Z | sim | sim | 2026-12-22T06:04:45Z | a8ed1d58431110c64dc61cc06bfb01050ae6c615 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-22-p16-correcao-porta-8789.md (seq 71); commit: C:\MarlonScripts\2-Gestor@a8ed1d58431110c64dc61cc06bfb01050ae6c615 |
| IF-20261222-005 | P-09 | antes | 2026-12-22T06:41:32Z | 2026-12-22T06:42:31Z | sim | sim | 2026-12-22T06:43:30Z | 8cad80dd7c16f750c1926d1068e5c9c237e266ba | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-22-if-20261222-005-trayprojects-icones-velocidade.md (seq 77); commit: C:\MarlonScripts\2-Gestor@8cad80dd7c16f750c1926d1068e5c9c237e266ba |
| IF-20261222-006 | P-17 | antes | 2026-12-22T07:33:21Z | 2026-12-22T07:35:12Z | sim | sim | 2026-12-22T07:35:20Z | 7f494423bdd9404b8caa62a9523b232a322d6164 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-22-plusplus3d-p17-nascimento-gestor.md (seq 83); commit: C:\MarlonScripts\2-Gestor@7f494423bdd9404b8caa62a9523b232a322d6164 |
| IF-20261222-007 | IF-MODELOS | antes | 2026-12-22T12:31:49Z | 2026-12-22T12:33:42Z | sim | sim | 2026-12-22T12:33:51Z | 0fe19334e1c724ddeb5d24d3977db7a0bfe3caa8 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-22-modelos-free-primeiro-fallback.md (seq 89); commit: C:\MarlonScripts\2-Gestor@0fe19334e1c724ddeb5d24d3977db7a0bfe3caa8 |
| IF-20261222-008 | P-16 | antes | 2026-12-22T15:11:34Z | 2026-12-22T15:17:07Z | sim | sim | 2026-12-22T15:17:30Z | 1cf4cc0929821e7ec4e6fd168a1b7959d4a30574 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-22-p16-webdav-hostgator.md (seq 97); commit: C:\MarlonScripts\2-Gestor@1cf4cc0929821e7ec4e6fd168a1b7959d4a30574 |
| IF-20261223-001 | IF | antes | 2026-12-23T04:06:05Z | 2026-12-23T04:06:45Z | sim | sim | 2026-12-23T04:06:57Z | 92e3eaaf14cc62c78361c0c59b9c58b54d969708 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-escopo-por-ordem-fiscal.md (seq 110); commit: C:\MarlonScripts\2-Gestor@92e3eaaf14cc62c78361c0c59b9c58b54d969708 |
| IF-20261223-002 | IF | antes | 2026-12-23T04:48:35Z | 2026-12-23T05:07:47Z | sim | sim | 2026-12-23T05:08:03Z | 51fb925f82f607630cb1f821595ab5af18da20e4 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-painel-industries-flow-ao-vivo.md (seq 120); commit: C:\MarlonScripts\2-Gestor@51fb925f82f607630cb1f821595ab5af18da20e4 |
| IF-20261223-003 | P-16 | antes | 2026-12-23T05:01:14Z | 2026-12-23T05:02:17Z | sim | sim | 2026-12-23T05:31:13Z | c56242cee264453a1ebcd5b3c87c722f88a1eb64 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-sync-webdav-e-tarefas.md (seq 118); commit: C:\MarlonScripts\MacroHard-Todo@c56242cee264453a1ebcd5b3c87c722f88a1eb64 |
| IF-20261223-004 | P-16 | antes | 2026-12-23T06:11:23Z | 2026-12-23T06:31:02Z | sim | sim | 2026-12-23T06:31:15Z | 207b2bad01cd39883050c25c00a1ddfd25f9be43 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-parear-microsoft-macrohard-todo.md (seq 143); commit: C:\MarlonScripts\2-Gestor@207b2bad01cd39883050c25c00a1ddfd25f9be43 |
| IF-20261223-005 | P-16 | antes | 2026-12-23T07:01:54Z | 2026-12-23T07:16:20Z | sim | sim | 2026-12-23T07:16:35Z | 5135741bcffb59fb0b5c6cf5fe1e6fe2a6b0fd46 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-pareamento-completo-fantasmas.md (seq 150); commit: C:\MarlonScripts\2-Gestor@5135741bcffb59fb0b5c6cf5fe1e6fe2a6b0fd46 |
| IF-20261223-006 | P-16 | antes | 2026-12-23T12:12:05Z | 2026-12-23T12:40:08Z | sim | sim | 2026-12-23T12:40:21Z | d518ec27c29f5f23d4e56ce948440d5f5f367673 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-agrupamentos-listas-e-696x376.md (seq 157); commit: C:\MarlonScripts\2-Gestor@d518ec27c29f5f23d4e56ce948440d5f5f367673 |
| IF-20261223-007 | IF | antes | 2026-12-23T15:32:30Z | 2026-12-23T15:36:24Z | sim | sim | 2026-12-23T15:36:53Z | dc9415cdd1c8dac696f9d951931511af80758378 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-007-aperfeicoamento-industries-flow.md (seq 167); commit: C:\MarlonScripts\2-Gestor@dc9415cdd1c8dac696f9d951931511af80758378 |
| IF-20261223-008 | IF | antes | 2026-12-23T17:01:45Z | 2026-12-23T19:35:25Z | sim | sim | 2026-12-23T19:52:37Z | a9ecc27c76e3fb86be5591124d3a3642d6fa981f | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-008-aposentar-gerentes.md (seq 174); commit: C:\MarlonScripts\2-Gestor@a9ecc27c76e3fb86be5591124d3a3642d6fa981f |
| IF-20261223-009 | IF | antes | 2026-12-23T20:20:55Z | 2026-12-23T21:03:04Z | sim | nao | 2026-12-23T21:03:58Z | 863c3f1509dbcdabb15a1dc77ae60aac9f40376b | nao | brief_sem_order_id | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-009-cron-disparo.md (seq 182); commit: C:\MarlonScripts\2-Gestor@863c3f1509dbcdabb15a1dc77ae60aac9f40376b |
| IF-20261223-010 | IF | antes | 2026-12-23T20:40:31Z | 2026-12-24T02:21:58Z | sim | sim | 2026-12-24T02:22:16Z | a933d3e022f22c56b61722de74ed69e065aeafc0 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-010-painel-envio-automatico-duplicata.md (seq 277); commit: C:\MarlonScripts\2-Gestor@a933d3e022f22c56b61722de74ed69e065aeafc0 |
| IF-20261223-011 | P-04 | antes | 2026-12-23T21:04:07Z | 2026-12-23T21:04:41Z | sim | sim | 2026-12-23T21:05:39Z | 4854608c10dc374b6f68998120b111e019739ed8 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-painel-if-envio-automatico.md (seq 186); commit: C:\MarlonScripts\2-Gestor@4854608c10dc374b6f68998120b111e019739ed8 |
| IF-20261223-012 | P-16 | antes | 2026-12-23T21:47:24Z | 2026-12-23T21:48:08Z | sim | sim | 2026-12-23T21:48:27Z | a086dfc346627a868b9cc9685f63688ac886d599 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-tempo-livre-ctm.md (seq 201); commit: C:\MarlonScripts\2-Gestor@a086dfc346627a868b9cc9685f63688ac886d599 |
| IF-20261223-013 | IF | antes | 2026-12-23T21:52:06Z | 2026-12-23T21:56:26Z | sim | sim | 2026-12-23T21:56:33Z | 6dd97cb5d6145c15250245915c94bb5b94f84d84 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-013-espelhar-pacote-continuidade.md (seq 204); commit: C:\MarlonScripts\2-Gestor@6dd97cb5d6145c15250245915c94bb5b94f84d84 |
| IF-20261223-014 | IF | antes | 2026-12-23T22:52:31Z | 2026-12-23T22:54:04Z | sim | sim | 2026-12-23T22:54:18Z | b8bfa2008605fbacf6ffbe5986f6b3fa823e1176 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-014-medidor-eficiencia-fiscal.md (seq 223); commit: C:\MarlonScripts\2-Gestor@b8bfa2008605fbacf6ffbe5986f6b3fa823e1176 |
| IF-20261223-015 | IF | antes | 2026-12-23T23:47:17Z | 2026-12-23T23:49:16Z | sim | sim | 2026-12-23T23:49:22Z | b68f6ee3b1d2265bbb7b132a7ddc4d784885d58d | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-015-despacho-por-evento.md (seq 230); commit: C:\MarlonScripts\2-Gestor@b68f6ee3b1d2265bbb7b132a7ddc4d784885d58d |
| IF-20261223-016 | IF | antes | 2026-12-24T00:27:02Z | 2026-12-24T00:28:12Z | sim | sim | 2026-12-24T00:28:30Z | 1559029861c70501ccd89576521b41885e1cd71e | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-016-cron-disparo-madrugada.md (seq 238); commit: C:\MarlonScripts\2-Gestor@1559029861c70501ccd89576521b41885e1cd71e |
| IF-20261223-017 | IF | antes | 2026-12-24T00:54:44Z | 2026-12-24T00:57:11Z | sim | sim | 2026-12-24T00:57:17Z | dd0e792f4b161c04039c861de05b095d64b57118 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-017-ponte-api-perfil.md (seq 246); commit: C:\MarlonScripts\2-Gestor@dd0e792f4b161c04039c861de05b095d64b57118 |
| IF-20261223-018 | P-16 | antes | 2026-12-24T01:16:36Z | 2026-12-24T01:17:18Z | sim | sim | 2026-12-24T01:17:51Z | 293bc782c7bafe433212c3285fbb9befa5440557 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-p16-techfinder-video-fundo.md (seq 249); commit: C:\MarlonScripts\2-Gestor@293bc782c7bafe433212c3285fbb9befa5440557 |
| IF-20261223-019 | IF | antes | 2026-12-24T01:19:59Z | 2026-12-24T01:21:01Z | sim | sim | 2026-12-24T01:21:07Z | 2c9c28b352275c487bc526b9d500716e6a548861 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-019-cron-disparo-sem-teto.md (seq 260); commit: C:\MarlonScripts\2-Gestor@2c9c28b352275c487bc526b9d500716e6a548861 |
| IF-20261224-001 | IF | antes | 2026-12-24T03:02:58Z | 2026-12-24T03:06:26Z | sim | sim | 2026-12-24T03:06:40Z | ed5ad5adbe8306f9b4750d29037b3b06e6b4c26a | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-painel-fila-pendente-real.md (seq 293); commit: C:\MarlonScripts\2-Gestor@ed5ad5adbe8306f9b4750d29037b3b06e6b4c26a |
| IF-20261224-002 | IF | antes | 2026-12-24T03:03:11Z | 2026-12-24T03:59:21Z | sim | sim | 2026-12-24T03:59:35Z | 93b5381934133770437d0b9b504f7e7333e2bb0a | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-brief-minimo-relato-curto.md (seq 300); commit: C:\MarlonScripts\2-Gestor@93b5381934133770437d0b9b504f7e7333e2bb0a |
| IF-20261224-003 | IF | antes | 2026-12-24T03:03:12Z | 2026-12-24T04:58:33Z | sim | sim | 2026-12-24T04:58:47Z | 24f7386dd061f1691898383b0259d08f9c2e8a1d | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-if-20261224-003-auto-recuperacao-bloqueios.md (seq 307); commit: C:\MarlonScripts\2-Gestor@24f7386dd061f1691898383b0259d08f9c2e8a1d |
| IF-20261224-004 | IF | antes | 2026-12-24T03:03:13Z | 2026-12-24T05:34:22Z | sim | sim | 2026-12-24T05:34:38Z | 6f65974708e502bb1bd04efe6dafee2fb5be579f | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-if-20261224-004-fase-c-certificacao-eficiencia.md (seq 314); commit: C:\MarlonScripts\2-Gestor@6f65974708e502bb1bd04efe6dafee2fb5be579f |
| IF-20261224-005 | P-16 | antes | 2026-12-24T03:03:13Z | 2026-12-24T06:26:33Z | sim | sim | 2026-12-24T06:39:42Z | 05eb65033c3545a939a16d7a2afcc97fdba24318 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-p16-hostgator-app-sync-autostart.md (seq 320); commit: C:\MarlonScripts\MacroHard-Todo@05eb65033c3545a939a16d7a2afcc97fdba24318 |
| IF-20261224-006 | P-16 | antes | 2026-12-24T03:03:14Z | 2026-12-24T07:13:46Z | sim | sim | 2026-12-24T09:10:40Z | 11bd1b0c706f3b1848aa28f984b9cd4273d7decf | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-p16-altgr-w-shortcuts-fix.md (seq 328); commit: C:\MarlonScripts\2-Gestor@11bd1b0c706f3b1848aa28f984b9cd4273d7decf |
| IF-20261224-007 | IF | antes | 2026-12-24T03:03:15Z | 2026-12-24T09:45:53Z | sim | sim | 2026-12-24T09:46:09Z | fa481a9b685799bd86029d95fc3843a01550e5cc | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-if-20261224-007-p18-curriculos-info-gestor.md (seq 348); commit: C:\MarlonScripts\2-Gestor@fa481a9b685799bd86029d95fc3843a01550e5cc |
| IF-20261224-008 | P-16 | antes | 2026-12-24T03:03:15Z | 2026-12-24T10:41:57Z | sim | sim | 2026-12-24T15:12:45Z | 620dcbc6ca2a45f7f1f65fdb3f4cda6b1e641c0c | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-p16-coisas-ctm.md (seq 353); commit: C:\MarlonScripts\2-Gestor@620dcbc6ca2a45f7f1f65fdb3f4cda6b1e641c0c |
| IF-20261224-009 | P-04 | antes | 2026-12-24T03:03:16Z | 2026-12-24T15:47:32Z | sim | sim | 2026-12-24T15:47:51Z | 1cdb94b463e74b363f521fd36e0e69b1ea15b91d | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-p04-certificado-entrada-manual.md (seq 371); commit: C:\MarlonScripts\2-Gestor@1cdb94b463e74b363f521fd36e0e69b1ea15b91d |
| IF-20261224-010 | IF | antes | 2026-12-24T09:04:54Z | 2026-12-24T09:08:57Z | sim | sim | 2026-12-24T09:09:03Z | 7a21bad5fe0b784c0586175ef97cf2a4539256c4 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-if-20261224-010-cron-claim-atomico.md (seq 338); commit: C:\MarlonScripts\2-Gestor@7a21bad5fe0b784c0586175ef97cf2a4539256c4 |
| IF-20261224-011 | IF | depois | 2026-12-24T15:06:57Z | 2026-12-24T15:08:42Z | sim | sim | 2026-12-24T15:08:48Z | 27ab3af8511679486919d0947257c0b5375743de | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-if-20261224-011-perguntas-opencode-gestor.md (seq 364); commit: C:\MarlonScripts\2-Gestor@27ab3af8511679486919d0947257c0b5375743de |
| IF-20261224-012 | IF | depois | 2026-12-24T17:57:58Z | 2026-12-24T17:59:41Z | sim | sim | 2026-12-24T17:59:47Z | 20d21da7ae820111a22e0fe45d05c53fa3a8bafa | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-ensinar-goal-opencode-gestores.md (seq 379); commit: C:\MarlonScripts\2-Gestor@20d21da7ae820111a22e0fe45d05c53fa3a8bafa |
| IF-20261224-013 | P-16 | depois | 2026-12-24T18:07:08Z | 2026-12-24T18:09:38Z | sim | sim | 2026-12-24T18:09:46Z | 7bd7d34aa92d0884bef08d6e04cf1982eac52b9f | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-todo-investigar-bugs-basicos.md (seq 387); commit: C:\MarlonScripts\2-Gestor@7bd7d34aa92d0884bef08d6e04cf1982eac52b9f |
| IF-20261224-014 | IF | depois | 2026-12-24T18:15:34Z | 2026-12-24T18:18:33Z | sim | sim | 2026-12-24T18:18:38Z | 02e3a837553a7c9a2adee0f2a68c3dc57947483c | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-painel-rodando-agora-transicao.md (seq 395); commit: C:\MarlonScripts\2-Gestor@02e3a837553a7c9a2adee0f2a68c3dc57947483c |
| IF-20261224-015 | IF | depois | 2026-12-24T21:18:31Z | 2026-12-24T21:20:09Z | sim | sim | 2026-12-24T21:20:15Z | b1b5a810c25f514cd6c8fe431a41c4fccdc5e373 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-if-20261224-015-pacote-regras-painel-goal-perguntas.md (seq 403); commit: C:\MarlonScripts\2-Gestor@b1b5a810c25f514cd6c8fe431a41c4fccdc5e373 |
| IF-20261224-016 | IF | depois | 2026-12-25T00:02:31Z | 2026-12-25T00:04:13Z | sim | sim | 2026-12-25T00:04:20Z | f908fe60406c5495a9d5b83e63cb2641a593ff5a | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-if-20261224-016-certificar-perguntas-opencode.md (seq 411); commit: C:\MarlonScripts\2-Gestor@f908fe60406c5495a9d5b83e63cb2641a593ff5a |
| IF-20261224-017 | IF | depois | 2026-12-25T00:46:44Z | 2026-12-25T00:49:22Z | sim | sim | 2026-12-25T00:49:48Z | 352833b10ef6d8a79c2de733db2d3842a10b6b6c | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-if-20261224-017-painel-todos-caminhos-despacho.md (seq 419); commit: C:\MarlonScripts\2-Gestor@352833b10ef6d8a79c2de733db2d3842a10b6b6c |
| IF-20261224-018 | IF | depois | 2026-12-25T02:59:32Z | 2026-12-25T03:06:02Z | sim | sim | 2026-12-25T03:06:17Z | 8801b2430e1a276b02c50ac93cc1b8642b0aec28 | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-24-if-20261224-018-regras-sessao-unica-planejar-antes.md (seq 427); commit: C:\MarlonScripts\2-Gestor@8801b2430e1a276b02c50ac93cc1b8642b0aec28 |
| IF-20261225-001 | IF | depois | 2026-12-25T05:56:29Z | 2026-12-25T06:11:19Z | sim | sim | 2026-12-25T06:11:24Z | fc88ffe674942dc05ca41bd84f85c011d043ba4b | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-25-chave-unica-gestores.md (seq 435); commit: C:\MarlonScripts\2-Gestor@fc88ffe674942dc05ca41bd84f85c011d043ba4b |
| IF-20261225-002 | IF | depois | 2026-12-25T09:05:29Z | 2026-12-25T09:07:14Z | sim | sim | 2026-12-25T09:07:20Z | a8df2519448e9a55e0b74fecc22832949feb27ea | sim | ok | sim | ok | brief: C:\MarlonScripts\2-Gestor\briefs\2026-12-25-remotos-privados.md (seq 444); commit: C:\MarlonScripts\2-Gestor@a8df2519448e9a55e0b74fecc22832949feb27ea |

Ordens com `plano_previo=nao`:

- `IF-20261221-007` — `brief_depois_do_primeiro_commit`
- `IF-20261223-009` — `brief_sem_order_id`

Ordens com `plano_previo_evento=nao`:

- `IF-20261221-007` — `brief_evento_depois_do_primeiro_commit`

## 2. Sessoes Hermes

Periodo: `2026-12-21T00:00:00-03:00` -> `2026-12-25T08:49:00-03:00` | corte: `2026-12-24T09:34:00-03:00`

| perfil | fase | sessoes | mensagens | input | output | cache_read |
|---|---|---|---|---|---|---|
| curriculos-p18 | antes | 1 | 19 | 62412 | 5456 | 135680 |
| curriculos-p18 | depois | 0 | 0 | 0 | 0 | 0 |
| default | antes | 54 | 9044 | 14780907 | 3672617 | 538509522 |
| default | depois | 9 | 2239 | 2147429 | 868953 | 182454656 |
| macrohard-p16 | antes | 22 | 2883 | 6335932 | 1077478 | 153133876 |
| macrohard-p16 | depois | 2 | 146 | 308484 | 40510 | 4023147 |
| manager-developer-hermes | antes | 16 | 2505 | 4065270 | 1480939 | 192989699 |
| manager-developer-hermes | depois | 0 | 0 | 0 | 0 | 0 |
| matematico | antes | 1 | 3 | 12650 | 92 | 0 |
| matematico | depois | 0 | 0 | 0 | 0 | 0 |
| plusplus-p17 | antes | 1 | 19 | 60168 | 4842 | 118016 |
| plusplus-p17 | depois | 0 | 0 | 0 | 0 | 0 |
| researcher | antes | 4 | 227 | 668869 | 140092 | 13550437 |
| researcher | depois | 0 | 0 | 0 | 0 | 0 |
| techfinder-p04 | antes | 2 | 177 | 329257 | 97453 | 7678208 |
| techfinder-p04 | depois | 1 | 217 | 239557 | 69282 | 15818752 |
| TOTAL | antes | 101 | 14877 | 26315465 | 6478969 | 906115438 |
| TOTAL | depois | 12 | 2602 | 2695470 | 978745 | 202296555 |

Pos-corte: 12 sessoes | por source: api_server=8, oneshot=4 | oneshot: 4 sessoes para 3 ordens (IF-20261224-008=2, IF-20261224-009=1, IF-20261224-014=1)

Sessoes pos-corte:

| perfil | inicio_local | source | titulo | order_id | mensagens | input | output | cache_read | total_tokens |
|---|---|---|---|---|---|---|---|---|---|
| macrohard-p16 | 2026-12-24T10:30:53-03:00 | oneshot |  | IF-20261224-008 | 98 | 221232 | 24482 | 3161707 | 3407421 |
| macrohard-p16 | 2026-12-24T11:45:52-03:00 | oneshot |  | IF-20261224-008 | 48 | 87252 | 16028 | 861440 | 964720 |
| default | 2026-12-24T11:51:42-03:00 | api_server | MegaMan — Industries Flow: rede de seguranca 2026-12-24 11:49 retomada pos-teto e despacho 20.921 | IF-20261224-007 | 194 | 338648 | 95442 | 11848704 | 12282794 |
| techfinder-p04 | 2026-12-24T12:30:52-03:00 | oneshot |  | IF-20261224-009 | 217 | 239557 | 69282 | 15818752 | 16127591 |
| default | 2026-12-24T14:53:00-03:00 | api_server | MegaMan — Industries Flow: rede de seguranca 2026-12-24 14:51 despacho 20.9215 | IF-20261224-011 | 242 | 204391 | 73819 | 14248704 | 14526914 |
| default | 2026-12-24T15:16:47-03:00 | oneshot |  | IF-20261224-014 | 98 | 153688 | 27886 | 3877632 | 4059206 |
| default | 2026-12-24T17:51:37-03:00 | api_server | MegaMan — Industries Flow: rede de seguranca 2026-12-24 17:52 despacho 20.9205 | IF-20261224-014 | 404 | 238313 | 123804 | 39805568 | 40167685 |
| default | 2026-12-24T20:51:45-03:00 | api_server | MegaMan — Industries Flow: rede de seguranca 2026-12-24 20:50 despacho 20.9206 | IF-20261224-015 | 200 | 175049 | 111294 | 12732160 | 13018503 |
| default | 2026-12-24T21:28:39-03:00 | api_server | MegaMan — Industries Flow: resumo 2026-12-24 21:30 despacho 20.9207 | IF-20261224-016 | 322 | 260386 | 100918 | 28235776 | 28597080 |
| default | 2026-12-24T23:51:17-03:00 | api_server | MegaMan — Industries Flow: rede de seguranca 2026-12-24 23:49 despacho 20.923 | IF-20261224-017 | 270 | 314260 | 125495 | 29278464 | 29718219 |
| default | 2026-12-25T02:52:50-03:00 | api_server | MegaMan — Industries Flow: rede de seguranca 2026-12-25 02:50 despacho 20.9235 chave-unica | IF-20261224-018 | 269 | 256856 | 106317 | 24438016 | 24801189 |
| default | 2026-12-25T05:51:07-03:00 | api_server | MegaMan — Industries Flow: rede de seguranca 2026-12-25 05:49 despacho 20.924 remotos-privados | IF-20261225-001 | 240 | 205838 | 103978 | 17989632 | 18299448 |

## 3. Sessoes OpenCode

Periodo: `2026-12-21T00:00:00-03:00` -> `2026-12-25T08:49:00-03:00` | corte: `2026-12-24T09:34:00-03:00`

| bucket | fase | sessoes | input | output | reasoning | cache_read |
|---|---|---|---|---|---|---|
| 2-Gestor | antes | 26 | 2332357 | 383087 | 384653 | 39779845 |
| 2-Gestor | depois | 17 | 1005689 | 140467 | 149026 | 18638336 |
| 2.3-Fiscal | antes | 13 | 1239463 | 179397 | 182045 | 22879207 |
| 2.3-Fiscal | depois | 0 | 0 | 0 | 0 | 0 |
| 2.1-IndustriesFlow | antes | 1 | 26700 | 6505 | 1740 | 102912 |
| 2.1-IndustriesFlow | depois | 0 | 0 | 0 | 0 | 0 |
| MacroHard-Todo(P-16) | antes | 17 | 1135512 | 226459 | 249217 | 30671117 |
| MacroHard-Todo(P-16) | depois | 0 | 0 | 0 | 0 | 0 |
| Site-TechFinder(P-04) | antes | 3 | 582142 | 107232 | 141353 | 25331456 |
| Site-TechFinder(P-04) | depois | 8 | 526410 | 86910 | 73700 | 14400640 |
| Plus-Plus-3D(P-17) | antes | 1 | 48528 | 15395 | 8570 | 651264 |
| Plus-Plus-3D(P-17) | depois | 0 | 0 | 0 | 0 | 0 |
| Curriculos(P-18) | antes | 2 | 397828 | 83491 | 69984 | 14094336 |
| Curriculos(P-18) | depois | 0 | 0 | 0 | 0 | 0 |
| scratch/temp | antes | 6 | 468155 | 46447 | 59264 | 6452992 |
| scratch/temp | depois | 1 | 10093 | 595 | 170 | 34816 |
| outros | antes | 10 | 1374665 | 320180 | 274042 | 67972489 |
| outros | depois | 0 | 0 | 0 | 0 | 0 |
| TOTAL | antes | 79 | 7605350 | 1368193 | 1370868 | 207935618 |
| TOTAL | depois | 26 | 1542192 | 227972 | 222896 | 33073792 |

## 4. Duplicadas IF-20261224-006 (perfil macrohard-p16)

Intervalo: `2026-12-24T03:55:00-03:00` -> `2026-12-24T06:15:00-03:00` | sessoes: 9

| # | id | inicio_local | fim_local | msgs | input | output | cache_read | total_tokens | end_reason | tipo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | local-6edff68348db7125807fe1a49b4d877122493815a04493d1b6d0cbcd3db576ba | 2026-12-24T04:00:52-03:00 | 2026-12-24T05:10:46-03:00 | 208 | 186381 | 66610 | 10410240 | 10663231 | ws_orphan_reap | trabalho_real |
| 2 | local-fa83e3d987bf37843f2585a89c32e78524cbc074005224cc900860fe50625632 | 2026-12-24T04:15:57-03:00 | 2026-12-24T05:09:28-03:00 | 160 | 462315 | 46555 | 6850432 | 7359302 | ws_orphan_reap | duplicada |
| 3 | local-24f5c22575e1cfd5c904e665223b734a5ba2670cff0827b703ee3e8fe97b0c2e | 2026-12-24T04:30:58-03:00 | 2026-12-24T05:10:13-03:00 | 120 | 121693 | 28862 | 3234304 | 3384859 | ws_orphan_reap | duplicada |
| 4 | local-e86b801f2235e3f93035bc03fa28fa31288816b23fcd3b7b45a3a3a0527efc26 | 2026-12-24T04:46:03-03:00 | 2026-12-24T05:20:37-03:00 | 182 | 172842 | 61175 | 9673472 | 9907489 | ws_orphan_reap | duplicada |
| 5 | local-bba4c11bce4e1976c1fe9070af9a5c32064f4f42b14eac049a1b0269d8a16bfa | 2026-12-24T05:00:59-03:00 | 2026-12-24T05:18:08-03:00 | 55 | 153250 | 16959 | 834816 | 1005025 | ws_orphan_reap | duplicada |
| 6 | local-29ec0d37ec513f5cf87af5058779487b04ac9ec516de8ef4721c5f6bfb576928 | 2026-12-24T05:15:53-03:00 | 2026-12-24T05:27:36-03:00 | 64 | 68515 | 17410 | 1179392 | 1265317 | ws_orphan_reap | duplicada |
| 7 | local-05db62e21796227690ab9839570d0ad9e930622b21a3e3525d87bee1c8a60169 | 2026-12-24T05:30:52-03:00 | 2026-12-24T05:43:49-03:00 | 58 | 121750 | 21586 | 1466880 | 1610216 | ws_orphan_reap | duplicada |
| 8 | local-5604bc7a2cde54ebe2d48defe950491273a551230b4ad7d0e25ffe5b88400fa6 | 2026-12-24T05:45:51-03:00 | 2026-12-24T06:02:38-03:00 | 91 | 141095 | 37306 | 3486976 | 3665377 | ws_orphan_reap | duplicada |
| 9 | local-2548277d49e44dd9f2edd717b89e19876f2a60a92331c3fa6846819dc7fed759 | 2026-12-24T06:00:48-03:00 | 2026-12-24T06:09:26-03:00 | 41 | 52563 | 7878 | 368640 | 429081 | ws_orphan_reap | duplicada |

Totais das 8 duplicadas: sessoes=8 msgs=771 input=1294023 output=237731 cache_read=27094912 total_tokens=28626666

Subtotal das 5 tardias (inicio >= 2026-12-24T08:00:00Z): sessoes=5 msgs=309 input=537173 output=101139 cache_read=7336704 total_tokens=7975016

OpenCode no mesmo intervalo em MacroHard-Todo: sessoes=4 (com tokens=2, token zero=2) | totais: input=76807 output=15079 reasoning=8730 cache_read=1022464 total_tokens=1114350

| id | inicio_local | titulo | input | output | reasoning | cache_read | total_tokens |
|---|---|---|---|---|---|---|---|
| ses_d59198505fferOKpGck4z8uOj3 | 2026-12-24T04:14:13-03:00 |  | 0 | 0 | 0 | 0 | 0 |
| ses_d59197ac2ffemfuGLHwUFXe5F1 | 2026-12-24T04:14:14-03:00 | Merge v0.4.3-beta.2 e teste AltGr+W | 54666 | 8503 | 4496 | 777728 | 840897 |
| ses_d58f00644ffexE2OK2lGKdMD5y | 2026-12-24T04:59:33-03:00 |  | 0 | 0 | 0 | 0 | 0 |
| ses_d58eff770ffeKPEs0ryuHG7ID3 | 2026-12-24T04:59:36-03:00 | Retomada da IF-20261224-006 após timeout | 22141 | 6576 | 4234 | 244736 | 273453 |

## 5. Ressalvas e criterios

Criterios calculados da fonte:

- (a) `brief_anterior_sem_literal`: ordem com evento brief de menor ts <= 1o commit do intervalo base..HEAD, arquivo do brief existente e sem a linha literal 'Ordem: <order_id>' no arquivo
- (b) `commits_antes_do_brief_fora_do_intervalo`: 1o commit real da ordem (menor ts UTC entre todos os repos do despacho, trailer 'Ordem: <order_id>', fora do intervalo base..HEAD) anterior ao brief_ts; fonte: git log --all --format e fiscal_lib.trailers_ordem
- (c) `despacho_tardio`: 1o commit real da ordem (qualquer repo do despacho, trailer 'Ordem: <order_id>') anterior ao 1o commit do intervalo base..HEAD

### (a) Brief anterior ao 1o commit sem a literal `Ordem: <id>` (1)

| order_id | brief_seq | brief_ts | primeiro_commit_sha | primeiro_commit_ts | veredito_seq | veredito_gravidade | veredito_ts | brief_caminho | fonte |
|---|---|---|---|---|---|---|---|---|---|
| IF-20261223-009 | 182 | 2026-12-23T21:03:04Z | 863c3f1 | 2026-12-23T21:03:58Z | 198 | sem_achado | 2026-12-23T21:46:34Z | C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-009-cron-disparo.md | fiscal seq 182 (brief); veredito seq 198 (gravidade sem_achado); brief C:\MarlonScripts\2-Gestor\briefs\2026-12-23-if-20261223-009-cron-disparo.md |

### (b) 1o commit real anterior ao brief_ts, fora do intervalo base..HEAD (3)

| order_id | sha_curto | ts_utc | repo | assunto | fonte |
|---|---|---|---|---|---|
| IF-20261221-001 | 818de50 | 2026-12-21T14:53:24Z | C:\MarlonScripts\2-Gestor | GERENTE: brief do fiscal do Industries Flow (Fase 0) — ordem IF-20261221-001 | git log --all --format em C:\MarlonScripts\2-Gestor; brief_ts 2026-12-21T15:29:17Z |
| IF-20261222-006 | dfb1a9a | 2026-12-22T07:34:12Z | C:\MarlonScripts\Plus-Plus-3D | GERENTE: P-17 Plus-Plus 3D — base do repositorio (pasta e .gitignore) | git log --all --format em C:\MarlonScripts\Plus-Plus-3D; brief_ts 2026-12-22T07:35:12Z |
| IF-20261225-002 | 7fcd356 | 2026-12-25T09:05:31Z | C:\MarlonScripts\AutoTech | GERENTE: base do repositorio AutoTech (vazio) | git log --all --format em C:\MarlonScripts\AutoTech; brief_ts 2026-12-25T09:07:14Z |

- `IF-20261221-001`: alem do 1o commit real `818de50`, ha outros commits com trailer antes do brief_ts e fora do intervalo: `db526ff`, `75040ab`, `b39c9f3`, `d243076`

### (c) Ordens com despacho tardio: 1o commit real anterior ao 1o commit do intervalo (5)

| order_id | sha_real | ts_real_utc | repo_real | sha_intervalo | ts_intervalo_utc | repo_intervalo | fonte |
|---|---|---|---|---|---|---|---|
| IF-20261221-001 | 818de50 | 2026-12-21T14:53:24Z | C:\MarlonScripts\2-Gestor | 9abbdea | 2026-12-24T02:06:43Z | C:\MarlonScripts\2-Gestor | git log --all em C:\MarlonScripts\2-Gestor; 1o commit do intervalo C:\MarlonScripts\2-Gestor@9abbdea |
| IF-20261222-006 | dfb1a9a | 2026-12-22T07:34:12Z | C:\MarlonScripts\Plus-Plus-3D | 7f49442 | 2026-12-22T07:35:20Z | C:\MarlonScripts\2-Gestor | git log --all em C:\MarlonScripts\Plus-Plus-3D; 1o commit do intervalo C:\MarlonScripts\2-Gestor@7f49442 |
| IF-20261224-006 | 7d25f1f | 2026-12-24T07:14:39Z | C:\MarlonScripts\MacroHard-Todo | 11bd1b0 | 2026-12-24T09:10:40Z | C:\MarlonScripts\2-Gestor | git log --all em C:\MarlonScripts\MacroHard-Todo; 1o commit do intervalo C:\MarlonScripts\2-Gestor@11bd1b0 |
| IF-20261224-008 | e26ce52 | 2026-12-24T10:50:15Z | C:\MarlonScripts\MacroHard-Todo | 620dcbc | 2026-12-24T15:12:45Z | C:\MarlonScripts\2-Gestor | git log --all em C:\MarlonScripts\MacroHard-Todo; 1o commit do intervalo C:\MarlonScripts\2-Gestor@620dcbc |
| IF-20261225-002 | 7fcd356 | 2026-12-25T09:05:31Z | C:\MarlonScripts\AutoTech | a8df251 | 2026-12-25T09:07:20Z | C:\MarlonScripts\2-Gestor | git log --all em C:\MarlonScripts\AutoTech; 1o commit do intervalo C:\MarlonScripts\2-Gestor@a8df251 |

## 6. Nao medido

- Separar tokens de verificacao vs escrita de artefato dentro da mesma sessao: a fonte registra tokens por sessao, nao por tipo de acao.
- Atribuir os commits GESTOR-P16 de 2026-12-24 07:59-08:10Z a uma das sessoes sobrepostas: a identidade e compartilhada e nao ha vinculo commit->sessao na fonte.
- Custo em US$: 0 de 113 sessoes Hermes do periodo tem estimated_cost_usd > 0; actual_cost_usd preenchido em 0; cost_status={'None': 2, 'unknown': 111}; sem preco confiavel na fonte.
- O criterio estrito de `plano_previo` (exigir a linha literal `Ordem: <order_id>` no arquivo do brief) e da Fase B4 (2026-12-24T04:00:00Z) e anacronico para ordens anteriores a esse corte; por isso `plano_previo_evento` mede so a existencia de evento `brief` com arquivo antes do 1o commit do intervalo base..HEAD.
- Commits de base/setup (base do repositorio, pasta vazia, commit do proprio brief) com trailer da ordem nao sao execucao do escopo da ordem; ficam fora do intervalo base..HEAD do despacho e aparecem em `ressalvas`, nao como execucao da ordem.

