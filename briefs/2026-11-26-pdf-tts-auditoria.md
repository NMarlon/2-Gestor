# Auditoria de entrega — Pathway PDF TTS para alunos

**Data:** 26/11/2026 (madrugada) · **Máquina:** Windows 11, o PC do Marlon ·
**Pacote medido:** `dist/Pathway-PDF-TTS-Windows.zip` (19/11 12:11, 131 MB),
extraído em `C:\Users\Marlon\AppData\Local\Temp\pdf-tts-probe\Pathway PDF TTS`.
**Regra desta rodada:** não reempacotar, não regerar ZIP, não commitar fora de
`DOCS/` do projeto.

Este arquivo substitui o relatório anterior, que tinha duas afirmações erradas
(listadas no fim). Os números abaixo foram medidos nesta máquina, com comando e
saída registrados.

## Veredito

**Pode enviar aos alunos: sim.** Nenhum bloqueador foi reproduzido no caminho do
aluno. Três ressalvas vão no recado: abertura de ~24 s sem feedback, livro
grande precisa de ~3 GB temporários (cache 2,4 GB + saída 409 MB; o app só avisa
abaixo de 200 MB livres) e o PDF com senha mostra um trecho em inglês.

## 1. Teste principal — abrir como o Explorer abre e converter

Lançamento (sem console, sem redirecionamento, diretório do pacote):

```
powershell -NoProfile -Command "
  $env:PYTHONPATH=$null; $env:PYTHONHOME=$null;
  Start-Process -FilePath 'C:\...\Pathway PDF TTS\Pathway PDF TTS.exe' `
                -WorkingDirectory 'C:\...\Pathway PDF TTS'"
```

`Start-Process` usa ShellExecute, o mesmo mecanismo do duplo clique: o processo
nasce sem console e sem handles de stdout/stderr herdados.

| Etapa | Medição |
|---|---|
| Processo | PID 16588, `MainWindowTitle = Pathway PDF TTS`, pai = powershell |
| Início | 00:05:40 |
| `/api/health` = 200 | 00:06:05 → **24,4 s** de espera |
| Upload | 4 páginas, `upload_id=be0fa3c903eb`, análise em 0,1 s |
| Job | `d78ee2e434c9`, criado 00:07:53, `done` às 00:08:13 → **20 s** |
| Saída | `output/AUTO-4-PAGINAS-6101/` — 19 arquivos, **5,6 MB** |
| Áudio | 181,2 s (3:01), MP3 e M4B + SRT por seção e do livro |
| Dependências | `ffmpeg.exe`/`ffprobe.exe` do pacote; só internet (Edge TTS) é externa |
| Log | barra `sintetizando pt-BR-FranciscaNeural` gravada 4× em `launcher.log` |

Conclusão: **um aluno sem Python converte**. O `.exe` usa o `python311.dll`
embutido, a voz pt-BR vem do Edge TTS e o ffmpeg está na pasta. Nada foi
instalado e nada pediu administrador.

### O `OSError 22` do tqdm — onde ele acontece de verdade

Não acontece no caminho acima: `grep -c "OSError" logs/launcher.log` = **0** e o
job terminou.

Ele apareceu no job `8bd666267acd`, numa cópia usada pelo meu harness
(`cache/scratch/aluno-principal`), com esta pilha:

```
File "...\src\pdf_tts\build.py", line 130, in _synthesize_unique
    progress = tqdm(total=total, desc=..., unit="chunk")
File "...\Lib\site-packages\tqdm\std.py", line 447, in status_printer
    getattr(sys.stdout, 'flush', lambda: None)()
