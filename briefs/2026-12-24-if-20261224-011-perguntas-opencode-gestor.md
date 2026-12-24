# Brief · IF-20261224-011 · investigar-perguntas-opencode-gestor (somente leitura)

**order_id:** `IF-20261224-011`
**Projeto:** IF · **Origem:** DEV via MegaMan (NMarlon 2026-12-24 11:36, fila aprovada posição 20.921; ordem da rede de segurança MegaMan 2026-12-24 11:59)
**Repos do despacho:** `C:\MarlonScripts\2-Gestor` (brief/relato/adendo; `origin` `master`) e `C:\MarlonScripts\2.3 - Fiscal` (log/relatórios após o fechamento; sem remoto). O Executor não commita nesta ordem; o Gestor commita só documentação.
**Executor:** OpenCode — escreve apenas evidência fora de repo (scratch); nenhum commit. Se houver commit da ordem, leva em linha própria o trailer `Ordem: IF-20261224-011`.

## Contexto já verificado (não re-investigue)

- **Objetivo (posição 20.921):** investigação **somente leitura**: o OpenCode fez perguntas objetivas ao gestor nas ordens do painel/recentes? O gestor respondeu, ignorou ou chutou? Evidência por ordem/pergunta/resposta (order_id, pergunta literal resumida, resposta do gestor ou ausência dela). **Sem corrigir nada nesta ordem**; achado vira relato para o MegaMan decidir.
- **"Painel/recentes":** a seção "Concluídas recentes" do painel Industries Flow mostra até 10 ordens concluídas mais recentes por `fechamento.ts` (sync `C:\MarlonScripts\Site TechFinder Servicos\scripts\sincronizar_fila_estado.py`, `IF_CONCLUIDAS_MAXIMO = 10`). No fechamento desta ordem (2026-12-24 15:07Z) as 10 eram: `IF-20261224-008`, `IF-20261224-007`, `IF-20261224-010`, `IF-20261224-006`, `IF-20261224-005`, `IF-20261224-004`, `IF-20261224-003`, `IF-20261224-002`, `IF-20261224-001`, `IF-20261223-010`.
- **Fontes (medidas pelo Gestor em 2026-12-24 12:04 BRT):**
  - Log do Fiscal: `C:\MarlonScripts\2.3 - Fiscal\log\industries-flow.jsonl` (eventos `ordem`, `despacho`, `brief`, `relato`, `fechamento`, `veredito`, `modelos`; encadeados por hash).
  - OpenCode DB: `C:\Users\Marlon\.local\share\opencode\opencode.db` (SQLite; abrir **somente leitura** com URI `file:...?mode=ro`): `session_v2` (`id` ses_…, `title`, `directory`, `time_created` em ms), `session_message`, `session_part` (`message_id`, `session_id`, `ordinal`, `type` em {`text`,`reasoning`,`tool`}, `data` JSON; texto final em `data.text` das partes `type=text`).
  - Logs de execução: `C:\MarlonScripts\2-Gestor\logs\oc-*.log` (gitignored; incluem `[oc-brief]` e o texto final do OpenCode).
  - Briefs e relatos: `C:\MarlonScripts\2-Gestor\briefs\*.md` (por ordem); docs/cadernos do projeto (`MacroHard-Todo\docs\GESTOR.md`, `DOCS\04-TAREFAS.md`, `DOCS\03-ERROS-E-APRENDIZADOS.md`, `DOCS\06-PERGUNTAS.md`).
  - Sessões Hermes dos gestores (somente leitura): `C:\Users\Marlon\AppData\Local\hermes\profiles\<perfil>\state.db` (`messages`; perfis como `default`, `macrohard-p16`, `curriculos-p18`, `techfinder-p04`, `jessica-p03`, …).
- **Ferramentas do OpenCode observadas nas sessões recentes:** `shell`, `read`, `edit`, `write`, `grep`, `glob`, `execute`, `webfetch`, `skill`, `subagent` — não há ferramenta `question`/`ask`; pergunta ao gestor, se existir, está no texto do OpenCode (final ou intermediário), não em chamada de ferramenta.
- **Nada desta ordem foi executado antes:** a 008 (P-16) foi fechada sem despacho e a fila IF estava pausada por TETO; a retomada e este despacho são de 2026-12-24 15:07Z.

