# Brief — P-07 · T22 · pacote pronto para os alunos (B01–B04, B06, B07, B12)

**Data:** 2026-11-26 · **Executor:** OpenCode · **Dir:** `C:\MarlonScripts\1-Mini-Projetos\PDF TTS`
**Objetivo:** fechar os defeitos que impedem o envio do app aos alunos. Correção cirúrgica de UX e robustez — não é refatoração.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- Fonte limpa, `src/` em `a0fccef`; **60 testes passam**; `ruff` limpo; Python **3.11.9** no `.venv`.
- O app roda ponta a ponta: 4 páginas → job de 20 s → 19 arquivos; livro de 113 páginas → 36 min → 409 MB; cache 2,4 GB; pico 2,8 GB.
- **Não reproduza o livro grande.** Os aceites são unitários + o que está listado aqui.
- Números e detalhes: `DOCS/15-AUDITORIA-ENVIO-ALUNOS.md` (leia só ele; não saia relendo o repo).
- Build e ZIP são do gestor: **não rode build e não toque em `dist/`.**

## Itens (nesta ordem)

### 1. B02 — progresso congelado (Alta)
`src/pdf_tts/jobs.py:200` descarta a atualização quando `current % 5 != 0`. Na fase `montando` (notificada em `src/pdf_tts/assemble.py:826` e `:849`) o progresso fica até 18 min parado.

- Toda notificação da fase `montando` atualiza o estado do job e a mensagem ("montando capítulo 3 de 9").
- Na síntese o throttle pode ficar, mas atualize também quando a mensagem mudar.
- Extraia um helper puro (ex.: `_should_update(stage, current, last, total)`) e teste.

### 2. B01 — sem internet (Alta)
Hoje: 111 s até `RuntimeError: A síntese ou a montagem falhou; veja o log e use --resume.` (`src/pdf_tts/generic.py:232`).

- Detectar falha de conexão na síntese (`aiohttp.ClientConnectorError`, `socket.gaierror`, `TimeoutError`, `OSError` de rede) e falhar em **≤ 20 s** com: **"Sem conexão com a internet. O app precisa de internet para gerar as vozes. Verifique sua conexão e tente de novo."**
- Sem stack trace na interface; traceback só no log. Tirar "--resume" das mensagens da UI.
- Teste com sintetizador falso que levanta `OSError`.

### 3. B12 — PDF com senha (Baixa, mas o aluno bate)
`src/pdf_tts/discover.py:442` já tem a mensagem certa, mas `src/pdf_tts/api.py:211` devolve `Não foi possível ler o PDF: {exc}` com o texto em inglês do pypdf.

- Mapear `FileNotDecryptedError` / "protegido por senha" para HTTP 400 com: **"Este PDF está protegido por senha. Remova a senha (ou salve uma cópia sem proteção) e envie de novo."**
- Teste com PDF cifrado gerado no próprio teste (`PdfWriter.encrypt`).

### 4. B06 — o log prometido não existe (Baixa)
- Job que falha grava `logs/job-<id>.log` com traceback; a mensagem da UI diz **"Detalhes técnicos em logs/job-<id>.log."**
- Teste: job forçado a falhar cria o arquivo.

### 5. B07 — PYTHONPATH de terceiros (Baixa, mas quebra a abertura)
`src/pdf_tts/launcher.py` roda o servidor no mesmo processo; um `PYTHONPATH` com outro `pdf_tts`/`src` ganha do pacote.

- No início de `run_gui()`, remover `PYTHONPATH`, `PYTHONHOME` e `PYTHONSTARTUP` do ambiente e descartar do `sys.path` entradas que contenham um `pdf_tts` que não seja o do pacote (`ROOT/src`).
- Teste: com `PYTHONPATH` apontando para pasta com um `pdf_tts` falso, o app usa o do pacote.

### 6. B04 — abertura sem janela (Média)
`run_gui()` só cria o Tk depois de `_find_existing_instance()` (30 portas × 0,8 s) + health.

