# 00 — Índice da documentação

> Esta pasta é o cérebro do workspace. Leia por rota, não por curiosidade.

## Rota rápida

| Sua pergunta | Leia |
|---|---|
| "O que é este workspace e quais são as regras?" | [`../AGENTS.md`](../AGENTS.md) |
| "Como eu executo uma tarefa daqui?" | [`01-PROTOCOLO.md`](01-PROTOCOLO.md) |
| "Qual projeto existe, em que pé está, qual a evidência?" | [`02-PROJETOS.md`](02-PROJETOS.md) |
| "Qual o template copiável de brief mínimo?" | [`TEMPLATE-BRIEF-MINIMO.md`](TEMPLATE-BRIEF-MINIMO.md) |
| "Qual o formato v1 e o template copiável do relato curto fixo?" | [`TEMPLATE-RELATO-CURTO.md`](TEMPLATE-RELATO-CURTO.md) e `C:\MarlonScripts\2.1 - Industries Flow\DOCS\BRIEF-E-RELATO-PADRAO.md` |
| "Já tentaram isso e deu errado?" | [`03-ERROS-E-APRENDIZADOS.md`](03-ERROS-E-APRENDIZADOS.md) |
| "Qual o histórico de tarefas (fechadas e abertas)?" | [`04-TAREFAS.md`](04-TAREFAS.md) — registro histórico, não a fila ativa; a frente ativa é a fila aprovada + ledger do Industries Flow (`C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl`, motor em `C:\MarlonScripts\2.1 - Industries Flow`) |
| "O que ficou para depois?" | [`05-BACKLOG-E-IDEIAS.md`](05-BACKLOG-E-IDEIAS.md) |
| "O que está esperando o Marlon?" | [`06-PERGUNTAS.md`](06-PERGUNTAS.md) |
| "Peguei um projeto: onde está o caderno e o que é só meu?" | O caderno `GESTOR.md` mora no `DOCS/` do repo do projeto (regra de 14/12, ver `07-GESTORES.md`); neste workspace só quando for o caso (ex.: [`P-15-Hermes-API-Server/GESTOR.md`](P-15-Hermes-API-Server/GESTOR.md)) |
| "Somos vários gestores: quem é de quê e como não colidir?" | [`07-GESTORES.md`](07-GESTORES.md) |
| "O Gerente foi aposentado: onde está o histórico e quem escala exceção?" | [`08-GERENTE/REGRAS.md`](08-GERENTE/REGRAS.md) (histórico, aposentado em 2026-12-23); exceção: `07-GESTORES.md` / `MAPA.md` da central |
| "Quando compactar a sessão e com que parâmetro?" | [`08-GERENTE/COMPACTACAO.md`](08-GERENTE/COMPACTACAO.md) |
| "Posso usar o `/goal` do OpenCode e como se escreve?" | [`09-GOAL-OPENCODE.md`](09-GOAL-OPENCODE.md) (canônico) |
| "O OpenCode fez uma pergunta objetiva ao gestor: como responder e registrar?" | [`10-PERGUNTAS-OPENCODE.md`](10-PERGUNTAS-OPENCODE.md) (canônico) |
| "Sessão única, planejar antes, perguntas, /goal com coleira e pré-averiguação do plano (regras do NMarlon de 2026-12-24)?" | [`11-REGRAS-NMARLON-2026-12-24.md`](11-REGRAS-NMARLON-2026-12-24.md) (canônico) |
| "Pode abrir janela/console visível na área de trabalho do Marlon? Como agendar PowerShell oculto?" | [`12-REGRAS-OCULTAS-2026-12-26.md`](12-REGRAS-OCULTAS-2026-12-26.md) (canônico) |
| "Toda espera tem prazo e escalada? Como funcionam sessão presa, unknown_execution, backoff e liveness?" | [`13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md`](13-ESPERAS-PRAZO-ESCALADA-2026-12-26.md) (canônico) |
| "Pedido direto do DEV ao MegaMan: quem faz? Quando vai ao Hermes?" | [`14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md`](14-REGRA-MEGAMAN-FAZ-DIRETO-2026-12-26.md) (canônico) |
| "Revisão adversarial: o que é, quando fazer, quem faz, como registrar?" | [`15-REVISAO-ADVERSARIAL-2026-12-26.md`](15-REVISAO-ADVERSARIAL-2026-12-26.md) (canônico) |
| "Ponte fila aprovada -> motor: como o item aprovado vira ordem e o motor despacha a próxima sozinho?" | [`16-PONTE-FILA-APROVADA-MOTOR.md`](16-PONTE-FILA-APROVADA-MOTOR.md) (canônico) |
| "Como funciona o espelho automático do pacote MegaMan (release GitHub privada, script sem IA)?" | [`17-ESPELHO-AUTOMATICO.md`](17-ESPELHO-AUTOMATICO.md) (canônico) |
| "Teto de ciclos Gestor↔OpenCode (3 idas e voltas) e chave única on/off?" | [`18-TETO-CICLOS-GESTOR-OPENCODE.md`](18-TETO-CICLOS-GESTOR-OPENCODE.md) (canônico) |
| "Como está o andamento (mapa/estatística gerados por script/fiscal)?" | [`08-GERENTE/PAINEL-DE-GESTORES.md`](08-GERENTE/PAINEL-DE-GESTORES.md) é snapshot histórico (25/11); o mapa geral é gerado por script/fiscal a partir dos registros |
| "O que o Marlon pediu e ainda não foi entregue?" | [`08-GERENTE/LISTA-DE-PEDIDOS.md`](08-GERENTE/LISTA-DE-PEDIDOS.md) |
| "Quanto cada agente e cada projeto consumiu?" | `python scripts/consumo.py --dias 7` |
| "Como funciona a auto-recuperação de bloqueios conhecidos (Fase B5)?" | `scripts\auto_recuperacao.py` (playbook) e `C:\MarlonScripts\2.1 - Industries Flow\DOCS\AUTO-RECUPERACAO.md` (contrato) |
| "Como funciona a certificação de eficiência da semana e o relatório final (Fase C)?" | `scripts\certificacao_eficiencia.py` (instrumento) e `C:\MarlonScripts\2.1 - Industries Flow\DOCS\CERTIFICACAO-EFICIENCIA.md` (contrato) |