## Escopo único

1. Fixar a população: as 10 ordens "Concluídas recentes" listadas acima (se o log mudar, valem as 10 mais recentes por `fechamento.ts`).
2. Para cada ordem, localizar a(s) sessão(ões) do OpenCode que a executaram (cruzando `opencode.db` por `session_v2.time_created`/`directory`/`title`, os logs `oc-*.log` e o `relato`/`brief` da ordem; registrar os ids `ses_…`).
3. Varrer o texto do OpenCode dirigido ao gestor (partes `type=text` das mensagens — final e intermediárias; se necessário checar `reasoning` só para confirmar que não há pergunta ao gestor; **não** contar texto de arquivo lido, código, saída de ferramenta, nem pergunta retórica interna). Pergunta objetiva = pergunta/pedido de decisão/confirmação que exige resposta do gestor (ex.: "Q: …?", "confirma X ou Y?", "posso fazer A ou B?").
4. Para cada pergunta: registrar `order_id`, trecho literal resumido (verbatim curto), `session_id` + `ordinal`/mensagem, e o que o gestor fez:
   - **respondeu** → resposta literal resumida + onde está (relato, brief, caderno, sessão Hermes com timestamp);
   - **ignorou** → sem resposta/menção em lugar nenhum (dizer onde procurou);
   - **chutou** → decidiu/assumiu sem responder (trecho literal da decisão/assunção no relato/brief/commit e ausência de resposta).
   Se uma ordem não tiver nenhuma pergunta, registrar "sem_pergunta" com a contagem varrida.
5. Gravar a evidência fora de repo, em `C:\Users\Marlon\AppData\Local\hermes\cache\scratch\if-perguntas-opencode-20261224\`:
   - `evidencia.json` — por ordem: `order_id`, `projeto`, `fechamento_ts`, `sessoes` [{`session_id`,`titulo`,`ts`}], `perguntas` [{`trecho`,`session_id`,`ordinal`,`classificacao` (`respondeu|ignorou|chutou`),`resposta_trecho`,`fonte_resposta`}], `sem_pergunta` (bool) e `textos_varridos` (n);
   - `varredura.json` — método, contagens (ordens, sessões, partes `text`/`reasoning` lidas, perguntas encontradas) e horário UTC;
   - `relatorio.md` — tabela curta por ordem + conclusão (respondeu/ignorou/chutou/total).
6. Responder no fim com o resumo por ordem e os caminhos dos arquivos.

## Proibido

- Corrigir, editar ou criar qualquer arquivo dentro de repo (`2-Gestor`, `2.3 - Fiscal`, `MacroHard-Todo`, etc.), commitar ou fazer push; abrir `opencode.db`/`state.db` em escrita (usar `mode=ro`); alterar o JSONL do Fiscal; imprimir segredo/token; re-executar qualquer ordem; mexer em cron/tarefas agendadas; `git add -A`, `commit -a`, `--amend`, `rebase`, `push --force`.

## Critério de aceite (verificável)

1. `evidencia.json`, `varredura.json` e `relatorio.md` existem na pasta de scratch e parseiam (JSON válido UTF-8).
2. As 10 ordens estão cobertas, cada uma com as sessões OpenCode identificadas (ou registro explícito de que não há sessão localizável) e o veredito de pergunta com evidência.
3. Toda pergunta listada tem trecho literal localizável (session_id + ordinal) e classificação do gestor com fonte; zero pergunta inventada; ordens sem pergunta registram a contagem varrida.
4. `git status --short` dos repos do despacho permanece sem alterações novas (só o que já existia antes: `2-Gestor` com `?? cache/...`; `2.3 - Fiscal` com `estado/modelos-*` e `log/industries-flow.jsonl` já modificados pelo próprio fluxo antes da execução).

## Contrato de retorno

Responder no fim com: `RESULTADO`, `status`, `arquivos_alterados`, `comandos_executados`, `evidencia`, `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado` e a delegação.

Ordem: IF-20261224-011
