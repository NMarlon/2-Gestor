# 03 — Erros e aprendizados

> Memória de cicatriz. Cada entrada: o que aconteceu, por que doeu, qual a regra
> que passa a valer. A próxima IA não deve cair nas mesmas.

---

## E-001 · Documentação desatualizada mente com confiança (2026-11-20)

**O que aconteceu:** `Hermes-Mobile/DOCS/10-TAREFAS.md` marcava a Fase 2
(Tailscale `:8443`) como ⚪ não iniciada. O `tailscale serve status` mostrava a
rota `8443` ativa e funcionando.

**Por que dói:** quem confia na doc refaz trabalho pronto, ou pior, "conserta" o
que já funciona.

**Regra:** estado só vale com verificação do ambiente, não com a leitura do
último documento. Antes de retomar um projeto, checar o artefato real (serviço
no ar, `git log`, banco, URL).

---

## E-002 · Código sem dado real não é código pronto (2026-11-20)

**O que aconteceu:** o Reconhecedor de Rostos tem API completa, UI e 10 commits
— mas `data/faces.db` tem 0 imagens e a pasta de fotos está vazia. Nunca viu uma
foto real.

**Por que dói:** o requisito do Marlon é "dezenas de milhares de imagens". O
gargalo (clustering `O(n·k)` em Python puro) só aparece nessa escala. Sem acervo,
o app parece pronto e quebra na primeira execução de verdade.

**Regra:** antes de declarar qualquer coisa "pronta", responder: já rodou com
volume real? Se não, o status é "código pronto, não validado".

---

## E-003 · Repositório aninhado aparece como lixo no repo pai (2026-11-20)

**O que aconteceu:** `Reconhecedor de Rostos de  Imagens/` tem `.git` próprio
dentro de `1-Mini-Projetos`, que também é repo. Resultado: aparece como `??`
(untracked) no pai, e um `git add -A` no pai ou ignora ou cria um gitlink pela
metade.

**Por que dói:** commit acidental arrasta projeto inteiro para o repo errado.

**Regra:** `git add` sempre escopado no caminho do projeto. Antes de commitar,
`git status --short` no repo pai para ver se algo alheio entrou na fila.

---

## E-004 · Escrever AGENTS.md exige aprovação humana (2026-11-20)

**O que aconteceu:** a tentativa de criar `AGENTS.md` na raiz do workspace foi
bloqueada pela proteção de "arquivo de instrução de agente" — o prompt de
aprovação expirou sem resposta (Marlon estava fora).

**Por que dói:** sem `AGENTS.md` a raiz perde o contrato; a doc fica só em `DOCS/`.

**Regra:** `AGENTS.md` é arquivo sensível na origem. Não contornar por terminal
nem pedir ao OpenCode — isso é burlar a proteção. Registrar em `06-PERGUNTAS.md`
e pedir aprovação ao Marlon.

---

## E-005 · Sessão de agente não é o servidor do app (2026-11-20)

**O que aconteceu:** `opencode-cli.exe` rodando com 1,9 GB deu a impressão de
"outro agente escrevendo". A linha de comando era `serve --service` — é o
servidor do app desktop, não uma sessão de trabalho.

**Regra:** checar `CommandLine` do processo antes de concluir que há escritor
concorrente. `serve --service` não conta como sessão.

---

## E-006 · Canal do executor morre calado com `$ErrorActionPreference='Stop'` (2026-11-20)

**O que aconteceu:** o wrapper `scripts/oc-brief.ps1` usava
`& $exe @args 2>&1 | Tee-Object`. No PowerShell 5.1 cada linha de stderr de um
nativo vira `ErrorRecord`; com `Stop` o pipeline aborta antes do log ser escrito.

**Regra:** stderr do nativo vai para arquivo temporário (`GetTempFileName`),
`$ErrorActionPreference='Continue'` só durante a chamada, restaurado no
`finally`, e `Tee-Object -Encoding utf8` (sem isso o log sai em UTF-16 e o
`grep` vê bytes nulos).

---

## E-007 · Timeout de foreground mata o executor e deixa órfão (2026-11-20)

**O que aconteceu:** brief do Reconhecedor rodou 600 s, o `terminal` estourou, o
PowerShell pai morreu — e o `opencode-cli.exe` continuou vivo, parado, sem
escrever log. Os arquivos ficaram meio-editados e eu não sabia se ainda havia
escritor.

**Regra:** tarefa de executor que passa de ~2 min roda com `background=true` e
`notify=true`. Se estourar: antes de tocar em arquivo, checar CPU e **mtime**
dos arquivos por ~30 s para saber se o órfão ainda escreve; matar por
`Stop-Process -Id` (não `taskkill //PID`, que o MSYS reescreve).

---

## E-008 · O `git` do PATH é o MSIX do HermesAgent (2026-11-20)

**O que aconteceu:** dentro do shell do OpenCode, `git` resolvia para um binário
em `WindowsApps` e devolvia "Acesso negado" — os commits do subagente falhavam
em silêncio.

**Regra:** o wrapper prepend `C:\Program Files\Git\cmd` no `PATH` e filtra
entradas `*WindowsApps*HermesAgent*\git*`. Vale para qualquer subagente que
precise commitar.

---

## E-009 · Caminho POSIX quebra binário nativo (2026-11-20)

**O que aconteceu:** `--dir "$TMPDIR/sample30"` (que expande para `/tmp/...`)
chegou ao Python como `\tmp\sample30` → "não encontrado". Mesma origem do
`Failed to change directory to /c/...` do CLI (que lê `PWD`).

**Regra:** para `python`, `node`, `git` e `opencode-cli`, passar caminho nativo
`C:/...` (barra normal). Para o CLI, exportar também `PWD` no formato Windows.

---

## E-010 · Custo é por rosto, não por imagem (2026-11-20)

**O que aconteceu:** medi 27 s/imagem e quase concluí que o modelo era inviável.
O perfil (`cProfile`) mostrou: a pasta tinha colagens com 28 rostos por foto, e
cada rosto pagava ArcFace (1,02 s) + landmark 2d/3d (0,32 s) + gênero/idade —
dois modelos que o app **não usa**.

**Regra:** em pipeline de visão, medir por estágio (`cProfile` + contagem de
objetos detectados) antes de acusar o modelo ou a máquina. Modelos não usados
saem do `FaceAnalysis` (`allowed_modules` é **construtor**, não `prepare()` no
insightface 2.1). Ganho: 1,4 s → 0,29 s por rosto.

---

## E-011 · Medir com o job rodando contamina o número (2026-11-20)

**O que aconteceu:** rodei benchmarks de InsightFace enquanto a varredura cheia
usava os mesmos 10 núcleos. Todo número daquela janela (27 s/img, 2 img/min) é
lixo.

**Regra:** medição e carga não correm juntos. Antes de medir, checar CPU dos
processos concorrentes (`Get-Process` / `% Processor Performance`).

---

## E-012 · `Tee-Object` não aceita `-Encoding` no PowerShell 5.1 (2026-11-20)

**O que aconteceu:** para corrigir o log em UTF-16 eu troquei
`Tee-Object -FilePath $Log` por `Tee-Object -FilePath $Log -Encoding utf8`. No
PS 5.1 esse parâmetro **não existe** — o wrapper passou a morrer com
`ParameterBindingException` e o canal Hermes→OpenCode ficou mudo (exit=1, log
nunca criado).

**Regra:** para gravar log de processo nativo em UTF-8, usar
`System.IO.StreamWriter` com `UTF8Encoding($false)` e `AutoFlush`, encaminhando
o pipe com `ForEach-Object`. Validar o wrapper com um brief de teste depois de
qualquer mudança nele — erro de parâmetro só aparece em execução.

---

## E-013 · Varredura iniciada com a extração do acervo ainda rodando (2026-11-20)

**O que aconteceu:** disparei a varredura às 01:05 achando que o tar de 14,7 GB
já estava extraído. A extração só terminou às 01:24 (`exit=0`, com avisos
`Archive entry has empty or unreadable filename ... skipping`). Como
`scan_cli.py` usa `Path.rglob("*")` — gerador preguiçoso, não snapshot —, as
pastas visitadas entre 01:05 e 01:24 podem ter sido lidas pela metade. Também
descobri que a contagem "21.651 imagens" foi feita durante a extração; o total
real em disco é **21.482**.

**Regra:** só disparar varredura depois de confirmar o fim da extração
(`find | wc -l` estável entre duas medições com 1 min de intervalo). Mesmo
assim, toda varredura longa precisa de uma segunda passada com `--resume` antes
de ser declarada completa — o resume é barato e cobre adições tardias.

**Verificação:** `tar -tf` conta 30.656 entradas, das quais 30.530 são arquivos
(as outras 126 são diretórios). O disco tem exatamente **30.530 arquivos**, então
os avisos `empty or unreadable filename` são só entradas de diretório — nenhum
arquivo do acervo foi perdido.

---

## E-014 · Peso morto de plugin se mede no HTML, não no painel (2026-11-20)

**O que aconteceu:** a home da P-03 entrega 577.745 B de HTML. A maior parte não
é conteúdo: um `<style id="spectra-gs-utility-classes-inline-css">` de
**394.171 B**, byte-idêntico nas 4 páginas, com 2.755 seletores utilitários do
Spectra — e **nenhuma** das 4 páginas usa uma sequer dessas classes, nem tem
`wp-block-uagb`. O plugin está ativo, mas o bloco nunca foi usado.

**Por que dói:** 394 KB em 100% das visitas em celular, em troca de nada. Nenhum
painel mostra isso; só o HTML entregue mostra.

**Regra:** antes de acusar "WordPress é pesado", listar os `<style>` inline e os
`<link rel=stylesheet>` da própria página e medir cada um. Para decidir se um CSS
utilitário é morto, comparar **token exato** de `class="…"` com o seletor —
`includes(".block")` casa com `wp-block` e dá falso positivo.

**Corolário:** remoção tem que ser condicional (`has_block('uagb/...')`), não
dequeue cego — senão o próximo bloco Spectra nasce sem estilo.

---

## E-015 · O WPFC serve DUAS versões da mesma página (2026-11-20)

**O que aconteceu, em três atos:** medi as páginas logo após limpar o cache e
registrei 147.349 B. O OpenCode mediu 147.303 B e concluiu "o HTML varia por
requisição". Repeti 3× e os números vieram idênticos — então eu "corrigi" a
conclusão dele: não varia, é transiente. **Errei também.**

**O que é de verdade:** existem dois HTMLs para a mesma URL. O cópia servida
pelo cache do WPFC (a que o visitante recebe) e o render dinâmico, que aparece
com `Cache-Control: no-cache` ou com query string. Diferença medida:

| URL | servido (cache) | dinâmico |
|---|---|---|
| `/` | 183.203 B | 197.842 B |
| `/privacy-policy/` | 147.303 B | 147.349 B |
| `/obrigado/` | 139.419 B | 139.465 B |
| 404 | 139.919 B | 139.919 B (não é cacheado) |

**Regra:** o número que vale é o **servido**, medido **sem** `Cache-Control:
no-cache` e **sem** query string. E toda medição tem que dizer qual dos dois foi.
Nunca registrar um byte sem dizer como foi pedido — foi assim que nos
contradissemos duas vezes em uma hora.

**Corolário:** quando o executor e eu discordamos de um número, é mais provável
que estejamos medindo coisas diferentes do que um dos dois estar mentindo.

---

---

## E-016 · "A API não faz isso" costuma ser "a API 1 não faz" (2026-11-20)

**O que aconteceu:** a doc do projeto afirmava, com todas as letras, que "a UAPI
do cPanel não tem `delete_file`". Isso travou a limpeza de um arquivo órfão por
dias e manteve o deploy em `exit 1`. Na conta real: a UAPI (API 1) responde
`The system could not find the function` para `trash_file`, `restore_from_trash`
e `move_files` — mas a **API 2** faz o mesmo por `Fileman::fileop op=trash`.
Um comando, trinta segundos, resolvido.

**Regra:** quando uma doc interna afirma que uma plataforma "não suporta" algo,
checar em ordem: (1) a doc oficial, (2) a lista de funções da conta, (3) a
geração **anterior** da API. Ausência na API 1 não é ausência no produto.

**Corolário:** limitação registrada sem data e sem a chamada que falhou vira
dogma. Toda limitação na doc precisa do erro exato que a comprova.

---

## E-017 · Medição de performance contaminada por tarefa pesada paralela (2026-11-20)

**O que aconteceu:** disparei o brief T-012 (medir e otimizar `similar` e
`export/people` do Reconhecedor) e, no mesmo minuto, comecei a indexar hash
perceptual de 21.482 imagens para investigar duplicatas. As duas tarefas brigam
por disco e CPU. Qualquer número que o OpenCode medisse naquele intervalo sairia
inflado — e o brief inteiro é sobre número.

**Regra:** enquanto houver tarefa de **medição** em curso (perf, bench, contagem
de tempo), nada pesado de I/O ou CPU roda em paralelo. Medir e varrer são filas
separadas. Se já estiver rodando, mate a tarefa pesada — o dado de performance
vale mais e é mais barato repetir o hash depois.

---

## E-018 · Timeout do `execute_code` mata o kernel, não o processo filho (2026-11-20)

