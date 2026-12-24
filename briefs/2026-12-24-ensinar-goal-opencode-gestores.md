# IF-20261224-012 — Ensinar o /goal do OpenCode aos gestores (brief)

- **order_id:** IF-20261224-012
- **Projeto:** IF
- **Origem:** DEV via MegaMan (posição 20.9215 da fila, aprovada por NMarlon em 2026-12-24 11:36)
- **Repos do despacho:** `C:\MarlonScripts\2-Gestor`, `C:\MarlonScripts\2.1 - Industries Flow`, `C:\MarlonScripts\2.3 - Fiscal`
- **Executor:** OpenCode (delegado); gestor/MegaMan só registra, verifica na fonte, relata e fecha.

## Plano escrito (aprovado antes de executar)

1. OpenCode cria o documento canônico `2-Gestor/DOCS/09-GOAL-OPENCODE.md` autorizando e ensinando os gestores a usar o `/goal` do OpenCode, com todo o conteúdo obrigatório abaixo.
2. OpenCode acrescenta ponteiros mínimos (1–2 linhas, sem duplicar a regra): uma linha na tabela de rota de `2-Gestor/DOCS/00-INDICE.md` e uma seção curta em `2.1 - Industries Flow/RESUMO-1-PAGINA.md` apontando para o documento canônico.
3. OpenCode confere no próprio ambiente/CLI como o `/goal` é invocado e documenta só o que for real; não inventa flag nem sintaxe.
4. OpenCode commita nos dois repos tocados como `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261224-012` (2.1 não tem remoto: commit local; 2-Gestor tem remoto `origin/master`).
5. Gestor/MegaMan verifica os arquivos e commits na fonte, commita relato (+ adendo de veredito depois do fiscal) como `GESTOR-IF` com trailer, faz push do 2-Gestor e registra/fecha no despachante.

## Contexto já verificado (não re-investigue)

- Decisão do NMarlon em 2026-12-24 09:34: **planejar antes sempre**; o plano escrito é reavaliado/aprovado antes da execução; bug ou novidade = parar e replanejar.
- O `/goal` do OpenCode **não substitui** o plano escrito aprovado antes da execução nem a auditoria do Fiscal; as condições de aceitação do `/goal` vêm do plano aprovado.
- Docs dos gestores: `2-Gestor/DOCS/` (índice em `00-INDICE.md`, regra de não duplicar em `07-GESTORES.md`). Resumo que toda sessão lê primeiro: `2.1 - Industries Flow/RESUMO-1-PAGINA.md`.
- Não existe hoje documento sobre `/goal` em `2-Gestor/DOCS` nem em `2.1/DOCS` (busca feita; só menções periféricas no espelho).
- `SOUL.md`/`AGENTS.md` de perfil só podem ser editados por OpenCode delegado pelo gestor, nunca pela ferramenta do Hermes Agent. (Esta ordem não pede editá-los.)

## Escopo único

Produzir o documento canônico do `/goal` em `2-Gestor/DOCS/09-GOAL-OPENCODE.md` e os dois ponteiros (00-INDICE e RESUMO-1-PAGINA). Nada além disso.

## Conteúdo obrigatório do documento (`09-GOAL-OPENCODE.md`, em pt-BR, ~1 página)

1. **Autorização:** o gestor pode usar o `/goal` do OpenCode durante a execução de uma ordem, **depois** de o plano escrito estar aprovado; o `/goal` é ferramenta de execução, não de decisão.
2. **Regras de um `/goal` bem-formado:**
   - meta escrita **em inglês** (o texto do goal em inglês; o documento em português);
   - **condições de aceitação explícitas e verificáveis**, extraídas do plano escrito aprovado (não inventadas no goal);
   - **teto explícito de tempo e/ou de tokens**;
   - **condição de parada explícita** (ao cumprir o aceite, ao atingir o teto, ou ao encontrar bug/novidade — parar e replanejar).
3. **Limites de autoridade:** o `/goal` não substitui o plano escrito aprovado antes da execução (decisão NMarlon 2026-12-24 09:34), não amplia escopo, não autoriza mudar regra e não substitui a auditoria do Fiscal; condições de aceitação vêm do plano aprovado.
4. **Exemplo bem-formado** (bloco literal de `/goal`, texto em inglês, com meta, acceptance criteria, time/token cap e stop condition) e **exemplo malformado** (sem condições de aceitação OU sem teto), com a indicação de que deve ser recusado/reformulado e o que falta.
5. **Onde mora:** este arquivo é o lugar canônico; os outros documentos só apontam para cá (não duplicar a regra).
6. **Nota de fronteira:** `SOUL.md`/`AGENTS.md` de perfil continuam só via OpenCode delegado pelo gestor, nunca pela ferramenta do Hermes.
7. Ponteiro em `00-INDICE.md` (linha na rota rápida) e em `RESUMO-1-PAGINA.md` (seção curta com link/caminho do canônico), sem repetir o conteúdo.

## Proibido

- Editar `SOUL.md`/`AGENTS.md` de perfil ou qualquer config do Hermes.
- Tocar código de projeto, scripts, deploy, fila ou JSONL do Fiscal.
- Alterar regras existentes além dos dois ponteiros; reescrever arquivos compartilhados inteiros.
- `git add -A`/`git add .`/`commit -a`, `--amend`, `rebase`, `push --force`.
- Editar este brief depois de registrado.

## Critério de aceite (verificável)

- `2-Gestor/DOCS/09-GOAL-OPENCODE.md` existe e contém, de forma explícita: meta em inglês; condições de aceitação do plano aprovado; teto de tempo/tokens; condição de parada; precedência sobre plano/fiscal; exemplo bem-formado e exemplo malformado recusável.
- `2-Gestor/DOCS/00-INDICE.md` e `2.1 - Industries Flow/RESUMO-1-PAGINA.md` apontam para o canônico sem duplicar a regra.
- Commit(s) `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261224-012` nos repos tocados; `git status` dos caminhos tocados limpo.
- Evidência no retorno: caminhos, trechos-chave (grep), hashes dos commits, resultado de `git log`/`git status`.

## Contrato de retorno

Resposta curta com: arquivos criados/alterados, commits (hash, autor, trailer), como confirmou a sintaxe real do `/goal`, e o que não foi testado. O executor commita a própria entrega; não faz push do 2-Gestor sem conferir (se fizer, registre no retorno). Qualquer bloqueio: parar e relatar em vez de improvisar.

Ordem: IF-20261224-012
