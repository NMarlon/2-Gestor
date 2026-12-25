# 07 — Vários gestores

> Decisão do Marlon em 2026-11-20: o workspace passa a rodar **vários gestores
> Hermes ao mesmo tempo** — um por projeto, todos dentro do `2-Gestor`, todos
> seguindo estas DOCS, cada um briefando o OpenCode para programar.
> Gestores têm a mesma autoridade. O que os separa é o projeto.
>
> **Quem cuida dos gestores são as sessões do Hermes, sob o MegaMan (ponte do DEV).**
> O **Gerente está aposentado desde 2026-12-23** (decisão do DEV; ordem `IF-20261223-008`):
> a exceção (gestor travado, quebra de regra, conflito entre projetos) escala ao **MegaMan**;
> a correção segue gestor → OpenCode, e falha do gestor escala ao MegaMan/NMarlon. O fiscal
> mede e aponta; não absolve nem corrige Gestor. A história do cargo fica em
> `08-GERENTE/REGRAS.md` (marcado aposentado).
> Autoridade igual entre gestores; o mapa geral é gerado por script/fiscal a partir dos
> registros.

> **Ponte API por perfil (Fase B3, ordem IF-20261223-017):** o gestor de projeto é
> alcançável direto pela API do próprio perfil (`/p/<perfil>/...`, chave do próprio
> perfil); contrato em `C:\MarlonScripts\2.1 - Industries Flow\DOCS\PONTE-API-PERFIL.md`.
> A ponte por sessão nova por ordem (perfil `default`) segue como contingência documentada.

> **Pasta central (19/12/2026):** todo cargo novo/criado lê `C:\MarlonScripts\2.1 - Industries Flow`
> (`README.md`, `MAPA.md`, `REGRAS.md`) ao nascer — mapa único de cargos/pastas e regras da
> organização. As docs de cada cargo continuam nas pastas dos cargos; a central aponta, não duplica.

## O modelo em uma frase

**Um projeto, um gestor, um escritor.** O gestor decide e mede; o OpenCode escreve.
Nunca dois gestores no mesmo projeto; nunca dois OpenCode no mesmo repositório.

## Quem é de quem

| Projeto | Gestor | Estado |
|---|---|---|
| P-01 Hermes-Mobile | — (arquivado) | 🔵 em manutenção — API parada em 23/11 |
| P-02 Reconhecedor | a designar | 🟡 serviço de pé, sem dono definido (Q-024) |
| P-03 Jessica Haguiwara | **perfil `jessica-p03`** (nasceu `p03-gestor`, virou `p03-jessica`, hoje `jessica-p03`) | 🟢 ativo, prioridade — 1.3.10 no ar, 4 páginas publicadas |
| P-04 Tech Finder (Portfólio) | **perfil `techfinder-p04`** (criado 21/12 21:36, clone de `painel-p05`; SOUL P-04 escrito pelo OpenCode na IF-20261221-007) | 🟢 no ar em https://techfinder.dev.br (HTTPS); repo `Site TechFinder Servicos` com remoto GitHub (`main`); CertificadoEmLote no ar em `/certificados/` (IF-20261221-007 concluída, veredito fiscal seq 53 leve F3) |
| P-05 Painel Hermes | **perfil `painel-p05`** (nasceu `p05-gestor`, virou `p05-painel`, hoje `painel-p05`) | 🟢 ativo — T-P05-001 a T-P05-003 entregues; UI local no ar |
| P-06 Alerta Planejamento Missionário | **perfil `ctm-p06`** (criado 25/11, clonado de `painel-p05`) | 🟡 motor pronto e medido (`a60414e`, exit 0/10/1/2); `agendar.ps1` entregue e provado com `-WhatIf`, sem instalar — falta só a `Q-040` |
| P-16 MacroHard Todo | **perfil `macrohard-p16`** (criado 22/12 02:40, clone de `painel-p05`; SOUL P-16 escrito pelo OpenCode na IF-20261222-003) | 🟢 instalado e medido na máquina do Marlon — app abre (portable + instalador), servidor WebDAV local :8789 + HTTPS Tailscale :8445, e2e 28/28 nas duas URLs, docs das 3 features no repo (IF-20261222-003 + correção IF-20261222-004); HostGator só plano |
| P-17 Plus-Plus 3D | **perfil `plusplus-p17`** (criado 22/12 04:33, clone de `painel-p05`; SOUL P-17 escrito pelo OpenCode na IF-20261222-006) | 🟡 nascido — pacote aprovado depositado e validado em `C:\MarlonScripts\Plus-Plus-3D` (repo local sem remoto); fases seguintes (site Tech Finder, limitador de peças por cor, publicação) aguardam aprovação do DEV |
| P-18 Currículos/INFO | **perfil `curriculos-p18`** (criado 24/12 06:38, clone de `painel-p05`; SOUL P-18 escrito pelo OpenCode na IF-20261224-007) | 🟢 nascido — acervo profissional em `...\Currículos\INFO` (repo local sem remoto); base `IA/PERFIL/` e caderno `docs/GESTOR.md` criados; nada publicado |

