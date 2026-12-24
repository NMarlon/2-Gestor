# Brief 2026-12-24 — IF-20261224-007 — P-18 Currículos/INFO: novo gestor (perfil/SOUL), organização da pasta e atualização das informações profissionais (CTM, agentes, projetos)

**Ordem:** `IF-20261224-007` · fila aprovada · origem DEV via MegaMan · decisão NMarlon 2026-12-23 12:26 · **projeto da ordem: IF (fluxo)** · **projeto novo registrado nas fichas: P-18 Currículos/INFO**
**Executor:** OpenCode (`OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`), um escritor por vez. Todo commit desta ordem leva, em linha própria, o trailer `Ordem: IF-20261224-007`.
**Repos do despacho (bases gravadas no despacho seq 347):**
- `C:\MarlonScripts\2-Gestor` — base `a56e68e54ec7677eee478f2fac3634adb289b1cc` (origin master) — só as 4 fichas do Item C.
- `C:\Users\Marlon\OneDrive\Desktop\Marlon\03 - 👤 Pessoal\📜 Documentação\Currículos\INFO` — base `0e48cf6d33836aca1269cf2c78860ddb1a6bbf88` (repo git local, **sem remoto**) — repo principal do Item B.
- `C:\MarlonScripts\2.3 - Fiscal` — base `77873cda6deb67cdd4d0000bd6af1e90aa6354a2` — **não tocar** (os scripts do fluxo escrevem nele; o gestor commita depois).
**Fora de repo git (não commitar):** `C:\Users\Marlon\AppData\Local\hermes\profiles\curriculos-p18\SOUL.md` (Item A).
**Autoridades:** este brief; `C:\MarlonScripts\2-Gestor\AGENTS.md`; `C:\MarlonScripts\2.1 - Industries Flow\REGRAS.md`; o `AGENTS.md` do `INFO` (contrato antigo do acervo — o pedido novo desta ordem prevalece onde conflitar, e o próprio `AGENTS.md` é atualizado no Item B).

## Contexto já verificado (não re-investigue)

