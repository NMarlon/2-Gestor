# Brief 2026-12-19 — docs do 2-Gestor: pasta central Industries Flow + regra commit+push sempre, commit e push

## Contexto já verificado (não re-investigue)

- Repo `C:\MarlonScripts\2-Gestor`, branch `master`, remoto `origin` = `https://github.com/NMarlon/2-Gestor.git`.
- HEAD = o commit do Gerente que trouxe os dois briefs de 19/12; `git status --short` só mostra `?? cache/scratch/` (pré-existente; não tocar).
- Ordem do DEV (NMarlon) via MegaMan, 19/12/2026; sem `order_id` (`Q-050`).
- `Definições Oficiais Manuais/` é **intocável**. `AGENTS.md` também **não** se edita neste brief (mudança de AGENTS exige aprovação do DEV — vira `Q-053`).
- Só os 6 arquivos abaixo. Sem tocar em `scripts/`, `briefs/`, `cache/`, projetos nem Tech Finder. Nada de segredos.

## Escopo único

Editar 6 `.md` com as regras novas (pasta central `C:\MarlonScripts\2.1 - Industries Flow`; commit sempre + push sempre), commitar com `OPENCODE-WORKSPACE` e fazer `push` de `master` para `origin`.

---

## 1. `DOCS/08-GERENTE/REGRAS.md` — 4 edições

### 1.1 Logo abaixo do bloco de origem (depois da linha `reconciliação de 19/12/2026.`)

Inserir:

```markdown
**Pasta central (19/12/2026):** todo cargo novo/criado lê `C:\MarlonScripts\2.1 - Industries Flow` ao nascer — mapa único de cargos/pastas e regras da organização. A pasta central aponta para as docs de cada cargo; não as substitui nem duplica.
```

### 1.2 Na lista **Faz**, depois do item `- Mantém a documentação própria dos Gerentes atualizada e comitada.`

Inserir:

```markdown
- **Commit e push:** todo commit deste repo vai para `origin/master` por conta própria assim que
  fica pronto, depois de conferir o diff; push que falha é relatado na hora (regra do DEV,
  19/12/2026). `push --force` é proibido.
```

### 1.3 Na lista **Não faz**, substituir o item inteiro

```markdown
- **Não faz push de repositório de projeto.** O repositório deste workspace é mantido comitado e
  atualizado pelo Gerente (`Dos GERENTES.md`, seção 6; `AGENTS.md`).
```

por:

```markdown
- **Não deixa trabalho sem envio.** Com remoto, a IA responsável faz `push` do próprio commit
  assim que fica pronto, sem esperar pedido; se o push falhar, relata imediatamente (regra do
  DEV, 19/12/2026). `push --force` é proibido.
```

### 1.4 Na seção **4.1 Commit**, acrescentar ao fim (depois do item `Assinatura`):

```markdown
- **Push sempre (regra do DEV, 19/12/2026).** Todo repo tocado é commitado; com remoto, a IA
  responsável faz `push` por conta própria assim que o commit fica pronto, sem esperar pedido,
  e registra no relato. **Push falhou → relatar imediatamente**; trabalho não enviado não fica
  de lado. Repo sem remoto: dizer isso no relato. `push --force` proibido.
```

---

## 2. `DOCS/07-GESTORES.md` — 3 edições

### 2.1 Depois do bloco de citação inicial (antes de `## O modelo em uma frase`)

Inserir:

```markdown
> **Pasta central (19/12/2026):** todo cargo novo/criado lê `C:\MarlonScripts\2.1 - Industries Flow`
> (`README.md`, `MAPA.md`, `REGRAS.md`) ao nascer — mapa único de cargos/pastas e regras da
> organização. As docs de cada cargo continuam nas pastas dos cargos; a central aponta, não duplica.
```

### 2.2 Na seção **Git num workspace compartilhado**, ao fim (depois do parágrafo `Se for de outro gestor, deixe como está: ele commita.` e antes de `## A camada acima: Gerente`)

Inserir:

```markdown
**Commit sempre + push sempre (regra do DEV, 19/12/2026).** Todo repo tocado é commitado; com
remoto, a IA responsável faz `push` por conta própria assim que o commit fica pronto — sem
esperar pedido do DEV — e registra no relato. Se o push falhar, **relatar imediatamente**:
trabalho não enviado não fica de lado. `git add -A`/`commit -a` e `push --force` continuam
proibidos.
```

### 2.3 No bullet **GitHub do workspace atualizado** (seção "O que o Gerente deve ao conjunto"), substituir

```markdown
- **GitHub do workspace atualizado** — commit próprio e `push` deste repo depois de
  conferir o diff (`AGENTS.md`); repo de projeto sem push sem pedido do Marlon.
```

por:

```markdown
- **GitHub do workspace atualizado** — commit próprio e `push` deste repo depois de
  conferir o diff (`AGENTS.md`); com remoto, todo repo recebe push da IA responsável
  (regra do DEV, 19/12/2026).
```

---

## 3. `DOCS/01-PROTOCOLO.md` — 2 edições

### 3.1 No item 3 da seção **3. Anatomia de um brief que funciona**, substituir

```markdown
3. **Restrições**: o que não tocar, o que não instalar, sem `push`, sem segredo.
```

por:

```markdown
3. **Restrições**: o que não tocar, o que não instalar, o que não publicar, sem segredo; push
   conforme a regra de 19/12/2026 (commit sempre + push sempre).
```

### 3.2 Na seção **5. Commit**, substituir o último bullet

```markdown
- **Nunca** `push` de repositório de projeto sem pedido explícito do Marlon; o repo
  deste workspace segue a regra do Gerente (`AGENTS.md`).
```

por:

```markdown
- **Commit sempre + push sempre (regra do DEV, 19/12/2026):** com remoto, a IA responsável faz
  `push` por conta própria assim que o commit fica pronto; se falhar, relata na hora. Nunca
  `push --force`. O repo deste workspace segue também a regra do Gerente (`AGENTS.md`).
```

---

## 4. `DOCS/00-INDICE.md` — 1 edição

Na tabela **Documentos externos ao workspace (referência)**, depois da linha

```markdown
| `../briefs/` | Histórico de briefs enviados ao OpenCode. |
```

inserir duas linhas:

```markdown
| `C:\MarlonScripts\2.1 - Industries Flow\` | Pasta central da organização: mapa único de cargos/pastas e regras transversais. Todo cargo novo lê ao nascer. |
| `C:\MarlonScripts\2.3 - Fiscal\` | Casa própria do Fiscal: regras, checagens F1–F14, JSONL e desenho (script e despachante são Fase 0, ainda não implementados). |
```

---

## 5. `DOCS/08-GERENTE/PARA-GESTORES.md` — acrescentar ao fim (nunca editar blocos antigos)

Acrescentar exatamente:

```markdown

---

## M-030 · TODOS os projetos · 2026-12-19 · pasta central e commit+push sempre

Duas regras novas do DEV (NMarlon), valem para Gerente, Gestores e Executores:

1. **Pasta central `Industries Flow`:** todo cargo novo/criado lê `C:\MarlonScripts\2.1 - Industries Flow`
   (`README.md`, `MAPA.md`, `REGRAS.md`) ao nascer — mapa único de cargos/pastas e regras da
   organização. Docs de cargo continuam na pasta do cargo; a central só aponta.
2. **Commit sempre + PUSH sempre:** todo repo tocado é commitado; com remoto, a IA responsável faz
   `push` por conta própria assim que o commit fica pronto — sem esperar pedido — e relata.
   **Push falhou → relatar imediatamente**, não deixar trabalho não enviado de lado.
   `push --force` e `git add -A` continuam proibidos.

Registro: `DOCS/08-GERENTE/REGRAS.md` (§1, §4.1), `DOCS/07-GESTORES.md`, `DOCS/01-PROTOCOLO.md`.
```

---

## 6. `DOCS/06-PERGUNTAS.md` — acrescentar ao fim

Acrescentar exatamente:

```markdown

---

## Q-053 · 2-Gestor · `AGENTS.md` ainda restringe push de repo de projeto; a regra nova do DEV (19/12) é push sempre

**Contexto:** a ordem do DEV de 19/12/2026 manda registrar "commit sempre + PUSH sempre, por conta
própria das IAs, relatando imediatamente quando o push falhar". O `AGENTS.md` (linhas 102-103) diz
"Repo de projeto não recebe push sem pedido explícito do Marlon", e `DOCS/01-PROTOCOLO.md` dizia o
mesmo. As docs de operação foram atualizadas (`REGRAS.md`, `07-GESTORES.md`, `01-PROTOCOLO.md`);
o `AGENTS.md` só muda com aprovação prévia e por escrito do Marlon sobre o texto exato.

**Opções:**
(a) aprovar o texto novo para o `AGENTS.md` e substituir a restrição por: "com remoto, a IA
    responsável faz push do próprio commit assim que fica pronto; push que falha é relatado na hora;
    `push --force` proibido";
(b) manter o `AGENTS.md` como está e a regra nova valer só nas demais docs.

**Default:** (a) — a regra nova do DEV (19/12) prevalece; o `AGENTS.md` fica com a redação antiga
até a aprovação do texto exato.

---

## Q-054 · 2-Gestor · Descrição operacional de F1–F14 (Fase 0 do Fiscal)

**Contexto:** a ordem de 19/12/2026 traz os códigos e a classificação do plano do Fiscal aprovado
em 18/12 (graves F1, F2, F8, F9, F13, F14; leves F3, F4, F5, F6, F7, F10, F11, F12), mas o texto
completo do plano não está em arquivo na máquina. `C:\MarlonScripts\2.3 - Fiscal\DOCS\CHECAGENS-F1-F14.md`
registra os códigos e a classificação recebidos e a descrição operacional de cada gatilho redigida
nesta casa para a Fase 0 implementar.

**Opções:**
(a) confirmar as descrições como estão;
(b) o DEV envia o texto original do plano para ajuste antes do script.

**Default:** (a) — a Fase 0 segue a tabela registrada, salvo correção do DEV antes.
```

---

## 7. Commit e push

1. Antes: `git status --short` (só pode aparecer `?? cache/scratch/`).
2. Conferir `git diff --stat` = exatamente esses 6 arquivos.
3. Commit (assinatura de executor; `git add` embutido pelo wrapper, só os caminhos nomeados):

```bash
cd /c/MarlonScripts/2-Gestor
bash scripts/commit-agent.sh OPENCODE-WORKSPACE \
  -m "docs: pasta central Industries Flow e commit+push sempre nas DOCs de Gerente e Gestores" \
  -m "Ordem: sem order_id (ordem direta DEV via MegaMan 2026-12-19; Q-050)" \
  -- "DOCS/08-GERENTE/REGRAS.md" "DOCS/07-GESTORES.md" "DOCS/01-PROTOCOLO.md" "DOCS/00-INDICE.md" "DOCS/08-GERENTE/PARA-GESTORES.md" "DOCS/06-PERGUNTAS.md"
```

4. Push de `master` para `origin` (usar o Git for Windows com o helper `manager`; **nunca** `--force`):

```bash
cd /c/MarlonScripts/2-Gestor
GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never "C:/Program Files/Git/cmd/git.exe" -c credential.helper= -c credential.helper=manager push origin master
```

5. Conferir depois: `git rev-list --left-right --count origin/master...master` deve devolver `0\t0`; `git log --oneline -2`; `git log -1 --format="%H %an <%ae> %s"` e o trailer `Ordem:` em `%B`.
6. Se o push falhar: **não** repetir às cegas nem forçar; colar a saída literal do erro no relatório (`nao_testado`/`riscos`) — o Gerente tratará.

## Critério de aceite

- `git diff --stat HEAD~1..HEAD` = os 6 arquivos acima, nada além.
- As strings novas presentes nos 6 arquivos; `Definições Oficiais Manuais/` e `AGENTS.md` intocados (`git status --short` final limpo, exceto `?? cache/scratch/`).
- Push ok: `origin/master...master` = `0 0` e hash do commit igual ao de `git ls-remote origin master` (colar).
- Relatório de 8 campos com as evidências.