Desde 14/12/2026 a regra específica do projeto (incluindo o caderno `GESTOR.md`) mora no
`DOCS/` do repo do projeto (`07-GESTORES.md`). Neste workspace só fica o que serve a todos,
mais o caderno que for exceção (ex.: `DOCS/P-15-Hermes-API-Server/GESTOR.md`).

`08-GERENTE/` guarda o **histórico do cargo de Gerente, aposentado em 2026-12-23**
(ordem `IF-20261223-008`, decisão do DEV): `REGRAS.md` (como o Gerente trabalhava,
conforme `Dos GERENTES.md` — reescrita Industries Flow, seções 0–14),
`PARA-GESTORES.md` (canal aposentado Gerente ↔ Gestor, ver `Dos GERENTES.md` seções 4 e 10),
`LISTA-DE-PEDIDOS.md` e `PARA-O-MARLON.md` (pendências do DEV).
`PAINEL-DE-GESTORES.md`, `AUDITORIA-AAAA-MM-DD.md` e `MEDICOES-AAAA-MM-DD.md` são
**snapshots históricos** de medição; pela regra vigente o mapa geral e a conformidade
são gerados por script/fiscal a partir dos registros. A exceção (gestor travado, quebra de
regra, conflito entre projetos) escala ao **MegaMan**. Gestor de projeto lê; não escreve ali.

## Documentos externos ao workspace (referência)

| Caminho | O que é |
|---|---|
| `../PROJETOS_APROVADOS.md` | Lista de projetos que o Marlon autorizou. Fonte de escopo. |
| `../Definições Oficiais Manuais/Principais Regras e Princípios.md` | Princípios do Marlon. **Somente leitura.** |
| `../Definições Oficiais Manuais/Dos GERENTES.md` | Regra da organização — reescrita Industries Flow (seções 0–14), com a emenda de 2026-12-23: Gerente aposentado, exceção ao MegaMan. **Referência máxima.** |
| `../IDEA.md` | O que este workspace deve ser. |
| `../scripts/oc-brief.ps1` | Canal oficial gestor → OpenCode. |
| `../briefs/` | Histórico de briefs enviados ao OpenCode. |
| `C:\MarlonScripts\2.1 - Industries Flow\` | Pasta central da organização: mapa único de cargos/pastas e regras transversais. Todo cargo novo lê ao nascer. |
| `C:\MarlonScripts\2.3 - Fiscal\` | Casa própria do Fiscal: regras, checagens F1–F14, JSONL e desenho (script, despachante e JSONL são a Fase 0, implementada em 21/12/2026 — `DOCS/FASE-0.md` no próprio 2.3). |

## Convenções

- Nomes de arquivo em `DOCS/` são numerados: `00` a `07`; a pasta `08-GERENTE/`
  guarda o histórico do cargo de Gerente, aposentado em 2026-12-23. Documento novo entra
  com o próximo número livre.
- Status: 🟢 feito e verificado · 🟡 em andamento · 🔴 bloqueado · ⚪ não iniciado.
- Toda afirmação de estado carrega **data** e **evidência** (comando + saída,
  caminho de log, URL, hash de commit).
