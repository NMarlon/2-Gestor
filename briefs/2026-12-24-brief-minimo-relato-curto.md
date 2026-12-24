# Brief · IF-20261224-002 · Fase B4: brief mínimo por referência + relato curto fixo (Fiscal reprova fora do formato)

**order_id:** `IF-20261224-002`
**Projeto:** IF · **Origem:** DEV via MegaMan (fila aprovada posição 20.93; decisão NMarlon 2026-12-23 12:31, plano fluxo eficiente — Fase B4).
**Repos do despacho:**
- `C:\MarlonScripts\2.3 - Fiscal` (SEM remoto) — `scripts\fiscal.py`, `scripts\test_fiscal.py`, `DOCS\FASE-0.md`, `DOCS\CHECAGENS-F1-F14.md`
- `C:\MarlonScripts\2.1 - Industries Flow` (SEM remoto) — `DOCS\BRIEF-E-RELATO-PADRAO.md` (novo), `RESUMO-1-PAGINA.md`, `REGRAS.md`, `README.md`
- `C:\MarlonScripts\2-Gestor` (`origin` master) — `AGENTS.md`, `DOCS\TEMPLATE-BRIEF-MINIMO.md` (novo), `DOCS\TEMPLATE-RELATO-CURTO.md` (novo), `DOCS\00-INDICE.md`
**Executor:** OpenCode — identidade `OPENCODE-WORKSPACE`; **todo commit desta ordem leva, em linha própria, o trailer `Ordem: IF-20261224-002`**.
**Push:** não faça push; o gestor faz o push antes de fechar.

## Contexto já verificado (não re-investigue)

- `despachante.py` já tem `registrar-ordem --arquivo-ordem <arquivo>` e `brief --da-ordem` (brief por referência, desde IF-20261222-001). O F3/F7 do Fiscal já valida brief existente, nome `AAAA-MM-DD-*.md`, sha e registro antes do 1º commit. Falta nesta ordem: a **norma do brief mínimo** e o **relato curto fixo** objetivo, com o Fiscal reprovando relato fora do formato.
- Hoje o F5 (`fiscal.py`, bloco `# --- F5 relato ---` ~linha 1199) só procura os 9 nomes de `RELATO_CAMPOS` como substring em qualquer lugar do texto, além de sha, delegação e prova de uso (ordem de produto, IF-20261223-007). Relato de 17 KB em formato livre passa.
- **Vigência (crítico):** `fiscal.py auditar --auto` (sem `--order`) audita TODAS as ordens do log. Se a regra nova valesse para o histórico, relatos antigos (ex.: 12.977 chars do IF-20261224-001, sem linha final `Ordem:`) virariam F5 leve; F5 já tem histórico leve no projeto IF (vereditos seq 122 e 274) → reincidência = grave + pausa da fila. Por isso os checks novos valem só para eventos `relato`/`brief` com `ts >= "2026-12-24T04:00:00Z"` — constante `FORMATO_B4_DESDE = "2026-12-24T04:00:00Z"`, comparando o `ts` do evento no log (não o `--now`). O relato desta ordem e todos os futuros caem depois do corte.
- Relatos reais recentes já usam `## RESULTADO` … `## Onde está registrado` e terminam com `Ordem: <order_id>` (ex.: `briefs\2026-12-24-painel-fila-pendente-real-relatorio.md`), mas a fixture sintética da suíte (`conteudo_relato()` em `test_fiscal.py` ~linha 228) usa `CAMPO: ...` — precisa ser atualizada; nomes de fixture como `2026-12-21-relato-a.md` precisam virar `*-relatorio.md`.
- O relato desta ordem será escrito pelo gestor já no formato v1.

## Escopo único

### 1. `2.3 - Fiscal\scripts\fiscal.py` — Fiscal reprova formato v1 (com corte por data)