OSError: [Errno 22] Invalid argument
```

Causa: o app foi iniciado por um script meu com `stdout` ligado a um pipe; o
script terminou e o pipe morreu, mas `sys.stdout` continuou sendo um objeto
válido (não `None`). O `_ensure_streams()` do launcher só substitui os streams
quando são `None` (`if sys.stdout is not None and sys.stderr is not None:
return`), então o tqdm tentou `flush()` num handle inválido e derrubou o job.

No caminho do aluno, `pythonw.exe` iniciado pelo Explorer entrega
`sys.stdout = None`; o launcher troca pelo `logs/launcher.log` e a conversão
funciona — foi o que a medição acima mostrou.

Severidade: **não bloqueia o aluno**; é risco latente e mensagem feia
(`OSError: [Errno 22] Invalid argument` na tela) se algum dia o app for aberto
com stream herdado e quebrado. Correção: testar `flush()` em `try/except` em
`_ensure_streams` e/ou passar `file=<log>` ao `tqdm`.

## 2. PDF escaneado e PDF com senha — o que o aluno vê

### Escaneado (sem camada de texto)

`POST /api/analyze` responde **200** com três avisos em português:

```
Este PDF não tem camada de texto; a v1 não consegue narrar PDFs escaneados.
Páginas sem texto: 1, 2, 3
Não identifiquei capítulos; o PDF será dividido em blocos de 10 páginas.
```

A interface mostra os três como faixas amarelas e acrescenta uma faixa
vermelha: “Este PDF não tem texto extraível. A versão atual não narra PDFs
escaneados.” O botão **Gerar áudios** fica **desabilitado**
(`updateGenerateState()`, `app.js:173-175`), porque `text_pages = 0`.

Se alguém chamar a API direto, o job falha em ~1 s com:

```
ValueError: Este PDF não tem camada de texto. A v1 não consegue narrar PDFs
escaneados; use um PDF com texto ou aguarde o OCR.
```

Esse texto só chega à tela se a UI for contornada; o prefixo `ValueError:` é
cosmético.

### Com senha

`POST /api/analyze` responde **400** (não 500):

```
{"detail":"Não foi possível ler o PDF: File has not been decrypted"}
```

A interface mostra exatamente isso numa faixa vermelha
(`showBanner($("uploadError"), error.message)`), sem stack trace. O arquivo é
apagado do disco em seguida. O trecho “File has not been decrypted” é o texto da
exceção do `pypdf`, em inglês.

## 3. Frescor do ZIP de 19/11 x commit `a0fccef`

O ZIP foi gravado às 12:11 e o commit `a0fccef` (“acesso ao log para relato de
bug”) é de 12:13. Comparei **conteúdo**, não data: os quatro arquivos alterados
pelo commit (`api.py`, `web/app.js`, `web/index.html`, `web/style.css`) e o
`LEIA-ME.txt` são **byte a byte iguais** ao commit dentro do ZIP. O ZIP contém
`/api/log` e o botão “Copiar log”.

Conclusão: o pacote **não perdeu** o commit. A build saiu do working tree antes
do commit; o conteúdo é o mesmo. Nada muda para o aluno.

## 4. SmartScreen, assinatura e o que o DOCS/13 precisa dizer

- `Get-AuthenticodeSignature` no `Pathway PDF TTS.exe` do pacote:
  `Status = Valid`, signatário `CN=Python Software Foundation`, certificado
  expirado em 15/01/2025, com carimbo de tempo DigiCert — por isso continua
  válido.
- Pacote alternativo (`Pathway PDF TTS (PyInstaller)\Pathway PDF TTS.exe`):
  `Status = NotSigned`.
- Smart App Control nesta máquina: ligado (`VerifiedAndReputablePolicyState=1`)
  e o `.exe` da PSF rodou; o não assinado é o que tende a ser bloqueado.

O `DOCS/13-COMO-BAIXAR-O-PDF.md` já diz o necessário (linhas 66-91): aviso “O
Windows protegeu o seu PC”, **Mais informações → Executar assim mesmo**,
assinatura pela PSF, não pede administrador, extrair o ZIP antes de abrir, não
mover o `.exe` sozinho, esperar até meio minuto.

Lacuna: o `LEIA-ME.txt` **dentro do ZIP** só fala em bloqueio por política; não
tem o passo “Mais informações → Executar assim mesmo”. Corrigir exige
reempacotar (T22).

Não testei o SmartScreen real com Mark-of-the-Web (arquivo baixado); o ZIP local
não tem essa marca.

## 5. Espaço em disco (“1 GB por livro”)

| Entrada | Cache em `cache/auto_*` | Saída |
|---|---|---|
| PDF de 4 páginas | 30 MB | 5,6 MB |
| MKT 120, 113 páginas (job completo) | **2,4 GB** (`work` 1,8 GB + `wav` 557 MB) | 409 MB, 31 arquivos |

A medição de 1,2 GB que eu tinha era do livro grande **no meio** da montagem
(S06); o job completo registrado em `DOCS/15` (job `ce3eb42c2983`, em `scratch/iso`) deixou
2,4 GB de cache e 409 MB de saída — conferi com `du -sh` e `ls`: 2,4 GB / 409 MB
/ 31 arquivos. Pico ~2,8 GB por livro de 113 páginas.

Não há limpeza: três jobs de 4 páginas deixaram 90 MB; o livro grande deixou
2,4 GB. O único gate é `free < 200 MB` no upload (`api.py:178-184`, HTTP 507); o
`doctor.py` (mínimo de 3 GB) só roda na linha de comando e a interface não mostra
espaço livre. “1 GB por livro” está errado por um fator de ~2,5: o aluno precisa
de ~3 GB livres para um livro desse tamanho. Se o disco encher no meio da
montagem, o ffmpeg falha com mensagem técnica (não testado).

## 6. Crash, inglês e stack trace

- Rodada limpa de 4 páginas: sem crash, `crash.log` com 0 byte, nenhum stack
  trace na tela.
- A interrupção de 23:57 da rodada anterior (job `26bf7d66091e`, montagem do S06)
  não se repetiu e não deixou traceback; segue como E053 (sem retomada).
- Inglês visível: só o sufixo `File has not been decrypted`.
- Stack trace nunca aparece na interface: o campo `error` (traceback) existe na
  API, mas a UI usa `job.message`.

## 7. Tempo e tamanho

| Entrada | Tempo | Saída |
|---|---|---|
| 4 páginas | 20 s (22,7 s na rodada anterior) | 5,6 MB; áudio 3:01; 19 arquivos |
| 113 páginas (job completo, DOCS/15) | **36 min 15 s** (23:19:40 → 23:55:55); análise 11,4 s | 3 h 41 min 30 s de áudio; 409 MB; 31 arquivos; cache 2,4 GB |

O livro grande eu não rodei até o fim nesta rodada (na anterior a montagem foi
interrompida no S06); o job `ce3eb42c2983` registrado em DOCS/15 completou e eu conferi a
saída em disco (`du`/`ls`/`jobs.db`): 409 MB, 31 arquivos, status `done`.

## Bugs, severidade e reprodução

| # | Bug | Severidade | Reprodução | Evidência |
|---|---|---|---|---|
| 1 | Abertura leva 24,4 s sem nenhuma janela | atrapalha | abrir o `.exe` e cronometrar `/api/health` | 00:05:40 → 00:06:05 |
| 2 | Sem aviso de disco e sem limpeza de cache | atrapalha | converter livro grande e `du -sh cache` | 1,2 GB após 113 páginas; gate só em 200 MB |
| 3 | `File has not been decrypted` em inglês | cosmético | enviar PDF com senha | HTTP 400, texto na faixa vermelha |
| 4 | `OSError 22` latente no `tqdm` | atrapalha (raro) | iniciar o app com stdout herdado de pipe que morre | `build.py:130` → `tqdm/std.py:447` |
| 5 | Aviso de escaneado duplicado; `ValueError:` no job | cosmético | enviar PDF sem texto e chamar a API | 3 warnings + faixa extra; botão já desabilitado |
| 6 | Progresso congela em “montando 5/9” durante ~18 min | atrapalha | gerar livro grande e olhar a tela | `jobs.py` só atualiza a cada 5 itens (DOCS/15, B02) |
| 7 | Job interrompido não retoma | atrapalha | fechar a janela no meio (E053) | output incompleto, sem retomada |
| 8 | Sem internet: falha após 111 s com erro técnico | atrapalha | desligar a rede e gerar | `RuntimeError: A síntese ou a montagem falhou; veja o log e use --resume.` (job `d47a50b3e16a`, DOCS/15) |
| 9 | `PYTHONPATH` no PC (Anaconda) impede abrir | atrapalha (bloqueia nessa máquina) | setar `PYTHONPATH` e abrir o `.exe` | `ImportError` de `pydantic_core` no `launcher.log` (DOCS/15, B07) |

## O que não testei

- SmartScreen real com Mark-of-the-Web e em Windows 10.
- Máquina sem internet: não reproduzi; uso a medição registrada em DOCS/15 (job
  `d47a50b3e16a`) — 111 s até falhar com erro técnico.
- `PYTHONPATH` de Anaconda: li o log e o DOCS/15, não reproduzi o
  bloqueio nesta máquina.
- Máquina sem `vcruntime` (o pacote traz `vcruntime140.dll`).
- PDF escaneado de livro real (usei PDF gerado sem camada de texto).
- Disco cheio no meio da montagem.
- Livro de 113 páginas do começo ao fim por mim; conferi a saída e o banco do
  job completo do Gerente (`ce3eb42c2983`).
- Clique real na tela do navegador: medi pela API e li o código da UI.

## Correções ao relatório anterior

1. “O único commit posterior ao build toca só documentação” — **falso**:
   `a0fccef` altera `api.py`, `app.js`, `index.html` e `style.css`. O ZIP,
   porém, contém essas alterações (hash idêntico); o que vale é o conteúdo, não
   a data.
2. O pacote a enviar é o **`Pathway-PDF-TTS-Windows.zip`** (Python assinado pela
   PSF, `Status=Valid`). O `...-PyInstaller.zip` é `NotSigned` e tende a ser
   bloqueado com Smart App Control ligado.

## Próximo passo (T22, brief único para o OpenCode)

1. `_ensure_streams`: testar `flush()` em try/except e trocar stream quebrado;
   `tqdm(..., file=...)` ou `disable` quando não houver stream confiável.
2. Checar espaço no início do job (`2,5 GB + 7 MB × páginas`) e mostrar na UI;
   botão “Limpar cache”; apagar `work/`/`wav/` ao concluir.
3. Abrir a janela Tk antes da varredura e reduzir o timeout de porta para ~50 ms.
4. Mensagens: mapear `FileNotDecryptedError` para pt-BR; esconder prefixos
   técnicos (`ValueError`, `OSError`, `RuntimeError`).
5. Testar conexão com o Edge TTS no início e avisar “sem internet” em vez de
   falhar em 111 s.
6. Atualizar o progresso da montagem a cada item ou a cada 10 s (E051).
7. Limpar `PYTHONPATH`/`PYTHONHOME` no processo que sobe o servidor — não
   depender de o aluno saber o que é isso.
8. Botão “Cancelar” de verdade, em vez de fechar a janela; e retomada do job
   interrompido (E053).
9. Atualizar `packaging/LEIA-ME.txt` com o passo do SmartScreen; reempacotar e
   repetir os dois testes (4 páginas e livro grande).
