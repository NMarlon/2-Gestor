# GESTOR — P-11 · Problema Erdős 711

> Caderno do gestor. Papel definido pelo Marlon por sessão (nunca pelo nome do perfil).
> Aberto em 2026-12-09. Este arquivo é o estado do projeto para a próxima sessão de
> gestor — o estado **matemático** vive no repo do projeto (`HANDOFF.md`).

## O que o Marlon pediu

Resolver o problema 711 (`max_m f(n,m) ≤ n^{1+o(1)}`, erdosproblems.com/711).
Antes disso, em 09/12, pediu um **banco de casos**: outros problemas de Erdős já
resolvidos, e **como** foram resolvidos — caminho, meios, princípios — em pasta fora
do 711, dentro de `Problemas-Matem-ticos`, com ponteiro na doc do 711.

## Onde está o quê

| Item | Caminho |
|---|---|
| Repo do projeto | `C:\MarlonScripts\Problemas-Matem-ticos` (GitHub `NMarlon/Problemas-Matem-ticos`) |
| Pasta em uso | `Problema 711 - Fichas nas portas divisiveis\` (existe uma cópia com typo, `portasotiveis` — não mexer) |
| Estado de continuação | `HANDOFF.md` — ler primeiro, sempre |
| Lições | `LEARNINGS.md` (erros M79–M120) |
| Provas | `proofs/pNN_*.md` + `scripts/pNN_*.py` (P25–P56) |
| Painel | `README.md` (mapa de arquivos e comandos) |
| Banco de casos | `Problemas-Matem-ticos\Erdos-Resolvidos\` (criado em T-P11-001) |

## Estado medido (09/12/2026)

- Problema **ABERTO**; 0 proof claims oficiais (verificado em P36/P40 pelos trackers).
- Fronteira: alvo `k=4` (`F(n) ≤ n^{5/4+o(1)}`) só pode cair na **janela** de P41 §5;
  as 3 famílias de construção conhecidas estão **excluídas** dela (P42–P48).
- Rotas **fechadas com prova**: 11 linhas no `HANDOFF.md` §2. Consultar **antes** de
  sugerir qualquer coisa; se fechada, citar a prova, não repetir.
- Fronteira da bateria: `L ≲ 4κ`; acima disso falta Ford/divisor-switching (P54 §6).
- Barreira de fundo: `711 ⟹ Kakeya aritmético` (P15/P36). Não é lacuna de cálculo;
  é uma parede de teoria. Registrar isso em qualquer promessa de prazo.

## Como se trabalha aqui

1. Plano antes de executar; plano registrado em `briefs/` do 2-Gestor e aprovado pelo DEV.
2. **OpenCode escreve** no repo do projeto; gestor não escreve código nem doc de projeto.
3. Evidência = saída real de comando. Relatório do executor é hipótese até eu medir.
4. Commit no repo do projeto ao fim de cada entrega; **sem push** sem pedido do Marlon.
5. Custo: projeto de prioridade baixa em token (só a sobra do mês). Preferir pesquisa
   paralela em subagentes e leitura por trecho.

## Fila

| Tarefa | Estado |
|---|---|
| T-P11-001 · Banco de casos `Erdos-Resolvidos` + ponteiro no 711 | 🟢 entregue 09/12 — commit `7f6362d` |
| T-P11-001b · Verificador de fontes reprodutível (stub curl MSIX) | 🟢 entregue 09/12 — commit `9462f65` |

## T-P11-001 — o que foi entregue e o que eu medi

Pasta `Erdos-Resolvidos/` no repo do projeto (commit `7f6362d`, autor `OPENCODE-P11`):
`README`, `PRINCIPIOS` (10 princípios + leitura do 711), `MATRIZ` (12 casos),
`APENDICE-ABERTOS`, `FONTES`, `fontes.json` (32 citações) e 12 fichas em `FICHAS/`,
mais `scripts/verificar_fontes.py`. Ponteiro inserido no `README.md` (item `0.`) e no
`HANDOFF.md` (aviso antes do §1) do 711 — +3 e +5 linhas, nada mais.

Medição minha, não relato:

- 17/17 arquivos são cópia literal do brief (similaridade 1,0000); único desvio é a
  derrogação autorizada no apêndice.
- 12/12 fichas com as 8 seções na ordem; todos os greps de conteúdo passam.
- Fontes: **32/32** com HTTP 200 + trecho literal presente, duas execuções seguidas,
  `exit 0` (`curl: C:\WINDOWS\System32\curl.exe`).
- DOIs conferidos no Crossref (título, revista, volume, páginas, ano).
- Branch do repo é `main` (o brief dizia `master` — erro meu, sem efeito).

O que **não** está garantido: as páginas podem mudar (o verificador acusa, mas não
conserta); o caso f12 (girassol) é **preprint de 24/11/2026 sem verificação independente**;
o "como" de quase todos os casos é reconstruído da prova, não relato do autor — está
marcado `[inferido da prova]` nas fichas.

## Próximo passo sugerido (não executar sem ordem)

Depois do banco de casos: confrontar `PRINCIPIOS.md` com o `HANDOFF.md` §2 e produzir
uma lista curta de rotas **não** fechadas que algum princípio sugira. Isso é uma
tarefa separada, com aprovação própria.