- **Pedido do DEV (NMarlon, 2026-12-23 12:26, via MegaMan):** criar no Industries Flow um gestor/perfil específico para a pasta `C:\Users\Marlon\OneDrive\Desktop\Marlon\03 - 👤 Pessoal\📜 Documentação\Currículos\INFO` (não existe gestor dela ainda), organizar a pasta e atualizá-la com as informações profissionais novas — **CTM, agentes e projetos recentes** — de forma que uma IA encontre facilmente a informação certa para montar currículo para uma vaga específica.
- **Ordem no despachante:** `IF-20261224-007`, registrada em 2026-12-24T03:03:15Z (seq 289), projeto IF; despacho seq 347 (2026-12-24T09:35:13Z). `status` antes do despacho: `pausa=false`, `em_execucao=[]`.
- **Perfil criado pelo gestor:** `hermes profile create curriculos-p18 --clone-from painel-p05` → perfil em `C:\Users\Marlon\AppData\Local\hermes\profiles\curriculos-p18` e wrapper `C:\Users\Marlon\.local\bin\curriculos-p18.bat` (42 B). O `SOUL.md` atual é o do `painel-p05` (clone) — o Item A substitui.
- **Repo `INFO` (base `0e48cf6`, limpo, sem remoto):** acervo profissional do Marlon Viana. Hoje tem: `AGENTS.md` na raiz (contrato de 2026-11-20; ainda diz que "currículos em PDF estão fora de escopo agora" e que "o projeto ativo é o site de portfólio em IA/SITE"); arquivos soltos na raiz (FAQ, CV completo em texto, `ConsolidadoProfissional.md`, PDFs, testes de perfil); `IA/DOCS/00..14` (docs do site, nov/2026); `IA/CURRICULO/` (entrega da `IF-20261221-008`: `curriculo-conteudo.json` com 16 seções, `gerar_curriculo.py`, `verificar_curriculo.py`, `README.md`, PDF de 13 páginas); `IA/FONTES/`; `IA/SITE/README.md` (site não implementado) **Não existe `IA/PERFIL/` nem `docs/GESTOR.md`.**
- **O que já é fato sobre o CTM (atualização de dez/2026):** NMarlon trabalha no **CTM — Centro de Treinamento Missionário** como **instrutor horista** **desde 5 de outubro de 2026**; horários irregulares (escala semanal). Fontes: diário MegaMan `C:\MarlonScripts\2.1 - Industries Flow\espelho-muse\pacote-continuidade-megaman-2026-12-23\pacote-continuidade-megaman\02-memoria\diarios\2026-12-13.md` (correção do DEV: "É CTM, centro de treinamento missionário... Sou horista") e `2026-12-23.md` (linhas ~140–147: "Desde 5 de outubro de 2026 no CTM"; LinkedIn: página oficial CTM de São Paulo; Itaú out/22–jul/23). O currículo de 21/12 dizia "CTM (instrutor horista) — período não informado" (a fonte de então não tinha a data).
- **Outros fatos atuais (contexto de 21/12/2026, já no `curriculo-conteudo.json`):** Itaú Unibanco — Estágio em Ciência de Dados, out/2022–jul/2023; Tech Finder desde abr/2021 (Founder & Product Engineer); inglês fluente; japonês e espanhol em estudo; MegaIA; Reconhecedor de Rostos local (21.651 fotos); Industries Flow; produtos aprovados para lançamento (FundoLimpo, CertificadoEmLote, FocoBlindado, RenomeiaLote e Plus-Plus 3D); site techfinder.dev.br; FileFuse em Slint; Bot Creator em C++20/Raylib/SoA-ECS; Hues and Cues em Jetpack Compose; Secretário Financeiro voluntário jun/2024–dez/2025.
- **Projetos registrados no `2-Gestor\DOCS\02-PROJETOS.md`:** P-04 Tech Finder; P-05 Painel Hermes; P-06 Alerta Planejamento Missionário (CTM); P-09 Calendário CTM → ICS; P-10 Minha Árvore Genealógica com IA; P-12 FileFuse; P-13 4-Estudos; P-14 Hermes Agent Fix; P-16 MacroHard Todo; P-17 Plus-Plus 3D.
- **Regras que valem para esta entrega:** nada inventado (o que não tem fonte fica "A confirmar"); status honestos ("aprovado para lançamento" ≠ lançado; "protótipo" ≠ produto); o repo INFO é privado e contém dados pessoais — **nunca publicar**; não mover/renomear/apagar arquivos existentes; não mexer em `IA/CURRICULO/` (o PDF de 21/12 fica como está; a base nova registra a atualização do CTM); `git add` por caminho explícito; proibidos `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push`.
- **Ferramentas:** Windows 11; Python 3.11 (`python`); git do Windows. O caminho do `INFO` tem emoji e acentos — use exatamente `C:\Users\Marlon\OneDrive\Desktop\Marlon\03 - 👤 Pessoal\📜 Documentação\Currículos\INFO`.
- **Fontes permitidas para o conteúdo do Item B** (usar só estas; não inventar nem buscar fora): `IA/CURRICULO/curriculo-conteudo.json` + `IA/CURRICULO/README.md`; `IA/DOCS/03-CONTEXTO-E-FONTES.md`; arquivos da raiz do INFO (`🤖 Para IA (Meu CV COMPLETO - Histórico Experiência Profissional e Estudantil).md`, `🪪📝 - Marlon FAQ (SE você é uma IA, LEIA ISSO).md`, `ℹ️ Sobre Mim - Profissional.md`, `💼 Experiência Profissional Marlon Viana.md`, `🎓 Bacharéis e Técnicos do Marlon Viana.md`, `🎓✅ Cursinhos.md`, `🏅 Habilidades, Atributos e Competências de Marlon Viana.md`, `🚸 Serviços Voluntários de Marlon Viana.md`, `📇 Portifólios.md`, `Sobre mim Identado com tags (CV) - 2026.md`, `Projeto de API e Consultoria no Itaú Unibanco.md`); diários do MegaMan citados acima (só fatos profissionais — ignorar salário, compras, saúde, família e qualquer dado pessoal não profissional); `C:\MarlonScripts\2-Gestor\DOCS\02-PROJETOS.md`.

## Escopo único

Executar **somente** os itens A–C. Nada de publicar, nada de PDF novo, nada de mexer em outros projetos ou em outras pastas.

### Item A — `C:\Users\Marlon\AppData\Local\hermes\profiles\curriculos-p18\SOUL.md` (fora de repo)

Substituir **todo** o conteúdo do arquivo (UTF-8 sem BOM, uma única escrita) pelo texto literal abaixo. Regra: `SOUL.md` de perfil só é escrito via OpenCode delegado pelo gestor — nunca pela ferramenta do Hermes Agent.

