# Brief 2026-12-19 — fix2: notas históricas em planos (3 arquivos)

## Contexto já verificado (não re-investigue)

- Repo `C:\MarlonScripts\2-Gestor`, HEAD atual `37b12fc`.
- Só 3 arquivos `.md`. `Definições Oficiais Manuais/Dos GERENTES.md` é intocável; nada fora destes 3.
- Sem push; sem tocar em `scripts/`, `briefs/` ou `cache/`.

## Edições exatas

### 1. `DOCS/08-GERENTE/PLANO-AGENDADOR-IA-2026-11-29.md`
Inserir, logo depois do título `# Plano — "Agendador por IA" · MCP do Microsoft To Do (P-08)`:
```
> **Nota (19/12/2026):** plano histórico (29/11), não executado. Pela reescrita `Dos GERENTES.md`
> (seções 0–1, 6 e 7), o Gerente não mede nem absolve; a medição independente da F5 é do fiscal, e
> o consumo do OpenCode Go é medido por script/MegaMan. O resto permanece como plano daquela data.
```

### 2. `DOCS/08-GERENTE/PLANO-CONSUMO-TOKENS-2026-11-26.md`
Inserir, logo depois do título `# Plano de contenção de tokens — 26/11/2026`:
```
> **Nota (19/12/2026):** plano histórico (26/11). Pela regra vigente (`Dos GERENTES.md`, seção 7),
> o consumo do OpenCode Go é medido por **script/MegaMan**, não pelo Gerente; ao sinal de teto ou
> previsão de estouro, o Gerente para de despachar e escala ao DEV via MegaMan.
```

### 3. `DOCS/08-GERENTE/LISTA-DE-PEDIDOS.md`
Na tabela do item 24, substituir o trecho `itens 23-25 lidos;` por `itens 23-25 lidos (numeração à época);` (só isso).

## Commit e aceite

1. `git diff --stat` deve mostrar exatamente esses 3 arquivos; `Definições Oficiais Manuais/Dos GERENTES.md` intocado.
2. Commit:
```
bash scripts/commit-agent.sh OPENCODE-WORKSPACE \
  -m "DOCs do Gerente: notas historicas em planos de consumo/agendador e numeracao a epoca" \
  -m "Ordem: sem order_id (ordem direta DEV via MegaMan 2026-12-19; Q-050)" \
  -- "DOCS/08-GERENTE/PLANO-AGENDADOR-IA-2026-11-29.md" "DOCS/08-GERENTE/PLANO-CONSUMO-TOKENS-2026-11-26.md" "DOCS/08-GERENTE/LISTA-DE-PEDIDOS.md"
```
3. Colar `git log -1 --format="%H %an <%ae> %s"`, `git show --stat --oneline HEAD` e `git status --short`.
4. Contrato de retorno de 8 campos.
