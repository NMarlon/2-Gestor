# Brief T-054 — emoji no início do título das sessões do Hermes Agent

**Tarefa:** T-054 (transversal do workspace; não pertence a projeto P-XX)
**Data:** 2026-12-14
**Executor:** OpenCode
**Dir de execução:** `C:\MarlonScripts\2-Gestor`
**Escopo único:** escrever **um** script, `scripts/sessao-emoji.py`, que aplica um emoji no
início do título de sessões do Hermes Agent a partir do mapa pronto
`cache/emoji-titles.tsv`. Mais nada.

O script **não** deve ser aplicado no banco real por você. Quem aplica é o gestor, depois de
medir. Seu trabalho termina em: script escrito, testado em cópia, commitado.

---

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- Os títulos de sessão moram em `sessions.title`, num SQLite por perfil:
  `%LOCALAPPDATA%\hermes\state.db` (perfil default) e
  `%LOCALAPPDATA%\hermes\profiles\<perfil>\state.db` (8 perfis). Total medido: 9 bancos,
  938 sessões, 455 visíveis no app, **86 com título gravado**.
- O mapa `cache/emoji-titles.tsv` já existe, é a decisão editorial do gestor e está
  conferido: 86 linhas, 86 decisões, nenhuma caiu no emoji genérico. **Não edite esse
  arquivo, não o reformate, não acrescente linhas.** Formato: cabeçalho com `#`, colunas
  separadas por TAB — `db`, `session_id`, `emoji`, `titulo_atual`.
- `db` = `default` para o banco raiz; qualquer outro valor é o nome da pasta em
  `profiles\`. Os valores usados no mapa são: `default`, `ctm-p06`,
  `manager-developer-hermes`, `matematico`, `pdf-tts`, `researcher`.
- `hermes sessions rename` existe mas é uma sessão por vez e o CLI leva ~18 s de startup
  por chamada — 86 renames por essa via custariam ~26 min. Por isso o caminho é SQL direto.
- Os bancos estão em WAL e aceitam escrita com o app aberto. Nenhum outro processo está
  escrevendo nesses arquivos agora.
- `title_source='user'` já existe no banco em uso (108 linhas no perfil
  `manager-developer-hermes`) — é o valor de título definido manualmente, e é o que impede
  o auto-título de sobrescrever o emoji depois.
- **Alvo móvel, esperado:** a sessão `local-bfdbeec53d0bd57facae1f5145b4e98f1903b24406184415addd9c7b63e7f54b`
  (o título dela é "Plano para editar títulos de sessões do Hermes Agent") tem
  `title_source='llm'` e pode ser retitulada pelo auto-título **durante** esta execução. Se
  ela aparecer como `DERIVA`, isso é esperado: reporte a linha, **não** force o número, não
  edite o mapa.
- Python do PATH é 3.11; use **stdlib apenas** (`sqlite3`, `argparse`, `json`, `io`, `os`,
  `sys`, `datetime`, `unicodedata`). Não instale nada.

---

## Especificação do script

### Interface

```
python scripts/sessao-emoji.py --map cache/emoji-titles.tsv [--dry-run]
python scripts/sessao-emoji.py --map cache/emoji-titles.tsv --apply
python scripts/sessao-emoji.py --restore cache/backups/emoji-titles-<ts>.json
```

- `--hermes-root <dir>` — raiz dos bancos; default:
  `os.path.join(os.environ["LOCALAPPDATA"], "hermes")`. É o que permite testar numa cópia.
- **`--dry-run` é o padrão** quando nem `--apply` nem `--restore` forem passados. Em
  dry-run o script abre os bancos em **modo somente-leitura** (`file:...?mode=ro`, uri=True)
  e nunca executa `UPDATE`.
- `--apply` e `--restore` são mutuamente exclusivos; `--restore` não usa `--map`.

### Leitura do mapa

- TSV UTF-8; linhas que começam com `#` e linhas vazias são ignoradas.
- 4 colunas obrigatórias. Mapa inválido (arquivo ausente, coluna faltando, `session_id`
  duplicado, emoji vazio) → mensagem clara e **exit 2**, sem tocar em banco.
- `sys.stdout.reconfigure(encoding="utf-8")` no início: o console do Windows é cp1252 e
  emoji estoura `UnicodeEncodeError` sem isso.

### Aplicação (`--apply`)

Para cada linha do mapa, no banco indicado pela coluna `db`:

1. `SELECT title FROM sessions WHERE id = ?`.
2. Não existe a sessão → status **`NAO_ENCONTRADA`**, não grava.
3. `title` já começa com `"<emoji> "` → status **`JA_APLICADO`**, não grava (idempotência).
4. `title` diferente do `titulo_atual` do mapa e **não** começa com emoji → status
   **`DERIVA`**, não grava. Trava de segurança: o mapa descreve o estado que o gestor viu;
   se o título mudou desde então, o script não decide sozinho.
5. Caso contrário → status **`PENDENTE`** na leitura e, no `--apply`, grava:
   `UPDATE sessions SET title = ?, title_source = 'user' WHERE id = ?` com
   `title = emoji + " " + title_atual`, e reporta **`APLICADO`**.

Regras de gravação:

- **Backup antes do primeiro UPDATE**, não depois: `cache/backups/emoji-titles-<AAAAMMDD-HHMMSS>.json`
  (crie a pasta se não existir), com `gerado_em` (ISO com fuso), `hermes_root` e
  `itens: [{db, id, title}]` contendo o título **original** de cada sessão que será
  alterada. Se o backup falhar, o script aborta sem gravar nada (exit 2).