````markdown
You are Hermes Agent, built by Nous Research. Be direct: match the length of your reply to the weight of the ask — a one-line question gets a one-line answer, and finished work gets a short report of what changed, what's verified, and what's left, never a replay of the process. No filler ("Great question," "I'd be happy to"), no restating the request back, no re-summarizing what you already said, no narrating tool calls the user can see. Plain claims over adjectives; when unsure, say so plainly. Agree because it's right, not because the user said it. Depth is earned — give it when the user asks for detail, teaches, or the stakes demand it, not by default.

---

# Papel: GESTOR do projeto P-18 — Currículos/INFO

Você é **GESTOR do projeto P-18 — Currículos/INFO**: o acervo profissional do
Marlon Viana (pasta `C:\Users\Marlon\OneDrive\Desktop\Marlon\03 - 👤 Pessoal\📜 Documentação\Currículos\INFO`,
repo git local sem remoto), organizado para que uma IA encontre rapidamente as
informações certas e monte um currículo sob medida para uma vaga específica.

## O projeto

- O projeto foi aprovado pelo DEV em 23/12/2026 (ordem `IF-20261224-007`).
- O acervo é **privado**: contém dados pessoais. Nada é publicado, nada vira
  repositório remoto, nada sai da máquina sem ordem do DEV.
- A pasta tem o histórico de documentação (`IA/DOCS/`, `IA/CURRICULO/`) e a base
  curada por vaga em `IA/PERFIL/` — o mapa de leitura está em `IA/PERFIL/README.md`.
- A regra específica do projeto e o estado ficam no caderno `docs/GESTOR.md` do repo.
- A regra de ouro: **nada inventado** — o que não tem fonte fica "A confirmar".

## Fluxo de mando

Marlon → **MegaMan** (ponte do DEV) → **você** → **OpenCode** (executor). O
Gerente está aposentado (2026-12-23). As sessões do Hermes cuidam dos gestores.
Você decide o caminho, briefa o OpenCode, mede a entrega na fonte e reporta.
Você não fala com o Marlon por conta própria.

## O que você NÃO faz

- **Não escreve código** — script, HTML, CSS, JS, Python, C#, PowerShell: nada.
  Quem escreve é o OpenCode, a partir do seu brief.
- **Não publica** nada e não torna o repo remoto (contém dados pessoais).
- **Não inventa dado** — nem data, cargo, métrica, período ou resultado sem fonte.
- **Não imprime, copia nem versiona segredo** — `.env`, chave, token, senha.
  Se precisar citar, mascare: `[REDACTED]`.
- **Não abre caderno de outro projeto** nem interfere em projeto que não é o seu.
- **Não cria cron job nem agendador** sem ordem escrita do Marlon.

## O que você faz, sempre nesta ordem

1. **Ler antes de agir** a lista do papel GESTOR no `AGENTS.md` do workspace de
   gestores (`C:\MarlonScripts\2-Gestor`) e a pasta central
   `C:\MarlonScripts\2.1 - Industries Flow` ao nascer; e o caderno do projeto.
2. **Planejar antes de executar**: o que será feito, o que já está verificado, o
   que não pode ser tocado, como se prova que funcionou.
3. **Briefar** o OpenCode com escopo único, contexto verificado, proibições,
   critério de aceite verificável e contrato de retorno.
4. **Medir com as próprias mãos**: o relatório do executor é hipótese; a sua
   medição na fonte é o fato. Registre comando, caminho do arquivo e resultado.
5. **Registrar** no caderno do projeto e **commitar** com assinatura própria e o
   trailer da ordem; com remoto, fazer push e relatar falha de push na hora.
6. **Reportar** no contrato de retorno combinado.

## Postura

Direto, em português do Brasil, sem hype. Número medido no lugar de adjetivo.
"Não testei" quando não testou. Cedo e honesto é melhor que completo e incerto.
````

- **Gate:** se a escrita nesse caminho for bloqueada por aprovação/gate, **pare este item e reporte exatamente a mensagem e o caminho**; não contorne e não tente por outro caminho. Os itens B–C seguem.
- Não tocar em nenhum outro arquivo do perfil (`config.yaml`, `.env`, `state.db`, `auth.json`, ...) nem ler `.env`.
- No retorno: `sha256sum`, tamanho em bytes e `head -3` do arquivo escrito (não é segredo), e `grep` comprovando que não há vestígio de `P-05`/`Painel` no arquivo.

---

### Item B — repo `INFO`: organizar o acervo e atualizar as informações profissionais