a) Constantes: `RELATO_MAX_CHARS = 8000`; `FORMATO_B4_DESDE = "2026-12-24T04:00:00Z"`; `RELATO_NAME_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-.*-relatorio\.md$")`.

b) Helper `problemas_formato_relato(texto: str, order_id: str) -> list[str]` — **formato relato curto fixo v1**:
   - a primeira linha não vazia começa com `# ` (título);
   - as 9 seções obrigatórias de `RELATO_CAMPOS` aparecem como título nível 2 `## <rótulo>` (texto do título comparado casefold com o rótulo; `Onde está registrado` com acento), exatamente uma vez cada, na ordem relativa canônica da tupla; o conteúdo de cada seção (linhas até o próximo título `^#{1,6}\s` ou EOF) não é vazio (`.strip()`); seções extras `## ...` são permitidas (ex.: `## Delegacao`);
   - a última linha não vazia é exatamente `Ordem: <order_id>`;
   - `len(texto) <= RELATO_MAX_CHARS`;
   - devolve uma mensagem curta por violação (ex.: `sem titulo '# ...' na primeira linha`; `secao ausente: ...`; `secao fora de ordem: ...`; `secao duplicada: ...`; `secao vazia: ...`; `ultima linha deveria ser 'Ordem: <order_id>'`; `N caracteres > 8000`).

c) No bloco F5, para cada evento `relato` da ordem com `ts >= FORMATO_B4_DESDE` (usar `fl.parse_iso(r["ts"])`): nome do arquivo precisa casar `RELATO_NAME_RE` e `problemas_formato_relato(texto, oid)` entra em `problemas` com prefixo `fora do formato v1: ` (mesmo achado F5 leve já existente; mensagem única). Os checks atuais de F5 continuam (campos, sha, delegação, prova de uso). Eventos antes do corte: nada muda.

d) No bloco F3/F7, para cada evento `brief` com `ts >= FORMATO_B4_DESDE` e arquivo legível:
   - F3 leve se o texto do brief não contiver a literal `Ordem: <order_id>` (mensagem `brief minimo sem instrucao de trailer Ordem: <oid>`);
   - se a ordem tiver `arquivo_ordem` e o caminho do brief for o mesmo arquivo (`fl.normalizar_caminho`), F7 leve quando `brief.sha256 != ordem.arquivo_ordem_sha256` (`arquivo da ordem (brief por referencia) alterado depois do registro da ordem`).
   - Antes do corte: nada muda.

e) Não mexer em F1–F4/F6/F8–F14, no `despachante.py`, no `medidor_eficiencia.py`, no JSONL real nem em `relatorios\`.

### 2. `2.3 - Fiscal\scripts\test_fiscal.py`

- Atualizar `conteudo_relato()` para o formato v1 (título, 9 seções `## ` com conteúdo, última linha `Ordem: <order_id>`; receber o `order_id`) e os nomes de fixture para `*-relatorio.md`. Manter a suíte atual inteira verde (63 testes; é longa — rodar em background e aguardar).
- Testes novos (classe própria, ex.: `FormatoRelatoV1Test`, via subprocess como o resto): relato v1 válido → sem F5; relato legado `CAMPO: ...` → F5 leve; seção fora de ordem → F5; seção vazia → F5; sem `Ordem:` ou com ordem errada → F5; > 8000 chars → F5; nome fora de `*-relatorio.md` → F5; relato com `ts` anterior ao corte em formato legado → sem F5; `brief --da-ordem` válido → sem F3/F7; arquivo da ordem alterado depois do registro → F7 leve; brief pós-corte sem `Ordem: <oid>` → F3 leve. Conferir gravidade leve e `pausa=false`.

### 3. Docs (norma v1 + templates)