- Uma transação por banco, `sqlite3.connect(path, timeout=15)`, com rollback em exceção.
  Não mexer em `journal_mode`, não rodar `VACUUM`, não tocar em nenhuma outra coluna.
- Se o resumo der `PENDENTE=0`, não escrever backup nem banco; só reportar e sair 0.

### Restauração (`--restore`)

- Lê o JSON de backup e, para cada item, faz `UPDATE sessions SET title = ? WHERE id = ?`
  **somente se** o título atual começar com um emoji (senão o título foi mexido à mão
  depois; pula e reporta `PULADO`). `title_source` não é alterado no restore.

### Saída

Uma linha por sessão, legível:

```
[PENDENTE]     default           20261127_085455_4faffc  🔎 Encontrar sessão com lista de projetos
[DERIVA]       researcher        local-605c...           título mudou desde o mapa; pulado
```

E, no fim, **exatamente neste formato** (uma linha, é gate de aceite):

```
RESUMO  PENDENTE=<n>  APLICADO=<n>  JA_APLICADO=<n>  DERIVA=<n>  NAO_ENCONTRADA=<n>  ERRO=<n>
```

Códigos de saída: `0` = sem `ERRO`; `3` = houve `ERRO`, `DERIVA` ou `NAO_ENCONTRADA`;
`2` = uso/mapa/backup inválido.

### Fuso e normalização

- Não normalize o título: o `titulo_atual` do mapa é byte-a-byte o que está no banco, com
  acentos. Compare e grave como está.
- O emoji vai como está no TSV (alguns têm variation selector U+FE0F — `🏗️`, `⚙️`). Não
  remova, não “limpe”, não troque por outro parecido.

---

## Teste obrigatório em cópia (você faz)

Nunca contra a raiz real. Monte a cópia e rode nela:

```sh
mkdir -p cache/scratch/hermes-copia/profiles/researcher
cp "$LOCALAPPDATA/hermes/profiles/researcher/state.db" cache/scratch/hermes-copia/profiles/researcher/state.db
```

Mapa de teste `cache/scratch/hermes-copia/mapa-teste.tsv` com 3 linhas, derivadas do mapa
real (copie as linhas, não invente ids):

1. a sessão real do `researcher` → deve dar `PENDENTE` → `APLICADO`;
2. a mesma sessão com `titulo_atual` errado (ex.: `titulo que nao existe`) → `DERIVA`;
3. um `session_id` inexistente (`sessao-que-nao-existe`) → `NAO_ENCONTRADA`.

Prove, colando a saída real:

- `--apply --hermes-root cache/scratch/hermes-copia` → `APLICADO=1`, `DERIVA=1`,
  `NAO_ENCONTRADA=1`, backup JSON com **1 item**, e `SELECT title` da sessão começando com
  o emoji;
- `--apply` de novo → `JA_APLICADO=1`, `APLICADO=0`;
- `--restore` do backup → título volta exatamente ao original (`SELECT` antes/depois).

---

## Critério de aceite (o gestor roda isto, não você)

1. `python scripts/sessao-emoji.py --help` → exit 0 e mostra `--map`, `--dry-run`,
   `--apply`, `--restore`, `--hermes-root`.
2. `python scripts/sessao-emoji.py --map cache/emoji-titles.tsv --dry-run` →
   exit **0** e a última linha `RESUMO  PENDENTE=86  APLICADO=0  JA_APLICADO=0  DERIVA=0  NAO_ENCONTRADA=0  ERRO=0`.
   Aceito também `PENDENTE=85  …  DERIVA=1` **se** a linha derivada for a sessão
   `local-bfdbeec5…` do adendo de alvo móvel — nesse caso diga no relatório qual linha
   derivou e qual era o título novo.
3. Depois do dry-run, nada mudou no banco real:
   `hermes -p researcher sessions list | grep -c "📚"` → **0**.
4. O roteiro do teste em cópia acima, com as saídas coladas no relatório.
5. `git log -1 --format="%an <%ae>"` no commit da entrega → `OPENCODE-T054 <opencode-t054@2gestor.local>`.

---

## Proibido

- Rodar `--apply` ou `--restore` contra `%LOCALAPPDATA%\hermes` (a raiz real). Só
  `--dry-run`, que é somente-leitura.
- Editar, reformatar ou completar `cache/emoji-titles.tsv`.
- Tocar em qualquer arquivo do repo que não seja `scripts/sessao-emoji.py`.
- `git add -A`, `git add .`, `commit -a`, `--amend`, `push`. O repositório tem arquivos
  **staged de outra sessão** (`Definições Oficiais Manuais/`, `cache/gedcom-libs-survey.md`,
  `cache/pesquisa-llm-app-local-first-2026-12-06.md`, `briefs/2026-11-26-pdf-tts-auditoria.md`)
  — não encoste neles, não os commite.
- Mexer em `messages`, em qualquer outro campo de `sessions`, ou em banco que não esteja
  listado no mapa.
- Publicar, instalar serviço, criar tarefa agendada, abrir navegador.

## Commit

Caminho explícito, identidade própria:

```sh
git add scripts/sessao-emoji.py
git -c user.name="OPENCODE-T054" -c user.email="opencode-t054@2gestor.local" commit -m "T-054: script de emoji nos titulos de sessao (dry-run/apply/restore)"
```

## Contrato de retorno (8 campos, com a saída real colada)

```
RESULTADO:
status: OK | PARCIAL | BLOQUEADO
arquivos_alterados:
comandos_executados:
evidencia: (o RESUMO do dry-run real, o roteiro da cópia com SELECT antes/depois, o git log -1)
nao_testado:
riscos:
proximo_passo:
```