*Estados medidos em **2026-11-24**. Detalhe em `02-PROJETOS.md`; medição em
`08-GERENTE/AUDITORIA-2026-11-23.md`.*

*Atualização 2026-12-21 (IF-20261221-007): P-04 ganhou perfil dedicado `techfinder-p04`
(criado às 21:36, clone de `painel-p05`). O `SOUL.md` ainda era o modelo do P-05 na
criação e foi substituído pelo OpenCode na própria ordem (3.535 B, sha256 `3885d434…`) —
regra nova do DEV (21/12 23:45): `SOUL.md`/`AGENTS.md` de perfil só via OpenCode delegado
pelo gestor, nunca pela ferramenta do Hermes. Precedente: IF-20261221-002.*

*Atualização 2026-12-22 (IF-20261222-003): P-16 MacroHard Todo nasceu com perfil dedicado
`macrohard-p16` (criado 22/12 02:40, clone de `painel-p05`; SOUL P-16 escrito pelo OpenCode na
própria ordem, 3.679 B, sha256 `fa0f92d4…`). Projeto em `C:\MarlonScripts\MacroHard-Todo`
(fork `NMarlon/MacroHardTodo`; repo de trabalho `NMarlon/MacroHard-Todo`). A ordem foi parcial:
a prova ao vivo na porta 8787 colidiu com o PainelHermes (P-05, PID 23088); correção enfileirada.*

*Atualização 2026-12-22 (IF-20261222-004): conflito de porta corrigido — porta padrão do WebDAV
local 8789; `tailscale serve` `:8445 → http://127.0.0.1:8789`; servidor instalado escutando
`127.0.0.1:8789` (PID pythonw 23472); provas `401` sem auth e `e2e` 28/28 em `127.0.0.1:8789` e
`https://marlon-dell-pc.tail6ded59.ts.net:8445`; commit `39b2bf2` e push; veredito do Fiscal em
`briefs/2026-12-22-p16-macrohard-todo-veredito-fiscal-004.md`; erro/aprendizado E-065.*

*Atualização 2026-12-24 (IF-20261224-009): P-04 CertificadoEmLote ganhou entrada manual de
nomes em `/certificados/` (textarea `#nomes-manuais`, um por linha, somada ao CSV; limite de
30 por lote vale para o total). Commit `658d5b8` (OPENCODE-WORKSPACE, 4 arquivos, trailer
`Ordem: IF-20261224-009`), push `569d964..658d5b8` em `origin/main`; deploy FTP e medição do
gestor: `/certificados/` HTTP 200, 11.889 B, sha256 `13d5884d…` (2 leituras iguais), teste
`python scripts/test_certificados.py` 1669 PASS / 0 FAIL; veredito fiscal fica para o MegaMan.*

## Gestor é perfil Hermes, não subagente

