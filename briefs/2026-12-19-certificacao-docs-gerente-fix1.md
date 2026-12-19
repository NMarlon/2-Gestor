# Brief 2026-12-19 — fix1: ajustes pontuais da auditoria (2-Gestor)

## Contexto já verificado (não re-investigue)

- Repo `C:\MarlonScripts\2-Gestor`, HEAD atual `84131fe` (commit do OpenCode das DOCs).
- Quatro ajustes pequenos apontados na verificação do Gerente. Só estes 4 arquivos: `DOCS/08-GERENTE/PARA-O-MARLON.md`, `DOCS/00-INDICE.md`, `DOCS/01-PROTOCOLO.md`, `DOCS/08-GERENTE/PAINEL-DE-GESTORES.md`.
- `Definições Oficiais Manuais/Dos GERENTES.md` é intocável. Não tocar em mais nada. Sem push.

## Edições exatas

### 1. `DOCS/08-GERENTE/PARA-O-MARLON.md`
Na tabela `## Aberto`:
- Na linha que começa `| 7 | ✅ **P-08:** app criado no Diretório Padrão em 29/11;`, remover o trecho ` (item 10)` (fica `**Falta** a permissão \`Tasks.ReadWrite\`` sem parêntese).
- Trocar a linha `| 9 | ✅ **OpenCode Go:** restaurado em 18:23` por `| 8 | ✅ **OpenCode Go:** restaurado em 18:23` (só o número).
- Trocar a linha `| 8 | **P-08:** adicionar a permissão delegada` por `| 9 | **P-08:** adicionar a permissão delegada` (só o número).
Resultado esperado na tabela: linhas 1–6, 7 (P-08 app), 8 (OpenCode Go), 9 (P-08 permissão).

### 2. `DOCS/00-INDICE.md`
- Substituir a linha:
```
| "Peguei o projeto X: o que é só meu e o que está no repo dele?" | [`P-03-Jessica-Haguiwara/GESTOR.md`](P-03-Jessica-Haguiwara/GESTOR.md) |
```
por:
```
| "Peguei um projeto: onde está o caderno e o que é só meu?" | O caderno `GESTOR.md` mora no `DOCS/` do repo do projeto (regra de 14/12, ver `07-GESTORES.md`); neste workspace só quando for o caso (ex.: [`P-15-Hermes-API-Server/GESTOR.md`](P-15-Hermes-API-Server/GESTOR.md)) |
```
- Substituir as duas linhas:
```
Cadernos por projeto ficam em `DOCS/P-<numero>-<nome>/GESTOR.md` e contêm apenas o
que é exclusivo do gestor. O que é do projeto mora no repo do projeto.
```
por:
```
Desde 14/12/2026 a regra específica do projeto (incluindo o caderno `GESTOR.md`) mora no
`DOCS/` do repo do projeto (`07-GESTORES.md`). Neste workspace só fica o que serve a todos,
mais o caderno que for exceção (ex.: `DOCS/P-15-Hermes-API-Server/GESTOR.md`).
```

### 3. `DOCS/01-PROTOCOLO.md`
No `## 3. Anatomia de um brief que funciona`, o item 7 foi inserido depois da frase
`Brief vago gera retrabalho caro. Brief completo é o produto do gestor.` — colocar o item 7
antes dessa frase. O bloco final da seção deve Terminar assim:
```
6. **Commit**: mensagem pedida e escopo do `git add`.
7. **Ordem aprovada:** plano/ordem aprovados pelo DEV entram na fila com `order_id`
   (despachante) e executam sem nova aprovação, dentro das janelas e tetos. Ideia
   nova, publicação, gasto, exclusão e mudança de regra sobem ao DEV.

Brief vago gera retrabalho caro. Brief completo é o produto do gestor.
```
(ou seja: mover o bloco do item 7 para antes de `Brief vago...`; nada mais muda).

### 4. `DOCS/08-GERENTE/PAINEL-DE-GESTORES.md`
Na seção histórica `## Registro do próprio Gerente — onde parei`, substituir:
```
- Regras novas do Marlon (itens 17-22 do `Dos GERENTES.md`, 24/11): entregar resumo do que
```
por:
```
- Regras novas do Marlon (itens 17-22 do `Dos GERENTES.md`, 24/11 — numeração à época): entregar resumo do que
```

## Commit e aceite

1. Conferir `git diff --stat` (4 arquivos) e que `Dos GERENTES.md` está intocado.
2. Commit com a mesma identidade e trailer honesto:
```
bash scripts/commit-agent.sh OPENCODE-WORKSPACE \
  -m "DOCs do Gerente: ajustes da verificacao (numeracao, caminho de caderno, ordem da lista)" \
  -m "Ordem: sem order_id (ordem direta DEV via MegaMan 2026-12-19; Q-050)" \
  -- "DOCS/08-GERENTE/PARA-O-MARLON.md" "DOCS/00-INDICE.md" "DOCS/01-PROTOCOLO.md" "DOCS/08-GERENTE/PAINEL-DE-GESTORES.md"
```
3. Colar `git log -1 --format="%H %an <%ae> %s"`, `git show --stat --oneline HEAD` e `git status --short`.
4. Contrato de retorno: `RESULTADO / status / arquivos_alterados / comandos_executados / evidencia / nao_testado / riscos / proximo_passo`.