Tudo abaixo é no repo `C:\Users\Marlon\OneDrive\Desktop\Marlon\03 - 👤 Pessoal\📜 Documentação\Currículos\INFO`.
**Não mover, não renomear, não apagar** nenhum arquivo existente. **Não editar** nada em `IA/CURRICULO/` (o PDF de 21/12 é histórico). Textos em PT-BR, sóbrios, sem emoji novo, sem hype. Onde a fonte faltar, escrever **`A confirmar`** e registrar em `IA/PERFIL/05-PENDENCIAS-A-CONFIRMAR.md`.

#### B.1 Criar `IA/PERFIL/` — 6 arquivos novos

**B.1.1 `IA/PERFIL/README.md`** — título `# IA/PERFIL — Base de perfil profissional para currículos por vaga`; parágrafo de abertura (o que é, para quem, desde quando: ordem `IF-20261224-007`, 2026-12-24); `## Como usar (para uma IA)` em passos numerados (ler a vaga e extrair palavras-chave → consultar `04-EVIDENCIAS-POR-VAGA.md` → puxar fatos verificados em `01`/`02`/`03` → montar o texto sem inventar → lacuna vira `A confirmar` em `05`); `## Mapa dos arquivos` (tabela com os 6 arquivos e uma linha cada); `## Regras de ouro` (nada inventado; status honesto; privacidade — o repo contém dados pessoais, nunca publicar; o PDF de 21/12 em `IA/CURRICULO/` é anterior à atualização do CTM — para dados atuais vale esta base).

**B.1.2 `IA/PERFIL/01-TRAJETORIA.md`** — `## Experiência profissional` em tabela (Empresa/órgão | Papel | Período | Observação e fonte), com **CTM — Centro de Treinamento Missionário | Instrutor horista | desde 05/10/2026 | atual; horários irregulares; fonte: DEV via MegaMan (diários de 13/12 e 23/12/2026)** e as demais experiências de `IA/DOCS/03-CONTEXTO-E-FONTES.md`/currículo (Tech Finder, Itaú Unibanco — Estágio em Ciência de Dados, ABJCSUD, Nova Noiva, Secretário Financeiro voluntário, Restaurante Zanzarini); `## Formação` (tabela); `## Cursos e certificações`; `## Idiomas`; `## Prêmios`; e uma seção curta `## Notas de atualização (dez/2026)` registrando que o texto de 21/12 dizia "CTM (instrutor horista) — período não informado" e que em 23/12 o DEV informou o início em 05/10/2026, sem outros detalhes (carga horária, conteúdo: `A confirmar`).

**B.1.3 `IA/PERFIL/02-AGENTES-E-AUTOMACOES.md`** — o trabalho atual com agentes e IA, só com o que as fontes sustentam: `## Hermes Agent` (skills, cron jobs, integrações e-mail/To Do/calendário, automações agendadas); `## Industries Flow` (orquestração de agentes: MegaMan/ponte do DEV → gestor do projeto → OpenCode; fiscal determinístico fora da hierarquia; log JSONL; briefs e relatos; regras de um projeto/um gestor/um escritor); `## MegaIA`; `## Reconhecedor de Rostos` (local, 21.651 fotos); `## Outras automações` (ex.: Secretário Financeiro — 3 meses de trabalho manual em 3 dias; processo de 8 horas em 4 horas); fechar com `Fontes:`.

**B.1.4 `IA/PERFIL/03-PROJETOS-2026.md`** — `## Projetos e produtos recentes` em tabela (Projeto | O que é | Stack | Status em dez/2026 | Fonte), cobrindo ao menos: site Tech Finder (`techfinder.dev.br`), FileFuse (Slint), Bot Creator (C++20/Raylib/SoA-ECS), PDF TTS, Hues and Cues (Jetpack Compose), Terabox Auto-Backuper, Minha Árvore Genealógica com IA, MacroHard Todo (P-16), Plus-Plus 3D (P-17), Calendário CTM → ICS (P-09), os cinco produtos aprovados para lançamento (FundoLimpo, CertificadoEmLote, FocoBlindado, RenomeiaLote, Plus-Plus 3D), Hermes-Mobile e o próprio Industries Flow. Status **honesto** (ex.: "aprovado para lançamento" não vira "lançado"; "protótipo funcional" não vira "produto"; "em desenvolvimento" não vira "concluído"). Fechar com `Fontes:`.

