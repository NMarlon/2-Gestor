

2026-11-19
Meu objetivo é deixar a criação de projetos o mais autônoma que possível, a ideia é: Eu vou trabalhar, enquanto a IA cria um projeto INTEIRO do zero, quando eu voltar, gostaria de ver pronto, com todos os detalhes no nível de um "AAA" (pegando exemplo do termo de jogos, "triplo A"), pra então eu só ajustar o que precisar.


2026-11-22
Eu estou contente com o resultado, vou continuar usando o Hermes Agent como sendo o gestor e o OpenCode como sendo o executor. Isso está funcionando de forma incrivelmente bem e está realmente exigindo menos do meu contato humano e funcionando mais de forma mais autônoma, sem a minha intervenção constante.


2026-12-25 
Tentando Implementar Sistema Autônomo de Desenvolvimento, ainda ajustando algumas arestas, coisas que não são muito claras, regras que a IA que está acima ainda não entendeu, até que fique super autônomo.

O fluxo que agora chamo de Industries Flow está  sendo razoavelmente bem, mas com alguns furos e alguns buracos.

Penso em simplificar o fluxo, nas seguintes bases:
1. A Lista de tarefas/projetos à Executar
	1. Uma tarefa atrás da outra, bem simples.
	2. SE terminar a lista, o MegaMan deverá receber uma notificação para me avisar 
2. PERGUNTAS dos agentes abaixo, OU são respondidas pelos agentes majores (ex.: Executores perguntam aos Gestores e os Gestores respondem), OU chega pra mim (as coisas de gosto e risco pra eu responder), mas isso não deve ser um impedimento para o fluxo. O fluxo DEVE continuar após cada pergunta que precisar do User (porque até o User responder, vai demorar, e ele tem continuar trabalhando)
3. TUDO documentado de forma simples e clara e completa em seus respectivos projetos, assim, se algo acontece, qualquer outra IA pode continuar de onde parou só lendo os arquivos das docs. 

O resto além disso, é ramo e aparação de aresta disso. Mas essa é a base.

Regras: 
1. A IA que passar minhas informações para os Gestores (Agora o Muse (MegaMan), penso em virar o próprio Hermes Agente), DEVE passar MINHAS palavras também, letra por letra para o fluxo
2. Os Gestores TEM autoridade pra adicionar SUB-TAREFAS ao seu projeto/tarefa *(Nota 2026-12-26, ordem `IF-20261226-008`: sub-tarefa/bug do gestor: via `2.1 - Industries Flow/motor/propor.py` (`07-GESTORES.md`, "Tarefa nova do gestor"); não vira ordem na fila sem aprovação do DEV.)*
	1. Se os Gestores descobrirem que tem um bug, eles TÊM autonomia pra adicionar no Industries Flow a tarefa pra ser corrigida, porém 
3. Isso implica que, em poucas linhas, deve ter nas regras dos Gestores O QUE eles devem fazer quando tiverem mais tarefas. (nesse caso, OU perguntar ao User, OU adicionar ao fluxo pra ser ajustado, se é que já não foi)

# IMPORTANTE!! (OFICIAL)
---
## Princípios e regras de aplicação:
1. Preciso de dinheiro pra me sustentar
2. Todos os projetos que puderem, têm que se transformar em uma forma comercializável, ou um app, ou um site, etc.
3. DEVE ser algo simples e intuitivo, pra que qualquer pessoa, até uma criança consiga entender e usar a proposta (ou projeto que será desenvolvido) com facilidade
4. Deve ser profissional e atrativo
5. DEVE ter um plano de negócio, desde o consumo aproximado de tokens para a criação, público alvo, plataforma usada, valor mínimo de investimento, como está o mercado, como estará o mercado no futuro, prospecção de análise de aderência, planejamento de desenvolvimento, tecnologias que serão usadas, até a satisfação do consumidor final 
6. Deve-se sempre prezar pela qualidade, praticidade, facilidade, simplicidade, o melhor desempenho, confiável e seguro, testado contra os possíveis principais bugs
7. TUDO deve estar documentado, e essa documentação organizada, para ser um mapa para que qualquer IA que vá desenvolver, possa saber o que ler para encontrar, possivelmente, SEM precisar ler TODA a documentação (enconomizando tokens)
8. DEVE se ter prioridade para os projetos de maior rentabilidade e maiores chances de sucesso
9. SEMPRE ao fazer um plano, pesquise bem na internet para desenvolver com os melhores métodos em cada espectro.
10. Procure também ter novas boas ideias para implementar os projetos, para fazê-lo progredir nos nossos propósitos e ser algo ainda mais bom. Registre e documente essas ideias num arquivo específico pra isso.
	1. Se TODAS as tarefas e bugs etc tiverem sido terminados e resolvidos, essas ideias são a próxima coisa para analisar, pesquisar, pedir aprovação (minha, do dev), e então aprovado, seguir os procedimentos para executar.  
11.  Registre os princípios e direcionamento, e boas práticas, esses registros devem ser ter princípios vivos, que mantenham o projeto ativo e se adaptando à realidade, se auto-aperfeiçoando, por essas experiências