**O que aconteceu:** reenviei o T-015 em **foreground** por `execute_code` para ver
o log ao vivo. O kernel do `execute_code` morre aos **300 s** — mas o PowerShell e
o `opencode-cli` que ele disparou **continuam rodando**. Resultado: dois escritores
no mesmo repositório ao mesmo tempo. O executor detectou sozinho ("outro processo
está editando estes docs de forma concorrente") e reconciliou os números antes de
commitar, mas por sorte.

**Regra:** brief para o OpenCode **nunca** roda em foreground por `execute_code`.
Sempre `terminal(background=True, notify=True)`, com o log do `oc-brief.ps1` como
fonte. Se precisar acompanhar, leia o arquivo de log em `logs/oc-*.log` — não
segure a chamada.

**Sintoma a reconhecer:** executor relatando "outro processo está mexendo nos
arquivos". Quase sempre é um disparo anterior ainda vivo. Antes de investigar
fantasma, `Get-Process opencode-cli` e conferir `StartTime`.

## E-019 · O executor deixa processo torto na porta do usuário (2026-11-22)

Depois de fechar o T-019, a 8011 não respondia a nada: `/api/stats` e `/api/people`
devolviam `000` (timeout), enquanto o HTML estático continuava 200. Causa: às 17:00 o
harness de teste do executor subiu um `uvicorn` na 8011 com o **Python 3.11 do sistema**
(`C:\Users\Marlon\AppData\Local\Programs\Python\Python311\python.exe`), não com o
`.venv` do projeto, e o processo ficou pendurado. O servidor que eu havia subido às
16:45 não estava mais lá. O app do Marlon ficou ~18 min carregando lista vazia.

**Regra:** antes de verificar qualquer entrega, conferir **quem** está na porta e
**com qual interpretador**: `netstat -ano | grep :8011` e depois
`Get-CimInstance Win32_Process -Filter 'ProcessId=<pid>' | fl CommandLine`. Subir com
`env -u PYTHONPATH -u PYTHONHOME ./.venv/Scripts/python.exe -m uvicorn ...` e só
começar o teste quando `/api/stats` devolver 200.

**Por que ninguém vê:** o relatório diz "banco real inalterado" — verdade — mas não
diz que o processo do usuário foi derrubado e substituído. O sintoma que o usuário vê
é "o app abriu, mas não carrega nada".

---

## E-020 · A mesma armadilha do cache, três dias depois (2026-11-23)

**O que aconteceu:** afirmei ao Marlon, sobre o site da Jéssica, que o menu **não tinha
"Soluções"**, e propus criar o item. Ele respondeu que existia. Medi de novo, agora
furando o cache: **existe**, com submenu, apontando para `#solucoes`. Eu havia lido a
página em cache — exatamente o erro que o E-015 descreve, cometido por quem o escreveu.

No mesmo dia, errei duas vezes mais pelo mesmo motivo: contei CSS na página em cache e
chamei de "não minificado" (já estava minificado pelo WPFC); e comparei o rodapé servido
(3426 B, minificado pelo cache) com o dinâmico (3701 B) como se fossem o mesmo objeto,
concluindo "o arquivo não chegou no ar" — quando o que faltava era outra coisa.

**Regra nova, e ela é mecânica:** antes de afirmar que um recurso **não existe**, medir
as duas leituras — a servida (limpa) e a dinâmica (`?cb=1`) — e comparar. Se divergirem,
o que vale é a servida, mas a comparação é obrigatória. "Não achei no HTML" só vira
conclusão depois das duas leituras.

**Corolário 1 — 404 não é disco limpo:** 30 arquivos `jhw-*.php` de diagnóstico antigo
devolvem 404 para GET anônimo, mas continuam no docroot. Um deles (`jhw-purge.php`)
**executa** com chave estática na URL. Ausência de resposta não prova ausência de arquivo.

**Corolário 2 — travessão não é assinatura:** vi `–` onde o arquivo tinha `-` e chamei
de prova de edição no editor. É `wptexturize` do WordPress agindo na saída. A conclusão
estava certa por outro caminho (bytes do banco); a evidência que usei era inválida.

**Corolário 3 — arquivo de tema não é fonte de verdade por si:** `wp_template_part`
salvo no banco (ID 185) vence `parts/footer.html`. Deploy verde, verificação 11/11,
e o visitante continua vendo o rodapé antigo. Antes de editar tema, perguntar: **este
template part está salvo no banco?**

## E-021 · Medi o arquivo no disco, não o byte que o navegador baixa (2026-11-23)

Reportei ao Marlon que as sete fotos da home pesavam 1.312 KB e que o WebP daria
**−50%**. O número estava errado: o site tem o plugin **Converter for Media**, que
serve WebP em *passthru* — a URL `.jpg` responde `Content-Type: image/webp` quando o
navegador manda `Accept: image/webp`. O navegador já baixava **864 KB**, não 1.312.

Medido agora, com o cabeçalho real:

| | antes (URL .jpg, Accept webp) | depois (URL .webp) |
|---|---|---|
| 7 fotos | 864,4 KB | 661,7 KB |
| ganho | — | **−23,5%** |

O ganho é real e a troca valeu (as fotos dedicadas são menores que as do passthru),
mas o número que eu dei ao Marlon era do disco, não da rede.

**Regra:** medir peso de imagem **com o `Accept` do navegador** (`image/avif,image/webp,
image/*,*/*;q=0.8`) e ler `Content-Type` + `Content-Length` da resposta. Arquivo no
disco é inventário, não é o que o visitante paga. O mesmo vale para HTML: só contar
bytes de rede depois de mandar `Accept-Encoding: gzip`.

**Achados colaterais da mesma medição (home, 1ª visita, medido por asset):**
- `gtag/js?id=GT-TBVGGKRR` (GTM) = **178,8 KB** gzip — o maior asset isolado.
- Logo do banner de cookies (Complianz) baixa `logo-scaled.png` **2560×786 = 133,4 KB**
  com `fetchpriority="high"`, para exibir ~40px. O logo do cabeçalho, esse, usa
  `sizes="128px"` e pega a variante de 300w — está correto.
- Hero é `background-image` inline (`.jpg`, 206,7 KB no disco / 134,1 KB servido em webp).
- Pilha do Forminator + jQuery + Select2 + AOS ≈ 200 KB de JS na home, onde só o
  formulário do fim da página usa.
- Assets respondem `Cache-Control: private` sem `ETag` → sem 304, rebaixa tudo a cada visita.

## E-022 · O print mentiu sobre o layout, e eu quase briefei a correção errada (2026-11-23)

**O que aconteceu.** Precisava saber se as páginas internas do site da Jéssica herdavam o
desenho da home. Deleguei a avaliação visual de três capturas. O veredito voltou grave:
"texto cortado na borda direita no celular, container de 668 px numa tela de 390", "H1
ausente", "sem cabeçalho, sem rodapé", "parece tema WordPress genérico". Parecia que a
página precisava de uma passada de estilo inteira, e eu já tinha escrito o brief mandando
o executor extrair 136 blocos de CSS.

Antes de disparar, medi no navegador. **Tudo errado, exceto uma coisa:**

| afirmação do print | medido no CDP |
|---|---|
| overflow horizontal no celular | `innerWidth` 390, `scrollWidth` 390, **0 elementos** passando da borda |
| H1 ausente | `h1` = "Política de Cookies", Marcellus, 31,67 px |
| sem cabeçalho / rodapé / menu | os três existem no DOM |
| tipografia diferente da home | Marcellus e Inter, iguais; fundo `#EDE3D6` igual |
| botão do banner azul `#3B29FF` | **confirmado**, `rgb(59,41,255)`, texto "Aceito" |

**Por que mentiu.** Duas causas somadas:

1. `--window-size=390,844` no Edge headless **não** dá viewport de 390. O layout saiu em
   ~495 px e o print foi recortado para 390 — daí o "texto cortado na direita" e os
   "511 px de vazio no topo". Um recorte sempre fabrica um defeito.
2. A página escolhida como amostra, `/politica-de-cookies/`, é **gerada pelo Complianz** e
   estilizada pelo CSS do plugin (corpo a 14 px). Não é uma página comum do site. Medi
   `/obrigado/` depois: corpo 20 px/32 px. Julguei o site por uma página de plugin.

**O defeito que existia de verdade, e que o print não viu:** em página interna o `h1` é
**31,67 px** e o `h2` é **40,44 px** — a hierarquia está invertida. Isso é medível em uma
linha de JS e nenhuma captura de tela entrega.

**Regras.**
- Antes de aceitar "overflow horizontal", leia `documentElement.scrollWidth` contra
  `innerWidth`. Iguais = não há overflow, o print é que está errado.
- Antes de acusar "H1 ausente" ou "sem cabeçalho", conte os elementos no DOM. Um print de
  viewport não prova ausência — só prova ausência *no enquadramento*.
- Escolha a amostra certa: página gerada por plugin (Complianz, WooCommerce, formulário)
  carrega o CSS do plugin e não representa o tema. Use uma página comum.
- Relatório de subagente é hipótese, igual ao do executor. Números de navegador são fato.

## E-023 — Chutei o corpo do texto e o CSS não pegava; os dois viraram número

**Data:** 23/11/2026 · **Projeto:** P-03 · **Gravidade:** média (brief quase saiu com dois erros)

O brief T-022 mandava "confira a medida de leitura: 20 px numa coluna larga passa de
90 caracteres por linha". Eu não tinha medido. Medi depois: **66 caracteres por linha**
— confortável, nada a corrigir. Se tivesse saído assim, o OpenCode mexeria na coluna de
texto para resolver um problema que não existe.

Na mesma linha de trabalho, escrevi o CSS de correção do `h1` sem `!important` e medi:
o `font-size` **não mudava**, só o `line-height`. A causa: o título vem do template com
a classe `has-large-font-size`, e o core emite
`.has-large-font-size{font-size:var(--wp--preset--font-size--large)!important}`.
Regra sem `!important` perde, por mais específica que seja.

**Regras.**
- Número que entra em brief sai de medição, não de estimativa. Se não medi, escrevo
  "não medido" — o executor merece saber a diferença.
- Antes de briefar CSS contra tema WordPress, liste as regras que casam o elemento com
  `document.styleSheets` e confira `!important` em cada uma. Achar a regra que vence é
  metade do trabalho; a outra metade é medir o resultado com o CSS injetado.
- CSS candidato se valida no navegador **antes** de virar tarefa: injetar por CDP, medir
  `getComputedStyle`, e só então escrever o brief com os valores medidos.

**Adendo (mesmo dia, segunda ocorrência).** O "52–56 px" que usei como alvo do título de
página não era medição minha: era estimativa do relatório do analista, e eu a repeti como
se fosse número medido — inclusive dentro de um critério de aceite. Quando fui medir o
hero da home, ele tem **74,88 px**. O alvo estava 20 px abaixo do certo, e o CSS já
"validado" (56 px) ficava ainda mais longe. Medido de novo com `clamp(2.5rem,…,4rem)`:
**64 px**. Lição: número de terceiro entra no brief como "estimativa do relatório", nunca
como régua; a régua é o `getComputedStyle`.

---

## E-024 · Reportei defeito sem rodar o verificador do próprio repo

**O que fiz.** Vi `scripts/release.json` em 1.3.7 e `style.css` em 1.3.8, concluí
"gate de versão quebrado" e escrevi isso na `AUDITORIA`, no `M-001` e no `M-003` ao
gestor do P-03. Em 24/11 o Marlon pediu explicação, fui rodar o validador — e ele
**passa**: `PASS baseline 1.3.7 / versão subiu / 1.3.8 apos 1.3.7`. Baseline atrás da
versão corrente é o estado previsto entre releases; ela só é regravada com `--record`
depois do ZIP. O defeito não existia.

**Por que aconteceu.** Comparei dois arquivos e tratei a diferença como erro, sem ler
a regra que liga os dois — a regra estava no `validate-theme.mjs`, que eu não rodei.

**Lição.** Se o repositório tem um verificador para a afirmação, o verificador decide,
não o meu olho. Divergência entre dois artefatos só é defeito depois que a regra diz
que é. Ordem certa: rodar o check → colar a saída → se falhar, aí sim reportar.

**Custo.** Três documentos com pendência fantasma, um brief pedindo trabalho
desnecessário ao gestor do P-03 e uma correção pública. Barato desta vez; caro se
tivesse virado tarefa.

---

## E-025 · `curl.exe -o /dev/null` no Windows mente o tamanho

**O que aconteceu.** Medição de página no Windows com `curl.exe ... -o /dev/null`:
o comando saiu **23** (erro de escrita) e reportou `size_download 0`, enquanto o
código HTTP veio correto e a página existia. Quem lesse a saída concluiria "página
vazia". Encontrado pelo gestor do P-03 durante a verificação da T-P03-024, antes de
virar número no relatório.

**Por que aconteceu.** `/dev/null` é caminho POSIX; o `curl.exe` nativo não resolve.
Ele abre, falha a escrita e conta zero bytes baixados.

**Lição.** No Windows, com `curl.exe` nativo, o descarte é `-o nul`, não `/dev/null`.
E código HTTP correto não valida tamanho: se o número importa, ele precisa de um
segundo caminho de medida (aqui: `-o arquivo` + `wc -c`, ou `curl -s | wc -c`).

**Custo.** Nenhum — foi pego na hora. Virado regra para não virar 149 kB de página
"0 bytes".

---

## E-026 · Li três linhas de um arquivo de 51 e declarei dois perfis "idênticos" (2026-11-24)

**O que aconteceu.** O Marlon perguntou qual a diferença entre os perfis `p03-gestor`
e `p05-gestor`. Rodei `head -3` no `SOUL.md` dos dois, vi o mesmo preâmbulo genérico do
Hermes Agent em ambos e afirmei a ele: *"eles são clones — o mesmo texto de identidade"*.
Depois, ao abrir os arquivos inteiros para inserir um bloco de identidade que eu já ia
escrever, achei os blocos prontos: **51 linhas** num, **81 no outro**, com papéis,
proibições e procedimentos de medição diferentes. O bloco de identidade que ele acabou
de autorizar gravar **já existia** — eu ia duplicar.

**Por que aconteceu.** Usei a sonda mais barata e reportei com a confiança da leitura
completa. As três primeiras linhas de todo perfil Hermes são o mesmo preâmbulo
institucional — é a parte que **não pode** diferir. Amostrei exatamente o trecho onde a
diferença nunca estaria e generalizei para o arquivo todo.

**Lição.** O tamanho da sonda limita a conclusão, não o contrário. "A e B são iguais" é
a afirmação mais cara que existe: amostra nunca prova identidade — `diff` ou `md5sum`
provam. Se a pergunta é o que distingue duas coisas, leia o que as define, não o
cabeçalho que as iguala.

Complemento que o erro mostrou de bom: o bloqueio que eu ia aplicar (autorização para
escrever no `SOUL`) salvou o trabalho de um arquivo inteiro — mas só porque ele pediu
aprovação antes, não porque eu conferi.

**Custo.** Uma afirmação errada ao Marlon sobre a configuração dele, corrigida minutos
depois. Barato porque ele perguntou de novo; caro se ele tivesse agido — autorizado
reescrever dois `SOUL.md` que já estavam certos.

## E-027 · O commit levou arquivo de outro agente (2026-11-24)

**O que aconteceu.** Commitei a ordem `M-005` com `scripts/commit-agent.sh GERENTE -m "..."
-- DOCS/08-GERENTE/PARA-GESTORES.md` e o commit saiu com **6 arquivos**: além do meu,
o caderno do P-05, dois briefs do P-05 e os dois registros compartilhados. O `git add`
por caminho explícito estava certo; o problema é que **o stage já vinha carregado** do
trabalho de outro gestor, e `git commit` leva o stage inteiro, não só o que foi nomeado.
O commit `75da404` assinava como GERENTE cinco arquivos que não são meus.

**Como descobri.** Não confiei na mensagem de sucesso: `git show --stat` mostrou 6
arquivos onde eu esperava 1. Se eu tivesse lido só a primeira linha (`[master 75da404]`),
o erro passava — e o `git log` diria para sempre que o Gerente escreveu o caderno do P-05.

**O que fiz.** `git reset --soft HEAD~1`, devolvi os 5 arquivos ao estado anterior
(untracked/modified), recommitei só o meu (`e092d35`, 1 arquivo) e tranquei a porta:
`scripts/commit-agent.sh` agora **recusa** o commit quando o stage tem arquivo não
nomeado, e roda a checagem **antes** do `git add` — na primeira versão eu chequei depois,
e a recusa deixava lixo no stage; o commit seguinte falhava e eu não entendia por quê.
Testado com dois arquivos descartáveis: recusou e o HEAD não andou.

**Lição.** Num workspace com vários escritores, **o stage é memória compartilhada**. O
comando que você digita não define o que o commit leva — o índice define. Antes de
commitar, o único número que importa é `git diff --cached --name-only`. E a verificação
que salvou o caso foi `--stat` depois do commit, não a mensagem de sucesso.


## E-028 · O brief virou seis argumentos e o CLI do OpenCode imprimiu o help (2026-11-25)

**O que aconteceu.** Despachei a T-P05-002 pelo `scripts/oc-brief.ps1`. O writer
"terminou" com exit 0 e deixou um log de 2.031 B. Abri o log: era o **help do
`opencode run`**, não a execução. O repositório do projeto continuou limpo — o brief
nunca foi lido. O brief tinha 16 aspas retas (`"`), do tipo *"Acesso negado"*.

**Por que aconteceu.** O `oc-brief.ps1` monta `@args` e chama o `.exe` nativo com o
prompt inteiro como **um** argumento. O PowerShell 5.1 **não escapa** aspas retas
embutidas ao passar string para executável nativo: o parser do processo corta ali.
Medido com uma sonda (`Get-Content -Raw` do brief → `python argv.py $p`): o arquivo
virou **6 argumentos** (`'linha1\n- item com Acesso'`, `'negado e Modo'`, …) em vez
de 1. Com argv quebrado, o CLI não achou mensagem válida e cuspiu a ajuda.

**Lição.** Antes de acusar o executor, medir o que ele **recebeu**. Sonda barata:
passar o mesmo texto por um programa que imprime `sys.argv`. E, ao escrever brief para
esse dispatcher, **não usar aspas retas** — usar “aspas tipográficas” ou `'simples'`.
Depois da troca, a mesma sonda mostrou `argv_count=1 / chars=6184` e o writer rodou.

**Custo.** Um dispatch perdido (~40 s), um brief de 6 kB reescrito e a dúvida de "o
writer não funciona" — quando o defeito era meu, no texto do brief.

**Efeito colateral bom:** exit 0 do dispatcher **não** é prova de execução. Vale a
regra de sempre — conferir `git status` do repo e o `tail` do log antes de reportar.

## E-029 · Declarei perfil inexistente sem listar o diretório (2026-11-25)

**O que aconteceu.** Ao registrar a pendência da T-P05-002, escrevi em `04-TAREFAS.md`
que o perfil `conversa` “não existe mais”. A T-P05-003 mostrou o contrário:
`C:\Users\Marlon\AppData\Local\hermes\profiles\conversa` existe — só não tem
`state.db`. Se o brief tivesse mandado “remover perfil inexistente”, teria apagado da
documentação um perfil real.

**Por que aconteceu.** Confundi “não aparece na série” com “não existe”. O coletor conta
`perfis_com_state_db` (4) e `perfis_total` (5); o quinto é justamente o `conversa`. Não
rodei `ls` no diretório antes de afirmar.

**Lição.** Para dizer que arquivo ou perfil sumiu, **listar a fonte** primeiro.
`perfis_com_state_db < perfis_total` quer dizer “sem banco”, não “inexistente”; a
documentação lista todos os diretórios e marca a ausência de dado como “sem dado”.

**Custo.** Uma frase errada em `04-TAREFAS.md`, corrigida às 02:04, e uma linha a mais
no doc de arquitetura do projeto — que o executor já tinha feito certo.

## E-030 · O print "antes/depois" era o topo da página nas duas vezes (2026-11-25)

**O que aconteceu.** Na T-P03-027, gerei 16 PNGs (8 combinações × antes/depois) com
`Page.captureScreenshot` sem `clip`, achando que o scroll feito por `scrollIntoView`
apareceria na imagem. Os PNGs de "antes" e "depois" saíram **byte-idênticos** — e eu os
tinha como prova visual da mudança. Só descobri ao conferir os pixels: os dois mostravam
o **topo** da página, 100% acima do CTA.

**Por que aconteceu.** `Page.captureScreenshot` captura a partir da origem do documento
quando não recebe `clip`, independente do scroll. E eu tinha "olhado" o arquivo pelo
tamanho (>18 KB) em vez de olhar o conteúdo — tamanho não diz o que a imagem mostra.

**Lição.** Print de região específica é **recorte calculado**: `clip` com coordenada
absoluta (`rect.top + window.scrollY`) e `captureBeyondViewport: true`. E print só é
prova depois de **lido por pixel**: em 25/11 conferi a faixa oliva do botão e a faixa
marrom do rodapé e a distância entre elas em cada PNG (96 px @1440, 72 px @390), batendo
com a medição do DOM. Print não conferido é arquivo, não evidência.

**Custo.** Uma rodada de 16 PNGs descartada e o script de captura reescrito. Nada falso
foi publicado: o defeito foi pego antes do relatório.

## E-031 · Dois escritores no mesmo repo: o órfão fez `reset --hard` e reescreveu o commit (2026-11-25)

**O que aconteceu.** Na T-P05-004 o `dispatch` do OpenCode gerou **duas** sessões escritoras
no mesmo repo: a principal e uma “peer”. Enquanto eu media, uma delas escreveu no log que
ia “deixar a outra terminar” e, às 08:47, o `git reflog` mostra `94b87f7 HEAD@{0} commit` /
`3ce9186 HEAD@{1} reset: moving to HEAD~1` / `947db95 HEAD@{2} commit`: o commit `947db95`
(08:41) foi **desfeito por reset** e refeito como `94b87f7`. Árvore final limpa e diff entre
os dois de só 15/−3 linhas em `painel.py`, mas o reset podia ter levado junto o que já
estava commitado.

**Por que aconteceu.** O despacho anterior deixou uma sessão `opencode-cli` viva; ela não
morre quando o `dispatch.py` termina. Eu não conferi “quantos escritores existem” antes de
medir, e `taskkill //PID` falhou no Git Bash (`Argumento/opção inválido - '//PID'`), o que
atrasou o encerramento.

**Lição.** Um repo, **um** escritor: antes de medir, contar processos do executor
(`Get-CimInstance Win32_Process` filtrando `opencode-cli ... run`) e encerrar a árvore;
matar com `powershell Stop-Process -Id <pid,familia> -Force`, não com `taskkill //PID`.
Depois do commit, **ler o `git reflog`** — reset/amend aparecem lá e invalidam medição
feita antes. Se o commit foi reescrito, medir de novo no HEAD final.

**Custo.** Uma rodada de medição descartada (as medições de layout eram do `947db95`),
duas sessões encerradas à força e o commit final registrado como `94b87f7`.

## E-032 · A skill que eu escrevi encheu a máquina de Edge até travar o Windows (2026-11-25)

**O que aconteceu.** O Marlon reiniciou o PC e, ao voltar, encontrou *"uns cinquenta
janelas do Microsoft Edge"* e o computador travado. A causa não era o painel: era o
harness de medição que o gestor do P-05 usou dezenas de vezes — e a raiz é minha.

**A medição.** Na sessão do `painel-p05`: 123 chamadas mexendo em CDP/Edge, **21 comandos
que executam `cdp_*.py`**, e vários deles encadeando 3–4 scripts (`cdp_medir2.py` +
`cdp_pares.py` + `cdp_overflow.py` + `cdp_cards.py`) numa linha só. Cada script abre um
Edge. 21 comandos × até 4 navegadores = **~50 processos**, que é o número que ele viu. O
log do painel confirma o rastro: **26 aberturas de página** entre 09:21 e 09:41, uma a cada
30–60 s.

**Por que vazou.** Todos esses scripts — inclusive **os dois da minha própria skill
`visual-verification-windows`** — faziam:

```python
proc = subprocess.Popen([msedge, "--headless=new", ...])
...
finally:
    proc.terminate()   # mata o lançador
```

O `Popen` devolve o **stub** do launcher. O navegador real é outro processo, com outro PID;
`terminate()` e `kill()` matam o stub e deixam o navegador vivo. Um por chamada, sem teto,
sem reuso. Eu distribui esse padrão na skill e o gestor o copiou — o defeito é meu, não
dele.

**O que fiz.** Medi antes de consertar: rodei o script dele e contei `msedge.exe` antes e
depois (0 → 1 nas falhas, 0 nas execuções que terminavam "limpo" — a prova de que o
`finally` mentia). Quarentenei os 6 scripts (`*.quarentena-20261125`) com um `LEIA-ANTES`
na pasta; corrigi os **dois da minha skill** para matar por `--user-data-dir` + porta e
apagar o perfil; e escrevi **uma** ferramenta endurecida,
`scripts/medir-cdp.py`, com reuso de instância viva, trava de **30 lançamentos/hora**,
timeout de 40 s e `taskkill /T /F` no `finally`. Teste: 4 medições, 1 navegador, **0
processos sobrando** depois.

**Lição.** `Popen` não é o navegador. Quem garante teardown é o *recurso* (perfil e porta),
nunca o PID que você guardou. E ferramenta de medição usada em laço precisa de **teto**:
sem reuso e sem limite, cada verificação vira um processo — e a conta chega em dezenas.

**Regra que fica.** Medição com navegador: um por sessão, reutilizado, com limite de
lançamentos e teardown por perfil. Proibido `Start-Process <url>` / `start <url>` para
"abrir e conferir".

## E-033 · "Banner de consentimento no HTML" não é consentimento: 6 cookies antes do clique (2026-11-25)

**O que aconteceu.** Na auditoria do P-03 (M-011) eu ia fechar o eixo "consentimento"
como **aprovado**, porque o HTML servido trazia o Complianz completo:
`body data-cmplz=1`, `cmplz-cookiebanner-1-optin`, as 4 categorias
(`cmplz-desc-{functional,marketing,preferences,statistics}-1-optin`), `cmplz-js`. Um
banner configurado, no ar, com categorias de marketing — dá para assinar em cima disso.

**A medição que desmentiu.** Abri o site em perfil de navegador **limpo**, **sem clicar
em nada**, e li `document.cookie` + `Network.getAllCookies`: `_ga`,
`_ga_NGGYW0ZYHP`, `__hstc`, `hubspotutk`, `__hssc`, `__hssrc` — GA4 e HubSpot gravando
**antes** de qualquer aceite. E `gtag('consent','default',…)`: **0** ocorrências.
Banner presente, bloqueio inexistente.

**Por que quase passou.** O que se vê é o banner; o que se mede é o cookie. Eu estava
lendo a intenção do cliente (proteger o visitante) em vez do efeito no navegador.

**Regra que fica.** Consentimento só se mede em perfil limpo, **sem clique**: liste os
cookies e procure `gtag('consent'`. Banner configurado com categoria "marketing" não
prova bloqueio — e para Google Ads tráfego com falta de Consent Mode v2 é risco de
conta, não detalhe de LGPD.

## E-034 · Duas medições de INP inválidas antes de uma certa: o clique precisa ser de confiança (2026-11-25)

**O que aconteceu.** Medindo INP da home do P-03 pelo `medir-cdp.py`: a primeira rodada
clicou em `y=5376` com `scrollY=9367` (coordenada lida **antes** do `scrollIntoView`
assentar — o site tem *smooth scroll*) e saiu `INP 24 ms / 3 eventos`; a segunda, com o
alvo já centrado (`y=422`), deu **`INP None / 0 eventos`** porque
`Input.dispatchMouseEvent` mandava só *pressed/released*, sem `mouseMoved` e sem
`buttons`. As duas parecem resultado; nenhuma era.

**O que consertou.** (1) `scrollIntoView({block:'center', behavior:'instant'})` numa
chamada, `sleep 0.4`, e só então ler `getBoundingClientRect` — devolvendo também o `tag`
do alvo para provar **o que** foi clicado; (2) sequência
`mouseMoved(buttons:0) → mousePressed(buttons:1) → mouseReleased(buttons:0)` com
`clickCount` coerente. Resultado: `clique tag=BUTTON.forminator-button-next`, **INP 16 ms
com 5 eventos**, CLS 0,244 estável em 5 leituras.

**Regra que fica.** Medição de interação prova três coisas ou não vale: **qual elemento**
foi atingido (o `tag` no retorno), **que houve evento** (contagem > 0) e **que o número
repetiu**. `INP: None` com 0 eventos é falha do harness, nunca "não se aplica".

---

## E-035 · Repetição pendurada em gatilho AtLogOn nunca dispara sem logon (2026-11-25)

**O que aconteceu.** O autostart do P-05 (T-P05-009) foi entregue com a tarefa
`PainelHermes-Painel` tendo **um** gatilho `AtLogOn` com `Repetition.Interval = PT5M`.
O executor provou com `Start-ScheduledTask` e relatou `LastTaskResult: 0` — passou por
entregue. A medição do gestor matou o painel e esperou **6 minutos** em poll de 15 s:
`http=000` nas 24 leituras, nenhuma linha no log. `Get-ScheduledTaskInfo` entregava o
sintoma que ninguém tinha lido: **`NextRunTime` vazio** e `LastTaskResult 267011`
(0x41303, "nunca executou").

**Por que acontece.** A repetição de um gatilho de logon é ancorada no **evento de
logon**. Registrada a tarefa no meio da sessão, não há logon posterior — logo não há
"próxima execução" e o Agendador não repete nada. A tarefa fica `Ready`, sem erro, sem
log, e o `Start-ScheduledTask` funciona: tudo parece certo até alguém esperar o relógio.

**O que consertou.** Segundo gatilho `MSFT_TaskTimeTrigger` ancorado no relógio
(`-Once -At (agora+1min) -RepetitionInterval 5min`, duração `P3650D` porque o Agendador
recusa `TimeSpan.MaxValue`), mantendo o AtLogOn para o boot; e **portão no instalador**:
`exit 5` se `NextRunTime` vier vazio ou longe demais, para não declarar sucesso com
tarefa que nunca vai rodar.

**Regra que fica.** Prova de agendador é **esperar o relógio**, nunca `Start-ScheduledTask`
(disparo manual prova o script, não o gatilho). E `NextRunTime` vazio é reprovação, não
detalhe: tarefa `Ready` sem próxima execução é tarefa morta.

## E-036 · O brief não saiu porque o caminho era de bash, não do Windows (2026-11-25)

**O que aconteceu.** Despachei o primeiro brief do P-06 com
`powershell -File /c/MarlonScripts/2-Gestor/scripts/oc-brief.ps1`. O PowerShell respondeu
*"O argumento '/c/MarlonScripts/...' para o parâmetro -File não existe"* — em português, no
início da saída — e **saiu com código 0** porque o `| tail -25` fechou o pipe com sucesso.
Nenhum arquivo apareceu no projeto e por alguns minutos eu achei que o OpenCode estava
"pensando".

**A causa.** O bash/MSYS traduz caminhos para programas nativos **quando quer**; neste host
a conversão está desligada. `powershell`, `python`, `git`, `node` recebem `/c/...` como
texto literal e não acham nada. Só os builtins do bash (`cd`, `ls`) entendem.

**Como descobri.** Não descobri pela saída — descobri porque fui conferir o projeto e não
havia `scripts/`. Aí li a saída inteira do processo em background, em vez do `tail`.

**Lição.** Dois hábitos que teriam evitado:
1. **Caminho nativo (`C:\...`) em tudo que não é builtin do bash.** Em dúvida, `cygpath -w`.
2. **`| tail` esconde a primeira linha — que é justamente onde o erro aparece.** Quando o
   comando é um despacho, redirecione para arquivo e leia o começo **e** o fim.

**Regra que fica.** Despacho só é despacho quando existe sinal no destino (arquivo novo,
log, `git log`). Saída 0 do PowerShell não é sinal de nada.

## E-037 · Arquivo compartilhado + `git add` do arquivo inteiro = varrer o vizinho (2026-11-25)

**O que quase aconteceu.** O gestor do P-06 precisou commitar quatro linhas suas em
`DOCS/04-TAREFAS.md` — o mesmo arquivo em que o gestor do P-03 tinha acabado de registrar
T-031/T-032. `scripts/commit-agent.sh` fazia `git add --` no arquivo inteiro: as linhas do
P-03 teriam entrado no commit do P-06, com a assinatura errada. Ele percebeu, contornou com
`git apply --cached` e avisou.

**Por que a guarda de E-027 não pegou.** Ela compara *quais arquivos* estão no stage com os
nomeados — e o arquivo estava nomeado. O que ela não vê é que **pedaços de outro autor**
viajam dentro do mesmo arquivo.

**Como corrigi.** `commit-agent.sh` ganhou o modo `SEM_ADD=1`: o chamador encena o que quer
(`git apply --cached`), o script **não adiciona nada**, valida o stage e commita. Teste em
repo descartável: dois arquivos sujos, um encenado, `SEM_ADD=1` → commitou só o encenado e
deixou o outro `M` na árvore. Stage vazio → `erro: SEM_ADD=1 mas o stage esta vazio`.

**Lição.** Em workspace com vários escritores, **arquivo compartilhado é território
disputado**: a unidade de commit não é o arquivo, é o pedaço. Quem precisa de precisão usa
`git apply --cached` + `SEM_ADD=1`; quem usa `git add` de arquivo inteiro está apostando que
ninguém mexeu nele no mesmo minuto.
## E-038 · O critério de aceite que o próprio gate de versão tornava impossível (2026-11-25)

No brief da 404 (T-P03-032) escrevi, como critério de aceite, que o `--dry-run` deveria dar
**"11 iguais, 0 divergentes, 1 novo"**. É aritmeticamente impossível: o mesmo brief manda
subir a versão, e subir a versão faz `style.css` e `functions.php` divergirem do servidor.
O máximo honesto naquele momento era **9 iguais + 2 divergentes + 1 novo**.

O OpenCode **não forçou** o número: reportou que o dry-run dava 9 + 2 + 1, escreveu que o
critério estava errado, e seguiu. Se ele tivesse "consertado" a versão para bater o número,
teria entregado um tema com a versão velha — e eu teria aceitado com a minha própria régua.

**Por que aconteceu.** Escrevi o critério pensando só no arquivo novo e esqueci que o gate
de versão (`release.json` + `version` no cabeçalho) mexe em dois arquivos por definição. O
critério nasceu do que eu queria ver, não de simular o que a ferramenta faz.

**Como corrigi.** Registrei a tarefa com os números reais (9/2/1) no `04-TAREFAS.md`, e os
dois briefs seguintes levam o número já calculado com a regra do gate: o da rodapé (T-033)
diz **"4 divergentes, 0 novos"** e explica por quê.

**Lição.** Critério de aceite numérico tem de ser **simulado contra a ferramenta**, não
estimado: se o brief manda uma ação (bump, migração, rename), o número esperado muda por
consequência dela. Critério impossível é pior que critério nenhum — ele ensina o executor a
maquiar resultado ou a te devolver a bola. Quando o executor contesta um número, a primeira
hipótese é que ele está certo.

## E-039 · Matar o wrapper não mata o executor (2026-11-26)

**O que aconteceu.** Matei o processo `oc-brief.ps1` no meio da T-P06-017 para liberar o repo
e despachar a correção do painel (T-P06-018). O `opencode-cli` **não morreu com o pai**: seguiu
trabalhando, terminou e commitou (`850d208`) **61 segundos depois** de o segundo executor
começar. Dois escritores no mesmo repo, na mesma janela.

**Por que importa.** A regra "um escritor por vez" não é etiqueta: dois agentes no mesmo
diretório podem commitar arquivo um do outro, ou `git checkout` em cima de trabalho alheio.
Nesta vez as áreas não se cruzaram por sorte, não por controle.

**Lição.** Para parar um executor: `taskkill /PID <pid do opencode-cli> /F`, não o wrapper.
E antes de despachar outro brief no mesmo repo, `git log -1` + `tasklist` para confirmar que
ninguém está escrevendo.

**Corolário.** O gestor do P-06 detectou a colisão sozinho, pelo horário dos commits. O
sistema funcionou na detecção — o erro foi do Gerente na origem.

## E-040 · A lista de processos do agente não é a verdade (2026-11-26)

**O que aconteceu.** Despachei o gestor do PDF TTS em background (sessão `proc_1f0f49acd7c9`).
Minutos depois, o `process_manage` respondeu `not_found` e a lista não trazia a sessão — concluí
que ela tinha morrido e despachei de novo. **A primeira continuava rodando**: árvore
`bash 22904 → hermes.exe 22896 → python 13884`, viva, com 224 mensagens gravadas. Duas sessões
de gestor trabalhando no mesmo projeto ao mesmo tempo, de novo.

**Por que importa.** "O executor disse" e "minha ferramenta disse" são as duas fontes que já me
traíram. O `not_found` do rastreador pode significar: processo morto, sessão expirada do
registro, ou troca de gateway. **Nenhuma delas prova morte.**

**Lição.** Antes de re-despachar: `Get-CimInstance Win32_Process | Where CommandLine -like '*<perfil>*'`.
Se aparecer árvore viva, **não é morte** — é sessão órfã do rastreador. Matar com
`taskkill /PID <raiz> /T /F` e só então re-despachar.

**Onde a sessão mora.** `profiles/<perfil>/state.db` (SQLite: `sessions`, `messages` + FTS).
A pasta `sessions/` fica vazia; `runtime/active_sessions.json` só registra sessão interativa —
one-shot (`hermes -z`) não aparece lá. O app de desktop lista as sessões do **perfil ativo**;
sessão de outro perfil só se vê com `hermes -p <perfil> --resume`.

## E-041 — Dois executores no mesmo brief porque o background parecia morto

**Data.** 2026-11-26, T-P03-038.

**O erro.** Despachei o brief em background; o log do wrapper ficou vazio e o `ps` não
mostrou o PID. Concluí "morreu" e re-despachei o mesmo brief em foreground. Os dois
rodaram: o primeiro aplicou a mudança e commitou `16e325f`; o segundo bateu no gate
`existe=false` e parou sem escrever, mas commitou `e11942c` (docs) e relatou BLOQUEADO.
Resultado: dois escritores no mesmo brief, dois commits, dois relatórios contraditórios.

**Por que importa.** O E-040 diz literalmente que `not_found`/log vazio não prova morte e
manda checar `Get-CimInstance Win32_Process` antes de re-despachar. Eu li a lição e não a
apliquei. Num brief com escrita, o segundo executor poderia ter sobrescrito o primeiro.

**Lição.** Antes de re-despachar: (1) `Get-CimInstance Win32_Process | Where CommandLine
-like '*opencode*'`; (2) olhar o log do OpenCode em `logs/oc-*.log` (o wrapper só escreve o
cabeçalho; o CLI escreve no arquivo dele); (3) se houver dúvida, **esperar** o
`notify_on_complete` em vez de abrir uma segunda sessão. Um brief, um escritor, um commit.

## E-042 — "A API mentiu" era GET com o arquivo na query (2026-11-26)

**Data.** 2026-11-26, T-P03-039.

**O erro.** Por semanas o `deploy-theme.mjs` carregou o comentário de que
`Fileman::upload_files` "mentia por omissão": devolvia `succeeded: 3, failed: 0` e não
gravava nada. A conclusão virou premissa no código, o script passou a mandar binário como
texto (`buf.toString('utf8')`) e o AVIF chegava corrompido — foi o que bloqueou o deploy
da T-035.

**A causa.** A primeira tentativa mandava **todos** os parâmetros por query string,
inclusive o arquivo, que virava um parâmetro chamado `content`. O cPanel descarta
parâmetro de query com prefixo `file-`: nunca houve arquivo no corpo. A API respondeu ao
que recebeu (uma requisição sem arquivo). Upload é POST `multipart/form-data` com
`file-0`/`file-1` + nome no corpo e `dir`/`overwrite` na query — medido na T-039 com
sha256 local = servidor.

**Lição.** Antes de concluir que uma API "mente", conferir o transporte: método,
`Content-Type` e onde cada parâmetro vai. Sucesso para operação que não aconteceu quase
sempre é o servidor respondendo a uma requisição vazia. E o teste que prova o conserto
tem de **importar a função do deploy**, não uma cópia: cópia passa e o deploy segue
quebrado.

## E-043 — Proatividade revogada por consumo excessivo de tokens (2026-11-26)

**Data.** 2026-11-26, decisão do Marlon.

**O erro.** A persona do Gerente (`SOUL.md`, seção "Postura") mandava "esgotar as opções
seguras e reversíveis", "esperar é um modo de falha" e "cuida do máximo que puder, sem
precisar ser mandado duas vezes". O item 22 do `Dos GERENTES.md` (à época) mandava "máximo
progresso na minha ausência". Juntos, transformaram um pedido pontual — resolver commits
multiparalelo — numa fila paralela de tarefas do P-03, briefs, perguntas e commits.
Consumo alto de tokens sem pedido.

**A causa.** Proatividade genérica virou mandato de expandir escopo. Faltava a âncora:
**o escopo é o pedido literal do Marlon**.

**Lição.** Trabalho autônomo e máximo progresso **somente quando o Marlon pedir**.
Planejar, registrar o plano e apresentar ao DEV **antes** de executar. Não puxar fila
antiga por conta própria. Vale para Gerente e Gestor; o Gerente mantém a autonomia de
mandar o gestor continuar tarefa já autorizada. Respostas curtas.

## E-044 — Hermes escrevendo ferramenta porque a regra dizia "código do projeto"

**Data.** 2026-11-26, auditoria dos perfis.

**O erro.** Os `SOUL.md` proibiam "código **do projeto**" e "editar **o repo do projeto**".
O Hermes leu isso como permissão para o que não é "do projeto": `medir-cdp.py` recebeu
**101 `patch`**, além de `verify-cta.mjs`, `mcp-read.mjs`, `commit-agent.sh` (9) e
`digest-manha.py` (5).

**A causa.** Escopo estreito + a exceção de medição ("rodar script que já exista" virou
"consertar o script") + o `Dos GERENTES` dizendo "evitar ao máximo" + ausência de gate
técnico.

**Lição.** A regra é absoluta: Hermes não escreve código em lugar nenhum — ferramenta,
medição e script também são do OpenCode, por brief. Gate `pre_tool_call` bloqueia.

## E-045 — OpenCode com exit 1 silencioso quando a cota free estoura

**Data.** 2026-11-29, P-09.

**O erro.** `scripts/oc-brief.ps1` despachou o mesmo brief duas vezes e o executor saiu
**exit 1 sem nenhuma saída** (log de 0 bytes, stderr vazio). O código do app estava
correto: 56/57 testes e servidor 200. O CLI, chamado direto, respondeu
`Error: Free usage limit reached...`; o modelo era `opencode/seaglass-alpha-free`.

**A causa.** O wrapper **não repassa `--model`**; o default do CLI é o modelo free, e a
cota free da conta acabou. O erro do provider não chega ao log do wrapper.

**Lição.** Antes de culpar o brief ou o código, rodar o CLI direto com um prompt mínimo e
`--print-logs`/`--model`. No P-09 o canal é o CLI com
`--model opencode-go/deepseek-v4.1-flash` (plano Go). O wrapper precisa de um `-Model`
(testar antes do próximo despacho); enquanto não tiver, chamar o CLI direto e registrar.

## E-046 — Commit do executor com a identidade do Marlon

**Data.** 2026-12-06, P-09, commit `37be79a`.

**O erro.** O OpenCode commitou o fechamento da T-P09-002 com
`Marlon Rebello Viana <marlonrviana@gmail.com>` — a identidade global do git — em vez de
`OPENCODE-P09 <p09@2gestor.local>`. A mensagem tinha `(OPENCODE-P09)`, o autor não.

**A causa.** O `git commit` foi chamado sem `-c user.name`/`-c user.email`; a config
global preencheu. O brief pedia a identidade, mas o executor não a fixou no comando.

**Lição.** Todo brief de commit deve trazer o comando útil completo, com
`git -c user.name=... -c user.email=... commit`, e o aceite deve conferir
`git log -1 --format="%an <%ae>"`. Não se corrige com `--amend` em commit alheio: registra
(e o próximo commit usa a identidade certa).

## E-047 — Gate que depende do PATH de quem chama não é gate

**Data.** 2026-12-09, P-11, commit `7f6362d`.

**O erro.** O verificador de fontes do banco `Erdos-Resolvidos` foi entregue com
`TOTAL 32 · OK 32 · EXIT=0` no relatório do OpenCode. A mesma execução, no ambiente do
gestor, deu `OK 29 · ERRO 3 · EXIT=1`: as três URLs da Springer caíam em "desafio
anti-bot" e o fallback `curl` morria com `WinError 5 — Acesso negado`.

**A causa.** `shutil.which("curl")` resolvia para um `curl.EXE` dentro do pacote MSIX do
Hermes (`...\WindowsApps\...\app-payload\...`), que o Windows recusa executar fora do
pacote. No ambiente do executor o `oc-brief.ps1` reescreve o `PATH` (põe o Git for Windows
na frente), então lá o `curl` funcionava. O aceite era reprodutível só para quem tinha
aquele `PATH`.

**Lição.** Um gate precisa passar no ambiente **de quem audita**, com o comando literal do
brief — não no ambiente em que o executor o rodou. Ferramenta de medição não deve depender
de resolução implícita no `PATH`: escolher binário por lista de candidatos, testar cada um,
e descartar caminhos sob `\WindowsApps\` e `app-payload`. Quando o número do relatório
diverge do meu, a diferença quase sempre é ambiente, não conteúdo — e é o conteúdo que
está em jogo.

## E-048 — Predição construída sobre limiar que uma fase posterior já tinha derrubado

**Data.** 2026-12-09, P-11, brief T-P11-003.

**O erro.** Escrevi no brief do ataque: "na região `u ≥ 4κ`, o termo de pares responde por
mais de 50% do déficit". O executor mediu os dados: máximo `u/κ = 2,5` e `L/κ = 2,0` nos 50
violadores — a região **não existe**. Eu tinha lido o limiar `L ≲ 4κ` na P54 e ignorado que
a P55 moveu a fronteira para `L ≈ (2,5κ, 3κ]`. A predição seria inavaliável, e um executor
menos cuidadoso teria "entregado 0/50" como se fosse resultado.

**A causa.** O `HANDOFF.md` §1 acumula correções de fases sucessivas (`P54 → P55 → P56`) e eu
citei a primeira versão do limiar, não a vigente. Li a seção como texto corrido, não como
histórico com substituições.

**Lição.** Antes de escrever uma predição numérica sobre o 711, conferir o **número na fonte
mais recente** que o menciona — e, quando houver sequência de fases sobre o mesmo parâmetro,
citar a última. Predição que depende de região inexistente não é teste, é ruído. O gate de
plano do executor pegou; num próximo ciclo, quem tem de pegar sou eu.

## E-049 — Citação fabricada passou pelo dossiê de pesquisa e só caiu na verificação

**Data.** 2026-12-09, P-11, banco `Erdos-Resolvidos`.

**O erro.** Um subagente entregou, no dossiê do hexágono vazio, a citação
"Gerken's proof methodically considers 57 cases but obtains H(6) ≤ N(9)" atribuída a um survey.
O trecho **não existe** na página citada. A verificação automática (HTTP 200 + substring)
reprovou; o número foi descartado e a ficha registra o descarte.

**A causa.** Dossiê de subagente é hipótese, não fonte. O texto era plausível e vinha no
formato certo, com URL real e ideia correta — só a citação era inventada.

**Lição.** Nenhuma citação entra em brief sem passar pelo verificador mecânico. E o brief deve
dizer, na própria ficha, quando um número foi **descartado** por falta de fonte: isso é
informação, não vergonha.

## E-050 — Mediana de 64 anos era viés de seleção da primeira amostra

**Data.** 2026-12-09, P-11, `Erdos-Resolvidos/MATRIZ.md`.

**O erro.** Reportei "mediana de 64 anos entre a pergunta e a solução" com 11 casos — todos
conjecturas de longa resistência. Ao acrescentar 18 casos (que incluíam teoremas clássicos
demonstrados na época: EGZ com 0 anos, Erdős–Szekeres 1935 com 2, Erdős–Pósa com 4), a mediana
do conjunto caiu para **38**. O número antigo estava fiel à amostra e mentia sobre o fenômeno.

**A causa.** Amostra escolhida por um critério (casos difíceis) e estatística apresentada como
se fosse do universo.

**Lição.** Antes de publicar uma estatística, declarar **qual população** ela descreve. Aqui a
população certa é "casos de longa resistência": 22 casos, mediana 52. Os 7 resolvidos de
imediato são outra população (mediana 5) e não devem ser somados a ela.

## E-051 — Contagem escrita à mão no brief (38) contradizia o bloco real (41)

**Data.** 2026-12-09, P-11, brief T-P11-002b.

**O erro.** Escrevi "38 citações verificadas" em dois lugares e colei **41** objetos no bloco
`fontes.json` do mesmo brief. O gate pedia `32 + 41 = 73`. O executor viu a contradição antes
de executar e perguntou; na dúvida, teria feito 70 ou 73 ao acaso.

**A causa.** Número digitado de cabeça em vez de contado no artefato.

**Lição.** Contagem nunca se escreve: conta-se no arquivo e cola-se o resultado. Se o brief tem
bloco de dados, o gate deve derivar do bloco, não de um número redigido à parte.

## E-052 — Brief definiu um objeto que já existia no repo, com convenção diferente

**Data.** 2026-12-09, P-11, brief T-P11-003.

**O erro.** Defini `G(S)` como "maior janela ancorada em `m`". O `core711.G_de_S` calcula o
**máximo global** sobre todos os `m`. As três implementações novas concordaram entre si, mas 3
dos 50 registros diferem entre as convenções (`13681 < 14111`, etc.). O executor flagrou.

**A causa.** Não li a assinatura da função existente antes de escrever a definição no brief.

**Lição.** Se o brief define um objeto que já existe no repo, **copie a definição do código** e
diga de onde veio. Convenção divergente não quebra o cálculo — quebra a comparação, que é o
que se queria medir.

## E-053 — Fórmula de contagem em janela deslocada, escrita sem o deslocamento

**Data.** 2026-12-09, P-11, brief T-P11-005.

**O erro.** Escrevi `|A_d ∩ A_e| = ⌊H/lcm(d,e)⌋` para a interseção dos múltiplos numa janela
`(m, m+H]`. A fórmula só vale se `lcm | m`. O certo é
`⌊(m+H)/l⌋ − ⌊m/l⌋`. Nos 50 violadores, a fórmula errada dava **0 em 15 registros** com
`P > 0` e subcontava 58–95% nos outros. A predição do P61 teria sido "refutada" por artefato
de contagem, e eu teria acreditado — era uma refutação limpa, com número e tudo.

**A causa.** Contei múltiplos num intervalo esquecendo que o intervalo não começa em zero. O
`core711` já fazia certo; eu não conferi contra ele antes de escrever a predição.

**Lição.** Toda contagem de conjunto periódico numa janela carrega o **offset**: conte
`F(b) − F(a)`, nunca `F(b−a)`. Antes de publicar uma predição numérica, calcule a fórmula
também pelo código existente e compare em um caso com `m` ímpar — se divergir, a fórmula é
que está errada. Uma refutação obtida com fórmula errada é pior que nenhum resultado: vira
crença registrada.

## E-054 — Instalar Lean nesta máquina: `elan` + o mesmo stub de `git` da E-047

**Data.** 2026-12-09, P-11, ambiente do Marlon (Windows 11).

**Dois tropeços, ambos de ambiente, ambos resolvidos:**

1. `elan-init.exe -y` baixou 3,3 GB do toolchain `lean4:v4.35.0-rc4` para
   `...\toolchains\leanprover--lean4---v4.35.tmp` e falhou no rename final com
   `Acesso negado (os error 5)`. O download estava **íntegro**; bastou
   `mv leanprover--lean4---v4.35.tmp leanprover--lean4---v4.35.0-rc4`. Não baixar de novo.
2. `lake build` falhou com `failed to execute 'git': acesso negado (error code: 5)` — o mesmo
   stub MSIX da E-047, agora atingindo o `git` que o Lake chama para materializar o Mathlib.
   Solução: `PATH="/c/Program Files/Git/cmd:/c/Users/Marlon/.elan/bin:$PATH"` **antes** de
   qualquer `lake`.

**Lição.** Nesta máquina, todo binário que chama outro binário (PowerShell→opencode,
Lake→git, script→curl) herda o PATH com os stubs do Hermes. Regra geral: prefixar o PATH com
`C:\Program Files\Git\cmd` e `C:\Users\Marlon\.elan\bin` em qualquer sessão que rode
build, teste ou verificação. E `Acesso negado` em rename/execução quase sempre é isso — não é
permissão de usuário nem antivírus.

## E-055 — Dois escritores no mesmo repo: commit revertado no meio do ciclo

**Data.** 2026-12-09 23h, repo `Site TechFinder Servicos`.

**O que aconteceu.** Enquanto eu briefava a política de privacidade do FileFuse, outro
escritor estava ativo no mesmo repo:

| Hora | Commit | O que é |
|---|---|---|
| 23:19 | `9d1db87` | página de privacidade criada com CSS próprio, links, sitemap, `email.js` |
| 23:25 | `9d75a9e` | o **meu** ciclo: mesma página, sem CSS novo, usando as classes do site |
| 23:26 | `9e0f9bb` | **revert** do meu commit, restaurando a versão anterior |
| 23:28 | — | novo run do outro escritor (feature de feedback, `feedback.js`) |

Os três commits têm o mesmo autor (`Marlon Rebello Viana`), porque é a identidade configurada
no repo — **não dá para separar quem escreveu pelo `git log`**. O sinal de colisão foi outro:
`git status` com alteração não commitada de um recurso (`feedback.js`) que nenhum brief meu
pediu, e um revert de um commit meu.

**Agravante.** A página **no ar** (`/FileFuse/privacidade/`) cita Supabase, Telegram e
WhatsApp — integrações que não aparecem em nenhuma fonte do projeto. Ou seja: há uma política
de privacidade publicada afirmando fluxo de dados que eu não consigo verificar. Isso é
exatamente o que a regra 2 do `AGENTS.md` proíbe.

**Lição.** Antes de briefar em repo que não é só meu, medir três coisas: (a) `git log -3
--format` com autor **e minuto**, (b) `git status` — se houver arquivo alterado que o meu
brief não pede, **há outro escritor**, (c) se existir página no ar, `curl` nela antes de
planejar, porque o que está publicado pode não ser o que está no repo. Dois escritores no
mesmo repo não se resolvem com rebase: resolve-se parando e perguntando de quem é a vez.

## E-056 — Predição que se deduz da definição não testa nada

**Data.** 2026-12-09/10, P-11, briefs T-P11-007 e T-P11-008.

**Duas vezes na mesma noite:**

1. **P62:** previ "`S_2 < U` em ≥45 dos 50". Mas `S_2 ≤ U` é a desigualdade de **Bonferroni** —
   vale sempre, para qualquer conjunto. A predição não podia falhar; mediria zero.
2. **P63:** previ "nos esparsos, `T2 > T1−q`". No regime esparso `U = T1−T2` por identidade,
   logo violar **é** `T2 > T1−q`. Era a definição de violador reescrita, não uma conjectura.

**Como soa na hora:** as duas pareciam específicas, com número e limiar. É o formato de uma
predição; não o conteúdo.

**A causa.** Escrevi a predição a partir do mecanismo que eu esperava confirmar, sem perguntar
"existe mundo em que isso dê falso?". Se a resposta é "não, por construção", não é predição.

**Lição.** Antes de declarar uma predição, tentar refutá-la **no papel**: se ela sai de uma
identidade já estabelecida (Bonferroni, inclusão-exclusão, definição de violador), é teorema, não
predição — e não entra no brief. O teste rápido: *qual número medido faria essa frase ficar
falsa?* Se não houver nenhum, reescrever. A segunda versão do P63 (`R/D ≥ 0,15` nos densos) é
uma predição de verdade: podia dar 0,02 e derrubar a leitura.


---

## E-057 — Brief que manda `git add X && git commit` commita o índice inteiro, inclusive o de outra sessão

**Data.** 2026-12-14, T-054 (transversal), brief `2026-12-14-t054-emoji-titulos-sessoes.md`.

**O que aconteceu.** O brief mandava `git add scripts/sessao-emoji.py` e depois
`git commit -m ...`. Havia 6 arquivos *staged* por outra sessão (Gerente) no índice
compartilhado. O `git commit` sem caminho levou todos: o commit `b109184` (`OPENCODE-T054`)
aparece no `git log` com `Definições Oficiais Manuais/` (3 arquivos), um brief do P-07 e dois
`cache/*.md` que o executor nunca tocou. Nada se perdeu — o conteúdo está lá — mas a autoria e
o agrupamento ficaram errados, e a sessão do Gerente perdeu o ponto de retorno do próprio texto.

**Por que o meu brief errou.** `git add <caminho>` prepara o caminho; `git commit` sem `--`
ou `--only` publica **todo** o índice. O brief descrevia dois comandos certos e uma ligação
errada entre eles.

**Lição.** Em workspace com vários escritores, o commit do executor tem que nomear os caminhos
na hora de commitar:

```sh
git -c user.name="OPENCODE-TXX" -c user.email="txx@2gestor.local" commit --only -m "..." -- <caminhos>
```

`--only` (ou `git commit <caminhos>`) ignora o resto do índice. E o aceite do brief pede um
`git show --stat HEAD` provando que o commit tem **só** os arquivos do escopo — um número
esperado de arquivos, não uma frase. `commit-agent.sh` já faz isso por construção (índice
temporário); o buraco é o brief que manda o executor commitar fora do wrapper. Não reescrever
história alheia para consertar: registra o desvio e segue.


---

## E-058 · Caderno de projeto na pasta dos gestores vira bagunça (2026-12-14)

**O que aconteceu:** `2-Gestor/DOCS/` guardava **11 cadernos de projeto** (P-01 a
P-13, ~550 KB), sendo que cada um já tinha repositório próprio. O caderno do
FileFuse chegou a ser escrito por um gestor que não era o dono do site.

**Por que dói:** quem assume um projeto precisa ler a pasta compartilhada inteira
para achar a regra do seu; e esta pasta cresce com o conteúdo de todos os
projetos somados. Foi o que o Marlon chamou de bagunça e gasto de token.

**Regra (em `07-GESTORES.md`, seção "Onde mora cada coisa"):** aqui só o que serve
a **qualquer** gestor. Regra de projeto mora no `DOCS/` do repositório do projeto.
Teste de uma linha: *"se este projeto morrer amanhã, este texto continua útil para
outro gestor?"*

**Brief não é regra.** `briefs/` fica aqui porque é o canal de execução; o que
sobrevive à entrega é copiado para o `DOCS/` do projeto.

---

## E-059 · Retenção de dado não é prazo de validade do agendamento (2026-12-14)

**O que aconteceu:** ao ler "linha com mais de 365 dias é apagada", o Marlon
entendeu que **o cron job expira em um ano**. São coisas sem relação: a regra de
365 dias apaga *registros antigos do banco de feedback*; o agendador do cPanel não
tem prazo e roda até ser removido.

**Por que dói:** decisão de infraestrutura tomada com a premissa errada.

**Regra:** ao comunicar retenção, dizer o que é apagado e o que **não** é, na mesma
frase. "Retenção de 365 dias nas linhas de feedback; o agendamento não tem prazo."

---

## E-060 · Token anunciado não é token gravado (2026-12-14)

**O que aconteceu:** o Marlon criou o token de API do cPanel e disse que o colocou
no `.env`. O arquivo não tinha a chave — a inserção não chegou ao disco (ou foi
para outro arquivo). Sem verificar, o próximo passo seria uma chamada falhando por
motivo obscuro.

**Regra:** antes de usar credencial nova, **provar que ela existe no arquivo**
(`grep -c '^TF_CPANEL_TOKEN=' .env`), sem imprimir o valor. Se não estiver, dizer
ao Marlon onde procurou e pedir que confirme o salvamento — não tentar adivinhar.

---

## E-061 · Arquivo em cache com `max-age` de um ano não expira sozinho (2026-12-14)

**O que aconteceu:** dois arquivos apagados do servidor continuavam respondendo
`200` com `cf-cache-status: HIT`, `max-age=31536000` e um deles `immutable`.
Conclusão errada possível: "com o tempo sai do ar". Não sai — a borda serve a
cópia por um ano.

**Regra:** cache de borda só se resolve com **purge**, e purge é ação de quem tem
a conta da CDN. Se a conta é do provedor (HostGator), o caminho é o painel dele ou
ticket; não prometer que "vai passar". Conferir sempre com `?cb=<algo>`: se a URL
com parâmetro dá `404` e a sem parâmetro dá `200`, o problema é só cache.

---

## E-062 · Brief com diagnóstico pela metade manda o executor consertar a coisa errada (2026-12-14)

**O que aconteceu:** a aba lateral continuava branca e eu briefei trocar o token
`--sg-panel`. O executor fez exatamente o que o brief pedia — e a aba continuou
branca, porque ela usava **outro** token (`--sg-ink`), que também era a cor do texto
do painel. Consertar um quebraria o outro. Pior: escurecer o widget globalmente
quebrou a página Pathway, que é clara de propósito (título em 1,08:1), e o executor
teve que descobrir isso sozinho.

**Regra:** antes de briefar correção de cor, medir o valor computado no navegador
(`getComputedStyle`) e listar **todos** os usos do token. Brief que descreve o
sintoma precisa nomear a propriedade real; quando o token serve a dois papéis, o
conserto é separar os tokens, não escurecer um. E todo tema novo pede uma varredura
das páginas que têm paleta própria (Pathway) antes de publicar.

---

## E-063 — Commit fora da fila em repo compartilhado vira F2 grave (2026-12-21)

**O que aconteceu:** o gestor do P-13 executou ordem direta do DEV via MegaMan
(T-P13-012) sem `order_id` do despachante e gravou 3 commits no `2-Gestor`
(`9a84889`, `92e0bbc`, `75bbb53`) com trailer `Ordem: sem order_id (ordem direta
do DEV via MegaMan, 2026-12-21)`. Os commits caíram no intervalo `fa05eba..4161744`
da ordem IF-20261221-002 (repo compartilhado); o fiscal apontou 3 F2 graves e
pausou a fila IF (veredito seq 12), retomada depois pela ordem IF-20261221-003.

**Por que dói:** o trailer `sem order_id` não exime no fiscal; o intervalo do
despacho de outra ordem captura commits alheios no mesmo repo e pausa a fila do
projeto; a autorização direta do DEV não substitui o `order_id` da fila.

**Regra:** em repo compartilhado, só commitar com trailer `Ordem: <order_id>` de
ordem registrada e despachada, ou com `excecao`/`precedente` prévio registrado pelo
Gerente via despachante. Ordem direta do DEV via MegaMan precisa ser registrada no
despachante antes do primeiro commit. Nunca usar `sem order_id` como trailer em repo
compartilhado.

## E-064 — Brief registrado depois do primeiro commit vira F3 leve (2026-12-22)

**O que aconteceu:** na ordem IF-20261221-007 (CertificadoEmLote, P-04), o evento `brief` foi
registrado em `2026-12-22T03:12:17Z` (seq 50) depois do primeiro commit do intervalo
(`2026-12-22T03:00:53Z`, `ebbff93`, fichas do Gerente em `DOCS/07-GESTORES.md` e
`DOCS/02-PROJETOS.md`) e depois do plano do Gestor no caderno (`32a958b`, `2026-12-22T03:10:07Z`).
O fechamento (veredito seq 53) apontou F3 leve, `pausa=false`.

**Por que dói:** o Fiscal mede o primeiro commit de todo commit em `base..HEAD` dos repos do
despacho; qualquer commit antes do evento `brief` — ficha, caderno, execução — é F3; reincidência
no mesmo projeto escala para grave e pausa a fila.

**Regra:** em todo repo do despacho, nenhum commit da ordem sai antes do evento `brief`
registrado no despachante. O Gestor escreve o brief (`briefs/AAAA-MM-DD-*.md`) e registra o
evento (`despachante.py brief --order <order_id> --arquivo <caminho> --ator gestor`) antes de
commitar o plano/resultado no caderno; o Gerente só commita fichas depois do evento. Depois de
registrado, o brief não se edita (F7). Correção enfileirada para quem faltou; sem pausa.

## E-065 — Porta padrão de serviço local fixada no brief sem conferir uso (2026-12-22)

**O que aconteceu:** na ordem IF-20261222-003 (P-16 MacroHard Todo) o brief do Gerente fixou
`127.0.0.1:8787` para o servidor WebDAV local e `tailscale serve :8445 → 8787` sem conferir a
porta; 8787 já era do PainelHermes (P-05, PID 23088, `PainelHermes/1.0`, 501 a PROPFIND). O
OpenCode cumpriu o brief e reportou o bloqueio; `test_webdav_server.py` 19/19 e `e2e` 28/28 em
portas isoladas (8799/8446) passaram, mas a prova viva nas URLs oficiais falhou. Correção
enfileirada na IF-20261222-004 (porta padrão 8789, sonda pós-instalação, saída 3 em bind ocupado).

**Por que dói:** o brief é contrato — o executor não corrige por conta própria; a ordem fecha
parcial e o retrabalho consome uma ordem nova; serviço local com porta fixa sem checagem colide
com outros serviços da máquina (PainelHermes/Vigia/Tailscale já usam 8443/8444/8787/8788).

**Regra:** antes de fixar porta/hostname/URL de serviço local no brief, medir o uso
(`netstat -ano | findstr :<porta>`, `tailscale serve status`) e escolher porta livre; o
instalador sonda o serviço após subir (espera `401`) e registra aviso quando a porta está
ocupada; o servidor sai com código 3 e log quando o bind falha.

## E-066 — Push antes do `fechar --order`: o Fiscal mede F11 na hora do fechamento (2026-12-22)

**O que aconteceu:** na ordem IF-20261222-005 (P-09, T-P09-012) o Gerente fez os commits
das fichas (`c93dfd8`) e do relato (`bf55ffe`) no `2-Gestor` e rodou
`despachante.py fechar --order IF-20261222-005` sem `push` ainda; o `fechar` dispara
`fiscal.py auditar` na hora e o veredito seq 80 saiu **leve F11**: "repo
C:\MarlonScripts\2-Gestor com 2 commit(s) local(is) a frente de origin/master sem
falha_push para IF-20261222-005". Sem pausa (`pausa=false`). O push foi feito logo depois
(`f1a8507..bf55ffe`, `origin/master` = master) e regularizou o trabalho.

**Por que dói:** a regra é `push` assim que o commit fica pronto; o Fiscal lê o estado dos
repos no instante do fechamento e registra F11 sem esperar; reincidência da mesma checagem
leve no mesmo projeto escala para grave (pausa).

**Regra:** antes de rodar `fechar --order`, fazer `push` de todos os repos com remoto
tocados pela ordem (execução e fichas/relato) e conferir
`git rev-list --left-right --count origin/master...master` = `0 0`; só então fechar. Se o
push falhar, registrar `falha-push` antes do fechamento (o Fiscal desconta falha relatada).
## E-067 — Execução paralela da mesma ordem: o detach da retomada duplicou o escritor (2026-12-22)

**O que aconteceu:** na ordem IF-20261222-008 (P-16 WebDAV HostGator) a primeira execução do OpenCode foi morta pelo timeout de 900 s do wrapper (`oc-brief`, exit 124) sem commit, deixando o pacote PHP em `local/macrohard-dav/` sem versionar. O Gerente registrou brief de retomada e relançou com `-Detach -TimeoutSec 3300`. Durante a retomada, porém, o processo original **continuou rodando** (o wrapper morto não matou o `opencode run` filho), e duas instâncias do mesmo brief trabalharam em paralelo no mesmo repo: uma commitou e pushou `5675352` enquanto a outra era a sessão que o Gerente acompanhava; esta última detectou a alteração concorrente, verificou o commit alheio e terminou revalidando o servidor, commitando `1f03dbc`. Sem perda de trabalho, mas com risco real de sobrescrita e relato duplicado.

**Por que dói:** dois escritores no mesmo repo quebram a regra "um projeto, um gestor, um escritor"; o relato do executor vira ambíguo (quem mediu o quê) e um `git add` amplo ou um rewrite poderia ter apagado a entrega do outro. O timeout do wrapper é do wrapper: o processo `opencode run` pode sobreviver a ele.

**Regra:** antes de relançar um brief (retomada), confirmar que não há `opencode run`/`opencode-cli` vivo para o mesmo diretório (`Get-CimInstance Win32_Process | Where CommandLine -match 'opencode'`); se houver, matar a árvore ou esperar. Tratar o exit 124 como "wrapper morreu", não como "execução acabou", conferindo `git log`/`git status` do repo antes de decidir. No relato, se houver commit concorrente, medir de novo na fonte em vez de confiar no relato da outra instância.
## E-068 — Segundo evento `brief` em retomada dispara F3 mesmo sem commit antes do primeiro (2026-12-22)

**O que aconteceu:** na ordem IF-20261222-008 (P-16 WebDAV HostGator) a primeira execução do OpenCode foi morta pelo timeout do wrapper sem commit. Para retomar, o Gerente escreveu um segundo brief (`...-retomada.md`) e registrou o evento `brief` às 15:36:36Z. O brief original já tinha sido commitado (`1cf4cc0`, 15:17:30Z). No fechamento o Fiscal apontou **F3 leve**: "brief de IF-20261222-008 registrado em 2026-12-22T15:36:36Z depois do primeiro commit (2026-12-22T15:17:30Z)" (veredito seq 102, pausa=false).

**Por que dói:** o Fiscal compara o evento `brief` mais recente da ordem com o primeiro commit da ordem; um segundo brief de retomada parece "brief depois do commit" mesmo quando o primeiro brief foi correto. Reincidência da mesma checagem leve no mesmo projeto escala para grave (pausa).

**Regra:** se uma execução morrer sem commit e precisar de retomada, **não registre um segundo evento `brief`** depois que já existe commit da ordem: registre a retomada no relato (e no log do executor) e siga com o brief original; se o brief original estiver errado (F7/F3 de verdade), feche a ordem com relato honesto e abra uma ordem de correção com brief próprio. Antes de relançar um brief, confira `git log` do repo e o último evento `brief` da ordem no JSONL.

## E-070 — Commit de outra ordem em repo compartilhado com ordem aberta gera F2 nela (2026-12-23)

**O que aconteceu:** na ordem IF-20261223-002 (subpagina privada do Industries Flow no Painel do
Tech Finder), o brief foi commitado em `2-Gestor` (`51fb925`, trailer `Ordem: IF-20261223-002`)
depois do despacho da IF-20261223-003 (P-16, base `30e4b2c`). O veredito seq 122 da IF-003
apontou **F2 grave** (commit `51fb925`, de outra ordem ainda sem `fechamento`) e **F5 leve**
(`relato` da IF-003 ainda não registrado), pausando P-16. O P-16 registrou `excecao` (seq 123) e
o novo veredito seq 126 saiu `sem_achado`; em 05:42Z o `status --projeto P-16` ainda mostrava
`pausa: true` (a retomada depende de `retomar`).

**Por que dói:** o escopo por ordem do Fiscal (IF-20261223-001) só cobre commit de outra ordem
quando a cadeia dela está completa (trailer + ordem + fechamento + veredito). Enquanto a ordem
nova está aberta, o commit dela no `base..HEAD` de outra ordem aberta vira F2 dessa outra; em
repo compartilhado (`2-Gestor`), duas ordens abertas colidem mesmo com brief registrado antes do
commit.

**Regra:** antes de commitar em repo compartilhado, conferir no `despachante.py status` se há
outra ordem aberta com base anterior no mesmo repo; se houver, tratar o cruzamento como
estrutural (exceção/precedente do projeto afetado, com o commit citado, em vez de pausa) e
relatar ao MegaMan com o plano de retomada do projeto pausado. A ordem nova não deve atrasar o
`fechar` por causa disso; o registro próprio de erro fica no relato da ordem que causou o
cruzamento.

**Ocorrência (IF-20261223-017, 2026-12-23):** o cruzamento repetiu. A IF-20261223-018 (P-16)
registrou/despachou/commitou `293bc78` em `2-Gestor` às 22:17 enquanto a IF-20261223-017 (IF)
estava aberta; o `fechar` da 017 voltou seq 253 `grave`/`pausa=true` com 1 F2 (commit da 018
com trailer, ordem sem `fechamento`). Procedimento usado (sem editar histórico, sem fechar a
ordem alheia): `excecao --regra F2 --escopo IF-20261223-017` (seq 254) → `retomar --projeto IF`
(seq 255) → `fiscal.py auditar --order IF-20261223-017` → seq 257 `sem_achado`, `pausa=false`,
`excecoes_aplicadas` com o F2. Confirma que o cruzamento ocorre mesmo com brief registrado antes
do commit enquanto a outra ordem não tem `fechamento`; a ordem que fecha não atrasa o `fechar`
por isso (exceção + reauditoria) e a ordem de origem fecha normal — com a cadeia da 017 completa
(ordem/despacho/brief/relato/fechamento/vereditos), os commits dela saem `fora_de_escopo` no
veredito da 018.

## E-069 — Ordem longeva audita commits de outras ordens e leva F2 em massa (2026-12-22)

**O que aconteceu:** a ordem IF-20261222-001 (otimizacao do fluxo) ficou aberta ~20 h. Nesse tempo as ordens IF-20261222-002..008 foram registradas, despachadas e fechadas nos mesmos tres repos (2.1, 2-Gestor, 2.3). No fechamento da IF-20261222-001 o Fiscal mediu `base..HEAD` de cada repo despachado e apontou **41 F2 grave** ("trailer Ordem: divergente") por commits que pertencem as outras ordens, mais 1 F11 leve do commit do relato ainda nao enviado. Veredito seq 106: grave, pausa=true.

**Por que doi:** o achado e falso positivo estrutural: a cadeia da ordem longeva estava correta (brief seq 56, relato registrado), mas o intervalo do despacho inclui trabalho alheio legitimo. Pausa a fila por um erro que nao e da ordem; e o mesmo padrao tende a repetir em toda ordem que atravesse varias outras.

**Regra:** ordem longeva fecha com o F2 em massa tratado como estrutural: relatar os commits alheios com o order_id de origem de cada um, retomar citando a instrucao do DEV (quebra apontada nao pausa; correcao enfileirada) e registrar este aprendizado. Correcao definitiva e do Fiscal: escopo por ordem (filtrar commits pelo despacho/trailer da ordem, ou intervalo despacho..fechamento) — proposta ao MegaMan, nao executada nesta ordem.

**Correção aplicada (IF-20261223-001):** o Fiscal implementou **escopo por ordem** em `2.3 - Fiscal/scripts/fiscal.py` (`auditar`). Um commit de outra ordem que cai no intervalo `base..HEAD` da ordem auditada só deixa de ser F2 se a cadeia daquela ordem estiver completa no log: trailer `Ordem:` próprio + evento `ordem` (registro) + evento `fechamento` + evento `veredito` com `order_id` daquela ordem. Coberto, o commit vai para a lista `fora_de_escopo` do evento `veredito` e para a seção "Fora de escopo (cobertos por veredito próprio)" do relatório `.md`, com `order_id_origem`, `veredito_seq`, `veredito_ts` e `veredito_gravidade`. Continuam apontando como F2 grave: trailer de ordem não registrada, ordem sem fechamento e ordem fechada sem veredito; commit sem trailer continua `CADEIA-TRAILER` (leve). O critério é a cadeia (trailer + fechamento + veredito), não data ou intervalo de despacho.

## E-071 — Prefixo emoji no título quebra o pareamento Microsoft To Do → MacroHard (2026-12-23)

**O que aconteceu:** no pareamento (IF-20261223-004, P-16), o primeiro critério de identidade (lista + título normalizado) apontou **5 tarefas faltantes** na lista `👨‍🏫 Distrito 48B POR6` do Microsoft To Do. Na verdade elas já existiam no MacroHard: a IF-20261223-003 criou cópias com emoji prefixado (`⏱️ Defina começo e fim da prática`, `✏️ Corrija durante a prática`, `🎯 Prática SOMENTE...`, `✝️ em nome de Jesus Crsito...`, `📢 INFORMAR:`) enquanto o original do Microsoft não tem o prefixo. O critério estrito dava 5 faltantes; o critério lista + título **sem o prefixo emoji** deu 0 faltantes e 5 re-títulos.

**Por que dói:** criar as 5 "faltantes" teria duplicado tarefas reais; e o título com emoji a mais quebra qualquer pareamento futuro (o `sourceId` só existe nas tarefas que vieram do sync do app, não nas criadas pelo CLI `todo`).

**Regra:** ao parear duas bases de tarefas, o critério de identidade é lista + título normalizado **com fallback de prefixo emoji removido**, e antes de criar qualquer coisa confira também as concluídas (tarefa aberta num lado e concluída no outro é divergência, não faltante). Preserve o título original do Microsoft; se a tarefa do MacroHard tiver emoji a mais e o original não, retitule o MacroHard para o título do Microsoft e guarde o original em nota. Onde o Microsoft é a fonte, nunca acrescente emoji ao título.

## E-072 — Leitura parcial de 38 listas pareou só parte das tarefas e concluiu "faltantes = 0" (2026-12-23)

**O que aconteceu:** a IF-20261223-004 pareou o Microsoft To Do com o MacroHard a partir de uma leitura de **38 listas / 369 abertas** e concluiu "faltantes = 0". A ordem que a abriu já avisava que a leitura conhecida é de **~65 listas** e que uma leitura bem menor está incompleta. Medido na correção (IF-20261223-005): `/me/todo/lists` devolve 38 (1 página), mas **`/me/todo/lists/delta` devolve 65** (2 páginas, `truncated=False`, 27 listas a mais, incluindo `🛒Lista de compras (atual)`). A leitura completa tem **678 tarefas abertas e 319 concluídas** — não 369. As 28 listas que faltavam não têm par no MacroHard e somam **309 tarefas abertas** que ficaram fora do pareamento. O relatorio da IF-20261223-004 registrou como "não reproduzido" o "~65 listas" em vez de tratar a diferença como bloqueio.

**Por que dói:** o veredito do fiscal (seq 147) deu `sem_achado` e o caderno do projeto afirmou pareamento completo a partir de uma leitura parcial; 309 tarefas reais ficaram sem par e a conclusão "0 faltantes" era falsa no conjunto todo. Paginar o endpoint simples não resolve: o conjunto já vem incompleto (o próprio `todo_core.list_todo_lists` usa esse endpoint, então o app do P-08 herdou o mesmo limite).

**Regra:** para enumerar listas do Microsoft To Do use **`/me/todo/lists/delta`** (paginado até o fim), nunca só `/me/todo/lists`. Antes de concluir qualquer ausência ou pareamento completo, **confira o total obtido contra o conhecido** (~65 listas aqui); se der bem menos, pare e relate o bloqueio com evidência em vez de parear. O total de listas/tarefas medido fica no relato com o endpoint usado, e o número antigo não pode ser reafirmado como completo depois de uma leitura maior existir.


## E-073 — Estado do Painel parado e aviso de pausa antigo (2026-12-23)

**O que aconteceu:** o Painel Industries Flow recebeu o estado uma unica vez (IF-20261223-002) e a pagina ficou parada desde entao, mostrando aviso de dados desatualizados e um "Fluxo em pausa" do veredito seq 122 (P-16) que ja tinha sido resolvido (status atual: pausa false). O envio era manual e ninguem o repetia.

**Por que doi:** a pagina privada passa a mentir por omissao: mostra pausa que nao existe e esconde a fila real; quem olha o painel decide com dado velho.

**Regra:** estado exibido a humano nao pode depender de envio manual unico. Quem publica estado publica por script deterministico agendado (heartbeat), refletindo a fonte viva (status do despachante), sem recalcular pausa a partir de veredito antigo. Correcao aplicada na IF-20261223-011 (P-04): scripts/sincronizar_fila_estado.py + tarefa agendada IndustriesFlow-SyncEstadoPainel a cada 5 min.

## E-074 — Relato re-registrado no mesmo arquivo deixa o evento antigo com sha vencido (F5 leve em ordem legada) (2026-12-23)

**O que aconteceu:** o fechamento da ordem legada IF-20261221-001 (Fase 0) deu veredito seq 274 `leve` com 1 achado F5: o evento `relato` **seq 5** (21/12) registrou o arquivo `2026-12-21-if-20261221-001-fiscal-relatorio.md` com sha `d8da2de0…`; o arquivo foi editado (correcao da contagem de relatorios) e re-registrado no **seq 6** com sha `f72a70db…`. O F5 confere o sha de CADA evento `relato` contra o arquivo atual — o seq 5 fica divergente para sempre, mesmo com o seq 6 correto.

**Por que doi:** F5 e leve, mas o achado aparece no fechamento de uma ordem antiga sem ninguem ter errado agora; e o Fiscal aplica reincidencia por projeto — o proximo F5 leve em `IF` vira grave/pausa.

**Regra:** arquivo de relato registrado nao se edita: correcao vai em arquivo NOVO com evento `relato` novo, deixando o antigo intacto com o sha registrado (o mesmo vale para brief, F7). Em ordem legada, o achado historico sai no adendo com a origem medida, sem excecao inventada.

## E-075 — Cron dispara duas sessoes para a mesma ordem quando o despacho passa de um tick (2026-12-24)

**O que aconteceu:** na IF-20261224-004 o `cron-disparar.py` gravou `disparo` para o mesmo `order_id` duas vezes em `2-Gestor/logs` -> `hermes cron/output/estado-disparo.jsonl`: `02:15:33-03:00` (pid 10020) e `02:30:33-03:00` (pid 30420, 15 min depois). A guarda de duplicacao do cron so olha `em_execucao` do despachante, e a primeira sessao so chamou `despachar` as `02:33:55-03:00` (18 min apos nascer): no tick das 02:30 o projeto ainda parecia livre e o cron abriu uma segunda sessao de gestor para a mesma ordem. As duas rodaram em paralelo; a primeira (10020) fez despacho, brief, `oc-brief`, relato e fechamento; a segunda (30420) viu `em_execucao` preenchido ao checar o status, ficou somente leitura e nao duplicou nada (sem segundo despacho, brief, relato ou fechamento). JSONL sem evento duplicado; veredito seq 318 `sem_achado`.

**Por que doi:** duas sessoes de gestor na mesma ordem quebram "um projeto, um gestor, um escritor": se as duas avancassem, haveria segundo evento `brief`/`relato` (F3/F5; em `IF`, F5 reincidente vira grave + pausa) e dois relatos/fechamentos para o mesmo `order_id`.

**Regra:** o `cron-disparar.py` deve pular o disparo quando o ultimo `disparo` do mesmo `order_id` ainda tem pid vivo (ou tem menos de ~30-60 min), registrando `skip: disparo-em-andamento <order_id> pid=<pid>`. Enquanto o fix nao existir, a sessao que chegar depois e vir `em_execucao` com a propria ordem nao duplica nada: segue a retomada sob o mesmo `order_id` e so age se a sessao dona morrer.

**Episodio da IF-20261224-006 (P-16, perfil `macrohard-p16`), 2026-12-24:** o mesmo defeito escalou para **9 disparos** da mesma ordem em `estado-disparo.jsonl` — 04:00:33, 04:15:33, 04:30:33, 04:45:33, 05:00:33, 05:15:33, 05:30:33, 05:45:33 e 06:00:33 — porque a ordem nunca teve `despacho` registrado (o gestor registrou 2 briefs e 1 relato sem chamar `despachar`), entao `em_execucao` ficava vazio em todos os ticks. A sessao das 04:00:52 fez o trabalho real (merge upstream v0.4.3-beta.2, commit `7d25f1f` `OPENCODE-WORKSPACE`); as de 05:15/05:30/05:45 so verificaram; a 9a (06:00:48) foi encerrada pelo MegaMan as 06:04:27. Contencao do MegaMan: `despacho` da 006 as 06:01:34 (`em_execucao`), fechamento as 06:04:39 (veredito seq 334 `sem_achado`). Correcao registrada como `IF-20261224-010` as 06:04:54 e despachada as 06:05:27.

**Regra nova (implementada na IF-20261224-010):** o `cron-disparar.py` mantem um **claim atomico por `order_id`** em `<HERMES_HOME>\cron\output\cron-disparo-claims\<order_id>.json` (default: `cron-disparo-claims` ao lado do `--log-arquivo`; `--claims-dir` sobrescreve), com `order_id`, `projeto`, `perfil`, `pid`, `ts` (`-03:00`, `timespec="seconds"`) e `ts_epoch`, gravado no **ato do disparo** (`os.open` com `O_CREAT|O_EXCL|O_WRONLY`, antes do `Popen`, com `pid: null`; depois do `pid` devolvido o arquivo e atualizado atomicamente via temporario + `os.replace`). O claim e checado depois das travas atuais (dia, `em_execucao`, pausa/rio, gate, escolha) e antes de disparar: se **ativo** (`agora - ts_epoch < --claim-ttl-min*60`, default 60 min, **ou** `pid` vivo via `OpenProcess`/`GetExitCodeProcess` no Windows ou `os.kill(pid, 0)` no POSIX), registra `skip: disparo-em-andamento <order_id> pid=<pid>` (exit 0) mesmo com `em_execucao` vazio; se **vencido e pid morto** (ou `pid` null), o claim stale e removido e o disparo pode ser retomado; se `disparar()` levantar `Erro`, o claim recem-criado e removido; `--dry-run` aplica a checagem mas nao cria, remove nem reescreve claim. Teste de tick duplo em `scripts\testes\test_cron_disparar.py` (`test_tick_duplo_segundo_pula`: 1a execucao `disparo ...` exit 2, 2a `skip: disparo-em-andamento ...` exit 0, 1 linha `disparo` no JSONL).

## E-076 — Helper de credencial do git aponta para pasta WindowsApps de versao antiga do Hermes depois da atualizacao (2026-12-24)

**O que aconteceu:** ao tentar o `git push` do adendo da IF-20261224-005 no `2-Gestor`, o push travou ate o timeout. O `~/.gitconfig` fixa `credential.helper` em `!"C:/Program Files/WindowsApps/NousResearchInc.HermesAgent_2026.7946.591.0_x64__sznbd6dv1j3v4/app/resources/agent-payload/tools/git-2.56.1+1-win32-x64/ucrt64/bin/git-credential-manager.exe"`; essa pasta desapareceu com a atualizacao do Hermes (agora `2026.8388...`/`2026.8478...`), entao o git falha com `No such file or directory` no helper ou cai no prompt de usuario e pendura (sem `GIT_TERMINAL_PROMPT=0`), ou `fatal: could not read Username`. O `2-Gestor/.env` (que o `scripts/push.sh` le para `GITHUB_PAT`) nao existe nesta instalacao, entao o `push.sh` sai com `erro: GITHUB_PAT nao definido`.

**Por que doi:** o repo fica com commit local a frente do `origin` (F11) e a sessao perde minutos esperando um push que nunca termina; `-c credential.helper="\"C:/...propriedade com espaco...\""` via git config tambem nao funciona porque o git trata o valor literalmente como `git credential-<valor>`.

**Regra:** quando o push falhar/travar assim, use o credential manager que existe no PATH do git atual, resetando a lista antes do helper:

```sh
GIT_TERMINAL_PROMPT=0 git -c credential.helper= -c credential.helper=manager push origin master
```

O credencial do GitHub do NMarlon ja esta no Windows Credential Manager (`git:https://github.com`), entao o `manager` resolve sozinho sem pedir PAT. Confira depois `git rev-parse HEAD origin/master` (iguais) e nunca imprima token/senha.

## E-077 — Pergunta objetiva do OpenCode ao gestor ficou sem resposta e o gestor assumiu o critério em silêncio (2026-12-24)

**O que aconteceu:** na IF-20261224-006 (P-16), a sessão `ses_d58eff770ffeKPEs0ryuHG7ID3` do OpenCode fez a pergunta objetiva ao gestor: Validar com GESTOR/NMarlon se `f369779` (caderno IF-20261224-006) é o HEAD aceito ou se o critério deve ser reescrito para `7d25f1f` + 1 commit de caderno. O gestor não respondeu à validação: assumiu `f369779` como HEAD e fechou a ordem. A investigação somente leitura IF-20261224-011, nas 10 ordens recentes, achou 4 pedidos objetivos do OpenCode ao gestor em 2 ordens, 3 respondidos e esse 1 "chutou". A pré-averiguação medida em 2026-12-24 21:05 BRT sobre `IF-20261224-006` (`python scripts/fiscal.py pre-averiguar --order IF-20261224-006 --json`) sai com exit 2 e exatamente 1 achado `PERGUNTA-OPENCODE`, gravidade `leve`, apontando a pergunta sem resposta/escalada registrada no relato (sessão `ses_d58eff770ffeKPEs0ryuHG7ID3`).

**Por que dói:** o executor fica sem saber qual é o critério aceito se o gestor decide calado no lugar de responder com evidência; o relatório do executor vira hipótese não resolvida e a decisão fica sem rastro no relato. A regra canônica já existe (`10-PERGUNTAS-OPENCODE.md`, ordem IF-20261224-015): pergunta objetiva se responde com evidência (caminho, commit, teste/medição, saída de comando) ou se escala, nunca se assume em silêncio.

**Regra:** pergunta objetiva ou pedido de decisão do OpenCode ao gestor (`Decidir ...`, `Validar ...`, `Confirmar ...`, `Responder ...` etc., mesmo sem `?`, conforme `10-PERGUNTAS-OPENCODE.md`) é respondida com evidência ou escalada, e o relato traz `## Perguntas do OpenCode` com `respondida com evidencia: ...` ou `escalada: ...`. Antes de fechar a ordem, o gestor roda `pre-averiguar --order <order_id>`; o aviso `PERGUNTA-OPENCODE` é leve (não pausa e não reincide) e aponta para revisão humana. A correção/revalidação do `f369779` da IF-20261224-006 (decidir se é HEAD aceito ou se o critério é reescrito para `7d25f1f` + 1 commit de caderno) permanece pendência nomeada do DEV; nada foi decidido aqui.

## E-078 — Clone de perfil Hermes remove API_SERVER_KEY (api_server é canal); perfil novo precisa do script da chave única (2026-12-25)

**O que aconteceu:** na IF-20261225-001 o brief previa que o perfil de gestor novo criado por `hermes profile create <perfil> --clone-from painel-p05` herdaria o `API_SERVER_KEY` do `.env` clonado. A verificação na fonte mostrou o contrário: o clone diz "Cloned config, .env, SOUL.md, and skills", mas lista `api_server` entre os canais não clonados e o `.env` novo ficou sem a chave (GET com a chave-mestra deu 401; `curriculos-p18`, criado antes, também estava sem chave por isso). Rodado `python scripts\chave_mestra_gestores.py aplicar --perfil <perfil>`, o perfil passou a responder 200 com a mestra e 401 sem/errada. O aceite usou a alternativa prevista na ordem (passo script determinístico documentado, não colagem manual) e o doc foi corrigido no ajuste 01 da mesma ordem.

**Por que dói:** o clone parecer copiar o `.env` faz esquecer o passo; o perfil novo fica 401 até alguém rodar o script, e o erro é silencioso até a primeira chamada autenticada.

**Regra:** após criar perfil de gestor novo, rodar sempre `python scripts\chave_mestra_gestores.py aplicar --perfil <nome>` e conferir `verificar --perfil <nome>` = `status=ok`; nunca colar chave à mão, nunca imprimir o valor. Documentado em `2.1 - Industries Flow\DOCS\PONTE-API-PERFIL.md` e `2-Gestor\DOCS\07-GESTORES.md`.

## E-079 — Relato v1 registrado com 8010 caracteres (10 acima do teto) porque a validação imprimiu a lista e saiu 0 (2026-12-25)

**O que aconteceu:** na IF-20261225-001 o gestor validou o relato com `python -c "... print(len(t), f.problemas_formato_relato(t, '<oid>'))"`; a saída foi `8010 ['8010 caracteres > 8000']`, mas o `python -c` não retornou erro e o `&&` seguiu: o relato foi commitado e registrado (seq 436, sha `52729978e750`) com 8010 caracteres. O Fiscal apontaria F5 leve, que no projeto IF vira grave/pausa por reincidência; o relato registrado não pode ser editado (F5 compara sha). A ordem registrou `excecao --regra F5 --escopo IF-20261225-001` com o motivo medido (base: "quebra apontada não pausa", instrução da própria ordem), o veredito saiu com a exceção aplicada e o adendo registrou o achado.

**Por que dói:** 10 caracteres viram F5; em IF a reincidência escala para grave+pausa, e corrigir o arquivo depois quebra o sha registrado (F5 de novo).

**Regra:** antes de commitar/registrar relato, rodar o validador exigindo exit diferente de zero quando a lista não estiver vazia — ex.: `python -c "import sys; sys.path.insert(0, r'C:\MarlonScripts\2.3 - Fiscal\scripts'); import fiscal as f; t=open(r'<relato>', encoding='utf-8').read(); p=f.problemas_formato_relato(t, '<order_id>'); print(len(t), p); raise SystemExit(1 if p else 0)"` — e mirar <= 7.800 caracteres para folga.

## E-080 — F11 acusa todos os commits à frente quando o remoto novo é adicionado sem upstream na branch (push sem -u) (2026-12-25)

**O que aconteceu:** na IF-20261225-002 o remoto privado `NMarlon/Plus-Plus-3D` foi criado e o push feito com `git push origin HEAD:master` (sem `-u`); o push saiu 0 e `origin/master` = HEAD = `7d655d5` (0/0). No fechamento o F11 leu `git rev-parse --symbolic-full-name @{u}` vazio e caiu no fallback "remoto existe mas sem upstream configurado: todo commit local é pendente" (`rev-list --count HEAD`), acusando `repo C:\MarlonScripts\Plus-Plus-3D com 2 commit(s) local(is) a frente de remoto` — grave por reincidência de F11 no projeto IF, `pausa=true` (veredito seq 448).

**Por que dói:** o push real existe, mas a branch sem upstream faz o Fiscal ver a história inteira do repo como não enviada; em IF o F11 reincidente vira grave+pausa, e a correção é só de configuração local (`branch.master.remote/merge`), não aparece em arquivo nenhum.

**Regra:** ao adicionar remoto novo a repo existente, usar `git push -u origin HEAD:master` (ou rodar `git branch --set-upstream-to=origin/master master` logo após o push) e conferir com `fiscal_lib.git_upstream_status(repo)` = `ahead 0`; `git rev-list --left-right --count origin/master...master` sozinho não basta para o F11. Na IF-20261225-002 o upstream foi configurado, o F11 reauditado saiu sem achado e a exceção/retomada registradas no log.

## E-081 — Sessao nova por ordem continua no caminho do cron depois da regra de sessao unica (2026-12-25)

**O que aconteceu:** a auditoria IF-20261225-003 mediu, no periodo pos-regra (2026-12-24 09:34 BRT -> 2026-12-25 08:49 BRT), 4 sessoes oneshot de gestor abertas pelo `cron-disparar.py` para 3 ordens: `macrohard-p16` 2 sessoes para `IF-20261224-008` (10:30 e 11:45), `techfinder-p04` 1 para `IF-20261224-009` (12:30) e `default` 1 para `IF-20261224-014` (15:16); somam 24,56 M tokens (input 701.729 + output 137.678 + cache_read 23.719.531; 96,6% cache_read). O perfil default abriu ainda 8 sessoes api_server (rede de seguranca MegaMan) no periodo. A sessao persistente `Gestor` da ponte API (IF-20261225-001) nao e usada pelo cron.

**Por que doi:** cada sessao nova recarrega contexto do zero (system prompt + AGENTS + docs + caderno) — o custo de releitura e quase todo cache_read; a regra 25a ("uma sessao viva por gestor/projeto; nova so se a viva quebrar, contexto enorme ou alucinar") nao vale no caminho do cron, e as sessoes oneshot terminam em `ws_orphan_reap` em vez de persistir.

**Regra:** o caminho de disparo do cron deve usar a sessao persistente `Gestor` por perfil (`ponte_api_perfil.py despachar` / API `/p/<perfil>/api/sessions`) em vez de `hermes -p <perfil> -z` (sessao nova por ordem). Ate a correcao ser enfileirada pelo MegaMan (plano + ordem), cada ordem disparada pelo cron continua abrindo sessao nova e o custo de releitura deve ser reportado; a auditoria nao corrigiu codigo. Evidencia: `2-Gestor/DOCS/auditoria-historico-regras-2026-12-25/tabelas.md` secao 2 e `dados.json` `sessoes_hermes.pos_corte`.

**Correção aplicada na IF-20261225-005:** o `cron-disparar.py` trocou o disparo destacado `hermes -p <perfil> -z` por `ponte_api_perfil.py despachar` (chamada síncrona, `--ponte`/`--timeout-disparo`, exit 0 → `disparo` com `run_id`/`session_id` no claim e no JSONL, exit 2 → `skip: ponte: ...` com claim removido, exit 1/timeout → erro do cron com claim removido; `--aguardar` e `disparar()` antigos removidos). A sessão usada passa a ser a persistente `Gestor` por perfil (regra 25a). Testes em `scripts/testes/test_cron_disparar.py`: 8 existentes mantidos + 4 novos (ponte/sessão persistente, skip, erro, tick duplo) = 12 OK; `test_vigia_despacho.py` 8 OK; docs `CRON-DISPARO.md` e `PONTE-API-PERFIL.md` atualizados e docstring do `vigia_despacho.py` ajustado (lógica intacta). Não testado ao vivo contra o gateway.

## E-082 — Tempo morto entre ordens: cron 100% vivo mas sem pendente registrada e vigia de 5 min nunca instalado (2026-12-25)

**O que aconteceu:** em 2026-12-25 o cron do Hermes `39d8e987eb53` (`cron-disparar.py`, `*/15`, `no_agent`) rodou sem lacuna todo o dia (50 execuções `completed`, `error=None`, de 00:00:36 a 12:15:42 BRT; `estado-disparo.jsonl` com uma linha a cada ~15 min), mas registrou `skip: sem-ordem-pendente` em 4 intervalos mortos: 00:35→02:50, 03:37→05:49, 06:26→08:49 e 09:58→11:49 BRT. Causa raiz: a fila aprovada oficial vive do lado do MegaMan e o `despachante.py` só conhece o que foi registrado via `registrar-ordem`; cada ordem recente era registrada só na hora do próprio despacho (001 02:56, 002 06:05, 003 09:11 BRT). O vigia de 5 min nunca existiu no PC (sem hook/tarefa/script `industries-flow-vigia`; `vigia_sessao.py` é handover de falha e `vigia_modelos.py` é de modelos free) e a fila local `fila-pendente.json` (parada em 2026-12-24T03:05Z) não era lida por ninguém para promover item algum. Não foi pausa (todos os projetos `pausa=false`), `em_execucao` alheio, claim (`cron-disparo-claims/` só tinha 4 claims antigos de 24/12), janela/dia (25/12 é sexta, 24h seg–sáb, sem teto) nem jogo/PC dormindo (hipótese refutada: Windows ligado desde 24/12 16:02 sem Kernel-Power 42/107/41/6008, gateway de pé, cron executando de madrugada sem lacuna). Contraste: em 24/12 03:03Z o MegaMan registrou 9 ordens de uma vez e o cron disparou 25 vezes; quando o lote esvaziou o tempo morto voltou.

**Por que dói:** fechar uma ordem sem a próxima já registrada no despachante é tempo morto garantido (até o MegaMan acordar/registrar); o cron fica 100% vivo mas ocioso, o painel não avisa nada e o tempo entre ordens se acumula em intervalos de madrugada/manhã. Sem alerta de ociosidade, ninguém percebe que há fila aprovada parada esperando registro.

**Regra:** fila aprovada no PC precisa de item promovível (`gate` vazio, `projeto`, `aprovacao`, `descricao`, `order_id` vazio) + **vigia de 5 min determinístico e sem IA** (`vigia_despacho.py`, tarefa Windows `IndustriesFlow-VigiaDespacho`, instalador `instalar_vigia_despacho.ps1`) que promove no máximo 1 item por tick quando não há pendente despachável registrada, chamando `despachante.py registrar-ordem` com descrição `[fila:<id>] ...` (idempotente pelo marcador no log fiscal) e depois o mesmo `cron-disparar.py` (claim atômico intacto); e **alerta de ociosidade** (X=20 min) com estado `2.3 - Fiscal/estado/ociosidade.json` (gitignored) + campo `ociosidade` no sync + banner "Fila ociosa" no painel quando `alerta=true`. Itens com `gate` ou sem aprovação continuam marcos GATE/FUTURO/FINAL e nunca são promovidos. O vigia nunca reescreve `fila-pendente.json` nem o JSONL do Fiscal. Correção aplicada na IF-20261225-004 (domingo nunca, 24h seg–sáb, sem teto diário preservados; `cron-disparar.py`/`despachante.py`/`fiscal.py` não alterados).

## E-083 · Um agente commitou com a identidade do Marlon (2026-11-25)

> **Numeração (2026-12-26, IF-20261226-014):** este erro nasceu como E-038, duplicado do E-038 anterior (dois E-038 de 2026-11-25); renumerado para E-083 para fechar a lacuna, sem mexer em E-039..E-084.

**O que aconteceu.** O commit `578b4b9` no repo da Jessica Haguiwara — a mudança do texto de
WhatsApp do rodapé — saiu com autor **"Marlon Rebello Viana <marlonrviana@gmail.com>"**. Não
foi o Marlon que fez. Foi um agente que rodou `git commit` sem `-c user.name` / `-c
user.email`, e o git pegou a identidade **global** da máquina.

**Por que importa.** O `git log` é a resposta para "quem fez isso e quando". Se agente assina
como o DEV, o histórico mente: daqui a três meses o Marlon vai olhar um commit, achar que
foi ele, e não vai lembrar. Pior: apaga o rastro de qual agente errou o quê — que é
justamente o que o `commit-agent.sh` existe para evitar.

**Como aconteceu sem ninguém notar.** `commit-agent.sh` sempre passou identidade própria
(`git -c user.name=... commit`). O buraco é o comando cru: qualquer `git commit` avulso
dentro de um agente cai na identidade global. E ninguém checa autor depois.

**O que fiz.** Hook `pre-commit` que **recusa** commit cujo `GIT_AUTHOR_EMAIL` seja o do
Marlon, instalado nos quatro repos (2-Gestor, Jessica, Painel, P-06) por
`scripts/instalar-hook-identidade.sh`. Teste em repo descartável: commit com a identidade
dele → `COMMIT RECUSADO`, e o commit não acontece; commit com `GESTOR-P03` → passa.

**Lição.** Regra que depende de disciplina não é regra, é intenção. A identidade do commit
tem que ser **imposta pelo repositório**, não lembrada pelo agente. O hook é a diferença
entre "a gente combinou" e "não é possível".

**Nota honesta.** O commit `578b4b9` já está na história e **não se reescreve** (regra do
Marlon). Ele fica; o que muda é que não acontece de novo.

## E-084 — Rodada complementar do OpenCode commitou com identidade do DEV (2026-12-25)

**O que aconteceu:** na IF-20261225-007 a 2ª rodada do OpenCode (complemento) commitou `0799441` no `2.1 - Industries Flow` (1 linha em `motor/ESPEC.md` §14) com a identidade do DEV `Marlon Rebello Viana <marlonrviana@gmail.com>`, porque chamou `git commit` direto sem `commit-agent.sh` e herdou o `user.name`/`user.email` global. O conteúdo estava correto, mas o Fiscal apontou F1 grave (seq 498), o projeto foi pausado e o caso tratado com exceção F1 (quebra apontada não pausa; correção enfileirada), retomada e reauditoria `sem_achado` (seq 503).

**Por que dói:** F1 é grave e pausa a fila do projeto; o histórico não se reescreve (o commit fica atribuído ao DEV indevidamente). A identidade do commit é a resposta de "quem fez", e agente assinando como o Marlon apaga o rastro.

**Regra:** rodada complementar do OpenCode também passa por `scripts/commit-agent.sh`; `scripts/oc-brief.ps1` agora exporta `GIT_AUTHOR_NAME`/`GIT_AUTHOR_EMAIL`/`GIT_COMMITTER_NAME`/`GIT_COMMITTER_EMAIL` (`OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`) para o processo filho antes de iniciar o `opencode` (sem tocar no git config global); o gestor confere `git log --format='%h %an %s'` no intervalo da ordem antes de fechar. Correção aplicada na IF-20261225-008, com teste em `scripts/testes/test_oc_brief_identidade.py`.

## E-085 — daemon do motor morria quando heartbeat.json estava aberto por leitor concorrente (2026-12-26)

**O que aconteceu:** em 2026-12-26 o `despachante.log` do motor teve 11 `loop iniciado` (o MegaMan contou 9 mortes do motor) e o `watchdog.log` dezenas de `motor iniciado`; o `IF-Motor-Watchdog` (PT1M) reiniciava o daemon em ~10–60 s. Causa: em `motor/despachante.py` (`gravar_heartbeat`), o `est.mkdir`, a escrita do `heartbeat.json.<pid>.tmp` e o `os.replace(tmp, hb)` rodavam sem try/except, e o loop chamava `gravar_heartbeat` sem proteção (os blocos vizinhos de liveness tinham try/except). No Windows o `os.replace` falha com `PermissionError` (WinError 5/32) quando um leitor concorrente tem `heartbeat.json` aberto sem compartilhar delete (watchdog, vigia, sync do painel, leitura manual); a exceção escapava do `gravar_heartbeat`, subia do `rodar_loop` e derrubava o daemon. Correção na IF-20261228-001: `gravar_heartbeat` ganhou retry limitado (`HEARTBEAT_TENTATIVAS=5`, esperas 0,05/0,1/0,2/0,4 s) em `OSError`; se persistir, limpa o tmp, grava uma linha `heartbeat erro: <exc>` via `_append_log` e devolve `dados` sem levantar, e o loop segue (a próxima gravação 10 s depois tenta de novo). Testes novos em `motor/testes/test_fase9_heartbeat.py`.

**Por que dói:** qualquer leitura concorrente do `heartbeat.json` no Windows virava queda do daemon e reinício pelo watchdog, com até ~1 min de motor parado por vez e log de watchdog poluído; o sintoma (`loop iniciado` repetido) não aponta para a causa óbvia (heartbeat) e o loop não podia contar com uma operação de observabilidade para ficar de pé.

**Regra:** escrita de arquivo compartilhado com leitor externo no Windows (heartbeat, estado, painel) não pode derrubar o loop: `mkdir`/tmp/`os.replace` dentro de try/except `OSError` com retry limitado e espera curta; em falha persistente, limpar o tmp, logar uma linha clara (`heartbeat erro: <exc>`) e devolver o valor sem levantar exceção — a próxima rodada tenta de novo. Operação de observabilidade nunca tem poder de matar o daemon.

## E-086 — console piscando na tela do NMarlon: git.exe/console chamado por pythonw sem CREATE_NO_WINDOW (2026-12-26)

**O que aconteceu:** em 2026-12-26 o NMarlon relatou "aparecer aquele plump de comando muito ruim" na tela (`plump` = janela/piscada de console). O daemon do motor roda como `pythonw.exe` (sem console) e chama `despachante.py`/`fiscal.py` via `sys.executable` (pythonw, sem janela), mas `2.3 - Fiscal/scripts/fiscal_lib.py::run_git` (e `_git_executavel`) e `2.1 - Industries Flow/motor/config.py::rodar_git` executam `git.exe` (app de console) com `subprocess.run([...])` **sem** `creationflags=subprocess.CREATE_NO_WINDOW`. No Windows, filho de console criado por pai sem console abre janela de console visível; em 26/12 houve despachos/auditorias (`despachar`/`fechar` → vários `git rev-parse`/`status`) e cada `git.exe` podia piscar console. O mesmo defeito latente existia nos outros `subprocess.run` do fluxo com `sys.executable` (`motor/despachante.py`, `motor/intake.py`, `motor/observador.py`, `motor/checar.py`, `2-Gestor/scripts/vigia_despacho.py`, `auto_recuperacao.py`, `cron-disparar.py`). Além do código, duas fontes fora do fluxo estavam visível-capazes nas tarefas agendadas (`\AgendadorToDo-KeepAlive` com `.venv\Scripts\python.exe` e `\OpenCode Mobile - Iniciar` com `powershell.exe -NoProfile -WindowStyle Hidden` direto — `WindowStyle Hidden` sozinho não basta); o gestor corrige as tarefas.

**Por que dói:** a regra 26 (`DOCS/12-REGRAS-OCULTAS-2026-12-26.md`) proíbe qualquer console visível na tela do NMarlon; a janela pisca mesmo quando o processo pai é `pythonw` e o script faz tudo certo, porque o filho `git.exe`/console nasce sem `CREATE_NO_WINDOW`. Sem auditor determinístico, a fonte de janela fica invisível para o fluxo e só aparece quando o NMarlon vê o "plump".

**Regra:** todo subprocesso de console a partir de `pythonw`/daemon no Windows leva `creationflags=subprocess.CREATE_NO_WINDOW` (`subprocess.run`/`Popen`); tarefa agendada jamais usa `python.exe` nem `powershell.exe`/`pwsh.exe` direto — só `pythonw.exe` ou `wscript.exe //B //Nologo <motor>\rodar_oculto.vbs <script.ps1>`; item `Disabled` não conta. Auditor determinístico `2-Gestor/scripts/varrer_janelas.py` (stdlib, `--json`, `--allow` só de relatório, exit 0/2) coleta tarefas agendadas não-Microsoft, `Run`/`RunOnce` HKCU/HKLM, Startup (usuário/comum) e `cron/jobs.json` do Hermes e classifica como `oculto`, `visivel-capaz`, `nao-executado` (`.ps1` solto em Startup) ou `desativado`. Correção aplicada na IF-20261228-002 em `fiscal_lib.py` (`_kwargs_sem_janela`), `motor/config.py` (`flags_sem_janela`) + 5 `subprocess.run` do motor, `vigia_despacho.py`, `auto_recuperacao.py` e `cron-disparar.py`; testes em `scripts/testes/test_varrer_janelas.py`.

## E-087 — ESCALADA no flow.db sem leitura no ledger: lane livre com tempo morto (2026-12-28)

**O que aconteceu:** a `IF-20261228-009` (Fase U) ficou aguardando OK do NMarlon (brief `58660ca`) com despacho sem fechamento. O reconciliador pôs a ordem em `ESCALADA` e liberou a lane no `flow.db` (`retomar_para=EXECUTANDO`), mas o ledger seguia com `despacho` sem `fechamento`: `ledger.ordem_aberta` e `despachante.ordem_em_execucao` só olhavam esses dois eventos. Motor respondia `ordem em execucao: IF-20261228-009` e `despachante.py despachar --order IF-20261228-010` recusava (`ja existe ordem em execucao no projeto IF ... uma ordem por vez`) com a 010 aprovada esperando.

**Por que dói:** o `ESPEC` diz "ESCALADA (DÚVIDA) libera a vaga, o fluxo segue", mas só o banco cumpria; o ledger não conhecia o estado — tempo morto com ordem aprovada na fila, contra a regra do NMarlon (ordem aguardando decisão dele libera a vaga).

**Regra:** "aguardando decisão do DEV" é estado também do LEDGER: evento `aguardando_decisao` (com motivo+ref) faz `ordem_aberta`/`ordem_em_execucao`/guard do despacho pularem a ordem e `despachante.py status` a mostra em `aguardando_decisao`; evento `decisao` devolve a ordem a "em execução" (volta a ocupar a vaga), sem novo order_id e sem perder despacho/brief. Estado que só existe no banco não libera nada.

## E-088 — F9 do Fiscal não lê `aguardando_decisao` (grava grave em despacho legal) + commits da ordem em espera entram no `base..HEAD` da seguinte (2026-12-29)

**O que aconteceu:** no fechamento da IF-20261228-010 (espelho automático), o veredito seq 868 saiu grave com F9 ("despacho de IF-20261228-010 em 03:53:24Z antes do fechamento de IF-20261228-009, despacho em 2026-12-28T15:13:51Z") e três F2 dos commits d94f87a, 50f1e28 e 409e5a7 — todos da IF-20261228-009, que está `aguardando_decisao` do NMarlon desde 03:53:04Z (seq 859). O despacho da 010 (seq 860) foi legal pela regra do NMarlon (ordem aguardando decisão dele libera a vaga) e pelo ESPEC (ESCALADA DÚVIDA libera a vaga); o ledger já tem o estado, mas o `f9_global` (fiscal.py:772-800) só libera a vaga no evento `fechamento`, e a auditoria do `base..HEAD` ainda vê como F2 commits de ordem que só está aberta porque espera decisão do DEV (a 009 não tem fechamento). Conserto dentro da regra: `excecao --regra F9` e `--regra F2 --escopo IF-20261228-010` → `retomar` → `auditar` de novo → veredito seq 874 `sem_achado`, pausa=false, excecoes_aplicadas=4; e a correção do Fiscal foi proposta pelo `flow propor` (PROP-20261229-001).

**Por que dói:** cada despacho legal logo após um `aguardando_decisao` pausa o projeto IF (F9 grave) e, enquanto a ordem em espera não fechar, todo commit dela no intervalo (ex.: ledger/docs) vira F2 grave da ordem seguinte — a fila trava exatamente quando o mecanismo do E-087 finalmente a destrava.

**Regra:** (1) `f9_global` deve remover a ordem de `ativos` no evento `aguardando_decisao` (e voltar a contá-la se houver `decisao`), não só no `fechamento`; (2) no escopo por ordem, commit de ordem `aguardando_decisao` deve ser tratado como `fora_de_escopo` (mesma lógica da ordem fechada); até lá, excecao F9/F2 documentada no fechamento.

**Repetição (2026-12-29):** o F9 voltou a sair grave na IF-20261229-001 (veredito 880; despacho 04:43:09Z antes do fechamento da IF-20261228-009, ainda `aguardando_decisao`) — mesma causa, mesma excecao F9 (881) → retomada (882) → veredito 884 `sem_achado`. Enquanto a 009 não fechar (ou a PROP-20261229-001 não entrar), todo despacho do projeto IF leva esse F9 e precisa da excecao. Também na IF-20261229-002 (veredito 890, F9 ×2 pelos despachos 879 e 885; excecao 891 → veredito 894 sem_achado).
