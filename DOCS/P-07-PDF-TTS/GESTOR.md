# P-07 · Pathway PDF TTS — caderno do gestor

**Estado:** 2026-11-26 · **pacote 0.3.1 buildado, aberto e convertendo** — pronto para enviar aos
alunos, com os avisos abaixo.

**Perfil:** `pdf-tts` · **Repo:** `C:\MarlonScripts\1-Mini-Projetos\PDF TTS` (repo compartilhado
com outros mini-projetos — commit só por caminho explícito).

## O que é

App Windows que converte PDF do Pathway em audiolivro (MP3/M4B por semana, capítulos, SRT).
O Marlon quer enviar aos alunos um pacote que abre com duplo clique, sem Python instalado.

## Pacote para enviar

- Arquivo: `dist/Pathway-PDF-TTS-Windows.zip` — **131.109.370 bytes**
- SHA256: `9d37bd36504f7522be0b1c91375eda620137b26d086801e7c4646a854e0dbad3`
- Build: `packaging/build_python_portable.ps1` (exit 0, 26/11 11:09). CPython portátil assinado
  pela PSF + `.venv` + FFmpeg. `Pathway PDF TTS.exe` com assinatura **Valid**.
- O ZIP antigo de 19/11 (`Pathway-PDF-TTS-Windows-PyInstaller.zip`, 121.125.510 B) fica como
  legado; não é o que vai para os alunos.

## O que mudou desde a auditoria (T21 → T22/T22b)

- `6af6521` (T22): abertura com splash e fim da varredura de 31 portas; aviso de disco;
  mensagem pt-BR de PDF com senha; progresso da montagem; log de job em erro; PYTHONPATH de
  terceiros ignorado.
- `a4a1136` (T22b): cache limpo exibido em MB (antes `0,0 GB` para 24 MB).

## Medições de 26/11 (ZIP extraído em pasta limpa)

| O que | Resultado |
|---|---|
| janela “Abrindo…” | 0,37 / 1,34 / 1,41 / 2,40 s (4 aberturas) |
| `/api/health` 200 | 7,61 / 11,26 / **20,86** s — a de 20,9 s foi a 1ª após descompactar (Defender) |
| PDF 4 páginas → áudio | **41 s**, 10 arquivos, `completo.mp3` 171,4 s |
| `POST /api/cache/clean` | `freed_human = "23,6 MB"`, `output/` intacto |
| PDF com senha | HTTP 400 com instrução em português |
| segunda instância | detecta a primeira, avisa e não abre segundo servidor |
| `pytest` / `ruff` | 76 verdes / limpo |

Relatório completo: `briefs/2026-11-26-p07-relatorio-build-031.md`.

## Avisos que o LEIA-ME já traz

- **Precisa de internet** (vozes são do Edge TTS, na nuvem).
- **~3 GB livres** em disco; a primeira abertura após descompactar pode levar ~20 s.
- Aviso do **SmartScreen**: “Mais informações” → “Executar assim”.

## Pendências conhecidas

- **E053** (montagem interrompida não retoma) — fora do escopo do T22; não bloqueia o envio.
- **Não testado em máquina com Smart App Control ativo** — só o `python.exe` embutido é
  assinado; a regra do Marlon é não trocar a build principal por PyInstaller sem esse teste.
- **Não testado em PC sem Python e sem VC++** — `vcruntime140.dll` e `python311.dll` vão no
  pacote, mas não houve máquina virgem para provar.