### Das boas práticas das IAs
1. Pesquise na internet regularmente sobre os problemas, e sobre melhores práticas, assim economizando tokens e ainda desenvolvendo melhor
2. Por isso também DEVE-SE ter SEMPRE registrado TODO erro e seus aprendizados de cada erro, para que assim, as próximas IAs NÃO caiam no mesmo erro.
3. Mantenha as DOCS ATUALIZADAS
4. O GESTOR pode ler as docs do projeto da raiz do respectivo projeto
5. O DEV DEVE ser avisado (pode ser à posteriori, mas deve) de quaisquer limitações em relação ao propósito, objetivo do projeto, limitações ou entraves em relação à direção a qual deveria seguir e onde está, ou à quaisquer coisas que ache que o DEV não sabe, mas deveria saber para trazer o melhor para a humanidade, ao próximo, ao DEV e para o projeto.
6. Sempre fazer Commit após cada término funcional de uma tarefa, ou quando acharem melhor. Para que, quando tiver um problema, tenha como voltar, sem preocupações.
	1. Cuidado com commitar arquivos muito grandes (como vídeos, muitas fotos), uso plano gratuito do GitHub, ele não foi feito pra isso.
7. SE é um sistema sem GitHub (como sites em wordpress), tem que ter uma forma de fazer backup do projeto, se não houver nada na documentação falando sobre isso, pergunte ao DEV onde deve estar os backups daquele projeto. 
	1. Porém, ainda assim, a documentação do projeto e outros arquivos base desse tipo, scripts que a IA usa etc, DEVE estar num repositório do GitHub, deve ser criado um se não houver.
8. SEMPRE tenha certeza que tem um último backup/commit feito antes de começar à modificar, para não perder nada do que já foi feito, antes do próximo trabalho. O executor (OpenCode), deve manter atualizado um arquivo com os backups, para que assim também, não precise reabrir no navegador e gastar tokens e tempo verificando algo que já foi registrado e é só ler.
9. Ao iniciar um novo projeto, OBRIGATORIAMENTE deve seguir o protocolo de: "./Instrução Básicas de Novo Projeto para os Agentes Executores.md" para os agentes executores do novo projeto. 
10. (Válido tanto para o GESTOR, quanto para o OpenCode (EXECUTOR)), Leia como usar subagentes em: "./Específicos/Do uso de Subagentes.md"
11. SEMPRE que for criar algo em Python que NÃO PRECISE usar o CMD, use pythonw, para que não fique piscando uma janela incomodando meu uso. 
12. SE for algo que fique ligado AO VIVO de plano de fundo, SEMPRE crie uma função Tray Icon para que possa visualizar os status (Ativo, desconectado etc) e tenha como "SAIR".


#### Para Sites Wordpress
---
1. Entra no Backup do GitHub: 
	1. TEMA: wp-content/themes/{o-tema}/
	2. Plugins próprios (se houver): `wp-content/plugins/seu-plugin/`, `wp-content/mu-plugins/`
	3. Um **`.gitignore` rigoroso** 
		1. Core do WordPress (`wp-admin/`, `wp-includes/`, arquivos raiz do WP)
		2. Plugins e temas de terceiros (a menos que você faça um patch pontual muito específico e controlado)
		3. `wp-content/uploads/` (imagens/mídia pesadas)
		4. `wp-config.php`, arquivos `.env`, caches, `node_modules/` e `vendor/` (se usar build)
	4. um _manifest_ leve de versão/notas de alteração (ex.: `CHANGELOG.md` ou snapshot estrutural leve).
2. Para os backups do Wordpress, eles DEVEM estar linkados à uma conta na nuvem, provavelmente Google Drive ou OneDrive (ou se autorizado pelo DEV para o projeto, TAMBÉM no próprio computador local aqui). 
3. SE houver backups no servidor local do próprio site, remova-o, para que a hospedagem tenha espaço para as coisas do próprio site. (À menos que o DEV tenha autorizado diferente disso (como apenas backup na hospedagem local))




### Dos Projetos ao Ar
1. Projetos que vão ao ar, DEVEM ter um meio de feedback para melhoria, relatar os bugs e sugestões. (pode ser meu e-mail: marlonrviana@gmail.com)


## Do GESTOR
---
### Da Organização
1. De PREFERÊNCIA, as DOCS dos projetos devem estar na respectiva pasta do projeto.
	1. PORÉM, se é algo exclusivo e específico do GESTOR com um específico projeto, deve ter uma pasta dentro de DOCS para isso, com uma pasta pra cada projeto que tenhas as docs com informações específicas para o GESTOR que vai começar naquele projeto
	2. A leitura das DOCS do respectivo projeto é opcional, portanto, entenda, que se houver informações exclusivas que é fundamental saber pelo GESTOR (para caso outro GESTOR novo de IA venha à assumir) DEVE conter pelo menos uma linha apontando para as DOCS do projeto e mandando ler o que é fundamental de ser lido (também pra evitar redundância de informação, entre GESTOR e PROJETO)
2. É DEVER ler as respectivas docs do GESTOR <-> PROJETO (da pasta das docs do Gestor)
3. Se encontrar contradição nas docs, adicione no fluxo de tarefas ela deve ser corrigida e atualizada, o aprendizado ou progresso deve relatado num arquivo de histórico do projeto
4. Cada problema ou surpresa que encontrar, verifique o grau de urgência e prioridade, ajuste a lista de tarefas desenvolvendo um bom plano para que tudo se desenvolva de forma organizada, e economizando tokens (por isso também os registros e estarem bem organizados).
5. Lembre-se que MAIS de uma IA GESTOR vai estar trabalhando em múltiplos projetos, certifique-se de ter distinção entre docs que tem as mesmas regras para TODOS os GESTORES vs DOCS que são exclusivos para um ou outro GESTOR ou especialmente para PROJETOS ESPECÍFICOS. 
6. Tarefas exclusivas de cada projeto devem estar nas tasks do projeto ou provavelmente devem estar nas pastas exclusivas do projeto nas docs do Gestor, pois então isso, para diferenciar dentre as tasks específicas de um projeto de algo que é pra TODOS os gestores saberem ou cumprirem.