Cada gestor é um **perfil isolado** (`hermes profile create <nome> --clone`), com
`SOUL.md` próprio definindo o papel, `.env` e `config.yaml` herdados. Roda headless
com `hermes -p <perfil> -z "<ordem>"` a partir do diretório do workspace. Vantagem
sobre subagente: tem sessão, memória e caderno próprios, e continua existindo entre
tarefas. Perfis em uso: `jessica-p03` (P-03), `painel-p05` (P-05) e os demais perfis por
projeto; `manager-developer-hermes` (Gerente) está arquivado desde 2026-12-23.

**Chave única (IF-20261225-001):** após criar qualquer perfil de gestor novo, rodar `python scripts\chave_mestra_gestores.py aplicar --perfil <perfil>` (determinístico, nunca imprime a chave) — o clone do Hermes não herda `API_SERVER_KEY` (`api_server` é canal e é removido pelo clone). `verificar --perfil <perfil>` deve dar `status=ok`. Contrato em `2.1 - Industries Flow\DOCS\PONTE-API-PERFIL.md`.

**Renomeação de 25/11.** `p03-gestor` → `p03-jessica` → **`jessica-p03`**; `p05-gestor`
→ `p05-painel` → **`painel-p05`**. Feita com `hermes profile rename` (preserva o histórico
de sessão) e apelidos de linha de comando com `hermes profile alias --name jessica|painel`
(`C:\Users\Marlon\.local\bin\jessica.bat` e `painel.bat`). **Motivo da segunda troca
(Marlon, 25/11):** o ícone do Hermes mostra a **primeira letra do nome**, e `p03-…`/`p05-…`
davam a mesma letra nos dois perfis — com o nome na frente, os ícones ficam **J** e **P**.
Briefs e erros anteriores citam o nome antigo **de propósito**: são registro do que foi
enviado, não se reescrevem.

Um gestor novo começa lendo a lista do **seu papel** em `../AGENTS.md`, seção
"Mapa por papel". Depois cria o caderno `DOCS/P-<n>-<nome>/GESTOR.md` do projeto dele.

Índice detalhado da documentação, quando precisar: `00-INDICE.md`,
`01-PROTOCOLO.md`, a seção do **seu** projeto em `02-PROJETOS.md`, e
`03-ERROS-E-APRENDIZADOS.md`.

## Regra de ouro contra colisão

O risco real não é git — é **dois gestores reescrevendo o mesmo arquivo ao mesmo
tempo**, e o último apagar o trabalho do primeiro. Então:

1. **Nunca reescrever um arquivo compartilhado inteiro.** Editar por trecho
   (`patch`) ou acrescentar no fim. `write_file` só em arquivo que é seu.
2. **Reabrir antes de gravar.** Arquivo compartilhado pode ter mudado desde a
   última leitura. Se mudou, releia o trecho e reaplique.
3. **Commit pequeno e imediato**, com prefixo do projeto: `P-03: ...`.
4. **Só a própria seção.** Em `02-PROJETOS.md`, cada gestor edita a seção do seu
   projeto e mais nada. Em `06-PERGUNTAS.md`, responde a própria pergunta e
   acrescenta as suas no fim — não reformata o arquivo.
5. **Conflito de interesse vira pergunta.** Se dois projetos precisam da mesma
   mudança em arquivo compartilhado, quem chegou primeiro faz; o segundo registra
   em `06-PERGUNTAS.md` e segue.

## Numeração

- **Tarefa:** `T-P03-016` — prefixo do projeto. O histórico `T-001`…`T-015` fica
  como está, sem renumerar. Isso elimina a colisão que já aconteceu uma vez
  (dois `T-012`, P-02 e P-03).
- **Pergunta:** `Q-0NN` global, ordem de chegada, acrescentada no fim. Se duas
  pessoas usarem o mesmo número, o segundo vira `Q-0NN-b`.
- **Brief:** `briefs/AAAA-MM-DD-pNN-assunto.md`. O nome já separa por projeto.

## O que é de todos e o que é de um

| Recurso | Regra |
|---|---|
| `.env` do `2-Gestor` | único e compartilhado. Nunca duplicar, nunca imprimir, nunca commitar. |
| `scripts/oc-brief.ps1` | canal único gestor → OpenCode. Sempre com `-Dir` do projeto. |
| `briefs/` | histórico comum. Um brief por arquivo, nome com projeto. |
| `Definições Oficiais Manuais/` | somente leitura. Regra permanente só o Marlon muda. |
| Repo do projeto | **um escritor por vez**: o OpenCode do gestor daquele projeto. |
| Medição | cada gestor mede o que publica. Número de outro só se citar a fonte. |

