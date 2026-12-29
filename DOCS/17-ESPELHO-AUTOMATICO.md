# 17 — Espelho automático do pacote MegaMan (script determinístico, sem IA)

> Canônico da ordem `IF-20261228-010`. Espelha o pacote de continuidade do
> MegaMan no PC do NMarlon com **só script determinístico** (stdlib, zero token
> depois de pronto). IA só entra se o script falhar e alguém precisar
> diagnosticar — o script não chama IA, não faz chamada a LLM e não usa API paga.

## Desenho da fonte (repositório + releases + assets)

- Repositório **privado** `NMarlon/MegaMan-Estado` (conta GitHub do NMarlon).
- Cada pacote é uma **GitHub Release** com tag `pacote-AAAA-MM-DD`.
- A release traz exatamente **dois assets**:
  - `pacote-continuidade-megaman-AAAA-MM-DD.zip` — o pacote;
  - `sha256.txt` — uma linha `<64 hex>  <nome do zip>` em minúsculas.
- O script consulta `GET https://api.github.com/repos/<repositorio>/releases?per_page=20`
  com `Authorization: Bearer <token>`, filtra tags no padrão `^pacote-(\d{4}-\d{2}-\d{2})$`
  que tenham os dois assets e escolhe a mais recente por `created_at`/`published_at`
  em ordem ISO decrescente (não pela ordem da lista). Releases `draft` e tags fora
  do padrão são ignoradas.
- Release atualmente publicada: `pacote-2026-12-26` (zip 18.200.389 bytes, sha256
  `84da696b2a3996103158e658e0a30febe281105faa1eb845e571a4a8607ebc53`;
  154 arquivos / 19.431.352 bytes descompactados).

## Configuração (sem segredo)

Arquivo `C:\MarlonScripts\2-Gestor\scripts\espelho-automatico.json`:

```json
{
  "repositorio": "NMarlon/MegaMan-Estado",
  "token_file": "C:\\Users\\Marlon\\.config\\megaman-estado\\token.txt",
  "espelho_dir": "C:\\MarlonScripts\\2.1 - Industries Flow\\espelho-muse",
  "log_dir": "C:\\MarlonScripts\\2-Gestor\\logs\\espelho-automatico"
}
```

A config contém só caminhos e o nome do repositório — nenhum segredo. O CLI é:

```
python scripts\espelho_automatico.py --once [--config <json>] [--dry-run]
```

`--once` é o modo padrão (e o usado pela tarefa agendada). `--dry-run` consulta a
fonte e diz o que faria (status `dry_run`) sem baixar zip, sem extrair e sem gravar
log.

## Token (onde fica, nunca logar)

- Arquivo local fora do git: `C:\Users\Marlon\.config\megaman-estado\token.txt`
  (PAT fine-grained/classic de **somente leitura** do repo `NMarlon/MegaMan-Estado`).
- O script só lê o arquivo; nunca imprime, loga ou grava o token nem a URL
  autenticada (erros são reduzidos a códigos, sem mensagem que possa carregar URL).
- Arquivo ausente ou vazio → log `status: sem_token`, exit 0 (não é falha ruidosa).

## Fluxo de um ciclo

1. Lê config e token. Sem config/token → `sem_token`, exit 0, log escrito.
2. Lista releases via API. Sem release válida (ou sem os dois assets) →
   `sem_release`, exit 0, log escrito. Falha de rede/API → `falha`, exit 1.
