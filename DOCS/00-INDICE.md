# 00 — Índice da documentação

> Esta pasta é o cérebro do workspace. Leia por rota, não por curiosidade.

## Rota rápida

| Sua pergunta | Leia |
|---|---|
| "O que é este workspace e quais são as regras?" | [`../AGENTS.md`](../AGENTS.md) |
| "Como eu executo uma tarefa daqui?" | [`01-PROTOCOLO.md`](01-PROTOCOLO.md) |
| "Qual projeto existe, em que pé está, qual a evidência?" | [`02-PROJETOS.md`](02-PROJETOS.md) |
| "Já tentaram isso e deu errado?" | [`03-ERROS-E-APRENDIZADOS.md`](03-ERROS-E-APRENDIZADOS.md) |
| "O que eu faço agora?" | [`04-TAREFAS.md`](04-TAREFAS.md) |
| "O que ficou para depois?" | [`05-BACKLOG-E-IDEIAS.md`](05-BACKLOG-E-IDEIAS.md) |
| "O que está esperando o Marlon?" | [`06-PERGUNTAS.md`](06-PERGUNTAS.md) |
| "Peguei um projeto: onde está o caderno e o que é só meu?" | O caderno `GESTOR.md` mora no `DOCS/` do repo do projeto (regra de 14/12, ver `07-GESTORES.md`); neste workspace só quando for o caso (ex.: [`P-15-Hermes-API-Server/GESTOR.md`](P-15-Hermes-API-Server/GESTOR.md)) |
| "Somos vários gestores: quem é de quê e como não colidir?" | [`07-GESTORES.md`](07-GESTORES.md) |
| "Qual o papel do Gerente (roteador, cobrador, escalador) e o que ele não faz?" | [`08-GERENTE/REGRAS.md`](08-GERENTE/REGRAS.md) |
| "Quando compactar a sessão e com que parâmetro?" | [`08-GERENTE/COMPACTACAO.md`](08-GERENTE/COMPACTACAO.md) |
| "Como está o andamento (mapa/estatística gerados por script/fiscal)?" | [`08-GERENTE/PAINEL-DE-GESTORES.md`](08-GERENTE/PAINEL-DE-GESTORES.md) é snapshot histórico (25/11); o mapa geral é gerado por script/fiscal a partir dos registros |
| "O que o Marlon pediu e ainda não foi entregue?" | [`08-GERENTE/LISTA-DE-PEDIDOS.md`](08-GERENTE/LISTA-DE-PEDIDOS.md) |
| "Quanto cada agente e cada projeto consumiu?" | `python scripts/consumo.py --dias 7` |

Desde 14/12/2026 a regra específica do projeto (incluindo o caderno `GESTOR.md`) mora no
`DOCS/` do repo do projeto (`07-GESTORES.md`). Neste workspace só fica o que serve a todos,
mais o caderno que for exceção (ex.: `DOCS/P-15-Hermes-API-Server/GESTOR.md`).

`08-GERENTE/` guarda as regras e os documentos do **Gerente**: `REGRAS.md` (como o
Gerente trabalha, conforme `Dos GERENTES.md` — reescrita Industries Flow, seções 0–14),
`PARA-GESTORES.md` (canal direto Gerente ↔ Gestor, ver `Dos GERENTES.md` seções 4 e 10),
`LISTA-DE-PEDIDOS.md` e `PARA-O-MARLON.md` (pendências do DEV).
`PAINEL-DE-GESTORES.md`, `AUDITORIA-AAAA-MM-DD.md` e `MEDICOES-AAAA-MM-DD.md` são
**snapshots históricos** de medição; pela regra vigente o mapa geral e a conformidade
são gerados por script/fiscal a partir dos registros — o Gerente não mede nem mantém
mapa geral. Gestor de projeto lê; não escreve ali.

## Documentos externos ao workspace (referência)

| Caminho | O que é |
|---|---|
| `../PROJETOS_APROVADOS.md` | Lista de projetos que o Marlon autorizou. Fonte de escopo. |
| `../Definições Oficiais Manuais/Principais Regras e Princípios.md` | Princípios do Marlon. **Somente leitura.** |
| `../Definições Oficiais Manuais/Dos GERENTES.md` | Regra do Gerente — reescrita Industries Flow (seções 0–14). **Referência máxima.** |
| `../IDEA.md` | O que este workspace deve ser. |
| `../scripts/oc-brief.ps1` | Canal oficial gestor → OpenCode. |
| `../briefs/` | Histórico de briefs enviados ao OpenCode. |
| `C:\MarlonScripts\2.1 - Industries Flow\` | Pasta central da organização: mapa único de cargos/pastas e regras transversais. Todo cargo novo lê ao nascer. |
| `C:\MarlonScripts\2.3 - Fiscal\` | Casa própria do Fiscal: regras, checagens F1–F14, JSONL e desenho (script e despachante são Fase 0, ainda não implementados). |

## Convenções

- Nomes de arquivo em `DOCS/` são numerados: `00` a `07`; a pasta `08-GERENTE/`
  guarda as regras e documentos do Gerente. Documento novo entra com o próximo
  número livre.
- Status: 🟢 feito e verificado · 🟡 em andamento · 🔴 bloqueado · ⚪ não iniciado.
- Toda afirmação de estado carrega **data** e **evidência** (comando + saída,
  caminho de log, URL, hash de commit).