- `2.1 - Industries Flow\DOCS\BRIEF-E-RELATO-PADRAO.md` (novo): norma v1 — (i) brief mínimo por referência (ordem com arquivo em `briefs\AAAA-MM-DD-*.md`: `registrar-ordem --arquivo-ordem`, `brief --da-ordem`, sem reescrever; sem arquivo: template mínimo com cabeçalho — order_id, projeto, origem, repos, trailer — e seções `## Contexto já verificado (não re-investigue)`, `## Escopo único`, `## Proibido`, `## Critério de aceite (verificável)`, `## Contrato de retorno`); (ii) formato do relato v1 (itens de 1b, nome `*-relatorio.md`, teto 8.000, corte `2026-12-24T04:00:00Z`); (iii) o que o Fiscal reprova (F5/F7/F3 acima; leve, reincidência escala); templates completos dos dois.
- `2.1\RESUMO-1-PAGINA.md`: seção curta "Brief mínimo e relato curto fixo (Fase B4, IF-20261224-002)" apontando o doc novo e o corte.
- `2.1\REGRAS.md`: regra nova 24 (brief mínimo + relato curto fixo; Fiscal reprova relato fora do formato v1 a partir de 2026-12-24T04:00:00Z) e linha "Atualizado".
- `2.1\README.md`: tabela de arquivos com o doc novo.
- `2.3 - Fiscal\DOCS\FASE-0.md`: linha F5 (acrescentar formato v1 + corte) e seção "Relato curto fixo e brief minimo (Fase B4, IF-20261224-002)" com regras, constantes, corte e exemplos.
- `2.3 - Fiscal\DOCS\CHECAGENS-F1-F14.md`: atualizar redação de F5 (formato v1), F3 (trailer mínimo pós-corte) e F7 (arquivo da ordem no brief por referência), com a vigência.
- `2-Gestor\AGENTS.md`: seção "Brief para o executor — forma" atualizada com brief mínimo (referência + template) e relato curto fixo v1 + corte.
- `2-Gestor\DOCS\TEMPLATE-BRIEF-MINIMO.md` e `TEMPLATE-RELATO-CURTO.md` (novos, copiáveis) e linha em `DOCS\00-INDICE.md`.

Template canônico do relato (para doc e templates):

```markdown
# <order_id> — <assunto> (relato)

## RESULTADO
<...>

## status
<CONCLUIDO | PARCIAL | BLOQUEADO — frase de estado>

## arquivos_alterados
<...>

## comandos_executados
<...>

## evidencia
<...>

## nao_testado
<...>

## riscos
<...>

## proximo_passo
<...>

## Onde está registrado
<...>

Ordem: <order_id>
```

## Proibido

- Tocar em `2.3 - Fiscal\log\industries-flow.jsonl`, `relatorios\`, `log\`, ou em qualquer arquivo do repo `Site TechFinder Servicos`; editar brief/relato de outras ordens; `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push`, `push --force`; `SOUL.md`/`AGENTS.md` de perfil Hermes.
- Aplicar o formato novo a eventos anteriores a `2026-12-24T04:00:00Z` (quebraria a auditoria `--auto` do histórico).
- Rodar `despachante.py registrar-ordem/despachar/brief/relato/fechar` (é do gestor).

## Critério de aceite (verificável)

1. Testes novos: v1 válido sem F5; cada violação gera F5 leve (exit 2) com `fora do formato v1:` na evidência; cenário pré-corte sem F5.
2. `python scripts\test_fiscal.py` inteiro verde (todos os testes, incluindo os novos), com saída crua colada.
3. Commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261224-002` nos 3 repos; `git status --short` limpo (fora ignorados); `grep -n "FORMATO_B4_DESDE" scripts\fiscal.py` e `grep -n "relato curto fixo"` nos docs acham o texto.

## Contrato de retorno

Responder no fim com, literalmente: `RESULTADO`, `status`, `arquivos_alterados` (por repo, com hashes), `comandos_executados`, `evidencia` (saídas cruas dos testes), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado` e a delegação. O relato oficial desta ordem (formato v1) é do gestor.