- Mostrar janela "Abrindo o Pathway PDF TTS…" **antes** da varredura; fechar quando a interface real aparecer; em erro, mostrar a mensagem na janela.
- Encurtar a varredura: checar primeiro a última porta usada (arquivo pequeno em `logs/` ou `cache/`), timeout de porta ~0,15 s; manter o range 8765–8795 por compatibilidade.
- Meta medida na fonte: janela ≤ 5 s; `/api/health` 200 ≤ 15 s a frio.

### 7. B03 — disco e cache (Alta)
- Pré-checagem no `POST /api/jobs` (e no upload): necessidade ≈ **0,5 GB + 20 MB × páginas** (mínimo 1 GB). Se livre < necessidade → HTTP 507 com **"Espaço em disco insuficiente. Este livro precisa de cerca de {need} livres e há {free}. Libere espaço e tente de novo."**
- Ao concluir o job com sucesso: apagar `cache/<chave>/wav` (intermediário). Nunca durante o job, nunca em falha.
- `POST /api/cache/clean`: apaga pastas de cache de jobs que não estão rodando e devolve os bytes liberados; a UI ganha botão "Limpar cache" com confirmação e aviso "Liberados X GB". **Não tocar em `output/`.**
- Testes: função pura de estimativa + endpoint com cache falso; job ativo não é apagado.

### 8. E054 — tqdm (Baixa)
`src/pdf_tts/build.py:130`: tqdm sem `file=` pode dar `OSError 22` quando o stream não tem `fileno`. Envolver o flush em try/except e passar `file=sys.stderr`.

### 9. LEIA-ME e versão
- `packaging/LEIA-ME.txt`: acrescentar (a) SmartScreen — "Mais informações → Executar assim mesmo"; (b) precisa de ~3 GB livres; (c) **não feche a janela durante "montando"**; (d) precisa de internet. Linguagem de leigo.
- `APP_VERSION` → `"0.3.1"` em `src/pdf_tts/api.py:30` e `src/pdf_tts/launcher.py:20`; `/api/health` devolve `"version"`.

## Proibido

- Mudar arquitetura, rotas existentes, formato de saída (`Sxx.mp3/.m4b/.srt`, `-completo.*`, `cover.jpg`, `coverage.json`, `manifest.json`, `README.md`), voz ou ritmo do Edge TTS.
- Adicionar dependência nova sem pedir.
- Tocar em `DOCS/`, `dist/`, `input/`, `output/`, `.venv/`.
- Rodar build ou gerar ZIP — o gestor faz.
- Commitar arquivo que você não alterou.

## Aceite

- `.venv\Scripts\python.exe -m pytest -q` → todos passam (60 + novos), exit 0.
- `.venv\Scripts\python.exe -m ruff check src tests` → limpo.
- Mensagens ao aluno em português, sem stack trace, sem "--resume".
- Cada item com teste automatizado, exceto os visuais (janela/botão), que você valida rodando o app local e registra a evidência.

## Commit

No repo `C:\MarlonScripts\1-Mini-Projetos` (raiz), **por caminho explícito**:

```
git add "PDF TTS/src/..." "PDF TTS/tests/..." "PDF TTS/packaging/LEIA-ME.txt"
git -c user.name="OPENCODE-PDF-TTS" -c user.email="opencode@pdf-tts.local" commit -m "fix(pathway-tts): T22 — progresso na montagem, sem-internet, disco/cache, abertura, PYTHONPATH, log do job (0.3.1)"
```

Sem push. Sem `git add -A`.

## Retorno (obrigatório, neste formato)

RESULTADO / status (concluido | parcial | bloqueado) / arquivos_alterados / comandos_executados / evidencia (números: testes, medições) / nao_testado / riscos / proximo_passo / commit (hash).

Se algum item exigir mexer em arquitetura ou em algo proibido, **pare e reporte** em vez de improvisar.