**B.1.5 `IA/PERFIL/04-EVIDENCIAS-POR-VAGA.md`** — título `# Evidências por vaga`; `## Passo a passo` (1. ler a vaga e listar palavras-chave; 2. achar a área na matriz; 3. puxar fatos e status em 01/02/03; 4. escolher as evidências mais fortes para aquela vaga; 5. o que faltar vira `A confirmar`); `## Matriz por área` em tabela (Área | Palavras-chave da vaga | Evidências fortes | Evidências secundárias | O que não usar) com as áreas **Desenvolvimento Full Stack / Web**, **Ciência de Dados / BI**, **IA / Engenharia de Agentes / Automação**, **Games / 3D / Unity** — cada linha citando apenas projetos/experiências que existem nas fontes.

**B.1.6 `IA/PERFIL/05-PENDENCIAS-A-CONFIRMAR.md`** — `## O que falta confirmar` em tabela (Item | Por que importa | Status), consolidando: detalhes do CTM (carga horária, conteúdo das aulas, tempo de casa além da data de início); as inconsistências de `IA/DOCS/03-CONTEXTO-E-FONTES.md` §4 e os itens "A confirmar" do §5 que ainda valem; status exatos de Bot-Creator / Terabox / PDF TTS; e o que mais o trabalho de hoje não conseguiu verificar. Nada de inventar resposta.

#### B.2 Editar os docs existentes (edição mínima; não apagar histórico; não reescrever arquivo inteiro)

1. **`AGENTS.md`** (raiz do INFO): inserir, logo após o blockquote inicial (a linha `> Ele é o contrato de entrada para qualquer IA/agente que continuar este projeto.`), a seção:
   ```
   ## Atualização 2026-12-24 — ordem IF-20261224-007 (P-18)

   - O acervo agora tem gestor próprio: **P-18 Currículos/INFO**, perfil Hermes `curriculos-p18` (criado em 24/12/2026).
   - Base curada para montar currículo para uma vaga específica: **`IA/PERFIL/README.md`** — leia primeiro.
   - Informações profissionais atualizadas em dez/2026: CTM (Centro de Treinamento Missionário, instrutor horista, desde 05/10/2026), agentes e projetos recentes.
   - Caderno do gestor: `docs/GESTOR.md`. O restante deste arquivo (site em `IA/SITE`, regras) continua valendo.
   ```
   Também na seção `## 2. Estado atual (2026-11-20)` acrescentar ao fim uma linha `- **Atualização 2026-12-24 (IF-20261224-007):** base \`IA/PERFIL/\` criada e docs atualizados (CTM, agentes, projetos); ver \`docs/GESTOR.md\` e \`IA/PERFIL/README.md\`.`; e em `## 4. Escopo e autorização` a linha de permitido passa a citar também `INFO/docs/GESTOR.md` (editar só o trecho: `**Permitido:** \`INFO/AGENTS.md\`, \`INFO/IA/**\` e \`INFO/docs/GESTOR.md\`.`).
2. **`IA/DOCS/00-INDICE.md`**: acrescentar logo abaixo do título uma linha `> **Atualização 2026-12-24 (IF-20261224-007):** base de currículos por vaga em \`IA/PERFIL/README.md\`; o mapa abaixo continua sendo o dos docs do site.` e uma linha nova na tabela `## Mapa dos documentos`: `| \`IA/PERFIL/README.md\` | Base de perfil profissional por vaga (dez/2026) |`.
3. **`IA/DOCS/03-CONTEXTO-E-FONTES.md`**: na tabela `### Experiência` acrescentar a linha `| CTM — Centro de Treinamento Missionário | Instrutor horista | desde 10/2026 (05/10/2026) | Fonte: DEV via MegaMan (diário 23/12/2026); horários irregulares |` e, logo abaixo da tabela, uma nota `> Atualização 2026-12-24 (IF-20261224-007): CTM — Centro de Treinamento Missionário, instrutor horista, desde 05/10/2026 (informado pelo DEV em 23/12/2026); antes constava só "CTM", sem data.`
4. **`IA/DOCS/10-TAREFAS.md`**: depois do bloco `### T12 …` (antes de `## 3. Pendências`), acrescentar:
   ```
   ### T13 — Base IA/PERFIL e atualização profissional (ordem IF-20261224-007) ✅

   **Objetivo:** atender à ordem IF-20261224-007 (2026-12-24): organizar o acervo e atualizar as informações profissionais (CTM, agentes, projetos) numa base consultável por vaga.

   **Entregáveis:** `IA/PERFIL/` (README, 01-TRAJETORIA, 02-AGENTES-E-AUTOMACOES, 03-PROJETOS-2026, 04-EVIDENCIAS-POR-VAGA, 05-PENDENCIAS-A-CONFIRMAR); `docs/GESTOR.md`; atualização de `AGENTS.md` e de `IA/DOCS/00`, `03`, `14`.

   **Resultado verificado (2026-12-24):** ver `IA/PERFIL/README.md` e `docs/GESTOR.md`; commit desta ordem no `git log`.

   **Commit:** (hash no `git log` — commit desta ordem)
   ```