## Onde mora cada coisa (regra do Marlon, 14/12/2026)

Esta pasta é dos **gestores**, não dos **projetos**. Aqui mora só o que serve a
qualquer gestor, hoje e amanhã:

- protocolo, papéis, numeração e regras de convivência (`DOCS/00` a `08-GERENTE`);
- `scripts/` que todos chamam (`oc-brief.ps1` e o que for de uso comum);
- `briefs/` — o canal de execução (ver adiante);
- `Definições Oficiais Manuais/` — só o Marlon altera.

**Regra específica de um projeto mora no repositório daquele projeto**, no `DOCS/`
dele. Vale para deploy, identidade, paleta, versão, notas de certificação,
pendências, decisões técnicas e histórico de entrega.

**Teste de uma linha:** *"se este projeto morrer amanhã, este texto continua útil
para outro gestor?"* Se a resposta for não, está no lugar errado.

**Exemplo concreto:** o caderno do FileFuse é `C:\MarlonScripts\FileFuse\DOCS\` —
não `DOCS/P-12-FileFuse/`. O gestor do FileFuse lê e escreve lá; nesta pasta ele usa
só o pipeline: brief, scripts e as DOCS que valem para todos.

**Por quê:** bagunça e token. Quem assume um projeto não deve atravessar o caderno
dos outros para achar a regra do seu, e esta pasta não pode crescer com o conteúdo
de todos os projetos somados.

**Brief não é regra.** `briefs/` fica aqui porque é o canal pelo qual qualquer gestor
manda o OpenCode executar (`-Dir` aponta para o projeto). O brief é registro de
execução; a regra que sobrevive à entrega é copiada para o `DOCS/` do projeto.

## Deploy

Não muda: deploy é decisão do gestor daquele projeto, com medição antes/depois e
reversão à mão. Brief sempre pede `--dry-run` e para. Nenhum gestor publica no
projeto de outro.

## Fim de projeto

Quando o gestor esgota o que o projeto permite, ele registra o estado em
`02-PROJETOS.md`, fecha as tarefas abertas e avisa o Marlon. Quem abre o próximo
projeto é o Marlon — não o gestor anterior, e não por conta própria.

## Git num workspace compartilhado

**Nunca `git add -A` neste repo.** Outro gestor pode estar com edição em voo no mesmo
diretório, e o `-A` leva o trabalho dele para dentro do seu commit — foi o que
aconteceu no commit `d363607` (varreu `Definições Oficiais Manuais/Dos GERENTES.md`,
que não era meu). Adicione só os caminhos que você escreveu:

```sh
git add DOCS/04-TAREFAS.md DOCS/03-ERROS-E-APRENDIZADOS.md briefs/2026-11-23-p03-*.md
```

Antes de commitar, `git status --short` e conferir se algum arquivo listado não é seu.
Se for de outro gestor, deixe como está: ele commita.

**Commit sempre + push sempre (regra do DEV, 19/12/2026).** Todo repo tocado é commitado; com
remoto, a IA responsável faz `push` por conta própria assim que o commit fica pronto — sem
esperar pedido do DEV — e registra no relato. Se o push falhar, **relatar imediatamente**:
trabalho não enviado não fica de lado. `git add -A`/`commit -a` e `push --force` continuam
proibidos.

**Brief antes do primeiro commit (F3/F7 — ordem IF-20261222-002).** O Gestor escreve o brief
(`briefs/AAAA-MM-DD-*.md`) e registra o evento `brief` no despachante
(`brief --order <order_id> --arquivo <caminho> --ator gestor`) **antes de qualquer commit** da
ordem em qualquer repo do despacho — inclusive o plano/resultado no caderno e qualquer ficha.
Nenhum commit da ordem antes do evento `brief` registrado. Brief registrado
depois do primeiro commit é F3 leve; brief registrado não se edita (F7).

## A camada acima: MegaMan (Gerente aposentado)

O canal normal (`Definições Oficiais Manuais/Dos GERENTES.md`, seções 0–1, com emendas
operacionais de 2026-12-22 e 2026-12-23) é:

**DEV ↔ MegaMan → Gestor do projeto → OpenCode**; o fiscal é script determinístico, fora da
hierarquia. O **MegaMan** despacha direto ao gestor do projeto; projeto sem gestor: criar gestor
ou mandar direto ao OpenCode via sessão do projeto.

O **Gerente está aposentado desde 2026-12-23** (decisão do NMarlon; ordem `IF-20261223-008`;
motivo declarado: consumo de tokens). O perfil `manager-developer-hermes` está arquivado, não
apagado, em `C:\Users\Marlon\AppData\Local\hermes\profiles\manager-developer-hermes`. A
**exceção** (gestor travado, quebra de regra, conflito entre projetos) escala ao **MegaMan**;
a correção segue gestor → OpenCode, e falha do gestor escala ao MegaMan/NMarlon.

**Caminho de retorno:** reativar o perfil (`hermes profile use manager-developer-hermes`, ou
`hermes -p manager-developer-hermes ...`), restaurar as linhas vigentes do Gerente nas docs
(git revert do commit da ordem `IF-20261223-008` nos repos) e reativar o cargo por ordem nova
do DEV. O `SOUL.md` do perfil fica intocado: é a identidade do perfil arquivado. Não se roda
`hermes profile delete`.

O que muda para o gestor, na prática:

- Em exceção, o **MegaMan** pode **dar ordem direta de execução e de interrupção** ao gestor
  (gestor travado, quebra de regra, conflito entre projetos). Se houver risco, o gestor diz o
  risco antes.
- Só se despacha **ordem aprovada pelo DEV e registrada no despachante com `order_id`**.
  Ordem fora do despachante é violação de processo. Ordem aprovada uma vez executa sem nova
  aprovação, dentro das janelas e tetos.
- Análise e otimização **não são função permanente** de nenhum cargo acima; só por ordem
  pontual do DEV.
- Decisão de projeto continua com o gestor — mas **sempre** com prós e contras
  investigados, e pesquisando o método conhecido antes de inventar. "Achei melhor
  assim" não é justificativa.
- Todo mundo — Gestor, Executor, MegaMan, Fiscal — é responsável por manter a própria
  documentação atualizada e organizada. O motivo é explícito na regra: o próximo a
  continuar o projeto não pode queimar tokens redescobrindo o que já se sabia.
- **Commit sempre**, em todo projeto, desde o nascimento; ordem só fecha com a
  cadeia `order_id` → execução → commit com trailer `Ordem: <order_id>` → relato.

### O que o MegaMan (exceção) deve ao conjunto

- **Exceção e cobrança do Gestor** — entra quando o gestor trava, quebra regra ou há conflito
  entre projetos; o fiscal mede e aponta, não absolve nem corrige Gestor.
- **Cobrança por exceção** — fiscal pausou a fila, ordem travada, dúvida que exige o
  DEV; não relê projetos por rotina.
- **Escalação ao DEV.**
- **Cadeia completa da ordem** — sem commit com o trailer e relato, a ordem não fecha.
- **GitHub do workspace** — a manutenção não é atribuída a ninguém por padrão: o
  MegaDEV/MegaMan decide quem faz; com remoto, a IA responsável pelo commit faz o push
  (regra do DEV, 19/12/2026).
- **Documentação viva** — as DOCS dos cargos são mantidas por quem as usa; o mapa geral é
  gerado por script/fiscal a partir dos registros.
- **Sessão.** Uma sessão viva por gestor/projeto (regra do NMarlon de 2026-12-24; ordem `IF-20261224-018`; canônico `11-REGRAS-NMARLON-2026-12-24.md`): sessão nova só se a viva quebrar, o contexto ficar enorme ou ela começar a alucinar — e registre qual sessão carrega qual ordem. Terminada a ordem inteira, o mesmo gestor segue no projeto na mesma sessão.

*Atualização 2026-12-22 (IF-20261222-006): P-17 Plus-Plus 3D nasceu com perfil dedicado
`plusplus-p17` (criado 22/12 04:33, clone de `painel-p05`; SOUL P-17 escrito pelo OpenCode na
própria ordem). Projeto em `C:\MarlonScripts\Plus-Plus-3D` (repo git local sem remoto). Pacote
aprovado (plano, especificação v1.1, schema, validador, visualizador, exemplos) depositado e
validado; próxima fase só com aprovação do DEV (nome público, rota).*

*Atualização 2026-12-24 (IF-20261224-007): P-18 Currículos/INFO nasceu com perfil dedicado
`curriculos-p18` (criado 24/12 06:38, clone de `painel-p05`; SOUL P-18 escrito pelo OpenCode na
própria ordem). Projeto no repo git local sem remoto em `C:\Users\Marlon\OneDrive\Desktop\Marlon\03 - 👤 Pessoal\📜 Documentação\Currículos\INFO`; base `IA/PERFIL/` para currículos por vaga e docs atualizados (CTM desde 05/10/2026, agentes, projetos 2026). Nada é publicado.*

---

## Modelos — Fluxo de Modelos Gratis Primeiro

Regra do DEV (ordem `IF-20261222-007`, aprovada em 22/12/2026). Vale para Gestores e executores.

**A cadeia, sempre nesta ordem:**

1. **Free infinito** dos modelos gratuitos vigentes do `opencode-go` (a lista muda e é detectada, nunca fixa: em 22/12 só `subq-savant-1.4-free` passou no probe).
2. **DeepSeek free:** `opencode/deepseek-v4.1-flash-free` (só funciona dentro do cliente OpenCode).
3. **Pago mínimo:** `opencode-go/deepseek-v4.1-flash` (US$ 0,15 entrada / US$ 0,60 saída por 1M; allowance de US$ 100/mês no Go de US$ 10).

**Teto pago absoluto:** nunca escalar automaticamente para outro modelo pago (nem Fast, nem Pro, nem outro). Cadeia esgotada = falha e reporte, não sobe de preço. Cada modelo tem o seu fallback, em cadeia: nunca parar no meio.

- **Fonte da lista:** `C:\MarlonScripts\2.3 - Fiscal\estado\modelos-vigentes.json` (`cadeia_opencode`, `cadeia_hermes`, `tier1_go`), gerado pelo detector `scripts/vigia_modelos.py` a partir de `https://models.dev/api.json`. O fiscal verifica a cada 24h por script sem IA (zero token), vê o que saiu/entrou, informa os gestores (`estado/modelos-aviso.md`) e ajusta o fallback respeitando a ordem.
- **Proibido pinar modelo pago caro** em agente, subagente ou config: vale o detector.
- **Contributor que treina nos prompts** (Beam/Iceman Contributor): aprovado para todos os projetos atuais (sem dado sensível). Projeto sensível ganha perfil à parte, configurado sem modelos free.
- **Nomes dos fluxos:** *Fluxo de Modelos Gratis Primeiro* (free infinito → DeepSeek free → Flash pago) e *Fluxo de Modelos Pago Direto* (direto no pago, só por ordem expressa do DEV).


## Tarefa nova do gestor (Fase 3, IF-20261225-011)

**Tarefa nova no seu projeto:** bug ou sub-tarefa → rode `python "C:/MarlonScripts/2.1 - Industries Flow/motor/propor.py" --projeto <P> --tipo bug|subtarefa --titulo "..." --descricao "..." --evidencia "arquivo:linha|teste|ordem" --origem <order_id> --autor <perfil> --perfil <perfil>`; NÃO crie ordem nova nem mexa na fila (contrato em `motor/propor.py`).
Ideia nova, escopo maior, gasto ou mudança de regra → escreva em IDEIAS.md e pergunte ao NMarlon (não use o propor).
Outro projeto: não.
Repetida: o comando devolve a existente.
Limites: 2 por ordem e 3 abertas por projeto; excedente fica registrada e aparece no relatório (IF-20261225-011).
