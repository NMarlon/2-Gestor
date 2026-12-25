# IF-20261225-012 — Fase 4: lastro das afirmações e sinais de alucinação (brief)

- **order_id:** IF-20261225-012 · **Projeto:** IF
- **Origem:** DEV via MegaMan 17:40 (Fases 1–6); Fase 3 aceita (veredito 538 sem_achado).
- **Repo:** 2.1 (`base 3f5af9c…`). **Executor:** OpenCode, `OPENCODE-WORKSPACE`, trailer `Ordem: IF-20261225-012`; sem push.
- **PALAVRAS DO NMARLON (literal):** "Eu mesmo rodo, mas já pode seguir com todas as outras fases né? O que mais falta?" (17:40); resposta 9: "só quando a sessão atual começar à alucinar..." / "não quero que só concorde com isso, você DEVE pesquisar..." (16:44).

## Contexto verificado (NÃO re-investigue)

- `motor/` já tem: `config.py`, `ledger.py` (`ler_eventos`), `estado.py`, `claim.py`, `envelope.py`, `ponte.py`, `despachante.py`, `checar.py`, `ver.py`, `propor.py`, testes 16 OK.
- Ledger: `C:/MarlonScripts/2.3 - Fiscal/log/industries-flow.jsonl`; eventos `brief`/`relato` têm `order_id`, `caminho`, `sha256`.
- `state.db` dos perfis: `sessions`, `messages` (role, tool_name, tool_calls, timestamp).
- Git do host em `C:/Program Files/Git/cmd/git.exe` (subprocess com `git` do PATH falha no Windows; usar caminho completo se existir, senão `shutil.which("git")`).

## Escopo único (2.1/motor/)

1. **`config.py`**: acrescentar `GIT_EXE` (caminho acima se existir) e helper `rodar_git(args, cwd)` se precisar (timeout, sem shell).
2. **`lastro.py`** (novo; stdlib; sem IA):
   - `sha256_arquivo(path) -> str`.
   - `verificar_afirmacao(af: dict, raiz_repos: list[Path], log_path: str) -> dict {"ok": bool, "motivo": str}` para tipos: `arquivo` (`caminho`: existe em alguma raiz), `arquivo_sha` (`caminho`+`sha256`: existe e hash confere), `commit` (`sha`: `git cat-file -e <sha>^{commit}` em alguma raiz, timeout 10), `evento` (`order_id`+`evento`: existe no ledger).
   - `extrair_afirmacoes(texto: str) -> list[dict]`: extrai de um relato (texto) claims verificáveis: `commit <sha 7–40 hex>` (com ou sem crases) e caminhos entre crases que contenham `/` e terminem em `.py|.md|.json|.jsonl|.ps1` (ignorar os que tenham `<`, `*`, `...`).
   - `avaliar(order_id, texto_relato, log_path, raiz_repos, extras=None) -> dict {"total","com_lastro","sem_lastro":[{"tipo","valor","motivo"}],"lastro_ok"}`.
   - CLI: `python motor/lastro.py --order <id> --relato <path> [--log PATH] [--json]`; imprime total/com_lastro/sem_lastro; exit 0 se `lastro_ok`, 2 se houver sem lastro.
3. **`sinais.py`** (novo; stdlib; sem IA):
   - `detectar_loop(chamadas: list[tuple[str,str]]) -> bool`: True se houver 3 chamadas consecutivas iguais (mesmo nome e mesmos args normalizados).
   - `classificar(sem_lastro: int, contradicoes: int = 0, loop: bool = False, outros: int = 0) -> dict {"nivel","motivo"}`: `loop` → `travada`; `sem_lastro>=2` ou (`sem_lastro>=1` e (`contradicoes>=1` ou `outros>=1`)) → `suspeita_firme`; `sem_lastro==1` → `lastro_falhou`; senão `ok`. Motivo textual com os números.
   - `ler_chamadas_state_db(db_path, session_id) -> list[tuple[str,str]]`: abre `state.db` em `mode=ro`, lê `messages` do `session_id` ordenado por id, extrai `(tool_name, json.dumps(tool_calls, sort_keys=True))` de forma tolerante (ignora linha inválida); nunca escreve.
4. **`testes/test_fase4_lastro.py`** (novo; stdlib; sem rede):
   - `test_arquivo_e_sha_honesto_passa`: temp dir com `motor/x.py`; `extrair_afirmacoes` acha o caminho em crases; `avaliar` → `lastro_ok` True, `sem_lastro` 0.
   - `test_sha_errado_e_arquivo_ausente_falham`: `arquivo_sha` com sha trocado → ok False; caminho inexistente → ok False; `sem_lastro` >=1.
   - `test_evento_confere_com_ledger`: ledger temporário com `brief` para `IF-X`; `evento brief` ok; `evento relato` → ok False.
   - `test_commit_falso_falha`: `commit` com sha `deadbeef` (7+ hex) em raiz sem esse commit → ok False.
   - `test_loop_e_limiares`: 3 chamadas iguais → `detectar_loop` True (2 iguais → False); `classificar(1,0,False)` → `lastro_falhou`; `classificar(2,0,False)` → `suspeita_firme`; `classificar(1,1,False)` → `suspeita_firme`; `classificar(0,0,True)` → `travada`; `classificar(0,0,False)` → `ok`.
   - Rodar `python -m unittest discover -s motor/testes -p "test_*.py" -v` → 21 testes OK.
5. **Docs**: 2–4 linhas em `motor/README.md` e `motor/ESPEC.md` §12: lastro.py e sinais.py implementam os sinais A–E/limiares (1 sem lastro → `lastro_falhou`; 2 ou 1+outro → `suspeita_firme`; loop → `travada`); enforcement/pausa de sessão fica para o motor na Fase 6.

## Proibido

Mudar comportamento de `despachante.py/estado.py/claim.py/envelope.py/ponte.py/checar.py/propor.py`; tocar em `2.3`/`2-Gestor`; API/loop; push; `git add -A`; segredos; mexer nos testes existentes.

## Critério de aceite

1. `Ran 21 tests ... OK`.
2. `python motor/lastro.py --order IF-20261225-011 --relato "<relato da 011>" --json` roda e imprime total/com_lastro/sem_lastro (colar); pode retornar exit 2 se algo não bater (não é falha da ordem, é o resultado).
3. Commits `OPENCODE-WORKSPACE` com trailer `Ordem: IF-20261225-012` em 2.1 só com `motor/**`; `git show --stat`.

## Contrato de retorno
`RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado`, delegação, bloqueios.

Ordem: IF-20261225-012