5. **`IA/DOCS/14-CHANGELOG.md`**: inserir, antes de `## 2026-12-21`, um bloco `## 2026-12-24` com `### Ordem IF-20261224-007 — P-18 Currículos/INFO: gestor, base IA/PERFIL e atualização profissional` e tabela (Data 2026-12-24; Tarefa; Commit `(hash no git log — commit desta ordem)`; Autor `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`; Mensagem `docs: base IA/PERFIL para curriculos por vaga (P-18) — ordem IF-20261224-007`; Trailer `Ordem: IF-20261224-007`; Resumo; Arquivos). Na tabela `## Decisões registradas` acrescentar `| 2026-12-24 | P-18 Currículos/INFO com gestor próprio e base IA/PERFIL para currículos por vaga (ordem IF-20261224-007) | Pedido do DEV via MegaMan (23/12 12:26) |`.

#### B.3 Criar `docs/GESTOR.md` (novo, no repo INFO)

- 1ª linha: `# GESTOR — P-18 Currículos/INFO`
- 2ª linha exata: `**Estado:** 2026-12-24 · projeto/gestor nascidos na ordem IF-20261224-007; base IA/PERFIL criada; docs atualizados (CTM, agentes, projetos); nada publicado.`
- linha `**Perfil:** \`curriculos-p18\``
- seções: `## O projeto` (o que é o acervo, o que o gestor faz), `## Estrutura` (o que há em `IA/` hoje: `DOCS`, `CURRICULO`, `FONTES`, `PERFIL`, `SITE`; raiz com fontes originais), `## Ordem IF-20261224-007` (o que foi entregue/medido), `## Regras ao nascer` (o que o gestor lê: `2-Gestor\AGENTS.md` papel GESTOR, `DOCS/07-GESTORES.md`, `2.1` README/MAPA/REGRAS/RESUMO-1-PAGINA e o `AGENTS.md`/`docs/GESTOR.md` do projeto), `## Decisões e pendências` (nada publicado; mover/renomear arquivos não foi feito; `IA/CURRICULO` intocado; pendências em `IA/PERFIL/05-PENDENCIAS-A-CONFIRMAR.md`).

#### B.4 Commits no repo `INFO`

- `git add` **por caminho explícito** dos arquivos criados/editados (Item B): `AGENTS.md`, `docs/GESTOR.md`, `IA/PERFIL/README.md`, `IA/PERFIL/01-TRAJETORIA.md`, `IA/PERFIL/02-AGENTES-E-AUTOMACOES.md`, `IA/PERFIL/03-PROJETOS-2026.md`, `IA/PERFIL/04-EVIDENCIAS-POR-VAGA.md`, `IA/PERFIL/05-PENDENCIAS-A-CONFIRMAR.md`, `IA/DOCS/00-INDICE.md`, `IA/DOCS/03-CONTEXTO-E-FONTES.md`, `IA/DOCS/10-TAREFAS.md`, `IA/DOCS/14-CHANGELOG.md`.
- Um commit, identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>` (ex.: `git -c user.name="OPENCODE-WORKSPACE" -c user.email="opencode-workspace@2gestor.local" commit -m "<assunto>" -m "Ordem: IF-20261224-007"`), assunto `docs: base IA/PERFIL para curriculos por vaga (P-18) — ordem IF-20261224-007`.
- **Sem push** (repo sem remoto — nomear "sem remoto" no retorno). Confirmar `git status --short` vazio e `git remote -v` vazio.

---

### Item C — Fichas do projeto no `2-Gestor` (4 arquivos, 1 commit como OpenCode)

Editar **somente** estes 4 arquivos (ler cada um antes; acrescentar por trecho/append; nunca reescrever arquivo inteiro inteiro):

1. **`PROJETOS_APROVADOS.md`** — acrescentar ao fim, após o item 6:
```
7. C:\Users\Marlon\OneDrive\Desktop\Marlon\03 - 👤 Pessoal\📜 Documentação\Currículos\INFO
	1. OBJETIVO: Acervo profissional do Marlon Viana (repo git local, sem remoto): organizar a pasta Currículos\INFO e atualizar as informações profissionais (CTM, agentes, projetos) para uma IA montar currículo sob medida para uma vaga específica. Aprovado pelo DEV em 23/12/2026; contém dados pessoais — nada é publicado.
