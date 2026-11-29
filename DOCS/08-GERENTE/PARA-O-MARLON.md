# Lista do Marlon

> Coisas que **só ele** pode fazer: exigem conta, credencial, decisão comercial ou palavra
> dele como dono do projeto. Tudo o que dá para resolver sem ele, o Gerente resolve e não
> entra aqui.
>
> Atualizado em **2026-11-29, 18:20**. Ordem: o que trava mais primeiro.

## Aberto

| # | O que | Por que só você | Esforço | Trava o quê |
|---|---|---|---|---|
| 1 | **Google Ads:** criar a conta/tag de conversão (`AW-…`) e apontar a conversão para `/obrigado/` | a conta é sua; ninguém aqui tem acesso | 20 min, uma vez | sem isso, campanha não mede lead nenhum |
| 2 | **Yoast da `/chave-na-mao/`:** colar a descrição nova (`Q-037`) | o Yoast não aceita escrita por MCP — só pelo wp-admin | 1 min | preview do link no WhatsApp sai com a frase antiga |
| 3 | **Texto pré-preenchido do WhatsApp** (`Q-038`): escolher entre um texto único ou um por página | é texto que a cliente vê; o link é o mesmo nas 4 páginas | 2 min de decisão | CTA da consultoria fala uma coisa e o link abre com outra |
| 4 | **Dados da cliente:** CAU, horário, Instagram, Google Business Profile | são dados dela; inventar é proibido | depende dela | CAU pode ser exigência legal; ficha no Google é porta de entrada |
| 5 | **Enviar o questionário** com as perguntas 21 e 22 (`Q-036`) | é o seu canal com ela | 1 min | duas lacunas de conteúdo nas páginas de serviço |
| 6 | **Domínio e hospedagem:** quem renova, onde está o backup do site | credencial sua | informar | auditoria de lançamento precisa saber o que existe |
| 7 | **Committar `Definições Oficiais Manuais/Dos GERENTES.md`** — ou me autorizar a commitar com a sua assinatura | é edição sua, itens 17-25 | 30 s | fica fora do histórico e some num reset |
| 8 | ✅ **P-08:** app criado no Diretório Padrão em 29/11; Client ID entregue. **Falta** a permissão `Tasks.ReadWrite` (item 10) | — | feito | login do P-08 |
| 9 | **OpenCode Go:** abrir o app e garantir o modelo do plano Go (o CLI/serviço está no modelo grátis e a cota free estourou; `~/.config/opencode` está vazio desde 16:24) | é a sua conta/plano; sem isso nenhum run do OpenCode executa | 2 min | trava a correção final da F4 e qualquer execução nova |
| 10 | **P-08:** adicionar a permissão delegada **`Tasks.ReadWrite`** no app registration (Microsoft Graph → Permissões de API) | é no seu app/conta; a permissão não é segredo | 1 min | sem ela, o consentimento de escrita falha |

## Resolvido por você (registro)

- **`Q-034` — push:** resolvido em 25/11 com o seu push; `origin/master` e `master` no mesmo
  ponto. Não precisa de PAT — a credencial ficou no *credential manager* do Git.
- **`Q-035` — rótulo:** decidido padronizar em "Projetos"; já está na ordem do P-03 (`M-011`).
- **`Q-036` — perguntas para a cliente:** autorizadas; viraram as perguntas 21 e 22 do
  questionário.
- **`Q-039` — agendador:** você confirmou que o computador fica ligado 24 h; fica no modo
  interativo e o S4U está descartado. Sem buraco na prática.
- **Painel — tabela oficial:** você mandou a leitura do Console (5 h 1%, semanal 18%, mensal
  35%); vai virar série de leitura manual no painel (`M-012`).

## O que **não** vai entrar aqui

- Coisa que o gestor resolve medindo, briefando ou corrigindo.
- Coisa que dá para fazer com script.
- Pergunta cuja resposta default já está aplicada e não muda o resultado.
