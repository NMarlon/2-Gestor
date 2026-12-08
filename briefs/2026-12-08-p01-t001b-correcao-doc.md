# Brief T-P01-001b — corrigir a doc do STT local (medição x hipótese)

## RESULTADO ESPERADO

Corrigir três afirmações do commit `af46fc7` que não foram medidas como escritas:
(1) a doc diz que a voz normal "grava mas não transcreve" — isso foi **inferido da config**,
não observado no celular; (2) a doc diz que o `python.exe` do payload "não executa" — é falso;
(3) o teste de ponta a ponta no celular não foi feito. Só doc; nenhuma config muda.

## CONTEXTO JÁ VERIFICADO (não re-investigue)

- `Hermes-Mobile/DOCS/06-TROUBLESHOOTING.md` §13, `DOCS/09-ERROS-E-APRENDIZADOS.md` E030 e
  `DOCS/10-TAREFAS.md` T-04 foram adicionados no commit `af46fc7`.
- O motor local **foi medido no PC**: `WhisperModel("base", cpu, int8)` + `language="pt"`
  transcreveu o WAV SAPI como `Teste de voz do Hermes.` em 2,65 s.
- O `python.exe` de `...\agent-payload\tools\python-3.14.9+20261021-win32-x64\python.exe`
  **executa** (`-c "print(...)"` → OK). Quem falha é o `...\agent-payload\venv\Scripts\python.exe`,
  porque o `pyvenv.cfg` aponta para `C:\runner\_work\...`.
- O celular não foi testado; não há gravação/transcrição real do app registrada.
- Config atual: `stt.provider=local` nos dois perfis (não mexer).

## ESCOPO (fazer só isto, nos três docs)

1. `DOCS/06-TROUBLESHOOTING.md` §13:
   - Trocar o título `### Sintoma: a voz normal grava, mas não transcreve` por
     `### Risco: a voz normal (chained) não tinha provedor de transcrição`.
   - Trocar o parágrafo `O áudio chega ao servidor, mas a transcrição falha porque o ...`
     por: `Medido na config (não testado de ponta a ponta no celular): o stt.provider estava
     em deepinfra sem DEEPINFRA_API_KEY no .env, na config ou no pool. Se o modo chained fosse
     usado, a transcrição falharia.`
   - Substituir a observação final sobre o `python.exe` por:
     `> Observação (medida em 2026-12-08): o tools\python-3.14.9+...\python.exe do payload
     executa normalmente fora do MSIX. Quem não executa é o venv\Scripts\python.exe do payload,
     porque o pyvenv.cfg aponta para o caminho de build (C:\runner\...). Para testar o motor
     local, use o Python de tools\ com PYTHONPATH apontando para pm-runtime\Lib\site-packages,
     venv\Lib\site-packages e hermes-agent; alternativa: um venv de
     %LOCALAPPDATA%\hermes\installs\*\environments\*\venv.`
2. `DOCS/09-ERROS-E-APRENDIZADOS.md` E030:
   - No contexto, trocar `e a voz normal gravava mas não transcrevia` por
     `e o fallback chained estava sem provedor de STT válido (deepinfra sem chave; inferido da
     config, não testado de ponta a ponta no celular)`.
   - No sintoma, trocar `A transcrição da voz "chained" ... falhava` por
     `A transcrição chained não tinha provedor válido (config)`.
   - Manter o teste do motor local como medido, deixando claro `no PC`.
3. `DOCS/10-TAREFAS.md` T-04:
   - Acrescentar `- [ ] Testar a voz no celular (a primeira transcrição baixa o modelo; o teste
     do motor local foi feito no PC).` na lista.
   - No status, deixar claro: `✅ 2026-12-08 (config + motor local no PC; falta o teste no celular)`.

## PROIBIDO

- Alterar config, reiniciar serve/gateway, tocar em `voice.*`, chaves ou webapp.
- Reescrever os docs inteiros; usar `patch` por trecho.
- `git add -A`; tocar em `Pathway/` ou `Reconhecedor de Rostos de  Imagens/`.

## ACEITE

- As três correções aplicadas, sem nova afirmação não medida.
- Commit no repo pai, só os três docs, autor `OPENCODE-P01 <p01@2gestor.local>`, mensagem
  `P-01: corrige doc do STT local (medido x inferido)`.
- `git status --short` sem arquivo seu fora do commit.

## RETORNO

`RESULTADO / arquivos_alterados / diff_resumido / nao_testado / commit`