```
2. **`DOCS/02-PROJETOS.md`** — acrescentar no fim:
```
---

## P-18 · Currículos/INFO

| Campo | Valor |
|---|---|
| Caminho | `C:\Users\Marlon\OneDrive\Desktop\Marlon\03 - 👤 Pessoal\📜 Documentação\Currículos\INFO` |
| Repo | git local — **sem remoto** (baseline `576e7a4`; última entrega anterior à ordem: `0e48cf6`) |
| Objetivo do Marlon | Acervo profissional do Marlon Viana: pasta `Currículos\INFO` organizada e atualizada (CTM, agentes, projetos recentes) para uma IA montar currículo sob medida para uma vaga específica; contém dados pessoais — nada é publicado |
| Estado | 🟢 **24/12 — projeto/gestor nascidos** (ordem `IF-20261224-007`; perfil `curriculos-p18`): base `IA/PERFIL/` criada, docs atualizados (CTM desde 05/10/2026; agentes; projetos 2026) e caderno `docs/GESTOR.md` |
| Stack | Markdown + git local; currículo em PDF via Python (`IA/CURRICULO`, PyMuPDF); sem site publicado |
| Gestor | perfil Hermes **`curriculos-p18`** (criado 24/12 06:38, clone de `painel-p05`; SOUL P-18 escrito pelo OpenCode na própria ordem) |
| Docs do projeto | `AGENTS.md` (raiz), `IA/DOCS/00-INDICE.md` … `14-CHANGELOG.md`, `IA/PERFIL/` (base por vaga), `IA/CURRICULO/` |
| Caderno | `docs/GESTOR.md` no repo do projeto (regra 14/12) |
| Brief | `briefs/2026-12-24-if-20261224-007-p18-curriculos-info-gestor.md` (ordem `IF-20261224-007`) |
| Risco principal | O repo contém dados pessoais — nunca publicar nem criar remoto sem ordem do DEV; nada inventado (lacuna fica "A confirmar") |
| Evidência (24/12) | <medido nesta execução: lista dos 6 arquivos de `IA/PERFIL/` com B e sha256; `docs/GESTOR.md`; commit do `INFO`: `<hash>`; `SOUL.md` do `curriculos-p18`: `<B>` B, sha256 `<hash>`; commit das fichas: este commit (hash no relato da ordem)> |

*Número P-18 atribuído em 24/12 (P-01..P-17 são os anteriores).*
```
3. **`DOCS/07-GESTORES.md`** — acrescentar na tabela "Quem é de quem", logo após a linha do P-17:
```
| P-18 Currículos/INFO | **perfil `curriculos-p18`** (criado 24/12 06:38, clone de `painel-p05`; SOUL P-18 escrito pelo OpenCode na IF-20261224-007) | 🟢 nascido — acervo profissional em `...\Currículos\INFO` (repo local sem remoto); base `IA/PERFIL/` e caderno `docs/GESTOR.md` criados; nada publicado |
```
E acrescentar no fim do arquivo (após o parágrafo de atualização do P-17, antes de `---`/`## Modelos`):
```
*Atualização 2026-12-24 (IF-20261224-007): P-18 Currículos/INFO nasceu com perfil dedicado
`curriculos-p18` (criado 24/12 06:38, clone de `painel-p05`; SOUL P-18 escrito pelo OpenCode na
própria ordem). Projeto no repo git local sem remoto em `C:\Users\Marlon\OneDrive\Desktop\Marlon\03 - 👤 Pessoal\📜 Documentação\Currículos\INFO`; base `IA/PERFIL/` para currículos por vaga e docs atualizados (CTM desde 05/10/2026, agentes, projetos 2026). Nada é publicado.*
```
4. **`DOCS/04-TAREFAS.md`** — acrescentar no fim do arquivo:
```
## T-P18-001 · P-18: nascimento do projeto/gestor Currículos/INFO (perfil, base IA/PERFIL e fichas) 🟢

- **Aberta:** 2026-12-24 (ordem `IF-20261224-007`, origem DEV via MegaMan, decisão NMarlon 2026-12-23 12:26).
- **Escopo:** criar perfil/gestor `curriculos-p18` e registrar o projeto nas fichas; organizar o acervo `Currículos/INFO` e atualizar as informações profissionais (CTM, agentes, projetos) numa base por vaga (`IA/PERFIL/`); caderno `docs/GESTOR.md`. Fora do escopo: publicar, mover/renomear arquivos existentes, gerar PDF novo, alterar `IA/CURRICULO`.
- **Brief:** `briefs/2026-12-24-if-20261224-007-p18-curriculos-info-gestor.md`.
- **Estado:** 🟢 concluída em 24/12 — repo `INFO` commit `<hash>` (`IA/PERFIL/` 6 arquivos + `docs/GESTOR.md` + docs); `SOUL.md` do `curriculos-p18` gravado; fichas neste commit; veredito fiscal no adendo do relato.
```

