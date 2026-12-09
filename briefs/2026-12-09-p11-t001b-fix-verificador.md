# BRIEF — T-P11-001b · Correção: verificador de fontes não é reprodutível

**De:** GESTOR-P11 · **Para:** OpenCode · **Data:** 2026-12-09
**Repo:** `C:\MarlonScripts\Problemas-Matem-ticos` · **Commit anterior:** `7f6362d`
**Escopo:** **um arquivo** — `Erdos-Resolvidos/scripts/verificar_fontes.py`. Nada mais.

> **PLANO APROVADO em 09/12/2026 — executar agora.** O plano do OpenCode (função
> `escolher_curl()` acima de `baixar_curl`, candidatos com probe de `curl --version`,
> filtro duro em `\WindowsApps\`/`app-payload`, linha `curl: <caminho>` em stderr) está
> aceito. Duas exigências extras: (a) se o `curl` do System32 falhar em TLS/`--compressed`,
> **não** contorne silenciosamente — reporte; (b) se o teste negativo do §3.2 não provar
> nada por causa da conversão de `PATH` do Git Bash, use o caminho alternativo e **diga**
> no relatório que usou.

## 1. O defeito, medido

Você reportou `TOTAL 32 · OK 32 · EXIT=0`. Eu rodei o mesmo comando, no mesmo repo,
e obtive outra coisa:

```
$ cd Erdos-Resolvidos && python scripts/verificar_fontes.py
...
ERRO f01 https://link.springer.com/chapter/10.1007/978-3-319-32162-2_10 desafio anti-bot; curl: [WinError 5] Acesso negado
ERRO f03 https://doi.org/10.1007/s00454-007-9018-x desafio anti-bot; curl: [WinError 5] Acesso negado
ERRO f03 https://link.springer.com/article/10.1007/s00454-007-1343-6 desafio anti-bot; curl: [WinError 5] Acesso negado
TOTAL 32 · OK 29 · MUDOU 0 · ERRO 3
EXIT=1
```

**Causa raiz (verificada por mim):** `shutil.which("curl")` neste host resolve para
`C:\Program Files\WindowsApps\NousResearchInc.HermesAgent_.../ucrt64/bin/curl.EXE`.
Esse binário mora dentro de um pacote MSIX e o Windows recusa execução fora do pacote
(`WinError 5 — Acesso negado`). O seu ambiente tinha o PATH reescrito pelo
`oc-brief.ps1` (que põe o Git for Windows na frente), então o seu `curl` funcionou e o
meu não. **O gate depende do PATH de quem chama — isso é o defeito.**

**Prova de que o conteúdo está certo:** com `C:\Windows\System32` na frente do PATH,
o mesmo script, sem alteração, dá:

```
TOTAL 32 · OK 32 · MUDOU 0 · ERRO 0
EXIT=0
```

Ou seja: não é problema de citação nem de rede. É só a escolha do `curl`.

## 2. Correção pedida

No caminho de fallback para páginas com desafio anti-bot, **não confie em
`shutil.which("curl")`**. Escolha o executável por uma lista de candidatos, testando
cada um com `curl --version` (timeout curto) e usando o primeiro que responder:

1. `%SystemRoot%\System32\curl.exe` (ou `C:\Windows\System32\curl.exe`).
2. `%ProgramFiles%\Git\mingw64\bin\curl.exe` e `%ProgramFiles%\Git\usr\bin\curl.exe`.
3. `shutil.which("curl")` — **apenas** como último recurso.

**Descarte explicitamente** qualquer candidato cujo caminho contenha `\WindowsApps\`
ou `app-payload` (o pacote do Hermes). Se sobrou algum candidato que executa, use-o;
se nenhum executar, mantenha o comportamento atual: a entrada é `ERRO`, **nunca `OK`
falsa**.

Mínimo de mudança: uma função de escolha do `curl` + o ponto que a chama. **Não**
reformate o arquivo, **não** mexa nas normalizações, **não** mexa no `fontes.json`,
**não** toque nas fichas.

## 3. Critério de aceite

1. Rodar **duas vezes** com o PATH desta sessão — o mesmo que hoje produz `ERRO`:

```
cd Erdos-Resolvidos && PYTHONPATH= PYTHONIOENCODING=utf-8 python scripts/verificar_fontes.py; echo EXIT=$?
```

   Esperado nas duas: `TOTAL 32 · OK 32 · MUDOU 0 · ERRO 0` e `EXIT=0`.
2. Prova de que a causa foi tratada: rodar uma vez forçando o stub na frente do PATH
   e mostrar que ele **não** é escolhido:

```
cd Erdos-Resolvidos && PATH="/c/Program Files/WindowsApps:$PATH" PYTHONPATH= python scripts/verificar_fontes.py --quiet; echo EXIT=$?
```

   Esperado: `TOTAL 32 · OK 32` e `EXIT=0`.
3. `python -c "import ast,sys;ast.parse(open(r'Erdos-Resolvidos/scripts/verificar_fontes.py',encoding='utf-8').read())"` sem erro.
4. `git status --short` mostrando **só** o `scripts/verificar_fontes.py` modificado
   (fora `logs/`, que já era untracked).
5. Commit com paths explícitos, assinatura `OPENCODE-P11 <p11@2gestor.local>`,
   mensagem: `P-11: verificador de fontes robusto ao stub curl do MSIX (T-P11-001b)`.
   **Sem push.**

## 4. Proibido

- Tocar em qualquer arquivo além de `Erdos-Resolvidos/scripts/verificar_fontes.py`.
- Alterar `fontes.json`, fichas, `PRINCIPIOS.md`, `MATRIZ.md`, `README.md`, `FONTES.md`,
  `APENDICE-ABERTOS.md`, ou qualquer arquivo dos dois diretórios `Problema 711 …`.
- "Consertar" uma citação para o gate passar. Se uma URL falhar de verdade, reporte.
- `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push`.

## 5. Contrato de retorno

```
RESULTADO: ok | parcial | falhou
status: <1 linha>
arquivos_alterados: <lista>
comandos_executados: <as duas execuções do §3.1, a do §3.2 e seus EXIT>
evidencia: <as linhas TOTAL ... e a linha do curl escolhido>
nao_testado: <o que não rodou e por quê>
riscos: <o que pode estar errado>
proximo_passo: <1 linha>
```
