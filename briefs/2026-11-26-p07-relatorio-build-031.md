# P-07 · Pathway PDF TTS — relatório da build 0.3.1 (26/11/2026)

**Pergunta:** um aluno, no PC dele, sem Python e sem ajuda, consegue abrir o pacote e transformar
o PDF do curso em áudio?

**Resposta:** **sim, com ressalvas** — o pacote 0.3.1 abre com duplo clique a partir de uma pasta
extraída, converte PDF com camada de texto e gera MP3/M4B/SRT. Falta a prova em máquina virgem
(sem Python, sem VC++) e em máquina com Smart App Control ativo.

## 1. O que foi corrigido antes de enviar

Aprovação do Marlon: corrigir os achados da auditoria antes de mandar.

- `6af6521` — T22, 16 arquivos, +894/−77. Abertura com janela “Abrindo…”, fim da varredura de
  31 portas, aviso de disco, mensagem de PDF com senha em português, progresso da montagem,
  log de job em erro, PYTHONPATH de terceiros ignorado.
- `a4a1136` — T22b, cache limpo exibido em MB (`freed_human: "23,6 MB"` em vez de `0,0 GB`).
- Medido por mim: `pytest -q` = **76 passando** (`PYTEST_EXIT=0`); `ruff check src tests` =
  “All checks passed!”.

## 2. Build

```
powershell -File ./packaging/build_python_portable.ps1   → BUILD_EXIT=0
dist/Pathway PDF TTS/            (pasta portátil)
dist/Pathway-PDF-TTS-Windows.zip 131.109.370 bytes  26/11/2026 11:09
sha256 9d37bd36504f7522be0b1c91375eda620137b26d086801e7c4646a854e0dbad3
Get-AuthenticodeSignature 'Pathway PDF TTS.exe' → Status Valid (CN=Python Software Foundation)
```

## 3. Medições no ZIP extraído (pasta limpa, `%LOCALAPPDATA%\Temp\pdf-tts-smoke-031b`)

Extração: Windows `tar.exe -xf` do ZIP, 6.933 arquivos, 23 s.

| Medida | Comando | Resultado |
|---|---|---|
| janela “Abrindo…” | `measure-open3.ps1` (cronometra a janela) | 0,37 / 1,34 / 1,41 / 2,40 s |
| servidor pronto | `GET /api/health` até 200 | 7,61 / 11,26 / **20,86** s |
| conversão 4 páginas | `POST /api/analyze` → `POST /api/jobs` → polling | **done em 41 s** |
| saída | `ls output/AUTO-AULA-4P-298c` | 10 arquivos, 5,4 MB |
| áudio real | `ffprobe ... completo.mp3` | duration 171,4 s, 1.372.481 B |
| cache limpo | `POST /api/cache/clean` | `{"freed_bytes":24713830,"freed_human":"23,6 MB"}` |
| PDF com senha | `POST /api/analyze` | HTTP 400 “Este PDF está protegido por senha…” |
| 2ª instância | abrir o exe de novo | detecta a 1ª, mostra aviso, não abre 2º servidor |
| versão | `/api/health` | `{"ok":true,"app":"pathway-pdf-tts","version":"0.3.1"}` |

Leitura dos tempos de abertura: 20,9 s é o pior caso, na primeira execução logo após
descompactar (o Defender escaneia os 6.933 arquivos). Nas seguintes, 7,6–11,3 s. A janela
“Abrindo…” aparece em menos de 2,5 s em todas.

## 4. O que o aluno precisa (já no `LEIA-ME.txt` do pacote)

- Internet (vozes do Edge TTS rodam na nuvem).
- ~3 GB livres em disco.
- SmartScreen: “Mais informações” → “Executar assim”.

## 5. O que não testei (não inventei)

- **Máquina sem Python/VC++**: o pacote leva `python311.dll`, `vcruntime140.dll` e
  `vcruntime140_1.dll`, mas testei só neste PC, que já tem Python. Não há máquina virgem aqui.
- **Smart App Control ativo**: não testado. Regra do Marlon: não trocar a build principal por
  PyInstaller sem esse teste.
- **Sem internet em runtime**: só teste unitário; não desliguei a rede para ver a mensagem na UI.
- **Aviso de disco**: só teste unitário (não enchi o disco).
- **E053** (montagem interrompida não retoma): continua aberto, fora do escopo do T22.

## 6. Próximo passo sugerido

1. Enviar o ZIP a **um aluno piloto** e pedir três respostas: abriu? qual tempo? gerou áudio?
2. Registrar o que ele viu de SmartScreen/Defender para ajustar o LEIA-ME.
3. Se houver PC com Smart App Control ativo, testar ali antes de divulgar em massa.