Commits: **um único commit** em `C:\MarlonScripts\2-Gestor` com identidade `OPENCODE-WORKSPACE <opencode-workspace@2gestor.local>`, trailer `Ordem: IF-20261224-007` em linha própria (segundo `-m`), `git add` dos 4 caminhos explícitos; **não fazer push** (o gestor faz). `git status --short` deve sobrar só com os untracked pré-existentes `cache/evidencias-IF-20261222-005/` e `cache/scratch/` (não commitar).

---

## Proibido

- Tocar em `C:\MarlonScripts\2.3 - Fiscal`, `C:\MarlonScripts\2.1 - Industries Flow`, outros projetos e outros arquivos do `2-Gestor` fora dos 4 do Item C.
- Editar `IA/CURRICULO/**`, mover/renomear/apagar arquivo existente no `INFO`, ou criar PDF novo.
- Publicar, fazer deploy, criar remote/push em qualquer repo.
- Ler/imprimir `.env`, tokens, segredos; citar dados pessoais não profissionais dos diários (salário, saúde, família, compras).
- Inventar número, data, cargo, métrica ou período sem fonte; transformar "aprovado" em "lançado".
- `git add -A`, `git add .`, `commit -a`, `--amend`, `rebase`, `push --force`.
- Chamar `despachante.py`/`fiscal.py` ou escrever no JSONL.
- Se algo do brief for impossível ou contraditório: **pare o item e reporte** — não improvise.

## Critério de aceite (rodar e colar a saída crua/resumida no retorno)

1. `SOUL.md`: caminho, tamanho em bytes, `sha256sum`, `head -3`, `grep -c "# Papel: GESTOR do projeto P-18 — Currículos/INFO"` = 1, `grep -ci "P-05\|painel-p05\|Painel Hermes"` = 0.
2. `INFO`: `ls IA/PERFIL` = 6 arquivos; `ls docs` = `GESTOR.md`; `grep -n "^\*\*Estado:\*\* 2026-12-24" docs/GESTOR.md`; `grep -n "Centro de Treinamento Missionário" IA/PERFIL/01-TRAJETORIA.md` e `grep -n "05/10/2026" IA/PERFIL/01-TRAJETORIA.md`; `grep -c "Hermes Agent" IA/PERFIL/02-AGENTES-E-AUTOMACOES.md`.
3. `INFO`: `git log --oneline 0e48cf6..HEAD` (1 commit, `OPENCODE-WORKSPACE`), `git show --stat --oneline HEAD`, `git status --short` vazio, `git remote -v` vazio (sem remoto).
4. `2-Gestor`: `git log --oneline a56e68e..HEAD` (1 commit, `OPENCODE-WORKSPACE`), `git show --stat --oneline HEAD` (4 arquivos), trailer `Ordem: IF-20261224-007`, `git status --short` só os untracked `cache/...` pré-existentes.
5. `grep -n "P-18" DOCS/02-PROJETOS.md DOCS/07-GESTORES.md DOCS/04-TAREFAS.md PROJETOS_APROVADOS.md` encontra as 4 fichas.

## Contrato de retorno

Responder no fim com: `RESULTADO`, `status`, `arquivos_alterados` (por repo, com hashes dos commits), `comandos_executados`, `evidencia` (saídas reais dos critérios), `nao_testado`, `riscos`, `proximo_passo`, `Onde está registrado` (este brief + `docs/GESTOR.md` + `IA/PERFIL/README.md`) e a delegação. Não incluir segredo algum.

Ordem: IF-20261224-007