3. Baixa `sha256.txt` para um diretório temporário e extrai o hash esperado.
4. **Idempotência:** se a pasta `espelho_dir\pacote-continuidade-megaman-<data>\`
   já existe **e** o zip local tem exatamente o sha256 do asset → `ja_espelhado`,
   exit 0, sem re-baixar.
5. Senão baixa o zip em `<nome>.zip.part` e renomeia ao completar (nunca deixa zip
   pela metade). Confere o sha256 do arquivo baixado contra o `sha256.txt`:
   divergência → remove o zip recém-baixado, **não extrai**, `falha_hash`, exit 1.
6. Extrai e verifica reutilizando **as mesmas funções** de
   `scripts\espelhar-pacote-continuidade.py` (função `verificar_pacote`: política de
   nomes NTFS, contagem de arquivos e bytes, sha256 por arquivo, `MANIFESTO.md`,
   leitura UTF-8 de `COMECE-AQUI.md`/`EXPERIENCIA-E-APRENDIZADOS.md`, `07-avatar`).
   O esperado de arquivos/bytes vem do próprio zip conferido.
7. Sucesso → `status: ok` com `arquivos`/`bytes` medidos; exit 0. Falha de
   verificação → `falha`, exit 1 (destino novo incompleto é removido; pacote
   anterior nunca é apagado nem sobrescrito — extração divergente usa sufixo `-2`).
8. Nada de apagar/sobrescrever pacote anterior.

### Status e exit codes

| status | significado | exit |
|---|---|---|
| `ok` | pacote baixado, sha256 conferido, extraído e verificado | 0 |
| `ja_espelhado` | pasta + zip local já conferem com o sha256 do asset | 0 |
| `sem_token` | config/token ausente, vazio ou inválido | 0 |
| `sem_release` | nenhuma release no padrão com os dois assets (ou config sem repo/dir) | 0 |
| `dry_run` | simulação (`--dry-run`), sem baixar/extrair/gravar log | 0 |
| `falha_hash` | sha256 baixado divergiu do `sha256.txt` (não extraiu) | 1 |
| `falha` | rede/API/download/verificação/erro inesperado | 1 |

## Log

Diretório `C:\MarlonScripts\2-Gestor\logs\espelho-automatico\` (gitignored):

- `espelho-automatico.jsonl` — append de uma linha JSON por ciclo;
- `ultimo.json` — último registro, escrito de forma atômica (`.tmp` + replace).

Campos exatos: `ts` (ISO UTC), `status`, `release`, `data`, `zip_sha256`,
`arquivos`, `bytes`, `motivo`. Sem URL assinada, sem token, sem conteúdo pessoal e
sem listar nomes de arquivos pessoais.

## Tarefa agendada

Instalador `scripts\instalar_espelho_automatico.ps1` (idempotente, sem admin,
recria com `-Force` se já existir; aceita `-WhatIf` para dry-run, `-AtLogOn`
opcional e `-Remover`):

```
powershell -ExecutionPolicy Bypass -File scripts\instalar_espelho_automatico.ps1
```

Registra `IndustriesFlow-EspelhoAutomatico`:

- ação: `pythonw.exe "<2-Gestor>\scripts\espelho_automatico.py" --once`;
- `WorkingDirectory`: `C:\MarlonScripts\2-Gestor`;
- gatilho diário com repetição a cada 6 horas, duração indefinida (sem janela:
  `pythonw.exe`, regra 26 / `DOCS\12-REGRAS-OCULTAS-2026-12-26.md`);
- `-MultipleInstances IgnoreNew`, teto de 30 min por execução.

## O que fazer em falha ("IA só se falhar")

- O script **não** chama IA; deixa o rastro em `ultimo.json` / `espelho-automatico.jsonl`.
- O vigia/gestor lê `logs\espelho-automatico\ultimo.json`; se `status` for `falha`
  ou `falha_hash` (exit 1), diagnosticar (token expirado? rede? asset faltando?
  hash divergente?) e corrigir na fonte.
- Escalar ao **MegaMan/NMarlon** quando a falha for de credencial/exceção ou quando
  o pacote publicado estiver inconsistente (hash divergente, manifesto quebrado,
  release sem assets). Só chamar IA/OpenCode para diagnóstico depois que o script
  determinístico falhar.

## Como o MegaMan publica o próximo pacote

1. Gerar o zip `pacote-continuidade-megaman-AAAA-MM-DD.zip` e o `sha256.txt` com a
   linha `<sha256 do zip>  pacote-continuidade-megaman-AAAA-MM-DD.zip`.
2. Criar uma **release nova** no repo `NMarlon/MegaMan-Estado` com tag
   `pacote-AAAA-MM-DD` e exatamente esses dois assets.
3. Nada mais: no próximo ciclo (até 6 h) o script escolhe a release mais recente,
   baixa, confere o hash, extrai em `espelho-muse\pacote-continuidade-megaman-AAAA-MM-DD\`
   e registra `ok`. Pacotes anteriores permanecem intactos.

## Limites honestos

- **Sem IA:** o script é 100% stdlib (`urllib`, `zipfile`, `hashlib`, `json`,
  `tempfile`), sem LLM, sem API paga, sem chamada ao OpenCode/Hermes.
- **Sem falsificação:** só espelha o que está na release; não inventa, não edita
  conteúdo do pacote e não marca `ok` sem sha256 + verificação completa.
- O token precisa ser de leitura do repo privado; sem token o ciclo é `sem_token`
  (exit 0) e nada é espelhado.
- A checagem de idempotência confia na pasta existente + sha256 do zip local (não
  re-verifica todos os arquivos a cada ciclo); a verificação completa ocorre em
  toda extração nova.
- O `--dry-run` não grava log e ainda baixa o `sha256.txt` para um tmp (necessário
  para calcular o hash esperado).
- Refatoração: `espelhar-pacote-continuidade.py` expõe `verificar_pacote()` e o CLI
  antigo continua com os mesmos parâmetros/ defaults (pacote 2026-12-23).

## Testes

```
python scripts\testes\test_espelho_automatico.py -v
```

17 testes stdlib/unittest, sem rede (fakes em diretório temporário): seleção de
release por data ISO, tag fora do padrão, asset faltando → `sem_release`, hash
divergente → `falha_hash` sem extrair, idempotência → `ja_espelhado`, escrita de
log/`ultimo.json`, sem token → `sem_token` exit 0, `dry_run`, falha de download,
extração/verificação completa com pacote mínimo e falha de manifesto.
