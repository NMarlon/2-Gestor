# Brief de correção — `Abrir CTM.bat` dá falso negativo na verificação

**Data:** 12/12/2026 · **Projeto:** P-09 · **Executor:** OpenCode · **É correção de T-P09-007**

## O defeito, medido pelo Gerente

Com o app **no ar e respondendo 200**, executar `Abrir CTM.bat` produz:

```
[CTM] Verificando http://127.0.0.1:8790/ ...
Acesso negado.
[CTM] Servidor fora do ar. Iniciando app.py em segundo plano ...
[CTM] Log: logs\ctm-8790.log
Acesso negado.   (×4)
```

Consequências reais:

1. **Falso negativo:** saúde que responde 200 é classificada como "fora do ar".
2. Tenta iniciar **segunda instância** — só não duplica porque a porta já está tomada.
3. `Acesso negado.` aparece 5× sem explicação para o usuário.

## Causa raiz (já medida, não re-investigue)

`:Testar200` chama `curl.exe` **sem caminho absoluto**:

```bat
for /f "usebackq delims=" %%C in (`curl.exe -s -o NUL --max-time 2 -w "%%{http_code}" "%URL%"`) do set "CTM_CODE=%%C"
```

`curl.exe` resolve pelo **PATH**. Na máquina do Marlon existe mais de um:

```
C:\Program Files\WindowsApps\...\HermesAgent\...\ucrt64\bin\curl.exe   (primeiro no PATH em alguns contextos)
C:\Windows\System32\curl.exe
```

O primeiro **nega execução** (`curl.exe --version` → `Acesso negado.`, exit 1). Então `CTM_CODE`
fica vazio e o script conclui "fora do ar". Testado: com o PATH atual, `curl.exe` falha; o
`C:\Windows\System32\curl.exe` existe e funciona.

## Correção exigida

1. **Nunca depender do PATH para medir.** Use, nesta ordem:
   - `%SystemRoot%\System32\curl.exe` se existir;
   - senão, PowerShell: `[Net.WebRequest]::Create($url).GetResponse()` com timeout, ou
     `(Invoke-WebRequest -UseBasicParsing -TimeoutSec 2).StatusCode`.
2. **Distinguir os três estados**, com mensagens diferentes:
   - **200** → abre o navegador;
   - **respondeu, mas não 200** → diz o código e não abre navegador em branco;
   - **não consegui medir** (ferramenta indisponível/negada) → **tenta iniciar**, mas avisa em
     uma linha: `[CTM] Nao consegui verificar o servidor; tentando iniciar.`
   Nunca trate falha de medição como "está fora do ar" silenciosamente.
3. **Antes de iniciar segunda instância**, confirme que a porta está livre (tentar conectar em
   `127.0.0.1:8790`); se estiver ocupada por outro processo, avisar e abrir o navegador mesmo assim.
4. `Acesso negado.` não pode vazar para a tela: capture stderr da ferramenta de medição e, se o
   texto não interessar ao usuário, mande para o log.

## Proibido

- Alterar `app.py`, `ics.py`, `web/`, extensão, `requirements.txt`.
- Instalar qualquer coisa, criar `.exe`, tarefa agendada, serviço.
- Mexer em firewall, admin, ou em outro arquivo além do `.bat` (README só se necessário, 1 linha).
- `git add -A`, `commit -a`, `--amend`, `push`.

## Critério de aceite (eu vou medir estes)

| # | Cenário | Esperado |
|---|---|---|
| 1 | app no ar (200), executar o `.bat` | abre navegador, **nenhum** processo novo, **nenhuma** linha `Acesso negado` |
| 2 | app no ar, executar 2× seguidas | continua **1** listener em `netstat -ano \| grep :8790` |
| 3 | PATH com um `curl.exe` quebrado na frente | ainda detecta 200 corretamente (ou avisa que não mediu e **não** tenta subir) |
| 4 | app parado | sobe, 200 em ≤ 20 s, **1** listener |
| 5 | `.venv` ausente | mensagem clara + `pause`, exit 1 |

## Contrato de retorno

```
RESULTADO:
status:
arquivos_alterados:
comandos_executados:
evidencia:        (código HTTP por cenário, PIDs, linhas do log, PATH usado)
nao_testado:
riscos:
proximo_passo:
```
