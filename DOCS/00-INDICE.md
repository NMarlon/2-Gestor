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
| "Peguei o projeto X: o que é só meu e o que está no repo dele?" | [`P-03-Jessica-Haguiwara/GESTOR.md`](P-03-Jessica-Haguiwara/GESTOR.md) |
| "Somos vários gestores: quem é de quê e como não colidir?" | [`07-GESTORES.md`](07-GESTORES.md) |
| "Qual o papel do Gerente (roteador, cobrador, escalador) e o que ele não faz?" | [`08-GERENTE/REGRAS.md`](08-GERENTE/REGRAS.md) |
| "Quando compactar a sessão e com que parâmetro?" | [`08-GERENTE/COMPACTACAO.md`](08-GERENTE/COMPACTACAO.md) |
| "Como está o andamento (mapa/estatística gerados por script/fiscal)?" | [`08-GERENTE/PAINEL-DE-GESTORES.md`](08-GERENTE/PAINEL-DE-GESTORES.md) é snapshot histórico (25/11); o mapa geral é gerado por script/fiscal a partir dos registros |
| "O que o Marlon pediu e ainda não foi entregue?" | [`08-GERENTE/LISTA-DE-PEDIDOS.md`](08-GERENTE/LISTA-DE-PEDIDOS.md) |
| "Quanto cada agente e cada projeto consumiu?" | `python scripts/consumo.py --dias 7` |

Cadernos por projeto ficam em `DOCS/P-<numero>-<nome>/GESTOR.md` e contêm apenas o
que é exclusivo do gestor. O que é do projeto mora no repo do projeto.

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

## Convenções

- Nomes de arquivo em `DOCS/` são numerados: `00` a `07`; a pasta `08-GERENTE/`
  guarda as regras e documentos do Gerente. Documento novo entra com o próximo
  número livre.
- Status: 🟢 feito e verificado · 🟡 em andamento · 🔴 bloqueado · ⚪ não iniciado.
- Toda afirmação de estado carrega **data** e **evidência** (comando + saída,
  caminho de log, URL, hash de commit).
